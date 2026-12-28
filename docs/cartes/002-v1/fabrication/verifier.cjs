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
const { R, U, M, T, H, side, pied, marches, sortie, hall, curves } = require("./geographie.cjs");
const { hypot, abs, min, max, PI, ceil } = Math;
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
  count(site, 129, "Lieux");
  count(A.sources, 26, "Sources");
  count(A.fans, 2, "Emprunts");
  count(A.cotes, 35, "Mesures");
  count(A.lectures.filter(Boolean), 38, "Lectures");
  count(PLANS, 17, "Planches");
  assert(!("ecarts" in A || "signaux" in A), "Les archives de variantes sont distinctes du lecteur");
  assert.equal(site.taran.preuves[0], 1);
  assert.equal(A.cotes.C033.valeur_1, "48");
  assert.equal(A.lectures[0].ensemble, "Progressive");
  assert.equal(A.lectures.length, 54);
  for (let n = 1; n <= 54; n++)
    assert.equal(Boolean(A.lectures[n - 1]), n < 36 || [49, 50, 52].includes(n), "Place de L" + n);
  assert(!A.cotes.C041 && !A.cotes.C042, "Garder les mesures concurrentes dans les archives");
  same(Object.keys(A.fans).sort(), ["F002", "F012"], "Emprunts");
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
  for (const [genre, n] of Object.entries({ o: 80, f: 2, x: 47 }))
    count(
      A.lieux.filter((q) => q.genre === genre),
      n,
      genre,
    );
  for (const [nom, n] of [
    ["reperes", 129],
    ["lectures", 54],
  ])
    assert.equal(
      text("donnees/" + nom + ".csv")
        .trimEnd()
        .split("\n").length,
      n + 1,
      nom,
    );
  console.log(
    "129 lieux, 17 planches, 38 appuis, 35 cotes, 2 contributions, 26 références. Renvois vérifiés.",
  );
}
function terrain() {
  const { n: N, pas, zero } = MNT;
  assert.equal(R, 4960);
  assert.equal(MNT.rayon, R);
  assert.equal(N, 993);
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
  assert.equal(valid, 772857);
  assert.equal((low - zero) / 100, MNT.minimum);
  assert.equal((high - zero) / 100, MNT.maximum);
  assert(MNT.maximum < 100);
  assert(Number.isNaN(alt(R + 1, 0)));
  near(alt(...H), 0, 0.01, "Pied de tour");
  near(alt(...U), 3, 0.01, "Place du portail");
  near(alt(...T), 3, 0.01, "Place de Taran");
  near(alt(...M), 4, 0.01, "Marome");
  near(alt(-1830, -2820), -4, 0.01, "Fond du ravin");
  near(alt(-2640, -3215) - alt(-2640, -3200), 5, 0.01, "Ressaut du vallon");
  near(alt(-840, 270), 3.3, 0.01, "Fond de la cuvette");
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
  const a = (k) => [site[k].x, site[k].y];
  assert.equal(A.rayon, R);
  const ligne = text("../../../donnees/superficies.csv")
    .split("\n")
    .find((x) => x.startsWith("002,"));
  const champs = ligne.split(",");
  near(+champs[4], PI * (R / 1000) ** 2, 1e-8, "Aire de conception");
  near(+champs[5], 2 * R, 0, "Diamètre adopté");
  assert.equal(A.emprise, side);
  for (const [k, p] of Object.entries({
    portail: U,
    marome: M,
    taran: T,
    tour: H,
    pied,
    lisiere: sortie,
    "seuil-tour": hall,
  }))
    same(a(k), p, k);
  const { entree, sortie: haut } = JSON.parse(text("atelier.json")).raccords;
  const { edition, niveau, station } = entree.depuis;
  const avant = JSON.parse(text("../" + edition + "/donnees/interieurs.json")).interiors[niveau];
  const old = avant.spine.at(-1);
  same(old, avant.stations.find((q) => q.name === station).point, "Axe du palier bas");
  same(a(entree.id), entree.aplomb_m, "Aplomb bas");
  const descente = curves.find((q) => q.id === entree.voie);
  same(descente.profil[0], [...entree.aplomb_m, entree.z_local_m], "Amorce de la descente");
  same(descente.profil.at(-1).slice(0, 2), a(entree.vers), "Retour au sol");
  same(a(haut.id), haut.aplomb_m, "Aplomb haut");
  same(interiors[haut.niveau].spine.at(-1), [...haut.aplomb_m, haut.z_local_m], "Fin de la vis");
  assert.equal(haut.vers_etage, 3);
  same(a("seuil"), old.slice(0, 2), "Aplomb entre les deux éditions");
  same(marches[0], [...a("seuil"), 32], "Mi-falaise");
  same(marches.at(-1), [...pied, 0], "Bas de la falaise");
  let volees = 0;
  for (let i = 1; i < marches.length; i++) {
    const p = marches[i - 1],
      q = marches[i];
    if (p[2] === q[2]) continue;
    near(p[2] - q[2], 48 / 6, 0.001, "Hauteur");
    near(distance(p, q), 48 / 3, 0.001, "Projection");
    volees++;
  }
  assert.equal(volees, 4);
  const wsw = (Math.atan2(U[1] - pied[1], pied[0] - U[0]) * 180) / PI;
  near(wsw, 22.5, 1, "Ouest-sud-ouest");
  near(distance(U, pied), 988, 1, "Pied du seuil · portail");
  near(distance(a("porte-sud"), U), 150, 0.001, "Rayon de la mesa");
  near(distance(a("porte-sud"), a("halte")), 10, 0.001, "Première halte");
  near(distance(M, U), 3000, 1, "Marome");
  assert(M[0] > U[0] && M[1] > U[1]);
  near(distance(sortie, T), 1000, 4, "Lisière · Taran");
  assert(T[0] > sortie[0] && T[1] > sortie[1]);
  assert(site.taran.r < site.urbus.r && site.urbus.r === 150);
  const place = site["place-t"];
  assert(site.tapis.x < place.x && site.tapis.y < place.y);
  assert(site.fenetre.x < place.x && site.fenetre.y > place.y);
  near(distance(hall, H), 125, 0.001, "Enveloppe du fût");
  same(A.ponts, [[-1830, -2820, 43, 12, -45]], "Pont");
  const { items } = indexEmprises(A);
  assert.equal(items.length, 769);
  assert(items.every((v) => Number.isFinite(v.a) && v.name));
  for (const o of A.options) {
    exists(site, o.id);
    same(a(o.id), [o.x, o.y], o.id);
    if (o.appui !== "projet") assert(site[o.id].fans.includes(o.appui));
  }
  console.log("Seuil 001 → 002, 4 volées, directions, distances, 769 emprises et 5 motifs contrôlés.");
}
function underground() {
  same(JSON.parse(text("donnees/interieurs.json")).interiors, interiors, "Plans exportés");
  same(A.interieurs, interiors, "Plans de la carte");
  count(interiors, 25, "Coupes");
  let prev = null,
    height = 0,
    annexes = 0,
    pieces = 0,
    long = 0;
  const { galerie, couronne, grotte } = interiors;
  function longueur(line) {
    return line.slice(1).reduce((d, pt, i) => d + distance(line[i], pt), 0);
  }
  for (const [k, q] of Object.entries(interiors)) {
    exists(site, q.origin);
    exists(PLANS, q.plan);
    q.sources.forEach(preuve);
    q.exits.forEach((id) => exists(site, id));
    q.dims.forEach((id) => exists(A.cotes, id));
    near(q.distance, longueur(q.spine), 0.001, "Métré " + k);
    if (!q.level) continue;
    const a = q.spine[0],
      b = q.spine.at(-1);
    near(q.h, height, 0.0001, "Origine " + k);
    if (prev) {
      assert.equal(q.prev, prev.key);
      assert.equal(prev.next, k);
      near(distance(prev.spine.at(-1), a), 0, 0.0001, "Palier " + k);
    } else same(a, [...hall, 0], "Hall");
    for (const [x, y, w, d] of q.pieces)
      assert(hypot(abs(x - H[0]) + w / 2, abs(y - H[1]) + d / 2) < 125, k + " · salle hors du fût");
    // Les embranchements peuvent s'appuyer sur un autre embranchement.
    // Les deux extrémités de chaque couloir doivent être reliées à la traversée.
    const key = (p) => p.slice(0, 2).join(","),
      joints = new Set(q.spine.map(key));
    let reste = q.annexes.slice();
    while (reste.length) {
      const avant = reste.length;
      reste = reste.filter((arm) => {
        if (!arm.some((p) => joints.has(key(p)))) return true;
        for (const p of arm) {
          joints.add(key(p));
          assert(distance(H, p) < 125);
        }
        return false;
      });
      assert(reste.length < avant, "Branche isolée " + k);
    }
    for (const v of q.spine)
      assert(distance(H, v) <= 125 && v[2] >= height - 0.001 && v[2] <= height + q.height + 0.001, k);
    height += q.height;
    long += q.distance;
    annexes += q.annexes.length;
    pieces += q.pieces.length;
    prev = q;
  }
  near(height, 100, 0.00001, "Tour");
  assert.equal(prev.level, 20);
  same(prev.pieces[1].slice(0, 4), [...H, 132, 132], "Arène");
  const sp = prev.spine.slice(5);
  for (const p of sp) near(distance(p, H), 116, 0.001, "Rayon du colimaçon");
  near(distance(sp[0], sp.at(-1)), 0, 0.001, "Un tour");
  near(longueur(sp), 232 * PI, 0.02, "Couronne");
  near(sp.at(-1)[2], 100, 0.001, "Seuil haut");
  for (const p of [grotte.spine[0], grotte.spine.at(-1)])
    near(alt(p[0], p[1]), p[2], 0.01, "Bouche du courant");
  let epaisseur = Infinity;
  for (let i = 1; i < grotte.spine.length; i++) {
    const a = grotte.spine[i - 1],
      b = grotte.spine[i],
      n = ceil(distance(a, b));
    assert(a[2] > b[2], "Le courant remonte");
    for (let j = 0; j <= n; j++) {
      const p = a.map((d, k) => d + ((b[k] - d) * j) / n);
      const dz = alt(...p) - p[2];
      assert(dz >= -0.01, "Courant découvert");
      if (distance(p, grotte.spine[0]) >= 8 && distance(p, grotte.spine.at(-1)) >= 8)
        epaisseur = min(epaisseur, dz);
    }
  }
  assert(epaisseur >= 3, "Roche au-dessus du courant");
  assert.equal(galerie.stairs[0][2], 20);
  assert(longueur(galerie.spine.slice(3)) > 50);
  same(galerie.spine.at(-1), couronne.spine[0], "Dessus de l’échelle");
  assert.equal(couronne.annexes.length, 7);
  for (const line of [couronne.spine, ...couronne.annexes.slice(1)]) {
    near(distance(line[0], U), 148, 0.3, "Crête");
    same(line[1], [...U, 40], "Dalle centrale");
  }
  console.log(
    "Tour ·",
    pieces,
    "pièces,",
    annexes,
    "branches,",
    long.toFixed(1),
    "m à plat sur 20 niveaux. Grotte, galerie, sept ponts alignés.",
  );
}
async function drawings() {
  const tiles = Array.from({ length: 100 }, (_, i) => "tuiles/" + i + ".webp").concat(
    A.details.map((i) => "details/" + i + ".webp"),
  );
  assert.equal(new Set(tiles).size, 218);
  const list = (k) =>
    fs
      .readdirSync(file(k))
      .filter((n) => n.endsWith(".webp"))
      .map((n) => k + "/" + n);
  assert.equal(list("tuiles").length, 100);
  assert.equal(list("details").length, 118);
  assert.equal(list("vues").length, 13);
  for (const k of [...tiles, ...list("vues"), "ensemble.webp", "apercu.jpg", "aincrad-002-v1.webp"]) {
    const { width: w, height: h } = await sharp(file(k)).metadata();
    if (k.startsWith("vues/")) assert(w >= 1000 && h >= 850, k);
    else {
      let n =
        k === "ensemble.webp" ? 3800 : k === "apercu.jpg" ? 1950 : k === "aincrad-002-v1.webp" ? 10450 : 2090;
      assert(w === n && h === n, k + " · " + w + " × " + h);
    }
  }
  console.log("218 tuiles, 12 feuilles de décor, un ciel et 3 tirages vérifiés.");
}
function itineraries() {
  const { circuits, troncons } = JSON.parse(text("donnees/itineraires.json"));
  count(circuits, 22, "Itinéraires");
  count(troncons, 51, "Tronçons");
  same(JSON.parse(text("donnees/traces.json")).pistes, curves, "Géométrie des pistes");
  const map = Object.fromEntries(A.pistes.map((q) => [q.id, q]));
  for (let [k, u] of Object.entries(troncons)) {
    if (map[k]) assert.equal(map[k].d, u.d, "Tracé " + k);
    let dist = -1,
      prev;
    for (let [d, x, y, z] of u.points) {
      const dh = d - dist;
      const echelle = k === "maison" && dh === 0 && d === 81;
      assert(
        Number.isFinite(z) && (dh > 0 || echelle) && dh <= 5.001 && hypot(x, y) <= R,
        k + " · pas incorrect",
      );
      if (echelle) near(z - prev, 41, 0.001, "Échelle verticale");
      else if (k === "lacets") assert(z + 0.01 >= alt(x, y), "Marche sous la roche");
      else if (k === "eau") {
        const epaisseur = alt(x, y) - z;
        assert(epaisseur >= -0.01 && (d < 8 || u.longueur_m - d < 8 || epaisseur >= 3), "Toit de la grotte");
      } else if (!u.interieur && !map[k]?.profil) {
        const b = u.ouvrage;
        const deck = b && d >= b.de - b.appuis && d <= b.a + b.appuis;
        near(z, deck ? b.z : alt(x, y), 0.004, k + " · altitude périmée");
        if (prev != null) assert(abs(z - prev) / dh < 0.15, k + " · ressaut à " + d);
      }
      prev = z;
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
  console.log("22 itinéraires et 51 tronçons raccordés, profils alignés sur le terrain.");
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
