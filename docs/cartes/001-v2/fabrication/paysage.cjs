// Le relief peint de la V1 sert de texture à une projection polaire locale.
// Conserver les repères centraux et replacer les derniers versants sur le cercle.
const { createCanvas, Path2D } = require("@napi-rs/canvas");
const sharp = require("sharp");
const path = require("node:path");
const { hasard, outil, clair, gold } = require("./pinceaux.cjs");
const { R, CY, CR, curves, sites, side } = require("./geographie.cjs");
const { atlas } = require("./feuilles.cjs");
const { sin, cos, hypot, sqrt, PI: p, min, max, floor, round, abs, atan2 } = Math;
const t = p * 2;
const n = 2530,
  pas = 10000 / n;
const bord = [
  [18, 475],
  [54, 361],
  [94, 270],
  [168, 153],
  [238, 101],
  [303, 64],
  [361, 40],
  [427, 32],
  [532, 43],
  [624, 54],
  [726, 58],
  [826, 58],
  [905, 65],
  [979, 95],
  [1065, 169],
  [1121, 231],
  [1167, 292],
  [1194, 369],
  [1210, 422],
  [1226, 495],
  [1231, 563],
  [1231, 630],
  [1222, 684],
  [1204, 753],
  [1174, 823],
  [1134, 899],
  [1081, 966],
  [1010, 1038],
  [925, 1113],
  [817, 1169],
  [707, 1195],
  [629, 1201],
  [526, 1193],
  [418, 1168],
  [338, 1129],
  [258, 1080],
  [166, 992],
  [94, 890],
  [47, 795],
  [27, 714],
  [16, 618],
  [14, 550],
];
const contours = bord
  .map(([x, y]) => [atan2(y - 606, x - 626), hypot(y - 606, x - 626)])
  .sort((a, b) => a[0] - b[0]);
contours.push([contours[0][0] + t, contours[0][1]]);
contours.unshift([contours.at(-2)[0] - t, contours.at(-2)[1]]);
const table = Array.from({ length: 4097 }, (_, i) => {
  const a = (i / 4096) * t - p,
    k = contours.findIndex((c) => c[0] > a),
    [x, y] = contours[k - 1],
    [u, v] = contours[k];
  return y + ((v - y) * (a - x)) / (u - x) - 6;
});
const cells = Array.from({ length: 100 }, () => ({ trees: [], dots: [] }));
const plan = createCanvas(n, n),
  gc = plan.getContext("2d");
