const { Path2D } = require("@napi-rs/canvas");
module.exports = (p, roads, chain, cx, cy, ledger) => {
  const { roof, disc, cap, tree, grad, rect, path, greenMetal, redMetal, blueMetal, move, end, line, roofs } =
    p;
  const { sin, cos, PI: pi } = Math;
  let seed = 8339;
  const rand = () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296,
    R = (a, b) => a + (b - a) * rand();
  const cream = "#f9ecc9",
    rock = "#928876",
    w = "#fdf7df",
    s = "#34465693";
  // Le marais et les vallons intermédiaires sont dessinés sous les chemins
  function boulder(x, y, r) {
    if (x > 115 && (x < cx - 16 || x > cx + 142 || y < cy - 16 || y > cy + 142)) return;
    const a = sin(x * 21 + y * 2);
    move(x, y, a * 0.42);
    p.get().scale(r, r);
    disc(0.25, 0.2, 1.3, grad(0.25, 0.2, 1.3, ["#182936ad", "#20294080", "#263e3300"]));
    for (let j = 0; j < 20; j++) {
      let t = sin(x * j * 22.6 + y) * 0.93,
        v = cos(y * j * 18.73 + x) * 0.76,
        k = 0.4 * (1 - 0.38 * Math.abs(t));
      move(t * (1 - Math.abs(v * 0.5)), v);
      p.get().scale(k, k * (1 + Math.abs(v)));
      path("M-1 .4L-.9 -.25L.2 -1L1 -.48L.6 .8L-.5 .8Z", v > 0 ? "#344459b0" : "#525e65bf");
      path("M-.98 .4L-.9 -.25L.2 -1L.05 -.27L-.41 .23Z", t < 0 ? "#eddfa8c9" : "#b8b395b5");
      path("M-.41 .23L.05 -.27L.2 -1L.92 -.48L.5 -.2L.15 .5Z", t > 0 ? "#76838fa8" : "#b6b594b5");
      line(-0.7, 0.3, 0.2, -0.89, "#ffecb37a", 0.11);
      end();
    }
    end();
  }
  for (let j = 0; j < 175; j++) {
    let t = R(0, 6.28),
      d = Math.sqrt(rand()),
      x = 588 + 61 * d * cos(t),
      y = 566 + 37 * d * sin(t);
    let r = R(0.9, 4.6);
    disc(x, y, r * 1.6, grad(x, y, 1.6 * r, ["#628d75b3", "#69924d69", "#9fa05200"]));
    if (j % 3) {
      move(x, y, R(-0.4, 0.4));
      p.get().scale(1, 0.54);
      for (let k = 0; k < 15; k++) {
        let a = 2.4 * k;
        disc(
          cos(a) * r * 0.58,
          sin(a) * r * 0.4,
          (0.36 + 0.14 * sin(x * k)) * r,
          j % 2 ? "#40787872" : "#47887a64",
        );
        line(
          cos(a) * r * 0.5,
          sin(a) * r * 0.55,
          cos(a) * r * 0.5 + 0.17 * r,
          sin(a) * r * 0.55,
          "#d7f0cc75",
          0.08,
        );
      }
      end();
    }
    for (let k = 0; k < 8; k++) {
      let a = R(0, 6.28),
        u = x + r * cos(a),
        v = y + 0.65 * r * sin(a);
      line(u, v, u + 0.16, v - 0.35, "#655f32", 0.12);
      line(u, v, u - 0.15, v - 0.4, "#ffffa1", 0.08);
    }
  }
  for (let i = 0; i < 580; i++) {
    let f = rand(),
      k = i % 2 ? 1 : -1;
    let x = 822 - 100 * f + sin(7 * f) * 12 + k * R(12, 37),
      y = 767 - 192 * f;
    let r = R(0.5, 3.5) * (0.45 + Math.sin(pi * f));
    if (x < 820 && x > 673) boulder(x, y, r);
  }
  const ravin = chain(roads[7].slice(8, 11));
  let tr = p.get().createLinearGradient(0, 421, 0, 500);
  for (let [pos, c] of [
    [0, "#44483700"],
    [0.47, "#293943"],
    [0.69, "#3b3d39ca"],
    [1, "#77623800"],
  ])
    tr.addColorStop(pos, c);
  for (let w1 = 16; w1 >= 1; w1 -= 2) {
    p.get().globalAlpha = w1 > 6 ? 0.11 : 0.61;
    path(ravin, tr, w1);
  }
  p.get().globalAlpha = 1;

  for (let j = 0; j < 135; j++) {
    let v = R(428, 492),
      x = 574 + (v < 463 ? (v - 429) * 0.25 : 8 - (v - 463) * 0.5);
    boulder(x + (j % 2 ? -1 : 1) * R(3, 14), v, R(0.3, 2.1));
  }
  for (let [i, rr] of roads.entries()) {
    let trail = chain(rr);
    path(trail, "#60522c73", i < 3 ? 0.69 : 0.43);
    path(trail, "#d7ad6d", i < 3 ? 0.52 : 0.32);
    path(trail, "#f8deb4", i < 3 ? 0.31 : 0.21);
  }
  for (let [x, y, a] of [
    [876, 750, 0.1],
    [592, 593, 1.34],
    [577, 553, 1.65],
  ]) {
    move(x, y, a);
    rect(-3, -0.74, 6, 1.58, s);
    rect(-3, -0.86, 6, 1.48, "#806146");
    for (let i = -3; i < 3; i += 0.29) rect(i, -0.7, 0.26, 1.17, "#deb67e");
    line(-3, -0.77, 3, -0.77, cream, 0.11);
    line(-3, 0.58, 3, 0.58, cream, 0.11);
    end();
  }
  let ref;
  function site(x, y) {
    ref = [x, y];
    move(x, y);
    p.get().scale(0.12, 0.12);
  }
  function paving(x, y, r) {
    disc(x, y, r * 1.22, grad(x, y, r * 1.22, ["#e2cb94", "#c8bc76", "#aaba5600"]));
    for (let j = 0; j < 1100; j++) {
      let t = j * 2.39,
        d = Math.sqrt(rand()) * r * 1.24;
      rect(
        x + d * cos(t),
        y + d * sin(t),
        R(0.5, 2.4),
        R(0.4, 1.4),
        rand() < 0.4 ? "#faf0ce85" : "#3e52262b",
      );
    }
    for (let i = 0; i < 38; i++) {
      let t = i * 2.39,
        d = R(r * 0.86, r * 1.1);
      if (Math.abs(sin(t)) > 0.94 || Math.abs(cos(t)) > 0.94) continue;
      tree(x + d * cos(t), y + d * sin(t), R(2, 7));
    }
  }
  function house(x, y, w, h, a) {
    if (ledger)
      ledger.push([
        "toit",
        Math.round((ref[0] - 626) / 0.12 + x),
        Math.round((ref[1] - 606) / 0.12 + y),
        Math.round(w),
        Math.round(h),
        Math.round((a * 180) / pi),
      ]);
    roof(x, y, w, h, a, roofs[[7, 7, 9, 10, 5, 8, 2][Math.floor(rand() * 7)]]);
  }
  function hameau(x, y, n) {
    site(x, y);
    paving(0, 0, 85);
    for (let i = 0; i < n; i++) {
      let t = (i * 2 * pi) / n + 0.21 + R(-0.12, 0.12),
        r = R(29, 60);
      let a = cos(t) * r,
        b = sin(t) * r;
      line(a, b, R(-6, 6), R(-5, 5), "#ead6a4", 2.1);
      house(a, b, R(12, 21), R(8, 13), t + R(-0.34, 0.4));
      tree(1.34 * a, 1.34 * b, 5);
    }
    disc(0, 0, 9, cream);
    disc(0, 0, 4, rock);
    disc(0, 0, 2.6, "#68abc1");
    end();
  }
  // Horunka. Vergers au nord, champs au sud, pâtures à l’est
  site(286, 632);
  for (let j = 0; j < 4; j++) {
    rect(-65 + j * 32, 55, 31, 42, j % 2 ? "#d4ad56" : "#b8bc51");
    for (let h = 0; h < 9; h++) rect(-64 + j * 32 + h * 3.4, 55, 1.1, 42, "#9770348e");
  }
  rect(53, -37, 55, 63, "#aacb53");
  for (let j = 0; j < 10; j++) {
    rect(53 + j * 6, 26, 1, 2, rock);
    rect(106, -36 + j * 7, 1, 2, rock);
  }
  for (let j = 0; j < 4; j++)
    for (let k = 0; k < 4; k++) {
      let x = 4 + j * 13,
        y = -96 + 12 * k;
      tree(x, y, 5);
      disc(x - 1, y, 0.94, "#e55535");
      disc(x + 2, y - 2, 0.98, "#da552a");
    }
  end();
  hameau(286, 632, 9);
  site(286, 632);
  house(0, -10, 17, 9, 0);
  cap(-14, -52, 4);
  cap(-3, -52, 4);
  end();
  hameau(725, 552, 8);
  hameau(149, 932, 6);
  function moulin(x, y, r) {
    disc(x + 5, y + 7, r + 1, s);
    disc(x, y, r, cream);
    cap(x, y - 4, r * 0.86);
    disc(x, y, 3, rock);
    for (let i = 0; i < 4; i++) {
      move(x, y, (i * pi) / 2 + 0.63);
      rect(-0.85, 0, 1.7, r * 2.15, "#74462a");
      rect(-3.8, 4, 3.8, r * 1.72, w);
      for (let j = 5; j < r * 2; j += 2.6) rect(-3.8, j, 4, 0.5, "#b5926d");
      end();
    }
    disc(x, y, 1.7, cream);
  }
  site(650, 236);
  paving(0, 0, 108);
  for (let t of [0, 0.83, 1.36, 2.19, 3.31, 4.7, 5.6]) line(0, 0, cos(t) * 104, sin(t) * 104, cream, 4);
  disc(0, 0, 71, "#ebd3a6", 4);
  for (let [r, n] of [
    [46, 11],
    [81, 22],
  ])
    for (let i = 0; i < n; i++) {
      let t = (2 * pi * (i + 0.22)) / n;
      if (i === 0 || Math.abs(cos(t)) < 0.14 || i === n - 1) continue;
      let x = r * cos(t),
        y = r * sin(t);
      if ((x > 52 && y < -34 && y > -64) || (x < -58 && y > 20 && y < 53)) continue;
      if (x < -20 && x > -60 && y < 0) continue;
      if (x > 20 && x < 60) {
        R(12, 18);
        R(10, 14);
        rand();
        continue;
      }
      house(x, y, R(12, 18), R(10, 14), t + 1.5);
      if (i % 2 === 0) tree(x * 1.18, y * 1.18, 5);
    }
  disc(3, 10, 20, cream);
  disc(3, 10, 13, "#9ccf60");
  disc(3, 10, 8, rock);
  disc(3, 10, 6, "#79d7dd");
  disc(3, 10, 2, w);
  tree(-10, 14, 5);
  moulin(-24, -19, 10);
  moulin(69, -49, 9);
  moulin(-74, 38, 8);
  // Terrasse et passerelle entre les deux noyaux
  for (let [w0, c] of [
    [27, "#867b5d"],
    [19, "#4e5851"],
    [11, "#293c3c"],
  ])
    path("M41 -89L37 -30L45 -14L39 26L48 56L40 84", c, w0);
  for (let j = 0; j < 86; j++) {
    let y = j * 2 - 85,
      x = 41 + 15 * (j % 2 ? 1 : -1) + sin(j * 3.88) * 3 + sin(y / 7) * 3;
    boulder(x, y, 3.7);
  }
  rect(18, -3, 43, 9, s);
  rect(17, -4, 45, 7, "#653d21");
  for (let i = 0; i < 37; i++) rect(17 + i * 1.2, -4, 0.95, 6, "#e5bf7c");
  for (let i of [17, 61]) {
    rect(i, -6, 2, 11, "#764c27");
    rect(i, -6, 1, 11, cream);
  }
  for (let i of [-5, 3]) line(17, i, 62, i, cream, 0.8);
  for (let i of [-29, 0, 29]) house(94, i, 16, 10, 0.12);
  // Amphithéâtre indépendant de la place
  disc(-51, -53, 18, "#c8af85");
  for (let j = 0; j < 5; j++) {
    disc(-51, -53, 19 - 2.5 * j, rock, 2.4, 2.55, 5.96);
    disc(-51, -53, 18 - 2.5 * j, cream, 1.4, 2.55, 5.96);
  }
  rect(-56, -46, 16, 5, cream);
  line(-23, -94, -7, -94, cream, 5);
  line(9, -94, 23, -94, cream, 5);
  cap(-10, -94, 6, greenMetal);
  cap(10, -94, 6, greenMetal);
  end();
  site(680, 233);
  for (let j = 0; j < 3; j++) {
    rect(8 + j * 16, -34, 15, 66, ["#9db943", "#dac866", "#aac448"][j]);
    for (let k = 0; k < 8; k++) rect(8 + j * 16 + 2 * k, -34, 1, 66, "#68822e77");
  }
  rect(-49, 0, 50, 24, "#c3ab73");
  house(-22, -7, 31, 16, 0);
  house(-41, 15, 21, 11, pi / 2);
  tree(0, -16, 8);
  end();
  // Fragments du seuil rocheux à l’est
  site(233, 469);
  for (let i = 0; i < 14; i++) {
    let a = (pi * i) / 13;
    boulder(11 * cos(a), -10 * sin(a), 6);
  }
  disc(0, 0, 7, "#292d34");
  disc(0, 1, 4.7, "#141a26");
  rect(-3.8, 4, 7.6, 8, "#766a52");
  end();
  site(901, 415);
  move(0, 0, -0.28);
  for (let j = 1; j <= 2500; j++) {
    let t = j * 2.39,
      d = Math.sqrt((j % 257) / 257) * 120;
    rect(d * cos(t), d * sin(t), 1 + 1.6 * Math.abs(sin(j)), 1.6, j % 2 ? "#fff5b34a" : "#38523c64");
  }
  for (let [x, y, a, l] of [
    [-60, -50, 0, 78],
    [-60, -50, 1.57, 81],
    [40, -39, 1.57, 50],
    [-40, 51, 0, 100],
    [64, 14, -0.2, 38],
    [-27, -27, 0, 42],
    [-24, -27, 1.57, 38],
  ]) {
    move(x, y, a);
    for (let j = 0; j < l; j += 6) {
      if (rand() < 0.18) continue;
      rect(j + 3, 4, 6, 9, s);
      rect(j, 0, 5.8, 7, rand() < 0.4 ? rock : cream);
    }
    end();
  }
  for (let i = 0; i < 7; i++) {
    let x = i * 9 - 27;
    disc(x, 30, 3.4, rock);
    disc(x, 28, 2.6, w);
  }
  for (let i = 0; i < 24; i++) tree(R(-86, 87), R(-49, 60), R(2, 6));
  end();
  end();
  // Coupe conventionnelle du haut du fût, sans palais ni escalier inventé.
  site(616, 92);
  disc(41, 58, 161, "#17384683");
  disc(0, 3, 152, "#344654");
  disc(0, 0, 150, grad(0, 0, 150, ["#fcf9e3", "#e5d6b4", "#748182"]));
  for (let i = 0; i < 48; i++) {
    move(0, 0, (i * pi) / 24);
    rect(-4, 131, 8, 20, i % 3 === 0 ? cream : "#b6b7a7");
    rect(-3, 129, 1.4, 22, rock);
    end();
  }
  disc(0, 0, 131, cream);
  disc(0, 0, 124, "#778488");
  disc(0, 0, 119, "#bbcbc5");
  disc(0, 0, 110, grad(0, 0, 110, ["#f5f8ee", "#cfdbd6", "#abbfbe"]));
  disc(0, 0, 92, "#ffffff8c", 2);
  for (let r of [101, 113, 128, 134, 147]) disc(0, 0, r, w, 1.5);
  rect(-15, 135, 30, 19, "#485060");
  rect(-10, 140, 20, 15, "#503728");
  line(0, 141, 0, 154, "#baa071", 0.9);
  for (let k of [-1, 1]) {
    disc(16 * k, 154, 4, "#a9622e");
    disc(16 * k, 154, 2, "#ffec8c");
  }
  for (let i = 0; i < 72; i++) {
    let a = (2 * pi * i) / 72;
    line(111 * cos(a), 111 * sin(a), 120 * cos(a), 120 * sin(a), "#466677a6", 1);
    if (i % 6 === 0) disc(115 * cos(a), 115 * sin(a), 3, cream);
  }
  disc(0, 0, 169, grad(0, 0, 169, ["#f7ffffad", "#ffffff33", "#ffffff00"]));
  end();
  site(629, 119);
  for (let i = 0; i < 12; i++) tree(11 * cos(i * 0.53), 11 * sin(i * 0.53), 5);
  disc(0, 0, 4, "#c0d55d");
  end();
};
