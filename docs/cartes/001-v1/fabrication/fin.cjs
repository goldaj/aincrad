// Cartographie des espaces hors les murs
const { createCanvas, Path2D, loadImage } = require("@napi-rs/canvas"),
  sharp = require("sharp"),
  fs = require("fs");
const pen = require("./cite2.cjs");
const { round, cos, sin, abs, min, max, hypot, floor, PI: pi } = Math,
  scale = 50 / 3,
  N = 2090,
  OUT = "./v1/tuiles/";
let seed = 26844;
function rand() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed / 4294967296;
}
const R = (a, b) => a + (b - a) * rand(),
  pick = (a) => a[Math.floor(rand() * a.length)],
  col = (r, g, b, a = 1) =>
    "rgba(" + [r, g, b].map((n) => round(min(255, max(0, n)))).join(",") + "," + a + ")";
const roads = [
  [
    [375, 880],
    [343, 866],
    [336, 854],
    [344, 834],
    [338, 821],
    [313, 804],
    [296, 774],
    [300, 736],
    [291, 715],
    [263, 673],
    [282, 639],
    [286, 632],
    [285, 626],
    [272, 613],
    [268, 591],
    [262, 563],
    [279, 550],
    [266, 532],
    [238, 520],
    [235, 489],
    [233, 469],
  ],
  [
    [252, 428],
    [251, 410],
    [245, 398],
    [307, 404],
    [380, 394],
    [470, 392],
    [520, 399],
    [552, 400],
    [590, 382],
    [656, 374],
    [684, 364],
  ],
  [
    [843, 846],
    [832, 832],
    [831, 806],
    [860, 760],
    [850, 737],
    [776, 705],
    [751, 655],
    [744, 642],
    [755, 620],
    [745, 580],
    [725, 552],
    [740, 515],
    [781, 493],
    [853, 475],
    [874, 445],
    [901, 415],
    [885, 396],
    [866, 385],
    [796, 362],
    [742, 360],
    [684, 364],
    [645, 327],
    [626, 304],
    [633, 286],
    [653, 253],
    [654, 232],
    [633, 208],
    [622, 185],
    [630, 158],
    [619, 134],
    [624, 120],
    [616, 105],
  ],
  [
    [299, 760],
    [330, 772],
    [378, 743],
    [448, 717],
    [478, 715],
    [516, 727],
    [562, 737],
    [610, 719],
    [654, 695],
    [719, 687],
    [760, 679],
  ],
  [
    [354, 868],
    [310, 855],
    [236, 846],
    [195, 858],
    [185, 886],
    [157, 914],
    [150, 933],
  ],
  [
    [771, 704],
    [812, 712],
    [856, 741],
    [876, 750],
    [925, 727],
    [986, 692],
    [1005, 692],
  ],
  [
    [651, 232],
    [676, 233],
    [688, 229],
    [699, 238],
  ],
  [
    [626, 769],
    [622, 734],
    [591, 696],
    [615, 668],
    [588, 641],
    [593, 598],
    [576, 566],
    [578, 533],
    [567, 495],
    [583, 463],
    [574, 433],
    [591, 394],
    [616, 377],
    [633, 344],
    [647, 329],
  ],
  [
    [286, 632],
    [293, 626],
    [282, 609],
    [268, 591],
  ],
];
const sights = [
  [616, 92, 18.3],
  [650, 236, 11.8],
  [286, 632, 7.8],
  [725, 552, 7],
  [149, 932, 7],
  [901, 415, 11],
  [680, 233, 5],
  [629, 119, 1.25],
  [293, 627, 6],
  [285, 642, 6],
  [233, 469, 2],
  [650, 236, 14],
];
const rim = [
  [20, 475],
  [49, 362],
  [82, 282],
  [171, 145],
  [281, 57],
  [355, 36],
  [420, 26],
  [525, 38],
  [642, 49],
  [747, 54],
  [823, 54],
  [911, 61],
  [986, 90],
  [1072, 152],
  [1166, 285],
  [1201, 354],
  [1238, 572],
  [1201, 799],
  [1074, 1006],
  [925, 1127],
  [740, 1196],
  [627, 1209],
  [521, 1199],
  [331, 1131],
  [170, 1004],
  [46, 795],
  [14, 572],
];
const mask = createCanvas(2508, 2508),
  m = mask.getContext("2d");
