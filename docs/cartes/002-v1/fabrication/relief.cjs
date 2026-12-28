// Une seule surface pour le relief, les ombres, le tapis herbacé et les tuiles.
// L’arête, le sommet et le pied d’une mesa se règlent dans son propre repère.
"use strict";
const path = require("node:path"),
  fs = require("node:fs");
const { faille, R, demiFond, curves, aplat, U, M, T, H } = require("./geographie.cjs");
const { max, min, sin, cos, floor, round, hypot, sqrt, abs, pow } = Math;
const N = 4001,
  step = (2 * demiFond) / (N - 1),
  total = N * N;
const Z = new Float32Array(total),
  sol = new Uint8Array(total),
  hum = new Uint8Array(total);
const clamp = (t) => max(0, min(1, t)),
  s = (a, b, t) => {
    const u = clamp((t - a) / (b - a));
    return u * u * (3 - 2 * u);
  };
const mix = (a, b, f) => a + (b - a) * f;
const hash = (x, y) => {
  let n = Math.imul(x, 126013) + Math.imul(y, 5320273);
  n = Math.imul(n ^ (n >>> 16), 0x7feb352d);
  n = Math.imul(n ^ (n >>> 15), 0x846ca68b);
  return ((n ^ (n >>> 16)) >>> 0) / 2147483648 - 1;
};
function noise(x, y, k = 1) {
  const u = x / k,
    v = y / k,
    i = floor(u),
    j = floor(v),
    a = s(0, 1, u - i),
    b = s(0, 1, v - j);
  return mix(mix(hash(i, j), hash(i + 1, j), a), mix(hash(i, j + 1), hash(i + 1, j + 1), a), b);
}
const idx = (x, y) => round((x + demiFond) / step) + N * round((y + demiFond) / step);
const P = (i) => (i % N) * step - demiFond,
  Q = (i) => floor(i / N) * step - demiFond;
