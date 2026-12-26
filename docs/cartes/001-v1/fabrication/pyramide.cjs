const sharp = require("sharp"),
  fs = require("fs");
sharp.cache({ memory: 100, files: 30, items: 20 });
sharp.concurrency(3);
const to = (n) => "v1/tuiles/" + n + ".webp";
const join = (w, arr) =>
  sharp({ create: { width: w, height: w, channels: 3, background: "#92c4e7" } })
    .composite(arr)
    .removeAlpha();
(async () => {
  let general = [],
    small = [],
    thumb = [];
  for (let j = 0; j < 5; j++)
    for (let i = 0; i < 5; i++) {
      let group = [];
      for (let n = 0; n < 4; n++) {
        let s = n % 2,
          t = n >> 1;
        let input = await sharp(to(2 * i + 20 * j + s + t * 10))
          .resize(1045)
          .png()
          .toBuffer();
        group.push({ input, top: t * 1045, left: s * 1045 });
      }
      let id = i + j * 5;
      let buf = await join(2090, group).png().toBuffer();
      let name = "v1/cache/m" + id + ".webp";
      fs.mkdirSync("v1/cache", { recursive: true });
      await sharp(buf).webp({ quality: 86, effort: 3 }).toFile(name);
      general.push({ input: name, top: j * 2090, left: i * 2090 });
      small.push({
        input: await sharp(buf).resize(600).webp({ quality: 92 }).toBuffer(),
        top: j * 600,
        left: i * 600,
      });
      thumb.push({ input: await sharp(buf).resize(330).png().toBuffer(), top: j * 330, left: i * 330 });
    }
  await join(3000, small).webp({ quality: 88 }).toFile("v1/ensemble.webp");
  await join(1650, thumb).jpeg({ quality: 94, mozjpeg: true }).toFile("v1/apercu.jpg");
  console.log("aperçu");
  await join(10450, general).webp({ quality: 88, effort: 4 }).toFile("v1/aincrad-001-v1.webp");
  console.log("master");
})();
