// Coordonnées de dessin, en mètres. Même origine et mêmes axes que la V1. +y = sud.
// Les sommets de polyligne sont de nouvelles propositions de placement. Même les
// chemins dont l'ordre des arrêts est documenté ne sont pas un relevé de terrain.
const R = 5000,
  side = 10450,
  CY = 4200,
  CR = 2852.05096,
  Y = 3280;
const DIR = 0.59,
  S = Math.sin(DIR),
  C = Math.cos(DIR);
const rezeru = (x, y) => [-C * (4900 + y) + S * x, S * (4900 + y) + C * x];
const gate = (deg) => [CR * Math.sin((deg * Math.PI) / 180), CY - CR * Math.cos((deg * Math.PI) / 180)];
const toM = ([x, y]) => [(x - 626) / 0.12, (y - 606) / 0.12];
const curves = [];
function track(id, name, kind, coords, way, width = 4) {
  const points = coords.map((p) => p.map((c) => Math.round(c * 100) / 100));
  curves.push({ id, name, kind, points, way, width });
}
// Les ruptures entre bouche et belvédère, et entre deux salles, sont intentionnelles.
track(
  "ouest",
  "De la porte nord-ouest à Horunka",
  "trajet",
  [
    gate(-47.6),
    [-2132, 2250],
    [-2228, 2214],
    [-2265, 2183],
    [-2358, 2155],
    [-2417, 2067],
    [-2350, 1900],
    [-2400, 1792],
    [-2608, 1650],
    [-2690, 1530],
    [-2725, 1283],
    [-2716, 1083],
    [-2792, 908],
    [-3025, 558],
    [-2868, 350],
    [-2834, 330],
    [-2834, 310],
    [-2834, 218],
  ],
  ["pno", "prairie", "foret", "horunka"],
  6,
);
track(
  "nord-bois",
  "Chemin des racines",
  "trajet",
  [
    [-2834, 218],
    [-2848, 214],
    [-2849, 201],
    [-2845, 184],
    [-2853, 163],
    [-2857, 145],
    [-2886, 75],
    [-2949, 55],
    [-2983, -125],
    [-3033, -358],
    [-2892, -467],
    [-3006, -616],
    [-3210, -698],
    [-3258, -975],
    [-3279, -1110],
    [-3275, -1142],
  ],
  ["horunka", "bifurcation", "porte-bois", "racines", "grotte"],
  3.8,
);
track(
  "pommiers",
  "Sentier du verger",
  "trajet",
  [
    [-2845, 184],
    [-2811, 172],
    [-2806, 141],
    [-2807, 103],
    [-2862, 28],
    [-2983, -125],
  ],
  ["bifurcation", "verger", "racines"],
  2.4,
);
track(
  "sortie",
  "Du belvédère au col",
  "projet",
  [
    [-3117, -1483],
    [-3125, -1633],
    [-3175, -1733],
    [-2659, -1683],
    [-2050, -1767],
    [-1300, -1783],
    [-883, -1725],
    [-616, -1716],
    [-300, -1867],
    [250, -1933],
    [483, -2017],
    [158, -2325],
  ],
  ["belvedere", "hauts", "col"],
);
track(
  "direct",
  "La route de Rata",
  "trajet",
  [
    gate(0),
    [-24, 1067],
    [-111, 982],
    [-229, 842],
    [-292, 750],
    [-92, 517],
    [-316, 292],
    [-275, -67],
    [-290, -113],
    [-370, -237],
    [-417, -333],
    [-400, -608],
    [-492, -925],
    [-358, -1192],
    [-433, -1442],
  ],
  ["pn", "rata", "marais", "canyon"],
  5.6,
);
track(
  "nord-raccord",
  "Débouché du canyon",
  "projet",
  [
    [-433, -1442],
    [-292, -1767],
    [-83, -1908],
    [58, -2183],
    [158, -2325],
  ],
  ["canyon", "col"],
);
track(
  "est",
  "Sentier de montagne par Medai",
  "trajet",
  [
    gate(39.4),
    [1770, 1944],
    [1717, 1883],
    [1708, 1667],
    [1950, 1283],
    [1867, 1092],
    [1248, 825],
    [1136, 636],
    [1042, 408],
    [983, 300],
    [1075, 117],
    [992, -217],
    [859, -378],
    [825, -450],
    [841, -485],
    [897, -665],
    [950, -758],
    [1260, -940],
    [1680, -1015],
    [1892, -1092],
    [2067, -1341],
    [2292, -1592],
  ],
  ["pne", "montagne", "medai", "ruines"],
  4.8,
);
track(
  "est-raccord",
  "Le chemin au-dessus des ruines",
  "projet",
  [
    [2130, -1791],
    [2000, -1842],
    [1417, -2033],
    [967, -2050],
    [483, -2017],
  ],
  ["ruines-haut", "hauts", "col"],
);
track(
  "col",
  "Vers la terrasse",
  "projet",
  [
    [158, -2325],
    [0, -2517],
    [58, -2667],
    [225, -2941],
    [200, -2973],
    [200, -2996],
    [200, -3050],
    [196.9, -3071],
    [198.2, -3079],
    [200, -3083],
  ],
  ["col", "tolbana"],
  5,
);
track(
  "tour",
  "Porte de Tolbana et bois",
  "trajet",
  [
    [200, -3083],
    [200, -3177],
    [200, -3194],
    [99, -3270],
    [-33, -3508],
    [33, -3733],
    [-58, -3933],
    [-17, -4050],
    [-83, -4133],
  ],
  ["tolbana", "porte-tol", "sylve", "tour"],
  4.1,
);
track(
  "clair",
  "Sente sous les ronces",
  "projet",
  [
    [-17, -4050],
    [6, -4030],
    [25, -4058],
  ],
  ["sylve", "clairiere"],
  1.4,
);
track(
  "ferme",
  "Vers la pâture",
  "trajet",
  [
    [200, -3083],
    [266, -3083],
    [306, -3083],
    [345, -3077],
    [395, -3102],
    [416, -3103],
    [429, -3106],
  ],
  ["tolbana", "pont-tol", "est-tol", "ferme"],
);
track(
  "pente",
  "Au bord du vide",
  "projet",
  [
    [-2265, 2183],
    [-2633, 2075],
    [-3250, 2000],
    [-3592, 2100],
    [-3675, 2333],
    [-3908, 2567],
    rezeru(0, -119),
    rezeru(0, -53),
  ],
  ["prairie", "rezeru"],
  2.9,
);
track(
  "traverse",
  "Traverse des pâtures",
  "fans",
  [
    [-2725, 1283],
    [-2467, 1383],
    [-2067, 1142],
    [-1483, 925],
    [-1234, 908],
    [-917, 1008],
    [-534, 1092],
    [-134, 942],
    [233, 742],
    [775, 675],
    [1136, 636],
  ],
  ["traverse", "montagne"],
  3.4,
);
track(
  "quai",
  "Embranchement du petit port",
  "fans",
  [
    [1248, 825],
    [1445, 853],
    [1566, 780],
    [1647, 770],
    [1696, 748],
    [1740, 728],
    [1775, 600],
  ],
  ["montagne", "passerelle", "port"],
  3.3,
);
track(
  "peche",
  "Chemin de pêche",
  "fans",
  [
    [-3592, 2100],
    [-3685, 2264],
    [-3683, 2414],
    [-3605, 2577],
    [-3525, 2704],
    [-3411, 2798],
    [-3373, 2900],
    [-3348, 2898],
  ],
  ["prairie", "cabane"],
  2.2,
);
track(
  "districts",
  "De la place au parc de l’est 7",
  "ville",
  [
    [0, Y + 25],
    [0, 3542],
    [0, 3621],
    [164, 3645],
    [278, 3696],
    [387, 3763],
    [548, 3847],
    [630, 3900],
    [745, 3978],
    [870, 4060],
    [954, 4086],
    [998, 4086],
    [998, 4046],
  ],
  ["place", "etals", "fruitiers", "sept", "allee", "eglise"],
  5.2,
);
track(
  "venelles",
  "Bosquets et raccourcis vers l’est 5",
  "ville",
  [
    [998, 4046],
    [998, 4081],
    [1080, 4081],
    [1122, 4064],
    [1145, 3975],
    [1150, 3907],
    [1100, 3893],
    [1100, 3840],
    [1149, 3807],
    [1149, 3744],
    [1118, 3734],
    [1118, 3665],
    [1128, 3624],
  ],
  ["eglise", "bosquets", "six", "jardins", "occasion", "terrain"],
  5.4,
);
track(
  "dessous",
  "Contournement du palais",
  "ville",
  [
    [-15, Y - 20],
    [-119, 3120],
    [-211, 3010],
    [-248, 2882],
    [-248, 2690],
    [-160, 2656],
    [0, 2656],
    [0, 2668],
  ],
  ["place", "arcades", "palais", "douve", "marches"],
  9,
);
track(
  "armurerie",
  "Ruelle de l’armurerie",
  "ville",
  [
    [0, 3578],
    [-97, 3578],
    [-97, 3601],
    [-171, 3616],
    [-171, 3637],
    [-239, 3637],
  ],
  ["etals", "ruelle", "armes"],
  5.2,
);
track(
  "lisiere",
  "Piste vers la ferme d’Horunka",
  "trajet",
  [
    [-2834, 218],
    [-2792, 221],
    [-2760, 219],
    [-2727, 224],
    [-2680, 198],
    [-2647, 168],
    [-2611, 169],
  ],
  ["horunka", "etable", "pature"],
  2.6,
);
track(
  "oratoire",
  "Détour proposé vers le jardin clos",
  "projet",
  [
    [-376, 3230],
    [-441, 3230],
    [-441, 3204],
    [-480, 3204],
    [-487, 3158],
    [-520, 3158],
  ],
  ["oratoire", "clos"],
  3.2,
);
const joins = (points, r = 0.24, nodes = null) => {
  let q = "M" + points[0].join(" ");
  for (let i = 1; i < points.length - 1; i++) {
    const [x, y] = points[i],
      delta = (k) =>
        [x + (points[i + k][0] - x) * r, y + (points[i + k][1] - y) * r].map((j) => j.toFixed(2)).join(" ");
    // Un arrondi classique évite le point de contrôle. Aux bifurcations on
    // conserve ce sommet, afin que toutes les branches se touchent exactement.
    if (nodes?.has(x + "," + y)) q += "L" + x + " " + y;
    else q += "L" + delta(-1) + "Q" + x + " " + y + " " + delta(1);
  }
  return q + "L" + points.at(-1).join(" ");
};
const junctions = new Set(curves.flatMap((q) => [q.points[0].join(","), q.points.at(-1).join(",")]));
// La petite passerelle du port occupe une position de traversée imposée par son tablier.
junctions.add("1696,748");
for (let row of curves) row.d = joins(row.points, row.kind === "ville" ? 0.05 : 0.266, junctions);
const sites = {
  horunka: [-2834, 218, 162],
  medai: [825, -450, 130],
  rezeru: [...rezeru(0, 0), 138],
  tolbana: [200, -3083, 143],
  ferme: [450, -3108, 94],
  tour: [-83, -4283, 180],
  ruines: [2292, -1592, 135],
  grotte: [-3275, -1142, 36],
  belvedere: [-3117, -1483, 26],
  clairiere: [25, -4058, 8],
  canyon: [-358, -1192, 45],
};
module.exports = { R, side, CY, CR, Y, DIR, rezeru, gate, toM, curves, sites, joins };
