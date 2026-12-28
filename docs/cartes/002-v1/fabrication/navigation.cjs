// Essais dans un Chromium sans fenêtre, hors connexion. Aucun navigateur déjà
// ouvert n’est sollicité. Les coordonnées du lecteur sont comparées à l’atelier.
"use strict";
const fs = require("node:fs"),
  path = require("node:path"),
  assert = require("node:assert/strict");
const { spawnSync } = require("node:child_process"),
  { pathToFileURL } = require("node:url");
const { chromium } = require("playwright-core");
const arg = (x) => process.argv.includes(x),
  root = path.resolve(__dirname, ".."),
  out = (n) => path.join(root, n);
const comparer = (zones) => {
  const res = spawnSync("python", ["-B", path.join(__dirname, "comparer.py")], {
    input: JSON.stringify(zones),
    encoding: "utf8",
    maxBuffer: 24 * 1024 * 1024,
    env: { ...process.env, PYTHONUTF8: "1" },
  });
  assert.equal(res.status, 0, res.stderr || String(res.error));
  console.log(res.stdout.trim());
};
async function run(browser, portable) {
  const filename = portable ? "Aincrad-02.html" : "index.html",
    url = pathToFileURL(out(filename)).href;
  const etudes = pathToFileURL(out("../../atelier/002/")).href;
  const p = await browser.newPage({
    viewport: { width: 1512, height: 946 },
    acceptDownloads: true,
    reducedMotion: "reduce",
    locale: "fr-FR",
  });
  p.setDefaultTimeout(28000);
  const erreurs = [],
    dehors = [];
  p.on("pageerror", (e) => erreurs.push((e.stack || e.message).slice(0, 440)))
    .on("console", (m) => {
      if (m.type() === "error") erreurs.push(m.text().slice(0, 160));
    })
    .on("requestfailed", (q) => erreurs.push(q.url().slice(0, 125)))
    .on("request", (q) => {
      const s = q.url();
      if (
        !s.startsWith("blob:") &&
        !s.startsWith("data:") &&
        s !== "about:srcdoc" &&
        !(portable
          ? s.split("#")[0] === url
          : s.startsWith(url.slice(0, -filename.length)) || s.startsWith(etudes))
      )
        dehors.push(s.slice(0, 128));
    });
  await p.context().setOffline(true);
  const check = () => {
    assert.equal(erreurs.length, 0, erreurs.slice(0, 3).join("\n"));
    assert.deepEqual(dehors, []);
  };
  const ev = (fn, v) => p.evaluate(fn, v),
    go = (hash) => p.goto(url + (hash ? "#" + hash : ""));
  const act = (k, id) =>
    '[data-act="' + k + '"]' + (id === undefined ? "" : '[data-id="' + id + '"]') + ":visible";
  const click = (q) => p.locator(q).first().click(),
    button = (a, k) => click(act(a, k));
  const titre = async (t) => {
    check();
    assert.equal((await p.locator("#content h1").first().innerText()).trim(), t);
  };
  const hash = async (key) => {
    await ev((k) => {
      history.replaceState(null, "", "#" + k);
      dispatchEvent(new HashChangeEvent("hashchange"));
    }, key);
    check();
  };
  async function capture(name) {
    if (!arg("--prises") || portable) return;
    await p.waitForTimeout(650);
    await p.screenshot({ path: out(name + ".jpg"), quality: 92, animations: "disabled" });
  }
  async function enregistrer(k, id) {
    const event = p.waitForEvent("download");
    await button(k, id);
    const download = await event;
    assert.equal(await download.failure(), null);
    const texte = fs.readFileSync(await download.path(), "utf8");
    await download.delete();
    return texte;
  }
  await go("");
  await titre("Deuxième plateau");
  await capture("lecteur");
  const cadre = await ev(() => {
    const A = ATLAS,
      { routes, images } = contenuAtlas(A);
    const { items } = indexEmprises(A),
      errors = [];
    const voies = RELIEF.exporter(A, routes);
    const l = Object.fromEntries(A.lieux.map((q) => [q.id, q]));
    const tous = new Set(A.pistes.map((c) => c.id));
    if (!items.every((q) => q.name && Number.isFinite(q.x) && Number.isFinite(q.a)))
      errors.push("Type d’objet manquant");
    for (const [id, r] of Object.entries(routes)) {
      if (id === "all") continue;
      if (RELIEF.sections(r).length !== 1) errors.push(id + " · discontinuité de chemin");
      if (r.steps.some((k) => !l[k])) errors.push(id + " · étape absente");
      let last;
      for (const [i, c] of r.courbes.entries()) {
        const n = c.getTotalLength(),
          a = c.getPointAtLength(0),
          b = c.getPointAtLength(n);
        if (n <= 0 || (last && Math.hypot(last.x - a.x, last.y - a.y) > 0.03))
          errors.push(id + " · pas de jonction " + i);
        tous.delete(r.lines[i]);
        last = b;
      }
    }
    if (tous.size) errors.push("Sans itinéraire " + [...tous].join());
    for (const [id, v] of Object.entries(images)) {
      if (!l[v[1]] || !A.teintes[v[3] - 1] || v.slice(5).some((n) => !A.lectures[n - 1]))
        errors.push("Renvoi de l’image " + id);
    }
    for (const q of A.lieux) {
      if (!images[q.vue] || (q.plan && !PLANS[q.plan]) || !Number.isFinite(RELIEF.alt(q.x, q.y)))
        errors.push("Lieu " + q.id);
    }
    for (const q of Object.values(A.interieurs)) {
      if (
        !images[q.view] ||
        !PLANS[q.plan] ||
        q.exits.some((x) => !l[x]) ||
        q.sources.some((n) => !A.lectures[n - 1]) ||
        q.dims.some((c) => !A.cotes[c])
      )
        errors.push("Intérieur " + q.key);
    }
    for (const [id, q] of Object.entries(PLANS)) {
      const svg = schema(id),
        xml = new DOMParser().parseFromString(svg, "image/svg+xml");
      if (
        xml.querySelector("parsererror") ||
        /undefined|NaN/.test(svg) ||
        q.ids.some((k) => !l[k]) ||
        q.preuves.some((n) => !A.lectures[n - 1])
      )
        errors.push("Plan " + id);
    }
    const zones = [],
      etat = {};
    const releve = relever(A, etat, { visible: () => true, alt: RELIEF.alt });
    const centres = ["urbus", "marome", "taran", "pont", "seuil", "tour", "jardin", "verger", "rebord"];
    for (const k of centres)
      for (const taille of [100, 250, 500]) {
        const { x, y } = l[k];
        releve.locate(x, y, null, taille);
        zones.push(releve.extract());
      }
    for (const k of ["temple", "pont-roche", "colombier", "tour", "taverne", "rocher", "pressoir"]) {
      const o = releve.example(k);
      releve.locate(0, 0, o, 100);
      zones.push(releve.extract());
    }
    return { errors, zones, voies, images: Object.keys(images), nb: items.length, plans: Object.keys(PLANS) };
  });
  assert.deepEqual(cadre.errors, []);
  check();
  assert.equal(cadre.nb, 769);
  assert.deepEqual(await ev(() => [ATLAS.rayon, MNT.n, MNT.pas, ATLAS.details.length]), [4960, 993, 10, 118]);
  if (portable) assert.equal(await ev(() => Object.keys(COMPACT).length), 232);
  assert.equal(cadre.images.length, 48);
  assert.equal(cadre.plans.length, 17);
  comparer(cadre.zones);
  const itin = out("donnees/itineraires.json");
  if (arg("--export") && !portable) fs.writeFileSync(itin, JSON.stringify(cadre.voies) + "\n");
  assert.deepEqual(cadre.voies, JSON.parse(fs.readFileSync(itin, "utf8")));
  console.log(
    filename,
    Object.keys(cadre.voies.circuits).length,
    "trajets",
    Object.keys(cadre.voies.troncons).length,
    "sections",
  );
  if (arg("--export-seul")) {
    await p.close();
    return;
  }
  // Parcourir le contenu effectivement restitué par les contrôleurs du lecteur.
  const recensement = await ev(() => {
    const A = ATLAS,
      { routes } = contenuAtlas(A);
    const titre = () => document.querySelector("#content h1")?.textContent.trim();
    const texte = (id) => document.querySelector(id)?.textContent.trim();
    const erreurs = [];
    function ouvrir(k) {
      history.replaceState(null, "", "#" + k);
      dispatchEvent(new HashChangeEvent("hashchange"));
    }
    for (const q of A.lieux) {
      ouvrir(q.id);
      if (titre() !== q.titre || /undefined|NaN/.test(texte("#content"))) erreurs.push("Lieu " + q.id);
    }
    for (const [k, r] of Object.entries(routes)) {
      ouvrir("trajet:" + k);
      if ((k !== "all" && titre() !== r.title) || /undefined|NaN/.test(texte("#content")))
        erreurs.push("Trajet " + k);
    }
    for (const q of Object.values(A.interieurs)) {
      ouvrir("interieur:" + q.key);
      if (titre() !== q.name || /undefined|NaN/.test(texte("#content"))) erreurs.push("Coupe " + q.key);
    }
    const refs = [
      ...A.lectures.map((v, i) => v && "L" + String(i + 1).padStart(3, "0")).filter(Boolean),
      ...Object.keys(A.cotes),
      ...Object.keys(A.fans),
      ...Object.keys(A.sources),
    ];
    for (const k of refs) {
      ouvrir("ref:" + k);
      if (!document.querySelector("#dialog").open || /undefined|NaN/.test(texte("#modal")))
        erreurs.push("Appui " + k);
    }
    for (const k of Object.keys(PLANS)) {
      ouvrir("plan:" + k);
      if (!document.querySelector("#modal .plate svg") || !texte("#modal").includes(PLANS[k].title))
        erreurs.push("Plan " + k);
    }
    ouvrir("plateau");
    return { erreurs, refs: refs.length, lieux: A.lieux.length, coupes: Object.keys(A.interieurs).length };
  });
  assert.deepEqual(recensement.erreurs, []);
  check();
  console.log(
    recensement.lieux,
    "lieux",
    recensement.refs,
    "appuis et notices",
    recensement.coupes,
    "coupes",
  );
  await hash("plateau");
  await click("#find");
  for (const [requete, id] of [
    ["タラン", "taran"],
    ["ウルバス", "urbus"],
    ["Marome", "marome"],
    ["C259", "pont"],
  ]) {
    await p.locator("#query").fill(requete);
    await p
      .locator('#matches [data-id="' + id + '"]')
      .first()
      .waitFor();
  }
  await p.locator("#query").fill("Urbus");
  await click('#matches [data-id="urbus"]');
  await titre("Urbus");
  await capture("urbus");
  await button("home");
  await click("button[data-layer=f]");
  assert.equal(await p.locator("[data-layer=f]").first().getAttribute("aria-pressed"), "false");
  await click("button[data-layer=x]");
  assert.match(await p.locator("#note").textContent(), /Schéma/);
  await click("button[data-layer=f]");
  await click("button[data-layer=x]");
  for (const k of ["names", "sunset", "grid", "full"]) {
    if (!(await p.locator(act(k)).count())) continue;
    await button(k);
    await button(k);
  }
  await button("ruler");
  const rect = await p.locator("#ground").boundingBox();
  for (const f of [0.41, 0.57]) await p.mouse.click(rect.x + f * rect.width, rect.y + rect.height * 0.5);
  assert.match(await p.locator("#measure").textContent(), /2 pts/);
  await button("undo");
  await button("clear");
  await button("ruler");
  await hash("mode:conf");
  await titre("Confiance locale");
  await hash("mode:height");
  await titre("Relief proposé");
  await hash("trajet:traversee");
  await titre("La grande traversée");
  assert.deepEqual(
    JSON.parse(await enregistrer("savepath", "traversee")).circuits.traversee,
    cadre.voies.circuits.traversee,
  );
  // Parcourir le profil en suivant la distance projetée, y compris au clavier.
  const svg = await p.locator(".curve svg").boundingBox();
  await p.mouse.click(svg.x + svg.width * 0.5, svg.y + svg.height * 0.64);
  const position = async () => +(await p.locator(".distance").inputValue());
  assert(Math.abs((await position()) - 5000) < 55);
  const d = await position();
  await p.locator(".distance").press("ArrowRight");
  assert.equal(await position(), d + 1);
  await p.locator(".distance").press("End");
  assert.match(await p.locator(".sonde output").textContent(), /alt. 0 m/);
  await click(".sonde button");
  await p.locator("#zoom").filter({ hasText: "27" }).waitFor();
  await p.locator(".distance").press("Home");
  await p.locator("#coords").filter({ hasText: "83" }).waitFor();
  await click(".sonde button");
  await p.locator("#zoom").filter({ hasNotText: "27" }).waitFor();
  await button("route", "traversee");
  await p.locator(".distance").press("Home");
  await capture("traversee");
  await hash("trajet:galerie");
  await p.locator(".distance").press("End");
  assert.match(await p.locator(".sonde output").textContent(), /alt. 40 m/);
  await hash("trajet:jardin");
  await button("inner", "grotte");
  await titre("Sous le jardin");
  await button("trace");
  await button("trace");
  await button("spot", "2");
  await capture("grotte");
  await button("surface");
  await titre("Des hauteurs à la cabane");
  await hash("tour");
  await button("inner", "tour-01");
  await titre("Tour · niveau 1");
  await p.locator("#towerLevel").selectOption("tour-20");
  await titre("Arène et galerie des racines");
  await capture("tour");
  await button("inner", "tour-19");
  await titre("Tour · niveau 19");
  await hash("interieur:couronne");
  await titre("Les sept ponts d’Urbus");
  await button("surface");
  await titre("Crête annulaire");
  await hash("plan:couronne");
  assert.match(await enregistrer("saveplan", "couronne"), /<svg.*<title>Une dalle/);
  await button("close");
  await hash("plateau");
  await button("gallery");
  assert.equal(await p.locator("#modal [data-act=picture]").count(), 48);
  await button("picture", "jardin2");
  await button("next");
  assert.match(await p.locator("#picture").textContent(), /Au pied du bloc/);
  await button("prev");
  await click("#picture " + act("go", "jardin"));
  await titre("Jardin de la mesa");
  await hash("plateau");
  await button("survey");
  await button("extractsize", 500);
  await button("fitzone");
  const zone = JSON.parse(await enregistrer("extract"));
  assert.equal(zone.cadre.cote, 500);
  assert.equal(zone.etage, 2);
  assert(zone.objets.some((o) => o.type === "temple"));
  await capture("emprises");
  await button("survey");
  await hash("plateau");
  const propre = await ev(async () => {
    const erreurs = [];
    for (const im of document.images)
      if (im.currentSrc)
        try {
          await im.decode();
        } catch {
          erreurs.push(im.src.slice(0, 40));
        }
    return erreurs;
  });
  assert.deepEqual(propre, []);
  check();
  // Deux documents dans la même page, y compris depuis le fichier unique.
  await hash("plateau");
  const vue = p.frameLocator("#atelier iframe");
  async function etude(id) {
    await button("atelier", id);
    await vue.locator("#carte").filter({ hasText: "← Retour carte" }).waitFor();
    assert.equal(await p.locator("#atelier iframe").evaluate((f) => f.hasAttribute("srcdoc")), portable);
    check();
  }
  async function recevoir(id) {
    const done = p.waitForEvent("download");
    await vue.locator("#" + id).click();
    const d = await done;
    assert.equal(await d.failure(), null);
    const bytes = fs.readFileSync(await d.path()),
      name = d.suggestedFilename();
    await d.delete();
    return { bytes, name };
  }
  await etude("tour-01");
  assert.equal(await vue.locator("#regle button").count(), 20);
  for (let i = 1; i <= 20; i++) {
    const n = String(i).padStart(2, "0");
    await vue
      .locator("#regle button")
      .nth(i - 1)
      .click();
    assert.equal(await vue.locator("#niveau").innerText(), "Niveau " + n);
    const { name, bytes } = await recevoir("exporter");
    assert.equal(name, "Aincrad-002-v1-tour-" + n + ".svg");
    const xml = bytes.toString("utf8");
    assert(!/NaN|undefined|<script/.test(xml));
    assert(
      await ev((t) => {
        const doc = new DOMParser().parseFromString(t, "image/svg+xml");
        return (
          doc.documentElement.nodeName === "svg" &&
          !doc.querySelector("parsererror") &&
          !!doc.querySelector("title")
        );
      }, xml),
    );
  }
  await vue.locator("#ferme").click();
  assert.equal(await vue.locator("#ecart").inputValue(), "0");
  await vue.locator("#ouvert").click();
  await vue.locator("#carte").click();
  await p.locator("#atelier").waitFor({ state: "hidden" });
  await etude("terrain-plateau");
  await vue.locator("#chargement").waitFor({ state: "hidden" });
  await vue.locator("#lieu option").first().waitFor({ state: "attached" });
  assert.equal(await vue.locator("#lieu option").count(), 130);
  assert.match(await vue.locator("#diametre").textContent(), /9[.,]92\s*km/);
  const gl = await vue.locator("#sansgl").isHidden();
  await vue.locator("#vrai").click();
  await vue.locator("#altitudes").click();
  await vue.locator("#lieu").selectOption("marome");
  await vue.locator("#portee").selectOption("250");
  await vue.locator("#coupe").selectOption("0");
  const csv = (await recevoir("csv")).bytes.toString("utf8").trim().split(/\r?\n/);
  assert.equal(csv.length, 52);
  assert.equal(+csv.at(-1).split(",")[0], 250);
  if (!portable) {
    const { embarque } = require("../../../../outils/terrain.cjs"),
      { ouvrir, mailler, exporter } = require("../../../../outils/terrain/geometrie.js");
    const g = ouvrir(embarque(out("../../atelier/002/terrain.html")));
    const exportGLB = await recevoir("exporter");
    assert.equal(exportGLB.name, "Aincrad-002-v1-terrain.glb");
    assert(exportGLB.bytes.equals(exporter(g, mailler(g))), "Écart du GLB de terrain");
  }
  await vue.locator("#renvoi").click();
  await p.locator("#atelier").waitFor({ state: "hidden" });
  await titre("Marome");
  console.log("20 niveaux et 20 SVG, relief", gl ? "WebGL 2" : "sans WebGL", ", coupe et retour à la fiche.");
  check();
  await p.setViewportSize({ width: 393, height: 852 });
  await hash("plateau");
  await click(".mini[data-act=find]");
  await p.locator("#query").fill("Taran");
  await click('#matches [data-id="taran"]');
  await titre("Taran");
  await button("expand");
  await button("expand");
  for (const h of [
    "mode:height",
    "trajet:tour",
    "plan:disque",
    "interieur:galerie",
    "sources",
    "gallery",
    "urbus",
  ]) {
    await hash(h);
    const x = await ev(() => document.documentElement.scrollWidth - innerWidth);
    assert(x <= 1, h + " dépasse de " + x + " px");
  }
  await p.setViewportSize({ width: 844, height: 390 });
  await hash("seuil");
  await titre("Porte du deuxième plateau");
  assert(await ev(() => document.querySelector("#ground").offsetHeight > 150));
  check();
  await p.close();
  console.log(
    filename,
    "navigation, recherche, calques, règle, SVG, JSON et vues mobiles hors réseau vérifiés.",
  );
}
async function main() {
  const browser = await chromium.launch({
    executablePath: process.env.AINCRAD_CHROME || undefined,
    headless: true,
    args: ["--no-first-run", "--disable-gpu", "--enable-unsafe-swiftshader"],
  });
  try {
    if (!arg("--portable-seul")) await run(browser, false);
    if (arg("--autonome") || arg("--portable-seul")) await run(browser, true);
  } finally {
    await browser.close();
  }
}
main().catch((e) => {
  console.error(e.stack?.slice(0, 1250) || e);
  process.exitCode = 1;
});
