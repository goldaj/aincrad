// Trois distributions différentes. Long terme, ces toitures portent leurs adresses
// dans le registre. Elles ne fixent ni le nombre de pièces, ni leur hauteur.
"use strict";
const {
  outil,
  hasard,
  rouge,
  pots,
  ardoise,
  bleu,
  pale,
  pailles,
  murs,
  fer,
  clair,
  gold,
} = require("./pinceaux.cjs");
const { U, M, T, curves, aplat, joins } = require("./geographie.cjs");
const { abs, min, max, sin, cos, hypot, PI: p, atan2, round } = Math,
  tau = p * 2;
const plans = [],
  rues = [];
function occupe(o, l) {
  // Intersection d’un segment avec une toiture orientée, gonflée de la demi-chaussée.
  const [u, v, a, b, ray] = l,
    d = ray + 0.78;
  if (abs(o.x - u) > abs(a) + o.r + d || abs(o.y - v) > abs(b) + o.r + d) return false;
  const ax = o.c * a + o.s * b,
    ay = o.c * b - o.s * a;
  const x = o.c * (u - o.x) + o.s * (v - o.y),
    y = o.c * (v - o.y) - o.s * (u - o.x);
  let de = 0,
    vers = 1;
  for (const [z, e, h] of [
    [x, ax, o.w / 2 + d],
    [y, ay, o.h / 2 + d],
  ]) {
    if (abs(e) < 1e-8) {
      if (abs(z) > h) return false;
      continue;
    }
    const a = (-h - z) / e,
      b = (h - z) / e;
    de = max(de, min(a, b));
    vers = min(vers, max(a, b));
    if (de > vers) return false;
  }
  return true;
}
const menu = {
  urbus: [rouge, pots, rouge, ["#efb575", "#b86341", "#845343"], murs, ardoise, rouge, pots],
  marome: [pailles, pots, ["#edbe8e", "#995e50", "#6b3f42"], pailles, pots, rouge],
  taran: [
    ardoise,
    bleu,
    ["#bfdbad", "#659a7e", "#35525a"],
    fer,
    ["#89b2a1", "#4b7263", "#304651"],
    ardoise,
    pots,
  ],
};
function distance(x, y, [u, v, a, b]) {
  const h = max(0, min(1, ((x - u) * a + (y - v) * b) / (a * a + b * b)));
  return hypot(x - u - a * h, y - v - b * h);
}
function separes(A, B, delta) {
  const u = A.x - B.x,
    v = A.y - B.y;
  if (u * u + v * v > (A.r + B.r + delta) ** 2) return true;
  const c = abs(A.c * B.c + A.s * B.s),
    s = abs(A.s * B.c - B.s * A.c);
  return (
    abs(u * A.c + v * A.s) > (A.w + c * B.w + s * B.h) * 0.5 + delta ||
    abs(u * A.s - v * A.c) > (A.h + c * B.h + s * B.w) * 0.5 + delta ||
    abs(u * B.c + v * B.s) > (B.w + c * A.w + s * A.h) * 0.5 + delta ||
    abs(u * B.s - v * B.c) > (B.h + c * A.h + s * A.w) * 0.5 + delta
  );
}
function projet(id, centre, R) {
  const [x0, y0] = centre,
    r = hasard(3781 + R),
    liste = [],
    traces = [],
    reserves = [],
    bords = [];
  function route(d, w) {
    const pts = aplat(d);
    for (let i = 1; i < pts.length; i++) {
      const [x, y] = pts[i - 1],
        [u, v] = pts[i];
      if (hypot(x - x0, y - y0) > R + 60 && hypot(u - x0, v - y0) > R + 60) continue;
      if (hypot(x - u, y - v) > 0.05) bords.push([x - x0, y - y0, u - x, v - y, w * 0.61]);
    }
  }
  for (const a of curves) route(a.d, a.width);
  function rue(points, w = 2.1) {
    const abs = points.map(([x, y]) => [+(x + x0).toFixed(2), +(y + y0).toFixed(2)]);
    const d = joins(abs, 0.2, new Set());
    route(d, w);
    const item = { bourg: id, d, width: w, points: abs };
    traces.push(item);
    rues.push(item);
  }
  function objet(type, x, y, w, h, ang = 0, col = null, strict = true) {
    const o = { type, x, y, w, h, ang, c: cos(ang), s: sin(ang), r: hypot(w, h) / 2, col };
    if (strict) {
      if (hypot(x, y) + o.r > R - 1 || reserves.some(([u, v, f]) => hypot(x - u, y - v) < f + o.r))
        return false;
      for (const l of bords) if (occupe(o, l)) return false;
      for (const b of liste) if (!separes(o, b, 1.51)) return false;
    }
    liste.push(o);
    return true;
  }
  const marque = (...a) => objet(...a, false);
  const anneau = (d, n, phase, x = 0, y = 0, large = 2.15) => {
    let q = [];
    for (let j = 0; j < n; j++) {
      const angle = (tau * j) / n + phase,
        L = d + r(-1.65, 1.65);
      q.push([x + L * cos(angle), y + L * sin(angle)]);
    }
    rue(q.concat([q[0]]), large);
  };
  if (id === "urbus") {
    reserves.push([0, 0, 29], [77, 0, 14], [0, -126, 14], [-105, 52, 24]);
    anneau(57, 18, 0.07);
    anneau(97, 26, 0.1);
    anneau(129, 31, 0.1, 0, 0, 2.55);
    rue([
      [-117, 0],
      [-114, -24],
      [-86, -39],
      [-64, -59],
      [-42, -90],
      [-39, -118],
      [-28, -129],
    ]);
    rue([
      [0, -117],
      [24, -117],
      [44, -98],
      [46, -67],
      [36, -46],
      [27, -34],
      [0, -31],
    ]);
    rue([
      [37, -47],
      [58, -52],
      [88, -51],
      [106, -41],
      [121, -39],
    ]);
    rue([
      [64, 12],
      [39, 34],
      [28, 58],
      [27, 93],
      [0, 105],
    ]);
    rue([
      [121, 2],
      [103, 42],
      [89, 60],
      [64, 75],
      [41, 98],
      [42, 122],
    ]);
    rue([
      [13, 113],
      [-33, 100],
      [-46, 79],
      [-40, 51],
      [-69, 14],
      [-78, 0],
    ]);
    rue([
      [-23, 126],
      [-49, 106],
      [-72, 91],
      [-87, 87],
      [-98, 78],
    ]);
    rue([
      [-130, 0],
      [-111, 22],
      [-86, 23],
      [-68, 42],
      [-41, 60],
      [0, 68],
    ]);
    rue([
      [92, -88],
      [91, -60],
      [86, -32],
      [79, -14],
    ]);
    rue([
      [25, 99],
      [46, 85],
      [61, 83],
      [71, 66],
      [66, 51],
      [60, 37],
      [60, 17],
    ]);
    marque("temple", 43, 0, 19, 14, 0, pale);
    marque("maison-cachee", -51, -92.5, 9.5, 8.2, 0, ardoise);
    marque("auberge", 70, 35, 13, 9, 0.06, rouge);
    marque("patisserie", -63, -46, 10, 9, 0, pots);
    for (let i of [-1, 1])
      for (let j of [0, 3, 4]) {
        const yy = 50 + j * 9.7;
        marque("auvent", i * 8, yy, 7.8, 4.2, p / 2, [bleu, rouge, pailles][(j + 2 + i) % 3]);
      }
    // Les maisons de rive suivent l’anneau, puis les rues se plient au relief.
  } else if (id === "taran") {
    reserves.push([34, 0, 24], [-28, -24, 13], [0, -70, 10]);
    anneau(74, 19, 0.03);
    rue([
      [0, -63],
      [-24, -58],
      [-46, -27],
      [-52, -11],
      [-48, 15],
      [-38, 27],
      [-16, 37],
      [12, 44],
      [26, 42],
    ]);
    rue([
      [-72, -6],
      [-52, -11],
      [-27, -10],
      [-18, 1],
      [0, 0],
    ]);
    rue([
      [-42, 57],
      [-22, 39],
      [-15, 25],
      [0, 0],
    ]);
    rue([
      [0, -35],
      [14, -46],
      [27, -51],
      [38, -62],
    ]);
    rue([
      [26, 42],
      [45, 47],
      [52, 50],
    ]);
    marque("fenetre", 11, 23, 11, 10, -0.62, ardoise);
    marque("taverne", -14, -37, 17, 11, 0.34, bleu);
    marque("loges", 34, -33, 9, 10, 0, fer);
    for (let i = 0; i < 16; i++) {
      if ([0, 6, 8, 9, 12].includes(i)) continue;
      let a = (tau * i) / 16;
      marque("taran-maison", 34 + 33 * cos(a), 33 * sin(a), 10.1, 10.6, a + p / 2, menu.taran[i % 6]);
    }
  } else {
    reserves.push([0, 0, 12], [57, 53, 21], [-48, -53, 18], [-71, 41, 20]);
    rue([
      [0, -1],
      [-13, -28],
      [-12, -46],
      [14, -66],
      [47, -45],
      [56, -29],
      [46, -12],
    ]);
    rue([
      [0, 29],
      [-28, 29],
      [-47, 24],
      [-52, 0],
    ]);
    rue([
      [-18, -30],
      [-35, -25],
      [-68, -24],
      [-80, -25],
    ]);
    marque("forge", 57, -10, 13, 10, 0.04, pots);
    marque("outils", 14, -11, 12, 8, 0, rouge);
    marque("halle", -9, 18, 14, 8, p / 2, pailles);
  }
  for (let n = 0; n < (id === "marome" ? 125 : id === "urbus" ? 10500 : 4400); n++) {
    const angle = r(-p, p),
      rad = Math.sqrt(r()) * (R - 6);
    let x = cos(angle) * rad,
      y = sin(angle) * rad;
    let a = angle + p * 0.5 + r(-0.15, 0.15);
    if (id === "urbus" && abs(x) < 45 && y > 25) a = p / 2 + r(-0.035, 0.035);
    if (id === "marome") a = round(a / (p / 2)) * (p / 2) + r(-0.31, 0.31);
    const k = menu[id],
      c = k[Math.floor(r(0, k.length))];
    if (n > 3000 && r() < 0.04) {
      const d = r(3.1, 7.5);
      objet("arbre", x, y, d, d, 0, null);
    } else if (n > 750) objet(id + "-maison", x, y, r(6.2, 11), r(5.2, 8.5), a, c);
    else objet(id + "-maison", x, y, r(9, 15.2), r(7.7, 10.5), a, c);
    if (id === "marome" && liste.length > 24) break;
  }
  for (let j = 0; j < 910; j++) {
    const d = r(3, 8);
    objet("arbre", r(-R, R), r(-R, R), d, d);
  }
  plans.push({ id, x0, y0, R, liste, traces });
}
projet("urbus", U, 139);
projet("marome", M, 88);
projet("taran", T, 85);
function cercle(V, x, y, b) {
  const { g, grad, disc, r, line, at, end, stone, choice } = V;
  at(x, y);
  disc(1, 1, b + 1.6, "#3e424e93");
  disc(0, 0, b + 1, clair);
  disc(0, 0, b, grad(0, 0, b, ["#fff6d8", "#e2d4b8", "#dbcdb2"]));
  for (let j = 1.2; j < b - 0.3; j += 1.38) {
    disc(0, 0, j, "#967d6969", 0.125);
    let n = round(j * 3.1);
    for (let i = 0; i < n; i++) {
      let a = (i + (j % 1)) * (tau / n),
        c = cos(a),
        s = sin(a);
      line(c * (j - 1.37), s * (j - 1.37), c * j, s * j, "#916e5f59", 0.11);
      if (r() > 0.65) line(c * (j - 0.98), s * (j - 0.98), c * (j - 0.29), s * (j - 0.29), "#fff5d761", 0.71);
    }
  }
  for (let j of [0.45, 0.82, 0.95]) {
    disc(0, 0, b * j, "#a28872", 0.84);
    disc(0, 0, b * j, "#fff9e0", 0.39);
  }
  for (let j = 0; j < 12; j++) {
    at(0, 0, (j * tau) / 12);
    const t = b * 0.81;
    V.poly(
      [
        [-1, t],
        [0, t - 2.7],
        [1, t],
        [0, t + 1.3],
      ],
      j % 3 ? "#8b8b74" : "#975e49",
    );
    end();
  }
  end();
}
function mesa(V, d, gates, vert = false) {
  const { disc, path, poly, at, end, grad, g, r, choice, line, box, stone } = V;
  const b = d - 9;
  disc(10, 14, d + 4, "#1836454f");
  disc(6, 8, d + 3, "#12283954");
  disc(0, 0, d + 1, "#735e42");
  disc(0, 0, d, grad(0, 0, d, ["#768167", "#b7b17b", "#80744d"]));
  disc(0, 0, b, grad(0, 0, b, ["#e6dcb1", "#e3d0a6", "#b7b280"]));
  // Petits jardins de cour, tomettes, terre et ombres à l’intérieur du cercle.
  for (let i = 0; i < 280; i++) {
    const a = r(0, tau),
      k = Math.sqrt(r()) * (b - 10),
      x = k * cos(a),
      y = k * sin(a);
    disc(x, y, r(3, 10), choice(["#af884c21", "#b1c75560", "#71925859", "#f1dcbe78", "#52673851"]));
    if (i % 3 === 0) V.fl(x, y, r(0.5, 1.5));
  }
  for (let i = 0; i < 4400; i++) {
    const a = r(0, tau),
      k = Math.sqrt(r()) * b,
      x = k * cos(a),
      y = k * sin(a);
    box(x, y, r(0.3, 1.94), r(0.3, 0.84), choice(["#fff6dc44", "#812f3219", "#3a653623"]));
  }
  // La crête est plus étroite que la coupe graphique des deux parois.
  for (let j = 0; j < 4; j++) disc(0, 0, b - j * 3, "#263944" + ["67", "47", "24", "0d"][j], 6);
  for (let j = 0; j < 530; j++) {
    let a = (j * tau) / 530,
      C = cos(a),
      S = sin(a),
      f = (C + S) * 0.5;
    let m = r(1, 3.8),
      q = b + r(-2, 1.5);
    line(
      C * (q + 1),
      S * (q + 1),
      C * (d - 1),
      S * (d - 1),
      choice(f < -0.15 ? ["#f2ce8a", "#ffe09f", "#d69568"] : ["#765345", "#936441", "#ae8055"]),
      m,
    );
    line(C * q, S * q, C * (q + 3), S * (q + 3), f > 0.21 ? "#ffd99e" : "#76615a", 1.24);
    line(
      C * (d - 3.4),
      S * (d - 3.4),
      C * (d - 0.86),
      S * (d - 0.86),
      choice(["#94a164", "#b4b96c", "#c5ce86", "#8b9b66"]),
      2.84,
    );
    if (j % 4 === 0) disc(C * (d - 2), S * (d - 2), r(0.38, 1.17), "#486e54");
    if (j % 7 === 1) V.rocher(C * (d - 6), S * (d - 6), r(0.8, 2.8));
    if (j % 6 === 1)
      for (let l = 0; l < 8; l++)
        disc(
          C * (d - 1) + r(-1, 1),
          S * (d - 1) + r(-1, 1),
          r(0.22, 1.03),
          choice(["#3d653c", "#698849", "#bae065"]),
        );
  }
  for (let a of gates) {
    at(0, 0, a);
    box(-6, d - 14, 12, 17, "#675451");
    box(-4.65, d - 14, 9.3, 17, "#c4b397");
    for (let x of [-1, 1]) {
      const u = x * 5.4;
      for (let j = 0; j < 5; j++) stone(u - 1, d - 12 + j * 2.7, 2.1, 2.5);
      disc(u, d - 10, 2.15, "#5a5554");
      disc(u - 0.1, d - 10.1, 1.6, clair);
      disc(u, d - 10, 1.29, "#487776");
    }
    end();
  }
}
function chapelle(V) {
  const { disc, box, poly, toit, stone, dome, keep, line } = V;
  // Le clocher est compris dans l’emprise rectangulaire de la nef.
  toit(43, 0, 19, 14, 0, pale, true, "temple");
  box(32, -6, 9, 12, "#cabdb0");
  dome(36, 0, 4.1, fer, 8, true);
  for (let y of [-7.2, 6.6]) for (let x of [41, 45, 49]) stone(x, y, 0.9, 0.8);
  line(42, 0, 51, 0, "#fff0ab", 0.65);
}
function portail(V) {
  const { disc, keep, box, stone, line, grad } = V;
  disc(0, 0, 6.5, "#fdf7df");
  disc(0, 0, 6.1, "#d4c8ae");
  disc(0, 0, 5.6, "#f9f4dc");
  disc(0, 0, 5.1, grad(0, 0, 5.1, ["#a4eff0", "#dcffff", "#efefce"]));
  for (let x of [-2.9, 2.9]) stone(x - 0.53, -0.85, 1.06, 1.7);
  box(-2.5, -0.35, 5, 0.7, "#459fb1");
  line(-2.5, 0, 2.5, 0, "#dffeff", 0.24);
  for (let k = 0; k < 4; k++) disc(0, 0, 1.9 + k * 0.66, "#ffffffaa", 0.17);
  keep("portail", 0, 0, 5, 1.65, 0);
}
function jardin(V, x, y, w, h, a = 0) {
  const { g, at, end, line, fl, tree, r, box, hedge } = V;
  at(x, y, a);
  box(-w / 2, -h / 2, w, h, "#9d864e");
  for (let i = -h / 2 + 1; i < h / 2; i += 1.5) {
    line(-w / 2 + 0.5, i, w / 2 - 0.5, i, "#636c3e", 1);
    for (let j = -w / 2 + 1; j < w / 2; j += 1.3) {
      V.disc(j, i, r(0.37, 0.65), r() < 0.6 ? "#488247" : "#68883c");
      V.disc(j - 0.1, i - 0.1, 0.28, r() < 0.18 ? "#f29a49" : "#a8b94f");
    }
  }
  for (let i of [-1, 1]) hedge(-w / 2, (i * h) / 2, w / 2, (i * h) / 2, 0.84);
  end();
}
function accessoires(id, V) {
  const { r, at, end, disc, line, box, tree, fl, stone, step, pave, keep, grad, eauVive, rocher, poly } = V;
  if (id === "urbus") {
    cercle(V, 0, 0, 29);
    cercle(V, 77, 0, 13.4);
    cercle(V, 0, -126, 12);
    step(0, 31, 14, 12, 18);
    portail(V);
    for (let i of [-1, 1]) {
      for (let j of [31.5, 36.8, 42.6]) stone(i * 8 - 1, j - 0.8, 1.9, 1.9);
      for (let j of [0, 3, 4]) {
        let y = 50 + 9.7 * j;
        for (let l = -3; l <= 3; l++) {
          box(i * 5.17 - 0.43, y + l - 0.37, 0.86, 0.75, "#9c6736");
          disc(i * 5.17, y + l, 0.31, j % 2 ? "#f5b04c" : "#95b440");
        }
      }
    }
    for (let j = 0; j < 12; j++) {
      if (j % 3 === 0) continue;
      const a = (j * tau) / 12;
      tree(25 * cos(a), 25 * sin(a), 2.65, 3);
      fl(22 * cos(a), 22 * sin(a), 1);
    }
    for (let i of [0, 2, 3]) {
      const a = (i * p) / 2 + 0.785;
      tree(77 + 10.2 * cos(a), 10.2 * sin(a), 2.1, 4);
    }
    for (let y of [-8, 8]) stone(75, y - 0.7, 4, 1.42);
    for (let j = 0; j < 3; j++) {
      const b = 2.5 - j * 0.5;
      disc(6, -126, b, "#685957");
      disc(5.6, -126.4, b * 0.88, j < 2 ? "#efdab6" : "#958774");
    }
    for (let i = 0; i < 8; i++) {
      const a = (tau * i) / 8;
      fl(6 + 3 * cos(a), -126 + 3 * sin(a), 0.73);
    }
    for (let j = 0; j < 5; j++) {
      const x = -108 + 4 * j,
        y = 40 + 1.6 * j;
      line(x, y, x - 6, y + 14, "#85a146", 4);
      line(x, y, x - 6, y + 14, "#d1d574", 1.3);
    }
    for (let i = 0; i < 3; i++) tree(-111 + i * 6, 59 - i, r(2.3, 3.21), 3, "jaune");
  }
  if (id === "taran") {
    cercle(V, 34, 0, 24);
    eauVive(-28, -24, 6.2, "#acf7d1");
    for (let [couleur, w] of [
      ["#50524d", 3.9],
      ["#d7cba8", 3.4],
      ["#30607c", 2.4],
      ["#93ddc1", 1.8],
      ["#ddfaf1", 0.29],
    ])
      V.path("M -30 -25 C -38 -28 -36 -34 -33 -40", couleur, w);
    for (let j = 0; j < 12; j++) {
      if (j % 6 === 0) continue;
      const a = (tau * j) / 12,
        x = 34 + 21 * cos(a),
        y = 21 * sin(a);
      disc(x, y, 1.1, "#5a4b39");
      disc(x - 0.14, y - 0.16, 0.73, "#ffd76c");
      disc(x, y, 2.8, grad(x, y, 2.8, ["#fff5b877", "#ffcc5200"]));
    }
    // Le tapis, un élément mobile, est distinct des emprises bâties.
    at(22, -14, 0.26);
    box(-2, -1.34, 4, 2.68, "#712d32");
    box(-1.84, -1.18, 3.68, 2.36, gold);
    box(-1.65, -1.03, 3.3, 2.06, "#903c34");
    box(-0.6, -0.4, 1.3, 0.8, "#4a4b47");
    line(0.7, -0.5, 1.35, 0.04, clair, 0.22);
    end();
  }
  if (id === "marome") {
    cercle(V, 0, 0, 10.6);
    jardin(V, 57, 53, 22, 16, -0.25);
    jardin(V, -48, -53, 23, 12, 0.23);
    jardin(V, -71, 41, 14, 18, 0.18);
    for (let i = 0; i < 7; i++) rocher(64 + 3 * cos(i), -20 + 4 * sin(i), r(0.84, 1.6));
    for (let a of [0.9, 2.1, 5, 3.7]) fl(8.9 * cos(a), 8.9 * sin(a), 1.25);
  }
}
function dessiner(g, visible, keep) {
  for (const { id, x0, y0, R, liste, traces } of plans) {
    if (!visible(x0, y0, R + 50)) continue;
    const V = outil(g, 775 + R, keep),
      { path, piste, at, end, box, line, toit, fond, tree, r } = V;
    at(x0, y0);
    if (id === "urbus") mesa(V, 150, [0, p / 2, p, -p / 2]);
    else if (id === "taran") mesa(V, 95, [p, -p / 2], true);
    else fond(0, 0, 127, ["#dbc590", "#c5bc76", "#b5b95e00"]);
    end();
    for (let q of traces) piste(q.d, q.width, true);
    g.save();
    g.beginPath();
    g.arc(x0, y0, R + 14, 0, tau);
    g.clip();
    for (let c of curves)
      if (c.kind !== "fans" && c.id !== "sud") piste(c.d, c.width, c.kind === "ville" || id !== "marome");
    g.restore();
    at(x0, y0);
    accessoires(id, V);
    for (const a of liste) {
      if (a.type === "arbre") tree(a.x, a.y, a.w / 2);
      else if (a.type === "temple") chapelle(V);
      else if (a.type === "auvent") {
        V.keep(a.type, a.x, a.y, a.w, a.h, a.ang);
        at(a.x, a.y, a.ang);
        box(-3.6, -1.6, 7.9, 4.4, "#533a4377");
        for (let j = 0; j < 10; j++) box(-3.9 + j * 0.78, -2.1, 0.79, 4.2, j % 2 ? clair : a.col[1]);
        line(-3.9, 0.05, 3.9, 0.05, "#ffffffba", 0.34);
        line(-3.9, 1.96, 3.9, 1.96, "#34253666", 0.38);
        end();
      } else {
        toit(a.x, a.y, a.w, a.h, a.ang, a.col, true, a.type);
        at(a.x, a.y, a.ang);
        for (let i = -a.w / 2 + 0.5; i < a.w / 2 - 0.4; i += 0.51) {
          line(i, -a.h * 0.435, i - 0.1, -0.61, "#69363223", 0.1);
          line(i + 0.12, 0.6, i + 0.26, a.h * 0.45, "#ffd68730", 0.11);
        }
        if (a.type.endsWith("maison")) {
          const h = a.h * 0.5 + 1;
          box(-1.54, h - 1, 3.08, 0.82, "#957a58");
          line(-1.51, h - 0.38, 1.51, h - 0.38, clair, 0.22);
          if (r() > 0.5) {
            V.fl(-a.w * 0.35, h, 0.59);
            V.fl(a.w * 0.35, h, 0.48);
          } else {
            V.stone(-a.w * 0.4, h - 1, 0.69, 0.73);
            V.disc(-a.w * 0.4 + 0.31, h - 0.69, 0.24, "#704037");
          }
        }
        end();
        if (a.type === "forge") {
          V.stone(56, -15, 3.3, 3.3);
          box(56.48, -14.5, 2.32, 2.32, "#552c25");
          V.disc(57.6, -13.1, 0.66, "#f5793c");
        }
      }
    }
    end();
  }
}
module.exports = { dessiner, plans, rues, jardin, cercle, distance, separes };
