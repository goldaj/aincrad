// Format des trois exports 001-v2, découplé du terrain d’un étage.
const path = require("node:path"),
  fs = require("node:fs"),
  zlib = require("node:zlib");
const { round, floor, max, min } = Math;
// PNG gris 16 bits, sans correction gamma. Un échantillon de valeur n représente n/100 − 64 m.
function u32be(n) {
  let out = Buffer.alloc(4);
  out.writeUInt32BE(n);
  return out;
}
function chunk(type, payload) {
  const data = Buffer.concat([Buffer.from(type, "ascii"), payload]);
  return Buffer.concat([u32be(payload.length), data, u32be(zlib.crc32(data))]);
}
module.exports = function ecrireGrille(dir, Z, N, R) {
  const step = (2 * R) / (N - 1),
    total = N * N;
  if (Z.length !== total) throw Error("Taille de la grille");
  const raw = Buffer.alloc(2 * total),
    lines = Buffer.alloc(2 * total + N);
  const bytes = [];
  const write = (n) => {
    while (n >= 128) {
      bytes.push(128 | (n & 127));
      n >>>= 7;
    }
    bytes.push(n);
  };
  let prev = 0,
    repeat = 0,
    low = 1e6,
    high = -1e6,
    points = 0,
    small,
    big;
  for (let k = 0; k < total; k++) {
    const row = floor(k / N),
      x = (k % N) * step - R,
      y = row * step - R;
    const valid = x * x + y * y <= R * R;
    const h = valid ? round((Z[k] + 64) * 100) : 0;
    if (valid) {
      points++;
      if (h < low) {
        low = h;
        small = [x, y];
      }
      if (h > high) {
        high = h;
        big = [x, y];
      }
    }
    raw.writeUInt16LE(h, 2 * k);
    lines.writeUInt16BE(h, 2 * k + row + 1);
    if (h === prev) {
      repeat++;
      continue;
    }
    if (repeat) {
      write(0);
      write(repeat);
      repeat = 0;
    }
    const delta = h - prev;
    write(delta < 0 ? -2 * delta - 1 : delta * 2);
    prev = h;
  }
  if (repeat) {
    write(0);
    write(repeat);
  }
  const png = Buffer.concat([
    Buffer.from("89504e470d0a1a0a", "hex"),
    chunk("IHDR", Buffer.concat([u32be(N), u32be(N), Buffer.from([16, 0, 0, 0, 0])])),
    chunk("IDAT", zlib.deflateSync(lines, { level: 9 })),
    chunk("IEND", Buffer.alloc(0)),
  ]);
  fs.writeFileSync(path.join(dir, "hauteurs.png"), png);
  fs.writeFileSync(path.join(dir, "hauteurs.r16.gz"), zlib.gzipSync(raw, { level: 9 }));
  const model = {
    n: N,
    pas: step,
    rayon: R,
    zero: 6400,
    minimum: (low - 6400) / 100,
    maximum: (high - 6400) / 100,
    valeurs: Buffer.from(bytes).toString("base64"),
  };
  fs.writeFileSync(
    path.join(dir, "hauteurs.js"),
    "// Terrain interprété. Encodage et repère dans fabrication/relief.cjs.\nwindow.MNT=" +
      JSON.stringify(model) +
      ";\n",
  );
  console.log("Grille de projet", N, step, points, model.minimum, small, model.maximum, big, bytes.length);
};
