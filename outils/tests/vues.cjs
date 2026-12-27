// Exercice des vues d’atelier, avec la même installation Playwright que l’atlas.
"use strict";
const path = require("node:path"),
  fs = require("node:fs"),
  assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
const docs = path.resolve(__dirname, "../../docs");
const fabrication = path.join(docs, "cartes/001-v2/fabrication");
const { chromium } = require(require.resolve("playwright-core", { paths: [fabrication] }));
const root = path.join(docs, "atelier/001");
const href = (nom) => pathToFileURL(path.join(root, nom + ".html")).href;
const publier = process.argv.includes("--vues");

async function controles(browser, nom, exercice) {
  const context = await browser.newContext({
    acceptDownloads: true,
    viewport: { width: 1512, height: 946 },
    locale: "fr-FR",
    reducedMotion: "reduce",
    offline: true,
  });
  const p = await context.newPage(),
    erreurs = [];
  p.setDefaultTimeout(7500);
  p.on("pageerror", (e) => erreurs.push(e.message))
    .on("requestfailed", (q) => erreurs.push(q.url().slice(0, 120)))
    .on("console", (m) => {
      if (m.type() === "error") erreurs.push(m.text().slice(0, 160));
    })
    .on("request", (q) => {
      if (![href(nom), "blob:", "data:"].some((s) => q.url().startsWith(s)))
        erreurs.push(q.url().slice(0, 120));
    });
  const click = (s) => p.locator(s).click(),
    texte = (s) => p.locator(s).textContent(),
    clavier = (k) => p.keyboard.press(k);
  const cadre = async (width, height) => {
    await p.setViewportSize({ width, height });
    await p.evaluate(() => new Promise((res) => requestAnimationFrame(() => requestAnimationFrame(res))));
    assert(
      await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth),
      `Débordement sur ${width} px`,
    );
  };
  const enregistrer = async () => {
    if (!publier) return;
    await p.mouse.move(1, 1);
    await p.evaluate(() => document.activeElement?.blur());
    await p.screenshot({ path: path.join(root, nom + ".jpg"), quality: 92, animations: "disabled" });
  };
  const telecharger = async (selector) => {
    const file = p.waitForEvent("download");
    await click(selector);
    const item = await file;
    assert.equal(await item.failure(), null);
    return { name: item.suggestedFilename(), octets: fs.readFileSync(await item.path()) };
  };
  try {
    await p.goto(href(nom));
    await exercice({ p, click, texte, clavier, cadre, enregistrer, telecharger });
    assert.deepEqual(erreurs, []);
  } finally {
    await context.close();
  }
}

