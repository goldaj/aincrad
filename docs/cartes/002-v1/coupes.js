// Plans intérieurs relatifs à la même origine métrique que la surface.
window.coupesPlateau = function (A) {
  "use strict";
  const { hypot, cos, sin, atan2, PI, min, max, round, abs, floor, ceil } = Math,
    t = 2 * PI;
  const interiors = A.interieurs,
    accent = "#f9d68e",
    ink = "#051d2b",
    aqua = "#7ef2d6",
    free = "#ffbf5d";
  const wood = "#654134";
  const sites = {
    "maison-haute": "galerie",
    crete: "couronne",
    disque: "couronne",
    portail: "couronne",
    eglise: "nef",
    fenetre: "chambre",
    tapis: "chambre",
    grotte: "grotte",
    courant: "grotte",
    issue: "grotte",
    jardin: "grotte",
    cabane: "grotte",
    tour: "tour-01",
    "seuil-tour": "tour-01",
    arene: "tour-20",
    vantaux: "tour-20",
    spirale: "tour-20",
    racines: "tour-20",
  };
  const sitesPlan = {
    galerie: "galerie",
    couronne: "couronne",
    portail: "nef",
    fenetre: "chambre",
    jardin: "grotte",
    tour: "tour-01",
    sommet: "tour-20",
  };
  function trail(inside, id, name) {
    const points = inside.spine.map((a) => a.slice(0, 2));
    const d = "M" + points.map((p) => p.join(" ")).join("L");
    return {
      id,
      name,
      kind: "interieur",
      width: inside.width,
      points,
      d,
      way: inside.exits,
      link: inside.key,
    };
  }
  for (const q of [
    trail(interiors.grotte, "eau", "Le courant sous la mesa"),
    trail(interiors.galerie, "maison", "Le passage de la maison"),
    trail(interiors.couronne, "haut", "Le premier des sept ponts"),
  ]) {
    if (!A.pistes.some((v) => v.id === q.id)) A.pistes.push(q);
  }
  const seedOf = (q) => (q.level || Object.keys(interiors).indexOf(q.key) + 23) * 31243 + 726988;
  function randMaker(seed) {
    return (a = 0, b = 1) =>
      a + (b - a) * (((seed = Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
  }
  function path(line, shut = false) {
    let p = new Path2D();
    for (let [n, v] of line.entries())
      if (n) p.lineTo(v[0], v[1]);
      else p.moveTo(v[0], v[1]);
    if (shut) p.closePath();
    return p;
  }
  function circle(x, y, r) {
    let p = new Path2D();
    p.arc(x, y, r, 0, t);
    return p;
  }
  function rect(x, y, a, b, r = 0) {
    let s = new Path2D();
    s.roundRect(x - a / 2, y - b / 2, a, b, r);
    return s;
  }
  function rock(x, y, a, b, r, n = 13) {
    return path(
      Array.from({ length: n }, (_, i) => [
        x + a * 0.5 * cos((t * i) / n) * r(0.74, 1),
        y + b * 0.5 * sin((t * i) / n) * r(0.74, 1),
      ]),
      true,
    );
  }
  const bars = (x, y, n, xz, yz, f) => {
    for (let i = 0; i < n; i++) f(x + i * xz, y + i * yz, i);
  };
  const colors = {
    karst: ["#173c46", "#356466", "#879477", "#cce6b6", "#c8eed2"],
    ruin: ["#384544", "#66705f", "#aa926c", "#eed9a3", "#96f0d7"],
    crown: ["#1b2435", "#29384e", "#51697b", "#90b3c2", "#83e4f0"],
    tower: ["#2d3747", "#45546a", "#725e51", "#bdab88", "#88d1d0"],
    hall: ["#322a50", "#454467", "#835e58", "#e5bb79", "#b4a1f7"],
  };
  let cached = null;
  function prepare(q) {
    const rand = randMaker(seedOf(q)),
      rug = q.kind === "karst",
      [u, v, z] = q.fit;
    const cols = colors[q.kind],
      size = q.level ? 264 : 11050 / z,
      side = q.level ? 3210 : 2990;
    const dpi = side / size,
      left = u - size / 2,
      top = v - size / 2;
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = side;
    const g = canvas.getContext("2d");
    g.setTransform(dpi, 0, 0, dpi, -left * dpi, -top * dpi);
    g.lineCap = "round";
    g.lineJoin = "round";
    const fill = (p, c) => {
        g.fillStyle = c;
        g.fill(p);
      },
      line = (p, c, w) => {
        g.lineWidth = w;
        g.strokeStyle = c;
        g.stroke(p);
      };
    const patch = (p, c, s, w) => {
      fill(p, c);
      if (s) line(p, s, w);
    };
    const glow = (x, y, r, c) => {
      let grad = g.createRadialGradient(x, y, 0, x, y, r);
      grad.addColorStop(0, c);
      grad.addColorStop(1, c.slice(0, 7) + "00");
      fill(circle(x, y, r), grad);
    };
    const rot = (x, y, a, f) => {
      g.save();
      g.translate(x, y);
      g.rotate(a);
      f();
      g.restore();
    };
    const ellipse = (x, y, w, h, ang, c) => {
      g.beginPath();
      g.ellipse(x, y, w, h, ang, 0, t);
      g.fillStyle = c;
      g.fill();
    };
    const light = (x, y, c) => {
      glow(x, y, 5.5, c + "6f");
      glow(x, y, 1.9, c + "e3");
      patch(circle(x, y, 0.49), "#fff4d2", c, 0.2);
    };
    const pillar = (x, y, s = 1, c = cols[3]) => {
      fill(circle(x + s * 0.5, y + s * 0.68), s > 1 ? "#050d23bf" : "#001629a8");
      patch(rect(x, y, s * 2.35, s * 2.35, 0.2), cols[0], c, 0.16);
      patch(circle(x, y, s), cols[1], c, 0.17);
      fill(circle(x - s * 0.22, y - s * 0.29, s * 0.72), cols[2]);
      fill(circle(x - s * 0.22, y - s * 0.29, s * 0.52), c);
    };
    const glyph = (x, y, r, c = accent, n = 6) => {
      line(circle(x, y, r), c, 0.13);
      line(circle(x, y, r * 0.89), c, 0.08);
      for (let i = 0; i < n; i++)
        rot(x, y, (t * i) / n, () => {
          line(
            path(
              [
                [0, 0],
                [r * 0.24, -r * 0.45],
                [0, -r * 0.84],
                [-r * 0.24, -r * 0.45],
              ],
              true,
            ),
            c,
            0.095,
          );
        });
      fill(circle(x, y, r * 0.1), c);
    };
    const spiral = (x, y, up, r = 4.5) => {
      patch(circle(x, y, r), deepBlue, cols[3], 0.48);
      for (let j = 0; j < 20; j++) {
        let a = (j * t) / 20;
        g.beginPath();
        g.arc(x, y, r - 0.29, a, a + t / 20);
        g.lineTo(x, y);
        g.closePath();
        g.fillStyle = "rgba(255,235,194," + (up ? 0.24 + j * 0.032 : 0.9 - j * 0.035) + ")";
        g.fill();
        g.lineWidth = 0.11;
        g.strokeStyle = "#1f2c3b";
        g.stroke();
      }
      patch(circle(x, y, 0.87), cols[0], accent, 0.16);
      light(x, y, up ? "#ffc46d" : "#83d8f6");
    };
    const deepBlue = "#0c2438";
    if (q.level) {
      // Mur du cylindre et couronne de service autour des niveaux.
      patch(circle(u, v, 124.5), "#0a1c30f7", "#d7cdab", 1);
      line(circle(u, v, 122.2), "#344460", 2.4);
      line(circle(u, v, 120.5), "#ad8b6080", 0.41);
      for (let i = 0; i < 80; i++)
        rot(u, v, (t * i) / 80, () => {
          const n = i % 5 === 0;
          patch(rect(0, -122, n ? 3 : 1.55, n ? 4 : 2.6, 0.24), n ? cols[3] : cols[1], cols[0], 0.25);
        });
      for (let i = 0; i < 5; i++) line(circle(u, v, 21 + i * 30), cols[1] + "55", 0.18);
    }
    // Plan irrégulier d'un seul tenant. Les bords de chaque branche utilisent la même orientation.
    const ground = new Path2D(),
      walls = [],
      route = path(q.spine);
    const branch = (pts, w) => {
      for (let i = 1; i < pts.length; i++) {
        let [x, y] = pts[i - 1],
          [u, v] = pts[i],
          dx = u - x,
          dy = v - y,
          l = hypot(dx, dy),
          count = rug ? max(3, round(l / 3.5)) : 1;
        if (!l) continue;
        let a = [],
          b = [];
        for (let k = 0; k <= count; k++) {
          let t = k / count,
            h = (w / 2) * (rug ? rand(0.75, 1.27) : 1),
            cx = x + t * dx,
            cy = y + t * dy;
          a.push([cx + (dy * h) / l, cy - (dx * h) / l]);
          b.push([cx - (dy * h) / l, cy + (dx * h) / l]);
        }
        let poly = path([...a, ...b.reverse()], true);
        ground.addPath(poly);
        walls.push(poly);
        for (let [j, f] of [
          [x, y],
          [u, v],
        ]) {
          const p = circle(j, f, w * 0.5);
          walls.push(p);
          ground.addPath(p);
        }
      }
    };
    branch(q.spine, q.width);
    for (const [i, b] of q.annexes.entries())
      branch(
        b,
        q.kind === "crown" ? (i === 0 ? 4 : q.width) : q.width * (rug ? 0.72 : q.level ? 0.94 : 0.65),
      );
    for (let [x, y, w, h, k] of q.pieces) {
      let p =
        rug && k !== "nef"
          ? rock(x, y, w, h, rand, 16)
          : k === "nef"
            ? rect(x, y, w, h, 3.8)
            : ["rot", "spirale", "up", "down", "disque"].includes(k)
              ? circle(x, y, w * 0.5)
              : rect(x, y, w, h, 0.32);
      ground.addPath(p);
      walls.push(p);
    }
    if (rug) {
      for (let piece of [q.spine, ...q.annexes])
        for (let [x, y] of piece) {
          for (let i = 0; i < 19; i++) {
            let px = x + rand(-12, 12),
              py = y + rand(-12, 12);
            patch(
              rock(px, py, rand(1, 7), rand(1, 7), rand, 6),
              rand() < 0.52 ? "#4b626655" : "#5e71684a",
              "#9faa834f",
              0.09,
            );
          }
        }
    }
    const strokeWall = (c, w) => {
      g.beginPath();
      for (let a of walls) line(a, c, w);
    };
    strokeWall("#050f1e", 3.65);
    strokeWall(cols[2], 2.42);
    strokeWall(cols[3], 1.26);
    strokeWall(cols[0], 0.72);
    fill(ground, cols[0]);
    g.save();
    g.clip(ground);
    // Dalles et éclats sous une lumière rasante.
    const grains = q.level ? 1.87 : 2.33;
    for (let y = top - grains; y < top + size; y += grains) {
      let shift = rug ? rand(-2, 1.2) : (round(y / grains) % 2) * grains * 0.5;
      for (let x = left + shift; x < left + size; x += grains * 1.52) {
        const c = rand();
        if (rug)
          patch(
            rock(x, y, grains * 1.75, grains * 1.21, rand, 6),
            c > 0.5 ? cols[1] : cols[2] + "78",
            "#02182450",
            0.12,
          );
        else {
          let p = rect(x, y, grains * 1.49, grains * 0.96, 0.11);
          fill(p, c < 0.16 ? cols[0] : c < 0.95 ? cols[1] : cols[2]);
          if (c < 0.48)
            line(
              path([
                [x - 1.19, y - 0.78],
                [x + 0.97, y - 0.78],
              ]),
              "#e1edee2c",
              0.09,
            );
        }
      }
    }
    if (q.kind === "crown") {
      // Les traits fins suivent l’axe des sept rayons. La masse des quartiers
      // reste sur le plan au sol, visible entre eux.
      for (const b of [q.spine, ...q.annexes.slice(1)]) {
        const [x, y] = b[0];
        line(path(b), "#ffda9d99", 0.27);
        glow(x, y, 3.8, "#ffe7a66e");
      }
      glyph(u, v, 4.4, cols[3], 7);
    }
    if (q.kind === "hall") {
      line(circle(u, v, 65.6), "#e5b574", 1.3);
      line(circle(u, v, 60.9), "#e5b574", 0.25);
      for (let j = 0; j < 42; j++) {
        const a = (t * j) / 42;
        if (Math.abs(Math.cos(a)) < 0.09 || (Math.cos(a) < -0.51 && Math.cos(a) > -0.7 && Math.sin(a) < 0))
          continue;
        pillar(u + cos(a) * 63.1, v + sin(a) * 63.1, 1.34);
      }
      for (let l of [-1, 1]) {
        const x = u - 39.6 + l * 3.1,
          y = v - 52.8 - l * 2.35;
        pillar(x, y, 1, "#e48654");
        light(x, y, "#ffa76a");
      }
      for (let i = 0; i < 72; i++) {
        const a = (i * PI) / 36;
        line(
          path([
            [u + 113 * cos(a), v + 113 * sin(a)],
            [u + 119 * cos(a), v + 119 * sin(a)],
          ]),
          "#ffefbca9",
          0.31,
        );
      }
    }
    if (q.key === "chambre") {
      patch(circle(172.5, 3956.6, 1.05), "#be8654", "#f6db9b", 0.14);
      for (const x of [170.35, 171.75]) patch(rect(x, 3954, 0.68, 0.67, 0.06), "#8c573f", "#fcddac", 0.12);
      line(
        path([
          [169.8, 3952.7],
          [172.1, 3952.7],
        ]),
        "#b2ffe3",
        0.29,
      );
    }
    if (q.key === "galerie") {
      for (const x of [-1050.5, -1049.5])
        line(
          path([
            [x, -4089.9],
            [x, -4088.1],
          ]),
          "#cd9c59",
          0.15,
        );
      for (let j = 0; j < 6; j++)
        line(
          path([
            [-1050.55, -4089.8 + j * 0.31],
            [-1049.45, -4089.8 + j * 0.31],
          ]),
          "#fbd287",
          0.1,
        );
    }
    for (let [x, y, w, h, k] of q.pieces) {
      if (k === "poche") {
        patch(rock(x, y, w * 0.55, h * 0.45, rand), "#135064", aqua, 0.21);
        glow(x, y, 7, "#42dbcb68");
      } else if (k === "rot" || k === "atrium" || k === "vest") glyph(x, y, min(w, h) * 0.38, cols[3], 8);
      else if (k === "halle") {
        for (let i of [-1, 1])
          for (let j of [-1, 1]) pillar(x + i * (w / 2 - 2.1), y + j * (h / 2 - 2.1), 0.92);
        glyph(x, y, 2.4, cols[3], 4);
      } else if (k === "repos") {
        patch(rect(x, y, w - 1, h - 1, 1), "#cddcde16", cols[4], 0.17);
        for (let k of [-1, 1]) {
          fill(rect(x + 5.25 * k, y, 1.8, 7.6, 0.46), "#a6bdc2");
          light(x + 5.25 * k, y - 3.6, "#89e5df");
        }
        glyph(x, y, 3.15, cols[4], 5);
      } else if (k === "up" || k === "down" || k === "spirale")
        spiral(x, y, k !== "down", k === "spirale" ? 4.25 : 5.68);
    }

    if (rug) {
      line(path(q.spine), "#228eaf", 3.9);
      line(path(q.spine), "#7cdccc", 1.3);
      for (const [x, y] of q.spine) {
        for (let i = 0; i < 7; i++) {
          let a = x + rand(-1.22, 1.22),
            b = y + rand(-1.22, 1.22);
          line(
            path([
              [a, b],
              [a + 0.15, b + 0.6],
            ]),
            "#deffff8c",
            0.15,
          );
        }
      }
    }
    for (let [i, j, n] of q.stairs) {
      const [x, y] = q.spine[i],
        [u, v] = q.spine[j],
        l = hypot(x - u, y - v),
        w = q.kind === "hall" ? 9 : q.width * 0.89;
      rot(x, y, atan2(v - y, u - x), () => {
        patch(rect(l * 0.5, 0, l, w), cols[2], cols[3], 0.24);
        for (let f = 0; f < n; f++) {
          let dx = (l * f) / n;
          line(
            path([
              [dx, -w * 0.5],
              [dx, w * 0.5],
            ]),
            deepBlue,
            0.108,
          );
          line(
            path([
              [dx + 0.1, -w * 0.5],
              [dx + 0.1, w * 0.5],
            ]),
            "#fff5d79c",
            0.067,
          );
        }
      });
    }
    for (let [x, y] of [q.spine[0], q.spine.at(-1)]) glow(x, y, 12, rug ? "#ffe9bda4" : "#e6bf855f");
    g.restore();
    cached = { key: q.key, canvas, left, top, size, ground, route };
    return cached;
  }

  let labels = [];
  function paint(q, g, S, show) {
    const m = cached?.key === q.key ? cached : prepare(q);
    g.save();
    g.drawImage(m.canvas, m.left, m.top, m.size, m.size);
    if (show) {
      g.save();
      g.lineWidth = 4.25 / S;
      g.strokeStyle = "#051623bf";
      g.lineJoin = "round";
      g.stroke(m.route);
      g.setLineDash([6.5 / S, 4 / S]);
      g.lineWidth = 2.2 / S;
      g.strokeStyle = "#ffe2a1";
      g.stroke(m.route);
      g.restore();
    }
    g.restore();
  }
  function marks(q, g, S, screen, w, h, sel, names) {
    labels = [];
    if (!names) return;
    let mobile = w < 675,
      allocated = [];
    let a = q.stations
      .map((station, i) => ({ station, i, active: sel === i }))
      .sort((a, b) => +b.active - +a.active);
    let visible = a
      .map(({ station, i, active }) => {
        let [x, y] = screen(...station.point);
        return { x, y, i, station, active };
      })
      .filter((t) => t.x > 6 && t.x < w - 6 && t.y > 4 && t.y < h - 6);
    g.save();
    g.textAlign = "left";
    g.textBaseline = "middle";
    for (let { x, y, i, active, station } of visible) {
      const col = active ? accent : station.genre === "o" ? aqua : free;
      if (labels.some((b) => hypot(b.x - x, b.y - y) < (mobile ? 21 : 24))) continue;
      let title = station.name;
      g.font = mobile ? '600 11px "Segoe UI", Arial' : '600 13px "Segoe UI", Arial';
      let width = ceil(g.measureText(title).width) + 19,
        height = mobile ? 22 : 26;
      function hit(u, v) {
        return (
          (u < 70 && v < h * 0.51 + 166 && v + height > h * 0.5 - 162) ||
          u < 4 ||
          u + width > w - 4 ||
          v < 53 ||
          v + height > h - 46 ||
          visible.some(
            (b) => b.x >= u - 10 && b.x <= u + width + 10 && b.y >= v - 10 && b.y <= v + height + 10,
          ) ||
          allocated.some(
            (b) =>
              u < b.u + b.width + 5 && u + width + 5 > b.u && v < b.v + height + 4 && v + height + 4 > b.v,
          )
        );
      }
      let label;
      for (let [left, top] of [
        [x + 16, y - height / 2],
        [x - width - 16, y - height / 2],
        [x - width / 2, y - height - 15],
        [x - width / 2, y + 15],
        [x + 13, y - height - 14],
        [x - width - 13, y - height - 14],
        [x + 13, y + 14],
        [x - width - 13, y + 14],
      ]) {
        let u = round(left),
          v = round(top);
        if (hit(u, v)) continue;
        label = { u, v, width, height };
        allocated.push(label);
        g.beginPath();
        g.moveTo(x, y);
        g.lineTo(min(u + width - 4, max(u + 4, x)), min(v + height - 4, max(v + 4, y)));
        g.lineWidth = 1.5;
        g.strokeStyle = col;
        g.stroke();
        g.beginPath();
        g.roundRect(u, v, width, height, 4);
        g.fillStyle = active ? accent : "#0e273af2";
        g.fill();
        g.lineWidth = 0.85;
        g.strokeStyle = col;
        g.stroke();
        g.fillStyle = active ? ink : "#fef6dc";
        g.fillText(title, u + 9, v + height / 2 + 0.5);
        break;
      }
      labels.push({ i, x, y, label });
      g.fillStyle = active ? accent : ink;
      g.strokeStyle = col;
      g.lineWidth = 1.5;
      const marker = circle(x, y, mobile ? 9 : 10.4);
      g.fill(marker);
      g.stroke(marker);
      g.fillStyle = active ? ink : col;
      g.font = '600 11px "Segoe UI", Arial';
      g.textAlign = "center";
      g.fillText(i + 1, x, y + 0.6);
      g.textAlign = "left";
    }
    g.restore();
  }
  function hit(x, y) {
    return labels.find(
      ({ x: u, y: v, label: d }) =>
        hypot(x - u, y - v) <= 14 || (d && x >= d.u && x <= d.u + d.width && y >= d.v && y <= d.v + d.height),
    )?.i;
  }
  function nearestStation(q, x, y, S) {
    let nearest = null,
      r = 16 / S;
    for (let [
      i,
      {
        point: [a, b],
      },
    ] of q.stations.entries()) {
      let d = hypot(a - x, b - y);
      if (d < r) {
        nearest = i;
        r = d;
      }
    }
    return nearest;
  }
  return { paint, marks, hit, sites, sitesPlan, nearestStation, interiors };
};
