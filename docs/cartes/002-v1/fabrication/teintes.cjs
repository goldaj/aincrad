// Teintes modulées par le sol, son exposition, les ombres portées et l’humidité.
// Les mêmes dimensions de relief régissent le guide peint et les tirages métriques.
"use strict";
const path = require("node:path"),
  sharp = require("sharp");
const G = require("./relief.cjs");
const { abs, min, max, sqrt, floor, sin } = Math;
const { P, Q, R, N, step, idx, noise, s, mix, clamp, Z, hum, sol } = G;
function teintes() {
  const raw = new Uint8ClampedArray(N * N * 4),
    ombre = new Float32Array(N * N);
  for (let j = 0; j < N; j++)
    for (let i = 0; i < N; i++) {
      const k = j * N + i,
        x = P(k),
        y = Q(k),
        z = Z[k];
      if (x * x + y * y > R * R + R * 12) continue;
      const nx = ((Z[k + 1] || 0) - (Z[k - 1] || 0)) / (step * 2),
        ny = ((Z[k + N] || 0) - (Z[k - N] || 0)) / (step * 2);
      // Soleil de haut à gauche. Un deuxième calcul plus diffus vient des interstices.
      const slope = nx * nx + ny * ny;
      const light = (0.74 * nx + 0.66 * ny + 0.465) / sqrt(1 + slope);
      const reach = (ombre[k] = max(z, (ombre[k - N - 1] || 0) - 1.22));
      const jag = noise(y, x + 152, 8),
        wash = noise(x, y, 93),
        land = noise(x - 327, y + 627, 349),
        rim = noise(x + y * 0.43, y, 23),
        brush = 0.33 * wash + 0.22 * rim + 0.09 * jag + 0.42 * land;
      let rock = s(0.024, 0.165, slope + brush * 0.044);
      let wood = hum[k] / 255,
        desert = sol[k] / 255,
        gold = clamp(0.46 + brush + 0.17 * noise(y + 500, x, 688) - z / 180);
      let shade = s(0.15, 6, reach - z),
        cloud = 0.26 * s(0.32, 0.68, noise(x + 0.24 * y, y * 1.6, 960) + 0.17 * land + 0.09 * wash);
      let g1 = 108 + gold * 99,
        g2 = 156 + gold * 54,
        g3 = 70 + gold * 28;
      const thicket = clamp(0.81 + 0.2 * land - 0.24 * wash - 0.07 * rim);
      g1 = mix(g1, 57 + 22 * rim, wood * thicket);
      g2 = mix(g2, 127 + 17 * wash, wood * thicket);
      g3 = mix(g3, 97, wood * thicket);
      const dry = desert * (1 - wood);
      g1 = mix(g1, 220 + 21 * wash, dry);
      g2 = mix(g2, 169 + 27 * brush, dry);
      g3 = mix(g3, 111 + 22 * rim, dry);
      const vein = 13 * sin(z * 0.95 + jag * 0.27) + 24 * jag + 13 * wash + 10 * rim;
      let red = mix(g1, 201 + vein + 14 * desert, rock),
        green = mix(g2, 158 + vein - 29 * desert, rock),
        blue = mix(g3, 115 + 0.78 * vein - 12 * desert, rock);
      const sun = (1 - cloud) * (1 - shade * 0.68),
        illum = clamp(0.885 + 0.61 * (light - 0.42) + jag * 0.053 + rim * 0.06) * sun,
        f = 0.34 + 0.84 * illum,
        t = 9 * jag + 7 * rim;
      raw[k * 4] = red * f + t;
      raw[k * 4 + 1] = green * f + 12 * (1 - illum) + t;
      raw[k * 4 + 2] = blue * mix(f, 1, 0.56) + 41 * (1 - illum) + t * 0.7;
      raw[k * 4 + 3] = 255;
    }
  return raw;
}
if (require.main === module) {
  G.produire();
  G.publier();
  const raw = teintes();
  sharp(Buffer.from(raw.buffer), { raw: { width: N, height: N, channels: 4 } })
    .flatten({ background: "#73aeda" })
    .resize(1536, 1536)
    .png()
    .toFile(process.argv[2] || "guide.png")
    .then(() => console.log("Vue de contrôle prête."));
}
module.exports = { teintes };
