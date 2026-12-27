// Tirages de diffusion. Le lecteur garde les propositions indépendantes du fond de terrain.
const sharp = require("sharp");
const fs = require("node:fs"),
  path = require("node:path");
const { createCanvas, loadImage } = require("@napi-rs/canvas");
const { dessiner } = require("../apports.js");
const { curves, side } = require("./geographie.cjs");
const dir = path.resolve(__dirname, ".."),
  out = (file) => path.join(dir, file);
sharp.cache({ memory: 58, files: 30, items: 20 });
sharp.concurrency(2);
const blank = (w) =>
  sharp({ create: { width: w, height: w, channels: 4, background: { r: 0, g: 0, b: 0, alpha: 0 } } });
const main = async () => {
  const general = [],
    ensemble = [],
    preview = [];
  const mini = process.argv.includes("apercu");
  const ciel = out("vues/ciel.webp");
  for (let j = 0; j < 5; j++)
    for (let i = 0; i < 5; i++) {
      const c = createCanvas(2090, 2090),
        g = c.getContext("2d");
      g.imageSmoothingQuality = "high";
      for (let q = 0; q < 4; q++) {
        const x = q % 2,
          y = q >> 1;
        const buf = await sharp(out("tuiles/" + (2 * i + 20 * j + x + y * 10) + ".webp"))
          .resize(1045)
          .ensureAlpha()
          .raw()
          .toBuffer();
        const data = g.createImageData(1045, 1045);
        data.data.set(buf);
        g.putImageData(data, 1045 * x, 1045 * y);
      }
      const pixels = () =>
        sharp(Buffer.from(g.getImageData(0, 0, 2090, 2090).data.buffer), {
          raw: { width: 2090, height: 2090, channels: 4 },
        });
      ensemble.push({
        input: await pixels().resize(760).png({ compressionLevel: 2 }).toBuffer(),
        top: j * 760,
        left: i * 760,
      });
      const ox = 2090 * i - side / 2,
        oy = 2090 * j - side / 2;
      g.translate(-ox, -oy);
      dessiner(g, {
        fans: true,
        art: true,
        pistes: curves,
        inside: (x, y, r) => x + r >= ox && x - r <= ox + 2090 && y + r >= oy && y - r <= oy + 2090,
      });
      if (!mini)
        general.push({
          input: await pixels().webp({ quality: 93, effort: 2 }).toBuffer(),
          top: j * 2090,
          left: i * 2090,
        });
      preview.push({
        input: await pixels().resize(390).png({ compressionLevel: 2 }).toBuffer(),
        top: j * 390,
        left: i * 390,
      });
      c.width = c.height = 2;
      if (i === 4) console.log("Bande", j + 1, "/ 5");
      if (global.gc) global.gc();
    }
  await blank(3800)
    .composite(ensemble)
    .webp({ quality: 88, effort: 4, alphaQuality: 96 })
    .toFile(out("ensemble.webp"));
  await sharp(ciel)
    .resize(1950, 1950)
    .composite(preview)
    .removeAlpha()
    .jpeg({ quality: 95, mozjpeg: true })
    .toFile(out("apercu.jpg"));
  console.log("Aperçu prêt");
  if (!mini)
    await sharp(ciel)
      .resize(side, side)
      .composite(general)
      .webp({ quality: 89, effort: 4 })
      .toFile(out("aincrad-001-v2.webp"));
  console.log("Tirages prêts");
};
main().catch((e) => {
  console.error(e);
  process.exit(1);
});
