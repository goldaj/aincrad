// Cité du Départ. Tracés de conception unifiés pour la mosaïque, les gros plans et les exports.
const { createCanvas, Path2D } = require("@napi-rs/canvas");
const {
  outil,
  hasard,
  palette,
  murs,
  rouge,
  pale,
  bleu,
  ardoise,
  pailles,
  fer,
  pots,
  t,
  p,
  gold,
  pierre,
  clair,
  brun,
  ombre,
  froid,
  eau,
} = require("./pinceaux.cjs");
const { R, CY, CR, Y, gate, curves, joins } = require("./geographie.cjs");
const { sin, cos, hypot, sqrt, PI, asin, acos, atan2, abs, min, max, round } = Math;
const A = acos((CY - (R * R + CY * CY - CR * CR) / (2 * CY)) / CR),
  B = asin((CR * sin(A)) / R);
const wall = new Path2D(),
  front = new Path2D(),
  back = new Path2D();
wall.arc(0, CY, CR, -p / 2 - A, -p / 2 + A);
wall.arc(0, 0, R, p / 2 - B, p / 2 + B);
wall.closePath();
front.arc(0, CY, CR, -p / 2 - A, -p / 2 + A);
back.arc(0, 0, R - 11, p / 2 - B, p / 2 + B);
const bords = [-77, -47.6, -22, 0, 18, 39.4, 64, 80];
const points = bords.map(gate).concat([
  [2400, 4386],
  [1640, 4724],
  [750, 4943],
  [0, 5000],
  [-840, 4930],
  [-1990, 4590],
  [-2620, 4260],
]);
const rues = [],
  arbres = [],
  ponts = [];
const add = (d, width, type, short = "") => rues.push({ d, width, type, short });
const bassin =
  "M1790 2135C1730 2390 1985 2498 1755 2740S1440 3000 1570 3260C1650 3420 1600 3600 1412 3795S1230 4070 1370 4290Q1545 4510 1455 4780";
