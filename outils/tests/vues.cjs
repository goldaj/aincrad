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
  console.log("Tour · 20 SVG validés, commandes, sources,  6 formats");
}

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.AINCRAD_CHROME || undefined,
    headless: true,
    args: ["--disable-gpu", "--no-first-run", "--no-default-browser-check"],
  });
  try {
    await controles(browser, "tour", tour);
  } finally {
    await browser.close();
  }
})().catch((err) => {
  console.error(err);
  process.exitCode = 1;
});
