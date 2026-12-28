// Carte plane en mètres. Les calques de lecture et les tuiles restent indépendants des fiches.
window.creerCarte = function (A, s, ui) {
  "use strict";
  const $ = (id) => document.getElementById(id),
    canvas = $("ground"),
    g = canvas.getContext("2d", { alpha: false });
  const { max, min, sin, cos, hypot, floor, round, abs, ceil, PI: p, log2 } = Math;
  const r = A.rayon,
    off = A.emprise / 2,
    ids = new Set(A.details),
    L = Object.fromEntries(A.lieux.map((x) => [x.id, x]));
  const origin = { o: "#65f0cd", f: "#dbb0ff", x: "#ffbf63" },
    navy = "#102c3c",
    warm = "#fff1cf";
  const sites = A.lieux.filter((x) => x.id !== "plateau");
  const extras = new Set(A.complements);
  const order = [
    "urbus",
    "taran",
    "marome",
    "tour",
    "seuil",
    "jardin",
    "passage",
    "pont",
    "foret",
    "savane",
    "defile",
    "aride",
    "pature",
    "cuvette",
    "vallon",
    "verger",
    "filon",
    "mare",
    "oued",
    "sources",
    "porte-sud",
    "portail",
    "creux",
    "grotte",
    "lisiere",
    "place-t",
    "forge",
    "ecrin",
    "ocres",
    "cascade",
  ];
  const fonds = Object.keys(A.zones),
    shapes = {},
    overlays = [],
    broad = [];
  const prior = (o) => (order.includes(o.id) ? order.indexOf(o.id) : 40 + o.min);
  const regle = (l, a, b) => min(max(l, a), b);
  const cercle = (x, y, r) => {
    let c = new Path2D();
    c.arc(x, y, r, 0, 2 * p);
    return c;
  };
  const disque = cercle(0, 0, r),
    paths = Object.fromEntries(A.pistes.map((c) => [c.id, new Path2D(c.d)]));
  for (const [id, d] of Object.entries(A.zones)) {
    shapes[id] = new Path2D(d);
    broad.push(L[id]);
  }
  const rectangles = {
    marche: [-1013, -3905, 26, 50],
    eglise: [-967, -3957, 20, 14],
    cabane: [-1378, 4410, 10, 8],
    forge: [1171.5, -1844, 13, 10],
  };
  for (let a of sites) {
    if (shapes[a.id]) continue;
    if (rectangles[a.id]) {
      let z = new Path2D();
      z.rect(...rectangles[a.id]);
      shapes[a.id] = z;
    } else shapes[a.id] = cercle(a.x, a.y, a.r);
    overlays.push(a);
  }
  overlays.sort((a, b) => b.r - a.r);
  const vision = [...broad, ...overlays];
  const pointContext = document.createElement("canvas").getContext("2d");
  const enabled = (o) => o && s.layers[o.genre] && (!s.readOnly || !extras.has(o.id));
  function near(x, y) {
    if (hypot(x, y) > r) return null;
    for (let j = vision.length - 1; j >= 0; j--) {
      let a = vision[j];
      if (!enabled(a)) continue;
      if (!fonds.includes(a.id) && hypot(a.x - x, a.y - y) > a.r * 2.7) continue;
      if (pointContext.isPointInPath(shapes[a.id], x, y)) return a;
    }
    return L.plateau;
  }
  const world = { x: 0, y: 0, z: 1 };
  let W = 0,
    H = 0,
    dpr = 1,
    cx = 0,
    cy = 0,
    base = 1,
    S = 1,
    token = 0,
    gesture = 0,
    timeout = 0,
    anim = 0;
  const toScreen = (x, y) => [cx + (x - world.x) * S, cy + (y - world.y) * S];
  const toWorld = (a, b) => [world.x + (a - cx) / S, world.y + (b - cy) / S];
  const view = (x, y, b) => abs(x - world.x) < (W * 0.56) / S + b && abs(y - world.y) < (H * 0.61) / S + b;
  function resize() {
    let rect = canvas.getBoundingClientRect();
    W = rect.width;
    H = rect.height;
    if (W <= 0 || H <= 0) return;
    dpr = min(window.devicePixelRatio || 1, 2.4, Math.sqrt(10000000 / (W * H)));
    canvas.width = round(W * dpr);
    canvas.height = round(H * dpr);
    const mobile = W < 590,
      pad = mobile ? 27 : 44,
      top = H < 426 ? 33 : mobile ? 47 : 54;
    const bottom = H < 426 ? 34 : mobile ? 45 : 50;
    cx = W / 2 + (W < 660 ? 11 : 0);
    cy = (H + top - bottom) * 0.5;
    base = max(0.006, min((W - 2 * pad) / (2 * r + 90), (H - top - bottom) / (2 * r + 90)));
    S = base * world.z;
    paint();
  }
  const cache = new Map(),
    fixed = {};
  let ticket = 0,
    preload = new Set(),
    bad = false;
  function request(url) {
    const a = new Image();
    a.decoding = "async";
    a.onload = paint;
    a.onerror = () => {
      if (!bad) {
        ui.toast("Image indisponible · vérifiez les fichiers de la carte.");
        bad = true;
      }
    };
    a.src = ui.src(url);
    return a;
  }
  for (const key of ["vues/ciel.webp", "ensemble.webp"]) fixed[key] = request(key);
  function tileImg(key) {
    if (cache.has(key)) {
      let item = cache.get(key);
      item.tick = ticket;
      return item.pic;
    }
    const a = request(key);
    cache.set(key, { tick: ticket, pic: a });
    return a;
  }
  const ready = (pic) => pic && pic.complete && pic.naturalWidth;
  function mosaic(n) {
    const size = A.emprise / n,
      small = n === 40,
      [x0, y0] = toWorld(0, 0),
      [x1, y1] = toWorld(W, H);
    let lo = max(0, floor((x0 + off) / size)),
      hi = min(n - 1, floor((x1 + off) / size)),
      top = max(0, floor((y0 + off) / size)),
      bt = min(n - 1, floor((y1 + off) / size));
    if ((hi - lo + 1) * (bt - top + 1) > 30 && !small) return;
    for (let y = top; y <= bt; y++)
      for (let x = lo; x <= hi; x++) {
        let k = y * n + x;
        if (small && !ids.has(k)) continue;
        const left = x * size - off,
          up = y * size - off;
        if (hypot(left + size * 0.5, up + size * 0.5) > r + size * 0.77 + 64) continue;
        const name = (small ? "details/" : "tuiles/") + k + ".webp";
        const img = tileImg(name);
        if (!ready(img)) continue;
        // Aligner les bords sur le même pixel physique pour éviter un trait clair entre images.
        const [a, b] = toScreen(left, up),
          [c, d] = toScreen(left + size, up + size);
        const u = round(a * dpr),
          v = round(b * dpr);
        g.drawImage(img, u / dpr, v / dpr, (round(c * dpr) - u) / dpr, (round(d * dpr) - v) / dpr);
      }
  }
  function terrain() {
    const ciel = fixed["vues/ciel.webp"],
      base = fixed["ensemble.webp"];
    let [ax, ay] = toScreen(0, 0),
      [tx, ty] = toScreen(-off, -off),
      l = A.emprise * S;
    const paysage = s.layers.x;
    g.fillStyle = paysage ? "#68a9d8" : "#132f41";
    g.fillRect(0, 0, W, H);
    if (paysage && ready(ciel)) {
      let k = max(W / ciel.width, H / ciel.height) * 1.02;
      g.drawImage(
        ciel,
        (W - ciel.width * k) * 0.5,
        (H - ciel.height * k) * 0.52,
        ciel.width * k,
        ciel.height * k,
      );
    }
    if (paysage) {
      if (world.z <= 3.6) {
        g.save();
        g.shadowColor = "#0817286b";
        g.shadowBlur = 30;
        g.shadowOffsetY = 16;
        g.fillStyle = "#15394a";
        g.beginPath();
        g.arc(ax, ay, S * (r - 10), 0, 2 * p);
        g.fill();
        g.restore();
      }
      if (ready(base)) g.drawImage(base, tx, ty, l, l);
      if (S * dpr > 0.39) mosaic(10);
      if (S * dpr > (window.COMPACT ? 1.06 : 1.82)) mosaic(40);
      toGround();
      APPORTS.dessiner(g, { fans: s.layers.f, art: true, pistes: A.pistes, inside: view, pixel: S * dpr });
      g.restore();
      if (s.sunset) {
        const shade = g.createLinearGradient(0, H * 0.66, W, H * 0.26);
        shade.addColorStop(0, "#ffb26175");
        shade.addColorStop(0.54, "#ec784b37");
        shade.addColorStop(1, "#53347369");
        g.globalCompositeOperation = "multiply";
        g.fillStyle = shade;
        g.fillRect(0, 0, W, H);
        g.globalCompositeOperation = "soft-light";
        g.fillStyle = "#ffae84a3";
        g.fillRect(0, 0, W, H);
        g.globalCompositeOperation = "screen";
        const sun = g.createRadialGradient(0, H * 0.58, 17, 0, H * 0.58, W * 0.87);
        sun.addColorStop(0, "#ffaf33a1");
        sun.addColorStop(1, "#ff784800");
        g.fillStyle = sun;
        g.fillRect(0, 0, W, H);
        g.globalCompositeOperation = "source-over";
      }
    } else {
      toGround();
      g.fillStyle = "#20465a";
      g.fill(disque);
      g.clip(disque);
      grid(false);
      g.lineWidth = 1.6 / S;
      g.strokeStyle = "#daedd96e";
      g.stroke(disque);
      g.restore();
    }
  }
  function toGround() {
    g.save();
    g.translate(cx, cy);
    g.scale(S, S);
    g.translate(-world.x, -world.y);
  }
  function ink(c, d, w, dash = []) {
    g.strokeStyle = c;
    g.lineWidth = w / S;
    g.setLineDash(dash.map((a) => a / S));
    g.stroke(d);
    g.setLineDash([]);
  }
  function grid(bold) {
    const delta = nice(102 / S);
    const d = new Path2D();
    for (let x = -floor(r / delta) * delta; x <= r; x += delta) {
      d.moveTo(x, -r);
      d.lineTo(x, r);
      d.moveTo(-r, x);
      d.lineTo(r, x);
    }
    ink(bold ? "#f5fffed1" : "#a9d2d531", d, 0.65);
    ink("#ceece580", new Path2D("M0 -" + r + "V" + r + "M-" + r + " 0H" + r), 0.95, [5, 6]);
  }
  const spectrum = ["#da685e", "#f3a55e", "#f6d873", "#58c5b1", "#528cdb"];
  const heat = (a) => spectrum[min(4, floor(a / 20))];
  function confidence() {
    // Composer les zones en aplats opaques et appliquer l'opacité une seule fois.
    const cvs = confidence.c || (confidence.c = document.createElement("canvas"));
    if (cvs.width !== canvas.width || cvs.height !== canvas.height) {
      cvs.width = canvas.width;
      cvs.height = canvas.height;
    }
    const h = cvs.getContext("2d");
    h.resetTransform();
    h.clearRect(0, 0, cvs.width, cvs.height);
    h.save();
    h.scale(dpr, dpr);
    h.translate(cx, cy);
    h.scale(S, S);
    h.translate(-world.x, -world.y);
    h.clip(disque);
    h.fillStyle = heat(L.plateau.notes[s.score]);
    h.fill(disque);
    for (let a of vision) {
      if (!enabled(a) || (!fonds.includes(a.id) && !view(a.x, a.y, 2 * a.r))) continue;
      let shape = shapes[a.id];
      h.fillStyle = heat(a.notes[s.score]);
      h.fill(shape);
      if (a.r * S > 6) {
        h.lineWidth = 0.85 / S;
        h.strokeStyle = "#122e4b85";
        h.stroke(shape);
      }
    }
    h.restore();
    g.globalAlpha = s.opacity;
    g.drawImage(cvs, 0, 0, W, H);
    g.globalAlpha = 1;
  }
  function drawRoutes() {
    const off = s.route === "all",
      active = ui.routes[s.route];
    const group = off ? ["accueil", "centre", "est", "tour", "ouest", "levant"] : [s.route];
    for (let k of group) {
      const route = ui.routes[k];
      for (let nom of route.lines) {
        let q = A.pistes.find((v) => v.id === nom);
        if (!q || (q.kind === "fans" && !s.layers.f) || (q.kind === "projet" && !s.layers.x)) continue;
        const buried = q.kind === "interieur",
          libre = q.kind === "projet" || buried,
          trait = buried ? [2, 5] : libre ? [7, 6] : [],
          c = buried ? "#fff5b4" : route.color;
        ink("#122c3b9e", paths[nom], 6.1, trait);
        ink(c, paths[nom], 3.7, trait);
        if (!libre) ink("#ffffff9c", paths[nom], 0.6);
        for (let [x, y] of [q.points[0], q.points.at(-1)]) {
          g.beginPath();
          g.arc(x, y, 3.8 / S, 0, p * 2);
          g.fillStyle = c;
          g.fill();
          g.lineWidth = 1.6 / S;
          g.strokeStyle = "#102939";
          g.stroke();
        }
      }
    }
  }
  function modeOverlay() {
    const height = s.mode === "height",
      isMap = s.mode === "map";
    if (s.mode === "conf") confidence();
    if (height && s.layers.x) {
      toGround();
      g.clip(disque);
      RELIEF.draw(g, S, view, s);
      g.restore();
    }
    if (s.mode === "route") {
      toGround();
      g.clip(disque);
      drawRoutes();
      g.restore();
    }
    if (s.layers.x && s.grid) {
      toGround();
      g.clip(disque);
      grid(true);
      g.restore();
    }
    if (!s.layers.x) relations();
    if (s.mode === "route" && s.highlight) {
      const a = L[s.highlight];
      const [x, y] = toScreen(a.x, a.y);
      g.beginPath();
      g.arc(x, y, 18, 0, p * 2);
      g.strokeStyle = "#ffdf77";
      g.lineWidth = 3;
      g.stroke();
    }
  }
  function relations() {
    // Le trait discontinu indique un ordre de passage ou de voisinage.
    toGround();
    g.clip(disque);
    const sequences = [
      ["seuil", "pied", "champ", "porte-sud", "portail"],
      ["urbus", "marome", "filon"],
      ["urbus", "porte-ouest", "savane", "vallon", "aride"],
      ["urbus", "ravin", "pont", "creux"],
      ["point-vue", "cuvette", "gorge", "defile", "lianes", "foret", "lisiere", "taran"],
      ["grotte", "issue", "jardin"],
      ["fenetre", "tapis"],
    ];
    for (let a of sequences) {
      if (a.some((k) => !enabled(L[k]))) continue;
      const d = new Path2D();
      a.forEach((v, i) => {
        const u = L[v];
        i ? d.lineTo(u.x, u.y) : d.moveTo(u.x, u.y);
      });
      ink("#82d1bead", d, 1.7, [5, 5]);
    }
    g.restore();
  }
  function compass() {
    let [u, v] = toScreen(0, 0),
      radius = r * S;
    if (world.z <= 1.09) {
      g.save();
      g.translate(u, v);
      for (let [b, w, c] of [
        [4, 0.78, "#fff6cff0"],
        [8, 0.72, "#e1f4f4aa"],
      ]) {
        g.beginPath();
        g.arc(0, 0, radius + b, 0, 2 * p);
        g.lineWidth = w;
        g.strokeStyle = c;
        g.stroke();
      }
      for (let i = 0; i < 120; i++) {
        g.rotate(p / 60);
        g.fillStyle = i % 5 ? "#fff5cee6" : "#fffad3";
        g.fillRect(-0.54, radius + 4, 1.08, i % 15 === 0 ? 10 : i % 5 === 0 ? 6 : 2.4);
      }
      g.restore();
    }
    g.save();
    let narrow = W < 465;
    g.translate(W - (narrow ? 29 : 48), narrow ? 31 : 60);
    g.scale(narrow ? 0.65 : 1, narrow ? 0.65 : 1);
    g.lineWidth = 1;
    g.strokeStyle = "#ffedbd";
    g.fillStyle = "#15394bce";
    g.beginPath();
    g.arc(0, 0, 21, 0, p * 2);
    g.fill();
    g.stroke();
    g.fillStyle = warm;
    g.font = "600 13px Georgia";
    g.textAlign = "center";
    g.shadowColor = "#142332";
    g.shadowBlur = 6;
    g.fillText("N", 0, -30);
    g.shadowBlur = 0;
    for (let i = 0; i < 4; i++) {
      g.rotate(p / 2);
      let z = i % 2 ? 18 : 26;
      g.beginPath();
      g.moveTo(-5, 0);
      g.lineTo(0, z);
      g.lineTo(4, 0);
      g.lineTo(0, 2);
      g.closePath();
      g.fillStyle = i === 1 ? "#ffcd76" : warm;
      g.fill();
      g.beginPath();
      g.moveTo(0, z);
      g.lineTo(4, 0);
      g.lineTo(0, 1);
      g.fillStyle = i === 1 ? "#b67039" : "#879fa1";
      g.fill();
    }
    g.beginPath();
    g.arc(0, 0, 3, 0, p * 2);
    g.fillStyle = navy;
    g.fill();
    g.stroke();
    g.restore();
  }
  const box = (x, y, w, h, rad = 4) => {
    g.beginPath();
    g.roundRect(x, y, w, h, rad);
  };
  const labels = [],
    pins = [];
  const touch = (x, y, w, h, o, pad = 3) =>
    x < o.x + o.w + pad && x + w + pad > o.x && y < o.y + o.h + pad && y + h + pad > o.y;
  function marker(x, y, kind, size, active, ring) {
    g.beginPath();
    if (kind === "x") {
      g.moveTo(x, y - size - 1);
      g.lineTo(x + size + 1, y + size * 0.87);
      g.lineTo(x - size - 1, y + size * 0.87);
      g.closePath();
    } else if (kind === "f") {
      g.moveTo(x, y - size - 1);
      g.lineTo(x + size + 1, y);
      g.lineTo(x, y + size + 1);
      g.lineTo(x - size - 1, y);
      g.closePath();
    } else g.arc(x, y, size, 0, p * 2);
    g.lineWidth = 3.5;
    g.strokeStyle = "#102536ed";
    g.stroke();
    g.lineWidth = 1.3;
    g.strokeStyle = active ? "#ffe5a7" : "#ffffff";
    g.stroke();
    g.fillStyle = origin[kind];
    g.fill();
    if (ring && kind === "o") {
      g.beginPath();
      g.arc(x, y, 2, 0, p * 2);
      g.fillStyle = navy;
      g.fill();
    }
  }
  function titles() {
    const focus = L[s.selected],
      mobile = W < 560,
      route = s.mode === "route" ? ui.routes[s.route] : null;
    const hot = new Set(route ? route.steps : []),
      extra = s.readOnly ? null : extras;
    if (s.mode === "route" && s.route === "all")
      for (let k of ["urbus", "taran", "marome", "grotte", "tour", "seuil", "cuvette"]) hot.add(k);
    const candidates = [];
    for (let a of sites) {
      if (!enabled(a)) continue;
      const [x, y] = toScreen(a.x, a.y);
      if (x < 0 || x > W || y < 0 || y > H) continue;
      let active = a === focus,
        important = hot.has(a.id),
        z = world.z;
      if (!active && !important && (a.min > z * 1.03 || z > a.z * 4.2)) continue;

      if (!s.names || (s.mode === "plot" && world.z >= 12)) continue;
      // Ne pas placer le nom d’un autre secteur sur un trajet éloigné.
      if (route?.lines.length && !active && !important && z < 4) continue;
      if (mobile && z < 1.6 && !active && !important && prior(a) > 12 && !["verger", "oued"].includes(a.id))
        continue;
      const strength = active
        ? -100
        : important
          ? -60
          : z >= 43 && ["portail", "fenetre", "tapis", "rocher", "arene", "marche"].includes(a.id)
            ? -43
            : 0;
      candidates.push({ a, x, y, active, important, rank: strength + prior(a) });
    }
    candidates.sort((m, n) => m.rank - n.rank);
    const avoid = [
      { x: 0, y: 0, w: mobile ? 254 : 302, h: mobile ? 48 : 64 },
      { x: W - (mobile ? 59 : 86), y: 0, w: 100, h: mobile ? 66 : 92 },
      { x: 0, y: H - 45, w: W, h: 50 },
      { x: 0, y: H * 0.5 - 180, w: mobile ? 44 : 62, h: 366 },
    ];
    if (s.mode !== "map" || s.measuring)
      avoid.push({
        x: W * 0.5 - min(210, W * 0.45),
        y: H - (mobile ? 90 : 126),
        w: min(420, W * 0.9),
        h: 90,
      });
    if ($("note").textContent)
      avoid.push(W < 760 ? { x: 2, y: 46, w: 235, h: 34 } : { x: W - 332, y: 10, w: 243, h: 47 });
    labels.length = 0;
    pins.length = 0;
    for (const { a, x, y, active, important, rank } of candidates) {
      const ring = rank < 8,
        serif = ring || active;
      let font = serif
        ? mobile
          ? "bold 13px Georgia"
          : "bold 15px Georgia"
        : mobile
          ? '600 11px "Segoe UI",sans-serif'
          : '600 12.5px "Segoe UI",sans-serif';
      g.font = font;
      const taille = active ? 6 : ring ? 5.4 : 4.15;
      if (
        !active &&
        (avoid.slice(0, 4).some((o) => touch(x - 3, y - 3, 6, 6, o, 0)) ||
          labels.some((o) => touch(x - 5, y - 5, 10, 10, o, 1)) ||
          pins.some((o) => hypot(o.x - x, o.y - y) < (ring ? 18 : 14)))
      )
        continue;
      let texte = a.titre;
      if (s.mode === "conf") texte += "  " + a.notes[s.score] + " %";
      if (s.mode === "height" && s.layers.x && world.z > 2.25)
        texte += "   " + ui.num(RELIEF.alt(a.x, a.y), 0) + " m";
      let w = ceil(g.measureText(texte).width) + (ring ? 21 : 17) + (extra?.has(a.id) ? 10 : 0),
        h = serif ? (mobile ? 24 : 28) : mobile ? 21 : 25;
      const offsets = [
        [x - w / 2, y - h - 12],
        [x - w / 2, y + 12],
        [x + 13, y - h / 2],
        [x - 13 - w, y - h / 2],
        [x + 13, y - 12 - h],
        [x - w - 13, y - 12 - h],
        [x + 13, y + 12],
        [x - w - 13, y + 12],
      ];
      let pr = {
        tour: [1, 0, 2, 3],
        urbus: [3, 0, 1, 2],
        taran: [3, 0, 2, 1],
        marome: [1, 0, 2, 3],
        seuil: [0, 1, 3, 2],
        jardin: [3, 0, 2, 1],
        pont: [2, 0, 1, 3],
        grotte: [3, 0, 2, 1],
        defile: [1, 2, 0, 3],
        passage: [0, 3, 2, 1],
        pature: [3, 1, 0, 2],
        foret: [0, 3, 2, 1],
      }[a.id] || [0, 1, 2, 3];
      if (!ring && x > cx) pr = [2, 1, 0, 3];
      let label = null;
      for (let j of [...pr, 4, 5, 6, 7]) {
        let [bx, by] = offsets[j];
        bx = Math.round(bx);
        by = Math.round(by);
        if (
          bx < 6 ||
          by < 8 ||
          bx + w > W - 7 ||
          by + h > H - 8 ||
          avoid.some((o) => touch(bx, by, w, h, o, 1))
        )
          continue;
        if (
          labels.some((o) => touch(bx, by, w, h, o, mobile ? 4 : 6)) ||
          pins.some((o) => touch(bx, by, w, h, { x: o.x - 5, y: o.y - 5, w: 10, h: 10 }, 5))
        )
          continue;
        label = { a, active, x: bx, y: by, w, h, font, texte, ring, tag: extra?.has(a.id) };
        labels.push(label);
        break;
      }
      pins.push({ a, x, y, label, active, taille, ring });
    }
    for (let item of pins) {
      let { x, y, label: d, active, a } = item;
      if (active) {
        g.beginPath();
        g.arc(x, y, 12, 0, p * 2);
        g.strokeStyle = "#162b37b0";
        g.lineWidth = 4;
        g.stroke();
        g.strokeStyle = "#ffe199";
        g.lineWidth = 2;
        g.stroke();
      }
      if (!d) continue;
      const x2 = regle(x, d.x + 4, d.x + d.w - 4),
        y2 = regle(y, d.y + 4, d.y + d.h - 4);
      g.beginPath();
      g.moveTo(x, y);
      g.lineTo(x2, y2);
      g.lineWidth = 2.7;
      g.strokeStyle = "#183044bb";
      g.stroke();
      g.lineWidth = 1;
      g.strokeStyle = active ? "#ffe2a8" : "#fff8df";
      g.stroke();
    }
    for (let { a, x, y, active, taille, ring } of pins) marker(x, y, a.genre, taille, active, ring);
    g.textAlign = "center";
    g.textBaseline = "middle";
    for (let b of labels) {
      const { a, x, y, w, h, active, font, texte, ring, tag } = b;
      box(x, y, w, h, ring ? 5 : 3);
      g.shadowColor = "#09192c63";
      g.shadowBlur = 4;
      g.shadowOffsetY = 2;
      g.fillStyle = active ? "#ffebba" : ring ? "#0c293bee" : "#102636df";
      g.fill();
      g.shadowBlur = 0;
      g.shadowOffsetY = 0;
      g.strokeStyle = active ? "#8d622c" : ring ? "#ebe4c2b5" : "#e6f4f349";
      g.lineWidth = active ? 1.5 : 0.85;
      g.stroke();
      if (tag) {
        g.fillStyle = active ? "#90642b" : "#eacc93";
        g.font = "bold 11px Georgia";
        g.fillText("†", x + w - 8, y + h / 2);
      }
      g.fillStyle = active ? navy : ring ? "#fff3d4" : "#fffdf3";
      g.font = font;
      g.fillText(texte, x + w * 0.5 - (tag ? 4 : 0), y + h / 2 + 0.24);
    }
    g.textBaseline = "alphabetic";
    g.textAlign = "left";
  }
  function hit(x, y) {
    if (s.inside) {
      let k = ui.coupes.hit(x, y);
      if (k != null) return { id: k, titre: s.inside.stations[k].name };
      return null;
    }
    let a = labels.find((o) => touch(x, y, 0, 0, o, 2));
    if (a) return a.a;
    return pins.find((o) => hypot(o.x - x, o.y - y) < 12)?.a;
  }
  function nice(v) {
    let e = 10 ** floor(Math.log10(v));
    return (v / e < 1.6 ? 1 : v / e < 3.6 ? 2 : v / e < 7.5 ? 5 : 10) * e;
  }
  function annotation() {
    if (s.clicked && enabled(L[s.selected])) {
      const [x, y] = toScreen(...s.clicked);
      g.beginPath();
      g.moveTo(x - 9, y);
      g.lineTo(x + 9, y);
      g.moveTo(x, y - 9);
      g.lineTo(x, y + 9);
      g.strokeStyle = navy;
      g.lineWidth = 3.5;
      g.stroke();
      g.lineWidth = 1.5;
      g.strokeStyle = warm;
      g.stroke();
    }
    if (s.measuring && s.points.length) {
      let pts = s.points.map((v) => toScreen(...v));
      g.beginPath();
      g.moveTo(...pts[0]);
      for (let k = 1; k < pts.length; k++) g.lineTo(...pts[k]);
      g.lineWidth = 5;
      g.strokeStyle = "#142d39";
      g.stroke();
      g.setLineDash([6, 3]);
      g.lineWidth = 2;
      g.strokeStyle = "#ffe9ad";
      g.stroke();
      g.setLineDash([]);
      for (let [i, [x, y]] of pts.entries()) {
        g.beginPath();
        g.arc(x, y, 9, 0, p * 2);
        g.fillStyle = navy;
        g.fill();
        g.lineWidth = 1;
        g.strokeStyle = warm;
        g.stroke();
        g.font = '11px "Segoe UI"';
        g.fillStyle = "white";
        g.textAlign = "center";
        g.fillText(i + 1, x, y + 4);
      }
    }
  }
  function draw() {
    token = 0;
    if (!W || !H) return;
    ticket++;
    S = base * world.z;
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.globalAlpha = 1;
    g.lineJoin = g.lineCap = "round";
    g.imageSmoothingEnabled = true;
    g.imageSmoothingQuality = "low";
    g.textAlign = "left";
    g.textBaseline = "alphabetic";
    if (s.inside) {
      g.fillStyle = "#102536";
      g.fillRect(0, 0, W, H);
      g.save();
      g.globalAlpha = 0.13;
      let [tx, ty] = toScreen(-off, -off),
        l = A.emprise * S;
      if (ready(fixed["ensemble.webp"])) g.drawImage(fixed["ensemble.webp"], tx, ty, l, l);
      g.restore();
      toGround();
      grid(false);
      ui.coupes.paint(s.inside, g, S, s.trace);
      g.restore();
      compass();
      ui.coupes.marks(s.inside, g, S, toScreen, W, H, s.station, s.names);
    } else {
      terrain();
      modeOverlay();
      if (s.mode === "plot") ui.releves.paint(g, S, toScreen, W, H, world);
      compass();
      titles();
      if (s.sonde && s.mode === "route") {
        const [x, y] = toScreen(s.sonde.x, s.sonde.y);
        g.save();
        for (const [rayon, color] of [
          [11, "#133647"],
          [9, "#ffbf4e"],
          [5, "#133647"],
          [3, "#fff9e2"],
        ]) {
          g.beginPath();
          g.arc(x, y, rayon, 0, p * 2);
          g.fillStyle = color;
          g.fill();
        }
        g.restore();
      }
    }
    annotation();
    if (cache.size > 15)
      for (let [n, e] of cache)
        if (e.tick !== ticket) {
          cache.delete(n);
          if (cache.size <= 15) break;
        }
    const d = nice((W < 490 ? 67 : 105) / S);
    $("scale").firstElementChild.textContent = ui.meters(d);
    $("scale").lastElementChild.style.width = S * d + "px";
    $("zoom").textContent = "×" + ui.num(world.z, world.z >= 10 ? 0 : 1);
    $("minus").disabled = world.z <= (s.inside ? s.inside.fit[2] * 0.77 + 0.001 : 0.781);
    $("plus").disabled = world.z >= (s.inside ? 331.99 : 214.99);
    if (!hover) coords([world.x, world.y]);
  }
  function paint() {
    if (!token) token = requestAnimationFrame(draw);
  }
  function coords(pt) {
    const [x, y] = pt;
    $("coords").textContent =
      hypot(x, y) <= r
        ? ui.xy(x, y) +
          (s.mode === "height" && s.layers.x ? "  ·  h " + ui.num(RELIEF.alt(x, y), 1) + " m" : "")
        : "Hors du plateau";
  }
  function position(x, y, z) {
    world.z = regle(z, 0.78, 215);
    S = base * world.z;
    if (s.inside) {
      const [a, b, z0] = s.inside.fit;
      world.z = regle(z, z0 * 0.77, 332);
      S = base * world.z;
      world.x = regle(x, a - 5800 / z0, a + 5800 / z0);
      world.y = regle(y, b - 5800 / z0, b + 5800 / z0);
      paint();
      return;
    }
    const u = Math.hypot(x, y),
      k = Math.min(1, (r + (0.12 * min(W, H)) / S) / (u || 1));
    world.x = x * k;
    world.y = y * k;
    paint();
  }
  function cancel() {
    cancelAnimationFrame(anim);
    anim = 0;
  }
  function fitRoute(route) {
    if (!route.courbes?.length || W <= 0 || H <= 0) return look();
    // Laisser l’arrivée au-dessus du cartouche et le départ sous les calques.
    // Les extrema des courbes sont relevés dans le même métrage que le profil.
    const pts = RELIEF.sections(route).flatMap((item) => item.points);
    const xs = pts.map((pt) => pt[2]),
      ys = pts.map((pt) => pt[3]);
    const l = min(...xs),
      u = min(...ys),
      r = max(...xs),
      v = max(...ys);
    const top = H < 350 ? 41 : W < 560 ? 59 : 80,
      bottom = H < 350 ? 82 : W < 560 ? 105 : 145;
    const left = W < 560 ? 58 : 88,
      right = W < 560 ? 32 : 59;
    const z = regle(
      min((W - left - right) / max(1, r - l), (H - top - bottom) / max(1, v - u)) / base,
      0.78,
      route.fit[2] * 1.18,
    );
    const dx = (cx - (W + left - right) / 2) / (base * z),
      dy = (cy - (H + top - bottom) / 2) / (base * z);
    look((l + r) / 2 + dx, (u + v) / 2 + dy, z);
  }
  function look(x = 0, y = 0, z = 1, now = false) {
    cancel();
    if (now || window.matchMedia("(prefers-reduced-motion: reduce)").matches || !W) {
      position(x, y, z);
      return;
    }
    const { x: a, y: b, z: u } = world,
      ts = performance.now();
    let range = hypot(a - x, b - y);
    let duration = min(670, 270 + abs(log2(z / u)) * 43 + range * 0.034);
    let bridge = min(u, z, max(1, 9050 / (range * 1.6 + 20)));
    const step = (time) => {
      let l = regle((time - ts) / duration, 0, 1),
        t = l * l * (3 - 2 * l);
      const k = Math.pow(
        2,
        (1 - t) * log2(u) + t * log2(z) - 4 * t * (1 - t) * max(0, log2(min(z, u) / bridge)),
      );
      position(a + (x - a) * t, b + (y - b) * t, k);
      if (l < 1) anim = requestAnimationFrame(step);
      else anim = 0;
    };
    anim = requestAnimationFrame(step);
  }
  function zoom(by, x = cx, y = cy) {
    cancel();
    let [a, b] = toWorld(x, y),
      z = regle(world.z * by, 0.78, s.inside ? 332 : 215);
    position(a - (x - cx) / (base * z), b - (y - cy) / (base * z), z);
  }
  const pointers = new Map();
  let hover = false,
    press = null,
    pinch = null,
    drift = false,
    tapwait = 0;
  function local(e) {
    let q = canvas.getBoundingClientRect();
    return [e.clientX - q.left, e.clientY - q.top];
  }
  function pair() {
    const [[x, y], [a, b]] = [...pointers.values()];
    return [(x + a) * 0.5, (y + b) * 0.5, max(8, hypot(x - a, y - b))];
  }
  canvas.addEventListener(
    "wheel",
    (e) => {
      e.preventDefault();
      const [x, y] = local(e);
      zoom(
        Math.exp(regle(-e.deltaY * (e.deltaMode === 1 ? 0.06 : e.ctrlKey ? 0.014 : 0.00215), -0.92, 0.92)),
        x,
        y,
      );
      coords(toWorld(x, y));
    },
    { passive: false },
  );
  canvas.addEventListener("pointerdown", (e) => {
    if (e.button !== 0) return;
    cancel();
    let [x, y] = local(e);
    canvas.setPointerCapture(e.pointerId);
    pointers.set(e.pointerId, [x, y]);
    if (pointers.size === 1) {
      press = [x, y, world.x, world.y];
      drift = false;
    }
    if (pointers.size === 2) {
      const [x, y, d] = pair();
      pinch = [...toWorld(x, y), d, world.z];
      drift = true;
    }
  });
  canvas.addEventListener("pointermove", (e) => {
    const [x, y] = local(e);
    hover = true;
    if (pointers.has(e.pointerId)) {
      pointers.set(e.pointerId, [x, y]);
      if (pointers.size === 2 && pinch) {
        let [a, b, k, z] = pinch,
          [u, v, d] = pair();
        let scale = regle((z * d) / k, 0.78, s.inside ? 332 : 215);
        position(a - (u - cx) / (base * scale), b - (v - cy) / (base * scale), scale);
        canvas.style.cursor = "grabbing";
      } else if (pointers.size === 1 && press) {
        const [a, b, u, v] = press;
        if (hypot(a - x, b - y) > 4) drift = true;
        if (drift) {
          position(u - (x - a) / S, v - (y - b) / S, world.z);
          canvas.style.cursor = "grabbing";
        }
      }
    } else {
      const item = hit(x, y),
        pt = toWorld(x, y);
      const footprint = s.mode === "plot" && hypot(...pt) <= r ? ui.releves.pick(...pt) : null;
      canvas.style.cursor = s.measuring ? "crosshair" : item || footprint ? "pointer" : "grab";
      canvas.title = s.measuring
        ? "Poser un point de mesure"
        : item
          ? item.titre + (s.inside ? "" : " · " + ui.nameOf(item))
          : footprint
            ? ui.releves.title(footprint)
            : s.inside
              ? ""
              : hypot(...pt) <= r
                ? near(...pt)?.titre || ""
                : "";
    }
    coords(toWorld(x, y));
  });
  canvas.addEventListener("pointerleave", () => {
    hover = false;
    coords([world.x, world.y]);
  });
  function release(e) {
    if (!pointers.has(e.pointerId)) return;
    let [x, y] = local(e);
    pointers.delete(e.pointerId);
    if (canvas.hasPointerCapture(e.pointerId)) canvas.releasePointerCapture(e.pointerId);
    if (pointers.size === 1) press = [...[...pointers.values()][0], world.x, world.y];
    if (pointers.size < 2) pinch = null;
    if (pointers.size === 0) {
      if (!drift && press && e.type === "pointerup") {
        let pos = toWorld(x, y),
          obj = hit(x, y),
          v = near(...pos);
        if (s.measuring) {
          if (hypot(...pos) <= r) ui.addPoint(pos);
          else ui.toast("Placez le point sur le plateau.");
        } else if (obj) {
          if (s.mode === "plot") {
            ui.pointObject(obj.x, obj.y, ui.releves.pick(obj.x, obj.y));
            look(obj.x, obj.y, max(26, obj.z));
          } else if (s.inside) ui.spot(obj.id);
          else ui.select(obj.id, true);
        } else if (v) {
          const old = tapwait,
            tm = performance.now();
          if (old && tm - old.ts < 305 && hypot(old.x - x, old.y - y) < 20) {
            clearTimeout(old.pending);
            tapwait = null;
            zoom(2.1, x, y);
          } else {
            if (tapwait) clearTimeout(tapwait.pending);
            tapwait = {
              x,
              y,
              ts: tm,
              pending: setTimeout(() => {
                if (!ui.busy()) {
                  if (s.inside) {
                    const i = ui.coupes.nearestStation(s.inside, ...pos, S);
                    if (i !== null) ui.spot(i);
                  } else if (s.mode === "plot") ui.pointObject(...pos, ui.releves.pick(...pos));
                  else ui.select(v.id, false, pos);
                }
                tapwait = null;
              }, 310),
            };
          }
        }
      }
      press = null;
      canvas.style.cursor = s.measuring ? "crosshair" : "grab";
    }
  }
  for (let n of ["pointerup", "pointercancel", "lostpointercapture"]) canvas.addEventListener(n, release);
  function move(x, y) {
    cancel();
    position(world.x + x / S, world.y + y / S, world.z);
  }
  new ResizeObserver(resize).observe($("map"));
  resize();
  return {
    paint,
    resize,
    world,
    zoom,
    fitRoute,
    look,
    move,
    near,
    heat,
    enabled,
    spectrum,
    active: () => pins.slice(),
    scale: () => S,
    screen: toScreen,
    locate: toWorld,
  };
};