async function tour({ p, click, texte, clavier, cadre, enregistrer, telecharger }) {
  assert.equal(await texte("#niveau"), "Niveau 01");
  await cadre(1512, 946);
  await enregistrer();
  const ids = await p.locator("#regle button").count();
  assert.equal(ids, 20);
  for (let i = 1; i <= ids; i++) {
    const k = String(i).padStart(2, "0");
    await click(`#regle button:nth-child(${i})`);
    assert.equal(await texte("#niveau"), "Niveau " + k);
    assert.equal(new URL(p.url()).hash, "#tour-" + k);
    assert((await p.locator("#carte").getAttribute("href")).endsWith("#interieur:tour-" + k));
    const { name, octets } = await telecharger("#exporter");
    assert.equal(name, "Aincrad-001-v2-tour-" + k + ".svg");
    const xml = octets.toString("utf8");
    assert(!xml.includes("NaN") && !xml.includes("undefined"));
    const result = await p.evaluate((raw) => {
      const doc = new DOMParser().parseFromString(raw, "image/svg+xml");
      return [
        doc.documentElement.nodeName,
        !!doc.querySelector("parsererror"),
        doc.querySelector("title")?.textContent,
      ];
    }, xml);
    assert.deepEqual(result, ["svg", false, "Tour du labyrinthe · Niveau " + k]);
  }
  assert.equal(await texte("#sol"), "+87,4 m");
  await click("#source");
  assert.match(await texte("#sources"), /C021/);
  await clavier("Escape");
  await click("#ferme");
  assert.equal(await p.locator("#ecart").inputValue(), "0");
  await click("#ouvert");
  await click("#chemin");
  assert.equal(await p.locator("#chemin").getAttribute("aria-pressed"), "false");
  await click("#plus");
  assert.equal(await p.locator("#plan").getAttribute("data-zoom"), "true");
  await click("#ajuster");
  assert.equal(await p.locator("#plan").getAttribute("data-zoom"), "false");
  await click("#parcours button:first-child");
  assert.equal(await p.locator("#plan").getAttribute("data-zoom"), "true");
  await clavier("Home");
  assert.equal(await texte("#niveau"), "Niveau 01");
  await clavier("ArrowUp");
  assert.equal(await texte("#niveau"), "Niveau 02");
  const zone = await p.locator("#pile").boundingBox(),
    x = zone.x + zone.width / 2,
    y = zone.y + zone.height / 2;
  await p.mouse.move(x, y);
  await p.mouse.down();
  await p.mouse.move(x + 90, y + 3, { steps: 5 });
  await p.mouse.up();
  assert.notEqual(await p.locator("#angle").inputValue(), "35");
  await click("#retablir");
  assert.equal(await p.locator("#angle").inputValue(), "35");
  await p.goto(href("tour") + "#tour-17");
  await p
    .locator("#niveau")
    .getByText("Niveau 17")
    .or(p.getByText("Niveau 17", { exact: true }))
    .first()
    .waitFor();
  assert.equal(await texte("#niveau"), "Niveau 17");
  for (const [w, h] of [
    [1280, 720],
    [861, 690],
    [812, 1080],
    [390, 844],
    [320, 640],
  ])
    await cadre(w, h);
  await click("#monter");
  assert.equal(await texte("#niveau"), "Niveau 18");
  console.log("Tour · 20 SVG validés, commandes, sources, 6 formats");
}

const modele = fs.readFileSync(path.join(root, "horunka.glb"));
async function village({ p, click, texte, clavier, cadre, enregistrer, telecharger }) {
  await cadre(1512, 946);
  assert(await p.locator("#indispo").isHidden(), "WebGL 2 requis pour tester la maquette");
  await enregistrer();
  await click("#source");
  assert.match(await texte("#sources"), /L003/);
  assert.match(await texte("#sources"), /F004/);
  assert.match(await texte("#sources"), /8 voies/);
  await clavier("Escape");
  const r = await p.locator("#paysage").boundingBox();
  await p.mouse.click(r.x + 0.528 * r.width, r.y + 0.425 * r.height);
  assert.equal(await p.locator("#choix").inputValue(), "E22379");
  assert.equal(await texte("#objet"), "Restaurant du centre");
  assert((await p.locator("#carte").getAttribute("href")).endsWith("#restaurant"));
  const cibles = await p
    .locator("#choix option")
    .evaluateAll((t) => t.slice(1).map((o) => [o.value, o.textContent.split(" · ")[0]]));
  assert.equal(cibles.length, 10);
  for (const [id, nom] of cibles) {
    const sel = `#plan [data-pick="${id}"]`;
    await click(sel);
    assert.equal(await texte("#objet"), nom);
    assert.equal(await p.locator("#choix").inputValue(), id);
    assert.equal(await p.locator(sel).getAttribute("aria-pressed"), "true");
    assert.match(await texte("#description"), /au-dessus du sol/);
    await click("#source");
    assert((await texte("#sources")).includes(id));
    await clavier("Escape");
  }
  await click("#suivant");
  assert.equal(await texte("#objet"), cibles[0][1]);
  await click("#precedent");
  assert.equal(await texte("#objet"), cibles[9][1]);
  await p.selectOption("#choix", cibles[2][0]);
  assert.equal(await texte("#objet"), cibles[2][1]);
  await click("#dessus");
  await p.waitForFunction(() => document.querySelector("#pente").value === "90");
  await click("#tout");
  assert.equal(await texte("#objet"), "Le village");
  await click("#centre");
  await click("#arbres");
  assert(!(await p.locator("#arbres").isChecked()));
  await p.mouse.move(r.x + r.width / 2, r.y + r.height / 2);
  await p.mouse.down();
  await p.mouse.move(r.x + r.width * 0.61, r.y + r.height * 0.46, { steps: 4 });
  await p.mouse.up();
  await p.waitForFunction(() => document.querySelector("#angle").value !== "23");
  await click("#plus");
  await click("#moins");
  await click("#retablir");
  assert(await p.locator("#arbres").isChecked());
  const { name, octets } = await telecharger("#exporter");
  assert.equal(name, "horunka.glb");
  assert(octets.equals(modele), "Le GLB téléchargé diffère du modèle de travail");
  for (const [w, h] of [
    [1280, 720],
    [861, 690],
    [812, 1080],
    [390, 844],
    [320, 640],
  ])
    await cadre(w, h);
  await click("#suivant");
  assert.equal(await texte("#objet"), cibles[0][1]);
  console.log("Horunka · 10 bâtiments, sélection 3D, plan, 6 formats, maquette GLB identique");
}