const gates = [-47.6, 0, 39.4];
const parks = [
  [-1410, 2980, 125],
  [-1230, 3520, 87],
  [2070, 3520, 150],
  [-2160, 3750, 113],
  [-940, 4300, 112],
  [280, 1720, 113],
  [810, 2290, 124],
  [-1110, 2220, 112],
  [360, 4350, 95],
  [-1787, 3982, 65],
  [-2155, 3352, 65],
  [1456, 3039, 61],
  [450, 3070, 97],
  [2208, 2905, 108],
];
function reseau() {
  const r = hasard(514);
  for (let [ir, a] of [438, 738, 1180, 1660, 2072, 2420].entries()) {
    let d = "";
    for (let i = 0; i <= 580; i++) {
      let ang = (i * t) / 580,
        rr = a + (a / 16) * (sin(ang * 4 + 0.01 * a) + 0.46 * cos(ang * 7) + 0.21 * sin(ang * 13 + 0.2 * a));
      let x = rr * cos(ang),
        y = Y + rr * 0.89 * sin(ang);
      d += (i ? "L" : "M") + x.toFixed(2) + " " + y.toFixed(2);
      if (i % 2 === 0 && r() < 0.65 && hypot(x, y - CY) < CR - 26 && hypot(x, y) < R - 20)
        arbres.push([x - 16 * cos(ang), y - 16 * sin(ang), r(3.2, 7)]);
    }
    add(d + "Z", [14, 12, 22, 10, 14, 9][ir], "anneau");
  }
  for (let [i, [x, y]] of points.entries()) {
    if (i === 3 || i === 11) continue;
    const len = hypot(x, y - Y),
      ang = atan2(y - Y, x),
      w = i === 1 || i === 5 ? 34 : 18;
    add("M0 " + Y + "L" + x.toFixed(2) + " " + y.toFixed(2), w, "rayon");
    for (let d = 268; d < len - 25; d += r(13, 20))
      for (let side of [-1, 1]) {
        let s = (w * 0.5 + 6) * side;
        if (r() < 0.32 || d % 345 < 54) continue;
        arbres.push([d * cos(ang) - s * sin(ang), Y + d * sin(ang) + s * cos(ang), r(3.6, 6.8)]);
      }
  }
  // Pas de traversée du bassin ou du palais dans les voies du nord et du sud.
  add("M0 1348V2010Q35 2150 -268 2420V2900L-120 3120", 33, "avenue");
  add("M0 2010Q20 2200 268 2420V2900L120 3120", 30, "avenue");
  add("M0 3512L0 3880 M0 4240L0 4978", 59, "avenue");
  for (let i of [-1, 1])
    add("M0 3820Q" + i * 335 + " 3830 " + i * 335 + " 3870V4240Q" + i * 335 + " 4280 0 4300", 17, "détour");
  add("M-260 2660L260 2660", 19, "arrière");
  for (let q of curves.filter((j) => j.kind === "ville" || j.id === "oratoire"))
    add(q.d, q.id === "districts" ? 14 : q.width, "quartier", q.id);
  for (let q of [
    [
      [-238, 3637],
      [-333, 3637],
      [-415, 3647],
      [-505, 3688],
    ],
    [
      [-185, 3544],
      [-126, 3532],
      [-29, 3536],
      [0, 3535],
    ],
    [
      [364, 3012],
      [506, 3040],
      [566, 3025],
    ],
    [
      [783, 3882],
      [899, 3863],
      [1040, 3912],
      [1118, 3968],
      [1162, 4147],
      [1080, 4155],
      [870, 4154],
    ],
    [
      [1000, 4160],
      [1060, 4277],
      [1198, 4300],
    ],
    [
      [1118, 3906],
      [1245, 3906],
      [1290, 3855],
    ],
    [
      [1128, 3624],
      [1128, 3545],
      [1040, 3457],
    ],
    [
      [1128, 3624],
      [1128, 3714],
    ],
    [
      [1094, 3690],
      [1054, 3735],
      [952, 3735],
      [904, 3780],
    ],
    [
      [1184, 3740],
      [1184, 3461],
    ],
    [
      [1150, 3811],
      [1311, 3811],
      [1453, 3780],
    ],
    [
      [1099, 3855],
      [1005, 3855],
      [910, 3818],
    ],
    [
      [738, 3980],
      [748, 4120],
      [790, 4224],
    ],
    [
      [0, 4698],
      [-142, 4725],
      [-250, 4684],
      [-300, 4735],
    ],
  ])
    add(joins(q, 0.1), 6.2, "venelle");
}
reseau();
// La rivière n'est pas reliée aux douves, même visuellement. Les ponts relèvent du dessin.
const courbes = [
  [
    [1790, 2135],
    [1730, 2390],
    [1985, 2498],
    [1755, 2740],
  ],
  [
    [1755, 2740],
    [1525, 2982],
    [1440, 3000],
    [1570, 3260],
  ],
  [
    [1570, 3260],
    [1650, 3420],
    [1600, 3600],
    [1412, 3795],
  ],
  [
    [1412, 3795],
    [1224, 3990],
    [1230, 4070],
    [1370, 4290],
  ],
  [
    [1370, 4290],
    [1545, 4510],
    [1455, 4780],
  ],
];
function point(c, a) {
  let x = c;
  while (x.length > 1) {
    let next = [];
    for (let i = 1; i < x.length; i++) next.push(x[i - 1].map((v, j) => v * (1 - a) + a * x[i][j]));
    x = next;
  }
  return x[0];
}
function berge(g) {
  const { path, disc, box, tree, grad, at, end, line, fl, rocher, r } = outil(g, 49021);
  for (let [e, c] of [
    [90, ombre],
    [77, "#a69b83"],
    [68, "#f1e4c4"],
    [58, "#b4ac8e"],
    [53, "#426477"],
    [45, "#4797a1"],
    [35, "#5dbdb1"],
    [21, "#73ccc0"],
  ])
    path(bassin, c, e);
  for (let [a, c] of [
    [58, "#614e44"],
    [54, clair],
    [49, "#558983"],
    [44, "#55b6ae"],
  ])
    disc(1790, 2135, a, c);
  for (let c of courbes)
    for (let i = 0; i < 320; i++) {
      let [x, y] = point(c, i / 319);
      box(x + r(-17, 11), y, r(1, 7), r(0.3, 1.3), i % 4 ? "#d1fff771" : "#14608068");
      let f = point(c, i / 319 + 0.002),
        a = atan2(f[1] - y, f[0] - x) - p / 2;
      if (i % 8 === 0) {
        at(x, y, a);
        for (let k of [-1, 1]) {
          if (r() < 0.57) tree(33 * k, 0, r(3.4, 7.2));
          else if (r() < 0.65) fl(33 * k, 0, 1.7);
        }
        end();
      }
    }
  for (let [x, y, a, l] of ponts) {
    at(x, y, a);
    box(-l / 2 + 2, -10, l, 24, ombre);
    box(-l / 2, -11, l, 22, "#ac966e");
    box(-l / 2, -9, l, 18, clair);
    box(-l / 2, -6.8, l, 13.6, "#decfaa");
    for (let i = -l / 2 + 3; i < l / 2; i += 9) for (let k of [-1, 1]) disc(i, k * 9.5, 1.7, clair);
    end();
  }
}
function parc(g, x, y, d, i) {
  const { disc, tree, r, piste, box, fl, toit, eauVive, at, end } = outil(g, 397 + i * 443);
  at(x, y, i * 0.73);
  disc(0, 0, d, "#456248");
  disc(0, 0, d - 3, "#9cc254");
  disc(0, 0, d * 0.63, pierre, 5);
  for (let j = 0; j < 4; j++) {
    at(0, 0, (p / 2) * j);
    piste("M0 0V" + (d + 7), 6, true);
    end();
  }
  for (let k = 0; k < 110; k++) {
    const a = r(0, t),
      z = d * sqrt(r(0.07, 1));
    if (abs(z - 0.62 * d) < 10 || abs(z * sin(a)) < 9 || abs(z * cos(a)) < 9) continue;
    if (k % 2 === 0) tree(z * cos(a), z * sin(a), r(4, 13));
    else fl(z * cos(a), z * sin(a), r(3, 8));
  }
  if (i % 3 === 0) eauVive(0, 0, d * 0.2);
  else {
    toit(0, 0, d * 0.32, d * 0.2, 0, pale);
    tree(28, 15, 12);
  }
  end();
}

