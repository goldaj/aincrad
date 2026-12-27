// Exécuter avec Node.js 24 depuis n'importe quel répertoire. Aucune connexion réseau.
"use strict";
const fs = require("node:fs"),
  path = require("node:path"),
  zlib = require("node:zlib"),
  vm = require("node:vm");
const assert = require("node:assert/strict");
const sharp = require("sharp");
const { PLANS, schema } = require("../plans.js");
const { interiors } = require("./interieurs.cjs");
const { indexEmprises } = require("../releves.js");
const { R, CY, CR, side, sites, curves } = require("./geographie.cjs");
const { hypot, abs, min, max, acos, sqrt, PI, ceil } = Math;
const root = path.resolve(__dirname, ".."),
  file = (name) => path.join(root, name),
  buffer = (name) => fs.readFileSync(file(name)),
  text = (name) => buffer(name).toString("utf8").replace(/\r\n/g, "\n");
const same = (a, b, k) => assert.equal(JSON.stringify(a) === JSON.stringify(b), true, k);
const near = (x, y, tol, msg) => assert(Number.isFinite(x) && Math.abs(x - y) <= tol, `${msg} · ${x} / ${y}`);
const box = { atob, window: {} };
for (const name of ["donnees/atlas.js", "donnees/hauteurs.js", "relief.js", "coupes.js"])
  vm.runInNewContext(text(name), box, { filename: name });
const { ATLAS: A, MNT, RELIEF } = box.window;
const { alt } = RELIEF;
const site = Object.fromEntries(A.lieux.map((x) => [x.id, x]));
const count = (o, n, k) => assert.equal(Object.keys(o).length, n, k);
const exists = (o, k) => assert(Object.hasOwn(o, k), "Renvoi manquant · " + k);
const sources = (s) =>
  s
    .split(" ")
    .filter(Boolean)
    .forEach((id) => exists(A.sources, id));
