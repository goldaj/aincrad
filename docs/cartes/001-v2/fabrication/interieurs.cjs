// Développement des espaces intérieurs de l'unique projet, dans le repère du disque.
// Les altitudes et les circulations sont conçues pour cet atlas. Les sources ne
// donnent ni les coordonnées ni la distribution exacte des salles.
const fs = require("node:fs"),
  path = require("node:path");
const { round, abs, hypot, sqrt, min, max } = Math;
const out = path.join(__dirname, "..", "donnees");
const interiors = {};
function steps(key) {
  return "tour-" + String(key).padStart(2, "0");
}
function len(line) {
  let v = 0;
  for (let i = 1; i < line.length; i++) v += hypot(line[i][0] - line[i - 1][0], line[i][1] - line[i - 1][1]);
  return v;
}
function add(k, q) {
  q.key = k;
  q.distance = +len(q.spine).toFixed(3);
  q.stations = q.stations.map(([name, point, txt, o = 0]) => ({
    name,
    point: typeof point === "number" ? q.spine.at(point) : point,
    txt,
    genre: o ? "o" : "x",
  }));
  q.pieces ??= [];
  q.stairs ??= [];
  q.annexes ??= [];
  interiors[k] = q;
}
add("grotte", {
  name: "La traversée calcaire",
  kind: "karst",
  origin: "grotte",
  view: "profondeurs0",
  plan: "grotte",
  fit: [-3201, -1313, 23.1],
  sources: [46, 48, 49, 50],
  dims: ["C023", "C024", "C025"],
  appui:
    "Le récit fait passer de la terre au gravier, puis décrit deux embranchements au moins et une salle profonde. Le jour arrive par le fond, derrière les concrétions.",
  dessin:
    "J’ai creusé une galerie sinueuse et plusieurs ramifications dans le ressaut. La chambre finale mesure 20 × 35 m. Des marches taillées dans la roche montent de la chambre au belvédère.",
  spine: [
    [-3275, -1142, 3.45],
    [-3279, -1161, 3.5],
    [-3277, -1185, 3.45],
    [-3286, -1200, 3.9],
    [-3270, -1229, 4.7],
    [-3249, -1246, 5.2],
    [-3216, -1252, 5.75],
    [-3202, -1273, 6.1],
    [-3184, -1302, 6.4],
    [-3172, -1312, 6.5],
    [-3194, -1325, 6.9],
    [-3215, -1340, 7.2],
    [-3207, -1363, 7.5],
    [-3170, -1370, 8.2],
    [-3142, -1392, 8.8],
    [-3117, -1400, 9.3],
    [-3117, -1418, 9.7],
    [-3117, -1453, 10.4],
    [-3117, -1483, 21.8],
  ],
  width: 4.7,
  annexes: [
    [
      [-3270, -1229],
      [-3294, -1249],
      [-3319, -1237],
      [-3348, -1251],
      [-3350, -1271],
    ],
    [
      [-3202, -1273],
      [-3223, -1287],
      [-3261, -1280],
      [-3275, -1295],
      [-3297, -1314],
      [-3310, -1302],
    ],
    [
      [-3194, -1325],
      [-3197, -1299],
      [-3238, -1309],
      [-3261, -1280],
    ],
    [
      [-3172, -1312],
      [-3146, -1315],
      [-3133, -1338],
      [-3097, -1354],
      [-3085, -1336],
    ],
    [
      [-3207, -1363],
      [-3220, -1381],
      [-3255, -1391],
      [-3284, -1380],
    ],
    [
      [-3255, -1391],
      [-3255, -1416],
      [-3242, -1427],
    ],
  ],
  pieces: [
    [-3286, -1200, 11, 14, "roche"],
    [-3350, -1271, 16, 19, "goutte"],
    [-3261, -1280, 17, 14, "roche"],
    [-3310, -1302, 14, 9, "roche"],
    [-3216, -1252, 14, 19, "roche"],
    [-3194, -1325, 10, 14, "roche"],
    [-3242, -1427, 12, 15, "goutte"],
    [-3085, -1336, 23, 14, "roche"],
    [-3117, -1435.5, 20, 35, "nef"],
  ],
  stairs: [[17, 18, 64]],
  exits: ["grotte", "belvedere"],
  stations: [
    ["Bouche sud", 0, "La terre sombre et les herbes cèdent rapidement au gravier.", 1],
    [
      "Première fourche",
      4,
      "L’embranchement de gauche descend vers une poche humide. La traversée continue sur la droite.",
      1,
    ],
    [
      "Poche des gouttes",
      [-3350, -1271, 4.2],
      "L’eau s’accumule derrière une lèvre de calcite au fond du cul-de-sac.",
    ],
    ["Deuxième fourche", 7, "Un passage étroit repart côté ouest entre deux parois fendues.", 1],
    [
      "Salle de la faille",
      [-3085, -1336, 6.7],
      "Une pièce plus basse reçoit une lumière froide dans les fissures.",
    ],
    [
      "Chambre des aiguilles",
      [-3117, -1435.5, 10.05],
      "Vingt mètres de large pour environ trente-cinq de profondeur. Le passage entre les pointes dégage un axe lumineux.",
      1,
    ],
    [
      "Jour du fond",
      -2,
      "Le dernier plan de roche s’ouvre sur le jour. Le projet place la montée dans cette percée.",
      1,
    ],
    ["Belvédère", -1, "Le point haut retrouve le chemin de corniche à 21,8 m dans le repère du projet."],
  ],
});
add("ruines", {
  name: "Les ruines de Medai",
  kind: "ruin",
  origin: "ruines",
  view: "vestiges3",
  plan: "passages",
  fit: [2207, -1685, 32.4],
  sources: [46, 98],
  dims: [],
  appui:
    "Le passage en ruine est au nord de Medai sur la voie est. La description du trajet le distingue du canyon et de la grotte.",
  dessin:
    "J’ai choisi une ancienne galerie de soutènement. L’escalier sud passe sous le mur effondré. Deux files de piliers longent un canal tari, puis trois volées regagnent les hauteurs.",
  spine: [
    [2292, -1592, 8.5],
    [2292, -1614, 1.3],
    [2292, -1646, 1.3],
    [2212, -1646, 2.1],
    [2212, -1672, 2.5],
    [2242, -1672, 3],
    [2242, -1706, 3.6],
    [2162, -1706, 4.2],
    [2162, -1730, 8.2],
    [2130, -1730, 8.2],
    [2130, -1746, 12.2],
    [2130, -1762, 12.2],
    [2130, -1791, 22.4],
  ],
  width: 6.4,
  annexes: [
    [
      [2292, -1646],
      [2324, -1646],
      [2324, -1690],
      [2295, -1690],
    ],
    [
      [2262, -1646],
      [2262, -1671],
      [2283, -1671],
    ],
    [
      [2212, -1646],
      [2184, -1646],
      [2184, -1669],
    ],
    [
      [2212, -1672],
      [2212, -1691],
      [2175, -1691],
    ],
    [
      [2242, -1706],
      [2270, -1706],
      [2270, -1740],
      [2306, -1740],
      [2306, -1776],
    ],
    [
      [2242, -1706],
      [2242, -1752],
      [2188, -1752],
      [2188, -1782],
    ],
    [
      [2162, -1706],
      [2126, -1706],
      [2126, -1682],
    ],
    [
      [2162, -1730],
      [2162, -1767],
    ],
  ],
  pieces: [
    [2292, -1646, 16, 18, "atrium"],
    [2238, -1646, 28, 12, "pile"],
    [2324, -1690, 15, 16, "atrium"],
    [2212, -1672, 14, 12, "atrium"],
    [2242, -1706, 16, 18, "atrium"],
    [2201, -1706, 57, 15, "pile"],
    [2242, -1752, 15, 16, "atrium"],
    [2188, -1782, 24, 14, "atrium"],
    [2306, -1776, 18, 27, "pile"],
    [2126, -1682, 18, 14, "atrium"],
    [2130, -1730, 14, 13, "atrium"],
  ],
  stairs: [
    [0, 1, 42],
    [7, 8, 24],
    [9, 10, 24],
    [11, 12, 60],
  ],
  exits: ["ruines", "ruines-haut"],
  stations: [
    [
      "Porte en ruine",
      0,
      "L’ouvrage antique perce le relief au-dessus de Medai. La position de la porte et sa maçonnerie sont de projet.",
      1,
    ],
    [
      "Parvis englouti",
      2,
      "Le sol de pierre bleue porte les arrachements d’un porche. On tourne vers l’ouest.",
    ],
    ["Coude des niches", 4, "Les alcôves en retrait sont trop étroites pour former un deuxième chemin."],
    [
      "Canal sec",
      [2201, -1706, 3.9],
      "Deux rangées de fûts cadrent une mince saignée asséchée entre les dalles.",
    ],
    [
      "Galerie aux dalles fendues",
      [2306, -1776, 4.1],
      "La lumière descend d’une fente étroite dans une salle latérale.",
    ],
    ["Palier des fougères", 9, "Un replat interrompt la montée avant les deux dernières volées."],
    [
      "Seuil des hauteurs",
      -1,
      "Le mur du nord s’efface derrière le point de départ du chemin vers la terrasse.",
    ],
  ],
});
add("palais", {
  name: "Le souterrain de la Cité",
  kind: "black",
  origin: "marches",
  view: "profondeurs1",
  plan: "galeries",
  fit: [54, 2796, 28.7],
  sources: [9, 17, 22, 27, 28, 31, 67, 69],
  dims: ["C029", "C030"],
  appui:
    "Au pied des marches, l’ouverture est à droite. Les égouts précèdent la porte du donjon. Le dernier virage à droite mène au croisement et à la salle carrée, face à la galerie.",
  dessin:
    "Les galeries sont sous le centre de la Cité. Je retiens un cube de pierre noire de 2,4 m d’arête au centre d’une salle à porte unique. Les longueurs des couloirs et la profondeur sont proposées.",
  spine: [
    [0, 2668, 0.78],
    [0, 2692, -8.5],
    [-36, 2692, -8.5],
    [-36, 2748, -8.9],
    [0, 2748, -9.1],
    [0, 2772, -9.2],
    [0, 2801, -14],
    [71, 2801, -14],
    [71, 2757, -14],
    [113, 2757, -14],
    [113, 2791, -14],
    [181, 2791, -14],
    [181, 2899, -14],
    [126, 2899, -14],
    [126, 2864, -14],
    [126, 2858, -14],
    [126, 2852, -14],
  ],
  width: 6,
  annexes: [
    [
      [-36, 2722],
      [-80, 2722],
      [-80, 2750],
    ],
    [
      [0, 2801],
      [-63, 2801],
      [-63, 2867],
      [-32, 2867],
    ],
    [
      [31, 2801],
      [31, 2853],
      [72, 2853],
      [72, 2910],
    ],
    [
      [31, 2853],
      [31, 2896],
      [0, 2896],
      [0, 2934],
    ],
    [
      [71, 2757],
      [71, 2721],
      [149, 2721],
      [149, 2762],
    ],
    [
      [181, 2791],
      [204, 2791],
      [204, 2824],
    ],
    [
      [181, 2899],
      [181, 2924],
      [132, 2924],
    ],
    [
      [126, 2864],
      [90, 2864],
    ],
    [
      [126, 2864],
      [159, 2864],
      [159, 2835],
    ],
  ],
  pieces: [
    [0, 2772, 13, 10, "porte"],
    [-63, 2867, 18, 16, "repos"],
    [31, 2853, 13, 13, "halle"],
    [0, 2934, 20, 13, "repos"],
    [71, 2757, 16, 15, "halle"],
    [113, 2791, 18, 13, "halle"],
    [181, 2841, 13, 35, "sombre"],
    [181, 2899, 14, 13, "halle"],
    [126, 2849, 18, 18, "cube"],
  ],
  stairs: [
    [0, 1, 52],
    [5, 6, 28],
  ],
  exits: ["marches", "salle"],
  stations: [
    ["Marches des douves", 0, "Départ sous la chaussée, à l’arrière du palais.", 1],
    ["Ouverture à droite", 1, "Face au sud à la fin de la descente, le passage tourne à l’ouest.", 1],
    ["Égouts", [-36, 2722, -8.7], "Passage humide et étroit sous la surface des douves.", 1],
    ["Seuil du donjon", 5, "Après les conduits, blocs noirs et grandes dalles irrégulières.", 1],
    [
      "Galerie des fûts",
      [181, 2841, -14],
      "Des supports de pierre renflés et des arcs maçonnés scandent la galerie.",
      1,
    ],
    [
      "Virage à droite",
      13,
      "On regarde vers le nord après le dernier coude. Le seuil blanc est dans l’axe.",
      1,
    ],
    [
      "Croisement",
      14,
      "À droite, un angle mort. Les dix mètres concernent un déplacement vers la gauche sur la branche transversale.",
      1,
    ],
    [
      "Salle du cube",
      [126, 2849, -14],
      "Une seule porte. Le volume au centre est un cube poli. La voie de passage s’arrête devant son socle.",
      1,
    ],
  ],
});

