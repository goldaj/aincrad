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
  const pin = (x, y, num, c = aqua) => dot(x, y, 11, c, bg, 1.6) + txt(x, y + 5, num, c, 14, "middle", "bold");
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
  const flag = (x, y, color = gold, a = 0, sz = 1) =>
    local(x, y, d("M0 0L-10 -5L-7 0L-10 5Z", color, 1, color), sz, a);
  const steps = (x, y, n, w = 30, h = 6, rot = 0) =>
    local(
      x,
      y,
      box(-w / 2, 0, w, h * n, aqua, stone) +
        each(n - 1, (i) => line(-w / 2, (i + 1) * h, w / 2, (i + 1) * h, aqua, 1)),
      1,
      rot,
    );
  const wave = (x, y, w, c = blue) =>
    local(
      x,
      y,
      each(Math.floor(w / 18), (i) => d("M" + 18 * i + " 0q4 -4 9 0t9 0", c, 1.3)),
    );
  const doorway = (x, y, s = 1, c = aqua) =>
    local(
      x,
      y,
      d("M-16 0V-20Q-15 -32 0 -39Q15 -32 16 -20V0Z", c, 2, deep) +
        d("M-11 0V-20Q-8 -28 0 -32Q8 -28 11 -20V0M0 -32V0", c, 1.2),
      s,
    );
  const mill = (x, y, s = 1) =>
    local(
      x,
      y,
      d("M-18 0L-11 -46L0 -60L11 -46L18 0Z", aqua, 2, stone) +
        d("M-11 -46H11M-4 0V-10H4V0M-3 -19V-24H3V-19Z", aqua, 1.4) +
        each(4, (i) =>
          local(0, -37, d("M0 0V-43H-7V-11H0M-7 -35H0M-7 -27H0M-7 -19H0", iv, 1.3, clay), 1, 30 + 90 * i),
        ) +
        dot(0, -37, 3, iv, iv),
      s,
    );
  const cone = (x, y, s = 1) =>
    local(
      x,
      y,
      box(-9, -32, 18, 32, aqua, stone) +
        d("M-14 -32H14L0 -68Z", aqua, 1.5, water) +
        d("M-2 -18V-26H2V-18Z", iv, 1.3, deep),
      s,
    );
  const north = (x, y) =>
    local(
      x,
      y,
      d("M0 -16L-6 6L0 2L6 6Z", iv, 1, iv) + d("M0 -16V2L6 6Z", iv, 1, stone) + caps(0, -23, "N", iv, "middle"),
    );
  const road = (p, w = 9, c = gold) => d(p, bg, w + 3) + d(p, c, w) + d(p, bg, w - 3);
  const breakLine = (x, y, s = 1, r = 0) => local(x, y, d("M-4 -10L-9 10M5 -10L0 10", iv, 2.4), s, r);
  const partial = (x, y, c = gold) => dot(x, y, 9, c, bg, 1, "4 3") + label(x, y + 5, "?", c, 14);
  function schema(id) {
    const n = Object.keys(PLANS).indexOf(id) + 1,
      { nom, title } = PLANS[id];
    const clip =
      id === "disque"
        ? '<defs><clipPath id="cap-01"><circle cx="193" cy="214" r="127"/></clipPath></defs>'
        : "";
    let pages = drawings[id]();
    const usingFans = id === "passages";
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
      caps(31, 43, "AINCRAD    /    01     ·     FEUILLE  " + String(n).padStart(2, "0"), gold) +
      txt(769, 45, nom, iv, 24, "end", "serif") +
      line(28, 60, 772, 60, faint, 1.3);
    content += pages + line(28, 480, 772, 480, faint, 1.3);
    content += line(32, 499, 52, 499, aqua, 3) + txt(62, 504, "Indice du support", ink, 14);
    content += line(224, 499, 246, 499, gold, 2, "5 4") + txt(255, 504, "Raccords proposés", ink, 14);
    if (usingFans) content += line(410, 499, 432, 499, lav, 2) + txt(441, 504, "Piste de fans", ink, 14);
    content += txt(766, 504, "Schéma interprété · hors échelle", gray, 14, "end");
    return content + "</g></svg>";
  }
  plan(
    "disque",
    "Le disque",
    "Entre deux dalles",
    "SAO 1 donne le diamètre et place la Cité au sud. La prairie est à 100 m de la sous-face du deuxième plateau. La part d’environ un cinquième vient des traductions du premier roman.",
    "Le cercle de la ville est découpé par le rebord pour occuper 15,71 km². Je retiens cette superficie pour les remparts et tous les quartiers. Le périmètre et la courbure restent des choix de dessin.",
    [1, 5, 24, 23, 55],
    "cite prairie tour",
    () =>
      dot(193, 214, 127, aqua, "#183d47", 2) +
      '<g clip-path="url(#cap-01)">' +
      dot(193, 320.68, 72.44, gold, clay, 2, "5 4") +
      "</g>" +
      line(66, 214, 320, 214, gray, 1, "4 5") +
      line(193, 87, 193, 341, gray, 1, "4 5") +
      dot(191, 105, 4, aqua, iv) +
      label(193, 154, "Premier plateau", iv, 20) +
      label(193, 201, "78,54 km²", aqua, 21) +
      label(193, 284, "Cité", iv, 17) +
      label(193, 310, "≈ 20 %", gold, 17) +
      dim(66, 375, 254, "Ø ≈ 10 km") +
      north(347, 115) +
      caps(405, 102, "SAO 1   /   LECTURE PRIORITAIRE") +
      txt(405, 137, "Environ un cinquième", iv, 24, "start", "serif") +
      txt(405, 166, "Valeur provisoire lue en traduction.", ink, 16) +
      txt(405, 189, "Passage japonais à contrôler.", gold, 16) +
      line(405, 212, 748, 212, faint, 1) +
      caps(405, 243, "EMPRISE RETENUE SUR LA CARTE") +
      txt(405, 287, "15,71 km² au sud", gold, 25, "start", "serif") +
      txt(405, 323, "La ville rejoint le rebord du plateau.", ink, 16) +
      txt(405, 348, "Courbure et quartiers dessinés pour le projet.", gray, 16) +
      d(
        "M56 398L130 395L213 401L264 398L322 402L403 395L463 401L562 397L677 401L743 396V385H56Z",
        gray,
        1,
        stone,
      ) +
      d("M56 452H743V462H56Z", aqua, 1, green) +
      each(10, (i) => spruce(76 + i * 12, 452, 0.5 + (i % 3) * 0.06)) +
      line(240, 402, 240, 452, aqua, 1.6) +
      d("M236 409L240 402L244 409M236 445L240 452L244 445", aqua, 1.6) +
      txt(259, 433, "100 m vus de la prairie", aqua, 17) +
      txt(741, 433, "Hauteur amplifiée", gold, 15, "end"),
  );

  plan(
    "panorama",
    "Prairie de l’ouest",
    "Les quatre directions",
    "Depuis la prairie de SAO 1, la forêt est au nord, le lac au sud, les remparts à l’est et les nuées à l’ouest. Au couchant, les murs rosissent et l’herbe rougit. La série ajoute les tables boisées et une chute dans un bassin.",
    "Le point de vue est placé hors des murs. J’ouvre une fenêtre dans les arbres en direction du lac. Les disques colorés aperçus sur les tables restent des motifs lumineux.",
    [1, 5, 59, 68],
    "prairie lac-so table foret pno",
    () =>
      caps(38, 89, "DEPUIS LA PRAIRIE") +
      caps(430, 89, "LE FILET D’EAU  /  ÉP. 1") +
      line(396, 85, 396, 451, faint, 1.3) +
      dot(211, 261, 123, gold, "", 1.3, "4 7") +
      dot(211, 261, 103, faint, "", 1) +
      each(4, (i) => local(211, 261, line(0, -12, 0, -94, aqua, 1.4) + flag(0, -96, aqua, -90), 1, 90 * i)) +
      each(8, (i) => local(211, 261, line(0, -109, 0, -122, iv, 1.2), 1, i * 45)) +
      dot(211, 261, 9, iv, iv) +
      dot(211, 261, 4, gold, clay) +
      each(10, (i) => spruce(146 + i * 14, 154 + Math.cos(i) * 8, 0.78 + (i % 3) * 0.17)) +
      label(211, 121, "N · forêt", aqua) +
      each(8, (i) => dot(70 + 19 * Math.sin(i), 205 + i * 16, 13, gray, stone, 1)) +
      txt(47, 253, "O", iv, 20) +
      label(71, 285, "nuées", iv) +
      d("M311 180L320 181L351 214L362 281L352 336L330 357", rose, 5) +
      each(5, (i) => box(312 + 42 * Math.sin(i * 0.68), 178 + i * 42, 13, 11, iv, clay, 0, 1.3)) +
      label(349, 255, "E", iv, 20) +
      label(343, 282, "murs", iv) +
      oval(211, 397, 75, 23, blue, water) +
      wave(177, 391, 79) +
      wave(193, 402, 45) +
      label(211, 446, "S · reflet du lac", aqua) +
      d("M421 411Q529 335 590 361T763 362V439H421Z", aqua, 1.2, green) +
      d("M450 215H715L659 225L485 223Z", aqua, 1.5, stone) +
      each(12, (i) => spruce(466 + i * 13, 214, 0.55 + Math.abs(Math.cos(i)) * 0.7)) +
      cone(647, 214, 0.9) +
      cone(671, 214, 0.63) +
      d("M524 222L517 372Q528 385 544 378L533 222", blue, 1.3, water) +
      each(4, (i) => line(525 + i * 2, 221, 521 + i * 6, 370, "#b3eaf5", 1.5)) +
      oval(534, 389, 84, 20, blue, water) +
      wave(461, 394, 103) +
      each(3, (i) => d(`M561 382Q620 ${291 + i * 11} ${688 - i * 5} 374`, [rose, gold, aqua][i], 2)) +
      dot(671, 145, 29, gold, "", 1.5, "4 4") +
      dot(671, 145, 21, iv, "", 1.5) +
      label(594, 266, "Table boisée", iv, 17) +
      txt(575, 301, "Lueur indéterminée", gold) +
      txt(594, 418, "Bassin et embruns", ink, 15),
  );
  plan(
    "place",
    "Place et jardin",
    "Entre la porte et le palais",
    "SAO 1 donne le palais au nord de la grande place. SAO 2 décrit le portail dans la tour-horloge, les bancs, les fleurs et la rue du marché au sud. La plongée de l’épisode 1 suit aussi un jardin à îlots.",
    "Le montage rapproche l’axe de l’animé et l’avenue du marché. Le jardin reste au sud par choix de dessin. Les liaisons latérales, les arcades exactes et le cadran extérieur sont proposés.",
    [2, 6, 16, 57, 64, 66],
    "place horloge etals bassin pavillon porte-jardin",
    () =>
      north(54, 116) +
      caps(90, 91, "ORIENTATION DU ROMAN") +
      each(8, (i) => local(269, 214, road(i === 4 ? "M0 94V130" : "M0 94V122", 8), 1, i * 45)) +
      box(202, 108, 134, 30, aqua, stone, 5) +
      dot(269, 116, 19, aqua, deep) +
      dot(269, 214, 93, aqua, stone, 2) +
      dot(269, 214, 83, iv, "", 1.3, "10 4") +
      crown(269, 214, 20, 72, 0.5) +
      [55, 36]
        .map(
          (r, i) => dot(269, 214, r, i ? rose : aqua, "", 5, "12 5") + dot(269, 214, r - 8, iv, "", 2, "8 5"),
        )
        .join("") +
      dot(269, 214, 18, iv, deep, 2) +
      doorway(269, 223, 0.46, blue) +
      road("M269 307V351", 19) +
      each(2, (i) =>
        each(5, (j) => box(225 + i * 66 + (j % 2) * 4, 316 + j * 7, 16, 5, gold, j % 2 ? stone : clay)),
      ) +
      box(151, 352, 236, 63, aqua, green, 5) +
      box(165, 359, 208, 48, blue, water, 1) +
      oval(204, 383, 26, 18, aqua, green) +
      oval(269, 383, 20, 15, aqua, green) +
      oval(328, 383, 17, 14, aqua, green) +
      line(151, 383, 387, 383, gold, 2, "6 4") +
      house(204, 383, 0.72, 0, iv) +
      tree(268, 381, 0.67) +
      tree(325, 386, 0.65) +
      road("M269 415V455", 16) +
      dot(242, 435, 11, aqua, water) +
      dot(295, 435, 11, aqua, water) +
      line(252, 435, 285, 435, iv, 4) +
      [
        [334, 115, 112, "Palais de Fer noir"],
        [356, 179, 164, "Couronne d’arcades"],
        [288, 214, 215, "Horloge et portail bleu"],
        [335, 271, 267, "Bancs blancs et parterres"],
        [315, 331, 323, "Voie du marché"],
        [388, 382, 379, "Eau, pavillon et trois îlots"],
        [307, 436, 439, "Porte à deux tours"],
      ]
        .map(
          ([x, y, a, l], i) =>
            d(`M${x} ${y}L419 ${a}H452`, i === 6 ? gold : aqua, 1.1, "", "3 5") +
            dot(455, a, 2, iv, iv) +
            txt(468, a + 5, l, i === 6 ? gold : ink, 17),
        )
        .join("") +
      txt(468, 352, "Jardin au sud par choix de dessin.", gold, 14),
  );
  plan(
    "palais",
    "Palais de Fer noir",
    "Façade et revers",
    "Le palais ferme la place au nord. Le métal sombre, les poutres du hall et les flammes bleutées viennent des textes. La coupole, les deux pointes et la galerie à balustrade viennent de la série. Les douves se trouvent au revers.",
    "L’élévation est une proposition sans cote de hauteur. L’accès souterrain commence en contournant la façade. La position des cellules et la connexion de la galerie à chacun des escaliers restent ouvertes.",
    [6, 9, 17, 21, 27, 29, 66],
    "palais hall prison douve marches",
    () =>
      caps(42, 95, "DEPUIS LA PLACE  /  VUE NORD") +
      d("M103 265V190H181V167A69 69 0 0 1 319 167V190H392V265Z", aqua, 2, deep) +
      d("M182 168H319M206 168Q204 126 250 98Q296 126 294 168M250 98V166M114 197H381", aqua, 1.6) +
      each(2, (i) => cone(127 + i * 244, 264, 2.13)) +
      each(6, (i) => doorway(161 + 35 * i, 263, 0.78)) +
      d("M53 236Q243 319 442 236L442 266Q253 348 53 266Z", aqua, 2, stone) +
      each(15, (i) => {
        let x = 63 + 26.2 * i,
          y = 271 + 36 * Math.sin((i / 14) * Math.PI);
        return doorway(x, y, 0.58);
      }) +
      txt(454, 140, "Dôme sombre", aqua, 16) +
      txt(454, 163, "Deux pointes", aqua) +
      txt(454, 209, "Hall métallique", iv, 19) +
      txt(454, 233, "Lueurs bleues", ink) +
      txt(454, 272, "Portique en hémicycle", aqua, 17) +
      d("M303 129H435M380 215H435M426 255L435 266", aqua, 1, "", "4 5") +
      box(632, 94, 119, 107, gold, deep, 0, 1.3, "6 4") +
      each(4, (i) => line(650 + i * 27, 95, 650 + i * 27, 199, gray, 3)) +
      each(3, (i) => {
        let x = 660 + i * 27;
        return dot(x, 177, 6, blue, water) + d(`M${x - 4} 177q-3 -5 5 -19q0 12 3 19Z`, blue, 1.2, iv);
      }) +
      line(45, 325, 756, 325, faint, 1) +
      caps(45, 348, "COUPE AU DOS DU PALAIS") +
      d("M45 377H197V441H756V464H45Z", gray, 1.4, stone) +
      box(202, 385, 214, 47, blue, water) +
      wave(216, 396, 172) +
      steps(170, 376, 9, 33, 7) +
      d("M170 438H312", aqua, 4) +
      flag(310, 438, aqua) +
      txt(54, 402, "Chaussée", iv) +
      txt(251, 417, "Douves", iv) +
      txt(449, 387, "Niveau de l’eau", blue) +
      txt(448, 423, "Vers les égouts, à droite", aqua) +
      line(314, 438, 434, 420, gold, 1.5, "3 6"),
  );

  plan(
    "galeries",
    "Sous la Cité",
    "La salle à une seule porte",
    "La descente côté douves mène à une ouverture à droite. Les égouts étroits précèdent le seuil du donjon. Dans la dernière approche, un virage à droite précède un carrefour. En face, deux bornes marquent l’unique entrée de la salle claire.",
    "J’indique le déplacement transversal d’une dizaine de mètres dans la branche gauche. Cette cote ne mesure ni le couloir ni la distance à la salle. Le bloc poli est cubique selon la lecture retenue.",
    [9, 17, 27, 28, 31, 22, 67, 69],
    "marches souterrain salle",
    () =>
      caps(41, 95, "SOUS LES DOUVES") +
      line(282, 81, 282, 455, faint, 1.3) +
      steps(85, 118, 9, 47, 7) +
      road("M85 181V212H235V284H76V335H214", 19, aqua) +
      flag(155, 212, aqua) +
      txt(124, 142, "Escalier", iv, 17) +
      txt(124, 164, "depuis la rue", gray, 15) +
      txt(55, 251, "Égouts humides", blue, 16) +
      doorway(214, 353, 1.23) +
      txt(54, 374, "Seuil du donjon", aqua) +
      d("M216 356V408H342", gold, 2, "", "5 7") +
      breakLine(271, 408) +
      txt(47, 443, "Raccord sur le plan intérieur", gold, 15) +
      caps(305, 95, "DERNIER COUDE  /  SANS NORD IMPOSÉ") +
      d("M513 237H464V113H588V237H539V263H738V296H542V392H737V428H510V296H319V263H513Z", aqua, 2, deep) +
      d("M513 237H464V113H588V237H539Z", iv, 1.6, "#e1ead5") +
      box(505, 159, 38, 38, deep, stone, 0, 1.8) +
      d("M505 159L513 151H551V189L543 197V159H505L513 151", bg, 1.4, deep) +
      line(513, 237, 538, 237, iv, 6) +
      dot(511, 240, 4, rose, clay) +
      dot(541, 240, 4, rose, clay) +
      d("M713 410H526V210", gold, 2, "", "5 5") +
      flag(526, 210, gold, -90) +
      each(3, (i) => dot(518 + 16 * (i % 2), 317 + 21 * i, 3, gray, stone)) +
      d("M669 279H355", aqua, 2.4) +
      flag(355, 279, aqua, 180) +
      dim(355, 319, 165, "≈ 10 m parcourus", 0) +
      txt(607, 140, "Salle carrée", iv, 17) +
      txt(607, 170, "Pierre noire", iv) +
      txt(607, 197, "polie au centre", iv) +
      txt(325, 209, "Seuil unique", iv) +
      d("M417 216L510 235", iv, 1) +
      txt(593, 332, "Angle mort à droite", aqua, 15) +
      line(626, 317, 662, 286, aqua, 1, "4 3") +
      txt(548, 458, "Approche depuis la droite", gold, 16) +
      partial(315, 279) +
      partial(742, 279),
  );
  plan(
    "districts",
    "Les districts de l’est",
    "L’église, puis les ruelles",
    "SAO 2 conduit de la ville à un parc du sud-est. De l’église en est 7, on passe les bosquets puis les commerces et jardins de l’est 6. Le terrain vague de l’est 5 se cache derrière la boutique d’occasion.",
    "Le cours de la rivière, le pont et les alignements sont proposés. La marche peut se faire sans la franchir. Les numéros désignent des districts de la Cité, tous sur le premier plateau.",
    [7, 18, 26, 65],
    "fruitiers sept eglise six jardins occasion terrain riviere",
    () =>
      north(59, 115) +
      d("M644 80Q688 142 666 206T666 325Q703 416 641 458", water, 44) +
      d("M644 80Q688 142 666 206T666 325Q703 416 641 458", blue, 1.5, "", "9 9") +
      d(
        "M121 133L166 159Q217 210 216 301Q228 396 360 431L485 404L458 345L510 286L483 251L464 210V90",
        gold,
        3,
        "",
        "6 7",
      ) +
      dot(119, 131, 32, aqua, stone) +
      dot(119, 131, 24, aqua) +
      dot(119, 131, 9, iv, water) +
      each(11, (i) => tree(166 + i * 6 + Math.sin(i * 0.4) * 23, 188 + 13 * i, 0.9, i % 2 ? rose : aqua)) +
      each(10, (i) => tree(226 + Math.sin(i * 0.62) * 15, 206 + 12 * i, 0.76)) +
      txt(126, 91, "Place", iv, 18) +
      txt(44, 238, "Arbres fruitiers", ink) +
      box(248, 343, 186, 106, aqua, green, 28, 1.5) +
      house(330, 385, 1.12, -10, aqua) +
      tree(277, 390, 1.4) +
      tree(304, 361, 1.28) +
      tree(403, 413, 1.4) +
      each(6, (i) => tree(446 + i * 10, 371 + 12 * Math.sin(i), 1.1)) +
      txt(54, 391, "Est 7", aqua, 23) +
      txt(54, 416, "Parc et église", iv) +
      line(168, 403, 246, 403, aqua, 1.2) +
      each(5, (i) => house(494 + i * 17, 301 + 12 * Math.cos(i), 0.66, 20 * i - 40)) +
      each(4, (i) => box(352 + 23 * i, 248 + (i % 2) * 18, 21, 30, aqua, green, 2, 1.2)) +
      txt(296, 212, "Est 6", aqua, 23) +
      txt(296, 239, "Jardins et boutiques", iv) +
      box(499, 106, 82, 57, gold, stone, 3, 1.2, "4 4") +
      house(472, 133, 1.42, 90, aqua) +
      txt(292, 112, "Est 5", aqua, 23) +
      txt(292, 140, "Occasion", iv) +
      txt(491, 189, "Terrain vague", iv) +
      box(631, 240, 78, 19, gold, clay, 0, 1.3) +
      each(9, (i) => line(637 + i * 8, 241, 637 + i * 8, 258, gold, 1)) +
      partial(731, 250) +
      txt(600, 431, "Rive proposée", gold, 16),
  );
  plan(
    "eglise",
    "Église de l’est 7",
    "Une nef et un niveau haut",
    "Deux battants donnent sur le dallage, avec des cierges devant l’autel. Les repères gauche et droite n’ont pas le même point de vue. L’animé montre un pignon élevé, trois rosaces, des baies lumineuses et des lambris foncés.",
    "Le plan répartit les pièces et les deux tables autour de l’allée. Le clocher est unique. Le niveau haut est dans l’église, au-dessus du rez-de-chaussée. Il ne conduit pas au deuxième plateau.",
    [8, 18, 25, 65, 131],
    "sept eglise allee nef",
    () =>
      caps(47, 95, "FAÇADE  /  DEPUIS LES HAIES") +
      d("M48 342V260L115 206V187L197 124L279 187V206L346 260V342Z", aqua, 2, stone) +
      d("M115 342V187L197 124L279 187V342M49 264H115M279 264H345", aqua, 1.6) +
      d("M171 143V112H223V143L197 124Z", aqua, 2, deep) +
      d("M164 113L197 85L231 113Z", aqua, 1.7, water) +
      d("M197 85V68M190 74H204", iv, 1.6) +
      dot(197, 74, 5, iv, "", 1.2) +
      each(3, (i) => {
        let x = 81 + i * 116,
          y = i === 1 ? 204 : 248,
          r = i === 1 ? 26 : 14;
        return (
          dot(x, y, r, iv, deep) +
          each(8, (j) => local(x, y, d(`M0 0Q-7 -7 0 -${r - 1}Q7 -7 0 0`, aqua, 1.1, water), 1, j * 45)) +
          dot(x, y, r * 0.2, iv, iv)
        );
      }) +
      doorway(197, 342, 1.95) +
      each(2, (i) => cone(117 + i * 161, 342, 0.89)) +
      each(
        5,
        (i) =>
          tree(120 - i * 8, 361 + i * 20, 0.76 + i * 0.14) + tree(274 + i * 8, 361 + i * 20, 0.76 + i * 0.14),
      ) +
      label(197, 416, "Allée", iv) +
      line(375, 78, 375, 455, faint, 1.3) +
      caps(410, 95, "PLAN INTÉRIEUR RETENU") +
      box(408, 169, 344, 217, gold, deep, 2, 1.5, "6 4") +
      box(511, 128, 135, 257, aqua, stone, 1, 1.7) +
      each(6, (i) => line(512, 194 + 29 * i, 646, 194 + 29 * i, faint, 1.3)) +
      box(544, 146, 69, 21, aqua, clay, 1) +
      label(578, 121, "Autel", iv) +
      each(5, (i) => dot(551 + i * 14, 183, 3, gold, iv)) +
      label(579, 245, "Nef", iv, 20) +
      line(561, 385, 597, 385, bg, 5) +
      d("M561 385L552 407M597 385L606 407", aqua, 2) +
      line(579, 421, 579, 315, aqua, 2, "3 4") +
      flag(579, 315, aqua, -90) +
      label(579, 450, "Entrée à deux battants", iv) +
      each(2, (i) => box(426 + i * 40, 216, 21, 87, gold, clay, 2, 1.2)) +
      label(458, 197, "Chambre", iv, 15) +
      label(457, 332, "Deux tables", gold, 15) +
      line(511, 267, 511, 296, iv, 5) +
      line(646, 300, 646, 328, iv, 5) +
      line(647, 328, 674, 315, aqua, 2) +
      label(698, 352, "À droite", iv, 15) +
      steps(701, 190, 10, 49, 6) +
      label(698, 274, "Étage haut", gold, 14),
  );
  plan(
    "clos",
    "Jardin clos",
    "La dalle sous le lierre",
    "Le récit audio est connu ici par une transcription traduite. Après l’édifice à grande table, le parcours tourne à droite puis à gauche. Une brèche sous le lierre ouvre sur un jardin arboré aux angles. La cave reçoit un jour gris en partie haute.",
    "Je conserve les événements du trajet sans leur donner un quartier certain. La dalle brisée mène à une chambre isolée. Aucun passage vers l’église de l’est 7 ou le souterrain du palais n’est introduit.",
    [103, 104],
    "oratoire detour clos cave",
    () =>
      caps(44, 97, "RÉCIT AUDIO  /  DÉTOUR") +
      box(44, 247, 76, 105, gold, stone, 2, 1.4) +
      box(62, 273, 36, 55, iv, clay, 2) +
      road("M82 247V211H208V143H302V321H421", 13, gold) +
      flag(176, 211, gold) +
      flag(208, 167, gold, -90) +
      box(237, 162, 22, 21, aqua, clay) +
      box(259, 177, 22, 20, aqua, clay) +
      local(295, 243, box(-30, -6, 57, 12, aqua, stone), 1, 27) +
      wave(279, 280, 54) +
      wave(280, 291, 54) +
      steps(349, 304, 6, 30, 6, -90) +
      txt(46, 390, "D’abord à droite, puis à gauche.", ink) +
      txt(46, 414, "Le haut n’indique pas le nord.", gold) +
      txt(45, 456, "Pilier, eau et petits escaliers · distances inconnues", gray, 14) +
      caps(458, 97, "JARDIN ET COUPE DE LA CAVE") +
      box(473, 118, 270, 173, aqua, green, 3, 4) +
      each(8, (i) => line(502, 136 + 20 * i, 723, 136 + 20 * i, fern, 1)) +
      each(11, (i) => line(489 + 23 * i, 123, 489 + 23 * i, 286, fern, 1)) +
      each(4, (i) => tree(501 + 214 * (i % 2), 146 + (i > 1 ? 117 : 0), 1.7)) +
      box(588, 185, 40, 37, iv, deep, 0, 1) +
      d("M613 185L597 201L621 209L609 222", iv, 1.6) +
      d("M423 322H446V208H475", gold, 2, "", "4 4") +
      flag(475, 208, gold) +
      line(472, 187, 472, 222, green, 6) +
      txt(525, 254, "Herbe sur les dalles", aqua) +
      d("M592 223V348L558 427H667L621 348V223Z", "none", 0, "#84a4a332") +
      line(604, 233, 604, 347, gold, 1.5, "4 5") +
      d("M591 352H527V442H712V352H625", aqua, 4) +
      label(616, 407, "Cave isolée", iv, 19) +
      label(623, 331, "Jour gris", gray, 14),
  );

  plan(
    "horunka",
    "Horunka",
    "Dix bâtiments au sortir du bois",
    "La sortie nord-ouest précède la plaine puis la forêt. Le village comprend dix bâtiments. Le récit annexe situe les champs, les vergers, le pré et les bois aux quatre points cardinaux. Au nord du restaurant, deux chemins mènent au sous-bois.",
    "Les maisons sont disposées autour du restaurant et des chemins du plan. Quatre maisons en pierre complètent les six fonctions décrites. Le verger offre une seconde liaison au chemin de la grotte.",
    [3, 19, 34, 45, 47, 48],
    "horunka restaurant etable verger porte-bois bifurcation",
    () =>
      north(59, 115) +
      caps(99, 95, "VERS LA GROTTE") +
      flag(232, 73, aqua, -90) +
      box(322, 87, 183, 103, aqua, green, 5, 1.3) +
      each(2, (i) => each(6, (j) => tree(338 + 30 * j, 110 + 55 * i, 0.76))) +
      label(414, 143, "Pommiers", iv) +
      d(
        "M260 450L274 319Q292 292 289 204L250 172L231 80M289 204L365 136L406 82Q306 50 231 80",
        gold,
        2.4,
        "",
        "7 6",
      ) +
      d("M231 156L272 135M226 147L238 163M266 126L278 144", aqua, 3) +
      d("M282 310L407 294L571 290L728 246M282 310L167 289L160 237M274 350L439 348", gold, 2, "", "7 5") +
      dot(282, 212, 7, aqua, green, 2) +
      txt(149, 160, "Porte nord", iv) +
      txt(153, 195, "Bifurcation", iv) +
      line(237, 191, 272, 207, aqua, 1) +
      each(18, (i) =>
        spruce(62 + (i % 3) * 29, 170 + Math.floor(i / 3) * 40 + (i % 2) * 12, 0.88 + (i % 3) * 0.2),
      ) +
      label(87, 289, "Bois", iv) +
      box(189, 376, 217, 55, aqua, green, 2, 1.4) +
      each(11, (i) => line(198 + 18 * i, 380, 191 + 18 * i, 428, fern, 3)) +
      label(305, 409, "Champs", iv) +
      flag(267, 401, gold, -78) +
      box(515, 196, 205, 136, aqua, green, 33, 1.6) +
      label(620, 238, "Pâturage", iv, 18) +
      [
        [288, 267, "Restaurant"],
        [179, 251, "Auberge"],
        [204, 324, "Armes"],
        [395, 256, "Objets"],
        [449, 328, "Logement"],
        [492, 250, "Étable"],
        [418, 196, ""],
        [351, 212, ""],
        [156, 316, ""],
        [232, 362, ""],
      ]
        .map(
          ([x, y, l], i) =>
            house(x, y, i ? 0.85 : 1.28, [0, 16, 5, 7, 5, -12, 14, 24, 16, 3][i], l ? aqua : gold) +
            (l ? label(x, y + (i === 4 ? 32 : -20), l, iv, 15) : ""),
        )
        .join("") +
      txt(486, 391, "6 fonctions décrites", aqua, 16) +
      txt(486, 416, "4 maisons de pierre proposées", gold) +
      txt(290, 461, "Arrivée de la Cité", gray, 15),
  );

  plan(
    "grotte",
    "Grotte de l’ouest",
    "Du dernier pré au jour du fond",
    "Après la dernière bande d’herbe de moins de 20 m, la terre laisse place à la roche. Deux embranchements au moins précèdent la salle d’environ 20 × 35 m. Le jour éclaire les concrétions depuis le fond.",
    "J’ai relié les deux seuils par 488 m de galeries avec des ramifications et une montée vers le jour. Le plan intérieur permet de suivre le chemin complet. Les formes du calcaire et le profil du sol sont interprétés.",
    [46, 48, 49, 50],
    "lisiere grotte chambre belvedere",
    () =>
      caps(40, 93, "ENTRÉE  /  COUPE DE PRINCIPE") +
      each(6, (i) => spruce(59 + i * 20, 219, 1.16 + 0.2 * (i % 3))) +
      d("M31 221H267V181L283 156L302 130L312 87H392V223L348 233L312 222L275 243H31Z", aqua, 1.4, stone) +
      d("M266 220L280 185L299 196L324 184L363 199L393 177V229H266Z", aqua, 1.5, deep) +
      line(151, 221, 264, 221, aqua, 6) +
      dim(151, 185, 112, "< 20 m") +
      label(132, 262, "Sous-bois et prairie", iv) +
      caps(443, 93, "DEUX EMBRANCHEMENTS AU MOINS") +
      road("M456 239L517 208L554 164L606 190L659 155H745", 17, gold) +
      road("M516 209L489 149L464 138", 12) +
      road("M660 156L685 224L729 242", 12) +
      partial(462, 137) +
      partial(730, 242) +
      flag(578, 176, aqua, 27) +
      flag(734, 155, aqua, 0) +
      label(604, 245, "Roche, gravier, eau", ink) +
      line(37, 279, 762, 279, faint, 1.4) +
      caps(40, 307, "GRANDE SALLE  /  DEPUIS LE SOL") +
      d(
        "M52 364L83 335L127 346L155 325L241 334L276 351L323 326L407 334L474 357L461 418L412 438L367 429L291 442L216 432L158 441L115 427L62 435Z",
        aqua,
        1.6,
        deep,
      ) +
      each(13, (i) => {
        let x = 74 + i * 29;
        return d(
          `M${x} 346l9 ${7 + ((i * 11) % 24)}l9 -24M${x} 433l10 -${14 + ((i * 5) % 48)}l11 37`,
          gray,
          1.2,
          stone,
        );
      }) +
      d("M446 350L475 356L471 379L306 416Z", "none", 0, "#e4facc33") +
      d("M445 351L467 348L473 358L461 372L451 370Z", iv, 1.5, iv) +
      txt(374, 310, "Jour", iv) +
      box(565, 331, 159.25, 91, aqua, deep, 8, 1.6, "4 3") +
      each(9, (i) => dot(581 + i * 16, 350 + ((i * 37) % 57), 4, gray, stone)) +
      dim(565, 451, 159.25, "≈ 35 m") +
      dim(547, 422, 91, "≈ 20 m", -90) +
      label(643, 309, "Emprise indicative", gray, 15),
  );
  plan(
    "bord",
    "Rēzeru",
    "Un parvis ouvert sur le vide",
    "La notice japonaise confirme un village reculé du premier plateau. La pente au sud-ouest, l’arche, les maisons de pierre et les deux dégagements sont lus dans la traduction chinoise du livret. L’autre garde-corps est à la pointe de la Cité.",
    "La rue descend vers l’extérieur du disque. Le nombre de maisons et la pente sont libres. Les dix mètres concernent seulement le sol qui reste devant le point de vue du récit. Le garde-corps ne fait pas le tour de la dalle.",
    [89, 99, 100, 102],
    "rezeru porte-r arche-r parvis-r rampe",
    () =>
      caps(41, 95, "VILLAGE DU LIVRET  /  COUPE DÉPLIÉE") +
      d(
        "M39 201H220L318 246L359 281H395L399 375L434 397L490 382L503 302L554 303L596 331H739V376Q491 459 39 336Z",
        gray,
        1.3,
        stone,
      ) +
      d("M399 298Q444 246 501 318V294Q445 225 395 279Z", aqua, 1.8, bg) +
      d("M39 201H220L318 246L359 281H395Q445 225 501 294L554 303L596 331H739", aqua, 3) +
      box(72, 137, 9, 65, iv, clay) +
      box(116, 137, 9, 65, iv, clay) +
      box(65, 132, 67, 10, iv, clay) +
      d("M201 200V157L238 127L275 157V225Z", aqua, 1.7, stone) +
      doorway(232, 205, 0.99) +
      d("M496 286V197L539 164L581 197V316Z", aqua, 1.7, stone) +
      doorway(545, 297, 1.2) +
      steps(316, 241, 7, 26, 6, -34) +
      txt(52, 234, "Bois brut", ink) +
      txt(162, 264, "Place", iv, 17) +
      txt(279, 173, "Passage étroit", aqua, 15) +
      line(337, 186, 311, 233, aqua, 1, "4 4") +
      label(435, 213, "Pont en arche", iv, 17) +
      label(536, 144, "Maisons", iv) +
      dim(619, 304, 119, "> 10 m") +
      pin(616, 326, "•") +
      label(657, 268, "Depuis ici", gold) +
      line(740, 334, 740, 413, gold, 1, "4 6") +
      txt(577, 414, "Bord sans rambarde", iv, 17) +
      txt(67, 300, "Dalles usées", ink) +
      line(67, 435, 241, 435, aqua, 4) +
      d("M178 435V393H218V435M178 412H218", iv, 2.3) +
      txt(256, 437, "Pointe sud de la Cité · protection locale", aqua, 17),
  );
  plan(
    "passages",
    "Les trois voies",
    "Franchir le relief central",
    "La voie à travers la forêt passe au nord d’Horunka par la grotte. La plus courte mène des herbages aux marais, puis au canyon. Les ruines sont au nord de Medai, dans la zone de montagne. Le japonais d’Aria confirme les deux boutiques.",
    "Les derniers croquis Atwiki aident à lire les trois franchissements. J’ajoute un col commun pour rejoindre les moulins. La courbure du relief, les débouchés et l’angle du col restent des choix du projet.",
    [3, 19, 34, 43, 44, 46, 132, 133],
    "pno pn pne grotte canyon ruines col",
    () =>
      north(55, 112) +
      each(3, (i) =>
        d(
          ["M254 404Q125 384 139 325L139 249", "M399 399Q413 334 389 254", "M546 405Q648 384 636 300L636 246"][
            i
          ],
          gold,
          3,
          "",
          "6 6",
        ),
      ) +
      d("M62 192L162 204L209 186L290 199L351 183L358 254L258 232L176 257L116 242L62 264Z", gray, 1.5, stone) +
      d(
        "M423 173L467 189L580 179L683 195L739 179L740 236L662 243L598 218L528 238L462 226L428 246Z",
        gray,
        1.5,
        stone,
      ) +
      d("M141 192Q205 110 385 124L406 102M390 170L385 124M635 184Q497 118 385 124", gold, 2, "", "6 6") +
      mill(398, 124, 0.57) +
      label(457, 95, "Tolbana", iv, 18) +
      txt(258, 136, "Col proposé", gold, 15) +
      d("M113 244L121 218L150 211L163 251Z", aqua, 1.7, deep) +
      each(3, (i) => box(611 + i * 18, 195 + (i % 2) * 9, 12, 31 - (i % 2) * 9, aqua, deep)) +
      d("M392 258L377 219L397 166", aqua, 3) +
      label(145, 188, "Grotte", aqua, 17) +
      label(389, 203, "Canyon", aqua, 17) +
      label(633, 163, "Ruines", aqua, 17) +
      each(9, (i) => spruce(73 + i * 19, 290 + (i % 3) * 13, 0.83)) +
      each(4, (i) => wave(339 + (i % 2) * 15, 266 + i * 8, 111)) +
      each(3, (i) => d(`M${549 + i * 53} 296l31 -44l38 44Z`, gray, 1.3, stone)) +
      house(139, 324, 1, 18, aqua) +
      house(636, 322, 1, -17, aqua) +
      label(139, 351, "Horunka", iv, 17) +
      label(390, 319, "Marais", iv) +
      label(390, 350, "Plaine de Rata", iv) +
      label(636, 350, "Medai", iv, 17) +
      d("M213 434Q390 371 582 434", aqua, 2.4) +
      [254, 399, 546]
        .map(
          (x, i) =>
            doorway(x, i === 1 ? 401 : 421, i === 1 ? 1.12 : 0.74) +
            label(x, 451, ["Nord-ouest", "Nord", "Nord-est"][i], iv),
        )
        .join("") +
      d("M44 195V173H87M719 151H753V182", lav, 3) +
      txt(537, 127, "Ordre recoupé · Atwiki", lav, 14),
  );

  plan(
    "tolbana",
    "Tolbana",
    "Une terrasse entre deux vallées",
    "Une traversée d’environ 200 m, un grand moulin au centre, des fontaines et un banc. Les gradins sont proches des moulins. Le pont suspendu relie deux groupes bâtis. L’animé montre un îlot de gazon et des dalles.",
    "Je distingue l’espace de réunion à gradins de la place à fontaine. Un pli de terrain sec passe sous le tablier. Le pont de 46 m, les deux extrémités de la mesure et le plan des rues relèvent du dessin.",
    [33, 36, 39, 51, 61],
    "tolbana moulin theatre fontaine pont-tol est-tol ferme",
    () =>
      north(59, 115) +
      label(317, 90, "Porte nord · vers le bois", iv, 17) +
      d("M130 113Q209 212 130 314Q99 398 160 424H415Q379 315 433 251Q507 193 434 116Z", aqua, 1.3, green) +
      d("M539 117Q581 211 513 295Q460 359 549 409L712 381Q676 309 714 217L694 123Z", aqua, 1.3, green) +
      each(3, (i) => d(`M${451 + 19 * i} 120q63 69 -8 158q-63 85 -8 138`, fern, 2)) +
      road("M324 118V228Q374 253 370 292L415 260H568L685 236", 11) +
      road("M160 325Q220 253 331 250L271 413", 10) +
      doorway(324, 126, 0.66) +
      each(5, (j) =>
        d(`M${152 + j * 8} ${180 - j * 1.6}a${56 - 8 * j} ${42 - 4 * j} 0 0 0 ${112 - 16 * j} 0`, aqua, 2.4),
      ) +
      box(178, 152, 57, 14, iv, stone) +
      label(208, 136, "Gradins", iv) +
      mill(296, 238, 0.79) +
      mill(573, 194, 0.86) +
      mill(190, 398, 0.9) +
      oval(338, 307, 58, 43, iv, green) +
      dot(327, 307, 22, blue, water) +
      dot(327, 307, 10, iv, deep) +
      dot(327, 307, 5, blue, blue) +
      tree(369, 309, 1.14) +
      box(337, 336, 21, 6, iv, clay) +
      label(331, 378, "Place au banc", iv) +
      box(409, 247, 118, 26, aqua, clay, 0, 2) +
      each(12, (i) => line(413 + i * 10, 248, 413 + i * 10, 273, iv, 1.3)) +
      d("M408 241Q474 208 528 241M408 279Q477 304 527 279", aqua, 1.7) +
      label(472, 205, "Pont suspendu", aqua, 16) +
      label(477, 330, "Creux", gold) +
      label(477, 357, "proposé", gold) +
      [
        [191, 291],
        [252, 286],
        [244, 362],
        [392, 158],
        [177, 248],
        [366, 195],
        [222, 318],
        [617, 209],
        [656, 190],
        [581, 320],
        [654, 331],
        [593, 286],
        [545, 218],
        [626, 290],
      ]
        .map(([x, y], i) => house(x, y, 0.9, i * 37))
        .join("") +
      txt(619, 253, "Ferme", iv) +
      flag(729, 227, gold, -13) +
      dim(135, 454, 567, "Traversée ≈ 200 m"),
  );
  plan(
    "ferme",
    "Ferme et bain",
    "L’étage au-dessus de la cour",
    "La pièce commune fait au moins vingt tatamis. La chambre ouvre à l’est, le bain à l’ouest. Sa partie nord porte un tapis. Une arrivée d’eau haute sur la paroi ouest dessert une cuve de céramique d’environ deux mètres.",
    "Les rapports de surface, la distribution du couloir et le tracé du tapis sont proposés. La fenêtre sud de la pièce commune donne sur la cour et vers l’écurie. Le dessin ne fixe ni le format du tatami ni le circuit d’évacuation.",
    [37, 39, 41, 53],
    "ferme bain grange ecurie prairie-ferme",
    () =>
      north(53, 117) +
      caps(90, 95, "PARTIE LOUÉE   /   NIVEAU HAUT") +
      box(69, 145, 668, 219, aqua, deep, 0, 2.4) +
      box(299, 147, 269, 215, gold, stone, 0, 1.3, "4 4") +
      each(5, (i) => line(315 + i * 57, 146, 315 + i * 57, 364, faint, 1.5)) +
      box(348, 111, 113, 35, gold, deep) +
      line(372, 146, 429, 146, iv, 4) +
      steps(451, 106, 9, 38, 5, -90) +
      txt(515, 126, "Couloir et accès", gold) +
      label(434, 236, "Pièce commune", iv, 20) +
      label(434, 267, "≥ 20 tatamis", aqua, 19) +
      line(391, 364, 475, 364, blue, 6) +
      line(391, 356, 475, 356, iv, 1.3) +
      line(432, 367, 432, 420, gold, 1.6, "4 5") +
      flag(432, 423, gold, 90) +
      label(433, 452, "Cour et écurie · au sud", iv) +
      box(605, 175, 96, 118, gold, stone, 3, 1.2, "4 5") +
      box(615, 184, 76, 22, gold, water, 4, 1) +
      label(653, 329, "Chambre", iv, 18) +
      [299, 568]
        .map((x, i) => line(x, 236, x, 273, bg, 6) + line(x, 236, x + (i ? 32 : -32), 247, aqua, 2))
        .join("") +
      box(84, 154, 199, 92, aqua, green, 5, 1.2) +
      box(91, 162, 183, 77, fern, "", 0, 2, "4 3") +
      box(98, 170, 42, 60, iv, clay) +
      each(3, (i) => line(99, 185 + i * 15, 139, 185 + i * 15, iv, 1)) +
      label(206, 202, "Tapis", iv) +
      box(118, 272, 151, 52, iv, water, 21, 5) +
      wave(148, 292, 106) +
      wave(173, 306, 70) +
      each(6, (i) => box(70, 250 + i * 17, 13, 16, clay, stone, 0, 1)) +
      d("M81 264H105V277Q122 270 138 299", blue, 3) +
      label(186, 349, "Pierre polie", iv, 14) +
      dim(119, 396, 150, "Cuve ≈ 2 m") +
      txt(62, 437, "Eau en hauteur à l’ouest", blue, 15),
  );
  plan(
    "tour",
    "Tour et clairière",
    "Une colonne entre les dalles",
    "Aria situe la tour au nord et indique environ 300 m de diamètre sur 100 m de haut. Une clairière de sept à huit mètres fait face à la tour, visible à gauche du regard à une centaine de mètres. En contrebas, on rejoint la porte nord de Tolbana.",
    "Le haut de la tour touche ici la dalle. Le regard est dirigé vers le nord. La distance d’une centaine de mètres vise la façade. Le chemin forestier et son détour jusqu’à la trouée sont inventés.",
    [33, 35, 40, 51, 62],
    "tolbana clairiere tour seuil-tour salle-tour",
    () =>
      caps(42, 94, "PROFIL DU CYLINDRE") +
      d("M61 132L167 138L253 129L309 134L478 131L540 136L706 128V111H61Z", gray, 1.5, stone) +
      box(192, 134, 355, 118.33, aqua, stone, 0, 2.2) +
      each(16, (i) => line(195 + 23 * i, 137, 195 + 23 * i, 249, faint, 1)) +
      d("M192 153H547M192 230H547", gray, 1.5) +
      dim(193, 280, 354, "Ø ≈ 300 m") +
      dim(579, 252, 117, "≈ 100 m", -90) +
      label(368, 186, "Vingt niveaux intérieurs", iv, 20) +
      label(368, 211, "Coupe de l’enveloppe", gray, 15) +
      doorway(370, 252, 0.55) +
      each(10, (i) => spruce(63 + i * 13, 252, 0.45 + 0.6 * Math.sin(0.85 * i) ** 2)) +
      each(11, (i) => spruce(605 + i * 12, 252, 0.44 + 0.5 * Math.sin(0.95 * i) ** 2)) +
      line(57, 252, 738, 252, aqua, 1.6) +
      line(32, 302, 766, 302, faint, 1.2) +
      caps(42, 330, "DANS LE BOIS") +
      each(7, (i) => tree(101 + 39 * i, 363 + (i % 2) * 59, 1.18)) +
      dot(237, 392, 46, aqua, green, 2) +
      crown(237, 392, 13, 46, 0.45) +
      dot(237, 392, 4, gold, iv) +
      dim(192, 458, 90, "7 à 8 m") +
      d("M237 391L394 352H527", gold, 2, "", "3 5") +
      txt(544, 356, "Trouée ronde", iv, 17) +
      txt(544, 383, "Ronces fleuries", aqua) +
      txt(544, 408, "Mousse dorée", aqua) +
      label(413, 434, "Tour à ≈ 100 m", iv, 16) +
      label(412, 457, "sur la gauche", ink, 15),
  );
  plan(
    "salle",
    "Niveau 20",
    "La grande salle de la tour",
    "Les traductions donnent environ vingt mètres de largeur pour cent de longueur. La série montre deux files de fûts et les marches du fond. Une petite porte derrière le siège monumental mène au colimaçon. Le livret traduit oriente la sortie au nord.",
    "La longueur du passage derrière le siège et l’espacement des colonnes sont libres. La palette bleu nuit précède la lueur multicolore passagère.",
    [40, 42, 63, 101],
    "salle-tour spirale tour",
    () =>
      caps(44, 95, "DU DOUBLE BATTANT À LA SPIRALE") +
      box(106, 202, 530, 106, aqua, "#243553", 0, 2.3) +
      d("M112 255L142 236L510 273L546 255L510 236L142 274Z", lav, 1.6) +
      each(9, (i) => {
        let x = 149 + i * 45;
        return (
          dot(x, 218, 7, iv, stone) + dot(x, 291, 7, iv, stone) + dot(x, 218, 3, aqua) + dot(x, 291, 3, aqua)
        );
      }) +
      box(533, 204, 101, 102, "none", stone) +
      steps(544, 255, 7, 76, 5, -90) +
      box(590, 233, 27, 42, iv, deep, 1.4, 1.5) +
      d("M595 241H608V267H595", iv, 1.5) +
      line(106, 230, 106, 280, bg, 7) +
      d("M106 230L84 244M106 280L84 266", aqua, 2) +
      [215, 295].map((y) => dot(84, y, 7, gold, clay) + dot(84, y, 3, iv, iv)).join("") +
      line(636, 245, 636, 264, bg, 5) +
      d("M636 254H681", gold, 2, "", "5 6") +
      dot(707, 254, 31, gold, deep, 1.7) +
      d("M679 254a27 27 0 1 1 54 0a22 22 0 1 1 -44 0a16 16 0 1 1 32 0a10 10 0 1 1 -20 0", aqua, 2) +
      label(84, 180, "Deux feux", iv) +
      label(220, 158, "Piliers et entrelacs", iv) +
      line(221, 168, 240, 205, iv, 1) +
      txt(434, 151, "Estrade et siège", iv, 17) +
      line(551, 158, 602, 230, aqua, 1, "4 4") +
      label(704, 191, "Colimaçon", aqua) +
      line(708, 198, 708, 223, aqua, 1) +
      dim(106, 349, 530, "≈ 100 m") +
      dim(48, 308, 106, "≈ 20 m", -90) +
      txt(97, 397, "S  ·  retour", gold, 18) +
      txt(477, 397, "N  ·  vers le deuxième plateau", gold, 18) +
      line(219, 390, 449, 390, gold, 1.7, "4 5") +
      flag(449, 390, gold) +
      each(6, (i) =>
        box(
          96 + i * 33,
          429,
          30,
          17,
          "none",
          ["#384d74", "#786792", "#b395cd", "#faae6e", "#fbc56d", "#a9dbc9"][i],
          2,
        ),
      ) +
      txt(321, 444, "Variation de lumière · épisode 2", gray, 16),
  );
  global.PLANS = PLANS;
  global.schema = schema;
})(typeof module !== "undefined" ? module.exports : window);
