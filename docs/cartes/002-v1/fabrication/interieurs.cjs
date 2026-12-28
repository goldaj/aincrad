// Développement des espaces intérieurs de l'unique projet, dans le repère du disque.
// Les altitudes et les circulations sont conçues pour cet atlas. Les sources ne
// donnent ni les coordonnées ni la distribution exacte des salles.
const fs = require("node:fs"),
  path = require("node:path");
const { round, hypot, sin, cos, PI } = Math;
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
const { H: center, U, hall, grotte, source } = require("./geographie.cjs");
const tracer = require("../../../../outils/cartographie/labyrinthe.cjs");
const precise = (n) => +n.toFixed(5);
function cercle(x, y, r, angle, z) {
  return [precise(x + cos(angle) * r), precise(y + sin(angle) * r), z];
}
add("grotte", {
  name: "Sous le jardin",
  kind: "karst",
  origin: "grotte",
  view: "jardin1",
  plan: "jardin",
  fit: [-1591, 4250, 21],
  width: 6.4,
  sources: [8, 17],
  dims: ["C038", "C039"],
  appui:
    "Une grotte avec un courant souterrain mène à la clairière perchée. Le gros rocher est à l’extérieur, près de la cabane.",
  dessin:
    "L’eau descend de la terrasse haute vers le jardin. La trace centrale suit le courant. Les poches latérales, la pente et les deux bouches sont proposées.",
  spine: [
    [...grotte, 57.2],
    [-1738, 4137, 56.9],
    [-1728, 4155, 56.4],
    [-1695, 4162, 56.1],
    [-1681, 4184, 55.7],
    [-1643, 4175, 55],
    [-1628, 4190, 54.4],
    [-1600, 4220, 53.8],
    [-1564, 4235, 53.3],
    [-1548, 4263, 52.9],
    [-1554, 4294, 51.9],
    [-1522, 4316, 51.4],
    [-1490, 4310, 50.9],
    [-1460, 4340, 50.1],
    [-1466, 4365, 49],
    [...source, 48],
  ],
  annexes: [
    [
      [-1728, 4155],
      [-1734, 4186],
      [-1751, 4192],
    ],
    [
      [-1643, 4175],
      [-1635, 4145],
      [-1602, 4136],
      [-1590, 4145],
    ],
    [
      [-1600, 4220],
      [-1617, 4255],
      [-1607, 4274],
      [-1584, 4271],
      [-1548, 4263],
    ],
    [
      [-1554, 4294],
      [-1570, 4300],
      [-1582, 4325],
      [-1573, 4337],
    ],
    [
      [-1490, 4310],
      [-1474, 4292],
      [-1473, 4278],
      [-1454, 4272],
    ],
  ],
  pieces: [
    [-1738, 4137, 17, 19, "poche"],
    [-1681, 4184, 18, 24, "poche"],
    [-1590, 4145, 21, 17, "poche"],
    [-1600, 4220, 37, 29, "poche"],
    [-1607, 4274, 26, 19, "poche"],
    [-1554, 4294, 29, 25, "poche"],
    [-1573, 4337, 16, 19, "poche"],
    [-1454, 4272, 24, 20, "poche"],
    [-1466, 4365, 18, 17, "poche"],
  ],
  exits: ["grotte", "issue", "jardin"],
  stations: [
    ["L’entrée", 0, "À la fin de la montée extérieure, le courant s’engage sous la table.", 1],
    ["Le premier seuil", 4, "La roche blonde prend un reflet bleu. Une anfractuosité remonte au nord."],
    ["Chambre d’érosion", 7, "L’eau s’étale au centre. Un conduit secondaire double le coude suivant."],
    ["Vasque basse", 10, "Les deux bras se retrouvent sous une voûte plus basse."],
    ["La lumière", 14, "Une bande de lumière chaude révèle les dernières dalles."],
    ["L’herbe du jardin", -1, "Le courant retrouve le jour dans l’enclos de la mesa.", 1],
  ],
});
const debouche = [-1050, -4089, 40];
add("galerie", {
  name: "Maison et galerie",
  kind: "ruin",
  origin: "maison-haute",
  view: "couronne2",
  plan: "galerie",
  fit: [-1049, -4066, 127],
  width: 1.55,
  sources: [32, 34],
  dims: ["C052", "C053", "C054", "C055", "C056", "C057"],
  appui:
    "Curable Pain décrit un mur mobile, un passage bas, vingt marches, une galerie de plus de cinquante mètres et une échelle en bois.",
  dessin:
    "Le premier point est au seuil de la maison. Les marches descendent de quatre mètres. Le sol de la galerie est à −1 m. La crête étant à +40 m, la montée dessinée mesure 41 m. L’estimation du texte pour l’échelle reste approximative.",
  spine: [
    [-1044, -4042, 3],
    [-1050, -4042, 3],
    [-1050, -4045, 3],
    [-1050, -4051, -1],
    [-1060, -4051, -1],
    [-1060, -4062, -1],
    [-1055, -4062, -1],
    [-1055, -4075, -1],
    [-1046, -4075, -1],
    [-1046, -4089, -1],
    [-1050, -4089, -1],
    debouche,
  ],
  pieces: [
    [-1051, -4042.5, 9.5, 8.2, "maison"],
    [-1050, -4089, 3.8, 3.5, "puits"],
  ],
  stairs: [[2, 3, 20]],
  exits: ["maison-haute", "crete", "disque"],
  stations: [
    ["Maison du nord", 0, "La porte donne sur le chemin de la crête.", 1],
    ["Ouverture", 2, "Un mètre de haut pour quatre-vingts centimètres de large.", 1],
    ["Bas des marches", 3, "Les vingt marches s’arrêtent sur la première galerie.", 1],
    ["Coude de pierre", 7, "Deux obliques du mur ont été traduites ici en décrochements droits."],
    [
      "Échelle et crête",
      -1,
      "La volée verticale occupe un seul point du plan. Ouvrir la coupe pour lire la hauteur.",
      1,
    ],
  ],
});
const angles = [Math.atan2(-139, -50), -0.98, -0.25, 0.62, 1.48, 2.38, 3.54];
const haut = angles.map((a, i) => (i ? cercle(...U, 148, a, 40) : debouche));
const anneau = Array.from({ length: 145 }, (_, i) => cercle(...U, 148, (i * PI) / 72, 40));
add("couronne", {
  name: "Les sept ponts d’Urbus",
  kind: "crown",
  origin: "crete",
  view: "couronne3",
  plan: "couronne",
  fit: [...U, 24.7],
  width: 1.65,
  sources: [33, 34, 35],
  dims: ["C045", "C046", "C047", "C048", "C049", "C050", "C051"],
  appui:
    "La crête, sept ponts étroits et leur petite dalle centrale proviennent du livret du film. Ils se trouvent au-dessus de la place d’Urbus.",
  dessin:
    "Un pont part du débouché de l’échelle. Les autres sont inégalement répartis. Leur largeur est fixée à 1,65 m, la crête à 4 m. La sous-face du disque central est à +39 m.",
  spine: [debouche, [...U, 40]],
  annexes: [anneau, ...haut.slice(1).map((a) => [a, [...U, 40]])],
  pieces: [[...U, 10, 10, "disque"]],
  exits: ["crete", "disque", "portail"],
  stations: [
    ["Tête d’échelle", 0, "Le cheminement de la maison se termine exactement ici.", 1],
    ["Bande sommitale", haut[1], "Une bande de roche large de moins de cinq mètres entoure la ville.", 1],
    [
      "Pont du levant",
      haut[2],
      "Le septième du cercle n’impose aucune direction au texte. Nous ouvrons la vue sur la place est.",
    ],
    ["Pont du sud", haut[4], "Un léger décalage évite de recouvrir l’axe du portail."],
    ["Pont de l’ouest", haut[6], "Le dernier retour porte au-delà de l’ouverture de la savane."],
    [
      "Dalle haute",
      -1,
      "Le petit disque central est suspendu au-dessus de l’arche. Sept passages y convergent.",
      1,
    ],
  ],
});
add("nef", {
  name: "La pièce au-dessus de la place",
  kind: "ruin",
  origin: "eglise",
  view: "urbus2",
  plan: "portail",
  fit: [-958, -3950, 166],
  width: 1.66,
  sources: [6, 13],
  dims: ["C036"],
  appui: "Un escalier intérieur mène à une petite pièce d’où le portail est visible en contrebas.",
  dessin:
    "La première volée suit le mur sud. Le palier oriental donne sur la volée de retour. La fenêtre haute regarde l’arche à l’ouest.",
  spine: [
    [-970, -3950, 3],
    [-963, -3950, 3],
    [-963, -3945, 3],
    [-951, -3945, 7],
    [-951, -3954, 7],
    [-962, -3954, 11],
    [-962, -3950, 11],
    [-966, -3950, 11],
  ],
  pieces: [
    [-966, -3950, 7, 5, "salle"],
    [-951, -3949.5, 4, 12, "salle"],
  ],
  stairs: [
    [2, 3, 23],
    [4, 5, 23],
  ],
  exits: ["eglise", "portail"],
  stations: [
    ["Entrée", 0, "Depuis le pavage de la place."],
    ["Départ de la montée", 2, "L’escalier intérieur dessert la pièce haute.", 1],
    ["Retour", 4, "Le second escalier revient au-dessus du vestibule."],
    ["Petite fenêtre", -1, "Le regard retrouve l’arche de cinq mètres de large en contrebas.", 1],
  ],
});
add("chambre", {
  name: "La fenêtre de Taran",
  kind: "ruin",
  origin: "fenetre",
  view: "taran2",
  plan: "fenetre",
  fit: [172, 3953, 193],
  width: 1.35,
  sources: [3, 4],
  dims: ["C031"],
  appui:
    "Une pièce libre avec table ronde et chaises permet de regarder le tapis du nord-ouest depuis le côté sud-ouest de la place.",
  dessin:
    "Vue du niveau haut. Le regard retenu est au bord nord du plancher. Sa hauteur résulte du gabarit proposé pour les maisons.",
  spine: [
    [167, 3958, 9.4],
    [169, 3958, 9.4],
    [169, 3955.5, 9.4],
    [171, 3953, 11],
  ],
  pieces: [[171, 3956, 9, 7, "chambre"]],
  exits: ["fenetre", "tapis", "place-t"],
  stations: [
    ["Seuil", 0, "L’entrée se fait ici à l’angle du mur."],
    ["Table", [172.5, 3956.6, 9.4], "Table ronde avec l’assise tournée vers la fenêtre.", 1],
    [
      "Fenêtre",
      -1,
      "La ligne de vue se poursuit jusqu’au tapis de la place. Voir la planche pour la projection oblique.",
      1,
    ],
  ],
});
// Les indices de départ et d’arrivée sont des adresses de travées et non des
// coordonnées sur le disque. Chaque montée et chaque descente partage un axe.
const paliers = [
  [-3, -4],
  [4, 2],
  [-2, 5],
  [0, -5],
  [5, -1],
  [-4, 3],
  [2, -4],
  [-5, 0],
  [3, 4],
  [-2, -4],
  [5, 2],
  [-4, -2],
  [2, 5],
  [4, -3],
  [-3, 4],
  [1, -5],
  [-5, 2],
  [4, 3],
  [-1, 5],
  [-3, -5],
];
for (let level = 1; level < 20; level++) {
  const h = precise((level - 1) * 4.6);
  // Premier vestibule sur la diagonale 3:4, puis passages à 18 m d’entraxe.
  const { spine, pieces, annexes, milieu } = tracer({
    level,
    h,
    center,
    C: 18,
    start: paliers[level - 1],
    end: paliers[level],
    seed: 81219 + 5732 * level,
  });
  if (level === 1) spine.unshift([...hall, 0]);
  add(steps(level), {
    name: "Tour · niveau " + level,
    kind: "tower",
    origin: "tour",
    view: "tour0",
    plan: "tour",
    fit: [...center, 31],
    level,
    height: 4.6,
    h,
    prev: level === 1 ? "" : steps(level - 1),
    next: steps(level + 1),
    sources: [12, 22],
    dims: ["C263", "C264", "C265"],
    appui:
      "La tour rejoint la dalle supérieure et abrite vingt niveaux. La lecture retenue donne environ 250 m de diamètre.",
    dessin:
      "Au niveau " +
      level +
      ", le plan réserve " +
      pieces.length +
      " salles et des galeries de traverse. Les voies de circulation et les hauteurs sont proposées. Le plan du dessus reprend le même axe de montée.",
    width: 4.15 + (level % 3) * 0.55,
    spine,
    annexes,
    pieces,
    exits: ["seuil-tour", "tour"],
    stations: [
      [
        level === 1 ? "Entrée nord-ouest" : "Palier d’arrivée",
        0,
        level === 1
          ? "Le parvis de la route rejoint ce point du fût."
          : "La descente partage la position de la montée du plan inférieur.",
      ],
      ["Chambre de repos", milieu, "Un renfoncement donne un point de lecture à mi-parcours."],
      ["Montée vers " + (level + 1), -1, "L’escalier franchit 4,6 mètres au centre de la rotonde."],
    ],
  });
}
const z = 87.4;
const final = [
  [1266, 4180, z],
  [1266, 4198, z],
  [1280.4, 4217.2, z],
  [...center, z],
  [1320, 4204, z],
];
// 72 seuils de 17,5 cm donnent 12,60 m. La galerie avance d’un tour, ramené
// exactement au même aplomb, sur l’axe à 116 m de la tour.
for (let j = 0; j <= 288; j++)
  final.push(cercle(...center, 116, -PI / 2 + (j * PI) / 144, precise(z + (j * 12.6) / 288)));
