// En dehors des villes. Cohérence des empreintes, des ombres et du repère de coupe.
// Les plantes du paysage sont exportées à part. Les arbres isolés d’architecture
// restent des objets du registre des implantations.
"use strict";
const {
  outil,
  hasard,
  rouge,
  ardoise,
  bleu,
  pale,
  pailles,
  murs,
  fer,
  clair,
  gold,
} = require("./pinceaux.cjs");
const { R, curves, aplat, joins, H, marches } = require("./geographie.cjs"),
  { jardin } = require("./bourgs.cjs");
const { abs, min, max, sin, cos, hypot, PI: p, atan2, round, sqrt } = Math,
  tau = p * 2;
const postes = [];
function lieu(nom, x, y, r, fn) {
  postes.push({ nom, x, y, r, fn });
}
function banc(o, x, y, w, a = 0) {
  o.at(x, y, a);
  o.box(-w / 2 + 0.24, -0.18, w, 0.76, "#33273b89");
  for (let k = 0; k < 3; k++) o.box(-w / 2, -0.34 + 0.23 * k, w, 0.17, "#895938");
  for (let d of [-1, 1]) o.box(d * (w * 0.5 - 0.3) - 0.12, -0.38, 0.24, 0.79, "#464e51");
  o.end();
}
function sol(V, x, y, b, a = 0, rose = false) {
  const { at, end, poly, r, grad, line } = V;
  at(x, y, a, b);
  const pts = [],
    factor = r(0.6, 1);
  for (let i = 0; i < 17; i++) {
    let t = (tau * i) / 17,
      k = r(0.82, 1.02);
    pts.push([cos(t) * k, sin(t) * k * factor]);
  }
  poly(
    pts.map(([x, y]) => [x + 0.19, y + 0.18]),
    "#23263d6b",
  );
  poly(pts, rose ? "#784643" : "#795844");
  const cols = rose ? ["#f2a670", "#d67456", "#824751"] : ["#f5d399", "#d8ab73", "#8a6555"];
  for (let i = 0; i < 17; i++) {
    const [u, v] = pts[i],
      [x, y] = pts[(i + 1) % 17];
    poly(
      [
        [u, v],
        [x, y],
        [x * 0.74 - 0.05, y * 0.68 - 0.1],
        [u * 0.74 - 0.05, v * 0.68 - 0.1],
      ],
      u + v < -0.28 ? cols[0] : r() > 0.5 ? cols[2] : cols[1],
    );
  }
  poly(
    pts.map(([x, y]) => [x * 0.74 - 0.05, y * 0.68 - 0.1]),
    grad(0, 0, 0.92, cols),
  );
  for (let j = 0; j < 20; j++) {
    const a = r(-0.48, 0.46),
      b = r(-0.29, 0.21);
    line(a, b, a + r(0.025, 0.16), b + r(-0.06, 0.025), j % 3 ? "#ffedbc61" : "#805b564a", 0.019);
  }
  end();
}
function bassin(V, x, y, a, b, cap = 0, hue = 0) {
  const { at, end, poly, ellipse, disc, grad, r, choice, line, g } = V;
  at(x, y, cap);
  const ring = Array.from({ length: 99 }, (_, i) => {
    const t = (tau * i) / 99,
      k = 1 + 0.07 * sin(3 * t) + 0.06 * cos(5 * t) + 0.038 * sin(8 * t) + r(-0.02, 0.02);
    return [cos(t) * k * a, sin(t) * k * b];
  });
  const col = hue ? ["#bffff0", "#70cbc0", "#3896a4"] : ["#86dccc", "#3aa3af", "#22546d"];
  for (const [f, c] of [
    [1.14, "#574d40"],
    [1.1, "#d9c690"],
    [1.04, "#e4f6c2"],
    [1, grad(0, 0, max(a, b), col)],
    [0.85, "#105d843e"],
  ])
    poly(
      ring.map(([x, y]) => [x * f, y * f]),
      c,
    );
  for (let i = 0; i < ring.length; i++) {
    const [x, y] = ring[i];
    if (r() > 0.65) sol(V, x * 1.08, y * 1.08, r(0.022, 0.08) * b, r(-p, p));
  }
  for (let i = 0; i < max(94, a * b * 0.37); i++) {
    let t = r(0, tau),
      k = sqrt(r()) * 0.84,
      x = a * cos(t) * k,
      y = b * sin(t) * k;
    line(
      x,
      y,
      x + r(0.15, 1.2) * min(3, a / 6),
      y + r(-0.14, 0.14),
      choice(["#b1ffed88", "#e4ffffa6", "#195d8142", "#87e5c033"]),
      r(0.04, 0.31),
    );
    if (i % 27 === 0) disc(x, y, 0.32, "#ffffffb5");
  }
  end();
}
function blocs(V, points, largeur, b = 2, n = 4, rose = false) {
  for (let i = 1; i < points.length; i++) {
    let [x, y] = points[i - 1],
      [u, v] = points[i],
      D = hypot(u - x, v - y);
    const count = Math.ceil(D / b);
    for (let j = 0; j < count; j++) {
      const l = (j + 0.5) / count;
      const a = atan2(v - y, u - x);
      for (let d of [-1, 1]) {
        const w = (largeur + V.r(0.2, n)) * d;
        sol(V, x + l * (u - x) - w * sin(a), y + l * (v - y) + w * cos(a), V.r(0.53, 1.1) * b, a, rose);
      }
    }
  }
}
function circulaire(x, y, d, b) {
  return Array.from({ length: b }, (_, i) => [x + d * cos((i * tau) / b), y + d * sin((i * tau) / b)]);
}
lieu("marches", -83, -4353, 102, (V) => {
  const { r, line, box, poly, stone, disc, path, at, end, step, keep } = V;
  const front = [
    [-108, -41],
    [-72, -25],
    [-46, -19],
    [-21, -27],
    [-7, -23],
    [10, -28],
    [31, -19],
    [54, -12],
    [80, -24],
  ];
  for (let i = 0; i < front.length - 1; i++) {
    const [x, y] = front[i],
      [u, v] = front[i + 1];
    poly(
      [
        [x, y],
        [u, v],
        [u + 2, v + 27],
        [x + 2, y + 26],
      ],
      i % 2 ? "#ae7657" : "#976355",
    );
    for (let j = 0; j < 22; j++) {
      const t = r(),
        X = x + (u - x) * t,
        Y = y + (v - y) * t;
      line(X, Y, X + r(0.4, 2.1), Y + r(15, 27), j % 3 ? "#673e4345" : "#e7be725d", r(0.4, 1.9));
    }
    for (let j = 0; j < 8; j++) {
      const t = j / 8;
      sol(V, x + (u - x) * t, y + (v - y) * t, 3.8 + r(0, 2.6), -0.2);
    }
  }
  for (let d of [-1, 1]) {
    let pts = [
      [d * 3, -1],
      [d * 11, 2],
      [d * 15, 9],
      [d * 19, 14],
      [d * 24, 23],
      [d * 27, 28],
    ];
    for (let [x, y] of pts) {
      if (d < 0 || x > 19) sol(V, x, y, 4.4, r(0, 6));
    }
  }
  // Les paliers reposent sur une saillie étagée, solidaire de la falaise.
  poly(
    [
      [-8, -7],
      [22, -6],
      [27, 3],
      [22, 15],
      [17, 28],
      [-1, 30],
      [-5, 24],
      [-6, 9],
    ],
    "#5b444487",
  );
  for (let j = 0; j < 4; j++) {
    const k = j * 8;
    poly(
      [
        [-4, k - 7],
        [20, k - 7],
        [20, k + 1],
        [18, k + 4],
        [-1, k + 4],
        [-3, k + 2],
      ],
      j % 2 ? "#b4805d" : "#a57257",
    );
    line(-1, k + 3, 18, k + 3, "#90644c", 1.3);
    for (let i = 0; i < 42; i++) sol(V, r(-2, 18), k + r(-2, 1.35), r(0.7, 1.8), r(-0.6, 0.6));
  }
  for (let i = 1; i < marches.length; i++) {
    let a = marches[i - 1],
      b = marches[i],
      ang = atan2(b[1] - a[1], b[0] - a[0]);
    at(a[0] + 83, a[1] + 4353, ang - p / 2);
    if (a[2] !== b[2]) step(0, 0, 3.4, 16, 48);
    else V.pave(-1.74, 0, 3.48, hypot(a[1] - b[1], a[0] - b[0]), 0.85);
    for (let k of [-1, 1]) line(k * 1.85, 0, k * 1.85, hypot(a[1] - b[1], a[0] - b[0]), "#9b8261", 0.4);
    end();
  }
  keep("escalier", 8, 12, 20, 28, 0);
  V.pave(-2.6, -2.5, 5.2, 5.1, 0.94);
  keep("seuil", 0, 0, 5.2, 5.1, 0);
  box(-2.1, -3, 4.2, 1.43, "#4a3530");
  box(-1.6, -2.8, 3.2, 0.9, "#7c5235");
  for (let d of [-1, 1]) {
    stone(d * 2 - 1, -3.6, 1.6, 1.55);
    disc(d * 2, -2.8, 0.45, gold);
  }
  for (let i = 0; i < 38; i++) V.fl(r(-33, -7), r(19, 41), r(0.3, 0.96));
});
lieu("pont", -1830, -2820, 120, (V) => {
  const { at, end, box, path, line, poly, disc, piste, r } = V;
  at(0, 0, p / 4);
  poly(
    [
      [-8, -24],
      [8, -21],
      [6, -4],
      [8, 23],
      [-9, 24],
      [-6, 8],
    ],
    "#50343b77",
  );
  path("M -9 -20 Q -3 -12 -6 15 L -11 22 L 10 21 Q 4 6 8 -21 Z", "#dab073");
  for (let i = -19; i < 20; i += 1.3)
    for (let d of [-1, 1]) sol(V, d * (5.2 + i * i * 0.008), i, r(0.41, 1.6), p / 2);
  piste("M0 -50 V50", 4.2);
  for (let i = 0; i < 38; i++)
    V.fl((i % 2 ? 1 : -1) * r(4.5, 8), r(20, 29) * (i % 3 ? 1 : -1), r(0.26, 0.65));
  end();
  V.keep("pont-roche", 0, 0, 43, 12, -p / 4);
});
lieu("creux", -2110, -2570, 90, (V) => {
  V.fond(0, 0, 73, ["#bdcf6c", "#94b55a", "#54754a00"]);
  retracer(V, -2110, -2570, 76, 76, ["creux", "liaison", "ouest-haut"]);
  for (let i = 0; i < 109; i++) {
    const a = (tau * i) / 109,
      k = V.r(0.89, 1.06);
    let x = cos(a) * 59 * k,
      y = sin(a) * 43 * k;
    if ((x < -43 && y > 3 && y < 18) || (x > 24 && y < 0) || (x > 6 && x < 26 && y > 0)) continue;
    V.tree(x, y, V.r(1.3, 3.45), 3);
    V.fl(x * 0.93, y * 0.91, V.r(0.5, 1.2));
  }
  for (let i = 0; i < 125; i++) V.fl(V.r(-23, -4), V.r(-28, 22), V.r(0.21, 0.56), "#fff5b3");
});
lieu("cuvette", -840, 270, 146, (V) => {
  const { ellipse, r, tree, line } = V;
  ellipse(0, 0, 29, 106, "#886d435a");
  ellipse(0, 0, 25, 100, "#739749");
  ellipse(0, 0, 23, 96, "#8bab54");
  ellipse(0, 0, 20, 92, V.grad(0, 0, 78, ["#cddb76", "#9bb952"]));
  for (let i = 0; i < 1320; i++) {
    let k = sqrt(r()),
      a = r(0, tau),
      x = k * cos(a) * 23,
      y = k * sin(a) * 94;
    line(x, y, x + r(-0.5, 1), y - 0.54, r() > 0.36 ? "#fff1a77b" : "#455e4655", r(0.09, 0.49));
  }
  for (let i = 0; i < 146; i++) {
    let a = (tau * i) / 146;
    if (abs(cos(a)) < 0.24) continue;
    sol(V, cos(a) * 25.9, sin(a) * 101, r(0.61, 2.1), a);
  }
  retracer(V, -840, 270, 29, 106, ["bassin", "defile"]);
  // Buissons sur la crête d’observation.
  for (let i = 0; i < 21; i++)
    tree(-94 + 28 * cos(i * 0.12 - 1.2), -41 + 42 * sin(i * 0.12 - 1.2), r(1.8, 4.2), 3);
});
lieu("vallon", -2640, -3200, 88, (V) => {
  const { r, poly, path } = V;
  for (let d of [-1, 1])
    for (let i = 0; i < 37; i++) {
      const x = r(-54, 46),
        y = d * (r(12, 23) + abs(x) * 0.19);
      sol(V, x, y, r(2.4, 7.3), r(-0.4, 0.4));
    }
  poly(
    [
      [-13, -12],
      [-5, -16],
      [11, -14],
      [17, -10],
      [4, -9],
      [-8, -8],
    ],
    "#e6bb7c",
  );
  path("M-13 -12L-8 -8L4 -9L17 -10", "#ffdda1", 0.57);
});
lieu("filon", 1540, -1530, 94, (V) => {
  const { r, line, box, at, end, path } = V;
  for (let i = 0; i < 165; i++) {
    let x = r(-65, 58),
      y = (i % 2 ? 1 : -1) * r(14, 32);
    sol(V, x, y, r(1.3, 5.6), r(-1, 1), true);
  }
  for (let [w, c] of [
    [4.7, "#754236"],
    [3.3, "#b8a269"],
    [1.9, "#55b795"],
    [0.71, "#e4f7bd"],
  ])
    path("M-42 -16L-30 -18L-21 -12L-8 -15L4 -12L13 -15L32 -13L53 -22", c, w);
  for (let i = 0; i < 63; i++) V.disc(r(-42, 45), r(-15, -12), r(0.15, 0.43), i % 2 ? "#e1f3a5" : "#518f88");
  box(-5, -11, 11, 5, "#352b3a");
  for (let j of [-5, 0, 5]) line(j, -12, j, -6, "#865b3c", 0.91);
  line(-6, -6.8, 6, -6.8, "#dba96d", 1.3);
  V.keep("etai", 0, -9, 12, 5, 0);
});
lieu("grotte", -1740, 4120, 48, (V) => {
  for (let j = 0; j < 21; j++)
    sol(V, 13 * cos((tau * j) / 34 - 0.21), 16 * sin((tau * j) / 34 - 0.21) + 2, V.r(2.4, 6.6), V.r(-p, p));
  V.ellipse(0, 3, 7, 5.7, "#162433");
  V.ellipse(-1, 1, 5, 4.6, "#213a46");
  V.path("M -3 1 Q 1 -1 4 3", "#52afb9", 1.54);
  for (let i = 0; i < 21; i++) {
    const a = V.r(-5, 5);
    V.line(a, 2, a + 0.32, 2 + V.r(0.3, 1.2), "#abe3db", 0.11);
  }
  V.keep("passage", 0, 0, 10, 7, 0);
});
lieu("source", -1400, 4410, 118, (V) => {
  const { tree, fl, line, r, fond, toit, keep, path } = V;
  fond(0, 0, 96, ["#dbdf84", "#aed064", "#9fb664", "#659b6500"]);
  for (let j = 0; j < 144; j++) {
    const a = (tau * j) / 144,
      u = sin(a * 9) * 2 + 3.45 * cos(a * 5) + r(-1, 1);
    const x = (84 + u) * cos(a),
      y = (77 + u) * sin(a);
    if (j % 2 === 0) sol(V, x + 3 * cos(a), y + 4 * sin(a), r(3.7, 7.8), a + p / 2);
    sol(V, x, y, r(2.6, 6.1), a + p / 2);
    if (j % 4 === 0) for (let k = 0; k < 8; k++) fl(x * 0.84 + r(-4, 4), y * 0.84 + r(-4, 4), r(0.23, 0.71));
  }
  V.ellipse(-50, -30, 4, 2.1, "#30303b", 0.45);
  for (let a = 1; a < 4.8; a += 0.29)
    sol(V, -50 + 5.9 * cos(a + 0.79), -30 + 4.4 * sin(a + 0.79), r(0.85, 1.9), a);
  bassin(V, -26, -5, 9.3, 6.4, 0.17, 1);
  for (let [w, c] of [
    [3.5, "#946d42"],
    [2.62, "#2796aa"],
    [1.42, "#7dded3"],
    [0.28, clair],
  ])
    path("M-50 -30 Q -59 -20 -42 -15 T -29 -9", c, w);
  retracer(V, -1400, 4410, 92, 92, ["jardin"]);
  tree(-4, -12, 9.4, 2);
  toit(27, 4, 10, 8, 0, pailles, true, "cabane");
  jardin(V, 32, 18, 14, 9);
  for (let j = 0; j < 6; j++) line(24 + j * 2.7, 23, 24 + j * 2.7, 25, "#785a38", 0.24);
  V.disc(19.35, 20.56, 0.84, "#34262d77");
  V.rocher(19, 20, 0.75);
  keep("rocher", 19, 20, 1.5, 1.5, 0);
  for (let i = 0; i < 390; i++) {
    const a = r(0, tau),
      d = r(42, 70);
    fl(d * cos(a), d * sin(a), r(0.12, 0.62), V.choice(["#f3edc4", "#fbc556", "#c8acee"]));
  }
});
lieu("tour", ...H, 185, (V) => {
  // Coupe du fût extérieur. Les deux cornes encadrent la façade nord-ouest.
  const { r, disc, line, poly, path, at, end, box, stone, keep, grad } = V;
  disc(15, 18, 129, "#12264061");
  disc(7, 7, 128, "#182e3f81");
  disc(0, 0, 125, grad(0, 0, 134, ["#83929f", "#445269", "#192634"]));
  for (let d of [23, 45, 68, 85, 101, 115, 123]) {
    disc(0, 0, d, "#172738", 2.5);
    disc(0, 0, d - 0.5, "#c28f5b", 1.32);
    disc(0, 0, d - 1, "#ffdf95", 0.4);
    for (let j = 0; j < 64; j++) {
      const a = (tau * j) / 64;
      at(0, 0, a);
      line(d - 6, 0, d, 0, "#25394d", 0.53);
      if (j % 2 === 0) box(d - 5, -0.88, 2, 1.76, j % 4 ? "#f5d08a" : "#6c777f");
      end();
    }
  }
  for (let i = 0; i < 40; i++) {
    at(0, 0, (tau * i) / 40);
    stone(114, -3, 10, 6, "#72818e");
    box(115, -2, 7, 4, "#243948");
    box(116, -1, 3, 2, "#b88d59");
    end();
  }
  at(0, 0, -Math.atan(0.75));
  for (let f of [-1, 1]) {
    V.g.save();
    V.g.scale(f, 1);
    const d = "M37 -72 C78 -71 95 -112 81 -136 Q80 -137 82 -137 C120 -101 94 -47 51 -43Z";
    path(d, "#1a2738", 5.2);
    path(d, V.lin(45, -104, 87, -41, ["#ffe9b0", "#bd9071", "#846654", "#3c4050"]));
    path("M42 -72 C78 -71 95 -112 81 -136", "#fff3cc", 2.5);
    for (let j = 0; j < 5; j++)
      line(47 + j * 6, -68 - j * j * 0.72, 51 + j * 7, -46 - j * j * 1.08, "#3d3c4f81", 1.3);
    V.g.restore();
  }
  V.pave(-8, -139, 16, 15, 2);
  box(-6, -126, 12, 4, "#161924");
  box(-5, -125, 10, 0.88, "#fbd16f");
  for (let d of [-1, 1])
    for (let j of [127, 137]) {
      stone(d * 9 - 1.6, -j - 1.6, 3.2, 3.2);
      disc(d * 9, -j, 0.9, "#ffb05f");
    }
  end();
  disc(0, 0, 17, "#233344");
  disc(0, 0, 13, "#af8059", 1);
  disc(0, 0, 6.8, "#112937");
  for (let j = 0; j < 8; j++) {
    at(0, 0, (j * tau) / 8);
    poly(
      [
        [0, 17],
        [2.5, 11],
        [0, 9],
        [-2.5, 11],
      ],
      gold,
    );
    end();
  }
  keep("tour", 0, 0, 250, 250, 0);
});
// Les confins portent des compositions libres. Semis local, indépendant des autres sites.
lieu("fossiles", 1050, -3710, 43, (V) => {
  const { r, at, end, disc, line } = V;
  at(-9, -12, 0.34);
  sol(V, 0, 0, 9, 0.19);
  let u = 0,
    v = 0;
  for (let i = 0; i < 121; i++) {
    const a = (4 * p * i) / 120,
      d = (5 * i) / 120,
      x = cos(a) * d,
      y = sin(a) * d;
    line(u, v, x, y, "#6b4c39", 0.16 + 0.42 * d);
    line(u, v, x, y, "#f3d09a", 0.09 + 0.34 * d);
    if (!(i % 3)) line(x * 0.83, y * 0.83, x * 1.17, y * 1.17, "#8a6138", 0.11);
    u = x;
    v = y;
  }
  end();
  for (let j = 0; j < 5; j++) sol(V, 9 + j * 0.35, -15, 3.8 - 0.65 * j, 0);
});
lieu("verger", 3380, -1990, 145, (V) => {
  const { at, end, box, tree, toit, fl, r, line, stone } = V;
  for (const [x, y, a, num] of [
    [-56, 52, -0.23, 9],
    [27, -51, -0.14, 8],
  ]) {
    at(x, y, a);
    box(-29, -25, 64, 51, "#c0bb5c");
    box(-31, -22, 65, 41, "#a4a950");
    for (let b of [-25, 21]) {
      line(-33, b, 35, b, "#7c693e", 1.3);
      for (let j = 0; j < 42; j++) stone(-33 + j * 1.61, b, 1.56, 1);
    }
    for (let i = 0; i < num; i++)
      for (let j = 0; j < 6; j++) {
        const u = -26 + i * 7.2 + r(-0.6, 0.6),
          v = -20 + j * 7.4 + r(-0.54, 0.54);
        tree(u, v, r(2.2, 3.31), 3, "jaune");
        if (i % 3 === 0) fl(u + 2, v + 2, 0.65);
      }
    end();
  }
  toit(13, -6, 16, 11, -0.16, rouge, true, "pressoir");
  toit(-12, 14, 9, 7, 0.21, pailles, true, "hangar");
  for (let i = 0; i < 9; i++) V.disc(8 + i * 1.16, 3 + (i % 2), 0.54, "#704938");
});
lieu("sources", 3540, 113, 179, (V) => {
  const { path, tree, fl, at, end, r } = V;
  for (let j = 0; j < 3; j++) {
    const x = -53 + j * 50,
      y = -26 + 32 * j,
      a = 38 - 4 * j,
      b = 22 - 2 * j;
    V.ellipse(x, y, a * 1.34, b * 1.7, "#ffedd2", -0.22);
    bassin(V, x, y, a, b, -0.22, 1);
    for (let i = 0; i < 27; i++)
      V.line(x + 20 + i * 0.66, y + 6, x + 22 + i * 0.68, y + 10, i % 3 ? "#d5fff3" : "#84d1d1", 0.98);
  }
  for (let i = 0; i < 90; i++) {
    let a = r(0, tau);
    tree(114 * cos(a), 84 * sin(a), r(2.4, 6.7), 3, "jaune");
  }
});
lieu("mare", 2470, 3100, 160, (V) => {
  const { at, end, r, tree, disc, box, line } = V;
  bassin(V, 0, 0, 103, 71, 0.16);
  for (let i = 0; i < 128; i++) {
    let a = r(0, tau),
      k = r(1, 1.15);
    tree(105 * cos(a) * k, 78 * sin(a) * k, r(2.15, 7.6), 2);
  }
  for (let i = 0; i < 47; i++) {
    let a = r(0, tau);
    disc(75 * cos(a), 48 * sin(a), r(0.38, 1.32), "#5d975c");
  }
  for (let j = 0; j < 121; j++) {
    const a = -0.21 + j * 0.012;
    at(91 * cos(a), 63 * sin(a), atan2(63 * cos(a), -91 * sin(a)));
    box(-0.48, -1.7, 0.86, 3.6, j % 4 ? "#af8059" : "#c89d6a");
    line(-0.45, -1.5, 0.4, -1.5, clair, 0.12);
    if (j % 9 === 0) {
      disc(0, -1.7, 0.48, "#634226");
      disc(-0.08, -1.8, 0.33, gold);
    }
    end();
  }
});
lieu("citerne", -3610, -2360, 54, (V) => {
  V.eauVive(-11, -9, 4.8);
  V.hedge(-17, -6, -17, 1, 1.6);
  banc(V, -9, -16, 3, 0.54);
  for (let j = 0; j < 18; j++) sol(V, V.r(9, 27), V.r(-30, -18), V.r(0.5, 3.2), 0, true);
});
lieu("col", -3120, 2990, 54, (V) => {
  const { disc, stone, box, line, r, tree, toit } = V;
  for (let d of [14, 12, 10, 8]) disc(-16, 9, d, d % 4 ? "#edd4a1" : "#977454");
  toit(-16, 9, 11, 11, 0.16, bleu, true, "kiosque", { croupe: true });
  for (let d of [-1, 1]) for (let i = 0; i < 4; i++) V.fl(-16 + d * 10, 3 + i * 3, 1, "#eab051");
  banc(V, -14, 18, 4);
});
lieu("rotonde", 1140, 4110, 64, (V) => {
  V.disc(0, 0, 17, "#51464c");
  V.disc(0, 0, 15.5, "#d4b481");
  V.disc(0, 0, 12, "#695f55");
  for (let i = 0; i < 22; i++) {
    V.at(0, 0, (i * tau) / 22);
    V.poly(
      [
        [0, 1.7],
        [1.55, 9],
        [0, 13],
        [-1.55, 9],
      ],
      i % 2 ? "#a88457" : "#e6d5aa",
    );
    V.end();
  }
  for (let d of [-1, 1]) {
    V.stone(0.5, 15 * d - 2.2, 4.5, 4.5);
    V.box(1.5, 15 * d - 1.3, 2.4, 2.6, "#82613e");
    V.keep("pilier", 2.75, 15 * d, 4.5, 4.5, 0);
    for (let j = 0; j < 10; j++) V.fl(V.r(-15, -4), d * V.r(18, 23), V.r(0.35, 0.8), "#f76b4e");
  }
});
lieu("oued", -4350, 860, 128, (V) => {
  const { r, at, end, line, box, stone, keep } = V;
  at(-32, -12, 0.32);
  for (let i = 0; i < 9; i++) {
    let j = (i - 4) * 12;
    if (i === 2 || i === 6) {
      sol(V, 0, j, 3.4, 0.72, true);
      continue;
    }
    stone(-3, j - 4, 6, 8);
    line(0, j - 6, 0, j + 6, "#c79776", 4.4);
    line(0, j - 6, 0, j + 6, "#725654", 2.4);
    keep("aqueduc", 0, j, 6, 8, 0);
  }
  end();
});
lieu("pigeonnier", 2770, -2330, 35, (V) => {
  V.dome(11, 5, 5.2, rouge);
  V.keep("colombier", 11, 5, 10.4, 10.4, 0);
  for (let j = 0; j < 5; j++) V.tree(15 + 4 * j, 14 + 2 * j, 2.31, 3);
});
lieu("carriere", 2210, -1770, 80, (V) => {
  for (let j = 0; j < 4; j++)
    for (let i = 0; i < 11; i++) {
      V.at(-40 + 7 * i, -39 + j * 6, 0.21);
      V.stone(-2, -2, 5.8, 4.5, "#da845a");
      V.box(-1.6, -1.6, 4.8, 0.54, "#964c41");
      V.end();
    }
});
lieu("ocres", -2350, 1505, 55, (V) => {
  for (let j = 0; j < 3; j++) bassin(V, -31 + j * 6, 7 + 12 * j, 6 + j, 4, 0.72, 1);
  for (let i = 0; i < 50; i++) sol(V, V.r(-40, -20), V.r(-11, 1), V.r(0.34, 2.1), -0.2, true);
});
lieu("gours", 3050, 1580, 64, (V) => {
  for (let i = 0; i < 7; i++) bassin(V, 22 + i * 3.1, -40 + i * 6, 7 - i * 0.47, 4.6, -0.6, 1);
});
lieu("cascade", 2870, 2160, 50, (V) => {
  bassin(V, 19, 4, 9, 8, 0.21, 1);
  for (let i = 0; i < 20; i++)
    V.line(12 + i * 0.45, -42, 15 + i * 0.43, 0, i % 3 ? "#97e3d7" : "#fdfde5", 0.65);
  for (let i = 0; i < 60; i++) V.disc(V.r(13, 25), V.r(-5, 5), V.r(0.18, 0.71), "#ffffff84");
});
lieu("abri", 1715, -3240, 49, (V) => {
  V.toit(-16, 8, 10, 7, 0.13, pailles, true, "refuge");
  V.hedge(-24, 17, -8, 17, 1.35);
  banc(V, -8, 10, 3, p / 2);
  V.tree(-25, 7, 5, 3);
});
lieu("pierre-ronde", -105, -1420, 40, (V) => {
  V.disc(0, -14, 7, "#8d8054");
  V.disc(0, -14, 6.5, "#ecd5ae");
  for (let j = 0; j < 19; j++) {
    let a = (tau * j) / 19;
    V.at(cos(a) * 5.5, -14 + sin(a) * 5.5, a);
    V.line(-0.8, 0, 0.8, 0.18, "#87645c", 0.3);
    V.end();
  }
  sol(V, 0, -14, 1.8, 0.34);
});
for (let [nom, x, y, count, angle] of [
  ["arc", -2480, 2280, 8, -0.52],
  ["aiguilles", -3340, -2810, 13, 0.83],
  ["terrasses", -4110, -1170, 9, 0.11],
  ["corniche", 2460, -2770, 8, 0.84],
  ["selle", -2160, 940, 9, 0.53],
  ["falaises", -3680, 1910, 12, 0.85],
  ["flanc", 3900, -1160, 11, -0.55],
  ["spire", 3450, 1140, 16, 0.22],
  ["chemin", 524, -2390, 6, 0.47],
  ["lacets", -890, 1700, 9, -0.17],
  ["defile", -621, 1030, 6, -0.31],
  ["ocre", -2730, 2800, 11, 0.43],
  ["rampe", -1940, 3760, 10, 0.3],
  ["passage", 4550, -100, 4, 1.3],
]) {
  lieu(nom, x, y, 93, (V) => {
    const { at, end, r, line } = V;
    at(0, 0, angle);
    for (let j = 0; j < count; j++) {
      let i = r(13, 35) * (j % 2 ? 1 : -1),
        k = r(-28, 31);
      for (let c = 0; c < 3; c++)
        sol(V, i - c * 0.9, k - c * 0.63, (6 - c * 1.7) * r(0.74, 1), r(-1, 1), y < 2600);
      if (j % 3 === 0) V.fl(i + 4, k + 5, r(0.3, 1.3));
    }
    if (nom === "arc") {
      V.path("M -19 -5 Q-4 -1 16 -8", "#765442", 7);
      V.path("M -19 -5 Q-4 -1 16 -8", "#dcaa77", 5);
      V.path("M -19 -7 Q-4 -3 16 -10", "#ffdfa7", 1);
    }
    end();
  });
}
lieu("roseaux", 1950, 3415, 50, (V) => {
  for (let i = 0; i < 72; i++) {
    const x = V.r(-26, 23),
      y = V.r(-22, -7);
    V.line(x, y, x - 0.87, y - 1.7, V.choice(["#edd898", "#97bb61", "#4f8047"]), 0.46);
  }
});
function retracer(V, cx, cy, rx, ry, ids) {
  const g = V.context;
  g.save();
  g.beginPath();
  g.ellipse(0, 0, rx, ry, 0, 0, tau);
  g.clip();
  g.translate(-cx, -cy);
  for (const q of curves) if (ids.includes(q.id)) V.piste(q.d, q.width);
  g.restore();
}
function entaille(g, visible) {
  if (!visible(-1850, -2700, 680)) return;
  const V = outil(g, 1843),
    { r, poly, line } = V,
    pts = require("./geographie.cjs").faille;
  const marques = [];
  for (let i = 1; i < pts.length; i++) {
    const [x, y] = pts[i - 1],
      [u, v] = pts[i],
      a = atan2(v - y, u - x),
      dx = cos(a),
      dy = sin(a);
    const n = Math.ceil(hypot(u - x, v - y) / 2.3);
    for (let j = 0; j < n; j++) {
      const X = x + ((u - x) * j) / n,
        Y = y + ((v - y) * j) / n;
      const taper = min(1, max(0, (Y + 3210) / 136), max(0, (-2240 - Y) / 126));
      const b = taper * (14 + 1.6 * cos(X * 0.045) + sin(Y * 0.11) + r(-1.6, 1.7));
      marques.push([X, Y, dy * b, -dx * b, a]);
    }
  }
  for (const [w, c] of [
    [1.23, "#8c6247"],
    [1.07, "#de9966"],
    [0.93, "#a76d49"],
    [0.69, "#6b4c42"],
    [0.53, "#48394a"],
  ]) {
    const gauche = marques.map(([x, y, a, b]) => [x + a * w, y + b * w]);
    const droite = marques.map(([x, y, a, b]) => [x - a * w, y - b * w]).reverse();
    poly([...gauche, ...droite], c);
  }
  for (let [x, y, a, b, cap] of marques) {
    for (let h of [1, -1]) {
      const d = r(0.89, 1.13) * h;
      if (r() > 0.12) sol(V, x + a * d, y + b * d, r(0.41, 2.88), cap + r(-0.5, 0.5));
      line(
        x + a * h * 0.56,
        y + b * h * 0.56,
        x + a * d,
        y + b * d,
        r() > 0.5 ? "#dc926579" : "#5633447a",
        r(0.3, 1),
      );
    }
    const l = r(-0.48, 0.48);
    if (r() > 0.37) sol(V, x + a * l, y + b * l, r(0.13, 1.1), cap);
  }
}
function dessiner(g, visible, keep) {
  for (const [k, q] of postes.entries())
    if (visible(q.x, q.y, q.r)) {
      const o = outil(g, 2007 + 257 * k, keep);
      o.context = g;
      o.at(q.x, q.y);
      q.fn(o);
      o.end();
    }
}
function bord(g, visible) {
  const V = outil(g, 41),
    { disc, at, end, box, poly, line } = V;
  for (const [w, c] of [
    [20, "#344654"],
    [17, "#a1a99e"],
    [13, "#426176"],
    [8, "#9f9784"],
    [5, "#ffdea4"],
    [3, "#4f5b62"],
  ])
    disc(0, 0, R - 9, c, w);

  for (let j = 0; j < 380; j++) {
    let a = (tau * j) / 380 + sin(j * 0.37) * 0.0004,
      u = R * cos(a),
      v = R * sin(a),
      fort = j % 11 === 0 && j !== 0;
    if (!visible(u, v, 90)) continue;
    at(u, v, a);
    for (let i = -1; i <= 1; i++) {
      box(-16, i * 27, 14, 1.4, "#253d4d");
      box(-10, i * 27, 7, 0.5, clair);
    }
    if (fort) {
      poly(
        [
          [-44, -9],
          [-22, -32],
          [8, -23],
          [32, 0],
          [8, 23],
          [-22, 32],
          [-44, 9],
        ],
        "#3e566a",
      );
      poly(
        [
          [-39, -7],
          [-24, -27],
          [7, -20],
          [24, 0],
          [7, 20],
          [-24, 27],
          [-39, 7],
        ],
        "#ceb175",
      );
      disc(-10, 0, 19, "#425263");
      disc(-10, 0, 14, "#d7c8aa");
      disc(-10, 0, 11, "#334d58");
      disc(-10, 0, 6, "#8dcbc9");
    }
    end();
  }
}
module.exports = { dessiner, postes, bord, entaille };
