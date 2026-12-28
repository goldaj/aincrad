// Dessin de l’étage 2. Unités métriques, est en x, sud en y. Un nœud partagé
// est conservé dans la courbe, jusque dans les exports des profils.
"use strict";
// La couronne suit donnees/superficies.csv. Le cadre du grain et de la
// peinture reste fixe quand on rogne le bord. Aucune adresse ne change d’échelle.
const R = 4960,
  demiFond = 5000,
  side = 10450;
const U = [-1000, -3950],
  M = [1121, -1829],
  T = [160, 3930],
  H = [1320, 4270];
const secteurs = { U, M, T, H };
const dxy = ([x, y], u, v) => [x + u, y + v];
const u = (x, y) => dxy(U, x, y),
  m = (x, y) => dxy(M, x, y),
  t = (x, y) => dxy(T, x, y);
const curves = [];
function voie(id, name, kind, width, points, way, attrs = {}) {
  curves.push({ id, name, kind, width, points, way: way.split(" "), ...attrs });
}
const pied = [-83, -4318],
  car = [-1000, -3620],
  fourche = [-930, -2030],
  mine = [1540, -1530],
  gorge = [-840, 370],
  sortie = [-540, 3220],
  savane = [-2070, -3570],
  val = [-2640, -3200],
  puits = [-3610, -2360],
  oued = [-4350, 860],
  col = [-3120, 2990],
  grotte = [-1740, 4120],
  source = [-1450, 4380],
  tapis = [-2110, -2570],
  selle = [-2160, 940],
  porte = t(0, -95),
  rond = t(34, 0),
  hall = [1245, 4170],
  verger = [3380, -1990],
  spire = [3450, 1140],
  mare = [2620, 3170],
  corniche = [2460, -2770];
