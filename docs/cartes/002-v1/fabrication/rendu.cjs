// Assemblage de la mosaïque. Aucun rendu n'est nécessaire pour lire la carte.
const { createCanvas } = require("@napi-rs/canvas");
const sharp = require("sharp"),
  fs = require("node:fs"),
  path = require("node:path");
const zlib = require("node:zlib");
const { R, side, curves, aplat } = require("./geographie.cjs");
const { outil, hasard } = require("./pinceaux.cjs");
const sol = require("./paysage.cjs"),
  ph = require("./sites.cjs"),
  ct = require("./bourgs.cjs");
const { hypot, abs, min, max, floor, round, sqrt, cos, sin, PI: p } = Math;
const dir = path.resolve(__dirname, ".."),
  off = side / 2;
const out = (s) => path.join(dir, s);
for (let folder of ["tuiles", "details", "donnees"]) fs.mkdirSync(out(folder), { recursive: true });
sharp.concurrency(3);
sharp.cache({ memory: 72, files: 30, items: 20 });
const grain = createCanvas(320, 320),
  brush = grain.getContext("2d"),
  rng = hasard(4321);
for (let i = 0; i < 32000; i++) {
  brush.fillStyle = i % 3 ? "#ffffed18" : "#2322421e";
  brush.fillRect(rng(0, 320), rng(0, 320), rng(0.25, 1.35), rng(0.25, 0.79));
}
const aires = [
  ...ct.plans.map(({ x0, y0, R }) => [x0 - R - 22, y0 - R - 22, x0 + R + 22, y0 + R + 22]),
  ...ph.postes.map(({ x, y, r }) => [x - r * 0.76, y - r * 0.76, x + r * 0.76, y + r * 0.76]),
  ...require("../apports.js").ajouts.map(([, x, y, r]) => [x - r, y - r, x + r, y + r]),
  [-940, 177, -823, 377],
  [-790, 2751, -625, 2861],
  [-677, 3050, -436, 3460],
  [-2156, -3590, -2041, -3531],
  [-4742, 1394, -4702, 1446],
];
const details = [];
for (let j = 0; j < 40; j++)
  for (let i = 0; i < 40; i++) {
    let x = (i * side) / 40 - off,
      y = (j * side) / 40 - off;
    if (aires.some(([l, u, r, b]) => x + side / 40 > l && x < r && y + side / 40 > u && y < b))
      details.push(j * 40 + i);
  }
