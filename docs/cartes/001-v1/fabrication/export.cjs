const fs = require("node:fs"),
  zlib = require("node:zlib");
fs.mkdirSync("v1/donnees", { recursive: true });
const output = (file, src) => fs.writeFileSync("v1/donnees/" + file, src);
const load = (name) => fs.readFileSync(name, "utf8").trim().split(/\r?\n/);
const veg = fs.readFileSync("futaie.csv");
output("futaie.csv.gz", zlib.gzipSync(veg, { level: 9 }));
const agglomerations = [...load("cite.csv"), ...load("campagne.csv")];
const rows = agglomerations
  .map((s) => s.split(","))
  .map(([kind, x, y, u, v, a]) => [kind, +x, +y, +u, +v, +a]);
const report = {};
for (const [kind] of rows) report[kind] = (report[kind] || 0) + 1;
console.log("placements", report, "arbres hors les murs", load("futaie.csv").length - 1);
output(
  "implantations.csv",
  "type,x_est_m,y_sud_m,largeur_m,profondeur_m,angle_horaire_deg\n" + agglomerations.join("\n") + "\n",
);
let { rim, roads } = JSON.parse(fs.readFileSync("axes.json", "utf8"));
const names = [
  "Porte nord-ouest • Horunka • grotte",
  "Sortie haute • vers le bassin nord",
  "Porte nord-est • Medai • ruines • Tolbana • tour",
  "Traverse des prés",
  "Piste de Rēzeru",
  "Sente près des lacs",
  "Pâture orientale",
  "Porte nord • Rata • marais • canyon",
  "Verger d’Horunka",
];
const ground = ([u, v]) => [Math.round((u - 626) / 0.012) / 10, Math.round((v - 606) / 0.012) / 10];
const obj = {
  unite: "m",
  x: "est",
  y: "sud",
  statut: "Hypothèses de dessin V1, courbes quadratiques à points médians",
  bord: rim.map(ground),
  pistes: roads.map((rr, i) => ({ libelle: names[i], points: rr.map(ground) })),
};
output("chemins.json", JSON.stringify(obj, null, 2) + "\n");
const R = 5000,
  r = 2852.05096,
  d = 4200,
  a = (R * R + d * d - r * r) / (2 * d),
  w = Math.sqrt(R * R - a * a),
  surface = R * R * Math.acos(a / R) + r * r * Math.acos((d - a) / r) - w * d;
console.log("surface km²", surface / 1e6, "fraction du disque", surface / (Math.PI * R * R));
if (
  Math.abs(surface / (Math.PI * R * R) - 0.2) > 0.00001 ||
  report.porte !== 3 ||
  roads.length !== 9 ||
  rows.some((l) => l.length !== 6 || !l.slice(1).every(Number.isFinite))
)
  throw Error("géométrie inattendue");
