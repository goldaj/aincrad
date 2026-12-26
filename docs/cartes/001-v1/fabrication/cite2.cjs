// Dessin du premier plateau. Coordonnées de mise en page en mètres conventionnels.
const { createCanvas, Path2D } = require("@napi-rs/canvas"),
  fs = require("node:fs"),
  sharp = require("sharp");
const { sin, cos, PI: pi, sqrt, hypot, abs, min, max, round } = Math,
  rad = pi / 180;
let seed = 314159;
function rand() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed / 4294967296;
}
const R = (a, b) => a + (b - a) * rand(),
  pick = (a) => a[Math.floor(rand() * a.length)];
let g, canvas;
function init(w, h, s, x = 0, y = 0) {
  canvas = createCanvas(round(w * s), round(h * s));
  g = canvas.getContext("2d");
  g.scale(s, s);
  g.translate(x, y);
  g.lineJoin = "round";
  g.lineCap = "round";
}
function path(p, c, w = 0) {
  if (typeof p === "string") p = new Path2D(p);
  if (!w) {
    g.fillStyle = c;
    g.fill(p);
  } else {
    g.strokeStyle = c;
    g.lineWidth = w;
    g.stroke(p);
  }
}
function line(x, y, X, Y, c, w) {
  g.beginPath();
  g.moveTo(x, y);
  g.lineTo(X, Y);
  g.strokeStyle = c;
  g.lineWidth = w;
  g.stroke();
}
function rect(x, y, w, h, c) {
  g.fillStyle = c;
  g.fillRect(x, y, w, h);
}
function disc(x, y, r, c, w = 0, a = 0, b = 2 * pi) {
  g.beginPath();
  g.arc(x, y, r, a, b);
  if (!w) {
    g.fillStyle = c;
    g.fill();
  } else {
    g.strokeStyle = c;
    g.lineWidth = w;
    g.stroke();
  }
}
function grad(x, y, r, colors) {
  let gr = g.createRadialGradient(x - 0.32 * r, y - 0.5 * r, 0, x, y, r);
  colors.forEach((v, i) => gr.addColorStop(i / (colors.length - 1), v));
  return gr;
}
function move(x, y, a = 0) {
  g.save();
  g.translate(x, y);
  if (a) g.rotate(a);
}
const end = () => g.restore();
const shadow = "#22334583",
  light = "#fff9d8",
  stone = "#e8d6ac",
  slate = "#3c4855",
  water = "#58c4c6",
  greens = [
    ["#315349", "#59903e", "#a6c849"],
    ["#355444", "#759f41", "#c7d968"],
    ["#2e5346", "#4c7e44", "#a7c452"],
    ["#354f43", "#588849", "#8db955"],
  ];
