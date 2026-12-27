// Exercice du lecteur réel dans Chromium isolé, sans accès réseau.
// --export recrée les itinéraires d'après les mêmes chemins SVG que les profils.
// --autonome ajoute un contrôle séparé du fichier tout-en-un.
"use strict";
const fs = require("node:fs"),
  path = require("node:path"),
  { pathToFileURL } = require("node:url");
const assert = require("node:assert/strict"),
  { chromium } = require("playwright-core");
const root = path.resolve(__dirname, ".."),
  out = (n) => path.join(root, n);
const arg = (x) => process.argv.includes(x);
const { abs, round, hypot } = Math;
const near = (x, y, n, label) => assert(Number.isFinite(x) && abs(x - y) <= n, `${label} · ${x} / ${y}`);
async function run(browser, portable = false) {
  const name = portable ? "Aincrad-01.html" : "index.html",
    href = pathToFileURL(out(name)).href;
  const p = await browser.newPage({
    viewport: { width: 1512, height: 946 },
    acceptDownloads: true,
    reducedMotion: "reduce",
    locale: "fr-FR",
  });
  p.setDefaultTimeout(16000);
  const errors = [],
    outside = [];
  p.on("pageerror", (e) => errors.push(e.message))
    .on("requestfailed", (q) => errors.push(q.url().slice(0, 105)))
    .on("console", (m) => {
      if (m.type() === "error") errors.push(m.text().slice(0, 130));
    })
    .on("request", (q) => {
      const url = q.url();
      if (
        !url.startsWith("blob:") &&
        !url.startsWith("data:") &&
        !url.startsWith(portable ? href : href.slice(0, -name.length))
      )
        outside.push(url.slice(0, 130));
    });
  await p.context().setOffline(true);
  const ev = (fn, v) => p.evaluate(fn, v),
    go = (hash = "") => p.goto(href + (hash ? "#" + hash : ""));
  const act = (key, k) => `[data-act="${key}"]${k == null ? "" : `[data-id="${k}"]`}:visible`;
  const click = (q) => p.locator(q).first().click(),
    button = (a, k) => click(act(a, k)),
    press = (k) => p.keyboard.press(k);
  const mode = (k) => click(`[data-mode="${k}"]`),
    size = (width, height) => p.setViewportSize({ width, height });
  const title = () => p.locator("#content h1").textContent();
  const settle = () =>
    ev(() => new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(() => done(true)))));
  const shot = async (n) => {
    if (arg("--vues") && !portable) {
      await settle();
      await p.waitForTimeout(650);
      await p.screenshot({ path: out(n + ".jpg"), quality: 90, animations: "disabled" });
    }
  };
  const download = async (a, k) => {
    const [d] = await Promise.all([p.waitForEvent("download"), button(a, k)]);
    const content = fs.readFileSync(await d.path(), "utf8");
    await d.delete();
    return content;
  };
  const clean = async () => {
    assert.deepEqual(errors, [], "Erreurs de navigation · " + errors.slice(0, 3));
    assert.deepEqual(outside, [], "Accès non local · " + outside.slice(0, 3));
    let problems = await ev(() =>
      ["body", "#content", "#modal"]
        .map((k) => document.querySelector(k))
        .filter((o) => o.clientWidth && o.scrollWidth > o.clientWidth + 1)
        .map((o) => [o.id, o.scrollWidth, o.clientWidth]),
    );
    assert.deepEqual(problems, [], "Débordement de la page · " + JSON.stringify(problems));
  };
  console.log("Contrôle hors ligne", name);
  await go();
  assert.equal(await title(), "Premier plateau");
  await shot("lecteur");
  assert.equal(await ev(() => Object.keys(window.COMPACT || {}).length), portable ? 219 : 0);
  await clean();
  if (!portable) {
    let batch = await ev(async () => {
      let errors = [],
        stats = {},
        R = document.querySelector("#content"),
        M = document.querySelector("#modal");
      let fire = (act, id = "") => {
        let b = document.createElement("button");
        b.dataset.act = act;
        b.dataset.id = id;
        b.hidden = true;
        document.body.appendChild(b);
        b.click();
        b.remove();
      };
      let check = (node, k) => {
        if (node.textContent.match(/NaN|undefined|[0-9]null|object Object/)) errors.push([k, "texte"]);
        if (node.scrollWidth > node.clientWidth + 1 && node.clientWidth)
          errors.push([k, "largeur", node.scrollWidth, node.clientWidth]);
      };
      for (let q of ATLAS.lieux) {
        fire("go", q.id);
        if (R.querySelector("h1")?.innerText !== q.titre) errors.push(q.id);
        check(R, q.id);
      }
      fire("home");
      fire("find");
      stats.sites = M.querySelectorAll(".result").length;
      fire("close");
      fire("sources");
      for (let k of ["lectures", "cotes", "fans", "sources"]) {
        fire("filter", k);
        stats[k] = M.querySelectorAll(".result").length;
        let ids = Array.from(M.querySelectorAll(".result")).map((q) => q.dataset.id);
        for (let id of ids) {
          fire("ref", id);
          check(M, id);
          if (M.innerText.includes("ne figure pas dans")) errors.push([id, "manque"]);
          fire("back-modal");
        }
      }
      fire("close");
      fire("plans");
      stats.plans = Object.keys(PLANS).length;
      for (let k of Object.keys(PLANS)) {
        fire("plan", k);
        check(M, k);
        let t = [...M.querySelectorAll(".plate svg text")].map((e) => [e, e.getBoundingClientRect()]);
        for (let [n, [e, r]] of t.entries()) {
          let p = M.querySelector(".plate svg").getBoundingClientRect();
          if (r.right > p.right - 5 || r.left < p.left + 5) errors.push([k, "deborde", e.textContent]);
          for (let [f, b] of t.slice(n + 1))
            if (r.right > b.left - 1 && r.left < b.right + 1 && r.bottom > b.top - 1 && r.top < b.bottom + 1)
              errors.push([k, e.textContent, f.textContent]);
        }
      }
      fire("close");
      fire("gallery");
      stats.gallery = M.querySelectorAll(".grid button").length;
      for (let b of M.querySelectorAll(".grid button")) {
        b.click();
        check(document.querySelector("#picture"), b.dataset.id);
        fire("hide-picture");
      }
      fire("close");
      fire("home");
      return { errors, stats };
    });
    assert.deepEqual(batch.errors, []);
    assert.deepEqual(batch.stats, {
      sites: 122,
      lectures: 84,
      cotes: 20,
      fans: 5,
      sources: 85,
      plans: 16,
      gallery: 32,
    });
    console.log("Fiches, renvois, plans et images", batch.stats);
    await clean();
  }
  const tests = await ev((full) => {
    const A = ATLAS,
      { routes, images } = contenuAtlas(A);
    const scope = Object.fromEntries(A.pistes.map((q) => [q.id, q]));
    const traces = RELIEF.exporter(A, routes);
    const faults = [];
    for (const [id, r] of Object.entries(routes)) {
      if (id === "all") continue;
      if (RELIEF.sections(r).length !== 1) faults.push(id + " · chemin discontinu");
      if (r.steps.some((k) => !A.lieux.some((q) => q.id === k))) faults.push(id + " · étape absente");
      let prior;
      for (let [i, c] of r.courbes.entries()) {
        const n = c.getTotalLength(),
          a = c.getPointAtLength(0),
          b = c.getPointAtLength(n);
        if (prior && Math.hypot(prior.x - a.x, prior.y - a.y) > 0.03)
          faults.push(id + " · pas de jonction " + i);
        prior = b;
      }
    }
    for (const [id, x] of Object.entries(images))
      if (x.slice(5).some((n) => !A.lectures[n - 1])) faults.push(id + " · appui manquant");
    for (const site of A.lieux) if (!images[site.vue]) faults.push(site.id + " · décor manquant");
    for (const t of Object.values(A.interieurs)) if (!images[t.view]) faults.push(t.key + " · décor manquant");
    if (full) {
      const { nearby } = indexEmprises(A);
      const shapes = {};
      for (const q of A.pistes) {
        const t = document.createElementNS("http://www.w3.org/2000/svg", "path");
        t.setAttribute("d", q.d);
        shapes[q.id] = t;
        if (q.link) continue;
        const length = t.getTotalLength(),
          count = Math.ceil(length / 0.75);
        for (let i = 0; i <= count; i++) {
          let { x, y } = t.getPointAtLength((length * i) / count);
          for (const v of nearby(x, y, q.width / 2)) {
            if (
              v.type === "arbre" ||
              (v.type === "porte" && ["ouest", "direct", "est"].includes(q.id) && i * 0.75 < 68) ||
              (v.type === "pont-suspendu" && q.id === "ferme")
            )
              continue;
            let dx = x - v.x,
              dy = y - v.y;
            let a = Math.abs(dx * v.C + dy * v.S) - v.w / 2,
              b = Math.abs(dy * v.C - dx * v.S) - v.h / 2;
            if (
              (v.round ? Math.hypot(dx, dy) - v.w / 2 : Math.hypot(Math.max(0, a), Math.max(0, b))) <
              q.width / 2
            )
              faults.push(q.id + " · emprise E" + v.id);
          }
        }
      }
      for (const [parent, branch, last] of [
        ["nord-bois", "pommiers", 0],
        ["nord-bois", "pommiers", 1],
        ["tour", "clair", 0],
        ["sortie", "est-raccord", 1],
        ["ouest", "pente", 0],
        ["ouest", "traverse", 0],
        ["est", "traverse", 1],
        ["est", "quai", 0],
        ["pente", "peche", 0],
        ["districts", "armurerie", 0],
      ]) {
        const u = shapes[parent],
          t = shapes[branch],
          s = t.getPointAtLength(last ? t.getTotalLength() : 0);
        const dist = (d) => {
          let b = u.getPointAtLength(d);
          return Math.hypot(s.x - b.x, s.y - b.y);
        };
        const n = u.getTotalLength();
        let i0 = 0,
          m = Infinity;
        for (let i = 0; i <= n; i += 2) {
          let v = dist(i);
          if (v < m) {
            m = v;
            i0 = i;
          }
        }
        for (let i = i0 - 2; i < i0 + 2; i += 0.013) m = Math.min(m, dist(i));
        if (m > 0.035) faults.push(`${parent} / ${branch} · ${m} m`);
      }
    }
    return {
      faults: [...new Set(faults)],
      traces,
      missing: Object.keys(scope).filter((k) => !traces.troncons[k]),
    };
  }, !portable);
  assert.deepEqual(tests.faults, []);
  assert.deepEqual(tests.missing, []);
  const { circuits, troncons } = tests.traces;
  assert.equal(Object.keys(circuits).length, 16);
  assert.equal(Object.keys(troncons).length, 26);
  assert(
    circuits.centre.longueur_m < circuits.est.longueur_m && circuits.est.longueur_m < circuits.ouest.longueur_m,
  );
  for (let [id, c] of Object.entries(circuits)) {
    let prev = null,
      total = 0;
    for (let k of c.troncons) {
      let data = troncons[k];
      total += data.longueur_m;
      for (let [i, p] of data.points.entries()) {
        assert(p.every(Number.isFinite), k + " · point invalide");
        if (i === 0 && prev) {
          near(hypot(p[1] - prev[1], p[2] - prev[2]), 0, 0.04, k + " · continuité plane");
          near(p[3], prev[3], 0.03, k + " · continuité verticale");
        }
        if (i > 0) assert(p[0] > prev[0] && p[0] - prev[0] <= 5.001, k + " · pas");
        prev = p;
      }
    }
    near(total, c.longueur_m, 0.005, id);
  }
  for (let [d, x, y, z] of troncons.ferme.points)
    if (d >= 17 && d <= 63) near(z, 13.4, 0.001, "Tablier de Tolbana");
  const readout = out("donnees/itineraires.json");
  if (arg("--export") && !portable) fs.writeFileSync(readout, JSON.stringify(tests.traces, null, 2) + "\n");
  const stored = JSON.parse(fs.readFileSync(readout, "utf8"));
  for (const [id, v] of Object.entries(troncons)) {
    assert.equal(v.d, stored.troncons[id].d, id + " · tracé exporté");
    near(v.longueur_m, stored.troncons[id].longueur_m, 0.5, id + " · longueur exportée");
  }
  console.log("16 itinéraires, 26 tronçons, aller et retour des données");
  await button("home");
  await settle();
  await click("#plus");
  await settle();
  assert.notEqual(await p.locator("#zoom").textContent(), "×1");
  await click("#minus");
  await press("0");
  await press("r");
  await press("l");
  assert.equal(await p.locator(".controls [data-act=sunset]").getAttribute("aria-pressed"), "true");
  await press("l");
  await press("r");
  await press("m");
  const rect = await p.locator("#ground").boundingBox();
  for (let x of [-80, 80]) await p.mouse.click(rect.x + rect.width / 2 + x, rect.y + rect.height / 2);
  assert((await p.locator("#measure").innerText()).includes("2 pts"));
  await press("Backspace");
  await button("clear");
  await press("Escape");
  await click("#layers [data-layer=f]");
  await click("#layers [data-layer=x]");
  assert.equal(await p.locator(".controls [data-act=sunset]").isDisabled(), true);
  await click("#layers [data-layer=x]");
  await click("#layers [data-layer=f]");
  await press("/");
  await p.fill("#query", "はじまりの街");
  await press("Enter");
  assert.equal(await title(), "Cité du Départ");
  assert((await p.locator("#content").innerText()).includes("15,71"));
  await button("ref", "C008");
  assert((await p.locator("#modal").innerText()).includes("20 %"));
  await button("close");
  await button("home");
  await button("go", "place");
  await settle();
  await button("picture");
  await press("ArrowRight");
  await press("Escape");
  await button("plans");
  await button("plan", "galeries");
  await button("enlarge");
  const svg = await download("saveplan", "galeries");
  assert(svg.includes("<svg") && svg.includes("</svg>"));
  await button("close");
  await mode("route");
  await button("route", "ouest");
  const routeData = JSON.parse(await download("savepath", "ouest"));
  assert.deepEqual(Object.keys(routeData.circuits), ["ouest"]);
  assert.deepEqual(routeData.troncons.roche, troncons.roche);
  await button("inner", "grotte");
  await settle();
  await shot("grotte");
  await button("spot", "5");
  await button("surface");
  assert((await title()).includes("Horunka"));
  await button("route", "all");
  await button("route", "bourg");
  assert((await p.locator("#content").innerText()).includes("tablier"));
  await button("home");
  await button("plans");
  await button("inner", "tour-01");
  await button("inner", "tour-02");
  await p.locator("#towerLevel").selectOption("tour-20");
  assert((await title()).includes("20"));
  await shot("tour");
  await button("spot", "3");
  await button("surface");
  await mode("height");
  await p.locator("#curves").uncheck();
  await settle();
  await mode("conf");
  await settle();
  await button("home");
  await settle();
  await press("b");
  await settle();
  assert.equal(await title(), "Restaurant d’Horunka");
  const num = await ev(() => indexEmprises(ATLAS).items.find((q) => q.type === "horunka-restaurant").id);
  assert(p.url().endsWith("#emprise:" + num));
  await button("fitzone");
  await settle();
  await shot("emprises");
  await button("extractsize", "100");
  const data = JSON.parse(await download("extract"));
  assert.equal(data.cadre.cote, 100);
  assert.equal(data.format, "aincrad.zone/1");
  const resto = data.objets.find((q) => q.id === data.cadre.objet);
  assert.equal(resto.largeur, 21);
  assert.equal(resto.profondeur, 11);
  assert(data.reperes.some((q) => q.id === "restaurant"));
  assert(data.objets.every((q) => abs(q.x - data.cadre.x) <= 50 && abs(q.y - data.cadre.y) <= 50));
  assert.equal(data.terrain.z_m.length, data.terrain.lignes);
  assert(data.terrain.z_m.every((row) => row.length === data.terrain.colonnes && row.every(Number.isFinite)));
  await button("fitobject");
  await settle();
  await p.mouse.click(rect.x + rect.width / 2, rect.y + rect.height / 2 + 2);
  await p.waitForTimeout(360);
  assert.equal(await title(), "Restaurant d’Horunka");
  await press("b");
  await mode("map");
  await click("[data-act=gallery]");
  await click("#modal " + act("picture", "profondeurs2"));
  await press("Escape");
  await button("close");
  await clean();
  await size(390, 844);
  await press("0");
  await settle();
  await go("interieur:ruines");
  await settle();
  await clean();
  await go("interieur:tour-07");
  await settle();
  assert((await title()).includes("7"));
  await button("surface");
  await button("expand");
  await settle();
  await clean();
  await press("Escape");
  await press("0");
  await press("/");
  await p.fill("#query", "rezeru");
  await press("Enter");
  assert.equal(await title(), "Rēzeru");
  await button("expand");
  await clean();
  await press("Escape");
  await press("p");
  await button("plan", "grotte");
  await clean();
  await button("close");
  await size(844, 390);
  await press("0");
  await settle();
  await press("b");
  await clean();
  await p.close();
  console.log(name, "· navigation, mesures, exports, téléphone, paysage et absence de réseau vérifiés.");
}
async function main() {
  const browser = await chromium.launch({
    headless: true,
    executablePath: process.env.AINCRAD_CHROME || undefined,
    args: ["--disable-gpu", "--no-first-run"],
  });
  try {
    await run(browser);
    if (arg("--autonome")) await run(browser, true);
  } finally {
    await browser.close();
  }
}
main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
