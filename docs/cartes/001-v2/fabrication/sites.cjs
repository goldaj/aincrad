// Environs et bourgs à l'échelle du pas. Les éparpillements utilisent une graine propre à chaque site.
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
const { R, CY, CR, Y, DIR, rezeru, gate, curves, sites, joins } = require("./geographie.cjs");
const { cos, sin, abs, min, max, round, floor, sqrt, hypot, atan2 } = Math;
const bleuNuit = "#222e43",
  fleurs = ["#fff5b4", "#fffdda", "#ffdbc0", "#ffe2d2", "#e1b5e3"];
function chemin(q, poly, w = 2.2, ville = false) {
  q.piste(joins(poly, 0.21), w, ville);
}
function epars(q, x, y, d, n) {
  for (let j = 0; j < n; j++) {
    const a = q.r(0, t),
      z = q.r(0.15, 1) * d,
      u = x + z * cos(a),
      v = y + z * sin(a);
    q.disc(u, v, q.r(0.1, 0.45), q.choice(fleurs));
    q.line(u, v, u + 0.17, v - 0.25, "#39574378", 0.13);
  }
}
function pont(q, x, y, l, a = 0, w = 4, arc = false) {
  const { at, end, box, line, disc, stone, step } = q;
  at(x, y, a);
  box(-l / 2 + 1, -w * 0.5 + 2, l, w + 1, "#20343d92");
  box(-l / 2, -w * 0.5, l, w, brun);
  let n = round(l / (arc ? 1.1 : 0.6)),
    d = l / n;
  for (let j = 0; j < n; j++) {
    let u = -l / 2 + j * d;
    box(u, -w / 2, d - 0.075, w, arc ? (j % 3 ? pierre : "#bdb094") : j % 4 ? "#dca76e" : "#c39264");
    if (j % 4 === 0) box(u, -w / 2, d, w * 0.18, "#3f383150");
  }
  for (let k of [-1, 1]) {
    let v = k * w * 0.49;
    line(-l / 2, v, l / 2, v, "#704e33", 0.52);
    line(-l / 2, v - 0.13, l / 2, v - 0.13, gold, 0.21);
    for (let i = 0; i < 5; i++) {
      disc(-l / 2 + (i * l) / 4, v, 0.49, brun);
      disc(-l / 2 + (i * l) / 4 - 0.1, v - 0.1, 0.31, clair);
    }
  }
  end();
}
function jardin(q, x, y, w, h, ang = 0, fruit = false) {
  const { r, at, end, box, line, disc, fl, tree } = q;
  at(x, y, ang);
  at(-w / 2, -h / 2);
  box(-0.4, 0.7, w + 1, h + 1, "#806945");
  box(0, 0, w, h, fruit ? "#98ba51" : "#ceab51");
  for (let i = 1.4; i < w; i += 3.8) {
    box(i, 1, 1.98, h - 2, fruit ? "#5c8c42" : "#a5853e");
    for (let j = 1.8; j < h - 1; j += 1.03) {
      disc(
        i + r(0.45, 1.2),
        j,
        r(0.3, 0.87),
        fruit ? (j % 3 ? "#8fbd50" : "#517942") : r() < 0.18 ? "#8a713c" : "#f9d363",
      );
    }
  }
  for (let j = 0; j < w; j += 4.5) {
    disc(j, 0.3, 0.43, brun);
    disc(j, h - 0.3, 0.39, brun);
  }
  end();
  end();
}
function horunka(q) {
  const {
    tree,
    at,
    end,
    toit,
    box,
    disc,
    fl,
    rocher,
    step,
    path,
    pave,
    piste,
    dome,
    r,
    fond,
    line,
    eauVive,
    keep,
  } = q;

  for (let j = 0; j < 4; j++) jardin(q, -49 + 31 * j + (j > 1 ? 12 : 0), 75, 28, 37 + 3 * j, 0.07, j % 3 === 0);
  // Chemin du sud et embranchement entre la porte et le verger.
  chemin(
    q,
    [
      [0, 106],
      [0, 41],
      [0, 0],
      [-14, -4],
      [-15, -17],
      [-11, -34],
      [-19, -55],
      [-23, -73],
    ],
    4.15,
  );
  chemin(
    q,
    [
      [-11, -34],
      [23, -46],
      [28, -77],
      [27, -115],
    ],
    2.64,
  );
  chemin(
    q,
    [
      [0, 0],
      [42, 3],
      [74, 1],
      [107, 6],
    ],
    3.8,
  );
  chemin(
    q,
    [
      [-55, 22],
      [-17, 17],
      [16, 23],
      [42, 20],
    ],
    2.6,
  );
  chemin(
    q,
    [
      [-45, -52],
      [-30, -33],
      [-37, -11],
      [0, 0],
    ],
    2.8,
  );
  // Restaurant au centre, logement au SE, atelier, échoppe et petite étable.
  const batis = [
    [-1, -13, 21, 11, -0.04, rouge, "restaurant"],
    [33, 29, 18, 12, -0.14, pots, "logement"],
    [-24, 4, 16, 11, 1.53, ardoise, "armes"],
    [22, -10, 15, 10, -0.23, rouge, "objets"],
    [55, -9, 21, 10, 0.03, pailles, "etable"],
    [-41, -25, 19, 12, -0.45, pale, "auberge"],
    [-44, 8, 15, 10, 0.22, pots, "maison"],
    [-23, 34, 21, 12, 0.14, pots, "maison"],
    [16, -33, 17, 10, -0.06, rouge, "maison"],
    [41, -31, 17, 10, 0.2, pale, "maison"],
  ];
  for (let b of batis) {
    const [x, y, w, h, a, c, lib] = b;
    toit(x, y, w, h, a, c, true, "horunka-" + lib);
    fl(x + w * 0.4, y + h * 0.47, 1.5);
  }
  for (let j of [-1, 1]) {
    disc(-19 + j * 4.5, -55, 2.1, brun);
    dome(-19 + j * 4.5, -55, 2, rouge, 8);
    line(-19 + j * 5, -55, -19 + j * 17, -51, brun, 0.83);
    line(-19 + j * 5, -55.4, -19 + j * 17, -51.4, clair, 0.25);
  }
  for (let i = 0; i < 6; i++)
    for (let j = 0; j < 5; j++) {
      let x = i * 12 - 3,
        y = -99 + j * 9;
      if (abs(x - 26) < 6) continue;
      tree(x, y, r(2.6, 4.2), 2, "rouge");
    }
  for (let j = 0; j < 48; j++) {
    let x = r(62, 107),
      y = r(-40, -4);
    disc(x, y, 0.5, "#ffec92");
  }
  for (let a of [
    [
      [62, -16],
      [65, -41],
      [111, -37],
      [113, -4],
    ],
    [
      [100, 12],
      [99, 35],
      [62, 29],
      [60, 8],
    ],
  ]) {
    path(joins(a), brun, 1.1);
    path(joins(a), "#fed495", 0.46);
    for (let pt of a) disc(...pt, 0.93, brun);
  }
  for (let i = 0; i < 47; i++) {
    let x = r(-84, -55),
      y = r(-52, 50);
    tree(x, y, r(3, 8));
  }
  for (let [x, y] of [
    [-35, 40],
    [9, 30],
    [-12, 26],
    [-25, -25],
    [61, 18],
    [34, -15],
    [9, 46],
  ])
    tree(x, y, 4.2, 3);
  eauVive(-8, 7, 2.8);
  box(-6, -6.8, 11, 1.8, brun);
  box(-5, -6.4, 10, 1.3, clair);
  for (let i = 0; i < 4; i++) {
    disc(40 + i * 3, -15, 1.3, "#816040");
    disc(39.6 + i * 3, -15.4, 1.3, "#e7c576");
  }
}
function village(q) {
  const { r, fond, box, disc, tree, hedge, rocher, toit, step, at, end, line, fl, stone, pave } = q;
  // Coordonnée locale +y vers le vide. L’arche débouche sur du dallage sans parapet.
  at(0, 0, p / 2 - DIR);

  for (let j = 0; j < 180; j++) {
    let x = r(-102, 102),
      y = r(-76, 96);
    if (abs(x) > 43 || (y > 38 && abs(x) > 23)) rocher(x, y, r(0.6, 5.1));
  }
  pave(-25, -16, 48, 37, 2.7);
  pave(-3, -62, 6, 47);
  box(-9, -54, 18, 3, ombre);
  box(-9, -56, 18, 2, brun);
  box(-7, -55.6, 14, 0.32, gold);
  for (let k of [-1, 1]) {
    box(k * 7 - 1, -58, 2, 7, brun);
    disc(k * 7, -58, 0.68, pailles[0]);
    line(k * 8, -55, k * 29, -50, brun, 1);
  }
  for (let a of [
    [-18, -31, 23, 14, -0.07, pailles],
    [18, -29, 18, 12, 0.07, ardoise],
    [-30, -1, 22, 12, 1.43, pots],
    [32, -4, 18, 11, 1.75, ardoise],
    [-22, 25, 16, 11, -0.03, murs],
    [17, 25, 18, 11, 0.14, rouge],
    [29, 56, 17, 12, 1.7, pots],
    [-26, 61, 17, 12, 1.4, ardoise],
  ])
    toit(...a);
  chemin(
    q,
    [
      [5, 17],
      [5, 26],
      [0, 31],
      [0, 48],
    ],
    4,
  );
  step(0, 31, 5, 14, 13);
  for (let i = 0; i < 7; i++) box(r(-2, 1.6), r(31, 43), 1, 0.63, "#51453883");
  for (let j = 0; j < 16; j++) {
    let x = r(-18, 18);
    disc(x, 51 + r(-3, 4), 3.7, "#374644");
    rocher(x, 51 + r(-4, 5), r(0.7, 3.8));
  }
  pont(q, 0, 51, 17, p / 2, 4.2, true);
  pave(-17, 60, 34, 41, 2.6);
  for (let j = 0; j < 18; j++) {
    let x = r(-17, 15),
      y = r(63, 98);
    box(x, y, r(0.45, 2), 1, "#62713d88");
  }
  for (let [x, y] of [
    [-12, 11],
    [19, 41],
    [-16, 62],
    [14, 89],
    [26, -20],
    [-47, 1],
  ]) {
    fl(x, y, 1.9);
    if (y === 41 || y === 11) tree(x, y, 3);
  }
  end();
}
function medai(q) {
  const { at, end, r, fond, box, tree, rocher, fl, piste, hedge, toit, step, eauVive, disc, line } = q;

  for (let i = 0; i < 3; i++) {
    let x = 54 + i * 18;
    pathTerrasse(x);
    jardin(q, x, -46, 14, 35, 0.23, i === 1);
  }
  function pathTerrasse(x) {
    q.path("M" + (x + 10) + " -85Q" + (x - 18) + " 10 " + (x + 13) + " 52", "#705b45", 2.4);
    q.path("M" + (x + 10) + " -86Q" + (x - 18) + " 9 " + (x + 13) + " 51", pierre, 1.7);
  }
  for (let j = 0; j < 90; j++) {
    const a = r(0, t);
    if (cos(a) < 0.46 || abs(sin(a)) < 0.79) rocher(96 * cos(a), 104 * sin(a), r(1.7, 5.6));
  }
  chemin(
    q,
    [
      [43, 84],
      [34, 72],
      [17, 36],
      [0, 0],
      [16, -35],
      [38, -105],
    ],
    6,
  );
  chemin(
    q,
    [
      [-62, -49],
      [-26, -19],
      [0, 0],
      [61, 6],
      [82, 31],
    ],
    4,
  );
  chemin(
    q,
    [
      [-59, 42],
      [-24, 22],
      [0, 0],
    ],
    2.4,
  );
  for (let [x, y, w, h, a, c] of [
    [-8, -22, 19, 13, -0.09, rouge],
    [24, -9, 16, 9, 0, pots],
    [-5, 26, 17, 12, -0.23, rouge],
    [-27, 2, 21, 13, 0.4, murs],
    [-45, -16, 19, 10, 0.3, ardoise],
    [-29, -42, 15, 9, -0.3, rouge],
    [-41, 46, 21, 11, -0.43, pots],
    [-13, 51, 16, 9, 0.2, pots],
    [50, 32, 20, 10, 0.01, pale],
    [32, -34, 11, 9, 0.13, rouge],
    [8, -67, 17, 9, -0.1, pots],
  ]) {
    toit(x, y, w, h, a, c, true, x === 24 ? "medai-objets" : "medai-maison");
    tree(x - h * 0.81, y - 6, 3.5);
  }
  eauVive(-6, 4, 3.5);
  step(52, 1, 7, 7, 6);
  step(71, 6, 7, 7, 6);
  for (let i = 0; i < 7; i++) tree(-56 - i * 2, -25 + 12 * i, r(4, 9), 1);
}