add(steps(20), {
  name: "Arène et galerie des racines",
  kind: "hall",
  origin: "tour",
  view: "tour2",
  plan: "sommet",
  fit: [...center, 30.5],
  level: 20,
  h: z,
  height: 12.6,
  prev: steps(19),
  next: "",
  sources: [12, 22, 27],
  dims: ["C263", "C264", "C265", "C266", "C267"],
  appui:
    "L’arène dépasse cent mètres de diamètre. La montée suit la paroi sur un tour avant de rencontrer les troncs en relief de la porte. Les vasques viennent du manga.",
  dessin:
    "L’arène mesure 132 m. Le pourtour de 250 m de diamètre fait 785 m. L’axe de marche, à 116 m de rayon, fait 729 m. Le premier et le dernier point de la vis se superposent en plan, séparés de 12,6 m en hauteur. Les paliers bas sont des inventions.",
  width: 6.4,
  spine: final,
  annexes: [
    [
      [1266, 4198],
      [1247, 4217],
      [1230, 4245],
      [1230, 4288],
    ],
    [
      [1230, 4288],
      [1260, 4334],
      [1301, 4358],
      [1345, 4358],
      [1400, 4318],
    ],
    [
      [1400, 4318],
      [1410, 4270],
      [1400, 4220],
      [1379, 4202],
    ],
  ],
  pieces: [
    [1266, 4180, 13, 13, "down"],
    [...center, 132, 132, "rot"],
    [1230, 4288, 15, 12, "halle"],
    [1345, 4358, 15, 12, "repos"],
    [1400, 4318, 13, 14, "rot"],
    [1379, 4202, 17, 13, "halle"],
  ],
  exits: ["tour", "vantaux", "arene", "spirale", "racines"],
  stations: [
    ["Palier du niveau 19", 0, "L’arrivée se fait dans le quart nord-ouest."],
    ["Vantaux", 2, "Des vasques lumineuses encadrent la porte aux bandes horizontales dans le manga.", 1],
    ["Arène", 3, "Le grand espace circulaire laisse voir le cercle des piliers.", 1],
    ["Départ de la montée", 4, "Derrière la salle, un passage rejoint le mur extérieur."],
    ["Premier quart", 77, "Les marches longent la paroi. Après un quart de tour, on regarde vers le sud."],
    ["La demi-spirale", 149, "Le plancher a gagné 6,30 m. L’arène est maintenant au nord."],
    ["Vers la lumière", 221, "La galerie revient le long du mur ouest."],
    [
      "Porte aux racines",
      -1,
      "Le seuil sculpté d’arbres noueux rejoint la sous-face du troisième plateau.",
      1,
    ],
  ],
});
function write() {
  fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(
    path.join(out, "interieurs.json"),
    JSON.stringify(
      {
        repere:
          "Mètres du dessin. X vers l’est, Y vers le sud, Z vers le haut. Les coordonnées sont proposées. La marche est mesurée en projection horizontale.",
        interiors,
      },
      null,
      1,
    ) + "\n",
  );
  console.log(
    Object.keys(interiors).length,
    "coupes dont",
    Object.values(interiors).filter((q) => q.level).length,
    "niveaux dans la tour",
  );
}
if (require.main === module) write();
module.exports = { interiors };
