// Modèle numérique du terrain proposé. La géométrie de la surface verticale et celle
// d'un passage intérieur ne se déduisent pas l'une de l'autre.
(function (global) {
  "use strict";
  const { n: N, pas: step, rayon: R, zero, minimum, maximum, valeurs } = global.MNT;
  const { floor, round, abs, hypot, min, max } = Math;
  const total = N * N;
  function unpack() {
    const data = atob(valeurs),
      out = new Uint16Array(total);
    let i = 0,
      k = 0,
      v = 0;
    function read() {
      let n = 0,
        s = 0,
        b;
      do {
        b = data.charCodeAt(i++);
        n |= (b & 127) << s;
        s += 7;
      } while (b >= 128);
      return n;
    }
    while (i < data.length) {
      let code = read();
      if (!code) {
        let r = read();
        out.fill(v, k, k + r);
        k += r;
      } else {
        v += code & 1 ? -((code + 1) >>> 1) : code >>> 1;
        out[k++] = v;
      }
    }
    if (k !== total) throw Error("Grille de relief incomplète.");
    return out;
  }
  const data = unpack();
  const level = (h) => (h - zero) / 100;
  function alt(x, y) {
    if (x * x + y * y > R * R + 0.001) return NaN;
    const a = (x + R) / step,
      b = (y + R) / step,
      i = min(N - 2, floor(a)),
      j = min(N - 2, floor(b)),
      q = i + j * N;
    let u = a - i,
      v = b - j;
    const d = [data[q], data[q + 1], data[q + N], data[q + 1 + N]],
      f = [(1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v];
    let z = 0,
      w = 0;
    for (let p = 0; p < 4; p++)
      if (d[p]) {
        z += d[p] * f[p];
        w += f[p];
      }
    return w ? level(z / w) : NaN;
  }
  const stops = [
    [-8, "#315081"],
    [-4, "#3885ad"],
    [0, "#52b9ad"],
    [6, "#7fc893"],
    [12, "#bed083"],
    [18, "#e3ce89"],
    [24, "#cb9a66"],
    [31, "#af7452"],
    [38, "#a68884"],
    [46, "#fff9ec"],
  ];
  const rgb = (s) =>
    s
      .slice(1)
      .match(/../g)
      .map((k) => parseInt(k, 16));
  const palette = Array.from({ length: 561 }, (_, i) => {
    const h = i / 10 - 8,
      id = stops.findIndex((v) => v[0] >= h);
    if (id <= 0) return rgb(stops[id === 0 ? 0 : stops.length - 1][1]);
    const [a, c] = stops[id - 1],
      [b, d] = stops[id],
      f = (h - a) / (b - a),
      hi = rgb(d);
    return rgb(c).map((lo, i) => round((1 - f) * lo + f * hi[i]));
  });
  const color = (z) => palette[min(560, max(0, round(z * 10) + 80))];
  const num = (d, n = 1) => Number(d).toLocaleString("fr-FR", { maximumFractionDigits: n });
  const height = (z) => num(z) + " m";
  const conf = (s) =>
    `<div class="ramp" aria-label="Altitudes de moins huit à quarante-six mètres"><i style="background:linear-gradient(to right,${stops.map(([k, a]) => a + " " + numEng(((k + 8) / 54) * 100) + "%").join(",")})"></i><div>${[-8, 0, 10, 20, 30, 40, 46].map((k, i) => `<b style="left:${numEng(((k + 8) / 54) * 100)}%">${k}</b>`).join("")}</div></div>`;
  const numEng = (t) => t.toFixed(2);
  let texture,
    cells = [];
  function build() {
    texture = document.createElement("canvas");
    texture.width = texture.height = N;
    const ctx = texture.getContext("2d"),
      img = ctx.createImageData(N, N);
    const light = [-0.55, -0.52, 0.68];
    for (let k = 0; k < total; k++) {
      const h = data[k];
      if (!h) continue;
      const a = ((data[k + 1] || h) - (data[k - 1] || h)) * 0.006;
      const b = ((data[k + N] || h) - (data[k - N] || h)) * 0.006;
      const shade = (-a * light[0] - b * light[1] + light[2]) / hypot(a, b, 1);
      let f = 0.51 + 0.74 * shade,
        c = color(level(h));
      for (let d = 0; d < 3; d++) img.data[4 * k + d] = c[d] * f;
      img.data[4 * k + 3] = 255;
    }
    ctx.putImageData(img, 0, 0);
    // Courbes interpolées sur chaque maille. Les quatre côtés d'une selle
    // sont départagés par la hauteur centrale. L'extérieur est exclu.
    const side = 64;
    for (let j = 0; j < N - 1; j += side)
      for (let i = 0; i < N - 1; i += side) {
        const p = [new Path2D(), new Path2D(), new Path2D()];
        let count = 0;
        for (let y = j; y < min(N - 1, j + side); y++)
          for (let x = i; x < min(N - 1, i + side); x++) {
            let k = y * N + x,
              a = data[k],
              b = data[k + 1],
              c = data[k + N + 1],
              d = data[k + N];
            if (!a || !b || !c || !d) continue;
            const bottom = floor(min(a, b, c, d) / 200) + 1,
              top = floor(max(a, b, c, d) / 200);
            if (bottom > top) continue;
            let x0 = x * step - R,
              y0 = y * step - R;
            for (let h = bottom; h <= top; h++) {
              const l = h * 200,
                z = (l - zero) / 100;
              const path = p[z % 10 === 0 ? 0 : z % 4 === 0 ? 1 : 2];
              const pts = [];
              if (a < l !== b < l) pts.push([x0 + (step * (l - a)) / (b - a), y0]);
              if (b < l !== c < l) pts.push([x0 + step, y0 + (step * (l - b)) / (c - b)]);
              if (c < l !== d < l) pts.push([x0 + (step * (l - d)) / (c - d), y0 + step]);
              if (d < l !== a < l) pts.push([x0, y0 + (step * (l - a)) / (d - a)]);
              if (pts.length === 4 && a + b + c + d < 4 * l !== a < l) pts.push(pts.shift());
              for (let q = 0; q < pts.length; q += 2) {
                path.moveTo(...pts[q]);
                path.lineTo(...pts[q + 1]);
                count++;
              }
            }
          }
        if (count)
          cells.push({ p, x: (i + side / 2) * step - R, y: (j + side / 2) * step - R, r: side * step * 0.52 });
      }
  }
  function draw(g, S, view, s) {
    if (!texture) build();
    g.save();
    g.globalAlpha = s.level;
    g.imageSmoothingEnabled = true;
    g.drawImage(texture, -R - step * 0.5, -R - step * 0.5, N * step, N * step);
    if (s.curves) {
      const n = S < 0.11 ? 1 : S < 0.19 ? 2 : 3;
      for (let i = n - 1; i >= 0; i--) {
        g.strokeStyle = i === 0 ? "#142e37" : "#1f3842";
        g.globalAlpha = i === 0 ? 0.73 : 0.37;
        g.lineWidth = (i === 0 ? 1.14 : 0.81) / S;
        for (let h of cells) if (view(h.x, h.y, h.r)) g.stroke(h.p[i]);
      }
    }
    g.restore();
  }
  const legend = () => `${conf()}<p>Altitude proposée en mètres</p>`;
  function panel(s, pt) {
    let z = alt(...pt);
    return `<p>Le zéro correspond à la prairie de l’ouest. Toutes les hauteurs du sol sont proposées. La tour rejoint la dalle supérieure à 100 m.</p>
 <div class="length"><strong>${height(z)}</strong><span>au point visé</span></div>
 ${conf()}
 <p class="note">Terrain de ${height(minimum)} à ${height(maximum)} · un point tous les ${step} m. Valeurs du sol hors bâti, tabliers, intérieurs et galeries. Les lacs indiquent le niveau proposé de leur surface.</p>
 <label class="control-check"><input id="curves" type="checkbox" ${s.curves ? "checked" : ""}>Courbes de niveau</label>
 <div class="note">Courbes fortes tous les 10 m. Le zoom fait apparaître les courbes secondaires, jusqu’à une tous les 2 m.</div>`;
  }
  const profiles = new WeakMap();
  function sections(route) {
    const items = [];
    let prior = null;
    for (let [j, shape] of route.courbes.entries()) {
      const levels = route.profiles?.[j];
      let m = 0,
        cursor = 1;
      function ground(pt, len) {
        let deck = route.ouvrage;
        if (deck && route.lines[j] === deck.ligne && len >= deck.de && len <= deck.a) return deck.z;
        if (!levels) return alt(pt.x, pt.y);
        for (; cursor < levels.length; cursor++) {
          let [x, y, a] = levels[cursor - 1],
            [u, v, b] = levels[cursor],
            dist = hypot(u - x, v - y);
          if (m + dist >= len) return a + (b - a) * max(0, (len - m) / dist);
          m += dist;
        }
        return levels.at(-1)[2];
      }
      let n = shape.getTotalLength(),
        count = Math.ceil(n / 5),
        pt = shape.getPointAtLength(0);
      let gap = prior && hypot(pt.x - prior.x, pt.y - prior.y) > 1;
      if (!prior || gap) items.push({ length: 0, points: [] });
      let group = items.at(-1),
        start = group.length;
      if (!group.points.length) group.points.push([0, ground(pt, 0), pt.x, pt.y]);
      const sample = Array.from({ length: count }, (_, i) => (n * (i + 1)) / count);
      if (route.ouvrage && route.lines[j] === route.ouvrage.ligne)
        sample.push(route.ouvrage.de, route.ouvrage.a);
      if (levels) {
        let t = 0;
        for (let i = 1; i < levels.length - 1; i++) {
          t += hypot(levels[i][0] - levels[i - 1][0], levels[i][1] - levels[i - 1][1]);
          sample.push(t);
        }
      }
      let last = 0;
      for (let len of sample.sort((a, b) => a - b)) {
        if (len - last < 0.001 && len !== n) continue;
        last = len;
        let p = shape.getPointAtLength(len);
        group.points.push([start + len, ground(p, len), p.x, p.y]);
      }
      prior = shape.getPointAtLength(n);
      group.length += n;
    }
    return items;
  }
  function profile(route) {
    if (profiles.has(route)) return profiles.get(route);
    let items = sections(route),
      values = items.flatMap((t) => t.points.map((p) => p[1]));
    let low = min(...values),
      high = max(...values),
      dif = max(4, high - low);
    let x = 12,
      area = 276 - 16 * (items.length - 1),
      scale = area / route.long;
    const y = (h) => round(84 - ((h - low) * 53) / dif);
    let art = "",
      up = 0,
      from = 0;
    let bands = route.courbes
      .map((c, i) => {
        const a = from;
        from += c.getTotalLength() * scale;
        return route.profiles[i]
          ? '<rect x="' +
              (12 + a) +
              '" y="23" width="' +
              (from - a) +
              '" height="69" fill="#d5a856" opacity=".55"/>'
          : "";
      })
      .join("");
    if (route.ouvrage) {
      let { de, a } = route.ouvrage;
      bands +=
        '<rect x="' +
        (12 + de * scale) +
        '" y="23" width="' +
        (a - de) * scale +
        '" height="69" fill="#85bde6" opacity=".59"/>';
    }
    for (let [i, { length, points }] of items.entries()) {
      let line = "";
      for (let j = 0; j < points.length; j++) {
        const [l, h] = points[j],
          xx = (x + l * scale).toFixed(2);
        line += (j ? "L" : "M") + xx + " " + y(h);
        if (j) up += max(0, h - points[j - 1][1]);
      }
      const stop = x + length * scale;
      art += `<path d="${line}L${stop} 92H${x}Z" fill="#6fb8a4" opacity=".27"/><path d="${line}" fill="none" stroke="#156962" stroke-width="1.8" stroke-linejoin="round"/>`;
      for (let k of [0, points.length - 1])
        art += `<circle cx="${x + points[k][0] * scale}" cy="${y(points[k][1])}" r="2.8" fill="#f2bc6f" stroke="#16534f"/>`;
      if (i < items.length - 1)
        art += `<path d="M${stop + 6} 30l-4 60m12 -60l-4 60" fill="none" stroke="#a57a4c" stroke-dasharray="3 4" stroke-width="1.3"/>`;
      x = stop + 16;
    }
    const result = `<div class="curve">
 <div><b>Profil proposé</b><span>Montée cumulée ≈ ${height(up)}</span></div>
 <svg viewBox="0 0 300 105" role="img" aria-label="Profil du terrain, de ${height(low)} à ${height(high)}">
 <path d="M12 30H288M12 59H288M12 92H288" stroke="#ccd7cc" stroke-width="1" stroke-dasharray="2 4"/>
 <text x="12" y="16">Départ · ${height(values[0])}</text><text x="288" y="16" text-anchor="end">Fin · ${height(values.at(-1))}</text>${bands}${art}
 </svg><div><span>Mini ${height(low)}</span><span>Maxi ${height(high)}</span></div>
 ${route.inner ? '<p class="note">La bande dorée indique la section intérieure proposée.</p>' : route.ouvrage ? '<p class="note">La bande bleue suit le tablier du pont à 13,4 m. Le sol de la coupure passe plusieurs mètres en dessous.</p>' : ""}</div>`;
    profiles.set(route, result);
    return result;
  }
  function exporter(A, routes, only) {
    const traces = {},
      circuits = {};
    const round3 = (v) => +v.toFixed(3);
    for (let [key, r] of Object.entries(routes)) {
      if (!r.lines.length || (only && key !== only)) continue;
      circuits[key] = { nom: r.name, troncons: r.lines, proximite: r.steps, longueur_m: round3(r.long) };
      r.lines.forEach((nom, j) => {
        if (traces[nom]) return;
        const line = A.pistes.find((q) => q.id === nom);
        let ouvrage = r.ouvrage && r.ouvrage.ligne === nom ? r.ouvrage : null;
        const data = sections({ courbes: [r.courbes[j]], profiles: [r.profiles[j]], lines: [nom], ouvrage })[0];
        traces[nom] = {
          titre: line.name,
          type: line.kind,
          d: line.d,
          largeur_m: line.width,
          interieur: line.link || null,
          ouvrage,
          longueur_m: round3(data.length),
          points: data.points.map(([d, z, x, y]) => [d, x, y, z].map(round3)),
        };
      });
    }
    return {
      format: "aincrad.voies/1",
      etage: 1,
      edition: "001-v2",
      unite: "m",
      statut:
        "Tracés, sections, distances et altitudes de projet. Le type renseigne sur la provenance du motif.",
      abscisse: "Distance à plat depuis le départ de chaque tronçon. Pas de 5 m au maximum.",
      axes: ["distance_m", "est_m", "sud_m", "haut_m"],
      altitude:
        "Terrain interpolé, sauf sol des galeries et tablier du pont de Tolbana. Les autres petits ouvrages suivent le terrain.",
      circuits,
      troncons: traces,
    };
  }
  global.RELIEF = { alt, draw, legend, panel, profile, sections, exporter };
})(window);