const preuve = (i) => assert(A.lectures[i - 1], "Lecture manquante · L" + i);
const distance = (a, b) => hypot(a[0] - b[0], a[1] - b[1]);
function corpus() {
  count(site, 122, "Lieux");
  count(A.sources, 85, "Sources");
  count(A.fans, 5, "Emprunts");
  count(A.cotes, 20, "Mesures");
  count(A.lectures.filter(Boolean), 84, "Lectures");
  count(PLANS, 16, "Planches");
  assert(!("ecarts" in A || "signaux" in A), "Les archives de variantes sont distinctes du lecteur");
  assert.equal(site.cite.preuves[0], 1);
  same(site.cite.cotes, ["C008"], "Seule emprise retenue");
  assert.equal(A.cotes.C008.origine, "SAO traduit");
  assert.equal(A.cotes.C008.valeur_1, "20");
  assert.equal(A.lectures[0].ensemble, "Série principale SAO");
  for (const n of [20, 54, 60, 76, 88, 96, 97]) assert.equal(A.lectures[n - 1], null);
  for (const q of A.lieux) {
    const k = q.id;
    assert(!q.ecarts && q.choix && q.r > 0 && q.z >= 1 && q.z <= 210, k);
    assert(hypot(q.x, q.y) <= R && Number.isFinite(alt(q.x, q.y)), k + " hors du disque");
    assert(q.notes.length === 2 && q.notes.every((v) => v >= 0 && v <= 100 && v % 5 === 0), k);
    if (q.plan) exists(PLANS, q.plan);
    if (q.genre === "o") assert(q.preuves.length && q.fait, k);
    if (q.genre === "f") assert(q.fans.length && q.lecture, k);
    q.preuves.forEach(preuve);
    q.fans.forEach((id) => exists(A.fans, id));
    q.cotes.forEach((id) => exists(A.cotes, id));
    assert(fs.existsSync(file("vues/" + q.vue.slice(0, -1) + ".webp")), k);
  }
  for (const [k, q] of Object.entries(PLANS)) {
    const svg = schema(k);
    assert(svg.includes("<svg") && !/NaN|undefined|<script/.test(svg), k);
    q.preuves.forEach(preuve);
    q.ids.forEach((id) => exists(site, id));
  }
  for (const table of [A.noms, A.cotes, A.lectures.filter(Boolean)])
    for (const q of Object.values(table)) sources(q.sources);
  for (const q of Object.values(A.fans)) sources(q.sources_fans);
  for (const [genre, n] of Object.entries({ o: 105, f: 7, x: 10 }))
    count(
      A.lieux.filter((q) => q.genre === genre),
      n,
      genre,
    );
  for (const [nom, n] of [
    ["reperes", 122],
    ["lectures", 147],
  ])
    assert.equal(
      text("donnees/" + nom + ".csv")
        .trimEnd()
        .split("\n").length,
      n + 1,
      nom,
    );
  console.log(
    "122 lieux, 16 planches, 84 passages, 20 cotes, 5 contributions, 85 références. Renvois vérifiés.",
  );
}
function terrain() {
  const { n: N, pas, zero } = MNT;
  assert.equal(N, 1001);
  assert.equal(pas, 10);
  assert.equal(zero, 6400);
  const png = buffer("donnees/hauteurs.png"),
    raw = zlib.gunzipSync(buffer("donnees/hauteurs.r16.gz"));
  assert.equal(raw.length, N * N * 2);
  assert.equal(png.readUInt32BE(16), N);
  assert.equal(png.readUInt32BE(20), N);
  assert.equal(png[24], 16);
  assert.equal(png[25], 0);
  let parts = [];
  for (let i = 8; i < png.length;) {
    let n = png.readUInt32BE(i),
      k = png.toString("ascii", i + 4, i + 8),
      p = png.subarray(i + 4, i + 8 + n);
    assert.equal(zlib.crc32(p), png.readUInt32BE(i + 8 + n), k);
    if (k === "IDAT") parts.push(p.subarray(4));
    i += n + 12;
  }
  const pixels = zlib.inflateSync(Buffer.concat(parts));
  assert.equal(pixels.length, raw.length + N);
  let valid = 0,
    low = Infinity,
    high = -Infinity;
  for (let j = 0; j < N; j++) {
    assert.equal(pixels[j * (2 * N + 1)], 0);
    for (let i = 0; i < N; i++) {
      let x = i * pas - R,
        y = j * pas - R,
        k = (i + j * N) * 2;
      let h = raw.readUInt16LE(k);
      if (pixels.readUInt16BE(k + j + 1) !== h) assert.fail("PNG / R16 à " + k);
      if (!h) {
        if (x * x + y * y <= R * R) assert.fail("Trou dans le disque");
        continue;
      }
      if (x * x + y * y > R * R || alt(x, y) !== (h - zero) / 100) assert.fail("Terrain JS / R16 à " + k);
      valid++;
      low = min(low, h);
      high = max(high, h);
    }
  }
  assert.equal(valid, 785349);
  assert.equal((low - zero) / 100, MNT.minimum);
  assert.equal((high - zero) / 100, MNT.maximum);
  assert(MNT.maximum < 100);
  assert(Number.isNaN(alt(R + 1, 0)));
  near(alt(...sites.tour), 0, 0.01, "Pied de tour");
  near(alt(...sites.tolbana), 13.4, 0.01, "Terrasse de Tolbana");
  console.log(
    "Terrain · " +
      valid +
      " points, de " +
      MNT.minimum +
      " à " +
      MNT.maximum +
      " m. PNG, R16 et lecture JS identiques.",
  );
}
function geometry() {
  assert.equal(A.rayon, R);
  assert.equal(A.emprise, side);
  const d = CY,
    r = CR;
  const area =
    R * R * acos((d * d + R * R - r * r) / (2 * d * R)) +
    r * r * acos((d * d + r * r - R * R) / (2 * d * r)) -
    0.5 * sqrt((-d + R + r) * (d + R - r) * (d - R + r) * (d + R + r));
  near(area / (PI * R * R), 0.2, 1e-7, "Part de la Cité");
  assert(CY + CR >= R && CY - CR > 0, "Pointe sud");
  for (let k of ["pno", "pn", "pne"]) near(hypot(site[k].x, site[k].y - CY), CR, 1, k);
  const shapes = text("donnees/implantations.csv")
    .trimEnd()
    .split("\n")
    .slice(1)
    .map((l) => l.split(","));
  assert.equal(shapes.length, A.implantations);
  count(shapes, 22760, "Objets");
  count(
    shapes.filter((r) => r[0].startsWith("horunka-")),
    10,
    "Bâtiments d’Horunka",
  );
  count(
    shapes.filter((r) => r[0] === "moulin"),
    3,
    "Moulins de Tolbana",
  );
  assert(
    shapes.every(
      ([k, x, y, w, h, ang, line]) =>
        k &&
        Number(w) > 0 &&
        Number(h) > 0 &&
        Number.isFinite(+ang) &&
        Number.isFinite(+x) &&
        Number.isFinite(+y) &&
        line === "extrapolation",
    ),
  );
  const features = indexEmprises(A);
  assert.equal(features.items.length, shapes.length);
  for (const [i, row] of shapes.entries()) {
    const item = features.items[i];
    assert(item.name && item.type === row[0] && item.id === i + 1, "Type de l’objet " + i);
    same([item.x, item.y, item.w, item.h, item.a], row.slice(1, -1).map(Number), "Objet E" + item.id);
    assert(Number.isFinite(alt(item.x, item.y)), "Altitude de l'objet E" + item.id);
    assert(features.pick(item.x, item.y), "Emprise introuvable " + i);
  }
  const forest = zlib.gunzipSync(buffer("donnees/foret.csv.gz")).toString("utf8").trimEnd();
  assert.equal(forest.split("\n").length, A.arbres_hors_villes + 1);
  same(A.pistes, curves, "Tracés générés et tracés de base");
  console.log(
    "Cité · " +
      (area / 1e6).toFixed(4) +
      " km². " +
      shapes.length +
      " objets, " +
      A.arbres_hors_villes +
      " couronnes de végétation.",
  );
}
// Une branche peut déboucher au milieu d’un segment de la galerie mère.
function onSegment(p, a, b) {
  const [x, y] = p,
    dx = b[0] - a[0],
    dy = b[1] - a[1];
  const t = max(0, min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1)));
  return distance([a[0] + t * dx, a[1] + t * dy], p) < 0.01;
}
function joins(u, v) {
  return u.some((p) => v.some((b, i) => i && onSegment(p, v[i - 1], b)));
}
function underground() {
  count(A.interieurs, 23, "Coupes");
  same(A.interieurs, interiors, "Les coupes compilées correspondent à leur définition");
  same(interiors, JSON.parse(text("donnees/interieurs.json")).interiors, "Les coupes exportées sont à jour");
  const [cx, cy, r] = sites.tour;
  let floors = 0,
    height = 0,
    walk = 0,
    annexCount = 0;
  for (const [k, q] of Object.entries(interiors)) {
    q.sources.forEach(preuve);
    q.dims.forEach((d) => exists(A.cotes, d));
    exists(PLANS, q.plan);
    exists(site, q.origin);
    q.exits.forEach((p) => exists(site, p));
    const line = q.spine,
      v = line[0],
      w = line.at(-1),
      length = line.slice(1).reduce((t, p, i) => t + distance(p, line[i]), 0);
    near(length, q.distance, 0.0006, "Longueur de " + k);
    for (let [i, j, n] of q.stairs)
      assert(j === i + 1 && n > 0 && line[j] && abs(line[j][2] - line[i][2]) / n <= 0.2, k + " marches");
    const open = [line],
      remaining = new Set(q.annexes);
    annexCount += remaining.size;
    for (let i = 0; i < open.length; i++)
      for (let branch of remaining)
        if (joins(branch, open[i]) || joins(open[i], branch)) {
          open.push(branch);
          remaining.delete(branch);
        }
    assert(!remaining.size, k + " · galerie isolée " + JSON.stringify([...remaining][0]));
    for (let [x, y, b, d] of q.pieces)
      assert(
        open.some((u) => joins([[x, y]], u) || u.some(([a, c]) => abs(a - x) < b / 2 && abs(c - y) < d / 2)),
        k + " salle coupée du réseau · " + x + "," + y,
      );
    if (q.level) {
      floors++;
      walk += q.distance;
      near(q.h, height, 0.0001, k + " palier");
      height += q.height;
      for (const trail of open)
        for (let [x, y] of trail) assert(hypot(x - cx, y - cy) <= 150, k + " hors du fût");
      for (let [x, y, b, d] of q.pieces)
        assert(hypot(abs(x - cx) + b / 2, abs(y - cy) + d / 2) <= 150, k + " pièce hors du fût");
      if (q.prev) {
        const prev = interiors[q.prev];
        assert.equal(prev.next, k);
        near(distance(prev.spine.at(-1), v), 0, 0.001, k + " escalier");
      } else near(distance(v, [site["seuil-tour"].x, site["seuil-tour"].y]), 0, 0.001, "Entrée du fût");
      if (!q.next) near(w[2] + 10.8, 100, 0.001, "Sortie du colimaçon");
    } else {
      const gates = k === "palais" ? [v] : [v, w];
      for (let [x, y, z] of gates) near(alt(x, y), z, 0.025, k + " accès");
      for (let i = 1; i < line.length; i++) {
        const a = line[i - 1],
          b = line[i],
          n = ceil(distance(a, b));
        for (let j = 0; j <= n; j++) {
          let [x, y, z] = a.map((v, p) => v + ((b[p] - v) * j) / n);
          if (gates.some((u) => distance(u, [x, y]) < 16)) continue;
          assert(alt(x, y) - z >= 3, `${k} · hauteur de roche à ${x}, ${y}`);
        }
      }
    }
  }
  near(height, 100, 0.00001, "Empilement des niveaux");
  assert.equal(floors, 20);
  const room = (k, t) => interiors[k].pieces.find((q) => q[4] === t).slice(2, 4);
  same(room("grotte", "nef"), [20, 35], "Chambre");
  same(room("tour-20", "trone"), [20, 100], "Salle finale");
  console.log(
    "23 coupes, " +
      annexCount +
      " branches rattachées. Tour de " +
      height.toFixed(1) +
      " m, " +
      walk.toFixed(1) +
      " m à plat sur vingt niveaux.",
  );
}
async function drawings() {
  const tiles = Array.from({ length: 100 }, (_, i) => "tuiles/" + i + ".webp").concat(
    A.details.map((i) => "details/" + i + ".webp"),
  );
  assert.equal(new Set(tiles).size, 209);
  const list = (k) =>
    fs
      .readdirSync(file(k))
      .filter((n) => n.endsWith(".webp"))
      .map((n) => k + "/" + n);
  assert.equal(list("tuiles").length, 100);
  assert.equal(list("details").length, 109);
  assert.equal(list("vues").length, 9);
  for (const k of [...tiles, ...list("vues"), "ensemble.webp", "apercu.jpg", "aincrad-001-v2.webp"]) {
    const { width: w, height: h } = await sharp(file(k)).metadata();
    if (k.startsWith("vues/")) assert(w >= 1000 && h >= 850, k);
    else {
      let n =
        k === "ensemble.webp" ? 3800 : k === "apercu.jpg" ? 1950 : k === "aincrad-001-v2.webp" ? 10450 : 2090;
      assert(w === n && h === n, k + " · " + w + " × " + h);
    }
  }
  console.log("209 tuiles, 9 feuilles de décor et 3 tirages vérifiés.");
}
function itineraries() {
  const { circuits, troncons } = JSON.parse(text("donnees/itineraires.json"));
  count(circuits, 16, "Itinéraires");
  count(troncons, 26, "Tronçons");
  box.window.coupesPremierPlateau(A);
  const map = Object.fromEntries(A.pistes.map((q) => [q.id, q]));
  for (let [k, u] of Object.entries(troncons)) {
    if (k !== "fin-est") assert.equal(map[k].d, u.d, "Tracé " + k);
    let dist = -0.0001;
    for (let [d, x, y, z] of u.points) {
      assert(d > dist && d - dist <= 5.001 && hypot(x, y) <= R, k + " · pas incorrect");
      if (!u.interieur) {
        const deck = u.ouvrage && d >= u.ouvrage.de && d <= u.ouvrage.a;
        near(z, deck ? u.ouvrage.z : alt(x, y), 0.0025, k + " · altitude périmée");
      }
      dist = d;
    }
    near(dist, u.longueur_m, 0.001, k + " · longueur");
  }
  for (let [k, v] of Object.entries(circuits)) {
    v.proximite.forEach((id) => exists(site, id));
    let prev = null,
      dist = 0;
    for (let section of v.troncons) {
      const t = troncons[section],
        p = t.points[0];
      if (prev) near(hypot(p[1] - prev[1], p[2] - prev[2], p[3] - prev[3]), 0, 0.04, k + " · seuils");
      dist += t.longueur_m;
      prev = t.points.at(-1);
    }
    near(dist, v.longueur_m, 0.005, k + " · longueur complète");
  }
  console.log("16 itinéraires et 26 tronçons raccordés, profils alignés sur le terrain.");
}
async function main() {
  corpus();
  geometry();
  terrain();
  underground();
  itineraries();
  await drawings();
}
main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
