// Le papier, le relief et les implantations gardent un seul état. Ces petits
// motifs de lecture, eux, peuvent disparaître sans déplacer aucun point du plan.
(function (exports) {
  "use strict";
  const ajouts = [
    ["passage", -827, 923, 19, "F002"],
    ["ecrin", -1468, 4356, 32, "F012"],
    ["borne", -328, -3255, 14, "projet"],
    ["puits", -3737, -1775, 15, "projet"],
    ["clocher", 2130, -3142, 18, "projet"],
  ];
  const tau = Math.PI * 2;
  function dessiner(g, { fans, art, inside }) {
    function rond(x, y, b, col) {
      g.beginPath();
      g.arc(x, y, b, 0, tau);
      g.fillStyle = col;
      g.fill();
    }
    function trait(x, y, u, v, col, w) {
      g.beginPath();
      g.moveTo(x, y);
      g.lineTo(u, v);
      g.strokeStyle = col;
      g.lineWidth = w;
      g.stroke();
    }
    function toit(n, r, col) {
      for (let j = 0; j < n; j++) {
        g.beginPath();
        g.moveTo(0, 0);
        g.lineTo(r, 0);
        g.lineTo(r * Math.cos(tau / n), r * Math.sin(tau / n));
        g.closePath();
        g.fillStyle = col[j % col.length];
        g.fill();
        g.strokeStyle = "#f1ca8c";
        g.lineWidth = 0.21;
        g.stroke();
        g.rotate(tau / n);
      }
    }
    function roc(x, y, r) {
      rond(x + 0.32 * r, y + 0.45 * r, r * 1.1, "#35304e71");
      rond(x, y, r, "#94635b");
      rond(x - 0.14 * r, y - 0.26 * r, 0.83 * r, "#d69d63");
      rond(x - 0.21 * r, y - 0.41 * r, 0.65 * r, "#f1ce82");
    }
    function couronne(x, y, r) {
      rond(x + 1.6, y + 2, r * 1.36, "#273c4388");
      rond(x, y, r * 1.1, "#193f40");
      for (let j = 0; j < 12; j++) {
        const a = (tau * j) / 12,
          d = 0.7 * r;
        rond(x + d * Math.cos(a), y + d * Math.sin(a), r * (0.46 + 0.12 * Math.cos(17 * j)), "#286552");
      }
      rond(x - 0.09 * r, y - 0.24 * r, r * 0.81, "#49804c");
      for (let j = 0; j < 6; j++) {
        const a = (tau * j) / 6,
          d = 0.53 * r;
        rond(x + d * Math.cos(a) - 1, y + d * Math.sin(a) - 1.4, r * 0.39, j % 2 ? "#629747" : "#9dba4d");
      }
    }
    g.save();
    g.lineCap = "round";
    for (const [nom, x, y, r, s] of ajouts)
      if ((s === "projet" ? art : fans) && inside(x, y, r)) {
        g.save();
        g.translate(x, y);
        if (nom === "passage") {
          // Ce petit échantillon de gazon entre deux ressauts cite la bande
          // centrale de F002. Les blocs et toute la géométrie sont de l’atelier.
          g.rotate(0.37);
          for (let j = 0; j < 22; j++) {
            const a = Math.sin(j * 39) * 4,
              b = j - 11;
            trait(a, b, a + 1, b - 1, j % 3 ? "#dce768" : "#6dd776", 0.64);
            for (let d of [-1, 1])
              if (!(j % 2)) roc(d * (7.5 + Math.cos(j)), b, 1.8 + 0.66 * Math.cos(j * 13));
          }
        } else if (nom === "ecrin") {
          for (let j = -4; j <= 4; j++)
            couronne(3.1 * j + 0.8 * Math.cos(j * 14), -4.1 * j, 4.2 + Math.sin(j * 6));
        } else if (nom === "borne") {
          rond(1, 1, 6, "#392e3672");
          rond(0, 0, 6, "#79645a");
          rond(0, 0, 5.6, "#e7d79d");
          rond(0, 0, 4.3, "#43647b");
          for (let j = 0; j < 12; j++) {
            trait(0, -2.4, 0, j % 3 ? -3.2 : -4.8, "#f9da8d", j % 3 ? 0.18 : 0.5);
            g.rotate(tau / 12);
          }
          roc(0, 0, 1.65);
        } else if (nom === "puits") {
          rond(1.7, 1, 6, "#58363f66");
          rond(0, 0, 5, "#754945");
          rond(0, 0, 4.1, "#c49d6e");
          for (let j = 0; j < 28; j++) {
            roc(4, 0, 0.68);
            g.rotate(tau / 28);
          }
          rond(0, 0, 3.4, "#37354a");
          rond(0.3, 0.4, 2.4, "#428097");
          trait(-4, 0, 4, 0, "#88553c", 0.91);
          trait(-4, -0.3, 4, -0.3, "#ffd78a", 0.26);
        } else {
          rond(2, 2, 10, "#39223477");
          rond(0, 0, 9, "#dac68f");
          rond(0, 0, 8, "#6e544d");
          toit(8, 8, [
            "#3b6467",
            "#37636d",
            "#426e74",
            "#69989a",
            "#93b4af",
            "#7ba19f",
            "#588a86",
            "#436770",
          ]);
          roc(0, 0, 1.2);
        }
        g.restore();
      }
    g.restore();
  }
  Object.assign(exports, { ajouts, dessiner });
})(typeof module === "object" ? module.exports : (window.APPORTS = {}));
