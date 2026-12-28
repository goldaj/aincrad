// Planches vectorielles originales. Lecture des indices et propositions d'assemblage.
(function (global) {
  "use strict";
  const PLANS = {},
    drawings = {};
  function plan(id, nom, title, appui, choix, preuves, ids, draw) {
    PLANS[id] = { nom, title, appui, choix, preuves, ids: ids.split(" ") };
    drawings[id] = draw;
  }
  const bg = "#102c3b",
    deep = "#0a2130",
    iv = "#fff0c8",
    ink = "#def2ea",
    aqua = "#77d8bc",
    green = "#244d48",
    fern = "#347265",
    water = "#376e89",
    blue = "#8dd6ec",
    gold = "#efbd69",
    clay = "#805439",
    faint = "#335162",
    rose = "#ffacc1",
    gray = "#a1bcc2",
    stone = "#385463",
    lav = "#d7b4ff";
  const round = (n) => Number(n.toFixed(2)),
    each = (n, fn) => Array.from({ length: n }, (_, i) => fn(i)).join("");
  const escape = (t) => String(t).replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
  const palette = (c, w, f, dash) =>
    `fill="${f || "none"}" stroke="${c || "none"}" stroke-width="${w}"${dash ? ' stroke-dasharray="' + dash + '"' : ""}`;
  const d = (path, c = gold, w = 2, f = "", dash = "") => `<path d="${path}" ${palette(c, w, f, dash)}/>`;
  const line = (x, y, x2, y2, c = gold, w = 2, dash) => d(`M${x} ${y}L${x2} ${y2}`, c, w, "", dash);
  const box = (x, y, a, b, c = gold, f = "", r = 0, w = 1.6, dash = "") =>
    `<rect x="${x}" y="${y}" width="${a}" height="${b}" rx="${r}" ${palette(c, w, f, dash)}/>`;
  const dot = (x, y, r, c = aqua, f = bg, w = 1.6, dash = "") =>
    `<circle cx="${x}" cy="${y}" r="${r}" ${palette(c, w, f, dash)}/>`;
  const oval = (x, y, rx, ry, c = aqua, f = bg, w = 1.6) =>
    `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" ${palette(c, w, f)}/>`;
  function txt(x, y, text, c = ink, size = 16, align = "start", font = "plain", halo = 1) {
    return `<text x="${x}" y="${y}" text-anchor="${align}" fill="${c}" font-family="${font === "serif" ? "Georgia, Times New Roman, serif" : font === "mono" ? "Consolas, monospace" : "Segoe UI, Arial, sans-serif"}" font-size="${size}" font-weight="${font === "bold" ? 650 : 450}" ${halo ? 'paint-order="stroke" stroke="' + bg + '" stroke-width="4"' : ""}>${escape(text)}</text>`;
  }
  const label = (x, y, t, c = ink, size = 16) => txt(x, y, t, c, size, "middle");
  const caps = (x, y, t, c = gray, align = "start") => txt(x, y, t, c, 14, align, "bold");
  const local = (x, y, items, s = 1, a = 0) =>
    `<g transform="translate(${x} ${y}) rotate(${a}) scale(${s})">${items}</g>`;
  const corner = (x, y, s, a) => local(x, y, d("M0 16V0H16", gold, 1.4) + dot(4, 4, 1.4, iv, iv, 1), s, a);
  const house = (x, y, s = 1, r = 0, c = gold) =>
    local(
      x,
      y,
      box(-15, -10, 30, 20, c, clay, 0, 1.8) + d("M-15 -10L-6 0H6L15 -10M-15 10L-6 0M6 0L15 10", c, 1.3),
      s,
      r,
    );
  const spruce = (x, y, s = 1) =>
    local(
      x,
      y,
      d("M0 0V-26", gray, 2) + d("M-11 -7L-5 -15H-9L-4 -21H-6L0 -33L6 -21H4L9 -15H5L11 -7Z", aqua, 1, green),
      s,
    );
  const tree = (x, y, s = 1, c = aqua) =>
    local(x, y, dot(0, 0, 11, c, green, 1.4) + d("M-8 1Q-9 -5 -3 -7M-2 2L5 -5M0 0L5 5", c, 1), s);
  const crown = (cx, cy, n, r, s) =>
    each(n, (i) =>
      tree(round(cx + r * Math.cos((i * 6.283) / n)), round(cy + r * Math.sin((i * 6.283) / n)), s),
    );
  const pin = (x, y, num, c = aqua) =>
    dot(x, y, 11, c, bg, 1.6) + txt(x, y + 5, num, c, 14, "middle", "bold");
  const dim = (x, y, span, text, rotate = 0, c = aqua) =>
    local(
      x,
      y,
      line(0, 0, span, 0, c, 1.4) +
        d(`M0 -7V7M-4 4L4 -4M${span} -7v14m-4 -3l8 -8`, c, 1.4) +
        label(span / 2, -8, text, c, 16),
      1,
      rotate,
    );
  const north = (x, y) =>
    local(
      x,
      y,
      d("M0 -16L-6 6L0 2L6 6Z", iv, 1, iv) +
        d("M0 -16V2L6 6Z", iv, 1, stone) +
        caps(0, -23, "N", iv, "middle"),
    );
  function schema(id) {
    const n = Object.keys(PLANS).indexOf(id) + 1,
      { nom, title } = PLANS[id];
    const clip = "";
    let pages = drawings[id]();
    const usingFans = id === "disque";
    let content = `<svg xmlns="http://www.w3.org/2000/svg" width="800" height="530" viewBox="0 0 800 530" role="img" aria-label="${escape(title)}"><title>${escape(title)} · interprétation du projet Aincrad</title>${clip}<g stroke="none" fill="none" stroke-linecap="round" stroke-linejoin="round">`;
    content +=
      box(0, 0, 800, 530, "none", bg) +
      each(31, (i) => line(25 * (i + 1), 63, 25 * (i + 1), 478, "#18394a", 1)) +
      each(16, (i) => line(20, 75 + i * 25, 780, 75 + i * 25, "#18394a", 1));
    content +=
      box(12, 12, 776, 506, faint, "", 3, 1) +
      corner(12, 12, 1, 0) +
      corner(788, 12, 1, 90) +
      corner(12, 518, 1, -90) +
      corner(788, 518, 1, 180);
    content +=
      caps(31, 43, "AINCRAD    /    02     ·     FEUILLE  " + String(n).padStart(2, "0"), gold) +
      txt(769, 45, nom, iv, 24, "end", "serif") +
      line(28, 60, 772, 60, faint, 1.3);
    content += pages + line(28, 480, 772, 480, faint, 1.3);
    content += line(32, 499, 52, 499, aqua, 3) + txt(62, 504, "Indice des œuvres", ink, 14);
    content += line(224, 499, 246, 499, gold, 2, "5 4") + txt(255, 504, "Choix du projet", ink, 14);
    if (usingFans) content += line(410, 499, 432, 499, lav, 2) + txt(441, 504, "Piste de fans", ink, 14);
    content += txt(766, 504, "Schéma interprété · hors échelle", gray, 14, "end");
    return content + "</g></svg>";
  }
  const bande = (x, y, n, w, h, col = gray) =>
    each(n, (i) => line(x + (i * w) / n, y, x + (i * w) / n, y + h, col, 0.85));
  const fleche = (x, y, a = 0, c = gold) => local(x, y, d("M-9 -4L0 0L-9 4Z", c, 1, c), 1, a);
  const titre = (x, y, t) => txt(x, y, t, iv, 20, "start", "serif");
  const roche = (x, y, w, h, top = aqua) =>
    local(
      x,
      y,
      box(0, 0, w, h, stone, "#4f4540") +
        each(Math.floor(w / 9), (i) => {
          const a = i * 9 + 4,
            b = ((Math.cos(i * 13.4) + 2) * h) / 4;
          return line(a, 2, a - 2, b, "#ab7e5b", 1.3) + line(a + 3, h * 0.75, a + 2, h - 1, "#735a4a", 2);
        }) +
        line(0, 0, w, 0, top, 3),
    );
  const cab = (x, y, w = 42, h = 30, c = gold) =>
    local(
      x,
      y,
      box(-w / 2, -h, w, h, c, stone) +
        d(
          "M" + (-w / 2 - 5) + " " + -h + "L0 " + (-h - 16) + "L" + (w / 2 + 5) + " " + -h + "Z",
          c,
          1.9,
          clay,
        ) +
        box(-4, -13, 8, 13, c, deep) +
        box(8, -h + 6, 5, 7, c, iv),
    );
  const redent = (x, y, w, h, n, c = iv) =>
    local(
      x,
      y,
      each(n, (i) =>
        d(
          "M" + round((i * w) / n) + " " + round((i * h) / n) + "h" + round(w / n) + "v" + round(h / n),
          c,
          1.55,
        ),
      ),
    );
  const paire = (x, y, champ, valeur, c = aqua) =>
    txt(x, y, champ, gray, 15) + txt(747, y, valeur, c, 16, "end", "bold");
  const coupes =
    typeof module === "object" ? require("./donnees/interieurs.json").interiors : global.ATLAS.interieurs;
  plan(
    "disque",
    "D’Urbus au labyrinthe",
    "Des pâturages aux lianes du sud",
    "Le récit fait passer des tables herbeuses au défilé puis aux bois. Les trois kilomètres jusqu’à Marome et le kilomètre du dernier village donnent deux repères de distance.",
    "Le diamètre de 9 920 m vient des superficies adoptées par le projet. Le tracé retient Taran comme dernier village. Le croquis collectif d’Atwiki guide la succession des masses sans fournir de mesure.",
    [2, 5, 7, 10, 20, 21, 50],
    "seuil urbus marome cuvette taran tour",
    () => {
      const pt = (x, y) => [235 + x * 0.036, 269 + y * 0.036],
        u = pt(-1000, -3950),
        m = pt(1121, -1829),
        t = pt(160, 3930);
      return (
        dot(235, 269, 180, iv, deep, 2.4) +
        dot(235, 269, 175, gray, "none", 0.8, "3 5") +
        north(52, 127) +
        each(18, (i) => {
          const x = [168, 239, 283, 131, 351, 187][i % 6] + Math.cos(i * 13.9) * 25,
            y = 145 + Math.floor(i / 6) * 61 + 21 * Math.sin(i * 12.98);
          return local(
            x,
            y,
            d("M-26 10L-21 -10L18 -10L28 10Z", green, 1, green) + oval(0, -10, 20, 4, fern, fern, 1),
            0.7 + Math.sin(i * 13) * 0.3,
          );
        }) +
        each(24, (i) =>
          tree(
            132 + 30 * (i % 8) + 7 * Math.cos(i),
            336 + 20 * Math.floor(i / 8) + Math.sin(i * 3) * 6,
            0.74,
            fern,
          ),
        ) +
        d(
          "M232 112L199 127L169 167L159 176L202 196L205 268L212 310L215 385L241 410L282 423",
          gold,
          2.8,
          "",
          "5 4",
        ) +
        d("M188 263Q196 313 171 330M219 258Q229 302 252 316", lav, 2) +
        line(...u, ...m, aqua, 1.7, "3 4") +
        dot(232, 112, 4, iv, iv) +
        dot(...u, 7, aqua, green) +
        dot(...m, 6, aqua, green) +
        dot(...t, 6, aqua, green) +
        dot(282, 423, 7, aqua, stone) +
        label(155, 132, "Urbus") +
        txt(247, 119, "Seuil", iv, 14) +
        txt(288, 206, "Marome") +
        txt(91, 241, "Prairies", aqua, 19, "start", "serif") +
        txt(227, 294, "Défilé", lav) +
        txt(166, 355, "Forêt du sud", aqua, 17) +
        label(206, 421, "Taran") +
        txt(297, 431, "Tour", iv) +
        titre(447, 105, "Distances sur le dessin") +
        caps(447, 134, "À VOL D’OISEAU") +
        paire(447, 170, "Pied des lacets → Urbus", "988 m", gold) +
        paire(447, 202, "Urbus → Marome", "3 000 m", gold) +
        paire(447, 234, "Éclaircie → Taran", "997 m", gold) +
        line(447, 251, 746, 251, faint) +
        caps(447, 280, "COUPE DE PRINCIPE") +
        roche(452, 343, 94, 34) +
        roche(553, 318, 64, 59) +
        roche(623, 348, 118, 29) +
        each(6, (i) => spruce(636 + i * 13, 348, 0.72)) +
        line(447, 377, 748, 377, iv, 3) +
        line(447, 302, 748, 302, gray, 4) +
        box(706, 303, 29, 44, aqua, deep) +
        txt(450, 402, "Sous-face du 3ᵉ", gray, 15) +
        txt(740, 402, "≈ 100 m · C263", aqua, 15, "end") +
        txt(447, 440, "Diamètre retenu · 9 920 m", gold, 16)
      );
    },
  );
  plan(
    "seuil",
    "L’arrivée à mi-falaise",
    "Quatre volées de pierre",
    "Aria fixe un départ à mi-falaise, sur la gauche en sortant. Quarante-huit marches sont comptées dans les traductions.",
    "La salle du premier étage s’arrête à la même adresse. Face au sud, la gauche est à l’est. Chaque volée compte ici 48 marches de 1/6 m de haut sur 1/3 m de giron.",
    [5, 23, 30],
    "seuil marches pied champ",
    () => {
      let v = titre(42, 99, "Plan des paliers") + north(358, 122) + roche(51, 131, 295, 31);
      for (let j = 0; j < 4; j++) {
        const y = 170 + j * 65;
        v +=
          box(111, y, 160, 29, iv, stone) +
          bande(112, y + 1, 48, 158, 27, gray) +
          pin(78, y + 15, j + 1) +
          fleche(193, y + 15, j % 2 ? 180 : 0, gold) +
          box(j % 2 ? 87 : 271, y, 24, j === 3 ? 65 : 94, gold, clay);
      }
      return (
        v +
        box(85, 151, 27, 47, aqua, deep) +
        txt(119, 145, "Porte du 2ᵉ", aqua, 14) +
        label(176, 449, "Vers Urbus", gold) +
        fleche(99, 445, 90) +
        line(398, 86, 398, 451, faint) +
        titre(427, 99, "Coupe dépliée") +
        roche(443, 134, 41, 227) +
        d("M484 247L714 361H484Z", gold, 1.4, stone) +
        each(4, (i) => redent(484 + 56 * i, 247 + 28 * i, 56, 28, 12)) +
        line(484, 247, 714, 247, gray, 1, "5 5") +
        line(428, 361, 756, 361, aqua, 2) +
        dim(737, 247, 114, "32 m", 90, gold) +
        txt(510, 162, "C033  ·  48 marches", aqua, 17) +
        txt(510, 193, "par volée sur ce plan", gold) +
        txt(510, 228, "Seuil à +32 m", iv) +
        label(580, 400, "4 × 8 m de descente", gold, 17) +
        label(580, 430, "Paliers exclus du dénivelé", gray, 15)
      );
    },
  );
  function ville(cx, cy, r, n, ouvert) {
    return (
      dot(cx, cy, r, aqua, clay, 2.5) +
      dot(cx, cy, r - 11, iv, deep, 1) +
      each(n, (i) => {
        const deg = (i * 360) / n;
        if (ouvert.some((x) => Math.abs(deg - x) < 8)) return "";
        return local(cx, cy, house(0, -r + 30, 0.61, 0, i % 5 ? gold : iv), 1, deg);
      })
    );
  }
  plan(
    "urbus",
    "Urbus · plan bas",
    "Les quatre secteurs de la mesa",
    "Le grand axe sud-nord rejoint le portail. Une autre place se trouve à l’est. Le livret du film distingue le marché, les habitations, les pâtures et les ruelles septentrionales.",
    "Le cercle extérieur donne le diamètre de la mesa. Le plan bas réserve les deux axes principaux et interprète les ruelles. Les ponts se lisent sur le plan haut.",
    [6, 9, 13, 14, 18, 26, 31, 32],
    "urbus porte-sud portail porte-est porte-nord porte-ouest",
    () =>
      ville(222, 265, 153, 36, [0, 90, 180, 270]) +
      north(46, 125) +
      line(60, 265, 388, 265, gold, 7) +
      line(222, 101, 222, 427, gold, 7) +
      dot(222, 265, 33, iv, stone) +
      dot(222, 265, 7, aqua, green) +
      dot(302, 265, 15, aqua, green) +
      box(246, 256, 17, 17, aqua, deep) +
      each(2, (i) => each(5, (j) => box(206 + i * 25, 322 + j * 8, 6, 6, gold, clay))) +
      bande(127, 301, 6, 32, 31, aqua) +
      d("M222 196H171V172H147", gray, 3) +
      label(222, 155, "Venelles", ink) +
      label(140, 253, "Savane", aqua) +
      label(319, 243, "Est", aqua) +
      label(222, 313, "Marché", iv) +
      dim(69, 451, 306, "C035  ·  300 m") +
      titre(431, 107, "De la porte au portail") +
      each(
        4,
        (i) =>
          pin(449, 151 + i * 51, i + 1) +
          txt(
            478,
            157 + i * 51,
            [
              "Entrer par la porte du sud",
              "S’arrêter à 10 m  ·  C070",
              "Passer entre les auvents",
              "Monter le grand escalier",
            ][i],
            ink,
            16,
          ),
      ) +
      roche(433, 364, 42, 51) +
      roche(702, 364, 42, 51) +
      line(475, 415, 702, 415, iv, 3) +
      cab(511, 415, 29, 26) +
      cab(552, 415, 29, 21) +
      cab(670, 415, 29, 28) +
      d("M594 414V392A12 12 0 0 1 618 392V414", aqua, 4) +
      label(588, 445, "La roche fait enceinte", aqua),
  );
  function arche(x, y, r) {
    return local(
      x,
      y,
      d("M-68 0V-63 A68 68 0 0 1 68 -63V0 H50V-63 A50 50 0 0 0 -50 -63V0 Z", aqua, 2, stone) +
        each(13, (j) => local(0, -63, line(-50, 0, -68, 0, iv, 1), 1, j * 15)) +
        each(3, (j) => line(-68, -16 * j, -50, -16 * j, iv, 1) + line(50, -16 * j, 68, -16 * j, iv, 1)),
      r,
    );
  }
  plan(
    "portail",
    "L’arche et la fenêtre",
    "Coupe de la place du portail",
    "Le portail de cinq mètres est une arche de pierres empilées. La fenêtre haute du bâtiment à l’est plonge vers le centre.",
    "La coupe rapproche les bâtiments pour montrer l’oblique de la vue. La hauteur de la pièce et le rayon intérieur de l’arche sont proposés.",
    [6, 13, 18],
    "portail place escalier eglise",
    () =>
      titre(48, 103, "Façade ouverte") +
      arche(180, 351, 1.55) +
      line(55, 351, 306, 351, gray, 3) +
      dim(102.5, 391, 155, "5 m · C036") +
      txt(180, 441, "Pierres superposées", iv, 17, "middle") +
      line(337, 84, 337, 448, faint) +
      titre(369, 103, "Depuis la pièce haute") +
      cab(665, 364, 148, 183) +
      line(590, 231, 739, 231, iv, 3) +
      line(591, 287, 739, 287, iv, 3) +
      box(586, 199, 14, 26, aqua, deep) +
      redent(614, 232, 88, 55, 14) +
      redent(702, 288, -88, 76, 15) +
      arche(431, 364, 0.49) +
      line(369, 365, 754, 365, gray, 3) +
      line(428, 316, 597, 211, blue, 2.5, "7 4") +
      dot(597, 211, 4, blue, iv) +
      label(507, 195, "Fenêtre", blue) +
      line(504, 202, 579, 210, blue, 1.5) +
      label(622, 400, "Édifice oriental", gold) +
      label(431, 400, "Place", aqua) +
      txt(378, 441, "Hauteur et recul de projet", gray, 15),
  );
  plan(
    "couronne",
    "Urbus · plan haut",
    "Une dalle, sept ponts et la crête annulaire",
    "Le texte traduit de Curable Pain situe un petit disque au-dessus de la place et sept passages de pierre menant à la couronne. Un pont fait moins de deux mètres de large.",
    "Les angles reprennent les sept tracés de la coupe haute. Le pont de l’échelle part au nord-ouest. L’épaisseur de pierre et les largeurs sont exagérées sur le dessin.",
    [33, 34, 35],
    "crete disque maison-haute portail",
    () => {
      const q = coupes.couronne;
      return (
        dot(227, 272, 169, iv, clay) +
        dot(227, 272, 158, gray, deep) +
        north(47, 130) +
        each(42, (i) => local(227, 272, house(0, -133, 0.55, 0, faint), 1, (i * 360) / 42)) +
        [q.spine, ...q.annexes.slice(1)]
          .map((l, i) => {
            const a = Math.atan2(l[0][1] + 3950, l[0][0] + 1000);
            return (
              local(227, 272, box(0, -2.5, 161, 5, aqua, stone, 0, 1), 1, (a * 180) / Math.PI) +
              pin(227 + Math.cos(a) * 110, 272 + Math.sin(a) * 110, i + 1, i === 0 ? gold : aqua)
            );
          })
          .join("") +
        dot(227, 272, 11, iv, clay, 2.4) +
        dot(227, 272, 5, gold, deep) +
        label(120, 98, "Échelle", gold) +
        line(138, 102, 171, 117, gold, 1.3) +
        titre(443, 107, "Coupe au-dessus de la place") +
        roche(443, 177, 23, 126) +
        roche(725, 177, 23, 126) +
        box(466, 177, 259, 5, iv, stone) +
        box(572, 172, 46, 15, aqua, stone) +
        arche(595, 303, 0.44) +
        line(466, 303, 724, 303, iv, 2) +
        cab(512, 303, 31, 34) +
        cab(667, 303, 41, 46) +
        dim(572, 151, 46, "≈ 10 m", 0, aqua) +
        dim(419, 177, 126, "≈ 40 m", -270) +
        paire(432, 342, "C047 · Crête", "< 5 m") +
        paire(432, 370, "C049 · Dalle", "≈ 1 m d’épaisseur") +
        paire(432, 398, "C050 · Passages", "7 ponts") +
        paire(432, 426, "C051 · Largeur", "< 2 m")
      );
    },
  );
  plan(
    "galerie",
    "La maison du nord",
    "Un passage sous la ville",
    "Une ouverture d’un mètre de haut sur quatre-vingts centimètres de large mène à vingt marches. La galerie dépasse cinquante mètres et se termine au pied d’une échelle.",
    "La relation verticale est liée à la coupe haute. Les 41 m de montée mesurés sur le plan ne font pas de l’estimation d’environ 50 m donnée par le texte une cote exacte.",
    [32, 34],
    "maison-haute crete disque",
    () =>
      titre(48, 102, "Plan · sous la rue") +
      north(314, 121) +
      d("M158 164H99V224H127V297H178V374H157", gold, 15) +
      d("M158 164H99V224H127V297H178V374H157", deep, 10) +
      box(117, 361, 65, 57, iv, stone) +
      box(145, 351, 18, 24, gold, deep) +
      each(9, (i) => line(146, 353 + i * 2.35, 162, 353 + i * 2.35, iv, 0.9)) +
      dot(158, 164, 9, aqua, deep) +
      txt(178, 168, "Échelle", aqua) +
      txt(201, 394, "Maison", iv) +
      txt(206, 229, "Galerie", gold) +
      txt(206, 254, "> 50 m · C056", aqua, 15) +
      line(137, 232, 193, 232, gray) +
      label(184, 447, "Trajet simplifié", gray, 15) +
      line(352, 89, 352, 448, faint) +
      titre(383, 102, "Coupe · de la maison à l’arête") +
      roche(668, 160, 52, 218) +
      box(659, 161, 15, 212, gold, deep) +
      bande(662, 162, 2, 20, 212, gold) +
      each(32, (i) => line(660, 166 + i * 6.37, 674, 166 + i * 6.37, iv, 1.2)) +
      cab(425, 310, 68, 66) +
      redent(458, 310, 82, 61, 20) +
      line(540, 372, 662, 372, iv, 3) +
      line(382, 310, 672, 310, gray, 1, "5 5") +
      txt(394, 200, "Trappe · 1 m × 0,80 m", aqua, 15) +
      dim(743, 161, 210, "41 m au plan", 90, gold) +
      txt(641, 149, "Crête à +40 m", gold, 15, "end") +
      txt(383, 369, "20 marches", aqua, 15) +
      txt(388, 427, "Sol de la galerie à −1 m", gold, 16),
  );
  plan(
    "marome",
    "Marome et le filon",
    "De la route des provisions au petit vallon",
    "Le village se trouve environ trois kilomètres au sud-est d’Urbus. Des boutiques, le travail du métal et un filon voisin sont évoqués dans des passages distincts.",
    "Nous avons réuni les indices sur un même plan. L’atelier et le départ du chemin minier tiennent le côté est du village. Le dessin ne permet pas de déduire une activité commerciale régulière.",
    [10, 32],
    "marome forge filon chemin-marome",
    () =>
      north(735, 133) +
      titre(41, 99, "Bourg ouvert") +
      dot(111, 162, 31, aqua, clay) +
      dot(111, 162, 21, iv, deep) +
      label(109, 217, "Urbus", aqua) +
      line(132, 184, 354, 295, aqua, 2.2, "5 5") +
      local(255, 215, label(0, 0, "≈ 3 km · C040", aqua, 16), 1, 26.6) +
      d("M136 167Q230 164 287 225T371 275H461M368 268V347L521 393L622 386", gold, 3) +
      each(13, (i) => local(373, 278, house(0, -74, 0.77, 0, i === 2 ? iv : gold), 1, i * 24 + 11)) +
      house(330, 288, 0.66, 89) +
      house(391, 249, 0.7) +
      house(431, 277, 0.76) +
      label(371, 176, "Marome", iv, 20) +
      txt(477, 274, "Atelier", gold) +
      txt(199, 348, "Pâturages", aqua) +
      line(368, 348, 287, 344, gold, 2, "5 5") +
      d("M529 348L558 319L598 316L626 326L700 322L738 372L719 394L679 358L580 348Z", aqua, 1.8, clay) +
      d("M595 412L639 398L699 404L728 440H602Z", aqua, 1.8, clay) +
      d("M611 340L624 334L635 348L653 330L661 349", blue, 3) +
      pin(638, 373, "1", iv) +
      label(620, 291, "Vallon du métal", iv, 18) +
      line(39, 406, 413, 406, faint) +
      txt(42, 438, "1   Le filon affleure en retrait du chemin.", gray, 15),
  );
  plan(
    "vallon",
    "Le replat rocheux",
    "Cinq mètres au-dessus du sentier",
    "La montée puis la descente donnent le même écart de niveau entre l’étroite corniche et le fond du vallon.",
    "Dans le modèle, le chemin est à +3 m et la corniche à +8 m. Le bloc du dessus et le versant opposé sont plus hauts. La mise au point porte sur le petit ressaut.",
    [7, 15, 16],
    "vallon replat aride",
    () =>
      titre(43, 105, "Le passage vu en travers") +
      d(
        "M39 152H147L162 183L186 187L207 249L238 266H313L334 371H619L634 307L672 296L688 199L718 195L731 143H764V410H39Z",
        iv,
        2,
        clay,
      ) +
      each(14, (i) => line(50 + 11 * i, 209 + i * 3.1, 53 + 11 * i, 343 + (i % 4) * 11, "#ab7e5b", 1.3)) +
      d("M42 367L135 363L172 371L262 355L315 361M658 374L678 361L709 367L750 363", gold, 1.5) +
      line(235, 266, 314, 266, aqua, 4) +
      dim(358, 267, 104, "5 m", 90) +
      line(246, 239, 459, 365, blue, 1.9, "5 5") +
      dot(246, 239, 6, aqua, green) +
      txt(239, 219, "Replat", aqua, 17) +
      txt(489, 350, "Fond du vallon", iv) +
      txt(374, 155, "C037 · Hauteur du replat", aqua, 18) +
      txt(374, 185, "Le sol du vallon sert de départ.", gray, 16) +
      each(6, (i) => d("M" + (419 + i * 24) + " 372l-3 -8m3 8l6 -13", aqua, 1.65)) +
      label(397, 448, "La cote concerne la corniche, pas le sommet des deux roches.", ink),
  );
  plan(
    "pont",
    "Le pont naturel",
    "Le sol du ravin sous la route",
    "Le pont de roche traverse une faille entre les pâturages. La profondeur d’une dizaine de mètres est donnée par la traduction chinoise.",
    "Le tablier relie les rives à +6 m. Le fond au centre du passage atteint −4 m. La voûte, le profil des talus et les cotes d’implantation complètent le dessin.",
    [11, 19],
    "ravin pont rive creux",
    () =>
      titre(39, 99, "Coupe le long du chemin") +
      d(
        "M41 178H756V368H572L558 344L536 297L498 246Q388 151 277 248L259 294L233 333L211 368H41Z",
        iv,
        2,
        clay,
      ) +
      d(
        "M43 198H286L361 188H470L580 205L753 201M52 231L147 227L190 244L240 227M555 255L582 237L702 244L743 237",
        gold,
        1,
      ) +
      each(16, (i) =>
        line(74 + i * 8, 250 + Math.sin(i) * 6, 71 + i * 8, 347 - (i % 7) * 4, "#9f7356", 1.5),
      ) +
      line(42, 177, 754, 177, aqua, 4) +
      line(221, 369, 572, 369, gold, 2.4) +
      each(11, (i) => oval(240 + i * 30, 366, 4 + (i % 4), 2 + (i % 3), gray, stone, 1)) +
      dim(391, 178, 191, "≈ 10 m · C259", 90, aqua) +
      txt(66, 157, "Pâturage · +6 m", gold) +
      txt(632, 157, "Vers le creux", iv) +
      fleche(747, 141) +
      label(390, 404, "Fond · −4 m", gold) +
      label(392, 444, "Deux hauteurs au même point du disque", iv, 17),
  );
  plan(
    "jardin",
    "Le jardin caché",
    "Le courant et la clairière du bord sud",
    "Le jardin est sur une mesa, protégé par des parois. Une source, un arbre et une cabane entourent la sortie du courant. Un rocher de deux mètres se trouve près de l’abri.",
    "La clairière est dessinée à +48 m et le point haut du conduit à +57,2 m. Le jardin reste accessible par la galerie. La coupe intérieure suit les mêmes deux seuils.",
    [8, 17],
    "grotte issue jardin arbre cabane rocher",
    () =>
      titre(39, 102, "Plan de la clairière") +
      north(342, 129) +
      oval(197, 272, 153, 129, iv, clay) +
      oval(197, 272, 137, 116, aqua, green) +
      each(40, (i) =>
        oval(
          round(197 + 146 * Math.cos(i * 0.157)),
          round(272 + 122 * Math.sin(i * 0.157)),
          8,
          6,
          gold,
          clay,
          1,
        ),
      ) +
      d("M103 220Q95 239 137 247L150 264", blue, 5) +
      oval(153, 266, 16, 11, blue, water) +
      d("M105 220Q147 230 179 267L234 279", gold, 2.4, "", "5 4") +
      tree(190, 251, 1.77) +
      house(245, 279, 0.87) +
      box(241, 294, 34, 13, gold, deep) +
      bande(242, 294, 9, 33, 13, aqua) +
      dot(230, 310, 4, iv, stone) +
      txt(107, 208, "Courant", blue, 14) +
      txt(105, 298, "Source", blue) +
      txt(187, 221, "Arbre", aqua) +
      txt(276, 260, "Abri", iv, 16, "middle") +
      label(217, 336, "Rocher", iv, 15) +
      label(195, 435, "Un seul arbre dans l’enclos", ink) +
      line(376, 96, 376, 453, faint) +
      titre(400, 102, "De l’eau à la lumière") +
      d("M411 171H508L543 147H613L633 228H709L725 168H752V288H411Z", gray, 1.6, clay) +
      d("M411 179Q452 209 497 201T573 212L632 230", deep, 18) +
      d("M411 179Q452 209 497 201T573 212L632 230", blue, 3.8) +
      label(467, 158, "Grotte", blue) +
      label(669, 255, "Jardin", aqua) +
      txt(405, 313, "Pente du conduit proposée", gold, 15) +
      cab(617, 425, 66, 46) +
      line(412, 425, 745, 425, gray) +
      d("M472 425L470 401L482 371L504 367L515 386L518 425Z", aqua, 1.8, stone) +
      dim(443, 367, 58, "2 m", 90) +
      dim(470, 452, 48, "1,5 m") +
      txt(678, 408, "C038", aqua, 14) +
      txt(678, 430, "C039", aqua, 14),
  );
  plan(
    "ovale",
    "Les deux cuvettes",
    "Le creux du pont et le grand ovale",
    "Après le pont, une première cuvette porte un rideau d’arbustes. Plus tard, une vue en surplomb donne environ deux cents mètres sur cinquante pour la prairie qui commande le défilé.",
    "Le premier creux mesure ici une centaine de mètres de large. Le grand axe de la seconde cuvette est tourné au sud. La ligne entre les deux reste une liaison proposée.",
    [11, 19, 20],
    "creux point-vue cuvette gorge defile",
    () =>
      titre(39, 102, "Après le pont") +
      oval(188, 222, 115, 74, aqua, green) +
      each(28, (i) =>
        tree(round(188 + 111 * Math.cos(i * 0.2244)), round(222 + 74 * Math.sin(i * 0.2244)), 0.63),
      ) +
      d("M348 137L218 219L148 232L96 227", gold, 2.1, "", "4 5") +
      label(187, 209, "Petit creux", iv) +
      label(185, 332, "Arbustes bas", aqua) +
      d("M170 308L157 288", aqua, 1.2) +
      txt(41, 392, "Une traverse libre rejoint", gold, 16) +
      txt(41, 419, "les prairies centrales.", gold, 16) +
      line(376, 91, 376, 451, faint) +
      titre(399, 102, "Avant le défilé") +
      north(723, 127) +
      oval(570, 277, 49, 148, iv, clay) +
      oval(570, 277, 36, 142, aqua, green) +
      d("M564 132L571 201L567 278L570 425Q572 439 585 449", gold, 2.8, "", "5 4") +
      dim(654, 135, 284, "≈ 200 m · C260", 90) +
      dim(534, 273, 72, "50 m") +
      d("M422 213L457 201L461 176L494 184L510 224L475 240L426 234Z", gold, 1.4, clay) +
      tree(488, 207, 0.8) +
      line(500, 210, 553, 242, blue, 1.6, "4 4") +
      txt(447, 267, "Vue", blue) +
      label(581, 462, "Vers la gorge", iv),
  );
  plan(
    "foret",
    "La vue vers Taran",
    "Une distance et deux directions",
    "La chaussée sort du couvert. La tour apparaît dans la brume. Un village est situé à environ un kilomètre vers le sud-est du point de vue.",
    "Le dessin retient Taran. La cote en ligne droite ne mesure ni la route sinueuse ni la distance entre le village et la tour. La visée vers les cornes est un axe de lecture.",
    [1, 21, 22],
    "lisiere dalles voie taran tour",
    () =>
      titre(38, 106, "De l’éclaircie aux deux cornes") +
      north(740, 134) +
      each(7, (j) =>
        each(20, (i) => {
          const x = 70 + i * 33 + 6 * Math.cos(4 * j + i),
            y = 162 + j * 39 + 12 * Math.sin(i * 17 + j * 1.7);
          return (x > 264 && x < 410 && y > 306) || (x > 588 && y > 332)
            ? ""
            : tree(x, y, 0.76 + Math.sin(j + i * 2.7) * 0.15, fern);
        }),
      ) +
      d("M115 154L135 193L148 241L241 265L270 307L315 323L320 349", bg, 9) +
      d("M115 154L135 193L148 241L241 265L270 307L315 323L320 349", gold, 3.3) +
      line(115, 154, 632, 394, blue, 1.6, "6 6") +
      line(115, 154, 320, 349, aqua, 2.4, "5 5") +
      dot(115, 154, 6, iv, green) +
      label(132, 139, "Éclaircie", ink) +
      dot(320, 349, 29, aqua, clay) +
      dot(320, 349, 22, iv, stone) +
      dot(328, 348, 7, iv, deep) +
      local(244, 215, label(0, 0, "≈ 1 km · C262", aqua), 1, 43) +
      label(316, 406, "Taran", iv, 19) +
      dot(632, 394, 36, iv, stone) +
      crown(632, 394, 7, 22, 0.34) +
      label(632, 452, "Labyrinthe", iv) +
      label(503, 292, "Axe vers les cornes", blue) +
      txt(55, 331, "Dalles", gold) +
      line(102, 320, 153, 243, gold, 1.2) +
      txt(45, 456, "L’angle exact du regard est proposé.", gray, 15),
  );
  plan(
    "taran",
    "Taran",
    "La seconde mesa habitée",
    "Le texte japonais de Rondo décrit une petite enceinte rocheuse, de hauts bâtiments et une place ronde à l’est. La taverne se trouve près d’une source.",
    "L’enceinte mesure ici 190 m de diamètre. Nous plaçons la source à l’ouest de la rue et réservons les plus hautes façades à la place. Le rapport de volume du texte ne fixe aucune hauteur.",
    [1, 3, 4, 21],
    "taran taverne eau-t place-t fenetre",
    () =>
      ville(223, 266, 158, 31, [0, 90]) +
      north(46, 125) +
      line(223, 97, 223, 266, gold, 6) +
      line(223, 266, 394, 266, gold, 6) +
      dot(279, 266, 42, aqua, stone) +
      dot(279, 266, 32, gray, deep, 1, "3 3") +
      each(10, (i) => local(279, 266, house(0, -54, 0.48), 1, i * 30 + 7)) +
      oval(176, 226, 11, 10, blue, water) +
      d("M163 190Q147 221 176 225", blue, 4) +
      house(200, 204, 0.78, 15, iv) +
      pin(157, 240, "1", blue) +
      pin(198, 180, "2", gold) +
      pin(278, 265, "3") +
      dim(65, 449, 316, "190 m sur le plan", 0, gold) +
      titre(421, 106, "Une rue et deux places de vie") +
      each(
        3,
        (i) =>
          pin(443, 148 + i * 40, i + 1, [blue, gold, aqua][i]) +
          txt(473, 154 + i * 40, ["L’eau au bord du chemin", "La taverne", "La place de l’est"][i]),
      ) +
      cab(465, 384, 52, 66) +
      cab(518, 384, 46, 99) +
      cab(687, 384, 68, 106) +
      line(432, 384, 749, 384, gray) +
      line(559, 384, 648, 384, aqua, 3) +
      txt(427, 425, "Volume relatif > 2 fois · C032", aqua, 16) +
      txt(427, 448, "Hauteurs non déduites de ce rapport", gray, 15),
  );
  plan(
    "fenetre",
    "Fenêtre et atelier",
    "Du sud-ouest au nord-ouest de la place",
    "La séparation entre la fenêtre et l’étal dépasse vingt mètres en oblique. Le tapis de travail est mobile et la lumière des réverbères se reflète sur le métal.",
    "La carte ménage 38,6 m de distance en plan. Avec 8 m d’écart vertical, la visée atteint environ 39,4 m. La fenêtre se trouve à gauche en bas du plan orienté au nord.",
    [3, 4],
    "fenetre tapis place-t lanternes",
    () =>
      titre(43, 102, "La place en plan") +
      north(345, 117) +
      dot(210, 280, 128, iv, stone) +
      dot(210, 280, 117, gray, deep) +
      each(10, (i) => local(210, 280, dot(0, -111, 3, iv, gold), 1, 18 + 36 * i)) +
      local(87, 402, house(0, 0, 1.4), 1, -30) +
      local(146, 205, box(-14, -9, 28, 18, iv, "#974942"), 1, 15) +
      line(87, 402, 146, 205, blue, 2, "6 4") +
      dot(87, 402, 4, blue, iv) +
      label(202, 180, "Tapis", aqua) +
      txt(118, 437, "Fenêtre", blue) +
      label(221, 310, "Est", gray) +
      line(375, 91, 375, 448, faint) +
      titre(404, 102, "La visée en coupe") +
      cab(445, 329, 75, 129) +
      box(468, 247, 14, 24, blue, deep) +
      line(482, 251, 727, 329, blue, 2, "5 4") +
      line(405, 329, 748, 329, iv, 2) +
      box(708, 324, 33, 5, iv, "#974942") +
      dim(501, 251, 78, "8 m", 90, gold) +
      local(615, 262, label(0, 0, "39,4 m", blue), 1, 18) +
      dim(483, 375, 244, "38,6 m à plat", 0, gold) +
      txt(409, 430, "Texte japonais  ·  > 20 m en oblique", aqua, 17) +
      txt(409, 453, "C031  ·  point de vue en hauteur", gray, 15),
  );
  plan(
    "tour",
    "La tour du labyrinthe",
    "Vingt niveaux dans un fût de 250 mètres",
    "Le fût présente deux pointes courbes. Le diamètre est estimé à 250 m et la distance à la sous-face du troisième plateau à une centaine de mètres. Les vingt niveaux sont intérieurs à la tour.",
    "Dix-neuf tranches de 4,6 m précèdent la dernière de 12,6 m. Chaque mesure inclut la dalle. Le sol de la tour sert de zéro au modèle.",
    [12, 22],
    "tour seuil-tour cornes arene spirale",
    () => {
      let v =
        titre(43, 101, "Coupe verticale · du 2ᵉ au 3ᵉ") +
        box(40, 150, 709, 12, gray, stone) +
        box(40, 393, 709, 16, gray, stone) +
        box(112, 162, 578, 231, aqua, deep) +
        each(19, (i) =>
          line(
            112,
            round(393 - (i + 1) * 10.626),
            690,
            round(393 - (i + 1) * 10.626),
            i % 5 === 4 ? aqua : faint,
            1.2,
          ),
        ) +
        box(113, 163, 576, 28, gold, clay) +
        each(3, (i) => box(150 + i * 215, 192, 9, 200, gold, stone, 0, 0.7)) +
        dim(87, 162, 231, "≈ 100 m · C263", 90) +
        dim(112, 446, 578, "≈ 250 m de diamètre · C264") +
        label(408, 183, "20   ·   arène et galerie finale", iv, 16) +
        label(404, 265, "19 niveaux de 4,60 m", iv, 18) +
        label(406, 296, "Dernier sol à +87,40 m", gold, 16) +
        txt(682, 133, "Sous-face du troisième plateau", iv, 16, "end") +
        txt(682, 381, "Parvis · 0 m", aqua, 15, "end");
      return (
        v +
        each(2, (i) =>
          local(
            i ? 690 : 112,
            206,
            d(
              i ? "M-14 3Q64 -25 36 -39Q46 -18 -9 -20Z" : "M14 3Q-64 -25 -36 -39Q-46 -18 9 -20Z",
              iv,
              1.2,
              clay,
            ),
          ),
        )
      );
    },
  );
  plan(
    "sommet",
    "L’arène et la vis",
    "Le seuil aux arbres noueux",
    "La salle dépasse cent mètres de diamètre. Un dernier tour de vis le long de la paroi conduit au battant sculpté. Le récit donne 785 m pour un tour.",
    "Le cercle extérieur de 250 m donne 785,4 m de circonférence. Sur le dessin, le centre du passage, en retrait de neuf mètres, parcourt environ 729 m à plat. La visée verticale et le diamètre de l’arène sont proposés.",
    [12, 22, 27],
    "vantaux arene spirale racines",
    () =>
      dot(219, 274, 173, iv, stone) +
      dot(219, 274, 150, gray, deep) +
      dot(219, 274, 160, gold, "none", 3, "6 4") +
      each(72, (i) => local(219, 274, line(0, -153, 0, -169, gold, 1.2), 1, i * 5)) +
      dot(219, 274, 91, aqua, stone) +
      dot(219, 274, 79, gray, deep) +
      each(34, (i) => local(219, 274, dot(0, -85, 2.4, gold, iv, 0.8), 1, (i * 360) / 34)) +
      line(150, 185, 219, 274, gold, 3) +
      line(219, 274, 219, 114, gold, 3) +
      dim(128, 275, 182, "> 100 m · C266") +
      label(219, 310, "Arène · 132 m", gold, 15) +
      fleche(378, 278, 90) +
      fleche(60, 262, 270) +
      pin(165, 202, "1") +
      pin(219, 115, "2") +
      titre(422, 110, "Sur le même aplomb") +
      pin(439, 152, "1") +
      txt(461, 158, "Vantaux et deux vasques", iv) +
      pin(439, 190, "2") +
      txt(461, 196, "Porte du plateau supérieur", iv) +
      line(420, 232, 748, 232, gray) +
      line(420, 340, 748, 340, gray) +
      redent(445, 340, 274, -108, 24, gold) +
      txt(430, 256, "+100 m", aqua, 15) +
      txt(736, 328, "+87,4 m", gold, 15, "end") +
      paire(423, 379, "C267 · Un tour", "785 m") +
      paire(423, 409, "Rayon de marche", "116 m", gold) +
      paire(423, 439, "Longueur à plat", "≈ 729 m", gold),
  );
  plan(
    "fermes",
    "Deux terrasses de fruitiers",
    "Composition du versant est",
    "Les pâturages et le relief en table donnent la matière du paysage. Aucun passage du registre ne fixe un verger à cet emplacement.",
    "Une branche mène à la carrière, une autre descend en forêt. Le pressoir et les arbres sont proposés. Les deux rectangles reprennent les inclinaisons respectives des murets du plan.",
    [2, 21],
    "verger pressoir pigeonnier",
    () => {
      const parcelle = (x, y, n, a) =>
        local(
          x,
          y,
          box(-93, -62, 188, 128, gold, green) +
            each(6, (j) => each(n, (i) => tree(-78 + i * 19, -47 + j * 19, 0.62, gold))) +
            each(2, (i) => line(-98, -57 + i * 117, 99, -57 + i * 117, iv, 2.4)),
          1,
          a,
        );
      return (
        titre(41, 104, "Du pressoir à la forêt") +
        north(749, 122) +
        parcelle(223, 356, 9, -13.18) +
        parcelle(573, 174, 8, -8.02) +
        d("M58 359L379 260L723 417M72 138L379 260", gold, 3, "", "6 5") +
        house(410, 237, 1.3, -9.17, iv) +
        house(358, 295, 0.81, 12) +
        txt(299, 202, "Pressoir", iv) +
        line(379, 206, 405, 226, iv) +
        label(144, 193, "Du pigeonnier", gold) +
        label(96, 322, "Carrière", gold) +
        txt(727, 449, "Vers le bois", gold, 16, "end") +
        txt(436, 328, "8 et 9 rangées de 6 arbres", iv, 16) +
        txt(440, 359, "Composition de projet", gray, 15)
      );
    },
  );
  global.PLANS = PLANS;
  global.schema = schema;
})(typeof module !== "undefined" ? module.exports : window);