async function terrain({ p, click, texte, telecharger, cadre, enregistrer }) {
  await p.locator("#chargement").waitFor({ state: "hidden" });
  await cadre(1512, 946);
  assert(await p.locator("#sansgl").isHidden());
  assert.equal(await p.locator("#lieu option").count(), 123);
  await enregistrer();
  await click("#vrai");
  await click("#altitudes");
  await p.selectOption("#lieu", "dalhari");
  assert.match(await texte("#objet"), /Dalhari/);
  await p.selectOption("#portee", "250");
  await p.selectOption("#coupe", "0");
  const csv = (await telecharger("#csv")).octets.toString("utf8").trim().split(/\r?\n/);
  assert.equal(csv.length, 52);
  assert.equal(Number(csv.at(-1).split(",")[0]), 250);
  const recu = (await telecharger("#exporter")).octets;
  const { embarque } = require("../terrain.cjs"),
    { ouvrir, mailler, exporter } = require("../terrain/geometrie.js");
  const g = ouvrir(embarque(path.join(root, "terrain.html")));
  assert(recu.equals(exporter(g, mailler(g))), "Écart entre le bureau et la visionneuse");
  await cadre(390, 844);
  await cadre(320, 640);
  console.log("Terrain · repères, coupe de 250 m et GLB à l’échelle");
}
async function repli({ p, click, texte, telecharger }) {
  await p.addInitScript(() => {
    const get = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function (kind, ...args) {
      return kind === "webgl2" ? null : get.call(this, kind, ...args);
    };
  });
  await p.reload();
  await p.locator("#indispo").waitFor();
  await click('[data-pick="E22379"]');
  assert.equal(await texte("#objet"), "Restaurant du centre");
  assert((await telecharger("#exporter")).octets.equals(modele));
  console.log("Horunka · plan et GLB sans WebGL 2");
}

