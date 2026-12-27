// Assemblage de la mosaïque. Aucun rendu n'est nécessaire pour lire la carte.
const { createCanvas, Path2D } = require("@napi-rs/canvas");
const sharp = require("sharp"),
  fs = require("node:fs"),
  path = require("node:path");
const zlib = require("node:zlib");
const { R, side, sites, curves, gate } = require("./geographie.cjs");
const { outil, hasard } = require("./pinceaux.cjs");
const sol = require("./paysage.cjs"),
  ph = require("./sites.cjs"),
  ct = require("./cite.cjs");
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
  // Chaque rectangle détermine quelles sections disposent d'un tirage à huit pixels par mètre.
  [-320, 2640, 321, 3768],
  [-311, 3850, 320, 4235],
  [-178, 4730, 121, 4999],
  [-560, 3070, -312, 3245],
  [825, 3535, 1180, 4182],
  [380, 3800, 598, 3855],
  [275, 2902, 570, 3480],
  [-564, 2720, -412, 2892],
  [-364, 3500, -277, 3570],
  [-538, 4640, -143, 4844],
  [1237, 3787, 1395, 3992],
  [740, 2214, 891, 2396],
  [-392, -1213, -334, -1160],
  [-455, -369, -255, -98],
  [-2905, 100, -2706, 324],
  [712, -538, 909, -359],
  [-4154, 2699, -4015, 2783],
  [2098, -1820, 2161, -1740],
  [2185, -1698, 2390, -1484],
  [-3300, -1176, -3247, -1094],
  [-3155, -1500, -3070, -1451],
  [79, -3188, 315, -2979],
  [401, -3147, 504, -3046],
  [-244, -4438, 77, -4040],
  [1717, 521, 1838, 705],
  [-3380, 2856, -3250, 2941],
  [-3590, 1925, -3350, 2100],
  [-1789, 1392, -1701, 1498],
  [-1650, -1939, -1460, -1812],
  [2486, 1051, 2561, 1130],
  ...[-47.6, 0, 39.4].map((a) => {
    let [x, y] = gate(a);
    return [x - 61, y - 32, x + 61, y + 32];
  }),
];
const details = [];
for (let j = 0; j < 40; j++)
  for (let i = 0; i < 40; i++) {
    let x = (i * side) / 40 - off,
      y = (j * side) / 40 - off;
    if (aires.some(([l, u, r, b]) => x + side / 40 > l && x < r && y + side / 40 > u && y < b))
      details.push(j * 40 + i);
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
  sol.sol(g, tile, x, y, L);
  ph.dessiner(g, visible);
  if (visible(0, 3250, 2930) && y + L > 1210) ct.ville(g, visible);
  const { lin, box } = outil(g);
  box(-5000, -5000, 10000, 10000, lin(-4200, 400, -300, 3800, ["#ffe97512", "#fff5dc04", "#477fd209"]));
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
    if (hypot(px, py) > 5000) return;
    const e = [
      kind,
      px.toFixed(2),
      py.toFixed(2),
      (w * hypot(z.a, z.b)).toFixed(2),
      (h * hypot(z.c, z.d)).toFixed(2),
      (((a + Math.atan2(z.b, z.a)) * 180) / p).toFixed(2),
      "extrapolation",
    ].join(",");
    if (!props.has(e)) {
      props.add(e);
      logs.push(e);
    }
  }
  ct.ville(g, () => true, keep);
  ph.dessiner(g, () => true, keep);
  fs.writeFileSync(
    out("donnees/implantations.csv"),
    "type,x_est_m,y_sud_m,largeur_m,profondeur_m,angle_horaire_deg,statut_geometrie\n" + logs.join("\n") + "\n",
  );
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
    ponts: ct.ponts,
    riviere: ct.bassin,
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
    ct.ponts.length,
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
  await sol.init();
  ct.distribuer();
  let args = process.argv.slice(2);
  if (args[0] === "essai") {
    for (let [name, a, b, w] of [
      ["horunka", -2834, 218, 285],
      ["tolbana", 200, -3083, 300],
      ["rezeru", -4072, 2726, 308],
      ["medai", 825, -450, 295],
      ["ferme", 441, -3108, 190],
      ["port", 1790, 600, 357],
      ["peche", -3337, 2894, 280],
      ["marais", -300, -300, 1230],
      ["grotte", -3275, -1142, 104],
      ["e7", 1030, 3850, 770],
      ["pno", -2106, 2277, 369],
      ["tour", -83, -4283, 595],
    ]) {
      const N = 702,
        c = createCanvas(N, N),
        g = c.getContext("2d");
      const k = floor((a + off) / 1045) + 10 * floor((b + off) / 1045);
      // Aperçu limité à la maille locale pour la végétation de fond.
      scene(g, k, a - w / 2, b - w / 2, w, N / w);
      fs.writeFileSync(path.join(process.cwd(), name + ".jpg"), c.toBuffer("image/jpeg", 94));
      console.log(name);
    }
    return;
  }
  if (!args.length || args[0] === "donnees") {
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