function moulin(q, x, y, d, a) {
  const { at, end, box, dome, disc, line, keep } = q;
  at(x, y, a);
  keep("moulin", 0, 0, d * 2, d * 2, 0);
  disc(2, 4, d + 1, ombre);
  disc(0, 0, d, clair);
  dome(0, -1.7, d * 0.84, rouge, 12, false);
  for (let i = 0; i < 4; i++) {
    at(0, 0, (p / 2) * i);
    box(-0.38, 0, 0.76, d * 1.94, brun);
    box(-1.9, 1.8, 1.9, d * 1.54, clair);
    for (let h = 2; h < d * 1.89; h += 1.1) line(-1.98, h, 0.02, h, "#bd9863", 0.21);
    end();
  }
  disc(0, 0, 0.87, "#996944");
  disc(-0.12, -0.2, 0.57, gold);
  end();
}
function tolbana(q) {
  const {
    g,
    r,
    at,
    end,
    box,
    tree,
    toit,
    fl,
    rocher,
    disc,
    ellipse,
    dome,
    fond,
    stone,
    step,
    path,
    piste,
    pave,
    eauVive,
    line,
    grad,
    keep,
  } = q;

  // Une terrasse, deux groupes séparés par un creux sec. Le creux ne fixe aucune rivière.
  const cleft = "M44 -119Q36 -99 38 -73L37 -30L43 -14L39 26L48 56L40 84L27 121";
  for (let [b, c] of [
    [35, "#655c397a"],
    [29, "#776d58"],
    [24, "#52634e"],
    [18, "#2c4846"],
    [10, "#223b3b"],
  ])
    path(cleft, c, b);
  for (let j = 0; j < 263; j++) {
    let y = r(-115, 112),
      x = 40 + 3 * sin(y / 12) + (j % 2 ? 1 : -1) * r(9, 17);
    if (abs(y) > 30 && y < 0) x -= 3;
    if (y > 32 && y < 88) x += 4;
    if (j % 4 === 0) tree(x, y, r(1.7, 4.6), 2);
    else rocher(x, y, r(0.8, 5.6));
  }
  for (let [d, w] of [
    ["M0 104V33Q-4 14 -3 10 Q-3 5 0 0 V-105", 5.7],
    ["M-93 31 Q-15 54 21 29 M-93 -29L-29 17L-8 9L18 0", 3.3],
    ["M-94 -11L-3 -19M-53 -28L-65 66 M-4 60 Q-23 74 -61 63", 3.2],
    ["M61 0H120M79 76Q88 4 76 -71", 3.7],
    ["M-79 -68L-3 -72", 2.4],
  ]) {
    piste(d, w, true);
  }
  pont(q, 40, 0, 46, 0, 5.4);
  keep("pont-suspendu", 40, 0, 46, 5.4, 0);
  for (let k of [-1, 1]) {
    for (let x of [17, 63]) {
      box(x - 1, k * 3.1 - 1, 2.1, 2.1, brun);
      disc(x, k * 3.1, 0.69, clair);
    }
    path("M17 " + k * 3.1 + "Q39 " + k * 4.4 + " 63 " + k * 3.1, gold, 0.35);
  }
  for (let [i, [x, y, b, d, a]] of [
    [-70, -71, 14, 9, -0.15],
    [-85, -50, 13, 10, 0.39],
    [-14, -80, 14, 10, 0.12],
    [13, -73, 14, 10, -0.04],
    [-13, -53, 12, 10, 0.17],
    [11, -42, 15, 10, -0.06],
    [-67, -15, 14, 9, 0.21],
    [-45, -9, 16, 10, -0.06],
    [-80, 6, 16, 11, -0.19],
    [-52, 13, 13, 9, 0.14],
    [-29, 3, 14, 10, 0.08],
    [-43, 28, 15, 10, 0.18],
    [-50, 53, 18, 11, -0.15],
    [-33, 53, 12, 10, -0.08],
    [-21, 30, 11, 8, 0.27],
    [-25, 78, 18, 10, 0.16],
    [-65, 79, 14, 11, 0.16],
    [12, -19, 14, 11, 0.15],
    [16, 52, 15, 10, -0.19],
    [12, 73, 14, 10, 0.17],
    [-12, 65, 11, 8, -0.25],
    [89, -52, 11, 10, 0.1],
    [84, -31, 13, 10, -0.04],
    [69, -17, 13, 10, -0.21],
    [95, -12, 12, 9, 0.13],
    [73, 11, 10, 9, 0.16],
    [94, 20, 16, 11, -0.19],
    [64, 29, 10, 9, -0.06],
    [96, 46, 12, 11, 0.24],
    [69, 58, 14, 10, -0.05],
  ].entries()) {
    toit(x, y, b, d, a, [rouge, pots, ardoise, pots, rouge, rouge, pale][i % 7], true, "tolbana-maison");
    if (i % 3 === 0) tree(x - 4, y - 6, 2.9);
  }
  // Fontaine sur l'îlot de pelouse et tables à l'extérieur de cet îlot (AJ02).
  pave(-16, -4, 34, 29, 1.5);
  box(-12, 0.5, 26, 20, "#72ae54");
  box(-11, 0.5, 24, 19, "#a4db60");
  eauVive(4, 10, 4.25, "#65c9c1");
  tree(-6.8, 8.35, 5.6, 3);
  box(-4, 17, 6.1, 1.1, brun);
  box(-3.9, 16.75, 6, 1, "#c89e72");
  for (let i = 0; i < 3; i++) {
    let x = i * 7 - 7;
    box(x, 21, 3.8, 2, ombre);
    box(x - 0.4, 20.75, 3.9, 1.8, "#b64f42");
    line(x - 0.4, 21.2, x + 3.4, 21.2, gold, 0.19);
  }
  for (let a of [
    [-9, 15],
    [-6, 14],
    [11, 4],
    [12, 16],
  ])
    fl(a[0], a[1], 1.3);
  eauVive(-51, -19, 2.7);
  disc(-10, 39, 2.2, clair);
  tree(-8, 43, 3.4);
  // Théâtre en gradins, dégagement et portique de scène.
  at(-48, -46, -0.08);
  keep("amphitheatre", 0, 0, 42, 38, 0);
  disc(0, 0, 22, "#977c5a");
  disc(0, 0, 21, pierre);
  for (let i = 0; i < 9; i++) {
    let d = 21 - i * 1.48;
    disc(0, 0, d, "#9b8a69", 1.48, 3.03, 6.39);
    disc(0, 0, d - 0.41, "#eee4c7", 0.96, 3.03, 6.39);
  }
  for (let k = 0; k < 5; k++) {
    at(0, 0, (k * p) / 4 - p / 2);
    step(0, -21, 1.6, 13, 15);
    end();
  }
  box(-16, 2, 32, 6, "#ac8c68");
  for (let i = -16; i <= 15; i += 0.8) box(i, 2, 0.66, 6, "#efca99");
  toit(0, 12, 17, 6, 0, murs, true, "scene");
  for (let x of [-15, -10, -6, 6, 10, 15]) {
    disc(x + 1.6, 6.3, 1.14, ombre);
    disc(x, 5, 0.9, clair);
  }
  end();
  moulin(q, -23, -22, 6.7, 0.67);
  moulin(q, 62, -55, 5.9, 0.13);
  moulin(q, -77, 47, 6.4, 0.51);
  for (let k of [-1, 1]) {
    line(7 * k, -94, 23 * k, -94, pierre, 3);
    dome(7 * k, -94, 3.9, rouge, 8, true);
  }
  for (let i = 0; i < 110; i++) {
    let a = r(0, t),
      d = r(96, 114);
    if (abs(cos(a)) < 0.17 || abs(sin(a)) < 0.14 || (cos(a) > 0.28 && cos(a) < 0.52)) continue;
    tree(d * cos(a), d * sin(a), r(2.4, 5.4));
  }
}
function ferme(q) {
  const { r, box, disc, tree, fl, toit, line, hedge, path, dome, step, at, end, fond } = q;

  for (let i = 0; i < 3; i++) jardin(q, 18 + 16 * i, 0, 14, 63, 0, i === 0);
  box(-47, -1, 50, 24, "#ddb97b");
  chemin(
    q,
    [
      [-55, 6],
      [-34, 5],
      [-21, 2],
      [-21, -2],
    ],
    3.5,
  );
  toit(-21, -9, 26, 15, 0, pots, true, "ferme");
  toit(-43, 22, 19, 10, p / 2, pailles, true, "ecurie");
  toit(-42, -19, 16, 9, 0.02, pale, true, "grange");
  for (let j = 0; j < 5; j++) tree(-57 + j * 12, -33, r(2.8, 6));
  tree(1, -13, 7.8, 2);
  fl(2, 8, 2);
  step(-21, -1, 5, 3, 4);
  for (let j = 0; j < 23; j++) {
    let x = -42 + 4 * j;
    line(x, 42, x + 4, 42, brun, 0.49);
    disc(x, 42, 0.53, clair);
  }
  for (let i = 0; i < 46; i++) {
    let x = r(-64, -14),
      y = r(-4, 32);
    if (x < -49 || y > 26) q.disc(x, y, 0.23, gold);
  }
  epars(q, 10, 24, 19, 58);
}

