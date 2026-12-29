// Une seule série de plans. Les déplacements de la vue éclatée ne sont jamais exportés en mètres.
(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const A = JSON.parse($("donnees").textContent),
    niveaux = A.niveaux,
    n = niveaux.length,
    [cx, cy] = niveaux[0].fit,
    R = A.diametre / 2,
    pans = niveaux[0].facettes || 0,
    U = R / 150,
    TAU = 2 * Math.PI;
  const { sin, cos, hypot, min, max, round, abs, PI } = Math;
  const fr = (value, d = 1) => Number(value).toLocaleString("fr-FR", { maximumFractionDigits: d }),
    metre = (x) => fr(x) + " m",
    indice = (x) => String(x).padStart(2, "0"),
    limite = (x, a, b) => min(b, max(a, x)),
    esc = (s) =>
      String(s).replace(
        /[&<>"']/g,
        (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&apos;" })[c],
      ),
    chemin = (points) => points.map(([x, y], j) => (j ? "L" : "M") + x + " " + y).join(""),
    hauteur = (q) => (q.h > 0 ? "+" : "") + metre(q.h);
  function sommets(x, y, rayon, rotation = 0, echelleY = 1) {
    return Array.from({ length: pans }, (_, i) => {
      const t = TAU * i / pans + rotation;
      return [x + rayon * sin(t), y - rayon * cos(t) * echelleY];
    });
  }
  function etoile(x, y, rayon) {
    const coins = sommets(x, y, rayon);
    return chemin([0, 2, 4, 1, 3].map(i => coins[i])) + "Z";
  }
  let index = 0,
    route = true,
    zoom = 1,
    dx = 0,
    dy = 0,
    angle = 35,
    separation = 90;
  const hash = () => niveaux.findIndex((p) => p.key === cibleInitiale());
  const actif = () => niveaux[index];
  const label = (q) => "Niveau " + indice(q.level);
  $("titre").textContent = A.titre;
  $("edition").textContent = "ATELIER  /  PLATEAU " + indice(A.etage);
  if (pans) $("diametre").previousElementSibling.textContent = "Ø autour";
  $("diametre").textContent = "≈ " + metre(A.diametre);
  $("hauteur").textContent = "≈ " + metre(A.hauteur);
  $("nombre").textContent = n;
  $("interieur").textContent = "Plateau " + indice(A.etage) + "  /  Plan intérieur";
  function lien(q) {
    if (dansAtlas) return;
    if (q.renvois && /\/cartes\/\d{3}-v\d+\/tour\.html$/i.test(location.pathname)) {
      $("carte").textContent = "Plan dans l’atlas ↗";
      $("carte").href = "../index.html#" + String(A.etage).padStart(3, "0") + "/interieur:" + q.key;
      return;
    }
    const local = /\/docs\/atelier\/[^/]+\/[^/]+\.html$/i.test(location.pathname);
    $("carte").textContent = local ? "Plan dans l’atlas ↗" : "Registre des plans ↗";
    $("carte").href = local
      ? `../../cartes/${encodeURIComponent(A.edition)}/index.html#interieur:${q.key}`
      : A.registre;
  }
  function sources(q) {
    const cotes = q.dims
      .map((k) => {
        const v = A.cotes[k];
        return `<p><strong>${esc(k)}</strong> · ${esc(v.dimension)} · ${esc(v.lecture)}<br>${esc(v.origine)} · ${esc(v.statut)}<br>${esc(v.passage)}</p>`;
      })
      .join("");
    const textes = q.sources
      .map((i) => `<p><strong>L${String(i).padStart(3, "0")}</strong> · ${esc(A.passages[i])}</p>`)
      .join("");
    $("sources").innerHTML =
      `<small>${esc(A.titre)} · ${label(q)}</small><h2 id="titreDossier">Sources et choix</h2>
  <h3>Appuis dans les œuvres</h3><p>${esc(q.appui)}</p><h3>Dessin du projet</h3><p>${esc(q.dessin)}</p>
  <p>Les hauteurs sont comptées depuis le premier sol de la tour. Seule la vue assemblée conserve les proportions verticales. La rotation de l’éclaté ne change pas le nord du plan.</p>
  ${pans ? '<p>Le diamètre indiqué est celui du cercle passant par les sommets du pentagone. La diagonale du sol est plus courte. Le niveau de la salle est donné, la hauteur du fût est une hypothèse du texte.</p>' : ''}
  <h3>Dimensions retenues</h3>${cotes}<h3>Passages et plans</h3>${textes}
  <p><a target="_blank" rel="noopener" href="${esc(A.registre)}">Registre des données de l’édition ${esc(A.edition)} ↗</a></p>`;
    $("dossier").showModal();
    $("dossier").scrollTop = 0;
  }

  // Le dessin vectoriel et la feuille imprimable reprennent les mêmes coordonnées de sol.
  function plan(q) {
    const principal = chemin(q.spine),
      secondaires = q.annexes.map(chemin).join("");
    const corridors = (couleur, extra) =>
      `<path d="${secondaires}" stroke="${couleur}" stroke-width="${q.width * 0.94 + extra}"/><path d="${principal}" stroke="${couleur}" stroke-width="${q.width + extra}"/>`;
    const chambre = ([x, y, w, h, t], base) => {
      const cercle = ["rot", "up", "down", "spirale"].includes(t);
      const couleur = base
        ? "#39515a"
        : t === "trone"
          ? "#ecd4a7"
          : t === "repos"
            ? "#61658b"
            : cercle
              ? "#d1e6de"
              : "#fbf8ee";
      const d = base ? 0.94 * U : 0;
      return cercle
        ? `<ellipse cx="${x}" cy="${y}" rx="${w / 2 + d}" ry="${h / 2 + d}" fill="${couleur}"/>`
        : `<rect x="${x - w / 2 - d}" y="${y - h / 2 - d}" width="${w + 2 * d}" height="${h + 2 * d}" rx="${U}" fill="${couleur}"/>`;
    };
    const [sx, sy] = q.spine[0],
      [tx, ty] = q.spine.at(-1),
      salle = q.pieces.find((v) => v[4] === "trone");
    let ornement = "";
    if (salle) {
      const [x, y, w, h] = salle;
      for (let j = 0; j < 8; j++)
        for (let d of [-1, 1])
          ornement += `<circle cx="${x + d * w * 0.32}" cy="${y + (j - 3.5) * h * 0.104}" r="${1.35 * U}" fill="#58757a"/>`;
      ornement += `<path d="M${x - w / 2} ${y + h / 2}h${w}" stroke="#aa6327" stroke-width="${1.65 * U}"/>`;
    }
    for (const [x, y, w, h, genre] of q.pieces) {
      if (genre === "granit") {
        for (let j = 0; j < 5; j++)
          for (const s of [-1, 1])
            ornement += `<circle cx="${x + w * .38 * s}" cy="${y + (j-2) * h * .18}" r="1.15" fill="#85d4e5" stroke="#154665" stroke-width=".6"/>`;
        ornement += `<path d="M${x-w/2} ${y+h/2}h${w/2-4}m8 0h${w/2-4}" stroke="#476077" stroke-width="1.3"/>`;
      } else if (genre === "cache") {
        ornement += `<g transform="translate(${x} ${y})"><circle r="3" fill="#c9bbdc" stroke="#624582"/><path d="M-1.6 0 0-1.6 1.6 0 0 1.6Z" fill="#624582"/></g>`;
      }
    }
    const cadre = pans
      ? `<path d="${chemin(sommets(0, 0, 150))}Z" fill="#dbe4dc" stroke="#1b414c" stroke-width="1.5"/>`
      : '<circle r="150" fill="#dbe4dc"/><circle r="151" fill="none" stroke="#1b414c" stroke-width="1.5"/>';
    const masque = pans ? 'M0 -150V121M-120 0H120' : 'M-148 0H148M0 -148V148';
    if (q.chambre === "etoile") {
      const t = sommets(cx, cy, 25 / sin(2 * PI / 5));
      ornement = `<path d="${chemin(t)}Z" fill="#bfdae3" stroke="#384c5d" stroke-width=".34"/>
        <path d="${etoile(cx, cy, R*.78)}${etoile(cx, cy, R*.6084)}" fill="none" stroke="#4b8098" stroke-width=".21"/>` + ornement;
      for (const [x, y, w, h, genre] of q.pieces) {
        if (["down", "spirale"].includes(genre)) {
          ornement += chambre([x, y, w, h, genre], true) + chambre([x, y, w, h, genre], false);
          for (let i=0; i<20; i++){
            const t=TAU*i/20;
            ornement += `<path d="M${x+.4*cos(t)} ${y+.4*sin(t)}L${x+w*.48*cos(t)} ${y+w*.48*sin(t)}" fill="none" stroke="#577580" stroke-width=".11"/>`;
          }
        }
      }
    }
    const cheminement = route
      ? `<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="${principal}" stroke="#fff1cd" stroke-width="${4.3 * U}"/><path d="${principal}" stroke="#bc5620" stroke-width="${2.1 * U}"/></g>`
      : "";
    const trait = Array.from(
      { length: 60 },
      (_, i) => `<path transform="rotate(${i * 6})" d="M0 -154v${i % 5 === 0 ? -4 : -1.6}"/>`,
    ).join("");
    return `${cadre}<g stroke="#7ea197" stroke-width=".28" opacity=".8"><path d="${masque}"/><circle r="100" fill="none" stroke-dasharray="2 2"/><circle r="50" fill="none" stroke-dasharray="2 2"/></g>
 <g stroke="#557573" stroke-width=".7">${trait}</g>
 <g transform="scale(${1 / U}) translate(${-cx} ${-cy})">
 <g stroke-linejoin="round" stroke-linecap="round" fill="none">
 ${corridors("#39515a", U * 1.85)}${q.pieces.map((v) => chambre(v, true)).join("")}
 ${corridors("#fbf8ee", 0)}${q.pieces.map((v) => chambre(v, false)).join("")}
 </g>${ornement}${cheminement}
 <g transform="translate(${sx} ${sy}) scale(${U})"><circle r="6" fill="#fcfff6" stroke="#0b7269" stroke-width="3"/><circle r="1.8" fill="#0b7269"/></g>
 <path transform="translate(${tx} ${ty}) scale(${U})" d="M0 -8L8 0 0 8 -8 0Z" fill="#be541f" stroke="#fffae7" stroke-width="1.5"/>
 </g>`;
  }
  const nord = `<g transform="translate(-147 -142)" fill="#284c55"><path d="M-7 11 0-11 7 11 0 6Z" fill="none" stroke="#284c55"/><path d="M0-11V6L-7 11Z"/><text y="-15" text-anchor="middle" font-family="Georgia,serif" font-size="12">N</text></g>`;
  function barre() {
    const ref = (50 * U) / zoom,
      exp = 10 ** Math.floor(Math.log10(ref)),
      longueur = [5, 2, 1].find((m) => m * exp <= ref) * exp;
    const w = (longueur * zoom) / U;
    return `<g transform="translate(-166 157)" fill="#254955"><path d="M0 -5V0H${w}V-5M${w / 2} -4V0" fill="none" stroke="#254955" stroke-width="1.3"/><text x="0" y="-8" font-family="Arial,sans-serif" font-size="10">${fr(longueur, 2)} m</text></g>`;
  }
  let fond = "";
  function cadrer() {
    const maxPan = 168 * (zoom - 1);
    dx = limite(dx, -maxPan, maxPan);
    dy = limite(dy, -maxPan, maxPan);
    const target = $("plan");
    target.dataset.zoom = zoom > 1;
    target.querySelector(".image").setAttribute("transform", `translate(${dx},${dy}) scale(${zoom})`);
    target.querySelector(".echelle").innerHTML = barre();
    $("plus").disabled = zoom >= 5;
    $("moins").disabled = zoom <= 1;
    $("ajuster").disabled = zoom === 1;
  }
  function zoomer(k, x = 0, y = 0) {
    const z = limite(k, 1, 5);
    dx = x + ((dx - x) * z) / zoom;
    dy = y + ((dy - y) * z) / zoom;
    zoom = z;
    cadrer();
  }
  function carte(q) {
    fond = plan(q);
    $("plan").innerHTML =
      `<svg role="img" aria-label="${label(q)}, nord en haut" viewBox="-175 -175 350 350" xmlns="http://www.w3.org/2000/svg"><g class="image">${fond}</g>${nord}<g class="echelle"></g></svg>`;
    cadrer();
  }
  function enregistrer() {
    const q = actif();
    let src = `<svg width="1420" height="1800" viewBox="0 0 426 540" xmlns="http://www.w3.org/2000/svg">
  <title>${esc(A.titre)} · ${label(q)}</title><rect width="426" height="540" fill="#faf8f0"/>
  <g font-family="Arial,sans-serif" fill="#173c48"><text x="24" y="24" font-size="9" letter-spacing="1.4">AINCRAD · PLATEAU ${indice(A.etage)} · ${esc(A.edition)}</text>
  <text x="24" y="48" font-family="Georgia,serif" font-size="17">${esc(A.titre)} · ${label(q)}</text>
  <text x="24" y="66" font-size="10">Sol ${hauteur(q)} · Hauteur ${metre(q.height)} · Parcours en plan ${metre(q.distance)}</text>
  <g transform="translate(213 252)">${fond}${nord}${barreExport()}</g>
  <path d="M24 437H402" stroke="#9eb2ad" stroke-width=".7"/>
  <text x="24" y="456" font-size="10" fill="#086863">○ Entrée · ${esc(q.stations[0].name)} </text>
  <text x="224" y="456" font-size="10" fill="#aa441c">◆ Sortie · ${esc(q.stations.at(-1).name)}</text>
  <text x="24" y="477" font-size="9">■ Repos · Emprise et parcours du projet · Ø ${pans ? 'circonscrit ' : ''}≈ ${metre(A.diametre)}</text>
  <text x="24" y="497" font-size="9">Appuis · ${q.dims.join(" · ")} · ${q.sources.map((x) => "L" + String(x).padStart(3, "0")).join(" · ")}</text>
  <text x="24" y="517" font-size="8.5">Dessin interprété. Hauteurs depuis la base de la tour. Le nord est en haut.</text></g></svg>`;
    const lien = document.createElement("a");
    lien.download = "Aincrad-" + A.edition + "-" + q.key + ".svg";
    const url = URL.createObjectURL(new Blob([src], { type: "image/svg+xml;charset=utf-8" }));
    lien.href = url;
    lien.click();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
  }
  function barreExport() {
    return `<g transform="translate(-166 157)" fill="#254955"><path d="M0 -5V0H50V-5M25 -4V0" fill="none" stroke="#254955"/><text y="-8" font-size="10">${fr(50 * U, 2)} m</text></g>`;
  }

  // Projeter les plans dans le même repère. La pente apparente est le sinus de l’angle de vue.
  const canvas = $("pile"),
    g = canvas.getContext("2d", { alpha: true }),
    pente = 0.32,
    cosVue = Math.sqrt(1 - pente ** 2);
  const boutons = niveaux.map((q, i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = indice(q.level);
    b.setAttribute("aria-label", label(q));
    b.addEventListener("click", () => choisir(i));
    $("regle").append(b);
    return b;
  });
  let formes = [],
    W,
    H;
  const textures = new Map();
  function gravure(q, selection) {
    const key = q.key + (selection ? "*" : "");
    if (textures.has(key)) return textures.get(key);
    const e = document.createElement("canvas");
    e.width = e.height = selection ? 1280 : 640;
    const c = e.getContext("2d"),
      s = e.width / (2 * R);
    c.translate(e.width / 2, e.width / 2);
    c.scale(s, s);
    c.translate(-cx, -cy);
    c.lineJoin = "round";
    c.lineCap = "round";
    const bg = c.createRadialGradient(cx + 45 * U, cy - 66 * U, 0, cx, cy, R * 1.25);
    bg.addColorStop(0, selection ? "#28616b" : "#1d4b5c");
    bg.addColorStop(1, selection ? "#0c3341" : "#102c3d");
    c.fillStyle = bg;
    c.fillRect(cx - R, cy - R, 2 * R, 2 * R);
    for (const r of [0.33, 0.667, 0.954, 0.98]) {
      c.strokeStyle = selection ? "#80c6bda8" : "#6199a577";
      c.lineWidth = (r > 0.9 ? 1.5 : 0.6) * U;
      c.beginPath();
      c.arc(cx, cy, R * r, 0, TAU);
      c.stroke();
    }
    c.beginPath();
    for (let j = 0; j < 90; j++) {
      const r = (j % 5 === 0 ? 0.89 : 0.934) * R,
        a = (j * TAU) / 90;
      c.moveTo(cx + cos(a) * r, cy + sin(a) * r);
      c.lineTo(cx + cos(a) * R * 0.982, cy + sin(a) * R * 0.982);
    }
    c.strokeStyle = selection ? "#f7d291" : "#7cadb5";
    c.lineWidth = 0.85 * U;
    c.stroke();
    const base = selection ? "#94c9c4" : "#548895";
    c.strokeStyle = c.fillStyle = base;
    c.lineWidth = q.width * 0.86;
    c.stroke(new Path2D(q.annexes.map(chemin).join("") + chemin(q.spine)));
    for (const [x, y, w, h, t] of q.pieces) {
      c.fillStyle = t === "trone" ? "#c59753" : base;
      if (["rot", "up", "down", "spirale"].includes(t)) {
        c.beginPath();
        c.ellipse(x, y, w / 2, h / 2, 0, 0, TAU);
        c.fill();
      } else c.fillRect(x - w / 2, y - h / 2, w, h);
    }
    if (q.chambre === "etoile") {
      c.lineWidth = .30;
      c.strokeStyle = "#b8e3f2";
      c.stroke(new Path2D(etoile(cx, cy, R*.78) + etoile(cx, cy, R*.6084)));
    }
    if (selection && route) {
      c.lineWidth = pans ? min(q.width * 1.6, 9.5 * U) : q.width * 1.6;
      c.strokeStyle = "#392d21";
      c.stroke(new Path2D(chemin(q.spine)));
      c.lineWidth = pans ? min(q.width * 0.89, 5.3 * U) : q.width * .89;
      c.strokeStyle = "#ffd78d";
      c.stroke(new Path2D(chemin(q.spine)));
    }
    if (selection)
      for (const [x, y] of [q.spine[0], q.spine.at(-1)]) {
        c.fillStyle = "#ffe19f";
        c.strokeStyle = "#6a4120";
        c.lineWidth = 1.6 * U;
        c.beginPath();
        c.arc(x, y, 7.2 * U, 0, TAU);
        c.fill();
        c.stroke();
      }
    textures.set(key, e);
    if (textures.size > n + 3) {
      for (const k of textures.keys())
        if (k.endsWith("*") && k !== key) {
          textures.delete(k);
          break;
        }
    }
    return e;
  }
  function trait(pts, col, width = 1, pointille = []) {
    g.beginPath();
    pts.forEach(([x, y], j) => (j ? g.lineTo(x, y) : g.moveTo(x, y)));
    g.lineWidth = width;
    g.strokeStyle = col;
    g.setLineDash(pointille);
    g.stroke();
    g.setLineDash([]);
  }
  function cercle(x, y, r, color, contour = "transparent", l = 1) {
    g.beginPath();
    g.arc(x, y, r, 0, TAU);
    g.fillStyle = color;
    g.fill();
    g.strokeStyle = contour;
    g.lineWidth = l;
    g.stroke();
  }
  function contour(x, y, r) {
    g.beginPath();
    if (pans) {
      sommets(x, y, r, angle * PI/180, pente).forEach(([u,v], i) => i ? g.lineTo(u,v) : g.moveTo(u,v));
      g.closePath();
    } else g.ellipse(x, y, r, r*pente, 0, 0, TAU);
  }
  function disque(info, selection = false) {
    const { x, y, r, d, i } = info,
      ry = r * pente,
      q = niveaux[i];
    const gradient = g.createLinearGradient(x - r, 0, x + r, 0);
    const colors = selection
      ? ["#6d512e", "#bb8642", "#ffe2a6", "#b78547", "#5f4526"]
      : ["#0c242f", "#315c68", "#367380", "#1b4456", "#0e2431"];
    colors.forEach((v, j) => gradient.addColorStop(j / (colors.length - 1), v));
    // Face apparente de la tranche, puis gravure des couloirs sur la dalle supérieure.
    g.fillStyle = gradient;
    g.strokeStyle = selection ? "#f5d399" : "#638e96";
    g.lineWidth = 0.7;
    if (pans) {
      const pts = sommets(x, y, r, angle * PI/180, pente);
      for (let i=0; i<pans; i++) {
        const [u,v] = pts[i], [a,b] = pts[(i+1)%pans];
        if (u<=a) continue;
        g.beginPath();
        g.moveTo(u,v); g.lineTo(a,b); g.lineTo(a,b+d); g.lineTo(u,v+d);
        g.closePath(); g.fill(); g.stroke();
      }
    } else {
      g.beginPath();
      g.ellipse(x, y, r, ry, 0, 0, PI);
      g.lineTo(x - r, y + d);
      g.ellipse(x, y + d, r, ry, 0, PI, 0, true);
      g.closePath();
      g.fill();
      g.stroke();
    }
    g.save();
    contour(x, y, r);
    g.clip();
    g.translate(x, y);
    g.scale(1, pente);
    g.rotate((angle * PI) / 180);
    g.drawImage(gravure(q, selection), -r, -r, r * 2, r * 2);
    g.restore();
    contour(x, y, r);
    g.strokeStyle = selection ? "#ffdb8d" : "#83bdbe";
    g.lineWidth = selection ? 2 : 1.05;
    g.stroke();
    if (pans) return;
    g.beginPath();
    g.ellipse(x, y + d * 0.63, r, ry, 0, 0.03, PI - 0.03);
    g.lineWidth = 0.7;
    g.strokeStyle = selection ? "#6a441ec0" : "#071b29a8";
    g.stroke();
  }
  function projeter({ x, y, r }, [u, v]) {
    const t = (angle * PI) / 180,
      a = ((u - cx) * r) / R,
      b = ((v - cy) * r) / R;
    return [x + a * cos(t) - b * sin(t), y + pente * (a * sin(t) + b * cos(t))];
  }
  function rosace(x, y, rayon) {
    g.save();
    g.translate(x, y);
    g.rotate((angle * PI) / 180);
    g.lineWidth = 1;
    g.strokeStyle = "#81b3be95";
    g.beginPath();
    g.arc(0, 0, rayon, 0, TAU);
    g.stroke();
    trait(
      [
        [-rayon - 4, 0],
        [rayon + 4, 0],
      ],
      "#92b9c9ae",
    );
    g.beginPath();
    g.moveTo(0, -rayon - 4);
    g.lineTo(rayon * 0.25, rayon * 0.53);
    g.lineTo(0, rayon * 0.24);
    g.lineTo(-rayon * 0.25, rayon * 0.53);
    g.closePath();
    g.fillStyle = "#edcf92";
    g.fill();
    g.restore();
    g.font = "600 11px Georgia, serif";
    g.fillStyle = "#f1d49a";
    g.textBaseline = "middle";
    g.textAlign = "center";
    const a = (angle * PI) / 180;
    g.fillText("N", x + sin(a) * (rayon + 14), y - cos(a) * (rayon + 14));
  }
  function dessiner() {
    const w = canvas.clientWidth,
      h = canvas.clientHeight;
    if (!w || !h) return;
    const dpr = min(window.devicePixelRatio || 1, 2);
    W = w;
    H = h;
    if (canvas.width !== round(w * dpr) || canvas.height !== round(h * dpr)) {
      canvas.width = round(w * dpr);
      canvas.height = round(h * dpr);
    }
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, W, H);
    const e = separation / 100,
      ed = 1 - (1 - e) ** 2.4,
      petit = w < 480;
    // Une tour haute et étroite doit rester cadrée même en position assemblée.
    const margeTitre = pans ? (petit ? 55 : 66) * (1-ed) : 0;
    const rayonHauteur = (h - 48 - margeTitre) / (A.hauteur / R * cosVue + 2 * pente);
    const rayonMax = min(w * 0.38, h * 0.61, rayonHauteur),
      rayonMin = min(w * (petit ? 0.177 : 0.188), h * 0.27, rayonHauteur * .78),
      r = rayonMax * (1 - ed) + rayonMin * ed,
      x = w * (0.535 - ed * (petit ? 0.131 : 0.146)),
      ry = r * pente,
      s = (r / R) * cosVue,
      hauteurPhysique = A.hauteur * s;
    const amplitude = max(0, h - margeTitre - 2 * ry - 48 - hauteurPhysique),
      supplement = (amplitude * e) / max(1, n - 1),
      total = hauteurPhysique + (n - 1) * supplement,
      base = (h + margeTitre + total) / 2,
      depart = niveaux[0].h;
    const avance = min(1, e * 3.1),
      saut = (w * (petit ? 0.787 : 0.79) - x) * avance;
    // Les numéros restent lisibles même quand la tour est assemblée.
    const regle = $("regle"),
      borne = regle.offsetLeft + regle.offsetWidth,
      step = (h - 24) / n;
    formes = niveaux.map((q, i) => {
      let py = base - s * (q.h - depart) - i * supplement;
      const by = h - 12 - step * (i + 0.5),
        b = boutons[i];
      b.style.top = by + "px";
      b.style.height = min(30, step - 0.6) + "px";
      b.setAttribute("aria-pressed", i === index);
      // En position assemblée la tranche garde sa hauteur projetée intégrale.
      const d = (1 - e) * q.height * s + e * min(q.height * s + 5.2, 12);
      return { x, y: py - d, r, d, i, by };
    });
    const choisi = formes[index],
      focus = { ...choisi, x: x + saut };
    const haut = formes[n - 1].y,
      bas = formes[0].y + formes[0].d;
    const droite = w - 18;
    for (const f of formes) {
      const actif = f.i === index;
      if (e > 0.34 || actif) {
        const lead = borne + min((x - r - borne) * 0.33, 17);
        trait(
          [
            [borne + 6, f.by],
            [lead, f.by],
            [x - r - 9, f.y + f.d / 2],
            [x - r, f.y + f.d / 2],
          ],
          actif ? "#ffd291" : "#72a5b250",
          actif ? 1.45 : 0.7,
        );
      }
    }
    // Génératrices et repère de la tranche tirée hors du fût.
    for (const a of [-1, 0, 1])
      trait(
        [
          [x + a * r, haut - ry * 0.25],
          [x + a * r, bas + ry * 0.3],
        ],
        "#86b5bf9e",
        1,
        [2, 6],
      );
    if (avance > 0.2) {
      contour(x, choisi.y, r);
      g.setLineDash([6, 3]);
      g.strokeStyle = "#f5cd91";
      g.fillStyle = "#edc97c18";
      g.lineWidth = 1.3;
      g.fill();
      g.stroke();
      g.setLineDash([]);
      for (const k of [-0.88, 0.88])
        trait(
          [
            [x, choisi.y + ry * k],
            [focus.x, focus.y + ry * k],
          ],
          "#d8b381a6",
          1,
          [5, 4],
        );
    }
    for (const f of formes) {
      if (f.i !== index || avance < 0.2) disque(f, f.i === index);
    }
    if (avance >= 0.2) {
      // Lignes des axes d'escalier vers les vrais points d'entrée et de sortie.
      for (const i of [index - 1, index + 1]) {
        if (i < 0 || i >= n) continue;
        const haut = i > index,
          station = haut ? actif().spine.at(-1) : actif().spine[0];
        const cible = projeter(formes[i], station);
        const axe = projeter(choisi, station);
        trait([cible, axe, projeter(focus, station)], haut ? "#ffca73" : "#77e4d4", 1.3, [5, 3]);
        cercle(...cible, 3.8, haut ? "#ffcb70" : "#73e8cd", "#0f2a35", 1.2);
      }
      g.save();
      g.shadowColor = "#051a26";
      g.shadowBlur = 14;
      g.shadowOffsetY = 6;
      disque(focus, true);
      g.restore();
      formes[index] = focus;
    } else if (!pans) {
      g.beginPath();
      g.ellipse(x, choisi.y + choisi.d * 0.55, r, ry, 0, 0, PI);
      g.strokeStyle = "#ffda91";
      g.lineWidth = max(3, choisi.d * 0.86);
      g.stroke();
    }
    const nom = $("nomVue"),
      dessus = focus.y > h * 0.55;
    const lx = limite(avance > 0.5 ? focus.x : w * 0.535, 80, w - (petit ? 51 : 76));
    const ly = limite(dessus ? focus.y - ry - (petit ? 52 : 63) : focus.y + ry + focus.d + 14, 6, h - 46);
    nom.style.left = lx + "px";
    nom.style.top = (avance > 0.8 ? ly : limite(haut - ry - 60, 4, h - 45)) + "px";
    nom.firstElementChild.textContent = label(actif());
    nom.lastElementChild.textContent = "z " + hauteur(actif());
    const hautLibre = index < n * 0.5;
    rosace(droite - (petit ? 22 : 34), hautLibre ? (petit ? 40 : 56) : h - (petit ? 38 : 56), petit ? 13 : 18);
  }

  let attente = false;
  function raf() {
    if (!attente) {
      attente = true;
      requestAnimationFrame(() => {
        attente = false;
        dessiner();
      });
    }
  }
  function variation() {
    $("espace").value = separation + " %";
    $("rotation").value = angle + "°";
    $("ecart").value = separation;
    $("angle").value = angle;
    $("ferme").setAttribute("aria-pressed", separation === 0);
    $("ouvert").setAttribute("aria-pressed", separation !== 0);
    $("aide").textContent = separation
      ? "Sélectionnez un niveau. Faites glisser la vue pour tourner."
      : "Volumes assemblés à l’échelle. Changez de niveau avec les numéros.";
    raf();
  }
  function choisir(i, ecrire = true) {
    index = limite(i, 0, n - 1);
    const q = actif();
    if (!dansAtlas && ecrire && location.hash !== "#" + q.key) {
      try {
        history.replaceState(null, "", "#" + q.key);
      } catch {
        location.hash = q.key;
      }
    }
    if (q.renvois) {
      $("interieur").textContent = "Plateau " + indice(A.etage) + " / " + q.name;
      $("renvois")?.remove();
      if (dansAtlas) {
        const envoyer = (commande) => window.parent.postMessage({ plan: q.key, commande }, "*");
        envoyer();
        if (q.renvois.length) {
          const liens = document.createElement("div");
          liens.className = "liens";
          liens.id = "renvois";
          for (const [action, texte] of q.renvois) {
            const b = document.createElement("button");
            b.type = "button";
            b.textContent = texte + " →";
            b.onclick = () => envoyer(action);
            liens.append(b);
          }
          $("parcours").after(liens);
        }
      }
    }
    document.title = "Aincrad · " + A.titre + " · " + label(q);
    $("niveau").textContent = label(q);
    $("sol").textContent = hauteur(q);
    $("hauteurN").textContent = metre(q.height);
    $("distance").textContent = metre(q.distance);
    $("descendre").disabled = index === 0;
    $("monter").disabled = index === n - 1;
    $("parcours").innerHTML = [q.stations[0], q.stations.at(-1)]
      .map((s, i) => {
        const [x, y, z] = s.point;
        return `<button type="button" title="Cadrer sur le plan"><b>${esc(s.name)}</b><small>x ${fr(x)} · y ${fr(y)} · z ${fr(z)}</small><span aria-hidden="true">⌖</span></button>`;
      })
      .join("");
    [...$("parcours").children].forEach((b, j) => {
      const [u, v] = j ? q.spine.at(-1) : q.spine[0];
      b.onclick = () => {
        zoom = 2.7;
        dx = (-(u - cx) * zoom) / U;
        dy = (-(v - cy) * zoom) / U;
        cadrer();
      };
    });
    zoom = 1;
    dx = dy = 0;
    carte(q);
    lien(q);
    variation();
  }
  $("angle").oninput = () => {
    angle = Number($("angle").value);
    variation();
  };
  $("ecart").oninput = () => {
    separation = Number($("ecart").value);
    variation();
  };
  $("ouvert").onclick = () => {
    separation = 90;
    variation();
  };
  $("ferme").onclick = () => {
    separation = 0;
    variation();
  };
  $("retablir").onclick = () => {
    separation = 90;
    angle = 35;
    variation();
    zoomer(1);
  };
  $("monter").onclick = () => choisir(index + 1);
  $("descendre").onclick = () => choisir(index - 1);
  $("plus").onclick = () => zoomer(zoom * 1.5);
  $("moins").onclick = () => zoomer(zoom / 1.5);
  $("ajuster").onclick = () => zoomer(1);
  $("chemin").onclick = () => {
    route = !route;
    $("chemin").setAttribute("aria-pressed", route);
    for (const key of textures.keys()) if (key.endsWith("*")) textures.delete(key);
    carte(actif());
    raf();
  };
  $("source").onclick = () => sources(actif());
  $("exporter").onclick = enregistrer;
  $("dossier").onclick = (e) => {
    if (e.target !== $("dossier")) return;
    const r = e.target.getBoundingClientRect();
    if (e.clientX < r.left || e.clientY < r.top || e.clientX > r.right || e.clientY > r.bottom)
      e.target.close();
  };
  function glisser(el, move, tap, ok = () => true) {
    let start;
    el.addEventListener("pointerdown", (e) => {
      if (start || e.button !== 0 || !ok()) return;
      start = { id: e.pointerId, x: e.clientX, y: e.clientY, a: angle, dx, dy, moved: false };
      el.setPointerCapture(e.pointerId);
    });
    el.addEventListener("pointermove", (e) => {
      if (start?.id !== e.pointerId) return;
      const u = e.clientX - start.x,
        v = e.clientY - start.y;
      if (!start.moved && hypot(u, v) < 4) return;
      start.moved = true;
      move(start, u, v);
    });
    el.addEventListener("pointerup", (e) => {
      if (start?.id !== e.pointerId) return;
      const r = el.getBoundingClientRect();
      if (!start.moved && tap) tap(e.clientX - r.left, e.clientY - r.top);
      start = null;
    });
    el.addEventListener("lostpointercapture", (e) => {
      if (start?.id === e.pointerId) start = null;
    });
  }
  glisser(
    canvas,
    (s, x) => {
      angle = ((round(s.a + (x * 300) / W) % 360) + 360) % 360;
      variation();
    },
    (x, y) => {
      if (separation < 8) return;
      const candidats = formes.filter((f) => hypot((x - f.x) / f.r, (y - f.y) / (f.r * pente)) <= 1.06);
      const cible = candidats.find((f) => f.i === index) || candidats.at(-1);
      if (cible) choisir(cible.i);
    },
  );
  const taille = () => min($("plan").clientWidth, $("plan").clientHeight) / 350;
  glisser(
    $("plan"),
    (s, x, y) => {
      dx = s.dx + x / taille();
      dy = s.dy + y / taille();
      cadrer();
    },
    null,
    () => zoom > 1,
  );
  $("plan").addEventListener(
    "wheel",
    (e) => {
      if (e.ctrlKey || e.metaKey || !e.deltaY) return;
      if ((zoom === 1 && e.deltaY > 0) || (zoom === 5 && e.deltaY < 0)) return;
      e.preventDefault();
      const b = $("plan").getBoundingClientRect();
      zoomer(
        zoom * (e.deltaY > 0 ? 0.8 : 1.25),
        (e.clientX - b.left - b.width / 2) / taille(),
        (e.clientY - b.top - b.height / 2) / taille(),
      );
    },
    { passive: false },
  );
  window.addEventListener("keydown", (e) => {
    if (
      e.defaultPrevented ||
      e.metaKey ||
      e.ctrlKey ||
      e.altKey ||
      $("dossier").open ||
      e.target.tagName === "INPUT"
    )
      return;
    const actions = {
      ArrowUp: () => choisir(index + 1),
      ArrowDown: () => choisir(index - 1),
      Home: () => choisir(0),
      End: () => choisir(n - 1),
      "+": () => zoomer(zoom * 1.5),
      "-": () => zoomer(zoom / 1.5),
      0: () => zoomer(1),
    };
    if (Object.hasOwn(actions, e.key)) {
      e.preventDefault();
      actions[e.key]();
    }
  });
  window.addEventListener("hashchange", () => choisir(max(0, hash()), false));
  new ResizeObserver(raf).observe(canvas);
  choisir(max(0, hash()), false);
})();