// Calcul des îlots en dehors des voies et des repères dont on dessine le plan à part.
const lotissements = [];
function distribuer() {
  if (lotissements.length) return;
  const img = createCanvas(3000, 1960),
    g = img.getContext("2d");
  g.scale(0.5, 0.5);
  g.translate(3000, -1180);
  g.lineCap = "round";
  g.lineJoin = "round";
  const { path, disc, box } = outil(g),
    ink = "#202020";
  for (const { d, width } of rues) path(d, ink, width * 1.14 + 3);
  const alpha = img.data();
  // Les tabliers sont centrés sur les voies transversales. Aucun ne fait partie du trajet de Rosée.
  for (let c of courbes) {
    let entree;
    for (let i = 0; i <= 400; i++) {
      let u = i / 400,
        [x, y] = point(c, u),
        f = point(c, u + 0.002),
        a = atan2(f[1] - y, f[0] - x) - p / 2;
      let v = alpha[(Math.floor((x + 3000) * 0.5) + 3000 * Math.floor((y - 1180) * 0.5)) * 4 + 3] > 100;
      if (v && !entree) entree = [x, y, a];
      else if (!v && entree) {
        const xx = (entree[0] + x) / 2,
          yy = (entree[1] + y) / 2;
        if (!ponts.some(([x1, y1]) => hypot(x1 - xx, y1 - yy) < 108))
          ponts.push([xx, yy, (entree[2] + a) / 2, 110]);
        entree = null;
      }
    }
  }
  path(bassin, ink, 94);
  disc(1790, 2135, 64, ink);
  for (let [x, y, d] of parks) disc(x, y, d + 2, ink);
  for (let a of [
    [-234, 2632, 468, 457],
    [-62, 3510, 124, 358],
    [-343, 3841, 686, 436],
    [-66, 4283, 132, 610],
    [858, 3918, 289, 239],
    [1036, 3534, 150, 361],
    [-572, 3100, 199, 147],
    [280, 2960, 130, 136],
    [-250, 3594, 113, 68],
    [-210, 3486, 152, 77],
    [-158, 4808, 315, 198],
    [-301, 4704, 172, 78],
    [-546, 2720, 133, 164],
    [477, 3297, 177, 154],
  ])
    box(...a, ink);
  disc(0, Y, 242, ink);
  for (let [x, y, a] of [
    [-325, 3542, 23],
    [119, 3693, 26],
  ])
    disc(x, y, a, ink);
  path(front, ink, 57);
  path(back, ink, 48);
  const mask = img.data();
  const scale = 0.5,
    blocked = (x, y) =>
      mask[(Math.floor((x + 3000) * scale) + 3000 * Math.floor((y - 1180) * scale)) * 4 + 3] > 80;
  const r = hasard(22347),
    grid = new Map();
  function test(x, y, w, d, a) {
    const h = cos(a),
      k = sin(a);
    if (abs(x) > 2830 || hypot(x, y - CY) > CR - 40 || hypot(x, y) > 4965) return false;
    for (const i of [-0.54, 0, 0.54])
      for (const j of [-0.54, 0, 0.54])
        if (blocked(x + w * h * i - d * k * j, y + w * k * i + d * h * j)) return false;
    const X = Math.floor(x / 52),
      Z = Math.floor(y / 52);
    for (let L = X - 1; L <= X + 1; L++)
      for (let H = Z - 1; H <= Z + 1; H++) {
        let lots = grid.get(L * 1000 + H);
        if (!lots) continue;
        for (let [u, v, b, e, c, s] of lots) {
          if (abs(u - x) > 39 || abs(v - y) > 39) continue;
          const tx = u - x,
            ty = v - y;
          // Théorème des axes séparateurs sur les quatre axes possibles.
          if (
            [
              [h, k],
              [-k, h],
              [c, s],
              [-s, c],
            ].every(
              ([l, m]) =>
                2 * abs(tx * l + ty * m) <
                w * abs(l * h + m * k) +
                  d * abs(m * h - l * k) +
                  b * abs(l * c + m * s) +
                  e * abs(m * c - l * s) +
                  2.4,
            )
          )
            return false;
        }
      }
    let key = X * 1000 + Z;
    if (!grid.has(key)) grid.set(key, []);
    grid.get(key).push([x, y, w, d, h, k]);
    return true;
  }
  const quartiers = Array.from({ length: 190 }, () => [
    r(-2850, 2850),
    r(1290, 5080),
    r(-0.72, 0.72),
    r(),
    r(),
  ]);
  function quartier(x, y) {
    let id,
      dis = Infinity;
    for (let j = 0; j < quartiers.length; j++) {
      let v = quartiers[j],
        z = (v[0] - x) ** 2 + (v[1] - y) ** 2;
      if (z < dis) {
        dis = z;
        id = j;
      }
    }
    return id;
  }
  for (let i = 0; i < quartiers.length; i++) {
    const [u, v, a, dominante, verdure] = quartiers[i],
      h = cos(a),
      k = sin(a);
    for (let j = -900, n = 0; j < 900; j += r(17.6, 22.3) + (n++ % 5 === 1 ? 10 : 0)) {
      for (let l = r(-935, -903), m = 0; l < 925;) {
        const w = r(11.5, 26),
          d = r(8.7, 14.7),
          v0 = l + w / 2;
        l += w + r(2.5, 5.3) + (m++ % 4 === 0 ? 6.6 : 0);
        let x = u + v0 * h - j * k + 2.7 * sin(j / 83),
          y = v + j * h + v0 * k + 2.4 * sin(v0 / 68);
        if (hypot(x, y - CY) > CR - 38 || hypot(x, y) > 4965 || quartier(x, y) !== i) continue;
        let a1 = a + r(-0.06, 0.06);
        if (!test(x, y, w, d, a1)) continue;
        const b = r() < verdure * 0.114 + 0.068 || sin(x / 158) * cos(y / 73) > 0.93;
        let fill =
          r() < 0.5
            ? Math.floor(r(0, palette.length))
            : dominante < 0.17
              ? 10
              : dominante < 0.39
                ? 7
                : dominante < 0.67
                  ? 3
                  : 0;
        lotissements.push([b ? "arbre" : "toit", x, y, w, d, a1, fill]);
      }
    }
  }
  lotissements.sort((a, b) => a[2] - b[2]);
}
let mat;
function dalles() {
  if (mat) return mat;
  mat = createCanvas(162, 144);
  const g = mat.getContext("2d"),
    r = hasard(9975);
  g.fillStyle = "#b8b2a1";
  g.fillRect(0, 0, 162, 144);
  for (let y = 0; y < 144; y += 2)
    for (let x = y % 4 ? -1.5 : 0; x < 162; x += 3) {
      g.fillStyle = y % 3 === 0 ? "#423d4d11" : "#fffedd1b";
      g.fillRect(x, y, 2.94, 1.91);
    }
  for (let i = 0; i < 2455; i++) {
    g.fillStyle = r() < 0.5 ? "#41394910" : "#fffedd22";
    g.fillRect(r(0, 162), r(0, 144), r(0.3, 1.5), r(0.15, 0.82));
  }
  return mat;
}
function ville(g, visible, collect, details = true) {
  distribuer();
  const tools = outil(g, 9950, collect),
    { at, end, path, box, piste, tree, toit, keep } = tools;
  g.save();
  g.clip(wall);
  path(wall, "#b3afa0");
  g.fillStyle = g.createPattern(dalles(), "repeat");
  g.fillRect(-2900, 1220, 5800, 3890);
  // Si un lot change de tuile sa variation de toit reste la même.
  let n = 0;
  for (let [kind, x, y, w, d, a, fill] of lotissements) {
    n++;
    if (!visible(x, y, 50)) continue;
    const o = outil(g, n * 1771, collect);
    if (kind === "arbre") o.tree(x, y, min(w, d) * 0.51);
    else o.toit(x, y, w, d, a, palette[fill], details);
  }
  for (let q of rues) piste(q.d, q.width, true);
  for (let [x, y, d] of arbres) {
    if (!visible(x, y, 25)) continue;
    if (
      hypot(x, y - Y) < 254 ||
      (x > -348 && x < 348 && y > 3810 && y < 4320) ||
      (x > 818 && x < 1178 && y > 3500 && y < 4180)
    )
      continue;
    outil(g, round(x * 88 + y * 625), collect).tree(x, y, d);
  }
  for (let [i, [x, y, d]] of parks.entries()) if (visible(x, y, d * 1.4)) parc(g, x, y, d, i);
  if (visible(1500, 3350, 1530)) berge(g);
  for (const [x, y, d, s, f] of [
    [0, 2890, 460, 12, palais],
    [0, Y, 292, 147, place],
    [0, 3890, 530, 41, marche],
    [0, 4520, 551, 949, terrasse],
    [694, 3860, 593, 632, quartiersEst],
    [-223, 3435, 390, 224, autresAxes],
    [0, 3100, 664, 514, clochers],
  ])
    if (visible(x, y, d)) f(outil(g, s, collect));
  g.restore();
  remparts(outil(g, 1928, collect));
}
function remparts(q) {
  const { path, at, end, box, dome, keep, disc, line } = q;
  at(8, 10);
  path(front, ombre, 39);
  end();
  for (let [w, c] of [
    [34, "#394758"],
    [31, "#fee6ba"],
    [26, "#92907a"],
    [19, "#ebd3a7"],
    [15, clair],
    [12, "#d4c6a9"],
  ])
    path(front, c, w);
  for (let i = -127; i <= 127; i++) {
    let a = (i * A) / 127;
    if (gates.some((k) => abs((k * p) / 180 - a) < 0.026)) continue;
    at(0, CY, a);
    box(-5, -CR - 19, 10, 37, "#817e75");
    box(-6, -CR - 21, 10, 35, "#f8eaca");
    box(-3, -CR - 18, 3, 33, "#bbb599");
    if (i % 6 === 0) dome(0, -CR, 12.4, ardoise, 10, true);
    end();
  }
  for (let d of gates) {
    at(0, CY, (d * p) / 180);
    at(0, -CR, 0, d === 0 ? 1.62 : 1);
    keep("porte", 0, 0, 124, 62, 0);
    box(-52, -29, 112, 68, ombre);
    box(-51, -28, 102, 56, pierre);
    box(-28, -28, 56, 47, "#504637");
    box(-19, -29, 38, 61, clair);
    box(-17, -31, 34, 62, "#e1d3b8");
    box(-32, -12, 64, 21, "#c7af91");
    for (let i of [-1, 1]) {
      box(-24, -14 * i, 48, 3, clair);
      dome(i * 43, 0, 21, rouge, 12, true);
    }
    end();
    end();
  }
  path(back, "#56565d", 20);
  path(back, clair, 16);
  path(back, "#b9a67c", 9);
  for (let i = -74; i <= 74; i++) {
    let a = (i * B) / 74;
    disc(4992 * sin(a), 4992 * cos(a), 3.7, "#efdfa9");
  }
  for (let a of [-1, 1]) {
    dome(2724 * a, 4178, 16, fer);
    dome(125 * a, 4978, 10, fer);
  }
  // Garde-corps à l’extrémité de la Cité. Ne se poursuit pas sur le parvis de Rēzeru.
  for (let i = -36; i <= 36; i++) {
    const a = i / 1360;
    line(4996 * sin(a), 4996 * cos(a), 4996 * sin(a + 0.00074), 4996 * cos(a + 0.00074), "#362e28", 2.4);
    disc(4996 * sin(a), 4996 * cos(a), 0.9, gold);
  }
}