m.scale(2, 2);
let border = new Path2D();
rim.forEach(([x, y], i) => (i ? border.lineTo(x, y) : border.moveTo(x, y)));
border.closePath();
m.fillStyle = "white";
m.fill(border);
m.strokeStyle = "black";
m.lineWidth = 7;
m.stroke(border);
m.lineWidth = 3.1;
m.lineJoin = "round";
function chain(points) {
  const p = new Path2D();
  p.moveTo(...points[0]);
  for (let i = 1; i < points.length - 1; i++) {
    let [x, y] = points[i],
      b = points[i + 1];
    p.quadraticCurveTo(x, y, (b[0] + x) / 2, (b[1] + y) / 2);
  }
  p.lineTo(...points.at(-1));
  return p;
}
for (let rr of roads) m.stroke(chain(rr));
m.fillStyle = "black";
for (let [x, y, r] of sights) {
  m.beginPath();
  m.arc(x, y, r, 0, 2 * pi);
  m.fill();
}
m.beginPath();
m.arc(626, 1110, 342.24612, 0, pi * 2);
m.fill();
let free = mask.data();
const used = (x, y) => free[(floor(2 * x) + 2508 * floor(2 * y)) * 4] < 110;
const cells = Array.from({ length: 100 }, () => ({ trees: [], dots: [] }));
function assign(x, y, type, data, b) {
  for (let j = max(0, floor((y - b) / 125.4)); j <= min(9, floor((y + b) / 125.4)); j++)
    for (let i = max(0, floor((x - b) / 125.4)); i <= min(9, floor((x + b) / 125.4)); i++)
      cells[j * 10 + i][type].push(data);
}
const atlas = createCanvas(1024, 1024),
  ctx = atlas.getContext("2d");
