// Reprise de la planche de motifs végétaux et des roches du premier rendu.
// 96 frondaisons, des touches de fleurs, des reflets et des éclats de roche.
module.exports = function feuilles({ createCanvas }, { hasard }) {
  const R = hasard(26844),
    rand = () => R(),
    pick = (a) => a[Math.floor(R() * a.length)],
    { round, min, max, sin, cos, hypot, floor, PI: pi } = Math,
    col = (r, g, b, a = 1) =>
      "rgba(" + [r, g, b].map((n) => round(min(255, max(0, n)))).join(",") + "," + a + ")";
  const atlas = createCanvas(1024, 1024),
    ctx = atlas.getContext("2d");
  const brush = (x, y, r, c) => {
    ctx.beginPath();
    ctx.arc(x, y, r, 0, pi * 2);
    ctx.fillStyle = c;
    ctx.fill();
  };
  const ramp = [
    [14, 65, 68],
    [21, 83, 73],
    [34, 96, 65],
    [56, 112, 64],
    [77, 132, 54],
    [108, 148, 49],
    [133, 162, 50],
    [152, 171, 58],
  ];
  // 96 houppiers différents, trois plans de feuillage et rehauts orientés
  for (let k = 0; k < 96; k++) {
    ctx.save();
    ctx.translate((k % 16) * 64 + 32, floor(k / 16) * 64 + 32);
    let [r, g, b] = ramp[k % 8];
    let p = (d, a = 1) => col(r + d * 1.2, g + d, b + d * 0.35, a);
    brush(0, 0, 17, p(-32));
    let balls = [];
    for (let j = 0; j < 21; j++) {
      let a = j * 2.4,
        r = Math.sqrt(j / 21) * 15;
      balls.push([r * cos(a), r * sin(a), R(5, 9)]);
    }
    balls.sort((a, b) => b[0] + b[1] - a[0] - a[1]);
    for (let [x, y, s] of balls) {
      let d = R(-18, 10) - 0.94 * (x + y);
      brush(x, y, s, p(d - 8));
      brush(x - 1, y - 2, s * 0.84, p(d + 6));
      for (let l = 0; l < 12; l++) {
        let a = R(0, 6.28),
          q = R(0, s * 0.95);
        brush(x + q * sin(a) - 1, y + q * cos(a) - 1.5, R(0.6, 2.4), p(d + R(-12, 33), 0.75));
      }
      if (rand() < 0.74) brush(x - s * 0.32, y - s * 0.65, 1.3, p(d + 56));
    }
    ctx.restore();
  }
  // Touches sur les herbes, l’eau et les dalles de pierre
  for (let k = 96; k < 256; k++) {
    ctx.save();
    ctx.translate((k % 16) * 64 + 32, floor(k / 16) * 64 + 32);
    const mode = k >> 5;
    if (mode > 5) ctx.globalAlpha = mode === 6 ? 0.26 : 0.21;
    if (mode === 3 || mode === 4) {
      for (let i = 0; i < 80; i++) {
        let x = R(-21, 21),
          y = R(-21, 21);
        if (hypot(x, y) > 22) continue;
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(x + R(-2, 4), y - R(1, 4));
        ctx.strokeStyle = rand() < 0.52 ? "#fff89a72" : "#21403349";
        ctx.lineWidth = R(0.5, 1.7);
        ctx.stroke();
        if (mode === 4 && rand() < 0.3)
          brush(x, y, R(0.7, 1.8), pick(["#ffe4b2", "#fffcea", "#fffde3", "#ff9965", "#ffcfed", "#f9d743"]));
      }
    } else if (mode === 5) {
      for (let i = 0; i < 16; i++) {
        ctx.fillStyle = pick(["#caefff3d", "#ecfffe62", "#05669644"]);
        ctx.fillRect(R(-25, 13), R(-17, 15), R(2, 13), R(0.45, 1.6));
      }
      if (rand() < 0.02) {
        ctx.fillStyle = "#feffffad";
        ctx.fillRect(-13, 0, 26, 1);
        ctx.fillRect(0, -5, 1, 11);
      }
    } else {
      for (let i = 0; i < 11; i++) {
        let x = R(-14, 12),
          y = R(-10, 16),
          w = R(2, 9),
          h = R(4, 11);
        ctx.fillStyle = mode === 6 ? "#182b4f61" : "#2135589b";
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(x + w, y - h);
        ctx.lineTo(x + w + 2, y);
        ctx.lineTo(x + 1, y + h * 0.6);
        ctx.fill();
        ctx.fillStyle = mode === 6 ? "#fff2bb66" : "#e9d8b7b0";
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(x + w, y - h);
        ctx.lineTo(x - w * 0.4, y - h * 0.5);
        ctx.lineTo(x - w * 0.6, y + h * 0.6);
        ctx.fill();
      }
    }
    ctx.restore();
  }

  return { atlas };
};
