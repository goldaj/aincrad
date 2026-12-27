#!/usr/bin/env node
// Construire une étude autonome ou réexporter son GLB sans navigateur.
"use strict";
const path = require("node:path"),
  fs = require("node:fs");
const { parseArgs } = require("node:util");
const { createHash } = require("node:crypto");
const { ouvrir, mailler, exporter } = require("./terrain/geometrie.js");
const lire = (f) => fs.readFileSync(f, "utf8").replace(/\r\n/g, "\n");
const sha256 = (b) => createHash("sha256").update(b).digest("hex");
const vue = (f) => lire(path.join(__dirname, "vues", f)).trim();
const deposer = (nom, bytes) => {
  fs.mkdirSync(path.dirname(nom), { recursive: true });
  fs.writeFileSync(nom, bytes);
  console.log(nom, "·", fs.statSync(nom).size, "octets");
};
function jsonJS(file, variable) {
  const txt = lire(file).trim();
  const marque = "window." + variable + "=";
  const i = txt.indexOf(marque);
  if (i < 0 || !txt.endsWith(";")) throw Error("Données de carte incompatibles · " + file);
  return JSON.parse(txt.slice(i + marque.length, -1));
}
function embarque(file) {
  const page = lire(file);
  const bloc = page.match(/<script type="application\/json" id="terrain">([^<]+)<\/script>/);
  if (!bloc) throw Error("Étude de terrain absente de la page");
  const a = JSON.parse(bloc[1]);
  if (
    a.format !== "aincrad.vue-terrain/1" ||
    sha256(Buffer.from(a.fond, "base64")) !== a.empreintes.jpeg ||
    sha256(JSON.stringify(a.mnt)) !== a.empreintes.mnt
  )
    throw Error("Texture ou données altérées");
  return a;
}
async function preparer(racine) {
  const at = (nom) => path.join(racine, nom);
  const cfg = JSON.parse(lire(at("atelier.json")));
  const mnt = jsonJS(at("donnees/hauteurs.js"), "MNT");
  const atlas = jsonJS(at("donnees/atlas.js"), "ATLAS");
  if (
    cfg.format !== "aincrad.plateau/1" ||
    atlas.rayon !== mnt.rayon ||
    mnt.zero !== cfg.relief.zero_cm ||
    mnt.pas !== cfg.relief.pas
  )
    throw Error("Édition ou échelle incompatible");
  const tirage = at("aincrad-" + cfg.edition + ".webp");
  const sharp = require(require.resolve("sharp", { paths: [at("fabrication")] }));
  sharp.cache(false);
  sharp.concurrency(2);
  const image = sharp(tirage);
  const md = await image.metadata();
  if (md.width !== md.height || md.width !== atlas.emprise)
    throw Error("Le tirage doit couvrir toute l’emprise, marge comprise, à 1 px par mètre");
  const jpeg = await image
    .resize(4096, 4096, { kernel: "lanczos3" })
    .removeAlpha()
    .jpeg({ quality: 90, chromaSubsampling: "4:4:4", mozjpeg: true })
    .toBuffer();
  const lieux = atlas.lieux.map(
    ({ id, titre, genre, x, y, min, preuves, fans, fait, choix, lecture, chapitre }) => ({
      id,
      titre,
      genre,
      x,
      y,
      min,
      preuves,
      fans,
      fait,
      choix,
      lecture,
      chapitre,
    }),
  );
  return {
    format: "aincrad.vue-terrain/1",
    edition: cfg.edition,
    etage: cfg.etage,
    titre: lieux.find((q) => q.id === "plateau").titre,
    largeur: atlas.emprise,
    registre: cfg.registre,
    lieux,
    mnt,
    empreintes: {
      jpeg: sha256(jpeg),
      mnt: sha256(JSON.stringify(mnt)),
      tirage: sha256(fs.readFileSync(tirage)),
    },
    fond: jpeg.toString("base64"),
  };
}
function html(d) {
  const contenu = {
    "@STYLE@": vue("base.css") + "\n" + vue("terrain.css"),
    "@DONNEES@": JSON.stringify(d)
      .replaceAll("<", "\\u003c")
      .replaceAll(">", "\\u003e")
      .replaceAll("&", "\\u0026"),
    "@LOGIQUE@": [
      vue("integration.js"),
      lire(path.join(__dirname, "terrain", "geometrie.js")).trim(),
      vue("terrain-gl.js"),
      vue("terrain.js"),
    ].join("\n"),
  };
  let s = vue("terrain.html");
  for (const [cle, val] of Object.entries(contenu)) {
    if (s.split(cle).length !== 2) throw Error("Balise de page manquante ou répétée " + cle);
    s = s.replace(cle, () => val);
  }
  return s + "\n";
}
async function cli() {
  const { values: v } = parseArgs({
    options: {
      carte: { type: "string" },
      depuis: { type: "string" },
      sortie: { type: "string" },
      vue: { type: "string" },
      help: { type: "boolean", short: "h" },
    },
  });
  if (v.help) {
    console.log(
      "node outils/terrain.cjs [--carte dossier | --depuis terrain.html] [--vue etude.html] [--sortie terrain.glb]",
    );
    return;
  }
  if (
    (v.depuis && v.carte) ||
    (!v.vue && !v.sortie) ||
    (v.vue && !/\.html$/i.test(v.vue)) ||
    (v.sortie && !/\.glb$/i.test(v.sortie))
  )
    throw Error("Entrée de carte ou de page puis destination .html ou .glb attendue. Consulter --help.");
  const a = v.depuis
    ? embarque(v.depuis)
    : await preparer(path.resolve(v.carte || path.join(__dirname, "../docs/cartes/001-v2")));
  if (v.vue) deposer(v.vue, html(a));
  if (v.sortie) {
    const g = ouvrir(a),
      m = mailler(g);
    deposer(v.sortie, exporter(g, m));
    console.log(m.valides, "nœuds et", m.nv - m.valides, "intersections ·", m.ni / 3, "triangles");
  }
}
if (require.main === module)
  cli().catch((e) => {
    console.error(e.message);
    process.exitCode = 1;
  });
module.exports = { embarque, preparer, html };