function tree(x, y, r = 8) {
  if (!masking && urban) keep("arbre", x, y, r * 2, r * 2, 0);
  const [s, m, t] = pick(greens);
  disc(x + r * 0.86, y + r * 0.7, r * 1.22, shadow);
  disc(x, y, r, s);
  disc(x - r * 0.11, y - r * 0.25, r * 0.92, m);
  for (let i = 0; i < 4; i++)
    disc(x + R(-0.66, 0.35) * r, y + R(-0.85, 0.04) * r, r * R(0.25, 0.55), i % 3 === 0 ? t : m);
  disc(x - 0.29 * r, y - 0.68 * r, 0.23 * r, "#fcf79d72");
}
const roofs = [
  ["#f7efd3", "#b7b7aa"],
  ["#f5e1bc", "#b3a598"],
  ["#fcf6dc", "#cbc6b1"],
  ["#d7e3d4", "#8d9da2"],
  ["#f4edd4", "#a5aba8"],
  ["#fcf3d9", "#c5af98"],
  ["#e3e1cf", "#a3acaf"],
  ["#ffb266", "#c05431"],
  ["#f59454", "#ae452a"],
  ["#faca87", "#c26d40"],
  ["#aed1d0", "#647f8f"],
];
function roof(x, y, w, h, a = 0, p = pick(roofs), detail = true) {
  move(x, y, a);
  const X = -w * 0.5,
    Y = -h * 0.5,
    dx = (cos(a) + sin(a)) * h * 0.4,
    dy = (cos(a) - sin(a)) * h * 0.46;
  rect(X + dx, Y + dy, w + 1, h + 1, shadow);
  rect(X + dx * 0.32 - 1, Y + dy * 0.32 - 1, w + 2, h + 2, "#4e5360");
  rect(X, Y, w, h, p[1]);
  rect(X, Y, w, h * 0.48, p[0]);
  rect(X, -0.65, w, 1.2, "#fffae5ce");
  if (detail) {
    g.fillStyle = "#48404d40";
    g.beginPath();
    g.moveTo(-X, Y);
    g.lineTo(-X, -Y);
    g.lineTo(-X - h * 0.35, 0);
    g.fill();
    for (let i = Y + 1; i < -Y; i += 2.45) rect(X, i, w, 0.45, "#52434a44");
    for (let i = X + 3; i < -X; i += 6) rect(i, Y, 0.45, h, "#fffada4d");
    rect(X, Y, 1.5, h, "#fff5b770");
    rect(-X * 0.56, Y * 0.56, 2, 2, slate);
    rect(-X * 0.56 - 1, Y * 0.56 - 1, 2, 2, light);
    if (w > 24) {
      rect(X + 2, -2, 4, 4, "#59646b");
      rect(X + 2, -3, 3, 3, "#e1d7bc");
    }
  }
  end();
}
const greenMetal = ["#ffffd8", "#a7bdb0", "#677e7e", "#293a4a"],
  redMetal = ["#fffac4", "#f69955", "#b7482f", "#672f32"],
  blueMetal = ["#fffbd9", "#88b8c5", "#457290", "#1f3949"];
function cap(x, y, r, col = redMetal) {
  disc(x + r * 0.75, y + r * 0.95, r * 1.04, shadow);
  disc(x, y, r + 2, slate);
  disc(x, y, r + 1.1, light);
  disc(x, y, r, grad(x, y, r, col));
  disc(x - r * 0.18, y - r * 0.27, r * 0.12, light);
}
const CY = 4200,
  CR = 2852.05096,
  Y = 3280;
const A = Math.acos((CY - (25000000 + CY * CY - CR * CR) / (2 * CY)) / CR),
  B = Math.asin((CR * Math.sin(A)) / 5000);
const wall = new Path2D();
wall.arc(0, CY, CR, -pi / 2 - A, -pi / 2 + A);
wall.arc(0, 0, 5000, pi / 2 - B, pi / 2 + B);
wall.closePath();
const gates = [-77, -47.6, -22, 0, 18, 39.4, 64, 80];
function gateway(deg) {
  let a = deg * rad;
  return [CR * sin(a), CY - CR * cos(a)];
}
const points = gates.map(gateway).concat([
  [2400, 4386],
  [1640, 4724],
  [750, 4943],
  [0, 5000],
  [-840, 4930],
  [-1990, 4590],
  [-2620, 4260],
]);
function street(p, w) {
  path(p, "#3b4a5085", w + 8);
  path(p, "#fcf6da", w + 3);
  path(p, "#dfcfaf", w);
  path(p, "#fdf1cf", w * 0.75);
}
let masking = false,
  record = [],
  urban = true,
  mask;
