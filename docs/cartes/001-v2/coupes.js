// Plans intérieurs relatifs à la même origine métrique que la surface.
window.coupesPremierPlateau = function (A) {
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
    grotte: "grotte",
    chambre: "grotte",
    belvedere: "grotte",
    lisiere: "grotte",
    ruines: "ruines",
    "ruines-haut": "ruines",
    marches: "palais",
    souterrain: "palais",
    salle: "palais",
    palais: "palais",
    douve: "palais",
    tour: "tour-01",
    "seuil-tour": "tour-01",
    "salle-tour": "tour-20",
    spirale: "tour-20",
  };
  const sitesPlan = {
    grotte: "grotte",
    passages: "ruines",
    palais: "palais",
    galeries: "palais",
    tour: "tour-01",
    salle: "tour-20",
  };
  const west = interiors.grotte,
    east = interiors.ruines,
    palace = interiors.palais;
  // Conserver les deux seuils de chaque passage exactement à leurs positions de surface.
  function trail(inside, id, name) {
    const points = inside.spine.map((a) => a.slice(0, 2));
    const d = "M" + points.map((p) => p.join(" ")).join("L");
    return { id, name, kind: "interieur", width: inside.width, points, d, way: inside.exits, link: inside.key };
  }
  function assemble(A) {
    // Les douves. Le trait d’approche finit à la tête des marches, la coupe continue jusqu'à la salle.
    const approach = A.pistes.find((v) => v.id === "dessous");
    if (!approach.d.endsWith("0 2668")) {
      approach.points[approach.points.length - 1] = [0, 2668];
      approach.d = approach.d.replace(/L0 2692$/, "L0 2668");
    }
    for (let a of [
      trail(west, "roche", "Galeries calcaires"),
      trail(east, "colonnes", "Ruines traversantes"),
      trail(palace, "citerne", "Des marches à la salle protégée"),
    ]) {
      if (!A.pistes.some((z) => z.id === a.id)) A.pistes.push(a);
    }
  }
  assemble(A);
  const seedOf = (q) => (q.level || [west, east, palace].indexOf(q) + 23) * 31243 + 726988;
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
    black: ["#1b2435", "#29384e", "#51697b", "#90b3c2", "#83e4f0"],
    tower: ["#2d3747", "#45546a", "#725e51", "#bdab88", "#88d1d0"],
    hall: ["#322a50", "#454467", "#835e58", "#e5bb79", "#b4a1f7"],
  };
  let cached = null;
  function prepare(q) {
    const rand = randMaker(seedOf(q)),
      rug = q.kind === "karst",
      [u, v, z] = q.fit;
    const cols = colors[q.kind],
      size = q.level ? 314 : 11050 / z,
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
      patch(circle(u, v, 149.5), "#0a1c30f7", "#d7cdab", 1);
      line(circle(u, v, 147.2), "#344460", 2.4);
      line(circle(u, v, 145.5), "#ad8b6080", 0.41);
      for (let i = 0; i < 80; i++)
        rot(u, v, (t * i) / 80, () => {
          const n = i % 5 === 0;
          patch(rect(0, -147, n ? 3 : 1.55, n ? 4 : 2.6, 0.24), n ? cols[3] : cols[1], cols[0], 0.25);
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
    for (let b of q.annexes) branch(b, q.width * (rug ? 0.72 : q.level ? 0.94 : 0.65));
    for (let [x, y, w, h, k] of q.pieces) {
      let p =
        rug && k !== "nef"
          ? rock(x, y, w, h, rand, 16)
          : k === "nef"
            ? rect(x, y, w, h, 3.8)
            : ["rot", "spirale", "up", "down"].includes(k)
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
    if (q.kind === "black") {
      const p = path(q.spine.slice(1, 6));
      line(p, "#1b303a", 2.7);
      line(p, "#37657a", 1.8);
      for (let k = 0; k < 80; k++)
        line(
          path([
            [-36.5, 2692 + 0.69 * k],
            [-35.9 + rand(0, 0.5), 2692 + 0.69 * k],
          ]),
          "#b2d8e170",
          0.1,
        );
      for (let k = 0; k < 6; k++) {
        pillar(176.5, 2828 + 5 * k, 1.24);
        pillar(185.5, 2828 + 5 * k, 1.24);
      }
      for (let i of [123, 129]) {
        pillar(i, 2858, 0.72, "#e78167");
        light(i, 2858.3, "#ec937d");
      }
    }
    for (let [x, y, w, h, k] of q.pieces) {
      if (k === "nef") {
        glow(x, y - 16, 40, "#feffe29e");
        for (let s of [-1, 1])
          for (let i = 0; i < 19; i++) {
            let px = x + rand(4.05, 9.12) * s,
              py = y + rand(-16.5, 16.5),
              l = rand(0.64, 1.9);
            ellipse(px + l * 0.74, py + l * 2.1, l * 0.83, l * 3.2, -0.37, "#0c1826ae");
            patch(rock(px, py, l * 1.7, l * 2, rand, 7), cols[2], cols[3], 0.16);
            fill(rock(px - s * 0.3, py - 0.25, l * 1.24, l, rand, 6), i % 2 ? "#dce4cb" : "#b4c3a5");
          }
      } else if (k === "goutte") {
        patch(rock(x, y, w * 0.8, h * 0.81, rand), waterColor(), aqua, 0.18);
        glow(x, y, 5, "#79efed9e");
      } else if (k === "roche") {
        glow(x, y, 8, "#92d8d639");
      } else if (k === "pile") {
        let hor = w > h;
        for (let i = 0; i < 2; i++)
          for (let j = 0; j < floor(max(w, h) / 6); j++) {
            let off = 6 * j - max(w, h) / 2 + 4,
              k = (i - 0.5) * (min(w, h) - 4.5);
            pillar(x + (hor ? off : k), y + (hor ? k : off), 1.08);
          }
        if (w > 50)
          line(
            path([
              [x - w / 2, y + 2],
              [x + w / 2, y + 2],
            ]),
            "#564630",
            0.85,
          );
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
      else if (k === "cube") {
        patch(rect(x, y, 18, 18), "#d0dbd9", "#ffffff", 0.48);
        for (let i = -8; i <= 8; i += 2) {
          line(
            path([
              [x + i, y - 9],
              [x + i, y + 9],
            ]),
            "#aac1c7",
            0.085,
          );
          line(
            path([
              [x - 9, y + i],
              [x + 9, y + i],
            ]),
            "#aac1c7",
            0.085,
          );
        }
        glow(x, y, 12, "#fffcedef");
        glyph(x, y, 4.7, "#92a7ad", 8);
        fill(rect(x + 0.86, y + 1.12, 2.6, 2.6), "#54677994");
        patch(rect(x, y, 2.4, 2.4), "#17243a", "#526d77", 0.12);
        fill(rect(x - 0.47, y - 0.46, 1.1, 1.09), "#32445b");
      } else if (k === "trone") {
        patch(rect(x, y, w, h), "#282749", "#c1acad", 0.25);
        for (let i = -46; i <= 46; i += 3)
          line(
            path([
              [x - 10, y + i],
              [x + 10, y + i],
            ]),
            "#615983",
            0.13,
          );
        for (let j of [-1, 1]) {
          for (let i = 0; i < 10; i++) {
            const a = x + j * 7.2,
              b = y + 45 - 7.6 * i;
            pillar(a, b, 1.14, "#debc94");
            if (i % 2 === 0) light(a + j * 1.63, b, "#efa64b");
          }
          line(
            path([
              [x + j * 5.15, y - 30],
              [x + j * 5.15, y + 50],
            ]),
            "#e0c58f",
            0.2,
          );
          for (let i = 0; i < 10; i++) {
            let v = y + 50 - i * 8;
            line(
              path([
                [x + j * 4, v],
                [x + j * 2, v - 4],
                [x + j * 4, v - 8],
              ]),
              "#a8b8ec",
              0.22,
            );
          }
          pillar(x + j * 4, y + 49, 1.05);
          light(x + j * 4, y + 48.9, "#ffb25d");
        }
        for (let i = 0; i < 5; i++) glyph(x, y + 42 - i * 16, 2.8, "#8889c8", 6);
        patch(rect(x, y - 42.5, 19, 15), "#484060", "#f6cd9a", 0.19);
        patch(rect(x, y - 41.8, 3.3, 3.2), wood, accent, 0.37);
        fill(rect(x, y - 42.9, 3.2, 1.2), accent);
        line(
          path([
            [x - 1.5, y - 50],
            [x + 1.5, y - 50],
          ]),
          "#ffe3bd",
          0.46,
        );
      }
    }
    function waterColor() {
      return "#1b7189";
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
            (b) => u < b.u + b.width + 5 && u + width + 5 > b.u && v < b.v + height + 4 && v + height + 4 > b.v,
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