async function parcours(browser, fichier) {
  const dossier = path.dirname(fabrication);
  const url = pathToFileURL(path.join(dossier, fichier)).href;
  const autonome = fichier !== "index.html";
  const c = await browser.newContext({
    viewport: { width: 1366, height: 820 },
    reducedMotion: "reduce",
    offline: true,
    acceptDownloads: true,
  });
  try {
    const p = await c.newPage(),
      erreurs = [];
    p.setDefaultTimeout(12500);
    p.on("pageerror", (e) => erreurs.push(e.message))
      .on("requestfailed", (q) => erreurs.push(q.url().slice(0, 120)))
      .on("request", (q) => {
        const a = q.url().split("#")[0];
        if (!(
          a === url ||
          a.startsWith("blob:") ||
          a.startsWith("data:") ||
          a === "about:srcdoc" ||
          (!autonome && a.startsWith(pathToFileURL(docs + "/").href))
        ))
          erreurs.push(a.slice(0, 120));
      });
    const vue = p.frameLocator("#atelier iframe");
    const a = async (k, id, depuis = "#panel") => {
      const dest = url + "#" + k;
      if (p.url() !== dest) await p.goto(dest);
      await p.locator(`${depuis} [data-act="atelier"][data-id="${id}"]`).click();
      await vue.locator("#carte").filter({ hasText: "← Retour carte" }).waitFor();
      assert.equal(await vue.locator("#carte").innerText(), "← Retour carte");
      assert.equal(await p.locator("#atelier iframe").evaluate((f) => f.hasAttribute("srcdoc")), autonome);
      assert.equal(p.url(), dest);
    };
    const retour = async (echap = false) => {
      const ici = p.url();
      if (echap) await p.keyboard.press("Escape");
      else await vue.locator("#carte").click();
      await p.locator("#atelier").waitFor({ state: "hidden" });
      assert.equal(p.url(), ici);
    };
    await p.goto(url + "#horunka");
    await p.keyboard.press("b");
    await p.locator('#panel [data-act="extractsize"][data-id="250"]').click();
    const jsonFile = p.waitForEvent("download");
    await p.locator('#panel [data-act="extract"]').click();
    const zone = JSON.parse(fs.readFileSync(await (await jsonFile).path(), "utf8"));
    assert.deepEqual(zone, JSON.parse(fs.readFileSync(path.join(root, "horunka.json"), "utf8")));
    await p.keyboard.press("b");
    await a("restaurant", "restaurant");
    await vue.locator("#objet").filter({ hasText: "Restaurant du centre" }).waitFor();
    assert.equal(await vue.locator("#objet").textContent(), "Restaurant du centre");
    assert.equal(await vue.locator("#choix").inputValue(), "E22379");
    assert(await vue.locator("#indispo").isHidden());
    const recu = p.waitForEvent("download");
    await vue.locator("#exporter").click();
    assert(fs.readFileSync(await (await recu).path()).equals(modele));
    await retour();
    await a("interieur:tour-07", "tour-07");
    assert.equal(await vue.locator("#niveau").textContent(), "Niveau 07");
    await vue.locator("#source").click();
    await p.keyboard.press("Escape");
    await vue.locator("dialog").waitFor({ state: "hidden" });
    assert(await p.locator("#atelier").isVisible());
    await vue.locator("#monter").click();
    assert.equal(await vue.locator("#niveau").textContent(), "Niveau 08");
    await retour(true);
    assert.equal(await p.locator("#towerLevel").inputValue(), "tour-07");
    await p.locator('#head [data-act="plans"]').click();
    await a("plans", "horunka", "#dialog");
    await vue.getByText("Le village", { exact: true }).first().waitFor();
    await retour();
    assert(await p.locator("#dialog").isVisible());
    await p.keyboard.press("Escape");
    await p.setViewportSize({ width: 390, height: 844 });
    await a("salle-tour", "tour-20");
    assert.equal(await vue.locator("#niveau").textContent(), "Niveau 20");
    await retour();
    await p.setViewportSize({ width: 1366, height: 820 });
    await a("mode:height", "terrain-plateau");
    await vue.locator("#chargement").waitFor({ state: "hidden" });
    assert(await vue.locator("#sansgl").isHidden());
    assert.equal(await vue.locator("#objet").textContent(), "Premier plateau");
    await vue.locator("#lieu").selectOption("horunka");
    await vue.locator("#renvoi").click();
    await p.locator("#atelier").waitFor({ state: "hidden" });
    assert.equal(p.url(), url + "#horunka");
    assert.deepEqual(erreurs, []);
    console.log(fichier, "· 5 allers-retours hors ligne et export GLB vérifiés");
  } finally {
    await c.close();
  }
}

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.AINCRAD_CHROME || undefined,
    headless: true,
    args: ["--disable-gpu", "--no-first-run", "--no-default-browser-check"],
  });
  try {
    await controles(browser, "tour", tour);
    await controles(browser, "horunka", village);
    await controles(browser, "horunka", repli);
    await controles(browser, "terrain", terrain);
    for (const page of ["index.html", "Aincrad-01.html"]) await parcours(browser, page);
  } finally {
    await browser.close();
  }
})().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
