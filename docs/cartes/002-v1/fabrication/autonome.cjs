// Une version HTML consultable hors ligne, y compris les gros plans et les coupes.
// Les fichiers originaux de l'édition détaillée ne sont jamais modifiés.
const fs = require("node:fs"),
  path = require("node:path"),
  sharp = require("sharp");
const { createHash } = require("node:crypto");
const root = path.resolve(__dirname, "..");
const target = process.argv[2] ? path.resolve(process.argv[2]) : path.join(root, "Aincrad-02.html");
const cache = process.argv[3] ? path.resolve(process.argv[3]) : null;
if (cache) fs.mkdirSync(cache, { recursive: true });
sharp.cache({ memory: 36, items: 14, files: 10 });
sharp.concurrency(2);
const sources = (n) => fs.readFileSync(path.join(root, n));
const txt = (n) => sources(n).toString("utf8").replace(/\r\n/g, "\n").trimEnd();
const data = {};
const keep = (k, buf) => {
  data[k] = "data:image/webp;base64," + buf.toString("base64");
};
const names = (folder) =>
  fs
    .readdirSync(path.join(root, folder))
    .filter((f) => f.endsWith(".webp"))
    .sort()
    .map((f) => folder + "/" + f);
async function processTiles(folder, size, q) {
  let sum = 0;
  for (let file of names(folder)) {
    const src = sources(file);
    const stamp = createHash("sha256")
      .update(src)
      .update("resize:" + size + ":" + q + ":" + sharp.versions.sharp)
      .digest("hex");
    const cacheFile = cache && path.join(cache, stamp + ".webp");
    let buf;
    if (cacheFile && fs.existsSync(cacheFile)) buf = fs.readFileSync(cacheFile);
    else {
      buf = await sharp(src)
        .resize({ width: size, height: size, kernel: "lanczos3" })
        .webp({ quality: q, effort: 3 })
        .toBuffer();
      if (cacheFile) fs.writeFileSync(cacheFile, buf);
    }
    keep(file, buf);
    sum += buf.length;
  }
  console.log(folder, names(folder).length, size, sum);
}
async function main() {
  for (let k of ["ensemble.webp", ...names("vues")]) keep(k, sources(k));
  await processTiles("tuiles", 938, 67);
  await processTiles("details", 1240, 73);
  if (process.argv.includes("--cache")) return;
  let html = txt("index.html").replace(
    /<link\s+rel="stylesheet"\s+href="atlas.css"\s*\/?>/,
    () => "<style>\n" + txt("atlas.css") + "\n</style>",
  );
  // Les études sont de véritables documents HTML, injectés seulement à l’ouverture.
  const atelier = Object.fromEntries(
    ["tour", "terrain"].map((k) => [k, txt("../../atelier/002/" + k + ".html")]),
  );
  const vues = JSON.stringify(atelier).replaceAll("<", "\\u003c").replaceAll(">", "\\u003e");
  let first = true;
  html = html.replace(/<script\s+src="([^"]+)"><\/script>/g, (_, n) => {
    let pre = first
      ? "window.ETUDES_VOLUME=" + vues + ";\nwindow.COMPACT=" + JSON.stringify(data) + ";\n"
      : "";
    first = false;
    return "<script>\n" + pre + txt(n).replaceAll("</script", "<\\/script") + "\n</script>";
  });
  if (first || /<script[^>]+src=|href="atlas\.css"/.test(html))
    throw Error("Fichier lié au lieu d’être incorporé");
  const trames = JSON.parse(txt("donnees/traces.json"));
  const attendus = [
    "ensemble.webp",
    ...names("vues"),
    ...Array.from({ length: 100 }, (_, i) => "tuiles/" + i + ".webp"),
    ...trames.details.map((i) => "details/" + i + ".webp"),
  ];
  if (Object.keys(data).length !== attendus.length || attendus.some((n) => !data[n]))
    throw Error("Jeu de tuiles différent du registre des tracés");
  fs.writeFileSync(target, html + "\n");
  console.log(
    "HTML autonome",
    fs.statSync(target).size,
    "octets |",
    Object.keys(data).length,
    "images locales",
  );
}
main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