// Le chemin pavé suit les mêmes courbes que les mesures. Les joints de pierre
// gardent leur pas en traversant une limite de tuile.
function voies(g, visible) {
  const V = outil(g, 12);
  for (const [k, q] of curves.entries()) {
    if (q.kind === "ville" || q.id === "lacets") continue;
    const pave = q.id === "paves" || q.id === "corne",
      r = hasard(k + 217);
    V.piste(q.d, q.width, pave);
    if (q.id === "pont" || q.id === "jardin") continue;
    const points = aplat(q.d);
    let espace = 0;
    for (let i = 1; i < points.length; i++) {
      const [x, y] = points[i - 1],
        [u, v] = points[i],
        L = hypot(u - x, v - y);
      if (!L) continue;
      const dx = (u - x) / L,
        dy = (v - y) / L,
        ang = Math.atan2(dy, dx);
      for (; espace < L;) {
        const a = x + dx * espace,
          b = y + dy * espace,
          step = pave ? r(0.78, 1.3) : r(1, 4.6),
          c = r(),
          h = r(-1, 1) * 0.43 * q.width,
          t = q.width * 0.51 * (r() > 0.5 ? 1 : -1);
        espace += step;
        if (!visible(a, b, q.width * 1.1)) continue;
        const w = q.width * 0.557;
        V.at(a, b, ang);
        if (pave) {
          V.line(0, -w, 0, w, "#7059507a", 0.09);
          V.line(0.09, -w, 0.09, w, "#fff8dd", 0.08);
          for (let j = 0; j < 3; j++) {
            const l = (j - 1) * w * 0.67 + h * 0.16;
            V.line(0, l, step, l, "#71594270", 0.08);
          }
          if (c > 0.58) V.box(0.1, h, step - 0.12, 0.6, "#9d826d52");
        } else {
          V.line(0, t, step * 0.56, t + c - 0.5, "#5b402951", 0.28);
          V.line(0, h, c + 0.25, h - 0.08, "#fffbd885", 0.2);
          V.line(0.2, t - 0.25, 0.72, t - 0.38, "#ffffd780", 0.25);
        }
        V.end();
      }
      espace -= L;
    }
  }
}
function scene(g, tile, x, y, L, scale) {
  const visible = (u, v, b) => u >= x - b && u <= x + L + b && v >= y - b && v <= y + L + b;
  g.lineJoin = "round";
  g.lineCap = "round";
  g.save();
  g.scale(scale, scale);
  g.translate(-x, -y);
  g.save();
  g.beginPath();
  g.arc(0, 0, R, 0, p * 2);
  g.clip();
  sol.dessin(g, tile, x, y, L);
  ph.entaille(g, visible);
  voies(g, visible);
  ph.dessiner(g, visible);
  ct.dessiner(g, visible);
  const { lin, box } = outil(g);
  box(-R, -R, 2 * R, 2 * R, lin(-4200, 400, -300, 3800, ["#ffe97512", "#fff5dc04", "#477fd209"]));
  g.globalAlpha = 0.6;
  g.fillStyle = g.createPattern(grain, "repeat");
  g.fillRect(x - 3, y - 3, L + 6, L + 6);
  g.globalAlpha = 1;
  g.restore();
  ph.bord(g, visible);
  g.restore();
}
function exportation() {
  let props = new Set(),
    logs = [];
  const canv = createCanvas(12, 12),
    g = canv.getContext("2d");
  function keep(ctx, kind, x, y, w, h, a) {
    let z = ctx.getTransform(),
      px = z.a * x + z.c * y + z.e,
      py = z.b * x + z.d * y + z.f;
    if (hypot(px, py) > R) return;
    const e = [
      kind,
      px.toFixed(2),
      py.toFixed(2),
      (w * hypot(z.a, z.b)).toFixed(2),
      (h * hypot(z.c, z.d)).toFixed(2),
      (((((((a + Math.atan2(z.b, z.a)) * 180) / p + 180) % 360) + 360) % 360) - 180).toFixed(2),
      "extrapolation",
    ].join(",");
    if (!props.has(e)) {
      props.add(e);
      logs.push(e);
    }
  }
  ct.dessiner(g, () => true, keep);
  ph.dessiner(g, () => true, keep);
  fs.writeFileSync(
    out("donnees/implantations.csv"),
    "type,x_est_m,y_sud_m,largeur_m,profondeur_m,angle_horaire_deg,statut_geometrie\n" +
      logs.join("\n") +
      "\n",
  );
  if (!sol.vegetation.length) return;
  fs.writeFileSync(
    out("donnees/foret.csv.gz"),
    zlib.gzipSync(
      "x_est_m,y_sud_m,rayon_houppier_m,variante\n" +
        sol.vegetation.map((row) => row.join(",")).join("\n") +
        "\n",
      { level: 9 },
    ),
  );
  const geom = {
    options: require("../apports.js").ajouts.map(([id, x, y, rayon, appui]) => ({ id, x, y, rayon, appui })),
    unite: "m",
    x: "est",
    y: "sud",
    rayon: R,
    emprise: side,
    origine: [0, 0],
    statut: "Implantation de conception, tracés interprétés. Toutes les coordonnées sont proposées.",
    pistes: curves,
    rues: ct.rues,
    ponts: [[-1830, -2820, 43, 12, -45]],
    riviere: [],
    details,
    arbres_hors_villes: sol.vegetation.length,
    implantations: logs.length,
  };
  fs.writeFileSync(out("donnees/traces.json"), JSON.stringify(geom, null, 1) + "\n");
  console.log(
    "Implantations",
    logs.length,
    "houppiers de paysage",
    sol.vegetation.length,
    "tuiles de détail",
    details.length,
    "ponts",
    geom.ponts.length,
  );
}
async function tile(id, haute) {
  const d = haute ? 40 : 10,
    N = 2090,
    l = side / d,
    x = (id % d) * l - off,
    y = floor(id / d) * l - off;
  const c = createCanvas(N, N),
    ctx = c.getContext("2d");
  const k = haute ? floor(id / 160) * 10 + floor((id % 40) / 4) : id;
  scene(ctx, k, x, y, l, N / l);
  const pix = ctx.getImageData(0, 0, N, N);
  await sharp(Buffer.from(pix.data.buffer), { raw: { width: N, height: N, channels: 4 } })
    .webp({ quality: haute ? 88 : 86, effort: 3, alphaQuality: 95 })
    .toFile(out((haute ? "details/" : "tuiles/") + id + ".webp"));
  c.width = 8;
  c.height = 8;
}
(async () => {
  let args = process.argv.slice(2);
  if (args[0] === "objets") return exportation();
  await sol.init();
  if (args[0] === "essai") {
    for (let [name, a, b, w] of [
      ["urbus", -1000, -3950, 369],
      ["taran", 160, 3930, 233],
      ["marome", 1121, -1829, 230],
      ["seuil", -83, -4340, 91],
      ["pont", -1830, -2820, 166],
      ["creux", -2110, -2570, 189],
      ["foret", -480, 3333, 345],
      ["filon", 1540, -1530, 145],
      ["source", -1400, 4410, 214],
      ["tour", 1320, 4270, 422],
      ["verger", 3380, -1990, 260],
      ["gours", 3050, 1580, 125],
      ["aiguilles", -3340, -2810, 425],
      ["rot", 1140, 4110, 100],
      ["cuvette", -840, 270, 252],
    ]) {
      if (args.length > 1 && !args.includes(name)) continue;
      const N = 740,
        c = createCanvas(N, N),
        g = c.getContext("2d");
      for (let j = 0; j < 10; j++)
        for (let i = 0; i < 10; i++) {
          const X = ((i * 1045 - off - a + w / 2) * N) / w,
            Y = ((j * 1045 - off - b + w / 2) * N) / w,
            W = (1045 * N) / w;
          if (X >= N || Y >= N || X + W <= 0 || Y + W <= 0) continue;
          g.save();
          g.beginPath();
          g.rect(X, Y, W, W);
          g.clip();
          scene(g, i + j * 10, a - w / 2, b - w / 2, w, N / w);
          g.restore();
        }
      fs.writeFileSync(
        path.join(process.env.AINCRAD_CACHE || process.cwd(), name + ".jpg"),
        c.toBuffer("image/jpeg", 94),
      );
      console.log(name);
    }
    return;
  }
  if (!args.length || args[0] === "donnees") {
    require("./relief.cjs").publier();
    exportation();
    if (args.length) return;
  }
  let ids = args.length
    ? args
    : Array.from({ length: 100 }, (_, i) => String(i)).concat(details.map((i) => "d" + i));
  let kk = 0;
  for (let a of ids) {
    const h = String(a).startsWith("d"),
      id = Number(h ? a.slice(1) : a);
    await tile(id, h);
    if (global.gc) global.gc();
    if (++kk % 8 === 0 || kk === ids.length)
      console.log(kk + "/" + ids.length, a, round(process.memoryUsage().rss / 1e6), "Mo");
  }
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