const samples = Buffer.alloc(n * n * 4);
function index(x, y) {
  return 4 * (Math.floor((x + R) / pas) + n * Math.floor((y + R) / pas));
}
function rgb(x, y) {
  let i = index(x, y);
  return [samples[i], samples[i + 1], samples[i + 2]];
}
function projeter(buf) {
  // Chaque texel du terrain calcule sa position au-dessus de la matière de référence.
  for (let j = 0; j < n; j++) {
    let dy = (j + 0.5 - n / 2) * pas;
    for (let i = 0; i < n; i++) {
      let dx = (i + 0.5 - n / 2) * pas,
        d = Math.sqrt(dx * dx + dy * dy);
      if (d > 5009) continue;
      let a = table[round(((atan2(dy, dx) + p) / t) * 4096)];
      let k = max(0, (d - 3290) / 1710),
        f = 0.12 + ((a - 600) * k * k * (3 - 2 * k)) / (d || 1);
      let x = 626 + dx * f - 0.5,
        y = 606 + dy * f - 0.5,
        X = floor(x),
        Y = floor(y);
      let z = (X + Y * 1254) * 3,
        b = x - X,
        c = y - Y,
        q = 4 * (i + j * n);
      for (let l = 0; l < 3; l++) {
        let u = z + l;
        samples[q + l] = round(
          (1 - b) * (buf[u] * (1 - c) + buf[u + 3762] * c) + b * (buf[u + 3] * (1 - c) + buf[u + 3765] * c),
        );
      }
      samples[q + 3] = 255;
    }
  }
  // Les ombres de chemins du relief V1 ne doivent pas tenir lieu de route après
  // retrait d'une couche. Transition d'herbe aux deux jonctions de cet ancien fond.
  function herbier(points, vertical, d) {
    const seed = hasard(37);
    for (let c = 1; c < points.length; c++) {
      const [a, b] = points[c - 1],
        [u, v] = points[c];
      for (let i = Math.ceil((a + R) / pas); i < Math.ceil((u + R) / pas); i++) {
        let l = i * pas - R,
          y = b + ((l - a) * (v - b)) / (u - a);
        const ligne = (h) => 4 * (vertical ? i * n + h : i + n * h),
          centre = round((y + R) / pas);
        let k = round(d / pas);
        for (let j = -k; j <= k; j++) {
          let mix = min(1, (k - abs(j)) / 3.5),
            f = (j + k) / (2 * k),
            src = ligne(centre + j);
          let grain = seed(-5, 5);
          for (let o = 0; o < 3; o++) {
            const delta = vertical ? n * 4 : 4,
              offset = Math.round(1.7 * Math.sin(i * 0.27 + j * 0.64)) * delta;
            const m1 = ligne(centre - k - 1) + o + offset,
              m2 = ligne(centre + k + 1) + o - offset;
            const A = (samples[m1] + samples[m1 - delta] + samples[m1 + delta]) / 3,
              B = (samples[m2] + samples[m2 - delta] + samples[m2 + delta]) / 3;
            samples[src + o] = min(
              255,
              max(0, round(samples[src + o] * (1 - mix) + (A * (1 - f) + B * f + grain) * mix)),
            );
          }
        }
      }
    }
  }
  herbier(
    [
      [-2718, 1274],
      [-2664, 1310],
      [-2592, 1344],
      [-2453, 1363],
      [-2347, 1344],
      [-2232, 1301],
      [-2090, 1223],
      [-1912, 1118],
      [-1724, 1026],
      [-1548, 965],
      [-1380, 923],
      [-1228, 913],
      [-1064, 930],
      [-925, 955],
      [-763, 1019],
      [-643, 1070],
      [-537, 1093],
      [-472, 1093],
      [-380, 1065],
      [-170, 946],
      [65, 831],
      [250, 754],
      [480, 704],
      [598, 692],
      [762, 688],
      [935, 659],
      [1118, 604],
    ],
    false,
    42,
  );
  herbier(
    [
      [-1942, 729],
      [-1870, 865],
      [-1798, 928],
      [-1730, 1013],
      [-1666, 1072],
      [-1590, 1051],
      [-1536, 1017],
    ],
    true,
    56,
  );
  herbier(
    [
      [-1240, 805],
      [-1130, 789],
      [-1067, 862],
      [-980, 889],
      [-865, 864],
      [-800, 818],
      [-762, 768],
      [-689, 719],
      [-644, 690],
      [-587, 694],
      [-528, 717],
      [-456, 816],
    ],
    true,
    43,
  );
  // Rideau de bois devant le fût. L'herbe réapparaît aux deux extrémités.
  for (let j = 194; j < 475; j++)
    for (let i = 1094; i < 1425; i++) {
      let x = i * pas - R,
        y = j * pas - R,
        f = min(1, max(0, (-y - 3250) / 180), max(0, (y + 4160) / 124), max(0, (620 - abs(x)) / 195));
      f *= 0.86 + 0.073 * sin(x * 0.022 + y * 0.052) + 0.061 * sin(y * 0.037 - x * 0.043);
      let m = 4 * (i + n * j);
      for (let h = 0; h < 3; h++) samples[m + h] = round(samples[m + h] * (1 - f) + [46, 99, 66][h] * f);
    }
  let s = gc.createImageData(n, n);
  s.data.set(samples);
  gc.putImageData(s, 0, 0);
}
let vegetation = [];
function semer() {
  const mask = createCanvas(2500, 2500),
    g = mask.getContext("2d");
  g.scale(0.25, 0.25);
  g.translate(R, R);
  g.lineCap = "round";
  g.lineJoin = "round";
  const { path, disc } = outil(g);
  for (let q of curves) path(q.d, "#000", q.width + 7);
  for (let [x, y, z] of Object.values(sites)) disc(x, y, z, "#000");
  for (let [x, y, z] of [
    [-3279, -1131, 24],
    [1775, 600, 80],
    [-3318, 2898, 51],
    [-2951, -72, 23],
    [1786, 1205, 49],
  ])
    disc(x, y, z, "#000");
  const hide = mask.data(),
    free = (x, y) => hide[4 * (floor((x + R) / 4) + 2500 * floor((y + R) / 4)) + 3] < 110;
  function send(x, y, key, q) {
    for (let j = max(0, floor((y - 28 + side / 2) / 1045)); j <= min(9, floor((y + 28 + side / 2) / 1045)); j++)
      for (
        let i = max(0, floor((x - 28 + side / 2) / 1045));
        i <= min(9, floor((x + 28 + side / 2) / 1045));
        i++
      )
        cells[i + 10 * j][key].push(q);
  }
  // Tirage indépendant par cellule de végétation. L'ajout d'une courbe
  // ne doit plus déplacer des arbres de l'autre côté du plateau.
  function cellule(i, j) {
    let v = 25245 ^ Math.imul(round(i * 100), 0x7feb352d) ^ Math.imul(round(j * 100), 0x846ca68b);
    v = Math.imul(v ^ (v >>> 16), 0x7feb352d);
    v = Math.imul(v ^ (v >>> 15), 0x846ca68b);
    return hasard(v ^ (v >>> 16));
  }
  for (let j = -4980; j <= 4980; j += 8.05)
    for (let i = -4980; i <= 4980; i += 8.05) {
      const r = cellule(i, j);
      let x = i + r(-3.85, 3.85),
        y = j + r(-3.85, 3.85);
      if (x * x + y * y > 4966 ** 2 || x * x + (y - CY) ** 2 < (CR + 14) ** 2) continue;
      let off = index(x, y),
        red = samples[off],
        green = samples[off + 1],
        b = samples[off + 2],
        sea = b > 0.844 * green && b > 104 && green > red + 30 && green > 76;
      let cover = 0,
        lith = 0;
      for (let h of [-8, -4, 0, 4, 8])
        for (let f of [-8, -4, 0, 4, 8]) {
          let u = off + 4 * (h * n + f),
            m = samples[u],
            v = samples[u + 1],
            w = samples[u + 2];
          if (v - m > 9 && v - w > -16 && v < 155) cover++;
          if ((w > v + 12 && w > 100) || (m > v + 3 && m > 123)) lith++;
        }
      let massif = cover > 11 && lith < 8,
        forest = green > red + 4 && green > b - 15 && b < 136;
      if (
        forest &&
        !sea &&
        free(x, y) &&
        ((massif && green < 185 && r() < 0.86) ||
          (cover > 6 && green < 154 && r() < 0.86) ||
          (green < 118 && r() < 0.65) ||
          (cover > 1 && green < 170 && r() < 0.048))
      ) {
        let a = r(2.2, 7.7) * (massif ? 1 : 0.79),
          k =
            min(7, max(0, round((0.68 * green + 0.32 * red - 45) / 17 + r(-0.55, 0.55)))) + 8 * floor(r() * 12);
        send(x, y, "trees", [x, y, a, k]);
        vegetation.push([+x.toFixed(1), +y.toFixed(1), +a.toFixed(1), k]);
        continue;
      }
      let mode = sea ? 5 : forest || (green > b + 35 && red < green + 22) ? 3 : 6;
      if (mode === 3 && r() < (b > 98 ? 0.24 : 0.027 + 0.07 * max(0, sin(x / 50) * cos(y / 44)))) mode = 4;
      if (mode === 6 && r() > 0.64) mode = 7;
      if (mode === 5 && r() < 0.32) continue;
      let k = mode * 32 + floor(r(0, 32));
      send(x, y, "dots", [x, y, r(6, 14) * (mode === 6 ? 1.23 : 1), k]);
    }
}
function stamp(g, [x, y, b, k]) {
  let d = 1.41 * b;
  g.drawImage(atlas, 64 * (k % 16), 64 * floor(k / 16), 64, 64, x - d, y - d, d * 2, d * 2);
}
function sol(g, index, x, y, w, dense = true) {
  // Recadrage avec marge pour éviter de dessiner 100 fois tout le paysage en haute résolution.
  g.save();
  g.imageSmoothingEnabled = true;
  g.imageSmoothingQuality = "high";
  g.drawImage(plan, -R, -R, 2 * R, 2 * R);
  const cell = cells[index],
    subset = (arr) =>
      w >= 1045
        ? arr
        : arr.filter((a) => a[0] > x - 35 && a[0] < x + w + 35 && a[1] > y - 35 && a[1] < y + w + 35);
  let trees = subset(cell.trees);
  for (let o of subset(cell.dots)) stamp(g, o);
  for (let [x, y, r] of trees) {
    g.beginPath();
    g.ellipse(x + r * 0.68, y + r * 0.65, r * 1.25, r * 0.87, 0.65, 0, p * 2);
    g.fillStyle = "#13294074";
    g.fill();
  }
  for (let o of trees) stamp(g, o);
  g.restore();
}
const init = async () => {
  let src = await sharp(path.join(__dirname, "../../001-v1/fabrication/relief.png"))
    .removeAlpha()
    .raw()
    .toBuffer({ resolveWithObject: true });
  if (src.info.width !== 1254 || src.info.height !== 1254 || src.info.channels !== 3)
    throw Error("Texture de référence incompatible");
  projeter(src.data);
  semer();
};
module.exports = { init, sol, rgb, vegetation, plan };
