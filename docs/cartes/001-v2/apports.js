// Dessins réversibles sur la carte de travail. Aucune géométrie n'est copiée d'un plan de lecteur.
// Le tirage en grand et le lecteur hors ligne invoquent les mêmes fonctions, en mètres.
(function (exports, Path) {
  "use strict";
  const { cos, sin, PI: p, abs, sqrt } = Math,
    t = 2 * p;
  const ivoire = "#fff4d6",
    ombre = "#1a2e4886",
    brun = "#694839",
    cuivre = "#efb865",
    or = "#ffeab0",
    noir = "#284745";
  const ajouts = [
    ["port", 1775, 600, 104, "F003"],
    ["passerelle", 1696, 748, 43, "F003"],
    ["cabane", -3348, 2898, 77, "F005"],
    ["anse", 810, 2290, 120, "F006"],
    ["etang-n", 2850, -1172, 166, "F003"],
    ["etang-s", 3584, 1857, 191, "F003"],
    ["cadran", -1763, 1443, 82, "projet"],
    ["aqueduc", -1605, -1853, 212, "projet"],
    ["cascade", 2535, 1098, 85, "projet"],
    ["balcon", 360, 4350, 128, "projet"],
  ];
  function dessiner(g, options) {
    const { fans, art, pistes, inside = () => true, pixel = 1 } = options;
    if (!fans && !art) return;
    const fin = pixel > 0.35;
    g.save();
    g.lineJoin = g.lineCap = "round";
    const rect = (x, y, w, h, c) => {
      g.fillStyle = c;
      g.fillRect(x, y, w, h);
    };
    const seuil = (d, c, w = 0) => {
      if (w) {
        g.strokeStyle = c;
        g.lineWidth = w;
        g.stroke(d);
      } else {
        g.fillStyle = c;
        g.fill(d);
      }
    };
    const ligne = (d, c, w) => seuil(new Path(d), c, w);
    const arc = (x, y, b, c, w = 0, a = 0, z = t) => {
      g.beginPath();
      g.arc(x, y, b, a, z);
      if (w) {
        g.lineWidth = w;
        g.strokeStyle = c;
        g.stroke();
      } else {
        g.fillStyle = c;
        g.fill();
      }
    };
    const place = (x, y, a = 0, s = 1) => {
      g.save();
      g.translate(x, y);
      if (a) g.rotate(a);
      if (s !== 1) g.scale(s, s);
    };
    const finPlace = () => g.restore();
    function arbre(x, y, r) {
      arc(x + r * 0.68, y + r * 0.69, r * 1.1, ombre);
      arc(x, y, r, "#275e43");
      for (let i = 0; i < 9; i++) {
        let f = i * 2.39,
          x1 = x + cos(f) * 0.57 * r,
          y1 = y + sin(f) * 0.57 * r;
        arc(x1, y1, r * 0.48, i % 2 ? "#447439" : "#6f9d3e");
        arc(x1 - r * 0.19, y1 - r * 0.22, r * 0.34, i % 2 ? "#9fbb4a" : "#bad64b");
      }
    }
    function toit(x, y, w, h, a, palette = ["#f5d490", "#bd5935", "#883d32"]) {
      place(x, y, a);
      rect(-w * 0.5 + h * 0.35, -h * 0.1, w + 1, h + 0.7, ombre);
      rect(-w * 0.5 - 0.8, -h * 0.5 - 0.8, w + 1.6, h + 1.6, "#35424a");
      rect(-w * 0.5 - 0.44, -h * 0.5 - 0.46, w + 0.89, h + 0.96, ivoire);
      rect(-w * 0.5, -h * 0.5, w, h, palette[1]);
      rect(-w * 0.5, -h * 0.5, w, h * 0.48, palette[0]);
      for (let i = 1; i < h; i += 0.92) rect(-w * 0.5, -h * 0.5 + i, w, 0.19, "#421d2f48");
      for (let i = 2; i < w; i += 3.8) rect(-w * 0.5 + i, -h * 0.5, 0.34, h, "#fff2cc7d");
      rect(-w * 0.5, -0.35, w, 0.96, palette[2]);
      rect(-w * 0.5, -0.45, w, 0.28, or);
      rect(w / 3 - 1, -3.3, 1.8, 2, brun);
      rect(w / 3 - 1.6, -4, 1.8, 1.8, ivoire);
      rect(w / 3 - 1.3, -3.7, 1.2, 1.2, noir);
      finPlace();
    }
    function pont(x, y, w, h, a = 0) {
      place(x, y, a);
      rect(-w / 2 + 1, -h / 2 + 1.4, w + 0.7, h + 0.32, ombre);
      rect(-w / 2, -h / 2, w, h, "#614a36");
      for (let j = 0; j < w - 0.2; j += 0.5) rect(-w / 2 + j, -h / 2, 0.45, h, j % 2 ? "#dca266" : "#ffce87");
      for (let k of [-1, 1]) {
        const y = k * h * 0.48;
        rect(-w / 2, y - 0.2, w, 0.47, "#87633c");
        rect(-w / 2, y - 0.25, w, 0.14, or);
        for (let i = 0; i < w + 1; i += w / 6) {
          arc(i - w / 2, y, 0.43, brun);
          arc(i - w / 2 - 0.06, y - 0.09, 0.27, or);
        }
      }
      finPlace();
    }
    function coque(x, y, a = 0, s = 1) {
      place(x, y, a, s);
      for (let [b, c] of [
        [1.82, "#e1fff66e"],
        [1.36, "#133e52"],
        [1.14, "#754a32"],
        [1, "#ffe7bb"],
        [0.84, "#965c38"],
      ]) {
        g.save();
        g.scale(b, b);
        ligne("M-3 -1.15Q1 -2.25 4 0Q1 2.25 -3 1.15Z", c);
        g.restore();
      }
      for (let x of [-2, 0, 1.8]) rect(x, -1, 0.37, 2, cuivre);
      finPlace();
    }
    function lac(j) {
      const a = j ? 62 : 42;
      place(0, 0, j ? -0.71 : 0.22);
      let d =
        "M-121 -17C-125 -64 -68 -54 -48 -42Q-36 -30 -14 -38C42 -64 111 -65 126 -10C141 58 76 60 39 48Q24 43 -23 65C-79 84 -124 20 -121 -17Z";
      if (!j)
        d = "M-121 -10C-127 -66 -28 -48 7 -60C78 -89 138 -36 84 19C45 70 4 80 -25 44C-67 3 -94 64 -121 -10Z";
      let gradient = g.createRadialGradient(-8, 0, 12, 3, 7, 128);
      ["#156284", "#198ca4", "#5dbfac", "#ddf1a4"].forEach((x, i) => gradient.addColorStop(i / 3, x));
      let couleur = g.createRadialGradient(0, 0, 41, 0, 0, 157);
      couleur.addColorStop(0, "#27483c");
      couleur.addColorStop(1, "#3b573700");
      arc(0, 0, 157, couleur);
      for (let [w, c] of [
        [29, "#233a386b"],
        [22, "#425f50"],
        [15, "#8e9280"],
        [10, "#c6c594"],
        [6, "#9ccab2"],
        [2, "#88c7b5"],
        [0, gradient],
      ])
        ligne(d, c, w);
      if (fin) {
        g.save();
        g.clip(new Path(d));
        g.rotate(j ? 0.71 : -0.22);
        for (let i = 0; i < 1440; i++) {
          const f = i * 2.3999,
            r = 4.27 * sqrt(i);
          let x = r * cos(f),
            y = r * sin(f);
          rect(x, y, 1 + ((i * 37) % 11), 0.32, i % 3 ? "#d6ffff52" : "#0d549a71");
        }
        g.restore();
      }
      if (j) {
        arc(-22, 47, 10, ivoire);
        arc(-22, 47, 8, "#94bf4b");
        arbre(-21, 45, 5);
      }
      for (let i = 0; i < 135; i++) {
        const h = i * 2.38;
        let a = 133 + 12 * sin(h * 3.1),
          b = 82 + 9 * sin(h * 6) + 11 * sin(i);
        if (!j) {
          a -= 9;
          b -= 13;
        }
        let xx = a * cos(h),
          yy = b * sin(h);
        if (i % 3 === 0) arbre(xx, yy, 5 + abs(cos(i)) * 5);
        else {
          arc(xx, yy, 3 + (i % 3), "#82897a");
          arc(xx - 1, yy - 2, 2 + (i % 3), "#b4b28d");
        }
      }
      finPlace();
    }
    function cadran() {
      // Repère de conception en lisière de Rata. Les lacunes du cadran laissent circuler.
      arc(0, 0, 36, "#928f58");
      arc(0, 0, 35, "#c7c28d");
      arc(0, 0, 33, "#f1deb2");
      arc(0, 0, 31, "#afbea3");
      arc(0, 0, 28, "#547373");
      for (let i = 0; i < 48; i++) {
        place(0, 0, (i * t) / 48);
        rect(0, 22, 0.55, i % 3 ? 5 : 7, or);
        rect(-1.6, 31, 3.8, 1.5, brun);
        if (i % 6 === 0) {
          ligne("M-3 6L0 25L3 6Z", cuivre);
          ligne("M0 6V25L3 6Z", ivoire);
          if (i !== 12 && i !== 42) {
            arc(0.8, 35, 3.1, ombre);
            arc(0, 34, 2.7, "#897451");
            arc(0, 34, 2.35, ivoire);
            arc(0, 34, 1.65, "#d89845");
          }
        }
        finPlace();
      }
      arc(0, 0, 10, "#598581");
      arc(0, 0, 9, or, 1.2);
      ligne("M-3 4L15 18L4 -2Z", ombre);
      ligne("M-4 0L0 -16L4 0L0 6Z", "#cb6b38");
      ligne("M-4 0L0 -16L0 6Z", or);
      arc(0, 0, 2, ivoire);
      for (let i = 0; i < 128; i++) {
        const a = i * 2.395,
          z = 39 + 4 * cos(i) + 0.126 * i;
        arc(cos(a) * z, sin(a) * z, 0.38 + (i % 4) * 0.19, i % 2 ? "#ffde72" : "#fffad3");
      }
    }
    function aqueduc() {
      place(0, 0, -0.074);
      for (let i = 0; i <= 12; i++) {
        let x = i * 26 - 156;
        if (i !== 2 && i !== 8 && i !== 9) {
          rect(x + 1.3, 2, 26, 10, ombre);
          rect(x, -3.7, 26, 7.4, "#615a53");
          rect(x, -3.2, 26, 6.4, ivoire);
          rect(x, -2.14, 26, 4.28, "#9b9374");
          rect(x, -1.7, 26, 3.4, "#91afb0");
          for (let j = 0; j < 12; j++) {
            rect(x + 2 * j, -3.5, 0.25, 7, "#4d4d493d");
          }
        } else
          for (let j = 0; j < 9; j++) {
            arc(x + 13 + cos(j * 5) * 9, 6 * sin(j * 3), 0.9 + (j % 3), ivoire);
          }
        rect(x - 3, -5, 9, 13, ombre);
        rect(x - 4, -6, 8, 12, "#8e836e");
        rect(x - 3.48, -5.2, 7, 10.4, ivoire);
        rect(x - 2.6, -4.5, 5.2, 9, "#b3ac92");
        if (i % 3 === 0) arbre(x, -5, 4);
      }
      finPlace();
    }
    function port() {
      // Terre ferme à l'ouest. Seuls les pontons et les coques avancent en eau libre.
      let d = "M-34 -21L-9 -34L17 -26L11 -5L18 17L0 35L-30 27Z";
      ligne(d, "#776b57", 4);
      ligne(d, "#e7d2a6");
      if (fin)
        for (let y = -20; y < 23; y += 2)
          for (let x = -25; x < 9; x += 3.2)
            rect(x + ((y / 2) % 2), y, 3, 1.84, (x + y) % 3 < 1 ? "#e1cfb1" : "#fff2d6");
      pont(29, -17, 46, 3.8, 0.11);
      pont(42, 1, 71, 5.5, 0.09);
      pont(24, 22, 44, 4.2, 0.22);
      pont(75, 5, 21, 3.6, p / 2 + 0.088);
      toit(-10, -19, 21, 11, -0.06);
      toit(-22, 5, 16, 10, p / 2, ["#d5e7d8", "#7096a2", "#426178"]);
      toit(-9, 21, 15, 8, 0.03);
      for (let [x, y, a, s] of [
        [27, -21, 0.22],
        [36, -19, 0.02],
        [48, -1, 0.1],
        [48, 7, 0.2],
        [69, 10, 1.36],
        [34, 30, 0.19],
        [40, 20, 0.14],
      ])
        coque(x, y, a, s || 1);
      for (let i = 0; i < 7; i++) {
        let x = (i % 3) * 2.8 - 12,
          y = 3.3 * Math.floor(i / 3) - 1;
        arc(x, y, 1.1, brun);
        arc(x, y - 0.2, 0.88, cuivre);
      }
      arbre(-36, -12, 6);
      arbre(-29, -25, 7);
      arbre(-30, 20, 5);
      arbre(5, 32, 5);
    }
    function cabane() {
      arc(-2, -5, 18, "#8e9f4f");
      arc(-3, -8, 14, "#acbe63");
      pont(29, 13, 64, 3, 0.43);
      pont(55, 25, 11, 3.8, 1.99);
      coque(51, 25, -1.25, 1.3);
      toit(-4, -6, 16, 10, 0.4, ["#eebe70", "#9e5e37", "#623c28"]);
      rect(-15, 3, 7, 5, brun);
      for (let n = 0; n < 8; n++) rect(-15 + n * 0.92, 3, 0.83, 5, cuivre);
      arbre(-9, -17, 6.6);
      arbre(-19, -8, 5);
      arbre(11, -12, 4.2);
      arbre(-9, 12, 4);
    }
    function anse() {
      // Dans le parc de la partie nord-est de la ville. Deux chemins préexistants surplombent l’eau.
      place(0, 0, 6 * 0.73);
      for (let [b, c] of [
        [24, "#7f785f"],
        [22, ivoire],
        [19, "#637259"],
        [17, "#5aa5a4"],
        [11, "#76cfc2"],
      ])
        arc(0, 0, 56, c, b, -0.31, 1.95);
      for (let j = 0; j < 52; j++) {
        let a = j * 0.041 - 0.26,
          r = 56 + 5 * cos(17 * a);
        rect(r * cos(a), r * sin(a), 1.5, 0.51, "#e1ffe9");
      }
      pont(56, 0, 28, 5.6);
      pont(0, 56, 28, 5.6, p / 2);
      for (let a of [0.31, 0.48, 0.96, 1.21]) {
        arc(78 * cos(a), 78 * sin(a), 8.6, ivoire);
        arc(78 * cos(a), 78 * sin(a), 8, "#d4c393");
        arbre(77 * cos(a), 77 * sin(a), 5);
      }
      finPlace();
    }
    function cascade() {
      place(0, 0, 0.24);
      for (let [b, c] of [
        [25, "#4e4b46"],
        [24, ivoire],
        [22, "#bea47a"],
        [19, "#eed4a0"],
      ])
        arc(0, 0, b, c);
      for (let k = 0; k < 16; k++) {
        place(0, 0, (t * k) / 16);
        rect(-0.55, -23, 1.1, 14, brun);
        arc(0, -22, 1.25, ivoire);
        finPlace();
      }
      arc(0, 0, 10, "#92543b");
      arc(0, 0, 9, "#b86f48");
      arc(0, 0, 6.2, "#d89452");
      arc(0, 0, 2.4, or);
      arc(0, 0, 0.78, brun);
      pont(-34, 3, 34, 4, -0.17);
      arbre(-23, -15, 6);
      arbre(-23, 17, 5);
      finPlace();
    }
    function balcon() {
      place(0, 0, 0.73 * 8);
      rect(-21, -14, 42, 28, ombre);
      rect(-19, -13, 38, 26, "#9b795a");
      for (let i = 0; i < 8; i++) {
        const x = i * 4.62 - 18;
        rect(x, -12, 4.19, 24, "#84bbc4");
        rect(x, -11.8, 3.7, 11.8, "#c7e9e9");
        rect(x, -12, 0.44, 24, or);
      }
      rect(-19, -1, 38, 1.7, ivoire);
      for (let s of [-1, 1]) {
        for (let k = 0; k < 18; k++) arc(-17 + 2 * k, s * 12.7, 1.5, k % 3 ? "#d66247" : "#ffa749");
      }
      finPlace();
    }
    let motifs = {
      port,
      cabane,
      anse,
      "etang-n": () => lac(false),
      "etang-s": () => lac(true),
      cadran,
      aqueduc,
      cascade,
      balcon,
      passerelle: () => pont(0, 0, 66, 4, -0.425),
    };
    if (fans) {
      for (let q of pistes)
        if (q.kind === "fans") {
          let d = new Path(q.d);
          for (let [s, c] of [
            [1.63, "#44342470"],
            [1.16, "#b08a55"],
            [1, "#eac88d"],
            [0.47, "#ffeeb9"],
          ])
            seuil(d, c, q.width * s);
        }
    }
    for (let [nom, x, y, r, s] of ajouts)
      if ((s === "projet" ? art : fans) && inside(x, y, r)) {
        place(x, y);
        motifs[nom]();
        finPlace();
      }
    g.restore();
  }
  exports.dessiner = dessiner;
  exports.ajouts = ajouts;
})(
  typeof module === "object" ? module.exports : (window.APPORTS = {}),
  typeof module === "object" ? require("@napi-rs/canvas").Path2D : window.Path2D,
);