function keep(type, x, y, w, h, ang) {
  const a = g.getTransform(),
    u = (a.a * x + a.c * y + a.e) / 2 - 2980,
    v = (a.b * x + a.d * y + a.f) / 2 + 1190;
  record.push([
    type,
    round(u),
    round(v),
    round(w * 10) / 10,
    round(h * 10) / 10,
    round((Math.atan2(a.b, a.a) + ang) / rad),
  ]);
}
function town() {
  const scale = masking ? 0.5 : 2;
  init(5960, 3950, scale, 2980, -1190);
  g.save();
  g.clip(wall);
  if (!masking) rect(-3000, 1190, 6000, 4000, "#a8a796");
  // Îlots. Ruelles en petits groupes, sens des faîtages variable par quartier.
  let dirs = [];
  for (let i = 0; i < 155; i++) dirs.push([R(-3050, 3050), R(1060, 5210), R(-0.58, 0.65), rand(), rand()]);
  function zone(x, y) {
    let distance = Infinity,
      id = -1;
    for (let i = 0; i < dirs.length; i++) {
      let [u, v] = dirs[i],
        d = (x - u) ** 2 + (y - v) ** 2;
      if (d < distance) {
        distance = d;
        id = i;
      }
    }
    return id;
  }
  let buildings = [],
    trees = [];
  dirs.forEach(([u, v, a, shade, canopy], id) => {
    const caa = cos(a),
      saa = sin(a);
    let j = 0;
    for (let h = -750; h < 750; h += R(20, 26) + (j % 4 === 0 ? 10 : 0)) {
      j++;
      let k = 0;
      for (let w = R(-750, -710); w < 720;) {
        let len = R(18, 39);
        w += len + R(1, 4) + (k++ % 4 === 0 ? 9 : 0);
        let x = u + w * caa - h * saa + 7 * sin(h / 64),
          y = v + h * caa + w * saa + 5 * sin(w / 77);
        if (hypot(x, y - CY) > CR - 40 || hypot(x, y) > 4960 || zone(x, y) !== id) continue;
        if (rand() < 0.078 + canopy * 0.085 || (sin(x / 115) * sin(y / 93) > 0.8 && rand() < 0.7)) {
          trees.push([x, y, R(6, 16)]);
          continue;
        }
        buildings.push([
          x,
          y,
          len,
          R(14, 21),
          a + R(-0.08, 0.08),
          rand() < 0.33 ? roofs[shade > 0.74 ? 8 : shade > 0.38 ? 2 : 6] : pick(roofs),
        ]);
      }
    }
  });
  if (!masking) {
    function covers(x, y) {
      return mask[4 * (Math.floor((x + 2980) * 0.5) + 2980 * Math.floor((y - 1190) * 0.5)) + 3] > 145;
    }
    buildings
      .sort((a, b) => a[1] - b[1])
      .forEach((f) => {
        roof(...f);
        if (!covers(f[0], f[1]))
          record.push(["toit", round(f[0]), round(f[1]), round(f[2]), round(f[3]), round(f[4] / rad)]);
      });
    trees.forEach((f) => {
      if (!covers(f[0], f[1])) tree(...f);
    });
  }
  seed = 812;
  // Courbes urbaines secondaires et alignements plantés
  for (let r of [465, 885, 1450, 2080, 2470]) {
    let p = new Path2D();
    for (let i = 0; i <= 720; i++) {
      let a = (i * rad) / 2,
        rr = r + (r / 16) * (sin(a * 4 + 0.01 * r) + 0.42 * cos(a * 7));
      let x = rr * cos(a),
        y = Y + rr * 0.91 * sin(a);
      if (i === 0) p.moveTo(x, y);
      else p.lineTo(x, y);
      if (i % 3 === 0 && rand() < 0.72) tree(x - 21 * cos(a), y - 21 * sin(a), R(6, 13));
    }
    street(p, r === 1450 ? 26 : 14);
  }
  for (let i = 0; i < points.length; i++) {
    const [x, y] = points[i],
      w = [1, 5, 11].includes(i) ? 42 : 24,
      len = hypot(x, y - Y),
      ang = Math.atan2(y - Y, x);
    if (i === 3) continue;
    const road = new Path2D();
    road.moveTo(0, Y);
    road.lineTo(x, y);
    street(road, w);
    for (let d = 260; d < len - 25; d += R(18, 28))
      for (let side of [-1, 1]) {
        let s = (w * 0.5 + 7) * side;
        if (rand() < 0.27 || d % 373 < 52) continue;
        tree(d * cos(ang) - s * sin(ang), Y + d * sin(ang) + s * cos(ang), R(5, 9));
      }
  }
  let p = "M0 1348 L0 2010 Q35 2150 -268 2420 L-268 2900 L-120 3120";
  street(p, 30);
  street("M0 2010 Q20 2200 268 2420 L268 2900 L120 3120", 27);
  // Parcs
  for (let [x, y, r] of [
    [-1410, 2980, 132],
    [740, 4000, 115],
    [1980, 3520, 130],
    [-2160, 3750, 140],
    [-940, 4300, 112],
    [280, 1720, 94],
    [810, 2290, 124],
    [-1110, 2220, 112],
  ]) {
    disc(x, y, r, "#828b57");
    for (let i = 0; i < 100; i++) {
      let a = R(0, 6.28),
        d = r * sqrt(rand());
      tree(x + d * cos(a), y + d * sin(a), R(7, 22));
    }
    if (x === -1410 || x === 810) {
      disc(x, y, r * 0.54, "#b2ce6b");
      disc(x, y, r * 0.38, stone, 10);
      disc(x, y, r * 0.26, water);
      disc(x, y, r * 0.26, light, 4);
      tree(x - 14, y + 3, 17);
    } else {
      for (let j = 0; j < 4; j++) roof(x + R(-r / 2, r / 2), y + R(-r / 2, r / 2), 34, 19, R(-0.35, 0.35));
    }
  }
  waterway();
  palace();
  plaza();
  market();
  g.restore();
  ramparts();
  console.log(buildings.length, trees.length, gates.map(gateway));
}
function waterway() {
  const p =
    "M1800 2050 C1800 2200 1360 2220 1350 2600 S890 2980 970 3380 S1500 3880 1250 4280 Q1090 4580 1550 4880";
  for (let [w, c] of [
    [85, shadow],
    [74, stone],
    [56, light],
    [50, "#3d6875"],
    [46, "#488c9c"],
    [36, water],
    [20, "#76cfbf"],
  ])
    path(p, c, w);
  disc(1800, 2050, 59, stone);
  disc(1800, 2050, 53, "#418a91");
  disc(1800, 2050, 46, water);
  for (let [x, y, a] of [
    [1350, 2590, 0],
    [1141, 2930, 0.76],
    [972, 3208, 0.05],
    [1010, 3490, -0.55],
    [1295, 3865, -0.35],
    [1240, 4290, 0.47],
    [1250, 4560, -0.48],
  ]) {
    move(x, y, a);
    rect(-70, -12, 140, 38, shadow);
    rect(-65, -14, 130, 28, light);
    rect(-65, -10, 130, 20, stone);
    for (let i = -43; i <= 43; i += 21) rect(i, -14, 2, 28, "#b19b7c");
    end();
  }
  // Chapelle et parc
  move(1590, 4190, -0.09);
  rect(-168, -196, 336, 386, "#547842");
  rect(-144, -174, 288, 344, "#9cc865");
  rect(-144, -8, 288, 16, stone);
  rect(-12, -174, 24, 344, stone);
  for (let k of [-1, 1])
    for (let i = -185; i <= 175; i += 24) {
      tree(k * 149, i, 16);
      if (i > 44) tree(k * 33, i, 10);
      if (abs(i) > 42) tree(k * R(64, 124), i, R(12, 21));
    }
  if (!masking) keep("chapelle", 0, -71, 137, 72, pi / 2);
  roof(0, -71, 137, 72, pi / 2, roofs[10]);
  roof(0, -82, 111, 35, 0, roofs[10]);
  cap(-29, 0, 11, blueMetal);
  cap(29, 0, 11, blueMetal);
  cap(0, -83, 21, blueMetal);
  line(-10, -94, 8, -94, light, 2);
  line(0, -102, 0, -78, light, 2);
  end();
}
function palace() {
  move(0, Y - 393);
  rect(-230, -194, 460, 378, shadow);
  rect(-205, -179, 410, 343, stone);
  for (let [w, c] of [
    [54, "#5e716b"],
    [45, "#9bc7ba"],
    [35, "#408597"],
  ])
    path("M-196 98V-173H196V98", c, w);
  for (let x = -150; x <= 155; x += 27) tree(x, -222, 16);
  rect(-151, -121, 302, 223, "#7f918b");
  rect(-143, -114, 286, 215, "#acb8a6");
  roof(0, 40, 326, 78, 0, ["#97aba1", "#40515c"]);
  for (let i of [-1, 1]) {
    roof(i * 118, -15, 207, 67, pi / 2, ["#9baea6", "#4e656a"]);
    cap(i * 106, -76, 45, greenMetal);
    cap(i * 124, 62, 47, greenMetal);
    cap(i * 162, 115, 23, blueMetal);
    cap(i * 88, 100, 24, greenMetal);
    cap(i * 157, -116, 24, greenMetal);
    for (let j = 0; j < 5; j++) disc(i * (35 + j * 17), 144, 6, light);
  }
  if (!masking) keep("palais", 0, 0, 338, 267, 0);
  cap(0, 0, 95, greenMetal);
  for (let i = 0; i < 16; i++) {
    let a = (i * pi) / 8;
    line(15 * cos(a) - 6, 15 * sin(a) - 6, 91 * cos(a), 91 * sin(a), "#2d434c8f", 2);
    line(15 * cos(a) - 4, 15 * sin(a) - 5, 91 * cos(a) + 2, 91 * sin(a), "#ffffc278", 1);
  }
  cap(-7, -8, 14, greenMetal);
  cap(0, 95, 44, greenMetal);
  rect(-38, 125, 76, 45, "#8a857a");
  rect(-29, 128, 58, 40, "#384049");
  for (let j = 0; j < 7; j++) rect(-50, 157 + j * 5, 100, 3, light);
  end();
}
function plaza() {
  move(0, Y);
  if (!masking) keep("horloge", 0, 0, 34, 34, 0);
  disc(0, 0, 238, "#807864");
  disc(0, 0, 228, "#f8eaca");
  disc(0, 0, 191, "#ded1b7");
  for (let i = 0; i < 32; i++) {
    let a = (pi * i) / 16;
    line(0, 0, 201 * cos(a), 201 * sin(a), "#c4b498", 1.7);
  }
  for (let r of [62, 68, 124, 154, 183, 204, 217]) disc(0, 0, r, light, 3);
  for (let i = 0; i < 88; i++) {
    let ang = (pi * 2 * (i + 0.5)) / 88;
    move(0, 0, ang);
    if (!points.some(([x, y]) => Math.cos(ang - Math.atan2(y - Y, x)) > 0.994)) {
      rect(188, -11, 48, 22, "#60483e68");
      rect(202, -10, 28, 20, "#b76240");
      rect(209, -10, 13, 20, "#f4af72");
      rect(202, -10, 28, 3, light);
      disc(203, -8, 3, light);
      if (i % 11 === 1 || i % 11 === 9) cap(216, 0, 14);
    }
    end();
  }
  for (let i = 0; i < 8; i++) {
    let a = (i * pi) / 4;
    disc(0, 0, 142, "#7a914a", 16, a + 0.12, a + 0.67);
    disc(0, 0, 142, "#bdcf67", 10, a + 0.13, a + 0.66);
    for (let j = 0; j < 6; j++) {
      let t = a + 0.14 + j * 0.1;
      disc(142 * cos(t), 142 * sin(t), 4, j % 3 === 0 ? "#d46e51" : light);
    }
    disc(0, 0, 112, "#fff9e8", 5, a + 0.25, a + 0.53);
  }
  disc(0, 0, 54, "#b5a790");
  disc(0, 0, 45, light);
  disc(0, 0, 40, "#807e70");
  disc(0, 0, 36, "#98e6ec");
  disc(0, 0, 30, "#4187b8");
  path("M-20 1L58 85L88 91L73 56L20 -6Z", "#273c5875");
  disc(0, 0, 17, light);
  rect(-10, -49, 20, 53, "#f8f3d9");
  rect(4, -49, 6, 53, "#aa8d6a");
  rect(-13, -49, 26, 23, "#686d6e");
  disc(0, -37, 9, light);
  line(0, -37, 0, -43, slate, 1.8);
  line(0, -37, 5, -36, slate, 2);
  cap(0, -56, 16, greenMetal);
  line(0, -64, 0, -86, "#fff2ad", 3);
  disc(0, -86, 3, light);
  end();
}
function market() {
  street("M0 3512 L0 3880 M0 4240L0 4985", 49);
  for (let i of [-1, 1]) street("M0 3830L" + i * 335 + " 3860v400L0 4290", 23);
  for (let k of [-1, 1]) cap(k * 41, 4320, 28);
  for (let d = 279; d < 1500; d += R(11, 21))
    for (let k of [-1, 1]) {
      if (d > 560 && d < 1000) continue;
      rect(k * 38 - 7, Y + d, 14, 10, shadow);
      rect(k * 38 - 7, Y + d - 5, 14, 11, pick(["#527b92", "#efaa65", "#c85a38", "#d77851", light]));
      for (let i = 0; i < 3; i++) rect(k * 38 - 6 + i * 5, Y + d - 5, 2, 10, "#fff7dd88");
      if (rand() < 0.35) tree(k * 59, Y + d, 8);
    }
  move(0, 4060);
  rect(-316, -180, 632, 360, shadow);
  rect(-315, -177, 630, 354, stone);
  rect(-298, -160, 596, 320, "#819d49");
  rect(-229, -132, 458, 264, light);
  rect(-221, -124, 442, 248, "#ebd3a9");
  for (let i of [-1, 1]) {
    for (let x = -264; x < 285; x += R(10, 21)) if (abs(x) > 32) tree(x, 144 * i, R(10, 21));
    for (let y = -157; y < 157; y += R(8, 19)) tree(i * 265 + R(-15, 15), y, R(11, 22));
  }
  rect(-201, -103, 402, 206, "#3c7c75");
  rect(-197, -98, 394, 195, water);
  rect(-190, -88, 380, 176, "#76c0a6");
  for (let i = 0; i < 102; i++) rect(R(-188, 170), R(-88, 88), R(3, 17), 1, "#eaffe5ad");
  for (let [x, y, r] of [
    [-131, 38, 37],
    [98, -30, 29],
    [156, 55, 14],
    [-80, 50, 12],
  ]) {
    disc(x, y, r, stone);
    disc(x, y, r * 0.92, "#a9cc4d");
    for (let i = 0; i < 5; i++) tree(x + R(-r / 2, r / 2), y + R(-r / 2, r / 2), r * 0.38);
  }
  for (let i of [-1, 1]) rect(-18, i * 99 - 3, 36, 6, stone);
  end();
}
function ramparts() {
  let front = new Path2D();
  front.arc(0, CY, CR, -pi / 2 - A, -pi / 2 + A);
  move(11, 14);
  path(front, shadow, 39);
  end();
  for (let [w, c] of [
    [35, "#41494d"],
    [31, light],
    [26, "#948d78"],
    [17, "#ded4b6"],
    [10, "#f5f2d5"],
  ])
    path(front, c, w);
  for (let i = -89; i <= 89; i++) {
    let a = (i * A) / 89;
    move(0, CY, a);
    rect(-7, -CR - 19, 14, 36, "#f7eaca");
    rect(-2, -CR - 21, 6, 39, "#999486");
    if (i % 4 === 0) cap(0, -CR, 18, greenMetal);
    end();
  }
  for (let i of [-47.6, 0, 39.4]) {
    move(0, CY, i * rad);
    if (!i) {
      g.translate(0, -CR);
      g.scale(1.7, 1.56);
      g.translate(0, CR);
    }
    if (!masking) keep("porte", 0, -CR, i ? 105 : 178, i ? 42 : 66, 0);
    rect(-46, -CR - 29, 92, 55, shadow);
    rect(-45, -CR - 23, 90, 44, stone);
    rect(-20, -CR - 22, 40, 18, "#4c403a");
    rect(-17, -CR, 34, 32, light);
    for (let k of [-1, 1]) cap(k * 39, -CR, 26);
    end();
  }
  let back = new Path2D();
  back.arc(0, 0, 4989, pi / 2 - B, pi / 2 + B);
  path(back, "#646566", 29);
  path(back, light, 19);
  path(back, "#b29a73", 9);
  for (let i = -18; i <= 18; i++) {
    let a = (i * B) / 18;
    cap(4987 * sin(a), 4987 * cos(a), 13, greenMetal);
  }
}

if (require.main === module) {
  masking = true;
  town();
  mask = g.getImageData(0, 0, 2980, 1975).data;
  seed = 314159;
  masking = false;
  town();
  fs.writeFileSync("cite.csv", record.map((x) => x.join(",")).join("\n") + "\n");
  fs.writeFileSync("city2.raw", canvas.data());
  console.log("city.raw", canvas.width, canvas.height);
}
module.exports = {
  get: () => g,
  begin: (c) => {
    g = c;
    urban = false;
  },
  roof,
  disc,
  cap,
  tree,
  grad,
  rect,
  path,
  greenMetal,
  redMetal,
  blueMetal,
  move,
  end,
  line,
  roofs,
  seed: (n) => (seed = n),
};
