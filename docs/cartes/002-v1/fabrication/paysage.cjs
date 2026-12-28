// Tapis minéral et végétal. Les motifs de la peinture accompagnent le relief
// métrique. Les arbres du relevé ont chacun un centre réel, un rayon et une forme.
"use strict";
const path = require("node:path"),
  fs = require("node:fs"),
  { createHash } = require("node:crypto");
const { createCanvas } = require("@napi-rs/canvas"),
  sharp = require("sharp");
const G = require("./relief.cjs"),
  { teintes } = require("./teintes.cjs");
const { N, Z, sol, hum, R, demiFond, idx, noise, s, mix, clamp, step } = G;
const { curves, U, M, T, H, side } = require("./geographie.cjs");
const { outil, hasard } = require("./pinceaux.cjs"),
  { atlas } = require("./feuilles.cjs");
const { abs, min, max, cos, sin, hypot, floor, round } = Math;
const cells = Array.from({ length: 100 }, () => ({ trees: [], dots: [] }));
const plan = createCanvas(N, N),
  brosse = plan.getContext("2d");
const vegetation = [];
const clairieres = [
  [...U, 162],
  [...M, 124],
  [...T, 108],
  [...H, 142],
  [-1400, 4410, 85],
  [-83, -4340, 43],
  [-2110, -2570, 76],
  [-1830, -2820, 46],
  [-840, 270, 34],
  [-1740, 4120, 24],
  [-2070, -3570, 20],
  [-3610, -2360, 26],
  [-1510, -2450, 24],
  [1540, -1530, 42],
  [3380, -1990, 121],
  [2470, 3100, 133],
  [3540, 113, 143],
  [3450, 1140, 35],
  [-3120, 2990, 44],
  [2770, -2330, 28],
  [-2350, 1505, 42],
  [-890, 1700, 28],
  [-540, 3220, 32],
  [1140, 4110, 43],
  [1715, -3240, 29],
  [1050, -3710, 23],
  [2130, -3120, 21],
  [-2730, 2800, 33],
  [2870, 2160, 41],
  [-3680, 1910, 23],
  [4550, -100, 32],
  [3050, 1580, 48],
  [-105, -1420, 24],
  [2210, -1770, 55],
  [-4340, 860, 28],
  [-934, 229, 42],
  [-827, 923, 19],
  [-328, -3255, 23],
  [-3737, -1775, 18],
  [2130, -3120, 32],
  [1950, 3415, 35],
  [-2480, 2280, 22],
  [3900, -1160, 28],
];
function send(x, y, key, q) {
  const n = side / 10,
    b = side / 2;
  for (let j = max(0, floor((y - 28 + b) / n)); j <= min(9, floor((y + 28 + b) / n)); j++)
    for (let i = max(0, floor((x - 28 + b) / n)); i <= min(9, floor((x + 28 + b) / n)); i++)
      cells[j * 10 + i][key].push(q);
}
// Une permutation des bits enlève les diagonales que produit une suite de
// graines voisines avec un générateur congruentiel. La dérive lente des
// coordonnées casse les lignes entre cases, sans changer l'ordre des tirages.
function graine(i) {
  i = Math.imul(i ^ (i >>> 16), 0x7feb352d);
  i = Math.imul(i ^ (i >>> 15), 0x846ca68b);
  return (i ^ (i >>> 16)) >>> 0;
}
function semer(tex, extra = []) {
  const mask = createCanvas(4000, 4000),
    ctx = mask.getContext("2d");
  ctx.scale(0.4, 0.4);
  ctx.translate(demiFond, demiFond);
  ctx.lineJoin = "round";
  ctx.lineCap = "round";
  const { path, disc, ellipse } = outil(ctx);
  for (const c of curves) path(c.d, "#000", c.width + 9);
  for (const [x, y, r] of [...clairieres, ...extra]) disc(x, y, r, "#000");
  ellipse(-840, 270, 31, 105, "#000");
  const e = mask.data(),
    marquage = new Set();
  for (let iy = 0; iy < 2000; iy++)
    for (let ix = 0; ix < 2000; ix++) {
      const r = hasard(graine(iy * 2000 + ix + 30771));
      r();
      const X = ix * 5 - demiFond,
        Y = iy * 5 - demiFond;
      const x = X + r(0.11, 4.89) + noise(X - 1736, Y, 38) * 3.2,
        y = Y + r(0.11, 4.89) + noise(Y + 53, X, 37) * 3.2;
      if (x * x + y * y > (R - 5) ** 2) continue;
      const k = idx(x, y),
        red = tex[4 * k],
        green = tex[4 * k + 1],
        z = Z[k];
      const dry = sol[k] / 255,
        h = hum[k] / 255,
        stone = abs(Z[k + 1] - Z[k - 1]) + abs(Z[k + N] - Z[k - N]);
      const libre = !e[4 * (floor((x + demiFond) * 0.4) + 4000 * floor((y + demiFond) * 0.4)) + 3];
      let wet = h * (1 - s(25, 60, z) * 0.56);
      const o = noise(x, y, 104) + 0.55 * noise(x, y, 24),
        bosquet = s(0.34, 0.95, o);
      let wood = clamp(s(198, 95, green) * s(4, 44, green - red));
      const density =
        clamp((0.004 + 0.25 * bosquet ** 2 + 0.73 * wood + 0.59 * wet) / (1 + dry * 4)) *
        (1 - s(0.7, 2.4, stone));
      if (libre && r() < density) {
        let radius = r(2.15, 5.75) * (1.07 + wet * 0.28 + s(15, 35, z) * -0.2);
        let type = round(clamp((green * 0.56 + red * 0.44 - 58) / 138 + r(-0.08, 0.14)) * 7);
        const row = [+x.toFixed(1), +y.toFixed(1), +radius.toFixed(1), type + 8 * floor(r(0, 12))];
        const key = (round(x * 10) + 50000) * 100001 + round(y * 10) + 50000;
        if (marquage.has(key)) continue;
        marquage.add(key);
        vegetation.push(row);
        send(row[0], row[1], "trees", row);
      } else if (r() < 0.64) {
        const rock = stone > 1.3 || red > green + 15,
          mode = rock ? (r() < 0.6 ? 6 : 7) : r() < (o < -0.5 ? 0.062 : 0.016) ? 4 : 3;
        if (!libre && mode === 4) continue;
        send(x, y, "dots", [x, y, r(4.5, 12) * (rock ? 1.27 : 1), mode * 32 + floor(r(0, 32))]);
      }
    }
  mask.width = mask.height = 1;
}
function stamp(g, [x, y, b, k]) {
  const d = 1.41 * b;
  g.drawImage(atlas, 64 * (k % 16), 64 * floor(k / 16), 64, 64, x - d, y - d, d * 2, d * 2);
}
function dessin(g, tile, x, y, L) {
  g.imageSmoothingQuality = "high";
  g.drawImage(plan, -demiFond - step * 0.5, -demiFond - step * 0.5, demiFond * 2 + step, demiFond * 2 + step);
  const a = cells[tile],
    inBox = (arr) =>
      L >= side / 10
        ? arr
        : arr.filter(([i, j]) => i > x - 28 && i < x + L + 28 && j > y - 28 && j < y + L + 28);
  const trees = inBox(a.trees);
  for (const f of inBox(a.dots)) stamp(g, f);
  g.fillStyle = "#132b487d";
  for (const [i, j, r] of trees) {
    g.beginPath();
    g.ellipse(i + r * 0.65, j + r * 0.61, r * 1.35, r * 0.83, 0.64, 0, Math.PI * 2);
    g.fill();
  }
  for (const v of trees) stamp(g, v);
}
function cache() {
  const p = process.env.AINCRAD_CACHE;
  if (!p) return;
  const h = createHash("sha256");
  for (const file of ["geographie.cjs", "relief.cjs", "teintes.cjs", "paysage.cjs", "tables.png"])
    h.update(fs.readFileSync(path.join(__dirname, file)));
  h.update(process.version + sharp.versions.sharp);
  fs.mkdirSync(p, { recursive: true });
  return path.join(p, "terrain-" + h.digest("hex").slice(0, 20));
}
async function init(semis = true) {
  const chemin = cache(),
    img = brosse.createImageData(N, N);
  const raw = img.data;
  if (chemin && fs.existsSync(chemin)) {
    const buf = fs.readFileSync(chemin);
    let n = 0;
    for (const arr of [raw, Z, sol, hum]) {
      const str = Buffer.from(arr.buffer, arr.byteOffset, arr.byteLength);
      buf.copy(str, 0, n, n + str.length);
      n += str.length;
    }
    if (buf.length !== n) throw Error("Cache incomplet");
  } else {
    G.produire();
    raw.set(teintes());
    // Texture d’ambiance peinte sur le premier guide. Le relief de référence
    // et les détours de chemins réintroduisent les détails du dessin exact.
    const art = await sharp(path.join(__dirname, "tables.png"))
      .resize(4023, 4023)
      .extract({ left: 11, top: 11, width: N, height: N })
      .removeAlpha()
      .raw()
      .toBuffer();
    for (let i = 0; i < N * N; i++) {
      if (raw[i * 4 + 3] === 0) continue;
      const x = G.P(i),
        y = G.Q(i);
      const pente = abs(Z[i + 1] - Z[i - 1]) + abs(Z[i + N] - Z[i - N]);
      const gr = min(1, s(0.38, 2.8, pente));
      const share = 0.84 - 0.3 * gr - (0.15 * hum[i]) / 255;
      const nuage = s(0.33, 0.86, noise(x * 0.94 + y * 0.54, y * 1.5, 900) + 0.14 * noise(x, y, 225)) * 0.083;
      const tex = 6 * noise(y, x, 6) + 6 * noise(x + y * 0.37, y, 25);
      for (let j = 0; j < 3; j++) {
        const c = 4 * i + j,
          v = raw[c],
          p = art[3 * i + j];
        raw[c] = mix(v, p, share) * (1 - nuage) + tex + nuage * [16, 35, 102][j] + [0, -1, 3][j];
      }
    }
    if (chemin) {
      const tmp = chemin + "-" + process.pid;
      fs.writeFileSync(
        tmp,
        Buffer.concat([raw, Z, sol, hum].map((a) => Buffer.from(a.buffer, a.byteOffset, a.byteLength))),
      );
      fs.renameSync(tmp, chemin);
    }
  }
  brosse.putImageData(img, 0, 0);
  if (semis) semer(raw);
}
module.exports = { init, dessin, vegetation, plan, cells, clairieres };