function tour(q) {
  const { at, end, disc, line, box, grad, path, tree, r, step } = q;
  // Coupe du cylindre à environ 300 m de diamètre. Son sommet rejoint la dalle.
  disc(24, 43, 154, grad(24, 43, 154, ["#253043ab", "#102a48ae", "#0c233f00"], 0, 0));
  disc(0, 0, 150, grad(0, 0, 150, ["#fffef3", "#e0e6dc", "#c4d2d7", "#7391a0"]));
  for (let i = 0; i < 72; i++) {
    at(0, 0, (i * t) / 72);
    box(-5.4, 110, 10.8, 38, i % 3 ? "#acccda50" : "#f3ffff5f");
    line(-4, 115, -4, 148, "#2a59734a", 1.25);
    if (i % 6 === 0) {
      box(-4, 115, 8, 32, "#f9f8e0");
      box(-2, 120, 5, 27, "#c7cfcd");
      disc(0, 131, 3.8, "#827453");
      disc(-0.6, 130, 2.1, clair);
    }
    end();
  }
  for (let d of [93, 98, 106, 108, 116, 124, 138, 147, 149]) {
    disc(0, 0, d, "#3954767a", 2.2);
    disc(0, 0, d - 0.58, "#fcfff2e8", 1);
  }
  disc(0, 0, 97, grad(0, 0, 98, ["#f5fbfb", "#d8e6e9", "#c9dadc"]));
  for (let i = 0; i < 180; i++) {
    let a = r(0, t),
      z = r(9, 88);
    box(cos(a) * z, sin(a) * z, r(1, 8), r(0.3, 1.7), "#fffde367");
  }
  // Pas d'édifice sur le toit, l'intérieur est traité sur le plan séparé.
  box(-18, 137, 36, 13, "#324053");
  step(0, 150, 25, 11, 8);
  for (let k of [-1, 1]) {
    box(k * 5 - 4.9, 141, 9.7, 8, "#75462c");
    line(k * 5, 142, k * 5, 149, "#c1844d", 1.2);
    disc(k * 14, 149, 2.4, "#a9622e");
    disc(k * 14, 149, 1.4, gold);
  }
}
function vestiges(q) {
  const { at, end, disc, line, path, r, rocher, box, tree, fl, step, fond, stone } = q;
  at(0, 0, -0.28);
  for (let i = 0; i < 1400; i++) {
    let a = i * 2.39,
      d = r(0, 116);
    box(cos(a) * d, sin(a) * d, r(1, 3), 1.6, i % 2 ? "#fff5b352" : "#3751356b");
  }
  for (let [x, y, a, l] of [
    [-60, -50, 0, 40],
    [-60, -50, 1.57, 81],
    [40, -39, 1.57, 50],
    [-40, 51, 0, 100],
    [64, 14, -0.2, 38],
    [-27, -27, 0, 42],
    [-24, -27, 1.57, 38],
    [19, -63, 0, 54],
    [78, -63, 1.57, 44],
  ]) {
    at(x, y, a);
    for (let j = 0; j < l; j += 4.5) {
      if (r() < 0.18) {
        rocher(j + 1, 2.5, 2.45);
        continue;
      }
      stone(j, 0, 4.4, 5.1, r() < 0.5 ? "#b9af8a" : pierre);
      if (r() < 0.57) {
        fl(j, 0, 1.4, "#5d783d");
        rocher(j, 5, r(0.8, 2.5));
      }
    }
    end();
  }
  for (let i = 0; i < 7; i++) {
    let x = i * 9 - 27;
    disc(x + 2, 29, 2.5, froid);
    disc(x, 28, 2.3, clair);
    disc(x, 28, 1.8, pierre);
  }
  for (let i = 0; i < 24; i++) tree(r(-86, 87), r(-49, 60), r(2, 6));
  end();
  // Ne pas faire traverser une paroi intacte à l’itinéraire.
  chemin(
    q,
    [
      [-44, 50],
      [0, 0],
    ],
    3.8,
  );
  at(0, 0, 0.68);
  for (let k of [-1, 1]) {
    stone(k * 8 - 2, -3.3, 4, 7, clair);
    disc(k * 8 + 1, 1, 1.4, "#d1d6ae");
  }
  box(-9, -2.5, 18, 4, ombre);
  box(-10, -3, 20, 3.2, "#d5c9a8");
  for (let i = -6; i < 8; i += 3) path("M" + i + " -1.2l1.5 -1 1.5 1Z", "#8a7358", 0.24);
  end();
}
function portique(q) {
  const { at, end, stone, disc, box, step, ar, pave } = q;
  at(2130, -1791, 0.55);
  pave(-12, -19, 24, 17, 2.1);
  step(0, -11, 11, 11, 9);
  box(-7, 0, 14, 7, "#18273a");
  for (let k of [-1, 1]) {
    for (let j = 0; j < 4; j++) stone(k * 8 - 2, j * 4 - 7, 4, 4);
    disc(k * 8, -5, 2.5, clair);
    disc(k * 8, -5, 1.9, "#b3ac9d");
  }
  stone(-10, 6, 20, 3.8, clair);
  end();
}
function entree(q) {
  const { at, end, r, rocher, ellipse, line, tree, path, disc } = q;
  for (let j = 0; j < 28; j++) {
    let a = (p * j) / 27;
    rocher(14 * cos(a), -9 * sin(a) - 3, r(3.9, 7));
  }
  ellipse(-0.3, -1.7, 7.8, 5.9, "#354442");
  ellipse(0, -0.7, 5.2, 4.8, "#152230");
  path("M-3.8 1Q0 -6 3.8 1L4 10Q-2 7 -4 9Z", "#5a5245");
  for (let i = 0; i < 54; i++) disc(r(-3, 3), r(4, 11), r(0.1, 0.45), "#d0ba80a3");
  for (let i = 0; i < 23; i++) {
    let a = r(0, t);
    if (sin(a) > 0.16 && abs(cos(a)) > 0.45) tree(21 * cos(a), 13 + 7 * sin(a), r(3.5, 7.4));
  }
  for (let j of [-1, 1]) {
    tree(j * 9, 19, 4, 1);
    tree(j * 14, 22, 5, 0);
  }
  epars(q, 10, 9, 10, 17);
}
function sortie(q) {
  for (let j = 0; j < 18; j++) {
    let a = (p * j) / 17;
    q.rocher(15 * cos(a), 8 * sin(a), q.r(3, 6));
  }
  q.ellipse(0, 0, 6.6, 3.7, "#1b2435");
  q.step(0, -11, 6, 9, 9);
  q.at(7, -11, -0.23);
  q.box(-2, -4, 12, 8, pierre);
  q.end();
  epars(q, 5, -12, 9, 20);
}
function clairiere(q) {
  const { r, disc, tree, fl } = q;
  disc(0, 0, 4.65, "#88bd4a");
  for (let i = 0; i < 33; i++) {
    let a = (i * t) / 33;
    if (i % 3 === 0) tree(9 * cos(a), 9 * sin(a), r(2.6, 3.8), 1);
    if (cos(a) < -0.8 || (sin(a) < -0.57 && cos(a) < 0)) continue;
    fl(4.6 * cos(a), 4.6 * sin(a), 0.83, "#ffecbe");
  }
  disc(0, 0, 3.75, "#b3d660");
  epars(q, 0, 0, 3.65, 33);
}
function roseaux(q) {
  const { at, end, r, disc, ellipse, tree, line, grad, fond } = q;
  for (let i = 0; i < 160; i++) {
    let a = i * 2.4,
      d = sqrt(r()),
      x = cos(a) * d * 464,
      y = sin(a) * d * 294;
    at(x, y, r(-0.58, 0.4));
    let b = r(8, 51);
    ellipse(0, 0, b * 1.35, b * 0.86, "#78924866");
    if (i % 4) {
      for (let j = 0; j < 22; j++) {
        let f = j * 2.39,
          h = r(0.26, 0.64);
        ellipse(cos(f) * b * 0.67, sin(f) * b * 0.32, b * h, b * h * 0.52, i % 3 ? "#4781796e" : "#4373826b");
      }
      for (let j = 0; j < 45; j++) {
        let h = r(-0.74, 0.61),
          v = r(-0.39, 0.4);
        line(h * b, v * b, h * b + r(1, 4), v * b, j % 2 ? "#e1fbcf6c" : "#d0ece355", r(0.22, 0.62));
      }
    }
    for (let j = 0; j < 46; j++) {
      let f = r(0, t),
        u = b * cos(f),
        v = b * 0.53 * sin(f);
      line(u, v, u + r(-0.6, 0.6), v - r(0.4, 2), "#525634", 0.5);
      line(u, v, u + r(0.1, 0.67), v - 1.6, "#ffe27c", 0.23);
    }
    end();
  }
}
function falaise(q) {
  const { r, at, end, rocher, path, lin, tree, grad, box, disc } = q;
  const d = "M-410 -565Q-422 -780 -492 -925L-358 -1192L-433 -1442L-391 -1535";
  let teinte = lin(0, -1535, 0, -565, ["#293a4500", "#233748dc", "#242841d6", "#18333c6b", "#38423600"]);
  for (let w of [110, 72, 48, 30, 17]) {
    q.g.globalAlpha = w > 60 ? 0.23 : 0.44;
    path(d, teinte, w);
  }
  q.g.globalAlpha = 1;
  for (let [[x, y], [u, v]] of [
    [
      [-406, -669],
      [-492, -925],
    ],
    [
      [-492, -925],
      [-358, -1192],
    ],
    [
      [-358, -1192],
      [-433, -1442],
    ],
    [
      [-433, -1442],
      [-358, -1643],
    ],
  ]) {
    for (let i = 0; i < 108; i++) {
      let f = r(0, 1),
        k = i % 2 ? 1 : -1;
      let a = x + (u - x) * f + k * r(23, 105),
        b = y + (v - y) * f;
      rocher(a, b, r(3.2, 18.3));
      if (i % 6 === 0) tree(a, b, r(1.6, 4.8));
    }
  }
}
function coteaux(q) {
  const { r, rocher, tree, disc } = q;
  // Lacets à l'est. Les accidents rocheux sont disposés en éperons irréguliers.
  for (let [x, y, b, d] of [
    [1844, 1171, 204, 120],
    [1622, 1415, 186, 225],
    [1402, 1054, 128, 64],
    [1221, 535, 113, 162],
    [854, 12, 67, 86],
    [926, -225, 68, 124],
    [1498, -1285, 58, 84],
  ]) {
    for (let i = 0; i < 198; i++) {
      let z = sqrt(r()),
        a = i * 2.4,
        h = x + b * cos(a) * z + 0.56 * d * sin(a * 2.91) * z,
        k = y + d * sin(a) * z + 0.46 * b * cos(a) * z;
      let s = r(1.45, 12) * (1.45 - z);
      if (abs(h - 1080) < 35 && k > 353 && k < 723) continue;
      if (i % 8 === 0) tree(h, k, s * 0.66);
      else rocher(h, k, s);
    }
  }
}
function belvederes(q) {
  for (let [x, y, b] of [
    [-3490, 1977, 35],
    [-3387, 2028, 19],
    [-3335, 2037, 12],
    [-3638, 1942, 15],
    [-3255, 2082, 9],
  ]) {
    q.ellipse(x + b * 0.57, y + b * 0.8, b * 1.6, b * 0.66, ombre, 0.75);
    q.rocher(x, y, b * 0.78);
    q.rocher(x, y - b * 0.31, b * 0.52);
    q.rocher(x - b * 0.12, y - b * 0.71, b * 0.34);
  }
  epars(q, -3460, 2040, 158, 430);
}

