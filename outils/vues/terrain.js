// Étude métrique du terrain. Les multiplicateurs agissent uniquement sur la projection.
(async () => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const { abs, min, max, round, hypot, sin, cos, PI } = Math;
  const clamp = (v, a, b) => min(b, max(a, v));
  const fr = (n, k = 1) => Number(n).toLocaleString("fr-FR", { maximumFractionDigits: k });
  const m = (n, k = 1) => fr(n, k) + " m";
  const distance = (n) => (n >= 1000 ? fr(n / 1000, 2) + " km" : m(n, 0));
  const esc = (s) =>
    String(s).replace(
      /[&<>"']/g,
      (k) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&apos;" })[k],
    );
  const d = JSON.parse($("terrain").textContent);
  const g = TERRAIN.ouvrir(d),
    R = g.r,
    sol = g.altitude;
  const fiche = new Map(d.lieux.map((q) => [q.id, q])),
    premier = fiche.get("plateau");
  const lieuDepart = cibleInitiale().replace(/^terrain-/, "");
  const ordres = { o: "Œuvre officielle", f: "Apport de lecteurs", x: "Projet" };
  const tableau = $("profil"),
    graph = $("annotations"),
    fond = $("rendu");
  const gl = fond.getContext("webgl2", { alpha: true, antialias: true, preserveDrawingBuffer: false });
  const image = new Image();
  image.src = "data:image/jpeg;base64," + d.fond;
  const initial = () => ({ cap: 8, pente: 42, amplitude: 10, cx: 0, cy: 8, cz: 0, zoom: 1, couleurs: false });
  let etat = initial(),
    cible = premier,
    ligne,
    curseur = null,
    cam,
    repers = [],
    mesh,
    apercu,
    rendu,
    retard,
    soutien;
  const ecran = (v) => max(1, min(2, window.devicePixelRatio || 1)) * v;
  const pleine = () => mesh || (mesh = TERRAIN.mailler(g));
  const reduite = () =>
    apercu || (apercu = TERRAIN.mailler(g, (g.n - 1) % 8 === 0 ? 4 : (g.n - 1) % 4 === 0 ? 2 : 1));
  function taille(c) {
    const w = c.clientWidth,
      h = c.clientHeight;
    const x = round(ecran(w)),
      y = round(ecran(h));
    if (x > 0 && y > 0 && (c.width !== x || c.height !== y)) {
      c.width = x;
      c.height = y;
    }
    return { w, h };
  }
  const crayon = (c) => {
    const { w, h } = taille(c),
      ctx = c.getContext("2d");
    ctx.setTransform(c.width / w, 0, 0, c.height / h, 0, 0);
    ctx.clearRect(0, 0, w, h);
    return [ctx, w, h];
  };
  function mesure(x, y) {
    const xS = abs(x) < 0.005 ? 0 : x,
      yS = abs(y) < 0.005 ? 0 : y;
    return [
      [xS < 0 ? "Ouest" : "Est", m(abs(xS), 1)],
      [yS < 0 ? "Nord" : "Sud", m(abs(yS), 1)],
      ["Altitude", m(sol(x, y), 2)],
    ];
  }
  function orienter() {
    ligne = TERRAIN.section(g, cible, +$("coupe").value, +$("portee").value);
    curseur = null;
    $("longueur").textContent = distance(ligne.b - ligne.a) + " à plat";
    coupe();
  }
  function choix(q, centrer = false) {
    cible = q;
    const general = q.id === "plateau";
    const arbitraire = !q.id;
    const select = $("lieu");
    $("libre").hidden = !arbitraire;
    select.value = q.id || "";
    $("objet").textContent = q.titre;
    $("origine").textContent = general
      ? "Terrain proposé · échelle du plan"
      : arbitraire
        ? "Relevé de projet"
        : ordres[q.genre] + " · position proposée";
    const mesures = general
      ? [
          ["Minimum", m(d.mnt.minimum, 2)],
          ["Maximum", m(d.mnt.maximum, 2)],
          ["Écart", m(d.mnt.maximum - d.mnt.minimum, 2)],
        ]
      : mesure(q.x, q.y);
    $("mesures").innerHTML = mesures.map(([nom, v]) => `<div><small>${nom}</small><b>${v}</b></div>`).join("");
    $("renvoi").disabled = arbitraire;
    $("renvoi").textContent = general ? "Carte du plateau ↗" : "Fiche sur la carte ↗";
    $("aide").textContent = general
      ? "Cliquez sur le sol ou choisissez un repère. La coupe suit la surface sans descendre dans les galeries."
      : arbitraire
        ? "Point relevé par interpolation sur la grille. La coupe passe par ce point."
        : "Altitude de la surface au repère. Les ouvrages et les passages souterrains gardent leurs propres niveaux.";
    if (!dansAtlas) {
      const dansDepot = /\/docs\/atelier\/[^/]+\/[^/]+\.html$/i.test(location.pathname);
      $("carte").href = dansDepot
        ? `../../cartes/${encodeURIComponent(d.edition)}/index.html#${encodeURIComponent(q.id || "plateau")}`
        : d.registre;
      $("carte").textContent = dansDepot ? "Plan dans l’atlas ↗" : "Données sur GitHub ↗";
      if (!dansDepot) $("renvoi").textContent = "Données sur GitHub ↗";
    }
    orienter();
    if (centrer) cadre();
    else solliciter();
  }
  function cadre() {
    if (cible.id === "plateau") {
      retablir();
      return;
    }
    etat.cx = cible.x;
    etat.cz = cible.y;
    etat.cy = sol(cible.x, cible.y);
    etat.zoom = max(3.35, etat.zoom);
    solliciter();
  }
  function retablir() {
    const couleurs = etat.couleurs;
    etat = initial();
    etat.couleurs = couleurs;
    if (!rendu) {
      etat.amplitude = 1;
      etat.pente = 90;
    }
    solliciter();
  }
  function coupe() {
    if (!ligne || !tableau.clientWidth) return;
    const [ctx, w, h] = crayon(tableau);
    const a = 40,
      b = w - 14,
      haut = 16,
      bas = h - 25;
    const { mini, maxi, points: p } = ligne,
      l = ligne.b - ligne.a;
    const x = (t) => a + (t / max(0.001, l)) * (b - a);
    let saut = maxi - mini > 30 ? 10 : maxi - mini > 11 ? 5 : maxi - mini > 4 ? 2 : 1;
    let solMin = Math.floor((mini - 0.06) / saut) * saut,
      solMax = Math.ceil((maxi + 0.06) / saut) * saut;
    if (solMax - solMin < 2 * saut) {
      solMax += saut;
      solMin -= saut;
    }
    const y = (z) => bas - ((z - solMin) / (solMax - solMin)) * (bas - haut);
    ctx.font = "11px Segoe UI, sans-serif";
    ctx.textAlign = "right";
    ctx.textBaseline = "middle";
    if ((bas - haut) / ((solMax - solMin) / saut) < 15) saut *= 2;
    for (let z = solMin; z <= solMax; z += saut) {
      ctx.fillStyle = "#476267";
      ctx.fillText(fr(z), a - 8, y(z));
      ctx.beginPath();
      ctx.moveTo(a, y(z));
      ctx.lineTo(b, y(z));
      ctx.strokeStyle = z === 0 ? "#a9b5a4" : "#d4dacd";
      ctx.lineWidth = 1;
      ctx.stroke();
    }
    const courbe = new Path2D();
    for (let i = 0; i < p.length; i++) {
      const q = p[i];
      courbe[i ? "lineTo" : "moveTo"](x(q.distance), y(q.altitude));
    }
    const surface = new Path2D(courbe);
    surface.lineTo(b, bas);
    surface.lineTo(a, bas);
    surface.closePath();
    const fond = ctx.createLinearGradient(0, haut, 0, bas);
    fond.addColorStop(0, "#27736b");
    fond.addColorStop(1, "#b7d2ab");
    ctx.fillStyle = fond;
    ctx.fill(surface);
    ctx.strokeStyle = "#0d5758";
    ctx.lineWidth = 1.6;
    ctx.stroke(courbe);
    const idx = curseur ?? p.findIndex((q) => abs(q.distance + ligne.a) < 1e-6);
    const v = p[idx < 0 ? 0 : idx],
      sx = x(v.distance),
      sy = y(v.altitude);
    if (curseur !== null) {
      ctx.strokeStyle = "#39656c";
      ctx.setLineDash([3, 3]);
      ctx.beginPath();
      ctx.moveTo(x(-ligne.a), haut);
      ctx.lineTo(x(-ligne.a), bas);
      ctx.stroke();
      ctx.setLineDash([]);
    }
    ctx.strokeStyle = "#ab532c";
    ctx.beginPath();
    ctx.moveTo(sx, haut);
    ctx.lineTo(sx, bas + 3);
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(sx, sy, 4.2, 0, 2 * PI);
    ctx.fillStyle = "#d87642";
    ctx.fill();
    ctx.strokeStyle = "#fff6cf";
    ctx.stroke();
    ctx.font = "11px Segoe UI, sans-serif";
    ctx.fillStyle = "#415d66";
    ctx.textAlign = "left";
    ctx.fillText("A · 0", a, bas + 14);
    ctx.textAlign = "right";
    ctx.fillText(distance(l) + " · B", b, bas + 14);
    ctx.textAlign = "center";
    ctx.fillText("m", 13, haut);
    $("lecture").textContent = m(v.altitude, 2) + " à " + distance(v.distance) + " de A";
  }
  tableau.addEventListener("pointermove", (e) => {
    const r = tableau.getBoundingClientRect();
    const t = clamp((e.clientX - r.left - 40) / (r.width - 54), 0, 1);
    curseur = round(t * (ligne.points.length - 1));
    coupe();
    annotations();
  });
  tableau.addEventListener("pointerleave", () => {
    curseur = null;
    coupe();
    annotations();
  });
  function enregistrer(bytes, type, nom) {
    const url = URL.createObjectURL(new Blob([bytes], { type })),
      a = document.createElement("a");
    a.href = url;
    a.download = nom;
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 4000);
  }
  $("csv").onclick = () => {
    const csv = ["distance_depuis_A_m,est_m,sud_m,altitude_m"];
    for (const p of ligne.points)
      csv.push([p.distance, p.est, p.sud, p.altitude].map((v) => v.toFixed(5)).join(","));
    enregistrer(
      csv.join("\r\n") + "\r\n",
      "text/csv;charset=utf-8",
      `Aincrad-${d.edition}-coupe-${cible.id || "libre"}.csv`,
    );
  };
  $("exporter").onclick = () => {
    $("exporter").disabled = true;
    try {
      enregistrer(TERRAIN.exporter(g, pleine()), "model/gltf-binary", `Aincrad-${d.edition}-terrain.glb`);
    } finally {
      $("exporter").disabled = false;
    }
  };
  $("source").onclick = () => {
    const q = cible,
      codes = [...(q.preuves || []).map((k) => "L" + String(k).padStart(3, "0")), ...(q.fans || [])];
    $("sources").innerHTML =
      `<small>${esc(d.edition)} · Terrain proposé</small><h2 id="titreDossier">${esc(q.titre)}</h2>
  ${q.fait ? `<h3>Appui du motif</h3><p>${esc(q.fait)}</p>` : ""}
  ${q.lecture ? `<h3>Apport de lecteurs</h3><p>${esc(q.lecture)}</p>` : ""}
  ${codes.length ? `<p><strong>${codes.map(esc).join(" · ")}</strong></p>` : ""}
  ${q.choix ? `<h3>Décision du dessin</h3><p>${esc(q.choix)}</p>` : ""}
  <h3>Surface et coupe</h3><p>Le relief est une interprétation. La grille de ${m(g.pas)} est triangulée jusqu’au bord du disque. Le paysage est peint sur cette seule surface. Bâtiments, frondaisons, ponts et galeries n’ont pas de volume dans ce fichier.</p>
  <p>Les points de coupe utilisent la hauteur interpolée du plan, tous les ${m(g.pas / 2)} au plus. Une facette plane peut en différer entre deux nœuds. La ligne superposée sert de guide, même derrière une crête.</p>
  <h3>Import du terrain</h3><p>Le GLB garde les hauteurs de projet à leur échelle de travail. X est, Y haut, Z sud. Origine horizontale au centre du disque. Le CSV suit la coupe de A vers B en mètres. L’agrandissement vertical et la couleur de la vue n’entrent pas dans ces fichiers.</p>
  <p><a target="_blank" rel="noopener" href="${esc(d.registre)}">Registre des mesures et des sources ↗</a></p>`;
    $("dossier").showModal();
    $("dossier").scrollTop = 0;
  };

  function annotations() {
    if (!cam || !ligne) return;
    const [ctx, w, h] = crayon(graph);
    const position = (q) => cam.point(q.est, q.altitude, q.sud);
    const marque = (a, b, t, c) => {
      ctx.beginPath();
      ctx.arc(a, b, t, 0, 2 * PI);
      ctx.fillStyle = c;
      ctx.fill();
      ctx.strokeStyle = "#102e39";
      ctx.lineWidth = 1.6;
      ctx.stroke();
    };
    if (!rendu) {
      const [x, y] = cam.point(0, 0, 0),
        l = d.largeur * etat.echelle;
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate((etat.cap * PI) / 180);
      ctx.beginPath();
      ctx.arc(0, 0, R * etat.echelle, 0, PI * 2);
      ctx.clip();
      ctx.drawImage(image, -l / 2, -l / 2, l, l);
      ctx.restore();
    }
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    if ($("fil").checked) {
      const p = ligne.points;
      const chemin = new Path2D();
      p.forEach((q, i) => chemin[i ? "lineTo" : "moveTo"](...position(q)));
      for (const [ep, c] of [
        [3.5, "#072538bb"],
        [1.65, "#ffdf95"],
      ]) {
        ctx.lineWidth = ep;
        ctx.strokeStyle = c;
        ctx.stroke(chemin);
      }
      for (const [v, k] of [
        [p[0], "A"],
        [p.at(-1), "B"],
      ]) {
        const [x, y] = position(v);
        marque(x, y, 10, "#f8d48f");
        ctx.font = "bold 12px Arial";
        ctx.fillStyle = "#132b34";
        ctx.fillText(k, x, y + 0.5);
      }
      if (curseur !== null) marque(...position(p[curseur]), 6, "#fff");
    }
    repers = [];
    const obstacles = [];
    const noms = $("noms").checked;
    const ordre = [
      cible,
      ...d.lieux.filter((q) => q.id !== cible.id && q.id !== "plateau" && q.min <= etat.zoom * 1.1),
    ];
    for (const q of ordre) {
      const focus = q === cible;
      if (q.id === "plateau" || (!focus && !noms)) continue;
      const [x, y] = cam.point(q.x, sol(q.x, q.y), q.y);
      if (x < 3 || x > w - 3 || y < 3 || y > h - 3) continue;
      if (!focus && w < 580 && !["tour", "cite", "horunka", "lacs", "tolbana"].includes(q.id)) continue;
      const type = q.genre || "x";
      const text = q.titre;
      ctx.font = focus ? "bold 14px Georgia" : "600 12px Segoe UI, sans-serif";
      const l = ctx.measureText(text).width + 16;
      const x0 = clamp(x - l / 2, 4, w - l - 4),
        y0 = y < 40 ? y + 11 : y - 33;
      if (!focus && obstacles.some(([a, b, c]) => x0 < c + 9 && x0 + l > a - 9 && abs(y0 - b) < 38)) continue;
      if (!focus && ((x0 + l > w - 100 && y0 > h - 242) || (x0 < 245 && (y0 > h - 84 || y0 < 75)))) continue;
      obstacles.push([x0, y0, x0 + l]);
      ctx.fillStyle = focus ? "#ffedbc" : "#082131e0";
      ctx.beginPath();
      ctx.roundRect(x0, y0, l, 23, 4);
      ctx.fill();
      ctx.fillStyle = focus ? "#122e3c" : "#fff7dd";
      ctx.fillText(text, x0 + l / 2, y0 + 12);
      marque(x, y, focus ? 6 : 4, { o: "#60dec8", f: "#d0a6ff", x: "#f0b755" }[type]);
      repers.push({ q, x, y, x0, y0, l });
    }
    const span = 90 / etat.echelle,
      unite = 10 ** Math.floor(Math.log10(span));
    const dist = unite * [5, 2, 1].find((k) => k * unite <= span);
    const a = 20,
      b = a + dist * etat.echelle;
    ctx.lineWidth = 1.5;
    ctx.strokeStyle = ctx.fillStyle = "#fff6dc";
    ctx.font = "12px Segoe UI,sans-serif";
    ctx.shadowColor = "#092032";
    ctx.shadowBlur = 4;
    if (etat.couleurs) ctx.translate(0, 55);
    ctx.fillText(distance(dist), (a + b) / 2, 19);
    ctx.beginPath();
    ctx.moveTo(a, 28);
    ctx.lineTo(a, 33);
    ctx.lineTo(b, 33);
    ctx.lineTo(b, 28);
    ctx.stroke();
    ctx.shadowBlur = 0;
  }
  function dessiner(fin = false) {
    const { w, h } = taille(fond);
    if (!w || !h) return;
    etat.largeur = w;
    etat.hauteur = h;
    etat.rayon = R;
    etat.echelle = (min(w * 0.9, h * min(1.12, 0.87 / sin((etat.pente * PI) / 180))) / (2 * R)) * etat.zoom;
    cam = vueTerrain.reperer(etat);
    if (rendu) rendu(cam, fin ? pleine() : reduite(), etat);
    annotations();
    $("deg").value = round(etat.cap) + "°";
    $("angle").value = round(etat.cap);
    $("degP").value = round(etat.pente) + "°";
    $("pente").value = round(etat.pente);
    $("amp").value = $("facteur").textContent = "× " + etat.amplitude;
    $("relief").value = etat.amplitude;
    $("vrai").setAttribute("aria-pressed", etat.amplitude === 1);
    $("rampe").hidden = !etat.couleurs;
    $("paysage").setAttribute("aria-pressed", !etat.couleurs);
    $("altitudes").setAttribute("aria-pressed", etat.couleurs);
    $("aiguille").style.transform = "rotate(" + etat.cap + "deg)";
  }
  function solliciter() {
    if (soutien) return;
    soutien = requestAnimationFrame(() => {
      soutien = 0;
      clearTimeout(retard);
      dessiner();
      if (rendu) retard = setTimeout(() => dessiner(true), 165);
    });
  }
  function inspecter(x, y) {
    const hit = repers.find(
      (p) => hypot(x - p.x, y - p.y) < 10 || (x >= p.x0 && x <= p.x0 + p.l && y >= p.y0 && y <= p.y0 + 23),
    );
    if (hit) return choix(hit.q);
    // Chercher la première intersection depuis l’observateur, même quand les hauteurs sont amplifiées.
    let a = d.mnt.maximum + 1;
    const pas = min(1, (g.pas * cam.i) / (max(0.001, cam.j) * etat.amplitude));
    const diff = (h) => sol(...cam.sol(x, y, h)) - h;
    for (let b = a - pas; b >= d.mnt.minimum - pas; b -= pas) {
      if (diff(b) >= 0) {
        for (let j = 0; j < 20; j++) {
          const milieu = (a + b) / 2;
          if (diff(milieu) >= 0) b = milieu;
          else a = milieu;
        }
        const [est, sud] = cam.sol(x, y, b);
        return choix({ id: "", titre: "Point du terrain", x: est, y: sud, genre: "x" });
      }
      a = b;
    }
  }
  function zoom(f) {
    etat.zoom = clamp(etat.zoom * f, 0.7, 14);
    solliciter();
  }
  const doigts = new Map();
  let glisse, pince;
  const ecart = () => {
    const [a, b] = doigts.values();
    return max(2, hypot(a[0] - b[0], a[1] - b[1]));
  };
  graph.onpointerdown = (e) => {
    graph.setPointerCapture(e.pointerId);
    doigts.set(e.pointerId, [e.clientX, e.clientY]);
    if (doigts.size > 1) {
      pince = [ecart(), etat.zoom];
      glisse = null;
      return;
    }
    glisse = {
      x: e.clientX,
      y: e.clientY,
      cap: etat.cap,
      b: etat.pente,
      cam,
      pan: e.shiftKey || e.button !== 0,
      bouge: false,
    };
  };
  graph.oncontextmenu = (e) => e.preventDefault();
  graph.onpointermove = (e) => {
    if (!doigts.has(e.pointerId)) return;
    doigts.set(e.pointerId, [e.clientX, e.clientY]);
    if (doigts.size > 1 && pince) {
      etat.zoom = clamp((pince[1] * ecart()) / pince[0], 0.7, 14);
      solliciter();
      return;
    }
    if (!glisse) return;
    const dx = e.clientX - glisse.x,
      dy = e.clientY - glisse.y;
    if (!glisse.bouge && hypot(dx, dy) < 4) return;
    glisse.bouge = true;
    if (glisse.pan) {
      const [x, y] = glisse.cam.sol(etat.largeur / 2 - dx, etat.hauteur / 2 - dy);
      etat.cx = clamp(x, -R, R);
      etat.cz = clamp(y, -R, R);
    } else {
      etat.cap = (glisse.cap - (((dx * 240) / etat.largeur) % 360) + 360) % 360;
      if (rendu) etat.pente = clamp(glisse.b + (dy * 120) / etat.hauteur, 12, 90);
    }
    solliciter();
  };
  for (const ev of ["pointerup", "pointercancel", "lostpointercapture"])
    graph.addEventListener(ev, (e) => {
      if (!doigts.delete(e.pointerId)) return;
      if (glisse && !glisse.bouge && ev === "pointerup") inspecter(e.offsetX, e.offsetY);
      glisse = pince = null;
    });
  graph.addEventListener(
    "wheel",
    (e) => {
      if (!e.ctrlKey && !e.metaKey) {
        e.preventDefault();
        zoom(e.deltaY < 0 ? 1.18 : 1 / 1.18);
      }
    },
    { passive: false },
  );
  $("plus").onclick = () => zoom(1.4);
  $("moins").onclick = () => zoom(1 / 1.4);
  $("vrai").onclick = () => {
    etat.amplitude = 1;
    solliciter();
  };
  $("retablir").onclick = retablir;
  $("centrer").onclick = cadre;
  $("boussole").onclick = () => {
    etat.cap = 0;
    solliciter();
  };
  $("paysage").onclick = () => {
    etat.couleurs = false;
    solliciter();
  };
  $("altitudes").onclick = () => {
    etat.couleurs = true;
    solliciter();
  };
  for (const [id, k] of [
    ["pente", "pente"],
    ["angle", "cap"],
    ["relief", "amplitude"],
  ])
    $(id).oninput = () => {
      etat[k] = +$(id).value;
      solliciter();
    };
  for (const id of ["fil", "noms"]) $(id).onchange = annotations;
  for (const id of ["portee", "coupe"])
    $(id).onchange = () => {
      orienter();
      annotations();
    };
  $("renvoi").onclick = () => {
    if (dansAtlas && cible.id) window.parent.postMessage({ type: "aincrad:fiche", id: cible.id }, "*");
    else $("carte").click();
  };
  $("titre").textContent = d.titre;
  $("edition").textContent = "Atelier / Plateau " + String(d.etage).padStart(2, "0");
  $("diametre").textContent = distance(2 * R);
  $("pas").textContent = m(g.pas);
  $("bornes").innerHTML = `<span>${m(d.mnt.minimum)}</span><span>${m(d.mnt.maximum)}</span>`;
  $("avertissement").innerHTML =
    "<b>Export en mètres, à l’échelle.</b> L’amplification des hauteurs concerne la vue. La texture représente les toits et les arbres. Seul le terrain est en volume.";
  const libre = new Option("Point libre", "");
  libre.id = "libre";
  libre.disabled = true;
  $("lieu").add(libre);
  for (const q of [
    premier,
    ...d.lieux.filter((q) => q !== premier).sort((a, b) => a.titre.localeCompare(b.titre, "fr")),
  ])
    $("lieu").add(new Option(q.titre, q.id));
  $("lieu").onchange = () => choix(fiche.get($("lieu").value), true);
  function demarrer() {
    rendu = gl && !gl.isContextLost() ? vueTerrain.creer(gl, g, image) : null;
    $("sansgl").hidden = !!rendu;
    for (const i of ["pente", "relief", "vrai", "altitudes"]) $(i).disabled = !rendu;
    if (!rendu) {
      etat.pente = 90;
      etat.amplitude = 1;
      etat.couleurs = false;
    }
    solliciter();
  }
  await image.decode();
  fond.addEventListener("webglcontextlost", (e) => {
    e.preventDefault();
    demarrer();
  });
  fond.addEventListener("webglcontextrestored", demarrer);
  demarrer();
  choix(fiche.get(lieuDepart) || premier, fiche.has(lieuDepart) && lieuDepart !== "plateau");
  $("chargement").hidden = true;
  new ResizeObserver(() => {
    coupe();
    solliciter();
  }).observe(graph);
  new ResizeObserver(coupe).observe(tableau);
})().catch((e) => {
  document.getElementById("chargement").textContent = "Impossible de charger le terrain.";
  console.error(e);
});