function palais(q) {
  const { at, end, path, disc, box, tree, toit, dome, step, line, grad, r, keep, fl, stone } = q;
  at(0, 2887);
  box(-230, -195, 460, 376, ombre);
  box(-215, -189, 430, 366, pierre);
  // Axe de contournement et passage sous les douves.
  for (let [w, c] of [
    [65, "#534f45"],
    [61, clair],
    [49, "#658687"],
    [43, "#367582"],
    [29, "#4797a4"],
  ])
    path("M-196 98V-173H196V98", c, w);
  for (let j = 0; j < 320; j++) {
    const x = r(-188, 176),
      y = r(-188, -154);
    box(x, y, r(2, 12), 0.7, "#f1ffff70");
  }
  for (let k of [-1, 1]) {
    for (let j = 0; j < 5; j++) {
      stone(k * 204 - 10, 73 - j * 53, 18, 7, "#657985");
      disc(k * 204, 74 - j * 53, 3.8, fer[2]);
    }
    for (let i = 1; i < 7; i++) {
      tree(k * (i * 26 + 6), -214, 9.5);
      fl(k * (i * 27 + 5), -199, 3);
    }
  }
  box(-11, -237, 22, 51, "#544e42");
  box(-9, -237, 18, 50, "#323d49");
  step(0, -232, 14, 34, 11);
  box(-7, -203, 14, 9, "#354048");
  for (let h of [-1, 1]) {
    box(h * 10 - 1, -225, 2, 34, clair);
    disc(h * 10, -226, 2.4, gold);
  }
  box(-151, -121, 302, 223, "#7f918b");
  box(-143, -114, 286, 215, "#acb8a6");
  box(-164, 138, 328, 57, "#cfbe9f");
  for (let i = 0; i < 54; i++) line(-158 + 6 * i, 142, -158 + 6 * i, 193, "#96847067", 0.85);
  toit(0, 40, 326, 78, 0, fer, true, "aile");
  for (let k of [-1, 1]) {
    toit(k * 118, -15, 207, 67, p / 2, fer, true, "aile");
    dome(k * 106, -76, 45, fer, 16);
    dome(k * 124, 62, 47, fer, 16);
    dome(k * 162, 115, 22, fer, 8, true);
    dome(k * 88, 100, 23, fer);
    dome(k * 157, -116, 24, fer, 9, true);
    for (let j = 0; j < 5; j++) {
      disc(k * (69 + j * 17), 144, 5, clair);
      disc(k * (69 + j * 17), 144, 3, "#9b9883");
      tree(k * (69 + j * 17), 168, 5);
    }
    for (let j = 0; j < 3; j++) {
      disc(k * (96 - j * 18), -116, 5, "#2c4550");
      disc(k * (96 - j * 18), -116, 2, "#aae8ff");
    }
  }
  keep("palais", 0, 0, 338, 267, 0);
  dome(0, 0, 94, fer, 28);
  dome(-10, -19, 10, fer, 8, true);
  dome(0, 94, 44, fer, 18);
  box(-38, 125, 76, 45, "#8a857a");
  box(-29, 128, 58, 40, "#384049");
  step(0, 157, 86, 25, 11);
  for (let k of [-1, 1]) for (let n = 0; n < 3; n++) disc(k * (32 - 3 * n), 151, 2.5, gold);
  for (let j = 0; j < 36; j++) {
    let a = (t * j) / 36;
    disc(92 * cos(a), 92 * sin(a), 1.2, "#fefbe5");
  }
  end();
}
function place(q) {
  const { at, end, path, disc, box, tree, dome, step, line, grad, r, keep, fl, stone, poly } = q;
  at(0, Y);
  disc(0, 0, 239, "#907d6c");
  disc(0, 0, 235, "#f8eaca");
  disc(0, 0, 229, grad(0, 0, 229, ["#fff8df", "#e3dcc7", "#cfcab2"]));
  let N = 24;
  for (let rad = 22; rad < 225; rad += 4.5) {
    const n = round(rad * 1.1);
    disc(0, 0, rad, "#765d4c50", 0.48);
    for (let i = 0; i < n; i++) {
      let a = (i * t) / n,
        b = rad * cos(a),
        c = rad * sin(a);
      line(b, c, b + 4.4 * cos(a), c + 4.4 * sin(a), "#73605343", 0.34);
    }
  }
  for (let i = 0; i < 32; i++) {
    const a = (i * p) / 16;
    line(0, 0, 201 * cos(a), 201 * sin(a), "#ad9c84", 1.25);
  }
  for (let b of [59, 62, 69, 105, 124, 158, 183, 187, 194, 204, 217]) disc(0, 0, b, clair, 1.8);
  for (let i = 0; i < 100; i++) {
    const a = (t * (i + 0.5)) / 100;
    at(0, 0, a);
    let skip = points.some(
      ([x, y]) => cos(a - atan2(y - Y, x)) > (x === 0 || abs(x + 2106) < 10 ? 0.984 : 0.998),
    );
    if (!skip) {
      box(193, -7, 43, 15, "#312c4075");
      box(204, -6.85, 27, 13.8, "#a46b55");
      box(205, -6.76, 23, 13.6, "#cf7850");
      box(211, -6.65, 7, 13.5, "#f2a271");
      box(202, -7, 29, 1.3, clair);
      box(203, -6, 2, 13, clair);
      box(228, -6, 2, 13, clair);
      disc(201, -6, 2.7, "#e1cca0");
      disc(201, -6, 1.2, gold);
      if (i % 8 === 1) dome(217, 0, 6, pots, 6, true);
    }
    end();
  }
  for (let j = 0; j < 12; j++) {
    let a = (j * p) / 6;
    disc(0, 0, 141, "#7f775f", 17, a + 0.071, a + 0.45);
    disc(0, 0, 141, clair, 15, a + 0.078, a + 0.44);
    disc(0, 0, 141, "#6e9748", 12, a + 0.08, a + 0.43);
    for (let i = 0; i < 12; i++) {
      let u = a + 0.089 + i * 0.03;
      fl(141 * cos(u), 141 * sin(u), 2.2, i % 3 === 0 ? "#d85845" : i % 3 === 1 ? "#ffc856" : clair);
    }
    for (let i = 0; i < 4; i++) {
      at(0, 0, a + 0.13 + 0.08 * i);
      box(108, -3.6, 4.2, 8, ombre);
      box(109, -4, 2.4, 7.5, "#fffefa");
      line(110.7, -4, 110.7, 3.4, "#a0917a", 0.28);
      end();
    }
    for (let k of [-1, 1]) tree(169 * cos(a + 0.257 + k * 0.1), 169 * sin(a + 0.257 + k * 0.1), r(3.9, 6.1));
  }
  keep("horloge", 0, 0, 34, 34, 0);
  disc(0, 0, 55, "#8a7b65");
  for (let j = 0; j < 6; j++) {
    disc(0, 0, 54 - j * 2.35, "#fff6db");
    disc(0, 0, 53 - j * 2.35, "#d7cdb5");
  }
  for (let a = 0; a < 8; a++) {
    at(0, 0, (a * p) / 4);
    poly(
      [
        [30, 0],
        [37, -3],
        [43, 0],
        [37, 3],
      ],
      "#916d3c",
    );
    poly(
      [
        [32, 0],
        [37, -0.9],
        [40, 0],
        [37, 0.9],
      ],
      gold,
    );
    end();
  }
  box(-24, -24, 48, 48, "#89775c");
  box(-23, -23, 46, 46, "#f8ead2");
  path("M-19 8L52 79L80 90L72 63L20 -6Z", "#273c586d");
  disc(0, 0, 40, grad(0, 0, 40, ["#faffff", "#78ebff", "#07a3f489", "#00b9ff00"], 0, 0));
  for (let d of [23, 26, 32]) disc(0, 0, d, "#d6ffff", 1.06);
  box(-9, -49, 18, 54, "#fbedd5");
  box(1, -49, 8, 54, "#ac836d");
  box(-7, -49, 1.3, 54, "#e3bf9e");
  box(-12, -47, 24, 22, "#615755");
  box(-11, -46, 22, 20, "#b8956a");
  disc(0, -36, 10, "#4e585a");
  disc(0, -36, 8.5, clair);
  for (let i = 0; i < 12; i++) {
    let a = (t * i) / 12;
    disc(7 * cos(a), -36 + 7 * sin(a), 0.58, brun);
  }
  line(0, -36, 0, -42, fer[2], 1.3);
  line(0, -36, 4.5, -35, fer[2], 1.6);
  dome(0, -54, 13.3, rouge, 12, true);
  line(0, -55, 0, -82, "#e1c287", 1.5);
  disc(0, -82, 2.5, gold);
  end();
}