function walk(x, y, w, h, fn) {
  const a = max(0, Math.ceil((x - w + demiFond) / step)),
    b = min(N - 1, floor((x + w + demiFond) / step));
  const c = max(0, Math.ceil((y - h + demiFond) / step)),
    d = min(N - 1, floor((y + h + demiFond) / step));
  for (let j = c; j <= d; j++)
    for (let i = a; i <= b; i++) {
      const q = i + j * N;
      Z[q] = fn(i * step - demiFond, j * step - demiFond, Z[q], q);
    }
}
// Limon clair, front minéral à l’ouest, manteau forestier au sud.
// Deux bruits décalés empêchent de confondre le bord d’un biome et une courbe d’altitude.
function base() {
  for (let j = 0; j < N; j++)
    for (let i = 0; i < N; i++) {
      const x = i * step - demiFond,
        y = j * step - demiFond,
        k = j * N + i;
      if (x * x + y * y > (demiFond + 25) ** 2) continue;
      const a = noise(x, y, 530),
        b = noise(x + 640, y, 196),
        c = noise(x, y - 320, 49);
      Z[k] = 3.8 + 3.1 * a + 1.6 * b + 0.45 * c + 0.17 * noise(x, y, 17) + 4 * noise(y + 705, x + 1380, 1320);
      const v = y + abs(x) * 0.13 + 370 * noise(x + 240, y, 790) + 130 * b + 38 * c;
      hum[k] = round(255 * s(2190, 3250, v));
      sol[k] = round(
        255 *
          clamp(
            max(
              s(-1640, -3350, x + a * 220 + c * 65) * s(-3770, -2750, y) * s(3370, 1850, y),
              0.82 * s(0, 2420, x + b * 310) * s(-2770, -1100, y) * s(2700, 850, y),
              0.44 * s(180, -580, y) * s(-2600, -1410, y) * b,
            ),
          ),
      );
    }
}
// x, y, demi-axes du socle, pivot en radians, hauteur, nombre de gradins.
// Plusieurs socles peuvent se recouper. Leur réunion ne double pas la cote.
const tables = [
  [-820, -4850, 1300, 345, 0.07, 54, 2],
  [114, -4680, 650, 386, 0.08, 64, 3],
  [-1600, -4350, 338, 169, -0.62, 24, 1],
  [728, -4375, 364, 288, 0.35, 46, 2],
  [1550, -4220, 520, 198, 0.01, 35, 2],
  [2200, -3630, 518, 380, -0.45, 51, 2],
  [1855, -3470, 221, 172, 0.2, 21, 1],
  [-2010, -3940, 590, 179, -0.51, 40, 2],
  [-2370, -3190, 195, 86, -0.16, 22, 1],
  [-2760, -3370, 325, 125, 0.16, 39, 2],
  [-2580, -2980, 245, 185, -0.1, 29, 2],
  [-3110, -3600, 285, 330, 1.3, 36, 3],
  [-3390, -3180, 280, 104, 0.58, 26, 2],
  [-1460, -2680, 287, 125, 0.73, 31, 2],
  [-750, -2780, 526, 335, -0.28, 48, 3],
  [-525, -2730, 510, 245, -0.31, 46, 2],
  [820, -3050, 412, 230, 0.12, 55, 2],
  [1640, -2830, 411, 410, 0.33, 35, 2],
  [2240, -2350, 395, 267, 0.9, 45, 2],
  [2940, -3030, 360, 219, 0.54, 32, 1],
  [3260, -2460, 638, 356, 0.91, 47, 3],
  [3520, -2220, 256, 155, -0.15, 38, 1],
  [-2910, -2680, 209, 94, 0.93, 21, 1],
  [-3530, -2710, 203, 157, 0.13, 26, 2],
  [20, -2240, 490, 297, 0.51, 33, 2],
  [1220, -2250, 323, 149, -0.75, 35, 1],
  [1440, -1810, 240, 129, -0.03, 29, 1],
  [1340, -1420, 173, 125, 0.15, 26, 2],
  [-955, -2210, 157, 83, -0.2, 12, 1],
  [-2970, -1450, 726, 566, -0.94, 58, 3],
  [-2370, -1400, 552, 409, 0.35, 42, 2],
  [-3670, -1300, 386, 195, 0.91, 35, 2],
  [-4160, -1860, 386, 213, -0.11, 39, 2],
  [-4430, -1370, 380, 215, 0.46, 50, 2],
  [-1480, -1120, 345, 427, -0.05, 35, 2],
  [-420, -1750, 280, 163, 0.22, 22, 1],
  [955, -900, 527, 423, -0.26, 48, 2],
  [2080, -1145, 450, 295, -0.42, 46, 2],
  [3190, -1130, 685, 530, 0.47, 53, 3],
  [4020, -1720, 492, 337, 0.02, 36, 2],
  [4350, -1340, 338, 229, 0.5, 34, 2],
  [-2580, -250, 1280, 691, -0.27, 45, 2],
  [-3240, -110, 690, 540, 0.03, 63, 3],
  [-1490, 220, 678, 441, -0.28, 48, 3],
  [-4370, -250, 532, 244, 0.38, 28, 2],
  [-3960, 310, 363, 497, -0.27, 46, 2],
  [-3740, 870, 341, 385, 0.08, 45, 2],
  [-2990, 860, 659, 622, 0.6, 55, 3],
  [-1420, 1430, 1050, 770, -0.71, 61, 3],
  [-670, 740, 390, 585, 0.21, 51, 2],
  [-2120, 1260, 375, 410, 0.31, 31, 2],
  [-1260, 2050, 595, 442, 0.02, 47, 2],
  [-3150, 1890, 615, 490, -0.33, 46, 2],
  [-2610, 2550, 339, 345, 0.1, 37, 2],
  [-2340, 1860, 330, 220, 0.71, 24, 1],
  [-4360, 1820, 464, 268, -0.37, 49, 2],
  [-135, -270, 508, 372, -0.73, 37, 2],
  [81, 520, 872, 597, 0.14, 46, 3],
  [570, 1040, 1150, 741, -0.36, 62, 3],
  [1360, 160, 745, 491, 0.18, 43, 2],
  [1695, 1110, 819, 595, 0.06, 58, 3],
  [2520, 140, 960, 637, -0.3, 57, 3],
  [3100, 370, 780, 615, 0.43, 32, 2],
  [3990, -220, 469, 292, -0.8, 46, 2],
  [4390, 1280, 711, 367, -0.24, 56, 2],
  [3580, 1730, 500, 351, -0.21, 46, 2],
  [2400, 1850, 440, 365, 0.65, 36, 2],
  [1400, 1930, 718, 410, 0.19, 45, 2],
  [285, 1990, 1100, 682, 0.44, 48, 2],
  [-574, 2110, 670, 530, 0.3, 51, 2],
  [-3620, 2930, 438, 347, -0.04, 43, 2],
  [-2705, 3620, 315, 226, 0.78, 42, 2],
  [-1950, 2930, 587, 353, -0.35, 43, 2],
  [-1380, 3330, 427, 551, -0.61, 35, 2],
  [-235, 2770, 352, 286, 0.45, 29, 2],
  [470, 2940, 474, 334, -0.15, 33, 2],
  [920, 3560, 488, 158, -0.17, 37, 2],
  [1840, 2880, 333, 418, 0.34, 55, 2],
  [2110, 3835, 249, 230, -0.22, 32, 2],
  [2980, 3390, 316, 291, -0.78, 46, 2],
  [3510, 2640, 519, 322, 0.28, 47, 3],
  [-1430, 4500, 697, 482, 0.16, 70, 3],
  [-1210, 4290, 415, 411, 0.17, 69, 2],
  [-410, 4500, 253, 163, 0.5, 32, 2],
  [333, 4570, 355, 213, 0.42, 44, 2],
  [1700, 4580, 264, 139, -0.16, 35, 1],
];
function mesa(cx, cy, w, h, angle, top, count) {
  const a = cos(angle),
    b = sin(angle),
    squareness = 1.65 + 0.65 * noise(cx, cy, 1234);
  const K = min(w, h),
    X = abs(a * w) + abs(b * h),
    Y = abs(b * w) + abs(a * h);
  const r = min(1, K / 340);
  walk(cx, cy, X * 1.35, Y * 1.35, (x, y, z, k) => {
    const u = x - cx,
      v = y - cy,
      p = (a * u + b * v) / w,
      q = (a * v - b * u) / h;
    let d = sqrt(p * p + q * q);
    if (d > 1.3) return z;
    d = pow(pow(abs(p), squareness + 1) + pow(abs(q), squareness + 1), 1 / (squareness + 1));
    const a1 = noise(x + cy, y + cx, 138),
      b1 = noise(y, x + cy, 52),
      c1 = noise(x, y, 19),
      e1 = noise(x + 1, y + 1, 7);
    d += 0.159 * a1 + 0.071 * b1 + 0.028 * c1 + 0.015 * e1;
    const f = s(1.14, 0.91, d);
    let value = f * 7,
      spare = top - 7;
    for (let n = 0; n < count; n++) {
      const radius = 0.976 - n * (0.214 + 0.046 * b1) - 0.014 * n * a1 * n;
      const t = radius - d;
      const pad = (0.022 + 5 / K) * (1 + 0.12 * n);
      value +=
        (spare / count) * (0.29 * s(-0.112, 0.018, t) + 0.66 * s(-pad, pad, t) + 0.05 * s(0.012, 0.062, t));
    }
    const cap = (noise(cx, cy, 321) + noise(x, y, 258)) * 1.12 + b1 * 0.68 + c1 * 0.35 + e1 * 0.11;
    const z1 = 3.1 + value + cap;
    if (z1 > z && d < 0.82) sol[k] *= 1 - 0.61 * s(0.83, 0.58, d) * r;
    return mix(z, max(z, z1), f);
  });
}
function ell(cx, cy, w, h, inside, ratio = 1.5) {
  walk(cx, cy, w * ratio, h * ratio, (x, y, z, k) => {
    const d = hypot((x - cx) / w, (y - cy) / h);
    return mix(z, typeof inside === "number" ? inside : inside(x, y, z, d, k), s(ratio, 1, d));
  });
}
// Plus courte distance exacte à la ligne brisée approchée. Les fûts et villes
// coupent le sol après le passage des rampes. Aucune galerie n’abaisse le toit.
function longe(points, largeur, profil) {
  let at = 0;
  const already = new Map();
  for (let i = 1; i < points.length; i++) {
    const [x, y] = points[i - 1],
      [u, v] = points[i],
      a = u - x,
      b = v - y,
      len = hypot(a, b);
    walk((x + u) / 2, (y + v) / 2, abs(a) / 2 + largeur, abs(b) / 2 + largeur, (X, Y, z, k) => {
      const f = clamp(((X - x) * a + (Y - y) * b) / (len * len));
      const d = hypot(X - x - a * f, Y - y - b * f);
      if (d > largeur) return z;
      const prior = already.get(k);
      if (prior && d >= prior[0]) return z;
      const orig = prior ? prior[1] : z;
      already.set(k, [d, orig]);
      return profil(X, Y, d, orig, at + f * len, k);
    });
    at += len;
  }
}
function accotements() {
  for (let c of curves) {
    if (c.kind === "ville" || c.id === "lacets" || c.id === "jardin") continue;
    const trajet = aplat(c.d),
      large = c.id === "defile" ? 81 : c.id === "bassin" ? 89 : 63;
    // Le défilé est taillé dans un plateau dont les deux côtés restent à pic.
    longe(trajet, large, (x, y, d, z, l) => {
      const fond = 3.2 + 1.65 * noise(x, y, 686) + 1.2 * noise(y + 50, x, 350);
      if (c.id === "defile") {
        let bord = 22 + 6 * noise(x, y, 106) + 2 * noise(y, x, 36);
        return mix(fond + min(1, d / 25) * 0.37, z, s(bord, bord + 14, d) * 0.78 + 0.22 * s(bord, large, d));
      }
      let h = fond;
      if (c.id === "mont") h += 54 * s(3510, 4120, y);
      // L’érosion élargit surtout les rives du passage secondaire, sans influer sur l’axe.
      let bord = large * (0.87 + 0.22 * noise(x, y, 83) + 0.11 * noise(x, y, 33) + 0.052 * noise(y, x, 14));
      let r = clamp((d - 12) / (min(large, bord) - 12));
      return mix(h, z, r * r * (3 - 2 * r));
    });
  }
}
function details() {
  // La crête d’Urbus, les rues et les toits seront relevés séparément du sol.
  ell(...U, 185, 185, (x, y) => 3 * s(-3906, -3920, y), 1.55);
  ell(...M, 117, 105, 4, 1.9);
  ell(...T, 110, 110, 3, 1.8);
  ell(...H, 151, 151, 0, 1.52);
  ell(-82, -4350, 83, 98, (x, y) => 64 * s(-4320, -4386, y), 1.9);
  // Tailler le pied du front sous les quatre volées. Le MNT décrit le rocher.
  // Les paliers et les escaliers en saillie ont leur profil propre.
  ell(
    -75,
    -4343,
    23,
    29,
    (x, y, z) => min(z, max(0, 64 * s(-4330, -4378, y) - 8.3 * s(-4332, -4350, y) * clamp((x + 83) / 16))),
    1.55,
  );
  // Deux coteaux d’une même gorge de dix mètres. Le tablier est indépendant.
  ell(-1830, -2820, 130, 130, 6, 1.55);
  longe(
    faille,
    32,
    (x, y, d, z) => z - 10 * s(17 + noise(x, y, 49) * 3, 6, d) * s(-3230, -3080, y) * s(-2240, -2370, y),
  );
  ell(-2110, -2570, 60, 44, (x, y, z, d) => 1 + 2.6 * s(0.45, 1.1, d), 1.25);
  ell(-2640, -3200, 36, 32, (x, y) => 3 + 5 * s(-3205, -3210, y), 1.6);
  ell(-840, 270, 63, 142, 8, 1.54);
  ell(-840, 270, 25, 100, (x, y, z, d) => 3.3 + 4.7 * s(0.83, 1.06, d), 1.1);
  // Deux entailles entre les extrémités de la cuvette et le chemin.
  longe(
    [
      [-860, -110],
      [-840, 170],
      [-840, 370],
      [-840, 440],
    ],
    20,
    (x, y, d, z) => mix(3.3, z, max(s(7, 20, d), s(90, 5, y), s(375, 438, y))),
  );
  ell(-934, 229, 35, 46, (x, y, z, d) => 25 - 0.39 * d, 1.24);
  ell(-1740, 4120, 32, 24, 57.2, 1.61);
  ell(-1400, 4410, 94, 83, (x, y, z, d) => 48 + 18 * s(0.83, 1, d), 1.3);
  // Roche qui recouvre le conduit entre les deux ouvertures. La couche
  // souterraine est contrôlée ensuite contre la grille diffusée à dix mètres.
  ell(
    -1632,
    4205,
    173,
    140,
    (x, y, z) => max(z, mix(z, 65.6 + noise(x, y, 44) * 1.3, s(4120, 4134, y))),
    1.32,
  );
  ell(-1550, 4292, 119, 55, (x, y, z) => max(z, 62.2 + noise(x, y, 57)), 1.57);
  // Lèvre de la bouche basse. La voûte s’amincit jusqu’au jardin.
  ell(-1460, 4370, 12, 12, (x, y, z) => max(z, 48 + 11 * s(14, 3, hypot(x + 1460, y - 4370))), 1.22);
  ell(1540, -1530, 55, 35, (x, y) => 5 + 12 * s(-1546, -1564, y), 1.6);
  // Dépressions humides et pierre blanche propres à cette interprétation.
  ell(3540, 113, 138, 88, 2, 1.5);
  ell(2470, 3100, 125, 94, 0.5, 1.55);
}
function produire() {
  base();
  for (const t of tables) mesa(...t);
  accotements();
  details();
}
function publier() {
  // Le pas du guide est de 2,5 m. Le disque réellement diffusé commence
  // à −4 960 m, seize échantillons après le bord du guide de peinture.
  const pas = 10,
    n = (2 * R) / pas + 1,
    premier = (demiFond - R) / step,
    saut = pas / step;
  if (![n, premier, saut].every(Number.isInteger) || premier < 0)
    throw Error("Découpe incohérente du terrain");
  const A = new Float32Array(n * n);
  for (let j = 0; j < n; j++)
    for (let i = 0; i < n; i++) A[j * n + i] = Z[(premier + j * saut) * N + premier + i * saut];
  require("../../../../outils/cartographie/grille.cjs")(path.join(__dirname, "..", "donnees"), A, n, R);
}
module.exports = {
  R,
  demiFond,
  N,
  Z,
  sol,
  hum,
  step,
  idx,
  P,
  Q,
  produire,
  publier,
  noise,
  s,
  mix,
  clamp,
  tables,
};
if (require.main === module) {
  produire();
  publier();
}