const center = [-83, -4283];
function random(seed) {
  return () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296;
}
function pickLevel(level, start, end) {
  const h = +(4.6 * (level - 1)).toFixed(1),
    height = 4.6,
    C = 22;
  const rand = random(8923 * level + 15719);
  const nodes = new Map(),
    edges = [];
  let basis = level % 4 === 0 ? -1 : 1;
  for (let y = -6; y <= 6; y++)
    for (let x = -6; x <= 6; x++) {
      if (hypot(x, y) > 6.17) continue;
      // Des cours de service à ciel fermé sont ménagées derrière des anneaux de piliers.
      if (
        ![start, end].some(([i, j]) => i === x && j === y) &&
        ((level % 5 === 2 && max(abs(x), abs(y)) < 2) ||
          (level % 5 === 3 && abs(x) === 3 && abs(y) === 3) ||
          (level % 5 === 4 && abs(y) < 2 && abs(x) > 3) ||
          (level % 5 === 0 && abs(x) === 2 && abs(y) === 2))
      )
        continue;
      const pt = [x * C + center[0], y * C + center[1]];
      const item = { x, y, pt, key: x + "," + y, next: [], root: null };
      item.root = item;
      nodes.set(item.key, item);
      for (let [u, v] of [
        [x - 1, y],
        [x, y - 1],
      ]) {
        let near = nodes.get(u + "," + v);
        if (!near) continue;
        const axial =
          level % 3 === 0
            ? x === u
              ? -0.15
              : 0.13
            : level % 3 === 1
              ? x === u
                ? 0.18
                : -0.14
              : max(abs(x), abs(y)) === max(abs(u), abs(v))
                ? -0.15
                : 0.1;
        edges.push([item, near, rand() + axial * basis]);
      }
    }
  const up = nodes.get(end.join(",")),
    base = nodes.get(start.join(","));
  const root = (k) => (k.root === k ? k : (k.root = root(k.root)));
  const chosen = [];
  for (const [a, b] of edges.sort((a, b) => a[2] - b[2])) {
    if (root(a) === root(b) && rand() > 0.07 + (level % 3) * 0.035) continue;
    root(a).root = root(b);
    a.next.push(b);
    b.next.push(a);
    chosen.push([a, b]);
  }
  const prev = new Map([[base, null]]),
    list = [base];
  for (let k = 0; k < list.length; k++)
    for (let item of list[k].next)
      if (!prev.has(item)) {
        prev.set(item, list[k]);
        list.push(item);
      }
  if (list.length !== nodes.size) throw Error("Salle isolée " + level);
  const way = [];
  for (let current = up; current; current = prev.get(current)) way.unshift(current);
  const path = new Set(way.slice(1).map((b, i) => [way[i].key, b.key].sort().join(";")));
  const annexes = chosen
    .filter(([a, b]) => !path.has([a.key, b.key].sort().join(";")))
    .map(([a, b]) => [a.pt, b.pt]);
  const rest = way[Math.floor(way.length * 0.5)],
    pieces = [];
  const turn = level % 3;
  const distinct = [];
  for (let q of nodes.values()) {
    let { x, y, pt } = q,
      kind = "",
      w = 10,
      l = 10;
    if (q === up || q === base) {
      kind = q === up ? "up" : level === 1 ? "vest" : "down";
      w = l = 15;
    } else if (q === rest) {
      kind = "repos";
      w = 16;
      l = 13;
    } else if (q.next.length >= 4 || (max(abs(x), abs(y)) === 3 && q.next.length >= 3 && rand() < 0.6)) {
      kind = "halle";
      w = l = turn === 1 ? 17 : 15;
      distinct.push(q);
    } else if (q.next.length === 1) {
      kind = "cul";
      w = rand() > 0.35 ? 10 : 13;
      l = 9 + round(rand() * 3);
    } else if (rand() < 0.24) {
      kind = rand() < 0.55 ? "rot" : "halle";
      w = 10 + round(rand() * 4);
      l = kind === "rot" ? w : 11;
    }
    if (kind) pieces.push([...pt, w, l, kind]);
  }
  const spine = way.map((n) => [...n.pt, h]);
  if (level === 1) spine.unshift([center[0], center[1] + 150, h]);
  const next = steps(level + 1),
    prevKey = level === 1 ? "" : steps(level - 1);
  add(steps(level), {
    name: "Tour · niveau " + level,
    kind: "tower",
    origin: "tour",
    view: level === 1 ? "tolbana3" : "profondeurs3",
    plan: "tour",
    fit: [...center, 28.2],
    level,
    height,
    h,
    prev: prevKey,
    next,
    sources: [33, 40, 42, 62],
    dims: ["C013", "C014", "C020"],
    appui:
      "Le fût mesure environ 300 m de diamètre sur 100 m de haut. Le texte décrit des salles de repos en pierre et situe le terme du labyrinthe au 20ᵉ niveau intérieur.",
    dessin:
      "Je réserve une hauteur de 4,6 m, dalle comprise. Les couloirs, les chambres et le parcours de ce niveau sont entièrement proposés. L’escalier rejoint la même rotonde sur le plan au-dessus.",
    width: 4.7 + (level % 3) * 0.55,
    spine,
    annexes,
    pieces,
    exits: ["seuil-tour", "tour"],
    stations: [
      [
        level === 1 ? "Entrée sud" : "Palier d’arrivée",
        0,
        level === 1
          ? "Au débouché du bois, deux bornes encadrent la porte du fût."
          : "La rotonde partage son axe avec la montée du niveau précédent.",
      ],
      [
        "Repos",
        [...rest.pt, h],
        "Une salle de repos au milieu de ce parcours. Les dalles sont en pierre froide. Sa position et sa forme sont proposées.",
      ],
      ["Montée vers " + (level + 1), -1, "La rotonde d’escalier rejoint le palier du niveau supérieur."],
    ],
  });
}
const landings = [
  [0, 6],
  [4, -3],
  [-4, -3],
  [2, 5],
  [-5, 1],
  [1, -5],
  [4, 3],
  [-3, 4],
  [-3, -4],
  [5, 1],
  [-1, 5],
  [-5, -2],
  [3, -4],
  [4, 4],
  [-5, 2],
  [0, -5],
  [5, 2],
  [-3, 5],
  [-4, -4],
  [0, 5],
];
for (let k = 1; k < 20; k++) pickLevel(k, landings[k - 1], landings[k]);
add(steps(20), {
  name: "Tour · niveau 20",
  kind: "hall",
  level: 20,
  origin: "salle-tour",
  view: "profondeurs3",
  plan: "salle",
  fit: [...center, 28.2],
  h: 87.4,
  height: 12.6,
  prev: steps(19),
  next: "",
  sources: [40, 42, 63, 101],
  dims: ["C020", "C021", "C022"],
  appui:
    "Au-delà des feux et du double battant s’étend une salle d’environ 20 × 100 m, avec deux rangées de piliers. Derrière le siège de l’estrade, une petite porte gagne la spirale du nord.",
  dessin:
    "Le dernier niveau occupe les 12,6 m sous la dalle. On passe à droite du siège. Le sol de l’estrade est à 89,2 m et le colimaçon gagne les 10,8 m restants sur son axe nord.",
  width: 5.8,
  spine: [
    [-83, -4173, 87.4],
    [-83, -4192, 87.4],
    [-55, -4192, 87.4],
    [-55, -4220, 87.4],
    [-83, -4220, 87.4],
    [-83, -4240, 87.4],
    [-83, -4320, 87.4],
    [-83, -4325, 89.2],
    [-80, -4328, 89.2],
    [-80, -4334, 89.2],
    [-83, -4337, 89.2],
    [-83, -4340, 89.2],
    [-83, -4353, 89.2],
  ],
  annexes: [
    [
      [-83, -4192],
      [-136, -4192],
      [-136, -4233],
      [-192, -4233],
      [-192, -4283],
      [-164, -4283],
      [-164, -4322],
      [-130, -4322],
    ],
    [
      [-136, -4233],
      [-136, -4260],
      [-114, -4260],
      [-114, -4300],
      [-143, -4300],
    ],
    [
      [-192, -4283],
      [-211, -4283],
      [-211, -4310],
    ],
    [
      [-164, -4322],
      [-164, -4355],
      [-129, -4355],
      [-129, -4389],
      [-91, -4389],
    ],
    [
      [-55, -4192],
      [-25, -4192],
      [-25, -4233],
      [12, -4233],
      [12, -4290],
      [-36, -4290],
      [-36, -4335],
      [17, -4335],
      [17, -4314],
    ],
    [
      [-25, -4233],
      [-25, -4261],
      [-55, -4261],
    ],
    [
      [-36, -4290],
      [-56, -4290],
      [-56, -4324],
    ],
    [
      [-36, -4335],
      [-36, -4398],
      [-82, -4398],
    ],
    [
      [-36, -4372],
      [-7, -4372],
    ],
  ],
  pieces: [
    [-83, -4173, 15, 15, "down"],
    [-83, -4290, 20, 100, "trone"],
    [-83, -4353, 11, 11, "spirale"],
    [-83, -4220, 14, 13, "repos"],
    [-136, -4233, 14, 17, "halle"],
    [-192, -4283, 15, 15, "rot"],
    [-164, -4322, 14, 14, "halle"],
    [-129, -4389, 11, 12, "cul"],
    [12, -4290, 21, 32, "halle"],
    [-36, -4335, 15, 14, "halle"],
    [-36, -4398, 14, 12, "cul"],
    [-25, -4233, 18, 14, "halle"],
    [-114, -4300, 15, 15, "cul"],
    [-55, -4192, 14, 14, "cul"],
  ],
  stairs: [[6, 7, 10]],
  exits: ["tour", "spirale"],
  stations: [
    ["Arrivée du niveau 19", 0, "La dernière montée débouche dans une rotonde au sud."],
    ["Repos", 4, "Un espace minéral plus calme avant la porte."],
    ["Double battant", 5, "Deux feux flanquent les panneaux de pierre grise ornés de reliefs.", 1],
    [
      "Grande salle",
      [-83, -4290, 87.4],
      "Deux files de colonnes rythment l’allée. Des entrelacs sertis courent entre les dalles.",
      1,
    ],
    [
      "Estrade",
      7,
      "Un seul escalier frontal conduit au siège. Le passage latéral se poursuit derrière lui.",
      1,
    ],
    ["Petite porte", 11, "La porte derrière le siège ouvre sur le noyau du colimaçon.", 1],
    [
      "Colimaçon",
      12,
      "Les marches gagnent le deuxième plateau. La hauteur de la dernière volée est un choix de projet.",
      1,
    ],
  ],
});
function write() {
  fs.writeFileSync(
    path.join(out, "interieurs.json"),
    JSON.stringify(
      {
        repere:
          "Mètres du dessin. X vers l’est, Y vers le sud, Z vers le haut. Les coordonnées sont proposées. Les cotes documentaires sont reliées par identifiant.",
        interiors,
      },
      null,
      2,
    ) + "\n",
  );
  let tower = Object.values(interiors).filter((k) => k.level);
  console.log(
    "Plans intérieurs",
    Object.keys(interiors).length,
    "| tour",
    round(tower.reduce((t, v) => t + v.distance, 0)),
    "m à plat | grotte",
    interiors.grotte.distance,
    "| ruines",
    interiors.ruines.distance,
    "| donjon",
    interiors.palais.distance,
  );
}
if (require.main === module) write();
module.exports = { interiors };