function chemins(g, visible) {
  const q = outil(g, 75531);
  for (let { id, kind, d, points, width } of curves) {
    if (kind === "ville" || kind === "fans" || id === "oratoire") continue;
    q.piste(d, width);
    // Bord irrégulier du chemin. Les repères ne changent pas en changeant d’échelle.
    let r = hasard(id.length * 56);
    for (let i = 1; i < points.length; i++) {
      const [x, y] = points[i - 1],
        [u, v] = points[i],
        a = atan2(v - y, u - x),
        l = hypot(u - x, v - y);
      if (!visible(x, y, l + 25)) continue;
      const rr = hasard(round(x * 553 + y * 72));
      q.at(x, y, a);
      for (let j = l * 0.08; j < l * 0.9; j += rr(0.5, 2)) {
        let k = j % 4 > 2 ? 1 : -1;
        q.box(j, k * rr(0.12, 0.79) * width, rr(0.1, 2), rr(0.13, 1.05), j % 2 > 1 ? "#79542b57" : "#fff3b071");
        q.disc(j, k * rr(0.6, 1.1) * width, rr(0.12, 0.73), "#73a0438a");
      }
      q.end();
    }
  }
  for (let [x, y, l, a, w] of [
    [-290, -113, 36, -2.04, 4.9],
    [-417, -333, 38, -1.62, 4.8],
    [-2749, 1000, 51, -1.98, 5.1],
    [2160, -1746, 51, -2.31, 4.3],
  ])
    pont(q, x, y, l, a, w);
}
const stations = [
  [-310, -338, 560, roseaux],
  [-405, -1205, 694, falaise],
  [1465, 372, 2055, coteaux],
  [-3442, 2014, 267, belvederes],
  [2130, -1791, 51, portique],
];
const definitions = {
  horunka,
  medai,
  rezeru: village,
  tolbana,
  ferme,
  tour,
  ruines: vestiges,
  grotte: entree,
  belvedere: sortie,
  clairiere,
};
function dessiner(g, visible, collect) {
  for (let [x, y, d, app] of stations)
    if (visible(x, y, d)) {
      const q = outil(g, Math.abs(x * 1571 + y * 87), collect);
      q.at(x, y);
      const root = app === roseaux;
      if (!root) q.end();
      app(q);
      if (root) q.end();
    }
  // Les voies traversent la transition herbe/terre aux abords des bourgs.
  const terrains = {
    horunka: (q) => q.fond(0, 0, 145, ["#dacaa1", "#c4bc7d", "#9ab54d", "#91bc5500"]),
    rezeru: (q) => q.fond(0, 4, 141, ["#c7ab7b", "#c2ae84", "#d3c592", "#c6bb8400"]),
    medai: (q) => q.fond(0, 0, 132, ["#e2d4a9", "#e2c283", "#aeb148", "#a3ac4b00"]),
    tolbana: (q) => q.fond(0, 0, 157, ["#eee4c6", "#c8bc76", "#8fa043", "#76a44100"]),
    ferme: (q) => q.fond(0, 0, 113, ["#e2cb8a", "#ccb96b", "#9eb24d", "#9ec95700"]),
    ruines: (q) => q.fond(0, 0, 127, ["#a89f6d", "#aca866", "#979c6300"]),
  };
  for (let [key, peindre] of Object.entries(terrains)) {
    const [x, y, d] = sites[key];
    if (!visible(x, y, d * 1.35)) continue;
    const q = outil(g, 1);
    q.at(x, y, key === "rezeru" ? p / 2 - DIR : 0);
    peindre(q);
    q.end();
  }
  chemins(g, visible);
  for (let [key, fun] of Object.entries(definitions)) {
    const [x, y, d] = sites[key];
    if (!visible(x, y, d * 1.35)) continue;
    const q = outil(g, round(x * 37 + y), collect);
    q.at(x, y);
    fun(q);
    q.end();
  }
}
function bord(g, visible) {
  const { disc, at, end, box, path, line, poly } = outil(g, 71);
  const angle = p - DIR;
  const start = angle + 0.0044,
    stop = angle + t - 0.0044;
  // Interruption du couronnement métallique à Rēzeru.
  for (let [w, c] of [
    [25, "#36516b"],
    [21, "#e5e3c9"],
    [18, "#566878"],
    [13, "#72899b"],
    [10, "#b1b8ad"],
    [6, "#ffe9b0"],
    [4, "#596677"],
  ])
    disc(0, 0, R - 10.5, c, w, start, stop);
  for (let j = 0; j < 288; j++) {
    let a = (t * j) / 288;
    if (abs(a - angle) < 0.015 || abs(a - p / 2) < 0.605) continue;
    if (!visible(R * cos(a), R * sin(a), 91)) continue;
    at(R * cos(a), R * sin(a), a);
    for (let i = 0; i < 5; i++) {
      box(-16, -50 + i * 21, 11, 1.9, "#354d61");
      box(-15, -50 + i * 21, 5, 0.9, clair);
    }
    if (j % 8 === 0) {
      poly(
        [
          [-50, 0],
          [-13, -43],
          [12, -24],
          [66, 0],
          [12, 24],
          [-13, 43],
        ],
        "#43586f",
      );
      poly(
        [
          [-44, 0],
          [-12, -38],
          [10, -20],
          [60, 0],
          [10, 20],
          [-12, 38],
        ],
        "#c9c4a6",
      );
      poly(
        [
          [-37, 0],
          [-10, -33],
          [10, -17],
          [53, 0],
          [10, 17],
          [-10, 33],
        ],
        "#536976",
      );
      poly(
        [
          [-34, 0],
          [-10, -28],
          [10, -14],
          [50, 0],
        ],
        "#a4b9bf",
      );
      line(-35, 0, 49, 0, clair, 3);
      disc(-10, 0, 16, "#586275");
      disc(-12, 0, 10, "#f8dda0");
      disc(-11, 0, 5, "#527586");
    } else {
      box(-24, -4, 30, 8, "#515a63");
      box(-25, -3, 26, 4, "#f7e9be");
    }
    end();
  }
}
module.exports = { dessiner, bord };
