// Lecteur entièrement local. Les liens externes documentaires s’ouvrent uniquement à la demande.
(() => {
  "use strict";
  const A = window.ATLAS,
    coupes = coupesPlateau(A),
    { images, routes, names, sourceLabel, qualite } = contenuAtlas(A);
  const $ = (id) => document.getElementById(id);
  const dom = {
    panel: $("panel"),
    box: $("content"),
    modal: $("modal"),
    dialog: $("dialog"),
    light: $("lightbox"),
    legend: $("legend"),
    measure: $("measure"),
    head: $("head"),
  };
  const L = Object.fromEntries(A.lieux.map((x) => [x.id, x]));
  const P = Object.fromEntries(A.pistes.map((x) => [x.id, x]));
  const book = "https://github.com/goldaj/aincrad/blob/main/";
  const esc = (s) =>
    String(s ?? "").replace(
      /[<>"'&]/g,
      (k) => ({ "<": "&lt;", ">": "&gt;", "&": "&amp;", "'": "&#39;", '"': "&quot;" })[k],
    );
  const plain = (s) =>
    String(s || "")
      .normalize("NFD")
      .replace(/\p{Diacritic}/gu, "")
      .toLowerCase()
      .replace(/[-’'.:]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  const num = (n, d = 0) => Number(n).toLocaleString("fr-FR", { maximumFractionDigits: d });
  const meters = (n) => (n >= 1000 ? num(n / 1000, 2) + " km" : num(n, n < 100 ? 1 : 0) + " m");
  const xy = (x, y) =>
    (x < 0 ? "O " : "E ") + num(Math.abs(x)) + " m  ·  " + (y > 0 ? "S " : "N ") + num(Math.abs(y)) + " m";
  const src = (f) => window.COMPACT?.[f] || f;
  const icon = (id) => `<svg aria-hidden="true" class="glyph"><use href="#i-${id}"/></svg>`;
  const tag = (g) => `<i class="sig ${g}"></i>`;
  const btn = (a, t, i = "", v = "", c = "") =>
    `<button class="btn ${c}" data-act="${a}" data-id="${esc(v)}">${i ? icon(i) : ""}${esc(t)}</button>`;
  const atelier = window.atelierAincrad(btn, (id) => {
    if (!Object.hasOwn(L, id)) return;
    hideDialog(false);
    s.mode = "map";
    s.highlight = null;
    select(id);
  });
  const go = (id, label, clas = "primary", ico = "aim") => btn("go", label, ico, id, clas);
  const ext = (url, t) =>
    `<a href="${esc(url.startsWith("https://") ? url : book + url)}" target="_blank" rel="noopener noreferrer">${esc(t)} ↗</a>`;
  const rule = (t) => `<h3 class="caps rule">${esc(t)}</h3>`;
  const eye = (g, title, txt, cls = "") =>
    `<section class="fact ${g} ${cls}"><h3>${tag(g)}${esc(title)}</h3>${txt}</section>`;
  const miniature = (v) => {
    const code = v.slice(0, -1),
      k = +v.slice(-1);
    return `<span class="view"><img class="${k % 2 ? "right" : ""} ${k > 1 ? "low" : ""}" alt="${esc(images[v][0])}" src="${src("vues/" + code + ".webp")}" draggable="false"></span>`;
  };
  const cover = (v, caption = "Étude de décor · interprétation") =>
    `<figure class="hero"><button data-act="picture" data-id="${v}" aria-label="Agrandir · ${esc(images[v][0])}">${miniature(v)}<span class="caption">${esc(caption)}</span><i class="magnify">${icon("full")}</i></button></figure>`;
  const refBtn = (id, label, c = "") =>
    `<button class="ref ${c}" data-act="ref" data-id="${esc(id)}">${esc(label)}</button>`;
  const lectId = (k) => "L" + String(k).padStart(3, "0");
  const sources = (ids) =>
    `<div class="pills">${ids.map((i) => refBtn(lectId(i), sourceLabel(i), i >= 49 ? "f" : A.lectures[i - 1].usage !== "Description ou localisation" ? "caution" : "")).join("")}</div>`;
  const jump = (id, desc, withImg = false) =>
    `<button class="jump" data-act="go" data-id="${id}">${withImg ? miniature(L[id].vue) : tag(L[id].genre)}<span>${esc(L[id].titre)}${desc ? "<small>" + esc(desc) + "</small>" : ""}</span>${icon("arrow")}</button>`;
  const isSmall = () => getComputedStyle($("grip")).display !== "none";
  const qurl = () => location.hash.slice(1).split(":");
  const state = {
    inside: null,
    station: null,
    backRoute: "",
    trace: true,
    survey: null,
    mode: "map",
    selected: "plateau",
    layers: { o: true, f: true, x: true },
    names: true,
    clicked: null,
    sunset: false,
    score: 0,
    opacity: 0.58,
    route: "all",
    highlight: null,
    measuring: false,
    points: [],
    grid: false,
    readOnly: false,
    curves: true,
    level: 0.58,
  };
  const s = state;
  let timer = 0,
    light = "",
    activePage = "",
    story = [],
    documentMode = "lectures";
  function toast(message) {
    clearTimeout(timer);
    const box = $("toast");
    box.hidden = false;
    box.textContent = message;
    timer = setTimeout(() => {
      box.hidden = true;
    }, 3100);
  }
  const inDialog = () => dom.dialog.open || dom.light.open || atelier.actif();
  const releves = relever(A, s, {
    num,
    xy,
    btn,
    icon,
    esc,
    tag,
    alt: RELIEF.alt,
    visible: (q) => visible(q),
  });
  const map = creerCarte(A, state, {
    releves,
    pointObject,
    toast,
    select,
    addPoint,
    coupes,
    spot,
    src,
    nameOf: qualite,
    xy,
    meters,
    routes,
    num,
    busy: inDialog,
  });
  const visible = (x) => map.enabled(x);
  function nav(id, replace = false) {
    if (!id) return;
    let v = id === "plateau" ? "" : "#" + id;
    if (location.hash === v) return;
    try {
      history[replace ? "replaceState" : "pushState"](null, "", location.pathname + location.search + v);
    } catch {
      try {
        location.hash = v;
      } catch {}
    }
  }
  function select(id, focus = true, point = null, history = true, now = false) {
    if (s.inside) {
      s.inside = null;
      s.station = null;
      s.points = [];
      s.measuring = false;
    }
    let a = L[id];
    if (!a) return;
    if (s.mode === "plot") s.mode = "map";
    if (focus) {
      if (!visible(a)) {
        s.layers[a.genre] = true;
        s.readOnly = false;
        toast("Réactivation du calque · " + names[a.genre]);
      }
      if (s.mode === "route" && (!s.route || !routes[s.route]?.steps.includes(id))) s.mode = "map";
      if (isSmall()) document.body.classList.remove("expanded");
      if (history) nav(id);
    }
    s.selected = id;
    s.clicked = point;
    s.highlight = null;
    if (s.mode === "route" && s.route !== "all" && routes[s.route].steps.includes(id)) s.highlight = id;
    if (s.mode === "route" && !s.highlight && id !== "plateau") s.mode = "map";
    if (s.mode === "route" && s.route === "all") s.mode = "map";
    if (s.mode === "conf" || s.mode === "height") s.inspect = true;
    if (focus) map.look(a.x, a.y, a.z, now);
    else if (history && id !== "plateau") nav(id, true);
    if (!focus && id === "plateau" && history) nav("plateau", true);
    render();
  }
  function home() {
    s.clicked = null;
    s.measuring = false;
    s.points = [];
    s.highlight = null;
    s.route = "all";
    s.mode = "map";
    document.body.classList.remove("expanded");
    select("plateau", true);
  }
  function changeMode(mode) {
    if (s.inside) {
      let ref = s.inside.origin;
      s.inside = null;
      s.points = [];
      s.measuring = false;
      select(ref, true, null, false, true);
    }
    s.mode = mode;
    if (mode === "height" && !s.layers.x) {
      s.layers.x = true;
      toast("Le relief est une extrapolation du projet.");
    }
    if (mode === "route") {
      route("all");
      return;
    }
    if (mode === "map") {
      s.inspect = false;
      if (s.selected) nav(s.selected, true);
    } else if (mode === "conf" || mode === "height") {
      s.inspect = false;
      nav("mode:" + mode, true);
    }
    render();
  }
  function layer(k) {
    s.layers[k] = !s.layers[k];
    $("toast").hidden = true;
    if (!Object.values(s.layers).some(Boolean)) {
      s.layers[k] = true;
      toast("Gardez au moins une provenance visible.");
      return;
    }
    if (!s.layers.x && ["height", "plot"].includes(s.mode)) {
      s.mode = "map";
      nav(s.selected, true);
    }
    if (s.selected !== "plateau" && !visible(L[s.selected])) {
      s.selected = "plateau";
      s.clicked = null;
      nav("plateau", true);
    }
    if (s.mode === "route" && (!s.layers.o || !s.layers.x)) {
      s.mode = "map";
      s.highlight = null;
    }
    if (!s.layers.x && k === "x") toast("Schéma de relations · positions indicatives, fond retiré");
    render();
  }
  function selectPointText() {
    const a = L[s.selected],
      pt = s.clicked || [a.x, a.y];
    return `<div class="toolline"><span>${s.clicked ? "Point visé · " : ""}${xy(...pt)}</span><button class="text" data-act="center">${icon("aim")} Cadrer</button></div>`;
  }
  function sync() {
    for (let n of document.querySelectorAll("[data-layer]"))
      n.setAttribute("aria-pressed", String(s.layers[n.dataset.layer]));
    for (let n of document.querySelectorAll("[data-mode]"))
      n.setAttribute("aria-pressed", String(n.dataset.mode === s.mode));
    for (let [k, d] of Object.entries({
      ruler: s.measuring,
      survey: s.mode === "plot",
      names: s.names,
      full: document.body.classList.contains("large"),
      sunset: s.sunset,
    })) {
      let el = document.querySelector('[data-act="' + k + '"]');
      el?.setAttribute("aria-pressed", String(d));
    }
    $("note").textContent = !s.layers.x
      ? "Schéma · positions proposées"
      : s.sunset
        ? "Lumière proposée · couchant"
        : s.mode === "height"
          ? "Dénivelés proposés"
          : s.readOnly
            ? "Sans les compléments"
            : s.layers.o && s.layers.f
              ? ""
              : s.layers.o
                ? "Apports de fans retirés"
                : "Repères officiels masqués";
    const legend = dom.legend;
    const sc = s.mode === "conf",
      height = s.mode === "height",
      r = s.mode === "route";
    legend.hidden = !(sc || height || r) || s.measuring;
    if (!legend.hidden) {
      if (sc)
        legend.innerHTML =
          spectre() +
          `<p>${s.score ? "Détail dessiné" : "Implantation relative"} · appréciation de conception</p>`;
      else if (r) {
        const keys = s.route === "all" ? ["accueil", "centre", "est", "tour", "ouest", "levant"] : [s.route];
        legend.innerHTML =
          keys
            .map(
              (k) =>
                `<span><b style="background:${routes[k].color}"></b>${esc(s.route === "all" ? { accueil: "Arrivée", centre: "Pont", est: "Marome", tour: "Tour", ouest: "Ouest", levant: "Est" }[k] : routes[k].name)}</span>`,
            )
            .join("") + "<p>Pointillés · raccords et galeries proposés</p>";
      } else legend.innerHTML = RELIEF.legend();
    }
    innerTools();
    document.querySelector(".controls [data-act=survey]").disabled = !!s.inside;
    if (s.mode === "plot") $("note").textContent = "Emprises · dessin du projet";
    renderMeasure();
    map.paint();
  }
  function welcome() {
    const title = s.clicked ? "Entre les repères" : "Deuxième plateau";
    const labels = s.layers.o
      ? [
          ["urbus", "La ville creusée dans une mesa"],
          ["marome", "Les maisons et le vallon du métal"],
          ["jardin", "Le courant et l’arbre solitaire"],
          ["taran", "La place, la fenêtre et la taverne"],
          ["tour", "L’arène et le dernier tour de vis"],
        ]
      : [];
    if (s.layers.f) labels.push(["passage", "Le croquis d’Atwiki"]);
    if (s.layers.x) labels.push(["verger", "Les terrasses inventées du levant"]);
    return `<div class="profile"><div class="overline">Aincrad · 02</div><h1>${title}</h1>
 <div class="subtitle"><span lang="ja">アインクラッド 第二層</span><span>Ø proposé · 9,92 km</span></div></div>
 ${cover("seuil0", "Les hautes prairies · interprétation")}
 <div class="body">
 ${s.clicked ? selectPointText() + scores(L.plateau) + '<p class="note">Le dessin comble ici un espace sans localisation plus précise. Aucune adresse de l’œuvre ne peut être déduite du clic.</p>' : ""}
 <p class="lead">Descendez les lacets de la falaise vers Urbus. Au-delà des pâturages, un défilé mène aux lianes du sud et à la tour du labyrinthe.</p>
 <div class="actions">${go("seuil", "Point d’arrivée", "primary", "pin")}${btn("route", "La traversée", "route", "traversee")}</div>
 <div class="actions">${btn("plans", "Plans et coupes", "plans")}${btn("gallery", "48 décors", "images")}</div>
 ${atelier.menu()}
 ${rule("Provenance des repères")}
 <div class="intro-key">
 ${[
   ["o", "Officiel", "Romans, récits et images. † indique un complément."],
   ["f", "Fans", "Pistes de lecteurs, avec attribution."],
   ["x", "Extrapolé", "Terrain, adresses et raccords de dessin."],
 ]
   .map(
     ([k, t, d]) =>
       `<button class="jump" data-layer="${k}" aria-pressed="${s.layers[k]}">${tag(k)}<span>${t}<small>${d}</small></span>${icon(s.layers[k] ? "eye" : "zoom")}</button>`,
   )
   .join("")}
 </div>
 <p class="note">Chaque point indique l’origine du motif. Toutes les coordonnées sont proposées. Désactivez « Extrapolé » pour retirer le paysage.</p>
 ${rule("Accès directs")}
 <div class="choices">${labels.map(([id, d]) => jump(id, d, true)).join("")}</div>
 <div class="actions">${btn("find", A.lieux.length + " repères", "find")}${btn("sources", "Sources du dessin", "book")}</div>
 ${rule("Échelle du dessin")}
 <div class="pills">${refBtn("C035", "Urbus · 300 m")}${refBtn("C040", "Marome · 3 km")}${refBtn("C264", "Tour · 250 m")}</div>
 <p class="note">Le projet retient 9 920 m de diamètre, soit 77,29 km². L’Interlude rapproche la taille des deux premiers plateaux sans donner de mesure exacte. La position du seuil prolonge notre plan du premier étage. ${ext("docs/cartes/superficies.md#les-100-étages", "Calcul des superficies")}</p>
 <div class="actions">${btn("plan", "Coupe du disque", "level", "disque")}</div>
 ${rule("Lecture documentaire")}
 <p class="note">Les romans du premier SAO priment sur Progressive. Pour chaque texte, le japonais fait référence. Les dessins suivent l’ambiance de la série de 2012. Le Nouvel Aincrad d’ALO et les jeux dérivés restent à part.</p>
 ${btn("help", "Mode d’emploi et notes de l’édition", "info", "", "wide")}
 </div>`;
  }
  function scores(a) {
    return `<div class="scores">${a.notes.map((v, i) => `<div class="score"><b>${i ? "Détail" : "Implantation"}<span>${v} %</span></b><div class="track"><i style="width:${v}%;background:${map.heat(v)}"></i></div></div>`).join("")}</div>`;
  }
  function nuances(key, id) {
    const [titre, adresse, moment, c] = images[key];
    if (!c) return "";
    let a = A.teintes[c - 1],
      direct = false;
    return `${rule("Palette de la série · 2012")}<b>${esc(a.lieu)}</b>
 <div class="note">Épisode ${a.episode} · ${a.minutage} · ${direct ? "plan de référence" : "analogie de couleur"}</div>
 <div class="teintes">${["a", "b", "c"].map((k) => `<div title="Position sur le plan · ${a["xy_" + k]}"><b style="background:${a["couleur_" + k]}"></b><span>${a["couleur_" + k]}</span><small>${esc(a["zone_" + k])}</small></div>`).join("")}</div><p class="note">${esc(a.indication)} ${ext("docs/visuel/" + a.episode + ".md", "Repères visuels")}</p>`;
  }
  function profile(a) {
    const info = A.noms[a.id],
      refs = a.preuves.filter((i) => i < 49),
      seen = images[a.vue];
    const routeKeys = Object.keys(routes).filter((k) => routes[k].steps.includes(a.id));
    let siblings = A.lieux
      .filter((q) => q !== a && q.id !== "plateau" && visible(q))
      .map((q) => [q, hyp(q, a)])
      .sort((a, b) => a[1] - b[1]);
    let alternatives = Object.entries(images).filter(([k, v]) => v[1] === a.id && k !== a.vue);
    const headers = { o: "Œuvre officielle", x: "Création du projet", f: "Lecture de fans" };
    const sub = a.genre !== "o" ? headers[a.genre] : qualite(a);
    const site = `<div class="profile"><button data-act="home" class="back">${icon("back")} Vue du plateau</button>
 <div class="overline">${esc(a.chapitre)}</div><h1>${esc(a.titre)}</h1>
 <div class="subtitle">${info?.japonais ? `<span lang="ja">${esc(info.japonais)}</span>` : ""}<span>${esc(sub)}</span></div></div>`;
    const title = seen[1] === a.id ? "Étude de décor · interprétation" : "Étude associée · " + seen[0];
    return `${site}${cover(a.vue, title)}
 <div class="body">
 ${coupes.sites[a.id] ? '<div class="actions">' + btn("inner", a.id === "tour" ? "Explorer les 20 niveaux" : "Explorer le plan intérieur", "level", coupes.sites[a.id], "primary wide") + "</div>" : ""}
 ${atelier.profil(a.id)}
 ${a.id === "seuil" ? '<p class="note">Au même aplomb, sur le plan inférieur · ' + (window.COMPACT ? ext("docs/cartes/001-v2/README.md", "Carte du 1ᵉʳ sur GitHub") : '<a href="../001-v2/index.html#interieur:tour-20" target="_blank" rel="noopener">Dernier palier du 1ᵉʳ ↗</a>') + "</p>" : ""}
 ${a.fait ? eye("o", a.genre === "o" ? qualite(a) : "Ce que disent les œuvres", `<p>${esc(a.fait)}</p>${sources(refs)}`) : ""}
 ${a.lecture ? eye("f", "Apport de fans", `<p>${esc(a.lecture)}</p><div class="pills">${a.fans.map((k) => refBtn(k, k + " · " + A.fans[k].support, "f")).join("")}</div>`) : ""}
 ${eye("x", "Interprétation du projet", `<p>${esc(a.choix)}</p>${!a.fait && refs.length ? sources(refs) : ""}`)}
 ${a.plan ? `<div class="actions">${a.plan ? btn("plan", "Plan · " + PLANS[a.plan].nom, "plans", a.plan, "primary") : ""}</div>` : ""}
 ${selectPointText()}
 <div class="actions">${btn("survey", "Examiner les emprises", "plot", "", "wide")}</div>
 ${
   a.cotes.length
     ? `${rule("Mesures des textes")}${a.cotes
         .map((k) => {
           const c = A.cotes[k];
           return `<button class="jump" data-act="ref" data-id="${k}"><span>${esc(c.dimension)}<small>${k} · ${esc(c.origine)} · ${esc(c.statut)}</small></span><b>${esc(c.lecture)}</b>${icon("arrow")}</button>`;
         })
         .join("")}`
     : ""
 }
 ${rule("Appui du dessin") + scores(a)}<button class="text" data-act="notes">Comprendre les deux indices</button>
 ${info?.japonais ? `${rule("Nom et graphie")}<p><b lang="ja">${esc(info.japonais)}</b> · ${esc(info.appui_graphie)}</p><p class="note">${esc(info.autres_formes || info.lieu)}. ${esc(info.situation_et_limite)}</p>` : ""}
 ${nuances(a.vue, a.id)}
 ${routeKeys.length ? rule("Parcours liés") + routeKeys.map((k) => `<button class="jump" data-act="route" data-id="${k}">${icon("route")}<span>${esc(routes[k].name)}</span>${icon("arrow")}</button>`).join("") : ""}
 ${alternatives.map(([k, img]) => btn("picture", img[0], "images", k)).join("")}
 ${rule("Autour du repère")}
 ${siblings
   .slice(0, 4)
   .map(([v, d]) => jump(v.id, "À " + meters(d) + " sur le plan"))
   .join("")}
 <p class="note">Les distances partent de l’épingle. Certains renvois vers des intérieurs utilisent l’accès de surface. ${ext("docs/cartes/002-v1/donnees/README.md", "Méthode")}</p></div>`;
  }
  const hyp = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  const spectre = () =>
    `<div class="spectrum">0 % ${map.spectrum.map((c, i) => `<i title="${20 * i} à ${i === 4 ? 100 : 20 * i + 19} %" style="background:${c}"></i>`).join("")} 100 %</div>`;
  function route(k, move = true) {
    if (!routes[k]) return;
    s.inside = null;
    s.mode = "route";
    s.route = k;
    if (["quartiers", "galerie", "est-ville"].includes(k)) s.readOnly = false;
    s.selected = "plateau";
    s.highlight = null;
    s.clicked = null;
    s.measuring = false;
    if (!s.layers.o || !s.layers.x) {
      s.layers.x = true;
      s.layers.o = true;
      toast("Les itinéraires rétablissent le terrain interprété.");
    }
    if (move) map.fitRoute(routes[k]);
    nav("trajet:" + k);
    render();
  }
  function routePanel() {
    let k = s.route,
      v = routes[k];
    const rows = (ks) =>
      ks
        .map((j) => {
          let b = routes[j];
          return `<button class="nav-card" data-act="route" data-id="${j}" style="--tint:${b.color}"><span><b>${esc(b.name)}</b><small>${b.title}</small><small>${meters(b.long)}${b.inner ? " · intérieur compris" : ""}</small></span>${icon("arrow")}</button>`;
        })
        .join("");
    if (k === "all") {
      return `<div class="profile"><div class="overline">Parcours · 02</div><h1>Les voies du plateau</h1></div>
 <div class="body"><p class="lead">${v.text}</p>${rows(["traversee"])}
 <p class="note">Les mesures suivent les chemins à plat. Les cotes à vol d’oiseau sont indiquées séparément dans les fiches.</p>
 ${rule("De la falaise au labyrinthe")}${rows(["accueil", "centre", "est", "tour"])}
 ${rule("Dans les bourgs")}${rows(["sucre", "taran", ...(s.readOnly ? [] : ["quartiers", "galerie", "est-ville"])])}
 ${rule("À l’ouest et au jardin")}${rows(["ouest", "savane", "oued", "jardin"])}
 ${rule("Le ravin et les tables")}${rows(["pont", "descente", "hautes", "court", "sortie", "ocres"])}
 ${rule("Les terres du levant")}${rows(["mine", "levant"])}</div>`;
    }
    return `<div class="profile"><button class="back" data-act="route" data-id="all">${icon("back")} Tous les trajets</button>
 <div class="overline">${esc(v.name)}</div><h1>${v.title}</h1></div>
 <div class="body"><p>${esc(v.text)}</p>
 <div class="length"><strong>${meters(v.long)}</strong><span>sur le plan</span></div>
 ${v.inner ? `<div class="callout"><b>${meters(v.courbes.reduce((n, c, i) => n + (v.coupes.includes(v.lines[i]) ? c.getTotalLength() : 0), 0))} de tracé en coupe</b><p>Le texte guide le parcours. La longueur vient du dessin.</p>${btn("inner", "Suivre le passage", "level", v.inner, "primary")}</div>` : ["tour", "traversee"].includes(k) ? btn("inner", "Explorer les 20 niveaux", "level", "tour-01", "primary wide") : ""}
 ${RELIEF.profile(v, L)}
 <div class="actions">${btn("route", "Recadrer le trajet", "route", k, "primary")}${btn("elevation", "Relief", "level", k)}</div>
 <div class="actions">${btn("savepath", "Exporter le profil et le chemin · JSON", "level", k, "wide")}</div>
 ${rule("Repères du parcours")}
 <div>${v.steps.map((id, n) => `<button data-act="step" data-id="${id}" class="step" style="--tint:${v.color}"><small>${n + 1}</small><span>${esc(L[id].titre)}<em>${esc(qualite(L[id]))}</em></span>${icon("arrow")}</button>`).join("")}</div>
 <p class="note">Les étapes sont des repères proches du chemin. La longueur utilise les tracés, sans ajouter les détours pour aller à chaque épingle.</p>
 ${rule("Sections mesurées")}
 ${v.lines.map((l, i) => `<div class="jump"><span>${esc(P[l].name)}<small>${P[l].kind === "interieur" ? "Section intérieure proposée" : P[l].kind === "projet" ? "Raccord libre" : P[l].kind === "fans" ? "Apport de lecteurs" : "Trajet interprété"}</small></span>${meters(v.courbes[i].getTotalLength())}</div>`).join("")}
 </div>`;
  }
  function modePanel() {
    const h = s.mode === "height",
      a = L[s.selected],
      pt = s.clicked || [a.x, a.y];
    return `<div class="profile"><div class="overline">Lecture du plateau</div><h1>${h ? "Relief proposé" : "Confiance locale"}</h1></div>
 <div class="body">
 ${
   h
     ? '<div class="actions workshop">' +
       btn("atelier", "Explorer le relief en 3D", "volume", "terrain-" + a.id, "wide") +
       "</div>" +
       RELIEF.panel(s, pt)
     : `<p>Deux appréciations distinctes. Choisissez un secteur pour lire les documents qui motivent les notes.</p>
 <div class="selectrow"><button data-act="score" data-id="0" class="${!s.score ? "active" : ""}">Implantation</button><button data-act="score" data-id="1" class="${s.score ? "active" : ""}">Détail dessiné</button></div>
 ${spectre()}
 <p class="note">${!s.score ? "Accord du placement avec les directions, relations et distances décrites." : "Part du dessin défendue par des descriptions précises ou des images. Une peinture séduisante ne relève pas la note."}</p>`
 }
 <label class="controls-line">Opacité<input id="opacity" aria-label="Opacité du calque" type="range" min="0" max="100" value="${Math.round(100 * (h ? s.level : s.opacity))}"><span>${Math.round(100 * (h ? s.level : s.opacity))} %</span></label>
 <label class="control-check"><input id="grid" type="checkbox" ${s.grid ? "checked" : ""}>Quadrillage métrique</label>
 ${rule("Secteur sélectionné")}
 <h3>${esc(a.id === "plateau" ? "Raccords proposés" : a.titre)}</h3>
 ${selectPointText()}${scores(a)}
 ${a.fait ? eye("o", a.id === "plateau" ? "Échelle générale" : "Appui documentaire", "<p>" + esc(a.fait) + "</p>") : ""}
 ${a.lecture ? eye("f", "Lecture de fans", "<p>" + esc(a.lecture) + "</p>") : ""}
 ${eye("x", "Projet", "<p>" + esc(a.choix) + "</p>")}
 <div class="actions">${btn("detail", "Fiche complète", "book", a.id, "primary")}${btn("notes", "Méthode", "info")}</div>
 ${h ? btn("route", "Comparer les parcours", "route", "all", "wide") : ""}
 </div>`;
  }
  // Ouverture des espaces intérieurs dans le même canevas. Un seul plan occupe l'écran.
  function openInside(key, replace = false, now = false) {
    if (!Object.hasOwn(A.interieurs, key)) return;
    hideDialog();
    if (!s.inside) s.backRoute = s.mode === "route" ? s.route : "";
    s.inside = A.interieurs[key];
    s.station = null;
    s.selected = s.inside.origin;
    s.highlight = null;
    s.mode = "map";
    s.measuring = false;
    s.clicked = null;
    s.points = [];
    s.names = true;
    s.trace = true;
    if (!s.layers.x) {
      s.layers.x = true;
      toast("Les tracés intérieurs sont des interprétations.");
    }
    if (!document.body.classList.contains("large")) showPanel();
    document.body.classList.remove("expanded");
    nav("interieur:" + key, replace);
    map.resize();
    map.look(...s.inside.fit, true);
    render();
  }
  function backSurface() {
    let q = s.inside;
    if (!q) return;
    s.inside = null;
    s.station = null;
    s.measuring = false;
    s.points = [];
    if (s.backRoute && routes[s.backRoute]) route(s.backRoute);
    else select(q.origin, true, null, true, true);
  }
  function spot(i) {
    const a = s.inside;
    if (!a || !a.stations[i]) return;
    s.station = +i;
    let [x, y] = a.stations[i].point;
    map.look(x, y, Math.min(170, Math.max(a.fit[2] * 2.2, map.world.z)));
    render();
  }
  function innerPanel() {
    const q = s.inside,
      idx = s.station,
      chosen = q.stations[idx];
    const step = (v, t) => (v ? btn("inner", t, "", v) : "<span></span>");
    let tower = q.level;
    const z = chosen?.point?.[2];
    let first = q.spine[0][2],
      last = q.spine.at(-1)[2];
    return `<div class="profile"><button class="back" data-act="surface">${icon("back")} ${s.backRoute ? "Revenir au trajet" : "Revenir à la surface"}</button>
 <div class="overline">${tower ? "Tour du sud · coupe intérieure" : "Deuxième plateau · coupe"}</div><h1>${esc(q.name)}</h1>
 <div class="subtitle"><span>${tag("x")} Plan interprété</span><span>${tower ? "Niveau " + tower + " / 20" : meters(q.distance) + " à plat"}</span></div></div>
 <div class="body">
 ${
   tower
     ? `<div class="floorset"><label>Plan du niveau<select id="towerLevel" aria-label="Niveau intérieur de la tour">${Array.from({ length: 20 }, (_, i) => `<option value="tour-${String(i + 1).padStart(2, "0")}" ${tower === i + 1 ? "selected" : ""}>${i + 1} / 20</option>`).join("")}</select></label>
 <div class="steps-nav">${step(q.prev, "← Descendre")}${step(q.next, "Monter →")}</div></div>`
     : ""
 }
 ${tower ? atelier.niveau(q.key) : ""}
 ${chosen ? `<div class="callout"><h3>${tag(chosen.genre)} ${esc(chosen.name)}</h3><p>${esc(chosen.txt)}</p><p class="note">${xy(...chosen.point)} · z ${num(z, 2)} m</p></div>` : ""}
 <div class="actions">${btn("fitinner", "Vue entière", "aim")}${btn("trace", s.trace ? "Masquer le trajet" : "Voir le trajet", "route")}</div>
 ${chosen ? "" : eye("o", "Appui des œuvres", "<p>" + esc(q.appui) + "</p>" + sources(q.sources))}
 ${chosen ? "" : eye("x", "Dessin retenu", "<p>" + esc(q.dessin) + "</p>")}
 ${tower ? `<div class="note">Sol à ${num(q.h, 1)} m · niveau de ${num(q.height, 1)} m, dalle comprise. Trajet horizontal de ${meters(q.distance)}, hors escaliers d’accès.</div>` : `<p class="note">De ${num(first, 2)} à ${num(last, 2)} m dans le repère du terrain. Les altitudes et les longueurs des galeries sont extrapolées.</p>`}
 ${rule("Étapes sur ce plan")}
 ${q.stations.map(({ name, genre }, i) => `<button class="step ${idx === i ? "current" : ""}" data-act="spot" data-id="${i}"><small>${i + 1}</small>${tag(genre)} <span>${esc(name)}</span>${icon("arrow")}</button>`).join("")}
 ${chosen ? eye("o", "Appui des œuvres", "<p>" + esc(q.appui) + "</p>" + sources(q.sources)) + eye("x", "Dessin retenu", "<p>" + esc(q.dessin) + "</p>") : ""}
 ${rule("Planche et mesures")}
 <div class="actions">${btn("plan", "Planche · " + PLANS[q.plan].nom, "plans", q.plan)}${btn("picture", "Étude du secteur", "images", q.view)}</div>
 <div class="pills">${q.dims.map((k) => refBtn(k, A.cotes[k].dimension + " · " + A.cotes[k].lecture)).join("")}</div>
 ${rule("Repères sur le plateau")}
 ${q.exits.map((k) => jump(k)).join("")}
 </div>`;
  }
  function innerTools() {
    let q = s.inside;
    $("inside").hidden = !q;
    $("layers").hidden = !!q;
    document.querySelector("[data-act=sunset]").disabled = !!q || !s.layers.x;
    if (!q) {
      $("inside").innerHTML = "";
      return;
    }
    $("inside").innerHTML =
      `<button data-act="surface" title="Revenir à la surface">${icon("back")}<span>Surface</span></button>
 ${q.prev ? btn("inner", "−", "", q.prev) : ""}<button data-act="fitinner" class="selected" title="Vue entière">${q.level ? "Tour · " + q.level + " / 20" : q.name}</button>${q.next ? btn("inner", "+", "", q.next) : ""}
 <button data-act="trace" aria-label="Tracer le chemin" title="Afficher ou masquer le tracé" aria-pressed="${s.trace}">${icon("route")}</button>`;
    $("note").textContent = "Coupe · dessin du projet";
  }
  const innerMenu = () =>
    `<div class="actions">${["grotte", "galerie", "couronne", "nef", "chambre", "tour-01", "tour-20"].map((k) => btn("inner", A.interieurs[k].name, "level", k)).join("")}</div>`;
  function frameZone(x, y, size, now = false) {
    document.body.classList.remove("expanded");
    map.resize();
    map.look(x, y, Math.min(190, 9200 / size), now);
  }
  function frameObject(q, now = false) {
    if (q) frameZone(q.x, q.y, Math.max(62, q.r * 3.0), now);
  }
  function pointObject(x, y, q, replace = true) {
    if (s.inside) return;
    const previously = s.mode === "plot";
    s.mode = "plot";
    s.points = [];
    s.measuring = false;
    s.clicked = null;
    s.highlight = null;
    s.layers.x = true;
    releves.locate(x, y, q);
    let point = map.near(s.survey.x, s.survey.y);
    s.selected = point?.id || "plateau";
    nav(q ? "emprise:" + q.id : s.selected, previously && replace);
    render();
  }
  function openObject(q, now = false) {
    showPanel();
    pointObject(q.x, q.y, q);
    frameObject(q, now);
  }
  function toggleSurvey() {
    if (s.inside) return;
    showPanel();
    if (s.mode === "plot") {
      changeMode("map");
      return;
    }
    if (map.world.z < 5 && !s.clicked) {
      openObject(releves.example("temple"));
      return;
    }
    const a = map.world;
    const [x, y] = s.clicked || [a.x, a.y];
    if (Math.hypot(x, y) > A.rayon) {
      toast("Cadrez un point du plateau.");
      return;
    }
    pointObject(x, y, releves.pick(x, y));
    if (map.scale() < 0.55) frameZone(x, y, 360);
  }
  function render() {
    s.sonde = null;
    if (s.inside) {
      dom.box.innerHTML = innerPanel();
      dom.box.scrollTop = 0;
      sync();
      return;
    }
    if (s.mode === "plot") dom.box.innerHTML = releves.panel();
    else if (s.mode === "route" && !s.highlight) {
      dom.box.innerHTML = routePanel();
      const courbe = dom.box.querySelector(".curve");
      let suivi = false;
      if (courbe)
        RELIEF.sonder(courbe, routes[s.route], (point, zoom) => {
          s.sonde = point;
          if (zoom) {
            suivi = !suivi;
            courbe.querySelector(".sonde button").textContent = suivi ? "Vue entière" : "Voir ici";
            if (isSmall()) document.body.classList.remove("expanded");
            if (!suivi) return map.fitRoute(routes[s.route]);
          }
          if (suivi) map.look(point.x, point.y, Math.max(map.world.z, 27), !zoom);
          else map.paint();
        });
    } else if (s.mode === "conf" || s.mode === "height") dom.box.innerHTML = modePanel();
    else {
      let a = L[s.selected] || L.plateau;
      dom.box.innerHTML =
        (s.highlight
          ? `<div class="body">${btn("route", "Retour au trajet", "back", s.route, "wide")}</div>`
          : "") + (a.id === "plateau" ? welcome() : profile(a));
    }
    dom.box.scrollTop = 0;
    sync();
  }
  function renderMeasure() {
    dom.measure.hidden = !s.measuring;
    if (!s.measuring) return;
    let n = s.points.length,
      sum = s.points.reduce(
        (t, [x, y], i) => (i ? t + Math.hypot(x - s.points[i - 1][0], y - s.points[i - 1][1]) : 0),
        0,
      );
    dom.measure.innerHTML = `<span>${n < 2 ? (n === 0 ? "Posez un point" : "Posez le point suivant") : "Au sol · " + meters(sum) + " · " + n + " pts"}</span><button data-act="undo" aria-label="Annuler un point" ${n ? "" : "disabled"}>${icon("return")}</button><button data-act="clear" ${n ? "" : "disabled"}>Effacer</button><button data-act="ruler" aria-label="Quitter la mesure">${icon("close")}</button>`;
  }
  function addPoint(pt) {
    s.points.push(pt);
    renderMeasure();
    map.paint();
  }
  // Les identifiants des fiches et les renvois vers le corpus restent utilisables hors connexion.
  const tokens = (t) =>
    String(t || "")
      .trim()
      .split(/\s+/)
      .filter(Boolean);
  const docKinds = { lectures: "Appuis", cotes: "Mesures", fans: "Fans", sources: "Références" };
  const associated = (kind, k) => A.lieux.filter((q) => q[kind].includes(k));
  const matches = (list, terms) => list.filter((v) => terms.every((t) => v.text.includes(t)));
  const index = Object.fromEntries(
    Object.keys(docKinds).map((group) => {
      const records = Object.entries(A[group])
        .filter(([, item]) => item)
        .map(([key, item]) => {
          let n = +key + 1,
            k = group === "lectures" ? lectId(n) : key;
          let [title, desc, sub] =
            group === "lectures"
              ? [sourceLabel(n), item.constat, item.niveau_de_verification]
              : group === "cotes"
                ? [
                    item.lieu + " · " + item.dimension + " · " + item.lecture,
                    item.limite,
                    item.origine + " · " + item.statut,
                  ]
                : group === "sources"
                  ? [item.designation, item.consultation, item.famille + " · " + item.langue]
                  : group === "fans"
                    ? [item.secteur, item.lecture_du_support, item.auteur_ou_collectif + " · " + item.support]
                    : [item.designation, item.consultation, item.langue];
          const text = plain([k, title, desc, sub, JSON.stringify(Object.values(item))].join(" "));
          return { k, title, desc, sub, text };
        });
      return [group, records];
    }),
  );
  const gazette = A.lieux.map((q) => {
    const { id, titre, genre, chapitre: sub } = q;
    const info = A.noms[id] || {};
    const aliases = [titre, id, info.lieu, info.japonais, info.autres_formes, info.sous_titres_en].join(" ");
    const text = plain(
      [
        aliases,
        sub,
        names[genre],
        q.fait,
        q.lecture,
        q.choix,
        ...q.preuves.map(lectId),
        ...q.fans,
        ...q.cotes,
      ].join(" "),
    );
    return { id, titre, genre, sub, alias: plain(aliases), text, jp: info.japonais };
  });
  function reference(k) {
    const a = A.sources[k];
    if (!a) return esc(k);
    return `<article class="reference"><b>${esc(k)} · ${esc(a.designation)}</b><span class="note">${esc(a.famille)} · ${esc(a.langue)} · ${esc(a.consultation)}</span>
 ${a.lien_ou_concordance ? ext(a.lien_ou_concordance, a.lien_ou_concordance.startsWith("http") ? "Consulter la référence" : "Concordance des documents de travail") : ""}</article>`;
  }
  function refDetail(k) {
    let n = /^L\d{3}$/.test(k) ? +k.slice(1) : 0,
      t = A.lectures[n - 1],
      m = A.cotes[k],
      f = A.fans[k],
      a = A.sources[k];
    let title = "",
      main = "",
      links = "",
      sides = [],
      info = "",
      related = [];
    if (t) {
      title = sourceLabel(n);
      info = t.ensemble + " · " + t.perimetre;
      sides = associated("preuves", n);
      main = `<p class="lead">${esc(t.constat)}</p><p><b>${esc(t.repere)}</b></p>
 <div class="callout"><b>${esc(t.niveau_de_verification)}</b><p>${esc(t.support)}</p></div>`;
      links = t.sources;
      related = Object.keys(images).filter((id) => images[id].slice(5).includes(n));
    } else if (m) {
      title = m.dimension + " · " + m.lecture;
      info = m.lieu + " · " + m.origine;
      sides = associated("cotes", k);
      links = m.sources;
      main = `<p>${esc(m.passage)} · <b>${esc(m.statut)}</b></p><div class="callout">${esc(m.limite)}</div>${ext(m.section, "Voir la table des mesures")}`;
    } else if (f) {
      title = f.secteur;
      info = f.auteur_ou_collectif + " · " + f.support;
      sides = associated("fans", k);
      main =
        eye("f", "Motif retenu", `<p>${esc(f.lecture_du_support)}</p>`) +
        '<p class="note">Les contours et les distances correspondent au dessin du projet.</p>';
      links = f.sources_fans;
    } else if (a) {
      title = k;
      info = "Référence · " + a.famille;
      main = reference(k);
      let passages = A.lectures.flatMap((l, i) => (l && tokens(l.sources).includes(k) ? [i + 1] : []));
      let cotes = Object.entries(A.cotes).filter(([, v]) => tokens(v.sources).includes(k));
      let fans = Object.entries(A.fans).filter(([, v]) => tokens(v.sources_fans).includes(k));
      if (passages.length) main += rule("Passages") + sources(passages);
      if (cotes.length)
        main +=
          rule("Mesures") +
          `<div class="pills">${cotes.map(([id, c]) => refBtn(id, c.lieu + " · " + c.lecture)).join("")}</div>`;
      if (fans.length)
        main +=
          rule("Relevés de lecteurs") +
          `<div class="pills">${fans.map(([id, c]) => refBtn(id, c.secteur, "f")).join("")}</div>`;
      sides = A.lieux.filter((q) => q.preuves.some((n) => passages.includes(n)));
    } else return "<p>Cette référence ne figure pas dans l’extrait du plateau.</p>";
    return `<p class="overline">${esc(info)}</p>${a ? "" : "<h2>" + esc(title) + "</h2>"}${main}
 ${related.length ? rule("Études associées") + '<div class="actions">' + related.map((id) => btn("picture", images[id][0], "images", id)).join("") + "</div>" : ""}
 ${sides.length ? rule("Repères de la carte") + '<div class="actions">' + sides.map((q) => go(q.id, q.titre, "", "pin")).join("") + "</div>" : ""}
 ${links ? rule(f ? "Cartes et auteurs" : "Références") + tokens(links).map(reference).join("") : ""}`;
  }
  function searchPage(find) {
    const state = story.at(-1),
      selected = state.group;
    let labels = find ? { all: "Tous", o: "Officiel", f: "Fans", x: "Extrapolé" } : docKinds;
    return `<div class="filterbox"><div class="selectrow">${Object.entries(labels)
      .map(
        ([v, d]) =>
          `<button data-act="filter" class="${v === selected ? "active" : ""}" aria-pressed="${v === selected}" data-id="${v}">${d} · ${find ? gazette.filter((q) => q.genre === v || v === "all").length : index[v].length}</button>`,
      )
      .join("")}</div>
 <label>${icon("find")}<input id="query" type="search" autocapitalize="off" autocomplete="off" spellcheck="false" aria-label="Rechercher" placeholder="${find ? "Lieu, nom japonais ou détail de décor…" : "Mot-clé, passage ou référence…"}" value="${esc(state.q)}"><small aria-live="polite" id="count"></small></label></div>
 <div class="results" id="matches"></div>`;
  }
  function filterResults() {
    const q = $("query");
    if (!q) return;
    const page = story.at(-1),
      find = page.kind === "find",
      group = page.group;
    page.q = q.value;
    let p = plain(q.value),
      terms = tokens(p),
      entries,
      content;
    if (find) {
      const rank = (q) =>
        plain(q.titre) === p || q.id === p || plain(q.jp) === p
          ? 0
          : q.alias.startsWith(p)
            ? 1
            : terms.every((t) => q.alias.includes(t))
              ? 2
              : 3;
      entries = matches(gazette, terms).filter((f) => group === "all" || group === f.genre);
      if (p) entries.sort((a, b) => rank(a) - rank(b));
      content = entries
        .map(
          ({ id, titre, sub, jp, genre }) => `<button class="result" data-act="go" data-id="${id}">
 <span class="tagline"><strong>${tag(genre)} ${esc(titre)}</strong><small>${esc(qualite(L[id]))}</small></span><small>${esc(sub)}${jp ? " · " + esc(jp) : ""}${visible(L[id]) ? "" : " · calque masqué"}</small></button>`,
        )
        .join("");
    } else {
      entries = matches(index[group], terms);
      if (p) entries.sort((a, b) => (plain(b.k) === p) - (plain(a.k) === p));
      content = entries
        .map(
          ({ k, title, desc, sub }) =>
            `<button class="result" data-act="ref" data-id="${k}"><span class="tagline"><strong>${k} · ${esc(title)}</strong><small>${esc(sub)}</small></span><span>${esc(desc)}</span></button>`,
        )
        .join("");
    }
    $("count").textContent = entries.length;
    $("matches").innerHTML =
      content ||
      `<div class="callout">Aucun résultat dans cette sélection. Essayez un autre mot ou changez d’onglet.</div>`;
    dom.modal.scrollTop = 0;
  }
  function galleryPage() {
    return `<p class="lead">Quarante-huit études originales de décor</p>
 <p class="note">La saison 1 de 2012 guide la lumière, les matériaux et les silhouettes. Toutes les images ci-dessous sont des interprétations du projet. Les repères indiquent le point de départ de chaque étude.</p>
 <div class="grid">${Object.entries(images)
   .map(
     ([v, [titre, id, caption]], i) =>
       `<button data-act="picture" data-id="${v}">${miniature(v)}<b>${String(i + 1).padStart(2, "0")} · ${esc(titre)}</b><span class="sub">${esc(caption)}</span></button>`,
   )
   .join("")}</div>`;
  }
  const imgKeys = Object.keys(images);
  function picture(v) {
    if (!Object.hasOwn(images, v)) return;
    light = v;
    let [title, id, caption, c, text, ...proof] = images[v];
    $("picture").innerHTML = `${miniature(v)}<div class="picfoot">
 <button class="square" data-act="prev" aria-label="Vue précédente">${icon("back")}</button>
 <div><p class="caps">${imgKeys.indexOf(v) + 1} / ${imgKeys.length} · Interprétation du projet</p><h3>${esc(title)}</h3><p>${esc(caption)} · ${esc(text)}</p>${sources(proof)}</div>
 ${go(id, "Situer", "btn-visit")}
 <button class="square" data-act="next" aria-label="Vue suivante">${icon("arrow")}</button>
 </div>`;
    if (!dom.light.open) dom.light.showModal();
    dom.light.scrollTop = 0;
  }
  function prevNext(d) {
    picture(imgKeys[(imgKeys.indexOf(light) + d + imgKeys.length) % imgKeys.length]);
  }
  const planKeys = Object.keys(PLANS);
  function allPlans() {
    return `<p class="lead">Études de volumes</p>${atelier.menu()}
 <p class="lead">Explorer les plans intérieurs</p>${innerMenu()}
 <p class="lead">Lire les volumes et les enchaînements</p>
 <p class="note">Sélectionnez un dessin pour l’agrandir et remonter au passage. Les détails dorés suggèrent une manière de construire les raccords.</p>
 <div class="grid">${planKeys.map((k, i) => `<button data-act="plan" data-id="${k}"><span class="plan-tile">${schema(k, true)}</span><b>${String(i + 1).padStart(2, "0")} · ${esc(PLANS[k].nom)}</b><span class="sub">${esc(PLANS[k].title)}</span></button>`).join("")}</div>`;
  }
  function showPlan(k) {
    let { title, appui, choix, preuves, ids } = PLANS[k];
    return `<div class="menu">${planKeys.map((v) => `<button data-act="plan" data-id="${v}" class="${k === v ? "active" : ""}" aria-pressed="${k === v}">${esc(PLANS[v].nom)}</button>`).join("")}</div>
 <div class="draw"><div><div class="plate" tabindex="0">${schema(k, false)}</div>
 <div class="underplan">
 ${btn("enlarge", "Agrandir", "full")}${btn("saveplan", "Enregistrer le SVG", "plans", k)}
 </div><p class="note">Les numéros C renvoient aux cotes du registre. Les autres dimensions appartiennent au projet. Les croquis privilégient la lisibilité.</p>
 </div><div class="textes">
 <h3>${esc(title)}</h3><div class="caps">Lecture des sources</div><p>${esc(appui)}</p>
 ${sources(preuves)}<div class="caps free">Interprétation du projet</div><p>${esc(choix)}</p>
 <div class="actions">${coupes.sitesPlan[k] ? btn("inner", "Carte intérieure", "level", coupes.sitesPlan[k], "primary") : ""}${ids.map((id) => go(id, L[id].titre, "", "pin")).join("")}</div></div></div>`;
  }
  function savePlan(k) {
    if (!Object.hasOwn(PLANS, k)) return;
    let url = URL.createObjectURL(new Blob([schema(k, false)], { type: "image/svg+xml;charset=utf-8" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = "aincrad-02-" + k + ".svg";
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
  }
  function help(notes) {
    return `<h2>${notes ? "Comprendre la précision" : "Lire le deuxième plateau"}</h2>
 ${
   notes
     ? ""
     : `<p>Le nord est en haut. Zoomez avec la molette ou deux doigts. Sélectionnez une étiquette pour cadrer le lieu, ou le terrain pour interroger la zone sans changer le zoom. Sur téléphone, tirez la poignée de la fiche vers le haut.</p>
 <div class="helpgrid"><div>${eye("o", "Œuvres officielles", "<p>Les romans du SAO initial en japonais priment sur les traductions et sur Progressive. L’animé de 2012 guide les couleurs, la lumière et le dessin. Les gravures et récits complémentaires gardent leur provenance.</p>")}
 ${eye("f", "Apports de fans", "<p>Les propositions reprises sur la carte ont une fiche et une attribution. Coupez « Fans » pour retirer les repères et les motifs du passage et de l’écrin. Le choix de position des autres lieux reste le même.</p>")}</div>
 <div>${eye("x", "Extrapolations", "<p>Toutes les adresses et tous les contours précis sont proposés. Les arbres, les maisons et le paysage complètent les intervalles. Décochez « Extrapolé » pour afficher seulement les repères et les relations documentés, toujours dans un repère de travail.</p>")}
 <h3>† Complément</h3><p>Le signe distingue les repères issus du livret de film Curable Pain. Pour ces sites, le texte traduit et sa limite sont indiqués. Le filtre ci-dessous agit sur les repères. Il n’efface aucune peinture du fond.</p>
 ${btn("extras", s.readOnly ? "Rétablir ces repères" : "Masquer les repères †", "eye")}</div></div>`
 }
 <p>Les notes locales décrivent la solidité de deux décisions distinctes sur la carte. Elles ne mesurent ni un pourcentage de surface connue ni la probabilité qu’une rue soit au bon endroit.</p>
 <div class="helpgrid">
 <div><h3>Implantation</h3><p>Dans quelle mesure le texte oriente-t-il le placement par rapport aux autres repères, aux accès, aux points cardinaux et aux distances ?</p></div>
 <div><h3>Détail dessiné</h3><p>Quelle part de la forme ou du motif bénéficie de descriptions assez précises pour guider sa reconstruction ? Les références de fans et les études de décor ne relèvent pas le score.</p></div>
 </div>
 ${spectre()}<p class="note">De gauche à droite, par tranches de 20 points. L’appréciation est locale, par pas de cinq points. Les zones de confiance sont des emprises de lecture avec une priorité aux petits motifs. Au clic, la fiche du repère indique ses deux valeurs.</p>
 <p>La priorité va à la série principale de SAO. Pour la géographie locale, les passages les plus détaillés viennent de Progressive. Le japonais est disponible sur certains passages, notamment pour Taran. Les mesures en traduction restent provisoires.</p>
 <div class="actions">${btn("plan", "Mesurer le disque", "level", "disque")}${btn("sources", "Sources retenues", "book", "lectures")}</div>
 ${rule("Navigation")}
 <p><kbd>/</kbd> Rechercher · <kbd>0</kbd> Retour au plateau · <kbd>+</kbd> <kbd>−</kbd> Zoom · <kbd>←</kbd> <kbd>↑</kbd> <kbd>↓</kbd> <kbd>→</kbd> Déplacement · <kbd>R</kbd> Repères · <kbd>M</kbd> Règle · <kbd>F</kbd> Pleine largeur · <kbd>L</kbd> Couchant · <kbd>P</kbd> Plans · <kbd>S</kbd> Sources · <kbd>C</kbd> Confiance · <kbd>Échap</kbd> Quitter le mode actif.</p>
 <p><kbd>B</kbd> Emprises. Zoomez sur les bâtiments ou touchez un toit pour connaître son emprise. Le cadre blanc délimite la zone que vous pouvez extraire en JSON. Les dimensions sont celles du dessin.</p>
 <p>La règle additionne les segments à plat en mètres de projet. Le relief et le couchant sont proposés. Sur un profil de trajet, faites glisser le curseur pour situer une altitude sur la carte. « Voir ici » suit le point en gros plan. « Vue entière » rétablit le cadrage du trajet. L’or désigne les passages en coupe et le bleu marque le pont naturel. Dans « Plans », ouvrez les espaces intérieurs pour en explorer les étapes et les liaisons verticales. Les vingt niveaux appartiennent tous à la tour du deuxième plateau.</p>
 ${rule("Édition I · Deuxième plateau")}
 <p>${window.COMPACT ? "Édition autonome. Les " + (100 + A.details.length) + " tuiles sont intégrées à résolution réduite. L’édition du dépôt donne davantage de détail au fort grossissement." : "Édition détaillée avec tuiles locales. Le lecteur n’a besoin d’aucun serveur."} Les renvois vers les documents externes s’ouvrent à la demande. Les 48 études illustrées ont été générées pour ce projet, à partir de descriptions de décors.</p>
 <p>${ext("docs/cartes/002-v1/README.md", "Notice et crédits")} · ${ext("docs/cartes/002-v1/donnees/README.md", "Méthode et tables")} · ${ext("etages/002.md", "Dossier du plateau")}</p>`;
  }
  function hideDialog(restore = true) {
    if (dom.light.open) dom.light.close();
    if (!dom.dialog.open) return;
    dom.dialog.close();
    story = [];
    activePage = "";
    if (restore && ["plan", "ref", "plans", "gallery", "sources"].includes(qurl()[0]))
      nav(currentHash(), true);
  }
  const currentHash = () =>
    s.inside
      ? "interieur:" + s.inside.key
      : s.mode === "route"
        ? "trajet:" + s.route
        : s.mode === "conf" || s.mode === "height"
          ? "mode:" + s.mode
          : s.selected;
  function page(kind, id = "", replace = false) {
    if (dom.light.open) dom.light.close();
    if (!dom.dialog.open) story = [];
    const last = story.at(-1);
    if (last) last.scroll = dom.modal.scrollTop;
    if (replace || (kind === "plan" && last?.kind === "plan")) story.pop();
    story.push({
      kind,
      id,
      q: "",
      group: kind === "find" ? "all" : Object.hasOwn(docKinds, id) ? id : documentMode,
      scroll: 0,
    });
    showPage();
  }
  function showPage() {
    const state = story.at(-1);
    if (!state) return;
    let { kind, id } = state;
    activePage = kind;
    dom.dialog.dataset.kind = kind;
    let title = {
      gallery: "Carnet de décors",
      plans: "Plans et coupes",
      plan: PLANS[id]?.nom,
      find: "Répertoire des lieux",
      ref: "Dossier · " + id,
      sources: "Sources du dessin",
      notes: "Indices de confiance",
      help: "Aide et crédits",
    }[kind];
    const menu = story.length > 1;
    $("modal-title").innerHTML =
      (menu
        ? `<button class="return" data-act="back-modal" title="Revenir à la page précédente" aria-label="Retour">${icon("back")}</button>`
        : "") + esc(title);
    dom.modal.innerHTML =
      kind === "gallery"
        ? galleryPage()
        : kind === "plan"
          ? showPlan(id)
          : kind === "plans"
            ? allPlans()
            : kind === "ref"
              ? refDetail(id)
              : kind === "find" || kind === "sources"
                ? searchPage(kind === "find")
                : help(kind === "notes");
    if (kind === "find" || kind === "sources") filterResults();
    if (!dom.dialog.open) dom.dialog.showModal();
    if (kind === "find" || kind === "sources") {
      if (!isSmall() || kind === "find") $("query").focus({ preventScroll: true });
      dom.modal.querySelector(".selectrow .active")?.scrollIntoView({ block: "nearest", inline: "nearest" });
    } else dom.dialog.querySelector("header button")?.focus({ preventScroll: true });
    dom.modal.scrollTop = state.scroll;
    if (["plan", "ref", "plans", "gallery", "sources"].includes(kind)) nav(kind + (id ? ":" + id : ""), true);
  }
  function backPage() {
    if (story.length <= 1) {
      hideDialog();
      return;
    }
    story.pop();
    showPage();
  }
  function toggleMeasure() {
    s.measuring = !s.measuring;
    if (s.measuring) {
      document.body.classList.remove("expanded");
    } else s.points = [];
    $("ground").style.cursor = s.measuring ? "crosshair" : "grab";
    sync();
  }
  function showPanel() {
    document.body.classList.remove("large");
    map.resize();
  }
  const actions = {
    atelier: atelier.ouvrir,
    survey: toggleSurvey,
    object: (k) => {
      let item = releves.at(k);
      if (item) openObject(item);
    },
    fitobject: () => frameObject(s.survey.item),
    sector: () => {
      let { x, y } = s.survey;
      frameZone(x, y, Math.max(260, (s.survey.item?.r || 60) * 4));
    },
    fitzone: () => {
      let { x, y, size } = s.survey;
      frameZone(x, y, size);
    },
    extractsize: (k) => {
      if (!["100", "250", "500"].includes(k)) return;
      s.survey.size = Number(k);
      let old = dom.box.scrollTop;
      render();
      dom.box.scrollTop = old;
    },
    extract: () => releves.save(),
    inner: (k) => openInside(k),
    surface: backSurface,
    spot: (i) => spot(+i),
    fitinner: () => {
      if (s.inside) {
        s.station = null;
        map.look(...s.inside.fit, true);
        render();
      }
    },
    trace: () => {
      s.trace = !s.trace;
      let y = dom.box.scrollTop;
      render();
      dom.box.scrollTop = y;
    },
    home,
    plus: () => map.zoom(1.65),
    minus: () => map.zoom(1 / 1.65),
    expand: () => {
      document.body.classList.toggle("expanded");
      map.resize();
    },
    names: () => {
      s.names = !s.names;
      sync();
    },
    ruler: toggleMeasure,
    undo: () => {
      s.points.pop();
      sync();
    },
    clear: () => {
      s.points = [];
      sync();
    },
    sunset: () => {
      if (s.layers.x && !s.inside) {
        s.sunset = !s.sunset;
        sync();
      }
    },
    full: () => {
      document.body.classList.toggle("large");
      document.body.classList.remove("expanded");
      map.resize();
      sync();
    },
    extras: () => {
      hideDialog();
      s.readOnly = !s.readOnly;
      if (!visible(L[s.selected])) {
        s.selected = "plateau";
        s.clicked = null;
      }
      if (s.readOnly && ["quartiers", "galerie", "est-ville"].includes(s.route) && s.mode === "route") {
        route("all");
        return;
      }
      render();
    },
    gallery: () => page("gallery"),
    plans: () => page("plans"),
    plan: (k) => page("plan", k),
    find: () => page("find"),
    sources: (k) => page("sources", k || ""),
    ref: (k) => page("ref", k),
    help: () => page("help"),
    notes: () => page("notes"),
    close: () => hideDialog(),
    "back-modal": backPage,
    "hide-picture": () => dom.light.close(),
    prev: () => prevNext(-1),
    next: () => prevNext(1),
    picture,
    enlarge: () => {
      let b = dom.modal.querySelector(".draw");
      let active = b.classList.toggle("enlarged");
      b.querySelector("[data-act=enlarge]").innerHTML = icon("full") + (active ? "Réduire" : "Agrandir");
      if (active) b.scrollIntoView({ block: "start" });
    },
    saveplan: savePlan,
    savepath(k) {
      let data = RELIEF.exporter(A, routes, k);
      const a = document.createElement("a");
      const url = URL.createObjectURL(
        new Blob([JSON.stringify(data, null, 2) + "\n"], { type: "application/json" }),
      );
      a.href = url;
      a.download = "Aincrad-02-" + k + ".json";
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 2000);
    },
    filter: (k) => {
      let pg = story.at(-1);
      pg.group = k;
      pg.scroll = 0;
      if (pg.kind === "sources") documentMode = k;
      showPage();
    },
    go: (id) => {
      hideDialog();
      showPanel();
      s.measuring = false;
      s.mode = "map";
      select(id);
    },
    step: (id) => select(id),
    detail: (id) => {
      s.mode = "map";
      s.highlight = null;
      nav(id, true);
      render();
    },
    center: () => {
      let a = L[s.selected];
      map.look(...(s.clicked || [a.x, a.y]), s.clicked ? Math.max(map.world.z, a.z, 6) : a.z);
      document.body.classList.remove("expanded");
    },
    route: (k) => {
      hideDialog();
      showPanel();
      if (["quartiers", "galerie", "est-ville"].includes(k)) s.readOnly = false;
      route(k);
    },
    elevation: (k) => {
      changeMode("height");
      map.fitRoute(routes[k]);
    },
    score: (k) => {
      s.score = +k;
      render();
    },
  };
  document.addEventListener("click", (event) => {
    let b = event.target.closest("button");
    if (!b || b.disabled) return;
    let { act, id, mode, layer: k } = b.dataset;
    if (k) layer(k);
    else if (mode) {
      showPanel();
      changeMode(mode);
    } else if (Object.hasOwn(actions, act)) actions[act](id);
  });
  for (const el of [dom.dialog, dom.light]) {
    el.addEventListener("click", (e) => {
      if (e.target !== el) return;
      const q = el.getBoundingClientRect();
      if (e.clientX >= q.left && e.clientX <= q.right && e.clientY >= q.top && e.clientY <= q.bottom) return;
      if (el === dom.light) el.close();
      else hideDialog();
    });
    el.addEventListener("cancel", (e) => {
      e.preventDefault();
      if (el === dom.light) el.close();
      else backPage();
    });
  }
  document.addEventListener("input", (event) => {
    const d = event.target;
    switch (d.id) {
      case "opacity":
        s[s.mode === "height" ? "level" : "opacity"] = d.value / 100;
        d.nextElementSibling.textContent = d.value + " %";
        map.paint();
        break;
      case "query":
        filterResults();
        break;
      case "towerLevel":
        openInside(d.value, true, true);
        break;
      case "grid":
      case "curves":
        s[d.id] = d.checked;
        map.paint();
        break;
    }
  });
  document.addEventListener("keydown", (e) => {
    if (e.isComposing || e.altKey || atelier.actif()) return;
    const k = e.key.toLowerCase(),
      search = k === "k" && (e.ctrlKey || e.metaKey);
    if (!search && (e.ctrlKey || e.metaKey)) return;
    if (dom.light.open) {
      if (k === "arrowright" || k === "arrowleft") {
        prevNext(k === "arrowright" ? 1 : -1);
        e.preventDefault();
      }
      return;
    }
    if (dom.dialog.open) {
      if (k === "enter" && e.target.id === "query") {
        e.preventDefault();
        $("matches").querySelector(".result")?.click();
      } else if (
        ["arrowright", "arrowleft"].includes(k) &&
        activePage === "plan" &&
        !e.target.closest(".plate")
      ) {
        let i = planKeys.indexOf(story.at(-1).id);
        page("plan", planKeys[(i + planKeys.length + (k === "arrowright" ? 1 : -1)) % planKeys.length]);
        e.preventDefault();
      }
      return;
    }
    if (e.target.closest("select")) return;
    if (
      e.target.closest("input[type=range]") &&
      ["arrowleft", "arrowup", "arrowright", "arrowdown", "home", "end"].includes(k)
    )
      return;
    const keyboard = {
      "=": "plus",
      "+": "plus",
      "-": "minus",
      0: "home",
      "/": "find",
      f: "full",
      l: "sunset",
      r: "names",
      m: "ruler",
      b: "survey",
      p: "plans",
      s: "sources",
    };
    let step = e.shiftKey ? 220 : 70,
      shift = { arrowleft: [-step, 0], arrowright: [step, 0], arrowup: [0, -step], arrowdown: [0, step] };
    if (Object.hasOwn(keyboard, k) || search) {
      actions[search ? "find" : keyboard[k]]();
    } else if (k === "escape") {
      if (s.measuring) toggleMeasure();
      else if (document.body.classList.contains("large")) actions.full();
      else if (document.body.classList.contains("expanded")) actions.expand();
      else if (s.inside) backSurface();
      else if (s.mode !== "map") changeMode("map");
      else home();
    } else if (k === "backspace" && s.measuring) actions.undo();
    else if (k === "c") {
      showPanel();
      changeMode("conf");
    } else if (Object.hasOwn(shift, k)) {
      if (e.target.closest("#content") && (k === "arrowup" || k === "arrowdown")) return;
      map.move(...shift[k]);
    } else return;
    e.preventDefault();
  });
  let handle = null,
    dragged = false;
  $("grip").addEventListener("pointerdown", (e) => {
    handle = e.clientY;
    dragged = false;
    $("grip").setPointerCapture(e.pointerId);
  });
  $("grip").addEventListener("pointerup", (e) => {
    if (handle === null || Math.abs(e.clientY - handle) < 18) return;
    dragged = true;
    document.body.classList.toggle("expanded", e.clientY < handle);
    handle = null;
  });
  $("grip").addEventListener("click", (e) => {
    if (dragged) {
      e.stopPropagation();
      dragged = false;
    }
  });
  function byUrl() {
    const [k, v] = qurl();
    hideDialog(false);
    s.mode = "map";
    s.highlight = null;
    if (Object.hasOwn(L, k)) {
      select(k, true, null, false, true);
      return;
    }
    select("plateau", true, null, false, true);
    if (k === "emprise" && /^\d+$/.test(v) && releves.at(v)) openObject(releves.at(v), true);
    else if (k === "mode" && ["height", "conf"].includes(v)) changeMode(v);
    else if (k === "trajet" && Object.hasOwn(routes, v)) route(v);
    else if (k === "interieur" && Object.hasOwn(A.interieurs, v)) openInside(v, true, true);
    else if (k === "plan" && Object.hasOwn(PLANS, v)) page("plan", v);
    else if (k === "ref" && Object.values(index).some((rows) => rows.some((r) => r.k === v))) page("ref", v);
    else if (["gallery", "plans", "sources"].includes(k))
      page(k, k === "sources" && Object.hasOwn(docKinds, v) ? v : "");
  }
  window.addEventListener("hashchange", byUrl);
  byUrl();
})();
