// Contrôle indépendant de la sélection des lots. Vérifie également les venelles
// secondaires et les garde-corps. La couronne d’un arbre peut avancer au-dessus
// de la voie. Un tronc de réserve de 35 cm de rayon doit rester en dehors.
const fs = require("node:fs"),
  path = require("node:path");
const { abs, min, max, hypot, sin, cos, ceil, PI } = Math;
const { R, curves, aplat } = require("./geographie.cjs"),
  { plans, rues, separes } = require("./bourgs.cjs");
function sondes() {
  let sections = [];
  for (const [j, l] of [...curves, ...rues].entries()) {
    const points = aplat(l.d);
    for (let i = 1; i < points.length; i++) {
      const [x, y] = points[i - 1],
        [u, v] = points[i],
        w = l.width * (l.id?.startsWith("sud") || l.bourg || l.kind === "ville" ? 0.565 : 0.58);
      let n = ceil(hypot(u - x, v - y) / 0.32);
      for (let k = 0; k <= n; k++) {
        let f = k / n;
        sections.push([x + (u - x) * f, y + (v - y) * f, w, l.id || "rue" + (j - curves.length + 1)]);
      }
    }
  }
  return sections;
}
function verifier(sites, points = sondes()) {
  const m = new Map(),
    reports = [];
  const id = (x, y) => Math.floor(x / 50) * 1000 + Math.floor(y / 50);
  for (const [x, y, w, ref] of points) {
    const c = id(x, y);
    if (!m.has(c)) m.set(c, []);
    m.get(c).push([x, y, w, ref]);
  }
  for (const o of sites) {
    const { x, y, w, h, ang, type } = o;
    if (
      [
        "portail",
        "pont-roche",
        "escalier",
        "tour",
        "palier",
        "portique",
        "seuil",
        "dallage",
        "passage",
      ].includes(type)
    )
      continue;
    const c = cos(ang),
      s = sin(ang),
      radius = hypot(w, h) / 2 + 7;
    const seen = new Set();
    for (let l = x - radius; l <= x + radius + 50; l += 50)
      for (let k = y - radius; k <= y + radius + 50; k += 50) {
        for (const [u, v, r, ref] of m.get(id(l, k)) || []) {
          const a = u - x,
            b = v - y;
          if (abs(a) > radius || abs(b) > radius || seen.has(ref)) continue;
          const d =
            type === "arbre"
              ? hypot(a, b) - 0.35
              : hypot(max(0, abs(a * c + b * s) - w / 2), max(0, abs(b * c - a * s) - h / 2));
          if (d < r + 0.17) {
            reports.push([ref, type, round(x), round(y), round(u), round(v)]);
            seen.add(ref);
          }
        }
      }
  }
  return reports;
}
const round = (x) => +x.toFixed(1);
function bati() {
  let items = [];
  for (const q of plans) {
    q.liste.forEach((v, i) => {
      const hit = q.liste.slice(0, i).filter((u) => !separes(v, u, 0.05));
      if (hit.length) throw Error("Chevauchement à " + q.id + " " + [v.type, round(v.x), round(v.y)]);
      items.push({ ...v, x: v.x + q.x0, y: v.y + q.y0 });
    });
  }
  return items;
}
// Le registre des houppiers contient seulement les arbres du paysage.
// Le rayon de contrôle de 35 cm est indépendant de la taille de leur couronne.
function* arbres() {
  const zlib = require("node:zlib");
  const contenu = zlib
    .gunzipSync(fs.readFileSync(path.join(__dirname, "../donnees/foret.csv.gz")))
    .toString("utf8")
    .trimEnd();
  const vues = new Set();
  let n = 0;
  for (const s of contenu.split(/\r?\n/).slice(1)) {
    const [x, y, r, k] = s.split(",").map(Number);
    const cle = Math.round(x * 10) * 100001 + Math.round(y * 10);
    if (!(hypot(x, y) < R && r > 0 && Number.isInteger(k) && k >= 0 && k < 96) || vues.has(cle))
      throw Error("Arbre dupliqué ou incohérent " + s);
    vues.add(cle);
    n++;
    yield { x, y, w: 0.7, h: 0.7, type: "arbre", ang: 0 };
  }
  const attendu = JSON.parse(
    fs.readFileSync(path.join(__dirname, "../donnees/traces.json"), "utf8"),
  ).arbres_hors_villes;
  if (n !== attendu) throw Error("Nombre de couronnes");
  console.log(n, "centres d’arbres du paysage contrôlés sur les mêmes voies.");
}
if (require.main === module) {
  const pp = sondes(),
    f = path.join(__dirname, "../donnees/implantations.csv");
  let items = bati();
  if (fs.existsSync(f) && !process.argv.includes("--bourgs"))
    items = fs
      .readFileSync(f, "utf8")
      .trim()
      .split(/\r?\n/)
      .slice(1)
      .map((l) => {
        const [type, x, y, w, h, a] = l.split(",");
        return { type, x: +x, y: +y, w: +w, h: +h, ang: (+a * PI) / 180 };
      });
  const errors = verifier(items, pp);
  if (!process.argv.includes("--bourgs")) errors.push(...verifier(arbres(), pp));
  console.log(items.length, "emprises et", pp.length, "sondes", errors.length, "conflits");
  if (errors.length) {
    console.log(errors.slice(0, 48));
    process.exitCode = 1;
  }
}
module.exports = { sondes, verifier, bati };