const brush = (x, y, r, c) => {
  ctx.beginPath();
  ctx.arc(x, y, r, 0, pi * 2);
  ctx.fillStyle = c;
  ctx.fill();
};
const ramp = [
  [14, 65, 68],
  [21, 83, 73],
  [34, 96, 65],
  [56, 112, 64],
  [77, 132, 54],
  [108, 148, 49],
  [133, 162, 50],
  [152, 171, 58],
];
// 96 houppiers différents, trois plans de feuillage et rehauts orientés
for (let k = 0; k < 96; k++) {
  ctx.save();
  ctx.translate((k % 16) * 64 + 32, floor(k / 16) * 64 + 32);
  let [r, g, b] = ramp[k % 8];
  let p = (d, a = 1) => col(r + d * 1.2, g + d, b + d * 0.35, a);
  brush(0, 0, 17, p(-32));
  let balls = [];
  for (let j = 0; j < 21; j++) {
    let a = j * 2.4,
      r = Math.sqrt(j / 21) * 15;
    balls.push([r * cos(a), r * sin(a), R(5, 9)]);
  }
  balls.sort((a, b) => b[0] + b[1] - a[0] - a[1]);
  for (let [x, y, s] of balls) {
    let d = R(-18, 10) - 0.94 * (x + y);
    brush(x, y, s, p(d - 8));
    brush(x - 1, y - 2, s * 0.84, p(d + 6));
    for (let l = 0; l < 12; l++) {
      let a = R(0, 6.28),
        q = R(0, s * 0.95);
      brush(x + q * sin(a) - 1, y + q * cos(a) - 1.5, R(0.6, 2.4), p(d + R(-12, 33), 0.75));
    }
    if (rand() < 0.74) brush(x - s * 0.32, y - s * 0.65, 1.3, p(d + 56));
  }
  ctx.restore();
}
// Touches sur les herbes, l’eau et les dalles de pierre
for (let k = 96; k < 256; k++) {
  ctx.save();
  ctx.translate((k % 16) * 64 + 32, floor(k / 16) * 64 + 32);
  const mode = k >> 5;
  if (mode > 5) ctx.globalAlpha = mode === 6 ? 0.26 : 0.21;
  if (mode === 3 || mode === 4) {
    for (let i = 0; i < 80; i++) {
      let x = R(-21, 21),
        y = R(-21, 21);
      if (hypot(x, y) > 22) continue;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + R(-2, 4), y - R(1, 4));
      ctx.strokeStyle = rand() < 0.52 ? "#fff89a72" : "#21403349";
      ctx.lineWidth = R(0.5, 1.7);
      ctx.stroke();
      if (mode === 4 && rand() < 0.3)
        brush(x, y, R(0.7, 1.8), pick(["#ffe4b2", "#fffcea", "#fffde3", "#ff9965", "#ffcfed", "#f9d743"]));
    }
  } else if (mode === 5) {
    for (let i = 0; i < 16; i++) {
      ctx.fillStyle = pick(["#caefff3d", "#ecfffe62", "#05669644"]);
      ctx.fillRect(R(-25, 13), R(-17, 15), R(2, 13), R(0.45, 1.6));
    }
    if (rand() < 0.02) {
      ctx.fillStyle = "#feffffad";
      ctx.fillRect(-13, 0, 26, 1);
      ctx.fillRect(0, -5, 1, 11);
    }
  } else {
    for (let i = 0; i < 11; i++) {
      let x = R(-14, 12),
        y = R(-10, 16),
        w = R(2, 9),
        h = R(4, 11);
      ctx.fillStyle = mode === 6 ? "#182b4f61" : "#2135589b";
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + w, y - h);
      ctx.lineTo(x + w + 2, y);
      ctx.lineTo(x + 1, y + h * 0.6);
      ctx.fill();
      ctx.fillStyle = mode === 6 ? "#fff2bb66" : "#e9d8b7b0";
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + w, y - h);
      ctx.lineTo(x - w * 0.4, y - h * 0.5);
      ctx.lineTo(x - w * 0.6, y + h * 0.6);
      ctx.fill();
    }
  }
  ctx.restore();
}
const csv = [];
function scatter(buf) {
  function rgb(x, y) {
    let i = (floor(x) + 1254 * floor(y)) * 3;
    return [buf[i], buf[i + 1], buf[i + 2]];
  }
  // Relevé du fond peint. Peuplement selon les teintes et la densité de la végétation voisine.
  const step = 0.975;
  for (let j = 20; j < 1240; j += step)
    for (let i = 8; i < 1245; i += step) {
      let x = i + R(-0.435, 0.435),
        y = j + R(-0.435, 0.435);
      if (used(x, y)) continue;
      const [r, g, b] = rgb(x, y);
      const eau = b > g * 0.83 && b > 105 && g > r + 31 && g > 80;
      let n = 0,
        v = 0;
      for (let a = -4; a <= 4; a += 2)
        for (let h = -4; h <= 4; h += 2) {
          const [l, o, u] = rgb(x + a, y + h);
          if (o - l > 9 && o - u > -16 && o < 155) n++;
          if ((u > o + 12 && u > 100) || (l > o + 3 && l > 123)) v++;
        }
      const mass = n > 11 && v < 8,
        green = g > r + 4 && g > b - 15 && b < 136;
      if (
        green &&
        !eau &&
        ((mass && g < 185 && rand() < 0.86) ||
          (n > 6 && g < 154 && rand() < 0.86) ||
          (g < 118 && rand() < 0.65) ||
          (n > 1 && g < 170 && rand() < 0.043))
      ) {
        let r0 = R(0.335, 0.85) * (mass ? 1 : 0.8),
          k = min(7, max(0, round((0.68 * g + 0.32 * r - 45) / 17 + R(-0.4, 0.65)))) + 8 * floor(rand() * 12);
        assign(x, y, "trees", [x, y, r0, k], 3.2);
        csv.push(
          [round((x - 626) / 0.12), round((y - 606) / 0.12), round((r0 / 0.12) * 10) / 10, k].join(","),
        );
        continue;
      }
      let mode = eau ? 5 : green || (g > b + 35 && r < g + 22) ? 3 : 6;
      if (mode === 3 && rand() < (b > 98 ? 0.24 : 0.027 + 0.07 * max(0, sin(x / 6) * cos(y / 5)))) mode = 4;
      if (mode === 6 && rand() > 0.64) mode = 7;
      if (mode === 5 && rand() < 0.31) continue;
      let k = mode * 32 + floor(rand() * 32);
      assign(x, y, "dots", [x, y, R(0.7, 1.66) * (mode === 6 ? 1.23 : 1), k], 3.5);
    }
  console.log(csv.length, "arbres hors les murs");
  fs.writeFileSync("futaie.csv", "x_est_m,y_sud_m,rayon_houppier_m,variante\n" + csv.join("\n") + "\n");
}
const drawSites = require("./finitions.cjs");
async function render() {
  fs.mkdirSync(OUT, { recursive: true });
  const bg = await loadImage("relief.png");
  scatter(await sharp("relief.png").removeAlpha().raw().toBuffer());
  let fd = fs.openSync("city2.raw", "r"),
    s0 = round(626 * scale - 5960),
    t0 = round(606 * scale + 2380);
  function stamp(g, x, y, r, k) {
    let u = r * 1.41;
    g.drawImage(atlas, 64 * (k % 16), 64 * floor(k / 16), 64, 64, x - u, y - u, u * 2, u * 2);
  }
  const list = [];
  const sel = process.argv.slice(2).map(Number);
  for (let tile of sel.length ? sel : Array.from({ length: 100 }, (_, i) => i)) {
    let row = floor(tile / 10),
      column = tile % 10,
      s = column * N,
      t = row * N,
      cell = cells[tile];
    let frame = createCanvas(N, N),
      g = frame.getContext("2d");
    g.imageSmoothingEnabled = true;
    g.imageSmoothingQuality = "high";
    g.translate(-s, -t);
    g.scale(scale, scale);
    g.drawImage(bg, 0, 0);
    for (let dot of cell.dots) stamp(g, ...dot);
    for (let [x, y, r] of cell.trees) {
      g.beginPath();
      g.ellipse(x + r * 0.68, y + r * 0.65, r * 1.27, r * 0.88, 0.65, 0, pi * 2);
      g.fillStyle = "#13294077";
      g.fill();
    }
    for (let tree of cell.trees) stamp(g, ...tree);
    // Usure des pistes et relais de végétation
    for (let rr of roads)
      for (let [x, y] of rr) {
        if (x * scale < s - 250 || x * scale > s + N + 250 || y * scale < t - 250 || y * scale > t + N + 250)
          continue;
        for (let h = 0; h < 8; h++)
          stamp(g, x + Math.sin(h * 21 + x) * 2.4, y + Math.cos(h * 13 + y) * 2.7, 0.45, 102 + h);
      }
    pen.begin(g);
    pen.seed(31751);
    drawSites(pen, roads, chain, round(column * 125.4), round(row * 125.4), list.length ? null : list);
    const L = max(s0, s),
      T = max(t0, t),
      W = min(s0 + 11920, s + N) - L,
      H = min(t0 + 7900, t + N) - T;
    if (W > 0 && H > 0) {
      let im = createCanvas(W, H),
        gg = im.getContext("2d"),
        img = gg.createImageData(W, H);
      let data = img.data;
      for (let j = 0; j < H; j++)
        fs.readSync(fd, data, j * W * 4, W * 4, ((T - t0 + j) * 11920 + L - s0) * 4);
      gg.putImageData(img, 0, 0);
      g.resetTransform();
      g.drawImage(im, L - s, T - t);
    }
    // Trame dessinée à l’échelle de l’îlot et des pierres
    g.resetTransform();
    if (H > 0 && W > 0) {
      const veneer = g.createLinearGradient(
        360 * scale - s,
        840 * scale - t,
        810 * scale - s,
        1120 * scale - t,
      );
      veneer.addColorStop(0, "#fff09328");
      veneer.addColorStop(0.52, "#fffef105");
      veneer.addColorStop(0.9, "#5168a419");
      g.save();
      g.beginPath();
      g.arc(626 * scale - s, 1110 * scale - t, 342.24612 * scale, 0, pi * 2);
      g.clip();
      g.beginPath();
      g.arc(626 * scale - s, 606 * scale - t, 600 * scale, 0, pi * 2);
      g.clip();
      g.fillStyle = veneer;
      g.fillRect(0, 0, N, N);
      let grain = createCanvas(125, 125),
        q = grain.getContext("2d");
      for (let j = 0; j < 2200; j++) {
        q.fillStyle = j % 2 ? "#ffffff1d" : "#341e2318";
        q.fillRect(R(0, 125), R(0, 125), R(1, 4), R(0.8, 2));
      }
      g.fillStyle = g.createPattern(grain, "repeat");
      g.fillRect(0, 0, N, N);
      g.restore();
    }
    await sharp(frame.data(), { raw: { width: N, height: N, channels: 4 } })
      .removeAlpha()
      .webp({ quality: 82, effort: 3 })
      .toFile(OUT + tile + ".webp");
    if (global.gc) global.gc();
    if (tile % 10 === 9 || sel.length)
      console.log("tuile", tile, "mémoire", round(process.memoryUsage().rss / 1e6));
  }
  fs.closeSync(fd);
  fs.writeFileSync("campagne.csv", list.map((l) => l.join(",")).join("\n") + "\n");
  fs.writeFileSync("axes.json", JSON.stringify({ rim, roads, sights }));
}
render().catch((e) => {
  console.error(e);
  process.exit(1);
});