const marches = [
  [-83, -4353, 32],
  [-67, -4353, 24],
  [-67, -4345, 24],
  [-83, -4345, 16],
  [-83, -4337, 16],
  [-67, -4337, 8],
  [-67, -4329, 8],
  [-83, -4329, 0],
  [-83, -4318, 0],
];
voie(
  "lacets",
  "Quatre volées de pierre",
  "escalier",
  3.1,
  marches.map((p) => p.slice(0, 2)),
  "seuil marches pied",
  { profil: marches, rectiligne: true },
);
voie(
  "prairie",
  "Le champ d’arrivée",
  "trajet",
  4,
  [
    pied,
    [-89, -4250],
    [-157, -4170],
    [-248, -4120],
    [-367, -4105],
    [-482, -4030],
    [-616, -3995],
    [-725, -3900],
    [-831, -3802],
    [-924, -3772],
    [-987, -3773],
    [-1000, -3788],
    u(0, 150),
  ],
  "pied champ porte-sud",
);
const grandeRue = [u(0, 150), u(0, 140), u(0, 65), u(0, 43), u(0, 31), U];
voie("entree", "La rue du portail", "ville", 7, grandeRue, "porte-sud halte marche escalier portail", {
  profil: grandeRue.map(([x, y], i) => [x, y, i < 4 ? 0 : 3]),
});
voie("sud", "Sortie vers les pâtures", "ville", 7, grandeRue.slice().reverse(), "portail marche porte-sud", {
  profil: curves.at(-1).profil.slice().reverse(),
});
voie(
  "croix",
  "Le carrefour sous la ville",
  "trajet",
  4.8,
  [u(0, 150), [-1000, -3788], [-1000, -3773], car],
  "porte-sud carrefour",
);
voie("eglise", "De l’arche à la fenêtre", "ville", 4, [U, u(22, 0), u(30, 0)], "portail eglise");
voie(
  "est",
  "La place des métiers",
  "ville",
  4.6,
  [u(30, 0), u(30, 17), u(62, 17), u(77, 0), u(108, 0), u(150, 0)],
  "eglise place-est porte-est",
);
voie(
  "nord",
  "Les maisons du nord",
  "ville",
  5,
  [U, u(0, -33), u(0, -62), u(0, -116), u(0, -150)],
  "portail venelles colonne porte-nord",
);
voie(
  "cour",
  "Le chemin de la crête",
  "ville",
  2.5,
  [u(0, -62), u(-30, -62), u(-30, -92), u(-44, -92)],
  "venelles maison-haute",
);
voie(
  "ouest",
  "À travers la couronne",
  "ville",
  6,
  [U, u(-29, 0), u(-75, 0), u(-150, 0)],
  "portail toits porte-ouest",
);
voie(
  "sucre",
  "Le détour des pâtissiers",
  "ville",
  3,
  [u(-75, 0), u(-75, -23), u(-55, -23), u(-55, -46)],
  "toits ruelle patissier",
);
voie(
  "herbes",
  "La savane haute",
  "trajet",
  3.6,
  [u(-150, 0), [-1230, -3950], [-1360, -3870], [-1585, -3835], [-1815, -3658], savane],
  "porte-ouest herbes savane",
);
voie(
  "vallon",
  "Entre les deux masses rocheuses",
  "trajet",
  3,
  [savane, [-2250, -3485], [-2380, -3360], [-2520, -3275], [-2568, -3200], [-2610, -3200], val],
  "savane vallon",
);
voie(
  "desert",
  "Au pied des aiguilles de grès",
  "trajet",
  2.7,
  [val, [-2720, -3200], [-2930, -3110], [-3050, -2910], [-3340, -2810], [-3430, -2480], puits],
  "vallon aride aiguilles citerne",
);
voie(
  "oued",
  "Le lit sec de l’ouest",
  "projet",
  3.1,
  [
    puits,
    [-3830, -2060],
    [-3720, -1780],
    [-3845, -1450],
    [-4110, -1170],
    [-4140, -850],
    [-4480, -410],
    [-4580, 130],
    [-4280, 465],
    oued,
  ],
  "citerne terrasses oued",
);
voie(
  "balcon",
  "Le bord des chutes sèches",
  "projet",
  2.9,
  [
    oued,
    [-4250, 1210],
    [-4000, 1380],
    [-3955, 1700],
    [-3680, 1910],
    [-3640, 2230],
    [-3280, 2410],
    [-3250, 2800],
    col,
  ],
  "oued falaises col",
);
voie(
  "mont",
  "Vers la mesa du sud",
  "projet",
  2.7,
  [col, [-2770, 3120], [-2410, 3510], [-2120, 3500], [-1940, 3760], [-1770, 3850], [-1740, 4040], grotte],
  "col rampe grotte",
);
voie(
  "jardin",
  "L’herbe du jardin",
  "trajet",
  1.65,
  [source, [-1418, 4391], [-1397, 4409], [-1379.3, 4414]],
  "issue source arbre cabane",
);
voie(
  "ravin",
  "Le sentier du sud-ouest",
  "trajet",
  3.6,
  [car, [-1055, -3480], [-1280, -3370], [-1395, -3160], [-1650, -3000], [-1790, -2860]],
  "carrefour prairies ravin",
);
voie(
  "pont",
  "Au-dessus de la faille",
  "pont",
  4.2,
  [
    [-1790, -2860],
    [-1830, -2820],
    [-1870, -2780],
  ],
  "ravin pont rive",
  { rectiligne: true },
);
voie(
  "creux",
  "La cuvette aux arbustes",
  "trajet",
  3.4,
  [[-1870, -2780], [-1960, -2675], tapis],
  "rive creux",
);
voie(
  "liaison",
  "La traverse des hautes herbes",
  "trajet",
  3.3,
  [tapis, [-2070, -2410], [-1720, -2270], [-1570, -2110], [-1220, -2140], fourche],
  "creux tamaris fourche",
);
voie(
  "couloir",
  "Le long de l’entaille",
  "projet",
  2.5,
  [
    [-1790, -2860],
    [-1680, -2800],
    [-1560, -2620],
    [-1485, -2510],
    [-1390, -2360],
    [-1300, -2250],
    [-1220, -2140],
  ],
  "ravin remontee",
);
voie(
  "ouest-haut",
  "Au revers du ravin",
  "projet",
  2.4,
  [tapis, [-2580, -2490], [-2920, -2130], [-3180, -2260], puits],
  "creux corniches citerne",
);
voie(
  "marome",
  "La route des provisions",
  "trajet",
  4.3,
  [
    car,
    [-710, -3540],
    [-480, -3310],
    [-327, -3280],
    [-195, -3170],
    [95, -3000],
    [330, -2580],
    [524, -2390],
    [765, -2076],
    m(-90, -36),
    m(-50, 0),
    M,
  ],
  "carrefour pature-ne jonction chemin-marome marome",
);
voie(
  "dorsale",
  "La porte du levant",
  "trajet",
  3.6,
  [u(150, 0), [-789, -3950], [-654, -3845], [-414, -3720], [-132, -3610], [30, -3290], [95, -3000]],
  "porte-est boucles jonction",
);
voie(
  "bazar",
  "L’étal et la forge",
  "ville",
  2.8,
  [M, m(17, 0), m(31, -12), m(46, -12)],
  "marome echoppe forge",
);
voie(
  "mine",
  "Dans le vallon du métal",
  "trajet",
  3,
  [M, m(0, 33), m(42, 65), [1290, -1735], [1345, -1640], [1450, -1530], [1510, -1530], mine],
  "marome front filon",
);
voie(
  "relais",
  "Des mines au centre des pâtures",
  "trajet",
  3.2,
  [
    M,
    m(0, 33),
    m(-56, 100),
    [760, -1650],
    [310, -1450],
    [-105, -1420],
    [-456, -1570],
    [-712, -1760],
    fourche,
  ],
  "marome croisee pierre-ronde fourche",
);
voie(
  "falun",
  "Le sentier des fossiles",
  "projet",
  2.6,
  [
    [-327, -3280],
    [85, -3650],
    [410, -3630],
    [710, -3880],
    [1050, -3710],
    [1510, -3830],
    [1715, -3240],
    [2130, -3120],
    corniche,
  ],
  "pature-ne fossiles ermitage corniche",
);
voie(
  "vergers",
  "Sur les terrasses fruitières",
  "projet",
  2.8,
  [corniche, [2750, -2600], [2770, -2330], [3110, -2080], verger],
  "corniche pigeonnier verger",
);
voie(
  "rouge",
  "La veine rouge",
  "projet",
  3.2,
  [mine, [1810, -1420], [2025, -1560], [2210, -1770], [2690, -1915], [2900, -1840], verger],
  "filon carriere verger",
);
voie(
  "flanc",
  "La lèvre de l’est",
  "projet",
  2.6,
  [
    verger,
    [3650, -1790],
    [3900, -1160],
    [4390, -860],
    [4360, -490],
    [4550, -100],
    [4290, 300],
    [3820, 630],
    [3880, 915],
    spire,
  ],
  "verger flanc sources spire",
);
voie(
  "brume",
  "Des gours aux fougères",
  "projet",
  2.9,
  [spire, [3050, 1580], [3130, 1930], [2870, 2160], [2900, 2610], mare],
  "spire gours cascade mare",
);
voie(
  "bambou",
  "La piste des grands roseaux",
  "projet",
  3,
  [mare, [2220, 3440], [1950, 3415], [1610, 3670], [1550, 3920], [1250, 3930], [1140, 4110]],
  "mare roseaux rotonde",
);
voie(
  "bassin",
  "La prairie centrale",
  "trajet",
  4.3,
  [
    fourche,
    [-1160, -1750],
    [-1080, -1300],
    [-730, -1060],
    [-800, -690],
    [-1100, -430],
    [-860, -110],
    [-840, 170],
    [-840, 270],
    gorge,
  ],
  "fourche pature point-vue cuvette gorge",
);
voie(
  "defile",
  "Entre les longues parois",
  "trajet",
  3.6,
  [
    gorge,
    [-840, 440],
    [-752, 523],
    [-777, 666],
    [-580, 835],
    [-621, 1030],
    [-790, 1170],
    [-690, 1480],
    [-890, 1700],
    [-870, 1990],
    [-740, 2190],
    [-960, 2450],
    [-902, 2600],
    [-630, 2860],
    [-640, 3045],
    sortie,
  ],
  "gorge etroit lacet lianes foret lisiere",
);
voie(
  "traverse",
  "Le replat des deux tables",
  "projet",
  2.3,
  [[-621, 1030], [-830, 941], [-990, 1006], [-1390, 815], [-1805, 740], selle],
  "etroit passage selle",
);
voie(
  "ocre",
  "La source des trois ocres",
  "projet",
  2.2,
  [selle, [-2350, 1505], [-2060, 1680], [-2190, 2100], [-2480, 2280], [-2730, 2800], col],
  "selle ocres arc col",
);
voie(
  "paves",
  "La route de pierre",
  "trajet",
  4.6,
  [sortie, [-469, 3305], [-433, 3430], [-80, 3530], [10, 3646], [157, 3715], porte],
  "lisiere dalles voie porte-t",
);
voie(
  "taran",
  "Vers la place orientale",
  "ville",
  4.5,
  [porte, t(0, -64), t(0, -34), T, rond],
  "porte-t taverne taran place-t",
);
voie("t-est", "Sous les lampes", "ville", 4, [rond, t(73, 0), t(95, 0)], "place-t lanternes sortie-t");
voie(
  "corne",
  "Au pied du labyrinthe",
  "trajet",
  4.5,
  [t(95, 0), [347, 3930], [501, 4000], [710, 3940], [820, 4140], [1020, 4070], [1140, 4110], hall],
  "sortie-t bois courbe rotonde seuil-tour",
);
const noeuds = new Set(curves.flatMap((c) => [c.points[0].join(), c.points.at(-1).join()]));
function joins(points, r = 0.21, nodes = noeuds) {
  let d = "M" + points[0].join(" ");
  for (let i = 1; i < points.length - 1; i++) {
    const [x, y] = points[i],
      delta = (k) =>
        [x + (points[i + k][0] - x) * r, y + (points[i + k][1] - y) * r]
          .map((j) => Number(j.toFixed(2)))
          .join(" ");
    d +=
      !r || nodes.has(x + "," + y) ? "L" + x + " " + y : "L" + delta(-1) + "Q" + x + " " + y + " " + delta(1);
  }
  return d + "L" + points.at(-1).join(" ");
}
for (const c of curves) c.d = joins(c.points, c.rectiligne || c.profil ? 0 : c.kind === "ville" ? 0.1 : 0.24);
// Aplatir seulement pour le calcul des dégagements et le semis. Le fichier des
// tracés et le lecteur conservent les mêmes Bézier quadratiques.
function aplat(d) {
  const tokens = d.match(/[MLQ]|-?[\d.]+/g),
    path = [];
  for (let i = 0; i < tokens.length;) {
    const type = tokens[i++],
      x = +tokens[i++],
      y = +tokens[i++];
    if (type === "Q") {
      const [a, b] = path.at(-1),
        u = +tokens[i++],
        v = +tokens[i++];
      const n = Math.max(2, Math.ceil(Math.sqrt(Math.hypot(u - 2 * x + a, v - 2 * y + b) * 3)));
      for (let j = 1; j <= n; j++) {
        const f = j / n,
          g = 1 - f;
        path.push([g * g * a + 2 * g * f * x + f * f * u, g * g * b + 2 * g * f * y + f * f * v]);
      }
    } else path.push([x, y]);
  }
  return path;
}
// Lit de la faille, prolongé des deux côtés du tablier.
const faille = [
  [-2420, -3200],
  [-2220, -3020],
  [-2020, -2990],
  [-1950, -2940],
  [-1830, -2820],
  [-1730, -2720],
  [-1680, -2580],
  [-1550, -2480],
  [-1510, -2350],
  [-1370, -2240],
];
module.exports = {
  faille,
  R,
  demiFond,
  side,
  U,
  T,
  M,
  H,
  u,
  t,
  m,
  curves,
  aplat,
  joins,
  marches,
  sortie,
  pied,
  grotte,
  source,
  hall,
  secteurs,
};
