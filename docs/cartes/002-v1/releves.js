// Relevés métriques de la composition. Chaque numéro correspond à une ligne du CSV, hors en-tête.
// Toutes les adresses et toutes les dimensions d'objet sont des extrapolations.
(function (root) {
  "use strict";
  const { abs, PI, cos, sin, hypot, floor, max, min, round, ceil } = Math;
  const precision = (v) => round(v * 100) / 100;
  const types = {
    "urbus-maison": "Maison d’Urbus",
    "marome-maison": "Maison de Marome",
    "taran-maison": "Maison de Taran",
    "maison-cachee": "Maison de la galerie",
    "pont-roche": "Pont naturel",
    temple: "Édifice religieux",
    aqueduc: "Pile de l’aqueduc",
    arbre: "Arbre",
    auberge: "Auberge",
    auvent: "Étal du marché",
    cabane: "Cabane du jardin",
    colombier: "Pigeonnier",
    escalier: "Quatre volées",
    etai: "Étai du vallon",
    fenetre: "Maison de la fenêtre",
    forge: "Atelier du métal",
    halle: "Halle aux provisions",
    hangar: "Appentis",
    kiosque: "Kiosque du col",
    loges: "Maison de la place",
    outils: "Échoppe d’outils",
    passage: "Entrée du courant",
    patisserie: "Restaurant",
    pilier: "Pilier de la rotonde",
    portail: "Arche du portail",
    pressoir: "Pressoir",
    refuge: "Refuge",
    rocher: "Rocher du jardin",
    seuil: "Seuil d’arrivée",
    taverne: "Taverne de la source",
    tour: "Fût du labyrinthe",
  };
  const circles = new Set(["arbre", "tour", "rocher", "colombier"]);
  const key = (a, b) => a * 2048 + b;
  function index(A) {
    const payload = A.emprises;
    const bytes = Uint8Array.from(atob(payload.valeurs), (ch) => ch.charCodeAt(0));
    const view = new DataView(bytes.buffer);
    if (bytes.length !== A.implantations * 15) throw Error("Table des objets incomplète.");
    const items = [],
      table = new Map(),
      cell = 80;
    function cells(x, y, r, visit) {
      for (let i = floor((x - r) / cell); i <= floor((x + r) / cell); i++)
        for (let j = floor((y - r) / cell); j <= floor((y + r) / cell); j++) visit(key(i, j));
    }
    for (let i = 0; i < bytes.length; i += 15) {
      const x = view.getInt32(i, true) / 100,
        y = view.getInt32(i + 4, true) / 100,
        w = view.getUint16(i + 8, true) / 100,
        h = view.getUint16(i + 10, true) / 100,
        a = view.getInt16(i + 12, true) / 100,
        type = payload.types[view.getUint8(i + 14)];
      const angle = (a * PI) / 180,
        round = circles.has(type),
        r = hypot(w, h) / 2;
      let item = {
        id: items.length + 1,
        x,
        y,
        w,
        h,
        a,
        type,
        name: types[type],
        round,
        C: cos(angle),
        S: sin(angle),
        r,
      };
      items.push(item);
      cells(x, y, r, (k) => {
        if (!table.has(k)) table.set(k, []);
        table.get(k).push(item);
      });
    }
    function nearby(x, y, half) {
      let visible = new Set();
      cells(x, y, half, (id) => {
        for (let obj of table.get(id) || [])
          if (abs(obj.x - x) <= half + obj.r && abs(obj.y - y) <= half + obj.r) visible.add(obj);
      });
      return [...visible].sort((a, b) => a.id - b.id);
    }
    function pick(x, y) {
      let found = null;
      for (let q of table.get(key(floor(x / cell), floor(y / cell))) || []) {
        const u = x - q.x,
          v = y - q.y;
        if (
          q.round
            ? hypot(u, v) > q.w / 2
            : abs(u * q.C + v * q.S) > q.w / 2 || abs(v * q.C - u * q.S) > q.h / 2
        )
          continue;
        if (!found || q.w * q.h < found.w * found.h) found = q;
      }
      return found;
    }
    return { items, pick, nearby };
  }
  function measures(A, s, { num, xy, btn, icon, esc, tag, alt, visible }) {
    const { items, pick, nearby } = index(A),
      L = Object.fromEntries(A.lieux.map((x) => [x.id, x]));
    const unit = (v) => num(v, 2) + " m";
    const code = (q) => "E" + String(q.id).padStart(5, "0");
    const label = (q) => (q.round ? "Ø " + unit(q.w) : unit(q.w) + " × " + unit(q.h));
    const title = (q) => q.name + " · " + label(q) + " · dessin du projet";
    const pointer = () => s.survey?.item;
    function outline(g, sx, sy, q, S, chosen) {
      const w = q.w * S,
        h = q.h * S;
      g.save();
      g.translate(sx, sy);
      g.rotate((q.a * PI) / 180);
      g.beginPath();
      if (q.round) g.arc(0, 0, w / 2, 0, PI * 2);
      else g.rect(-w / 2, -h / 2, w, h);
      g.fillStyle = chosen ? "#f8c35e66" : "#7ee2c21a";
      g.fill();
      g.lineWidth = chosen ? 5 : 2;
      g.strokeStyle = chosen ? "#1e2e39" : "#0a1c3277";
      g.stroke();
      g.lineWidth = chosen ? 2 : 1;
      g.strokeStyle = chosen ? "#ffde87" : "#ffebae96";
      g.stroke();
      if (chosen) {
        g.beginPath();
        g.moveTo(-5, 0);
        g.lineTo(5, 0);
        g.moveTo(0, -5);
        g.lineTo(0, 5);
        g.strokeStyle = "#122e38";
        g.lineWidth = 3.5;
        g.stroke();
        g.strokeStyle = "#fff9da";
        g.lineWidth = 1.5;
        g.stroke();
      }
      g.restore();
    }
    function paint(g, S, toScreen, W, H, world) {
      g.save();
      let { item: q, x, y, size } = s.survey;
      if (S > 0.47) {
        let others = nearby(world.x, world.y, (0.58 * max(W, H)) / S);
        for (let o of others) {
          if (o === q || o.w * S < 5) continue;
          const [a, b] = toScreen(o.x, o.y);
          if (a + o.r * S < 0 || b + o.r * S < 0 || a - o.r * S > W || b - o.r * S > H) continue;
          outline(g, a, b, o, S, false);
        }
      }
      const [a, b] = toScreen(x, y),
        side = size * S;
      if (side > 5) {
        g.strokeStyle = "#152c3888";
        g.lineWidth = 2.9;
        g.strokeRect(a - side / 2, b - side / 2, side, side);
        g.strokeStyle = "#fff6d8";
        g.lineWidth = 1.3;
        g.setLineDash([6, 5]);
        g.strokeRect(a - side / 2, b - side / 2, side, side);
        g.setLineDash([]);
      }
      if (q) outline(g, a, b, q, S, true);
      else {
        g.beginPath();
        g.moveTo(a - 10, b);
        g.lineTo(a + 10, b);
        g.moveTo(a, b - 10);
        g.lineTo(a, b + 10);
        g.strokeStyle = "#0c2434";
        g.lineWidth = 4;
        g.stroke();
        g.strokeStyle = "#f8d984";
        g.lineWidth = 1.75;
        g.stroke();
      }
      if (q && a > 12 && a < W - 12 && b > 12 && b < H - 12) {
        g.font = '600 13px "Segoe UI",sans-serif';
        const text = label(q),
          tw = g.measureText(text).width + 18,
          x0 = min(W - tw - 8, max(8, a - tw / 2)),
          d = q.round ? q.w / 2 : (abs(q.S) * q.w + abs(q.C) * q.h) / 2,
          y0 = b - d * S - 37 > 52 ? b - d * S - 37 : min(H - 66, b + d * S + 10);
        g.beginPath();
        g.roundRect(x0, y0, tw, 25, 4);
        g.fillStyle = "#153144f5";
        g.fill();
        g.lineWidth = 1;
        g.strokeStyle = "#e3c28a";
        g.stroke();
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillStyle = "#fff4d5";
        g.fillText(text, x0 + tw / 2, y0 + 12.6);
      }
      g.restore();
    }
    function locate(x, y, item, size) {
      if (item) {
        x = item.x;
        y = item.y;
      }
      s.survey = { item, x, y, size: size || s.survey?.size || 250 };
    }
    function selection() {
      const { x, y, size } = s.survey,
        half = size / 2;
      const inView = (p) => abs(p.x - x) <= half && abs(p.y - y) <= half;
      const list = nearby(x, y, half).filter(inView),
        sites = A.lieux.filter((p) => p.id !== "plateau" && inView(p) && visible(p));
      return { x, y, size, half, list, sites };
    }
    const firstType = (t) => items.find((q) => q.type === t);
    function example(t) {
      return firstType(t);
    }
    function at(i) {
      return items[Number(i) - 1];
    }
    function panel() {
      const { x, y, size, list, sites } = selection();
      let q = pointer(),
        tree = q?.type === "arbre",
        h = alt(x, y);
      const subsets = sites
        .filter((p) => p.x !== 0 || p.y !== 0)
        .sort((a, b) => hypot(a.x - x, a.y - y) - hypot(b.x - x, b.y - y));
      const link = (q) => btn("object", q.name, "aim", q.id);
      const range = [100, 250, 500];
      return `<div class="profile"><button data-act="survey" class="back">${icon("back")} Revenir à la carte</button>
   <div class="overline">Relevé de projet ${q ? " · " + code(q) : " · surface"}</div>
   <h1>${q ? q.name : "Emprises au sol"}</h1>
   <div class="subtitle"><span>${tag("x")} Géométrie extrapolée</span><span>${xy(x, y)}</span></div></div>
   <div class="body plot">
   <div class="plot-box">
   ${q ? `<div><span>${tree ? "Couronne de dessin" : q.round ? "Diamètre dessiné" : "Largeur × profondeur"}</span><b>${label(q)}</b></div>` : ""}
   <div><span>Altitude du terrain</span><b>${unit(h)}</b></div>
   ${q && !q.round ? `<div><span>Rotation horaire depuis l’est</span><b>${num(q.a, 2)}°</b></div>` : ""}
   <div><span>Est · sud</span><b>${num(x, 2)} · ${num(y, 2)} m</b></div>
   </div>
   ${q ? `<div class="actions">${btn("fitobject", "Cadrer l’objet", "aim", "", "primary")}${btn("sector", "Voir le quartier", "map")}</div>` : ""}
   <p class="note">${q ? (q.type === "pont-roche" ? "La hauteur indiquée est celle du sol sous le tablier. " : tree ? "Le diamètre décrit le feuillage du dessin. " : "Les enveloppes de toitures et de volumes peuvent se superposer. ") : "Zoomez puis cliquez sur un toit, une couronne d’arbre ou un ouvrage. "}Le sol est interpolé sur un pas de 10 m. Les contours sont des indications de travail.</p>
   <h3 class="caps rule">Cadre d’extraction</h3>
   <div class="plot sizes">${range.map((v) => `<button class="btn" aria-pressed="${size === v}" data-act="extractsize" data-id="${v}">${v} m</button>`).join("")}</div>
   <p>${num(list.length)} objet${list.length !== 1 ? "s" : ""} et ${num(sites.length)} repère${sites.length !== 1 ? "s" : ""} dans le carré de ${num(size)} m de côté.</p>
   <div class="actions">${btn("extract", "Exporter la zone · JSON", "level", "", "primary wide")}${btn("fitzone", "Cadrer le carré", "full", "", "wide")}</div>
   <p class="note">Le fichier contient les hauteurs du sol, les emprises dont le centre tombe dans le cadre et les repères visibles avec leurs sources. Les ornements sont exclus. La forêt de fond et les intérieurs sont disponibles séparément dans le dépôt.</p>
   ${
     subsets.length
       ? `<h3 class="caps rule">Repères proches</h3><div class="choices">${subsets
           .slice(0, 4)
           .map(
             (v) =>
               `<button class="jump" data-act="go" data-id="${v.id}">${tag(v.genre)}<span>${esc(v.titre)}</span>${icon("arrow")}</button>`,
           )
           .join("")}</div>`
       : ""
   }
   <h3 class="caps rule">Aller à un ouvrage</h3>
   <div class="actions">${["temple", "forge", "taverne", "pont-roche", "cabane", "pressoir"].map((t) => link(example(t))).join("")}</div>
   <p class="note">${num(items.length)} emprises dans cette édition. La référence E correspond au numéro de l’objet dans le registre des implantations, hors en-tête.</p></div>`;
    }
    function extract() {
      let { x, y, half, list, size, sites } = selection(),
        step = 10;
      let x0 = step * floor((x - half) / step),
        y0 = step * floor((y - half) / step),
        cols = ceil((x + half - x0) / step) + 1,
        rows = ceil((y + half - y0) / step) + 1;
      let grid = Array.from({ length: rows }, (_, j) =>
        Array.from({ length: cols }, (_, i) => {
          let z = alt(x0 + i * step, y0 + j * step);
          return Number.isFinite(z) ? precision(z) : null;
        }),
      );
      return {
        format: "aincrad.zone/1",
        etage: 2,
        edition: "002-v1",
        unite: "m",
        statut:
          "Proposition de dessin. Les coordonnées, les dimensions des objets et la surface du terrain sont extrapolées.",
        repere: {
          origine: "Centre du plateau",
          x: "est",
          y: "sud",
          z: "haut",
          angle: "degrés horaires depuis l’axe x",
          rayon: A.rayon,
        },
        cadre: { x, y, cote: size, objet: pointer() ? code(pointer()) : null },
        terrain: {
          x0,
          y0,
          pas: step,
          colonnes: cols,
          lignes: rows,
          ordre: "nord vers sud, ouest vers est",
          hors_disque: null,
          z_m: grid,
        },
        objets: list.map((o) => ({
          id: code(o),
          type: o.type,
          x: o.x,
          y: o.y,
          largeur: o.w,
          profondeur: o.h,
          rotation: o.a,
          forme: o.round ? "disque" : "rectangle",
          sol: precision(alt(o.x, o.y)),
        })),
        reperes: sites.map((q) => ({
          id: q.id,
          titre: q.titre,
          x: q.x,
          y: q.y,
          origine: { o: "œuvre", f: "fans", x: "projet" }[q.genre],
          lectures: q.preuves.map((n) => "L" + String(n).padStart(3, "0")),
          cotes: q.cotes,
          fans: q.fans,
          interpretation: q.choix,
        })),
        registre: "https://github.com/goldaj/aincrad/tree/main/docs/cartes/002-v1/donnees",
      };
    }
    function save() {
      const data = extract(),
        { x, y, cote } = data.cadre;
      const a = document.createElement("a");
      a.download = `Aincrad-02-${round(x)}-${round(y)}-${cote}m.json`;
      const url = URL.createObjectURL(
        new Blob([JSON.stringify(data, null, 2) + "\n"], { type: "application/json" }),
      );
      a.href = url;
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 2000);
    }
    return { at, example, locate, paint, pick, title, panel, save, extract };
  }
  root.relever = measures;
  root.indexEmprises = index;
})(typeof module !== "undefined" ? module.exports : window);
