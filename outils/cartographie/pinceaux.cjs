// Bibliothèque de tracés. Repère métrique de la planche, lumière du NO.
module.exports = function pinceaux({ Path2D }) {
  const { sin, cos, hypot, sqrt, PI: p, abs, min, max } = Math,
    t = 2 * p;
  const murs = ["#f8f2d9", "#c9bea9", "#8b8b88"],
    rouge = ["#ffcf84", "#c35f3a", "#873c35"],
    pale = ["#fff8dd", "#dad9ca", "#939eab"],
    bleu = ["#ccedf0", "#6598aa", "#364b60"],
    ardoise = ["#d1dddb", "#81979e", "#485867"],
    pailles = ["#ffebaa", "#ceaa67", "#936b49"],
    fer = ["#c0d0cc", "#667977", "#223348"],
    pots = ["#ffe7c0", "#d18858", "#813f39"];
  const palette = [murs, pale, pale, pale, murs, pale, pale, ardoise, bleu, pots, rouge, rouge];
  const gold = "#fff1bc",
    pierre = "#e3d2ad",
    clair = "#fff9e3",
    brun = "#694b3b",
    ombre = "#15274372",
    froid = "#13304085",
    eau = "#76c0a6";
  const feuillages = [
    ["#213e40", "#427048", "#6b9b3d", "#abca49"],
    ["#1b4848", "#306b50", "#50914b", "#9cc841"],
    ["#304d45", "#548544", "#95b744", "#d1d963"],
    ["#23433d", "#306444", "#50854a", "#7fbb55"],
  ];
  function hasard(seed) {
    return (a = 0, b = 1) =>
      a + (b - a) * ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
  }
  function outil(ctx, seed = 1615, collect = null) {
    const g = ctx,
      r = hasard(seed),
      choice = (a) => a[Math.floor(r(0, a.length))];
    function paint(c, w) {
      if (w) {
        g.lineWidth = w;
        g.strokeStyle = c;
        g.stroke();
      } else {
        g.fillStyle = c;
        g.fill();
      }
    }
    function disc(x, y, d, c, w = 0, a = 0, b = t) {
      g.beginPath();
      g.arc(x, y, d, a, b);
      paint(c, w);
    }
    function ellipse(x, y, rx, ry, c, a = 0, w = 0) {
      g.beginPath();
      g.ellipse(x, y, rx, ry, a, 0, t);
      paint(c, w);
    }
    function box(x, y, w, h, c) {
      g.fillStyle = c;
      g.fillRect(x, y, w, h);
    }
    function line(x, y, xx, yy, c, w) {
      g.beginPath();
      g.moveTo(x, y);
      g.lineTo(xx, yy);
      paint(c, w);
    }
    function poly(coords, c, w) {
      g.beginPath();
      g.moveTo(...coords[0]);
      for (let a of coords.slice(1)) g.lineTo(...a);
      g.closePath();
      paint(c, w);
    }
    function path(a, c, w) {
      const d = typeof a === "string" ? new Path2D(a) : a;
      if (w) {
        g.lineWidth = w;
        g.strokeStyle = c;
        g.stroke(d);
      } else {
        g.fillStyle = c;
        g.fill(d);
      }
    }
    function grad(x, y, d, colors, l = -0.3, h = -0.42) {
      let b = g.createRadialGradient(x + d * l, y + d * h, 0, x, y, d);
      colors.forEach((v, i) => b.addColorStop(i / (colors.length - 1), v));
      return b;
    }
    function lin(x, y, X, Y, colors) {
      let b = g.createLinearGradient(x, y, X, Y);
      colors.forEach((v, i) => b.addColorStop(i / (colors.length - 1), v));
      return b;
    }
    function at(x, y, a = 0, s = 1) {
      g.save();
      g.translate(x, y);
      if (a) g.rotate(a);
      if (s !== 1) g.scale(s, s);
    }
    const end = () => g.restore();
    const keep = (...args) => {
      if (collect) collect(g, ...args);
    };
    function stone(x, y, w, h, c = clair) {
      box(x + 0.4, y + 0.65, w, h, "#2237497a");
      box(x, y, w, h, c);
      box(x + 0.3, y + 0.4, w - 0.6, h - 0.9, "#ac977649");
    }
    function step(x, y, w, h, n) {
      box(x - w / 2 - 1, y - 0.7, w + 2, h + 0.7, "#6e746c");
      for (let i = 0; i < n; i++) {
        let hh = h / n;
        box(x - w / 2, y + hh * i, w, hh * 0.88, "#dcd3b8");
        box(x - w / 2, y + i * hh, w, 0.28 * hh, clair);
      }
    }
    function hedge(x, y, a, b, w) {
      line(x + w * 0.19, y + w * 0.42, a + w * 0.19, b + w * 0.42, ombre, w * 1.1);
      line(x, y, a, b, "#275244", w);
      line(x - 0.135 * w, y - w * 0.15, a - 0.135 * w, b - w * 0.15, "#648d3f", w * 0.76);
      line(x - 0.28 * w, y - 0.3 * w, a - 0.28 * w, b - 0.3 * w, "#b2cd56", w * 0.26);
    }
    function tree(x, y, d = 6, type = 0, fruit = false) {
      const e = type ? feuillages[type - 1] : choice(feuillages),
        RR = hasard((Math.round(x * 198) + Math.round(y * 1077)) >>> 0);
      keep("arbre", x, y, d * 2, d * 2, 0);
      ellipse(x + d * 0.57, y + d * 0.68, d * 1.65, d * 0.85, "#10294167", 0.79);
      disc(x, y, d, e[0]);
      disc(x - d * 0.06, y - d * 0.12, d * 0.94, e[1]);
      for (let j = 0; j < 20; j++) {
        let i = 19 - j,
          a = i * 2.39,
          b = sqrt(i / 21) * d * 0.89,
          l = cos(a) * b,
          k = sin(a) * b,
          u = d * RR(0.18, 0.37);
        const f = (l + k) / d + RR(-0.4, 0.4);
        disc(x + l, y + k, u, e[f < -0.43 ? 2 : f < 0.88 ? 1 : 0]);
        disc(x + l - u * 0.26, y + k - u * 0.43, u * 0.8, e[f < -0.35 ? 3 : f < 0.88 ? 2 : 1]);
        if (f < 0 || fruit)
          disc(
            x + l,
            y + k - u * 0.69,
            u * 0.32,
            fruit && j % 3 === 0 ? (fruit === "jaune" ? "#ffcd42" : "#e56339") : "#fff6a460",
          );
      }
    }
    function tile(x, y, a, b, p, detail = true) {
      box(x, y, a, b, p[1]);
      box(x, y, a, b * 0.48, p[0]);
      box(x, y, a, 0.57, "#fff7dd94");
      if (!detail) return;
      for (let i = y + 1.4; i < y + b; i += 1.35) box(x, i, a, 0.28, "#432f463d");
      for (let i = x + 1; i < x + a; i += 3.55) {
        box(i, y, 0.38, b, "#ffffe36d");
      }
    }
    function toit(x, y, w, h, a = 0, c = choice(palette), detail = true, kind = "toit", volume = null) {
      keep(kind, x, y, w, h, a);
      at(x, y, a);
      const X = -w / 2,
        Y = -h / 2,
        dx = (cos(a) + sin(a)) * h * 0.39,
        dy = (cos(a) - sin(a)) * h * 0.45;
      const fade = r();
      box(X + dx, Y + dy, w + 1, h + 1, ombre);
      box(X + dx * 0.53, Y + dy * 0.57, w + 0.4, h + 0.6, "#202e4256");
      box(X + dx * 0.19 - 1, Y + dy * 0.21 - 1, w + 2, h + 2, "#445166");
      box(X - 0.65, Y - 0.65, w + 1.3, h + 1.3, clair);
      tile(X, Y, w, h, c, detail);
      const hipped = volume?.croupe ?? fade < 0.67;
      const l = hipped ? min(w * 0.29, h * 0.39) : 0.18;
      if (hipped) {
        poly(
          [
            [X, Y],
            [X, -Y],
            [X + l, 0],
          ],
          c[0],
        );
        poly(
          [
            [X, Y],
            [X, -Y],
            [X + l, 0],
          ],
          "#fff9c850",
        );
        poly(
          [
            [-X, Y],
            [-X, -Y],
            [-X - l, 0],
          ],
          c[2],
        );
        line(X, Y, X + l, 0, clair, 0.55);
        line(-X, Y, -X - l, 0, "#eacfa4", 0.63);
        line(-X, -Y, -X - l, 0, "#3f505683", 0.7);
      }
      line(X + l, 0, -X - l, 0, "#5b444678", 1.25);
      line(X + l, -0.35, -X - l, -0.35, "#fffce7", 0.8);
      if (detail && w > 7) {
        const q = volume?.cheminee ?? (fade < 0.55 ? 1 : -1);
        stone(q * w * 0.24 - 1, Y * 0.6, 1.9, 1.7);
        box(q * w * 0.24 - 0.6, Y * 0.6 + 0.34, 1, 0.85, "#505364");
        if (w > 16) {
          for (let j = 0; j < w / 14; j++) {
            let u = ((j + 0.5) / Math.ceil(w / 14)) * w * 0.67 - w * 0.33;
            box(u - 1.6, h * 0.17, 3.8, h * 0.26, "#565567a1");
            box(u - 2, h * 0.14, 3.38, h * 0.25, pale[0]);
            box(u - 1.45, h * 0.22, 2, h * 0.14, c[2]);
            line(u - 0.5, h * 0.21, u - 0.5, h * 0.33, pale[0], 0.22);
          }
        }
        if (fade > 0.93 && w >= 18) {
          box(-3, -2, 6, 6, "#554542");
          box(-3.7, -2.7, 6, 6, "#d8dcce");
          box(-2.6, -1.7, 4, 4, c[2]);
        }
      }
      end();
    }
    function dome(x, y, b, col = rouge, parts = 10, tall = false) {
      ellipse(x + 0.66 * b, y + 0.68 * b, 1.83 * b, 0.84 * b, "#15284277", 0.78);
      for (const [d, c] of [
        [b + 1.5, "#414857"],
        [b + 0.88, clair],
        [b, grad(x, y, b, ["#fffde1", ...col])],
      ])
        disc(x, y, d, c);
      for (let i = 0; i < parts; i++) {
        const a = (i / parts) * t,
          xx = x + b * 0.97 * cos(a),
          yy = y + b * 0.97 * sin(a);
        line(x - b * 0.17, y - b * 0.22, xx, yy, "#0c274d56", b * 0.021);
        line(x - b * 0.15, y - b * 0.21, xx + 0.38, yy + 0.47, "#ffffba7f", b * 0.016);
      }
      if (b > 24) for (let f of [0.37, 0.59, 0.79, 0.96]) disc(x, y, b * f, "#d7eff04f", 0.7);
      disc(x - b * 0.18, y - b * 0.24, b * 0.1, "#fffae2dc");
      disc(x - b * 0.15, y - b * 0.22, b * 0.049, "#fff7c0");
      if (tall) {
        line(x - b * 0.18, y - b * 0.23, x - b * 0.18, y - 1.32 * b, clair, 1);
        disc(x - b * 0.18, y - b * 1.33, b * 0.11, gold);
      }
    }
    function piste(d, w = 4, urb = false) {
      const e = urb
        ? [
            [1.27, "#4151649e"],
            [1.13, "#fff9e0"],
            [1, "#d6c6ab"],
            [0.85, "#ede1bf"],
            [0.58, "#fff5d68f"],
          ]
        : [
            [1.62, "#59462c58"],
            [1.16, "#c29d59"],
            [0.91, "#eed298"],
            [0.49, "#fff3bbad"],
          ];
      for (let [b, c] of e) path(d, c, w * b);
    }
    function pave(x, y, w, h, d = 1.5) {
      box(x, y, w, h, "#cbbda3");
      for (let j = 0; j < h; j += d) {
        for (let k = -((j / d) % 2) * d * 0.68; k < w; k += d * 1.6) {
          let xx = max(0, k),
            ww = min(w, k + d * 1.57) - xx;
          if (ww > 0)
            box(
              x + xx,
              y + j,
              ww,
              min(h - j, d * 0.942),
              choice(["#f2e7cb", "#ede4c9", "#f8f3da", "#e5ddc1", "#e8d9bf", "#dad4bd"]),
            );
        }
      }
    }
    function fond(x, y, rayon, colors = ["#e1c98c", "#cfbd74", "#afbd5800"]) {
      disc(x, y, rayon, grad(x, y, rayon, colors, 0, 0));
    }
    function eauVive(x, y, b, c = "#72ceb5") {
      disc(x + 1.1, y + 1.3, b + 1.4, ombre);
      disc(x, y, b + 1, "#756e5c");
      disc(x, y, b + 0.7, clair);
      disc(x, y, b, grad(x, y, b, [c, "#5ec1bc", "#287686"]));
      disc(x, y, b * 0.78, "#dcfff587", 0.24);
      disc(x, y, b * 0.43, clair, 0.3);
      disc(x, y, b * 0.16, "#896952");
      disc(x - 0.2, y - 0.5, b * 0.15, clair);
    }
    function fl(x, y, d, col) {
      disc(x, y, d, "#476645");
      for (let i = 0; i < 18; i++)
        disc(
          x + r(-0.75, 0.75) * d,
          y + r(-0.75, 0.75) * d,
          d * 0.16,
          col || choice(["#f7f5de", "#f890ab", "#fcc947"]),
        );
    }
    function rocher(x, y, b) {
      at(x, y, r(-0.25, 0.25), b);
      ellipse(0.34, 0.4, 1.13, 0.77, "#1529417f", 0.58);
      poly(
        [
          [-1, -0.4],
          [-0.27, -1],
          [0.7, -0.85],
          [1, 0.27],
          [0.21, 0.92],
          [-0.86, 0.57],
        ],
        "#435363",
      );
      poly(
        [
          [-1, -0.4],
          [-0.27, -1],
          [0.7, -0.85],
          [0.38, -0.16],
          [-0.42, 0.39],
          [-0.86, 0.57],
        ],
        "#9aa5a0",
      );
      poly(
        [
          [-1, -0.4],
          [-0.27, -1],
          [0.7, -0.85],
          [0.27, -0.63],
          [-0.36, -0.31],
          [-0.78, 0.25],
        ],
        "#e6dbb2",
      );
      poly(
        [
          [-0.37, 0.32],
          [0.41, -0.35],
          [0.7, -0.85],
          [0.93, -0.03],
          [0.15, 0.85],
        ],
        "#787f78",
      );
      line(-0.68, 0.37, -0.4, -0.33, "#fdf1beab", 0.07);
      end();
    }
    return {
      g,
      r,
      choice,
      disc,
      ellipse,
      box,
      line,
      path,
      poly,
      grad,
      lin,
      at,
      end,
      keep,
      stone,
      step,
      hedge,
      tree,
      toit,
      dome,
      piste,
      pave,
      fond,
      eauVive,
      fl,
      rocher,
    };
  }
  return {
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
  };
};