function marche(q) {
  const { at, end, disc, box, tree, toit, dome, line, grad, r, choice, fl, step, path, hedge, stone } = q;
  for (let k of [-1, 1]) {
    for (let y = 3543; y < 3820; y += 13.5) {
      if (Math.abs(y - 3579) < 10 || Math.abs(y - 3621) < 12 || Math.abs(y - 3696) < 6) continue;
      let x = k * (38 + r(-2, 2));
      box(x - 6, y - 3, 15, 12, ombre);
      box(x - 7, y - 6, 14, 10, choice(["#3f6e85", "#eda55b", "#bf6045", "#d6664a", "#5b9c9b"]));
      for (let j = 0; j < 4; j++) box(x - 7 + j * 3.65, y - 6, 1.3, 10, "#fffadaad");
      for (let j = 0; j < 7; j++)
        disc(x - k * 7.7, y - 5 + j * 1.2, 0.69, choice(["#dd8147", "#f4be5c", "#d96136", "#9cc445"]));
      if (y % 3 < 1.6) tree(k * 56, y, 7, 3, "jaune");
    }
  }
  for (let k of [-1, 1]) dome(k * 34, 3742, 10, rouge, 10, true);
  toit(0, 3742, 53, 9, 0, pale);
  // Couronne du bassin. Les voies de contournement restent dégagées.
  at(0, 4060);
  for (let sy of [-1, 1])
    for (let i = 0; i < 32; i++) {
      const x = (i % 2 ? 1 : -1) * (51 + Math.floor(i / 2) * 17.2),
        y = sy * (202 + r(-3, 4));
      if (i % 3) tree(x, y, 7.8, 2);
      else fl(x, y, 6);
    }
  box(-316, -180, 632, 360, ombre);
  box(-315, -177, 630, 354, pierre);
  box(-297, -161, 594, 322, "#689d4a");
  box(-246, -123, 492, 246, clair);
  box(-232, -112, 464, 224, "#ded2ad");
  for (let k of [-1, 1]) {
    for (let x = -270; x <= 282; x += r(8, 16)) if (abs(x) > 32) tree(x, 144 * k, r(9, 18));
    for (let y = -157; y <= 157; y += r(7, 15)) tree(k * r(261, 280), y, r(11, 19));
    box(-24, k * 147 - 39, 48, 78, "#f1e4be");
    fl(-32, k * 127, 5);
    fl(32, k * 127, 5);
    hedge(-222, k * 121, -52, k * 121, 5);
    hedge(222, k * 121, 52, k * 121, 5);
  }
  box(-210, -95, 420, 190, "#507a71");
  box(-205, -91, 410, 182, "#4ba59e");
  box(-198, -86, 396, 172, eau);
  for (let i = 0; i < 1270; i++)
    box(r(-196, 184), r(-85, 85), r(0.7, 12), r(0.25, 1.1), i % 4 ? "#d8ffdf5b" : "#276b8556");
  // Épisode 1, 02:10. Les fins traits clairs sont rendus ici en passerelles hypothétiques.
  path("M-159 6L2 0L114 4L202 -54", "#3e7d7980", 7);
  path("M-159 4L2 -2L114 2L202 -56", clair, 3.8);
  for (let [x, y, d] of [
    [-138, 3, 41],
    [4, -2, 23],
    [119, 2, 27],
  ]) {
    disc(x, y, d + 2, clair);
    disc(x, y, d, "#9cc753");
    for (let i = 0; i < 5; i++) {
      let a = (t * i) / 5;
      tree(x + d * 0.66 * cos(a), y + d * 0.66 * sin(a), d * 0.23, 2);
    }
    if (x < 0) {
      toit(x - 2, y - 2, 49, 22, 0, pots);
      step(x - 2, y + 9, 37, 8, 7);
      for (let i = -2; i < 3; i++) disc(x - 2 + 8 * i, y + 9, 1.8, clair);
    }
  }
  end();
}
function terrasse(q) {
  const { box, disc, at, end, tree, fl, line, path, step, dome, hedge, toit, pave } = q;
  for (let k of [-1, 1]) {
    for (let j = 0; j < 16; j++) {
      let y = 4360 + j * 30;
      if (y < 4750 && j % 3 === 0) fl(k * 41, y, 4);
      if (y < 4825) tree(k * 57, y, 10, 3);
    }
  }
  // Seuil de l’axe du jardin et promenade devant la rambarde du bord sud.
  for (let k of [-1, 1])
    for (let n = 0; n < 16; n++) {
      if (n === 8) continue;
      let y = 4381 + n * 27;
      fl(k * 27, y, 4.2);
      if (n % 2 !== 0) box(k * 23 - 1, y - 6, 2, 12, clair);
    }
  box(-48, 4350, 96, 23, ombre);
  toit(0, 4350, 84, 16, 0, pale);
  for (let k of [-1, 1]) dome(k * 49, 4352, 19, rouge, 10, true);
  for (let k of [-1, 1]) {
    box(k * 86 - 49, 4828, 98, 124, "#97bc57");
    box(k * 86 - 33, 4842, 66, 2, clair);
    for (let i = 0; i < 10; i++) {
      tree(k * 130, 4835 + i * 14, 8);
      if (i % 3 === 0) fl(k * 73, 4835 + i * 14, 5);
    }
    hedge(k * 49, 4850, k * 49, 4956, 4);
    dome(k * 63, 4936, 10, pots);
  }
  step(0, 4948, 65, 21, 12);
  pave(-148, 4967, 296, 14, 3);
  box(-303, 4706, 143, 72, pierre);
  for (let i = 0; i < 6; i++) tree(-290 + i * 21, 4716, 8);
  box(-257, 4728, 16, 2, ombre);
  box(-257, 4727, 16, 1.5, clair);
}
function quartiersEst(q) {
  const {
    r,
    box,
    disc,
    fl,
    poly,
    pave,
    path,
    dome,
    tree,
    hedge,
    toit,
    step,
    at,
    end,
    line,
    keep,
    stone,
    choice,
    piste,
  } = q;
  // Allée sud-est plantée, les branches hautes et les fruits appartiennent au récit.
  for (let i = 0; i < 19; i++) {
    let x = 179 + i * 34,
      y = 3630 + (x - 168) * 0.554;
    for (let j of [-1, 1])
      if (i % 5 !== 0) {
        tree(x - 7 * j, y + 18 * j, 8, i % 4 === 0 ? 1 : 3, "jaune");
        if (i % 4 === 1) fl(x - 13 * j, y + 24 * j, 3);
      }
  }
  // Un clocher, trois rosaces en façade. L'allée se trouve au sud dans le dessin.
  at(998, 4020);
  box(-146, -113, 283, 248, "#638849");
  box(-128, -93, 253, 216, "#9ac953");
  for (let i = 0; i < 235; i++) {
    const x = r(-139, 132),
      y = r(-106, 125);
    if ((abs(x) < 49 && y > -53 && y < 119) || abs(y - 61) < 8 || (x > 89 && y > 9 && y < 74)) continue;
    if (i % 4) tree(x, y, r(6, 15));
    else fl(x, y, r(3, 8));
  }
  path("M-121 40L-44 66L73 66L126 5M0 106L0 19", pierre, 9);
  path("M0 61H82L143 46", pierre, 7);
  path("M-128 40L-42 66H0V106", clair, 3);
  path("M0 48H70L127 16", "#e8d9af", 4);
  for (let k of [-1, 1]) {
    hedge(k * 9, 33, k * 9, 58, 3.2);
    hedge(k * 9, 75, k * 9, 113, 3.2);
    for (let j = 0; j < 7; j++) {
      tree(k * 19, 34 + j * 13, 5.3, 2);
      fl(k * 27, 34 + j * 13, 3.5);
    }
    for (let i = 0; i < 3; i++) {
      box(k * 37 - 4, 38 + i * 17, 8, 2, brun);
      box(k * 37 - 4, 37 + i * 17, 8, 1.7, "#dda463");
    }
  }
  pave(-32, 21, 64, 11, 1.8);
  step(0, 23, 15, 6, 5);
  keep("eglise", 0, 0, 45, 46, 0);
  toit(0, -4, 54, 23, p / 2, bleu, true, "nef");
  for (let k of [-1, 1]) {
    toit(16 * k, 3, 39, 11, p / 2, ardoise, true, "chapelle");
    for (let m = 0; m < 4; m++) stone(22 * k - 1, -14 + m * 11, 2, 3);
  }
  dome(0, -14, 8.5, bleu, 8, true);
  line(0, -28, 0, -34, gold, 0.75);
  line(-2, -31, 2, -31, gold, 0.65);
  disc(0, -31, 1.32, gold, 0.32);
  for (let i of [-1, 0, 1]) {
    disc(16 * i, 22, i ? 2.45 : 3.88, clair);
    disc(16 * i, 22, i ? 1.77 : 2.99, "#6d8793");
  }
  end();
  // Est 6, les allées entre jardins laissent voir les parvis de plusieurs demeures.
  pave(1040, 3655, 137, 231, 3.8);
  for (let [x, y, a] of [
    [1060, 3665, 0],
    [1101, 3677, 1.3],
    [1164, 3712, 0.2],
    [1072, 3734, 0.2],
    [1060, 3805, 0.4],
    [1090, 3811, 0],
    [1165, 3841, 1.62],
    [1116, 3873, 0.1],
    [1055, 3870, -0.08],
  ])
    toit(x, y, 20, 11, a, choice(palette));
  for (let j = 0; j < 7; j++) {
    tree(1050 + j * 8, 3714, 3.8, 2, "jaune");
    tree(1050 + j * 8, 3793, 3.5);
  }
  for (let [x, y, w, h] of [
    [1042, 3750, 12, 39],
    [1092, 3720, 16, 63],
    [1153, 3688, 18, 37],
    [1106, 3775, 10, 49],
    [1050, 3822, 11, 45],
  ]) {
    hedge(x, y, x, y + h, 3);
    hedge(x, y + h, x + w, y + h, 3);
    fl(x + 4, y + h - 4, 2.4);
  }
  for (let [x, y, d] of [
    [1070, 3697, 46],
    [1150, 3675, 32],
    [1077, 3770, 37],
    [1130, 3843, 32],
    [1070, 3843, 34],
  ]) {
    box(x - d / 2, y - d / 2, d, d, "#9aba51");
    hedge(x - d / 2, y - d / 2, x + d / 2, y - d / 2, 2.1);
    for (let i = -1; i <= 1; i++) {
      fl(x + 8 * i, y - 10, 2.4);
      tree(x + 9 * i, y + 9, 4.2, 2, "jaune");
    }
    toit(x, y, 17, 8, 0, choice([pale, rouge, pots, ardoise]));
  }
  for (let [x, y] of [
    [1134, 3764],
    [1133, 3779],
    [1134, 3795],
    [1164, 3750],
    [1164, 3766],
    [1164, 3781],
    [1164, 3797],
    [1164, 3812],
  ]) {
    toit(x, y, 18, 11, 0, choice([murs, pots, ardoise]));
    box(x > 1150 ? 1151 : 1140, y + 3, 6, 4, choice(["#d07949", "#3f6e85", "#a55b38"]));
  }
  // Est 5, arrière-boutique, place resserrée et deux débouchés.
  pave(1038, 3538, 143, 123, 3.2);
  for (let i of [-1, 1])
    for (let n = 0; n < 7; n++) toit(i > 0 ? 1167 : 1051, 3551 + n * 16, 22, 12, 0, choice(palette));
  toit(1095, 3613, 44, 17, p / 2, pots, true, "occasion");
  box(1077, 3594, 10, 38, "#506b85");
  box(1110, 3596, 38, 53, "#bfac7e");
  for (let i = 0; i < 250; i++) box(r(1110, 1146), r(3599, 3648), 1, 0.8, "#eadeacb4");
  tree(1145, 3601, 10);
  disc(1117, 3635, 3.9, brun);
  disc(1117, 3635, 3.36, pierre);
  disc(1117, 3635, 2.45, "#495f56");
  for (let i = 0; i < 3; i++) stone(1109 + i * 3, 3591 + (i % 2) * 3, 2.8, 2.7, "#b18352");
  piste(
    "M1128 3530V3598M1128 3646V3666L1118 3684V3734L1149 3744V3807L1100 3840V3893L1150 3907L1145 3975L1122 4064L1080 4081H998M1040 3734H1118M1149 3811H1189",
    5.5,
    true,
  );
  for (let [x, y] of [
    [1125, 3565],
    [1125, 3652],
  ]) {
    line(x - 4, y, x + 8, y, froid, 4);
    line(x - 4, y - 2, x + 8, y - 2, pierre, 4);
  }
}
function autresAxes(q) {
  const { at, end, tree, toit, step, fl, disc, box, hedge, pave, stone, dome, r } = q;
  // Des propositions d’adresse, sans attribution de district.
  // Banc du petit parvis, à part du banc au bord du plateau.
  disc(-325, 3542, 21, pierre);
  disc(-325, 3542, 18, "#e4d8c6");
  tree(-330, 3532, 5);
  box(-333, 3539, 8, 2, ombre);
  box(-334, 3538, 8, 2, "#9b6742");
  box(-334, 3538, 8, 0.35, "#ffd392");
  // Épices, paniers et tonneaux sur la lisière des étals, selon Gourmet Seekers.
  for (let i = 0; i < 5; i++) {
    for (let j of [-1, 1]) {
      let x = j * 31,
        y = 3678 + i * 2.35;
      disc(x, y, 1.14, brun);
      disc(x, y, 0.93, clair);
      disc(x, y, 0.8, ["#baa35e", "#e48e51", "#ca5e3b", "#ffe39c", "#a4a14b"][i]);
    }
  }
  // Chariot garé au bord d’une voie latérale. L'adresse est proposée.
  at(119, 3693, 0.45);
  box(-3, -1.7, 7.5, 4, ombre);
  box(-3, -2, 6, 3, "#915135");
  for (let i = 0; i < 6; i++) box(-2.95 + i, -1.8, 0.89, 2.6, "#ebc080");
  for (let j of [-1, 1]) {
    box(-2, j * 2 - 0.5, 3, 0.43, brun);
    box(2, j - 0.5, 5, 0.3, "#70422b");
  }
  end();
  pave(-201, 3490, 129, 67, 2.7);
  toit(-139, 3506, 48, 22, 0, rouge, true, "auberge");
  toit(-169, 3523, 26, 13, p / 2, pots);
  tree(-104, 3510, 9);
  fl(-151, 3525, 5);
  box(-253, 3598, 104, 69, "#8c9081");
  pave(-244, 3633, 88, 9, 1.4);
  toit(-202, 3621, 31, 16, 0, ardoise, true, "armurerie");
  toit(-201, 3652, 36, 14, 0, pale);
  toit(-233, 3619, 16, 18, 0.05, pots);
  tree(-238, 3644, 6);
  toit(-176, 3654, 12, 5, p / 2, fer);
  step(-205, 3629, 8, 3, 3);
  box(-201, 3629, 3, 2, "#765033");
  box(-201, 3628, 3, 1, gold);
  // Un jardin secret du récit audio, gardé distinct du parc de l’église.
  for (let n = 0; n < 6; n++) stone(-450 + (n % 2) * 4, 3215 + Math.floor(n / 2) * 3, 2.6, 2.6, "#ba8144");
  at(-462, 3209, 0.59);
  stone(0, 0, 9, 2.1, clair);
  box(7, -0.5, 1.8, 3.2, pierre);
  end();
  step(-484, 3173, 4, 7, 5);
  step(-480, 3165, 4, 6, 5);
  box(-559, 3116, 84, 77, "#8b8064");
  box(-558, 3116, 83, 74, pierre);
  box(-554, 3120, 75, 67, "#8dab53");
  for (let j = 0; j < 310; j++) {
    const x = r(-553, -484),
      y = r(3124, 3184);
    if (j % 3) box(x, y, r(1, 5), r(1, 3), "#eed9b7");
    else fl(x, y, 1);
  }
  box(-524, 3155, 8, 7, "#2c3b39");
  at(-519, 3159, 0.53);
  stone(0, -3, 5, 7);
  end();
  for (let [x, y] of [
    [-546, 3128],
    [-546, 3179],
    [-488, 3130],
    [-489, 3175],
  ])
    tree(x, y, 7);
  hedge(-478, 3120, -480, 3151, 3);
  box(-482, 3157, 8, 6, pierre);
  box(-456, 3180, 18, 21, "#73aba4");
  box(-458, 3188, 20, 5, clair);
  for (let y of [3188, 3191]) box(-458, y, 20, 0.8, brun);
  toit(-400, 3179, 54, 28, p / 2, pale, true, "oratoire");
  dome(-400, 3166, 9, ardoise, 12, true);
  step(-400, 3205, 22, 7, 5);
}
function clochers(q) {
  const { toit, dome, step, tree, box, at, end, disc } = q;
  for (let [x, y, a] of [
    [-485, 2800, 0.12],
    [548, 3370, -0.08],
  ]) {
    at(x, y, a);
    box(-61, -76, 122, 153, pierre);
    toit(0, 0, 122, 48, p / 2, ardoise);
    toit(0, -18, 93, 29, 0, pale);
    dome(0, -18, 24, bleu);
    for (let k of [-1, 1]) {
      dome(k * 29, 44, 13, fer, 8, true);
      tree(k * 45, 12, 10);
    }
    step(0, 59, 31, 11, 8);
    end();
  }
  box(286, 2969, 120, 112, "#c5bf9d");
  for (let n = 0; n < 4; n++) {
    toit(311, 2980 + n * 25, 33, 18, 0, pale);
    toit(379, 2984 + n * 25, 26, 18, 0, rouge);
  }
  tree(354, 3055, 10);
  disc(349, 3027, 7, pierre);
  disc(349, 3027, 5.2, "#75a497");
}
module.exports = { ville, wall, rues, ponts, bassin, lotissements, distribuer, parks };
