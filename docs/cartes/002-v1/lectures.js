// Concordance de l'iconographie, des étapes et des lectures du deuxième plateau.
window.contenuAtlas = function (A) {
  "use strict";
  const images = {};
  // Cases haut gauche, haut droite, bas gauche et bas droite. La palette du
  // premier plateau n’est employée que par analogie, jamais comme vue du second.
  function feuille(sheet, rows) {
    rows.forEach(([titre, site, nuance, texte, ...ids], i) => {
      const teinte = A.teintes[nuance - 1];
      const status = ids.length ? "Étude d’après les sources" : "Paysage proposé";
      images[sheet + i] = [
        titre,
        site,
        status + " · " + teinte.lieu.toLowerCase() + " en référence de couleur",
        nuance,
        texte,
        ...ids,
      ];
    });
  }
  feuille("seuil", [
    [
      "Le pays des tables",
      "plateau",
      3,
      "Le ciel s’ouvre sur des gradins d’herbe et de longues parois ocre. L’angle de vue est choisi depuis la hauteur d’arrivée.",
      2,
      5,
      28,
    ],
    [
      "À mi-falaise",
      "seuil",
      5,
      "Le battant termine la montée depuis l’étage inférieur. Le relief de la porte s’appuie aussi sur un rappel ultérieur.",
      5,
      23,
    ],
    [
      "La descente",
      "marches",
      5,
      "Le dessin montre le retour d’une volée. La coupe détaille le décompte adopté et les paliers.",
      5,
    ],
    [
      "La porte dans la pierre",
      "champ",
      3,
      "La route se rapproche de la paroi d’Urbus. Seules les prairies et la ville creusée dans la roche guident la composition.",
      5,
      6,
      30,
    ],
  ]);
  feuille("urbus", [
    [
      "Urbus à ciel ouvert",
      "urbus",
      1,
      "L’intérieur de la mesa vu au-dessus du rebord. Les ponts se lisent séparément sur le plan haut.",
      6,
      24,
      31,
    ],
    [
      "L’arche au bout des marches",
      "portail",
      6,
      "À l’arrivée depuis le sud, le grand degré découvre la place. Le portail reste ouvert entre ses pierres.",
      6,
      13,
      18,
    ],
    [
      "Vue de la fenêtre haute",
      "eglise",
      5,
      "La chambre de l’édifice oriental regarde l’arche. La lumière rasante et les boiseries sont proposées.",
      13,
    ],
    [
      "Auvents du marché",
      "marche",
      2,
      "Des étoffes tendues suggèrent le marché démontable. Teintes et marchandises sont des propositions.",
      25,
      31,
    ],
  ]);
  feuille("couronne", [
    [
      "Ligne des faîtages",
      "toits",
      1,
      "Le mouvement évoqué d’un toit à l’autre donne le rythme des maisons occidentales.",
      14,
    ],
    [
      "Le tournant des enseignes",
      "ruelle",
      2,
      "La lumière glisse dans un coude étroit. Cette étude réunit la bifurcation du roman culinaire et la lumière des enseignes.",
      9,
      26,
    ],
    [
      "Derrière le mur mobile",
      "maison-haute",
      6,
      "L’embrasure basse et l’échelle sont rapprochées pour rendre lisible la traversée. Leur distance se lit sur la coupe.",
      34,
    ],
    [
      "Un pont au-dessus des toits",
      "crete",
      4,
      "Sur la crête d’Urbus, la ville est loin sous les pieds. La coupe haute restitue séparément les sept rayons du livret.",
      33,
      35,
    ],
  ]);
  feuille("marome", [
    [
      "Les premières maisons de Marome",
      "marome",
      3,
      "Le bourg est posé à l’extrémité des pâtures. Sa taille, ses toitures et le grès rouge sont des choix de dessin.",
      10,
    ],
    [
      "Échoppe de la rue basse",
      "echoppe",
      2,
      "Une petite sélection d’outils illustre les commerces peu nombreux. L’étal et son contenu sont inventés.",
      10,
    ],
    [
      "Le feu de l’atelier",
      "forge",
      2,
      "Le travail du métal fournit le motif. Les braises et l’agencement de l’atelier sont proposés.",
      10,
    ],
    [
      "Veine de minerai",
      "filon",
      4,
      "La roche veinée affleure dans le vallon proche. Sa couleur et les soutènements ne déterminent aucun minerai particulier.",
      10,
    ],
  ]);
  feuille("ouest", [
    [
      "La savane haute",
      "savane",
      3,
      "Les roches ponctuent les herbes qui commencent au-delà de la porte occidentale.",
      7,
      24,
    ],
    [
      "Entre les deux masses",
      "vallon",
      3,
      "Deux petites montagnes de roche resserrent le chemin. Les strates et la palette prolongent les hautes terres.",
      7,
      15,
    ],
    [
      "Du haut du replat",
      "replat",
      3,
      "Cinq mètres séparent ici la lèvre du chemin. La coupe précise le sens de la cote.",
      15,
      16,
    ],
    [
      "Quand l’herbe s’efface",
      "aride",
      4,
      "La terre s’assèche vers l’ouest. Les aiguilles et la petite citerne donnent un premier plan inventé.",
      7,
    ],
  ]);
  feuille("jardin", [
    [
      "Vers la mesa du bord",
      "rampe",
      5,
      "L’approche en balcon et ses marches rocheuses sont dessinées pour rejoindre la grotte.",
    ],
    [
      "Le courant de la grotte",
      "grotte",
      7,
      "L’eau descend entre des parois sombres. Le profil de la galerie et les dédoublements du courant sont proposés.",
      8,
    ],
    [
      "L’arbre de la clairière",
      "jardin",
      3,
      "Un seul arbre, la source et un abri se détachent sur la paroi qui ferme le jardin.",
      8,
    ],
    [
      "Au pied du bloc",
      "rocher",
      3,
      "Le grand bloc près de la cabane donne l’échelle de l’enclos. Le potager prolonge le dessin de la maison.",
      17,
    ],
  ]);
  feuille("passage", [
    [
      "D’une rive à l’autre",
      "pont",
      3,
      "Le pont fait partie de la roche. La forme de la voûte est un parti de coupe.",
      11,
      19,
    ],
    [
      "L’anneau d’arbustes",
      "creux",
      3,
      "Une petite dépression suit la traversée du ravin. Les arbres bas forment une lisière discontinue.",
      11,
    ],
    [
      "Au bout de l’ovale",
      "cuvette",
      3,
      "La grande cuvette herbeuse se resserre en un défilé. Son axe est dirigé vers le sud sur le plan.",
      20,
    ],
    [
      "La lumière entre les parois",
      "defile",
      5,
      "Les courbes successives dissimulent la sortie. Un trait de soleil découpe les grandes faces presque verticales.",
      20,
      21,
    ],
  ]);
  feuille("foret", [
    [
      "Le rideau de lianes",
      "lianes",
      7,
      "Le passage alterne entre paroi et frondaisons jusqu’au sol humide du sud.",
      21,
    ],
    [
      "L’ombre du sud",
      "foret",
      7,
      "L’enchevêtrement des racines et les feuillages de premier plan traduisent la densité du bois.",
      21,
    ],
    [
      "Cornes dans la brume",
      "lisiere",
      7,
      "La paire de cornes est le repère du regard vers le labyrinthe. La brume de l’étude ne mesure aucune distance.",
      21,
      22,
    ],
    [
      "Des dalles jusqu’à Taran",
      "dalles",
      7,
      "La chaussée sort du couvert. La grande porte sombre reprend en plus petit le principe de la mesa évidée.",
      1,
      21,
    ],
  ]);
  feuille("taran", [
    [
      "La place dans la mesa",
      "taran",
      1,
      "La place orientale est bordée de hauts bâtiments. Les toits bleus distinguent le quartier dans la lumière de la forêt.",
      1,
    ],
    [
      "L’eau près de la taverne",
      "taverne",
      2,
      "La source fournit le point de départ du retour à la place. Le chenal est proposé.",
      1,
    ],
    [
      "Dans la chambre vide",
      "fenetre",
      2,
      "Table, chaises et fenêtre cadrent la vue plongeante. La visée vers le tapis se mesure sur la planche.",
      3,
    ],
    [
      "Le tapis sous les lampes",
      "tapis",
      2,
      "Le petit atelier peut être retiré du pavage. Le métal prend la lumière des réverbères.",
      4,
    ],
  ]);
  feuille("tour", [
    [
      "Le fût et la dalle",
      "tour",
      5,
      "Deux pointes courbes sortent du haut de la façade. Le cylindre rencontre le plafond du plateau.",
      12,
      22,
    ],
    [
      "Les deux vasques",
      "vantaux",
      6,
      "Le dessin des deux battants et de l’arcade s’appuie sur la page du manga japonais.",
      27,
    ],
    [
      "Le cercle de l’arène",
      "arene",
      6,
      "La salle dépasse cent mètres de diamètre. Le calepinage, les nervures et les couleurs froides sont proposés.",
      22,
    ],
    [
      "Au bout de la vis",
      "racines",
      6,
      "La montée reste à l’intérieur du fût. Les troncs anciens s’entrelacent sur la porte du troisième plateau.",
      22,
    ],
  ]);
  feuille("levant", [
    [
      "La spirale dans le grès",
      "fossiles",
      3,
      "Le fossile donne un nom et une échelle à la terrasse imaginaire du nord-est.",
    ],
    [
      "Les arbres des deux terrasses",
      "verger",
      3,
      "Les murets divisent les rangs de fruitiers. Le pressoir occupe le point de rencontre des pistes.",
    ],
    [
      "Trois vasques suspendues",
      "sources",
      3,
      "Les lèvres de roche blanche et les filets d’eau appartiennent au paysage libre de l’est.",
    ],
    [
      "La mare des racines",
      "mare",
      7,
      "Un platelage courbe suit la frange des arbres, à hauteur des racines qui percent l’eau.",
    ],
  ]);
  feuille("confins", [
    [
      "La voûte du couchant",
      "arc",
      4,
      "La dalle de grès s’ouvre sur la lumière du bord. Le rapprochement des nuages est une licence de peinture.",
    ],
    [
      "Le lit sans eau",
      "oued",
      4,
      "Le sable recouvre les restes d’une conduite. La succession des arches est une invention.",
    ],
    [
      "Au col des clochettes",
      "col",
      4,
      "Le toit de cuivre sert de repère aux chemins de l’ouest. La vue s’ouvre vers la vallée.",
    ],
    [
      "La rosace sous les arbres",
      "rotonde",
      7,
      "Deux colonnes rompues flanquent le motif de pierre dans une clairière de l’ultime approche.",
    ],
  ]);
  const titres = {
    1: "Taran · la mesa",
    2: "Scherzo · les prairies",
    3: "La fenêtre",
    4: "Le tapis",
    5: "Aria · arrivée",
    6: "Interlude · Urbus",
    7: "L’ouest",
    8: "La grotte et le jardin",
    9: "Urbus le soir",
    10: "Marome",
    11: "Le pont",
    12: "La tour",
    13: "L’arche",
    14: "Les toits",
    15: "Le replat",
    16: "La descente",
    17: "Le rocher",
    18: "La halte",
    19: "Le ravin",
    20: "L’ovale",
    21: "Vers Taran",
    22: "Le labyrinthe",
    23: "Le battant",
    24: "Gourmet Seekers",
    25: "Les étals",
    26: "La rue coudée",
    27: "Manga · la porte",
    28: "Aria · panorama",
    29: "Correctif officiel",
    30: "Livret · l’approche",
    31: "Les quartiers",
    32: "La porte nord",
    33: "Les ponts",
    34: "La galerie",
    35: "La crête",
    49: "Index Atwiki",
    50: "Croquis Atwiki",
    52: "Living in Aincrad",
  };
  // Réemployer le chemin exact jusqu’au nœud de bifurcation, y compris les
  // portions en Bézier. Aucune droite entre deux épingles ne sert de raccourci.
  const lookup = Object.fromEntries(A.pistes.map((q) => [q.id, q]));
  function partager(ref, n, fin, id, name, sequence) {
    if (lookup[id]) return;
    const c = lookup[ref],
      pivot = c.points[n].join(" "),
      borne = "L" + pivot,
      k = c.d.indexOf(borne);
    if (k < 0) throw Error("Nœud absent " + id);
    const points = fin ? c.points.slice(n) : c.points.slice(0, n + 1);
    const d = fin ? "M" + c.d.slice(k + 1) : c.d.slice(0, k + borne.length);
    const ajout = { id, name, d, points, width: c.width, kind: c.kind, way: sequence.split(" ") };
    lookup[id] = ajout;
    A.pistes.push(ajout);
  }
  partager(
    "marome",
    5,
    true,
    "provisions",
    "Depuis la bifurcation du levant",
    "jonction chemin-marome marome",
  );
  partager("marome", 3, false, "fermes", "Jusqu’à la patte d’oie", "carrefour pature-ne");
  partager("nord", 2, false, "ruelles", "Le départ de la venelle", "portail venelles");
  partager("ouest", 2, false, "ouest-ville", "La rue des toits", "portail toits");
  partager("liaison", 4, true, "sortie-ravin", "La fin du pâturage", "remontee fourche");
  const routes = {
    all: {
      name: "Les chemins du plateau",
      lines: [],
      steps: [],
      color: "#ffdc9a",
      title: "Des tables au labyrinthe",
      text: "De la falaise à la tour, une traversée relie les bourgs et les pâturages. Les traits pleins suivent des trajets interprétés. Les pointillés indiquent les raccords libres et les passages couverts.",
    },
  };
  function trajet(key, name, title, color, lines, steps, fit, text, inner) {
    const r = { name, title, color, lines: lines.split(" "), steps: steps.split(" "), fit, text, inner };
    r.coupes = r.lines.filter((k) => lookup[k].link);
    if (r.lines.includes("pont")) {
      const centre = Math.hypot(40, 40);
      r.ouvrage = { ligne: "pont", de: centre - 21.5, a: centre + 21.5, z: 6, appuis: 10 };
    }
    routes[key] = r;
  }
  const depart = "lacets prairie entree",
    depuis = "sud croix",
    faille = "ravin pont creux liaison",
    sud = "bassin defile paves taran",
    bois = "t-est corne",
    jardin = "oued balcon mont eau jardin";
  trajet(
    "traversee",
    "Du seuil à la tour",
    "La grande traversée",
    "#ffe097",
    [depart, depuis, faille, sud, bois].join(" "),
    "seuil marches pied champ urbus portail carrefour ravin pont creux fourche pature cuvette defile lianes foret lisiere taran place-t rotonde seuil-tour tour",
    [-410, -55, 1.04],
    "À Urbus, montez jusqu’à l’arche. Ressortez par la même rue et passez le ravin. Après la cuvette ovale et la forêt, la route pavée entre dans Taran et file à la tour. Le retour depuis l’arche est compris dans la longueur.",
  );
  trajet(
    "accueil",
    "L’arrivée",
    "Du seuil à l’arche",
    "#fff5b2",
    depart,
    "seuil marches pied champ porte-sud halte marche escalier portail urbus",
    [-553, -4058, 8.3],
    "Les quatre volées ouvrent sur le chemin du champ. La largeur de la mesa impose un détour jusqu’à la porte sud. La distance parcourue dépasse la distance à vol d’oiseau.",
  );
  trajet(
    "centre",
    "Les pâturages",
    "De l’arche au cœur de Taran",
    "#7bfbea",
    depuis + " " + faille + " " + sud,
    "portail carrefour prairies ravin pont creux fourche point-vue cuvette gorge defile foret lisiere dalles porte-t taverne taran place-t",
    [-960, -6, 1.13],
    "Au sud-ouest, le large pont de pierre donne accès à un premier creux. Une traverse de notre plan gagne ensuite la longue prairie de la cuvette, avant le passage sous les lianes.",
  );
  trajet(
    "est",
    "Par Marome",
    "Le détour des provisions",
    "#ffaba0",
    depuis + " marome relais",
    "portail porte-sud carrefour pature-ne jonction chemin-marome marome croisee pierre-ronde fourche",
    [37, -2650, 3.54],
    "Le bourg se trouve à trois kilomètres à vol d’oiseau. En quittant Marome, la liaison entre le village et la fourche des pâturages est une hypothèse du projet.",
  );
  trajet(
    "tour",
    "Approche finale",
    "De Taran aux grandes cornes",
    "#b9ff91",
    "taran " + bois,
    "porte-t taverne taran place-t sortie-t bois courbe rotonde seuil-tour tour",
    [727, 4050, 6.23],
    "Depuis la porte du bois, traversez la place, puis la forêt devant le labyrinthe. Le point d’arrivée rejoint la première coupe du fût.",
  );
  trajet(
    "ouest",
    "La route de l’ouest",
    "Du portail au jardin caché",
    "#ffe296",
    "ouest herbes vallon desert " + jardin,
    "portail porte-ouest herbes savane vallon replat aride aiguilles citerne puits oued falaises col rampe grotte courant issue source arbre cabane",
    [-2563, 189, 1.08],
    "Les terres nues succèdent à la savane. La piste de l’oued rejoint la hauteur du sud par le bord. Le passage par le courant souterrain est inclus dans la mesure.",
    "grotte",
  );
  trajet(
    "levant",
    "Le grand balcon",
    "De la fourche à la rotonde",
    "#deb7ff",
    "fermes falun vergers flanc brume bambou",
    "carrefour pature-ne borne fossiles ermitage clocher corniche pigeonnier verger flanc saillie spire gours cascade mare roseaux rotonde",
    [1660, 122, 1.09],
    "Ce circuit de l’atelier longe les terrains mal décrits du levant. Le fossile, les vergers, les gours et la mare ont été dessinés pour donner à chaque détour un paysage distinct.",
  );
  trajet(
    "pont",
    "Le pont naturel",
    "La traversée de la faille",
    "#acfaec",
    faille,
    "carrefour ravin pont rive creux tamaris fourche",
    [-1528, -2825, 4.95],
    "Le profil suit la surface de la roche au-dessus du ravin. Sélectionnez l’emprise du pont pour connaître aussi la hauteur du fond.",
  );
  trajet(
    "descente",
    "La rive haute",
    "Du carrefour à la fourche",
    "#ffb888",
    "ravin couloir sortie-ravin",
    "carrefour prairies ravin remontee fourche",
    [-1340, -2822, 5.1],
    "On laisse le pont à l’ouest puis on suit la rive jusqu’au secteur proposé de la remontée. La liaison de la rive à la fourche reste libre.",
  );
  trajet(
    "court",
    "Les deux creux",
    "De la cuvette aux arbustes à l’ovale",
    "#ff98ac",
    "liaison bassin",
    "creux tamaris fourche pature point-vue cuvette gorge",
    [-1438, -1100, 2.95],
    "La distance entre les deux creux est un choix de la carte. Le premier est proche du pont. Le second s’ouvre sur le défilé.",
  );
  trajet(
    "sortie",
    "Le défilé",
    "La traversée jusqu’aux pavés",
    "#7be4fe",
    "defile paves",
    "gorge etroit lacet lianes foret lisiere dalles voie porte-t",
    [-415, 2074, 2.5],
    "Le passage se plie entre les falaises. À l’extrémité sud, une trouée offre une vue vers les cornes avant le dernier kilomètre vers Taran.",
  );
  trajet(
    "ocres",
    "La piste ocre",
    "Une liaison latérale vers le col",
    "#f9ac67",
    "traverse ocre",
    "etroit passage selle ocres arc col",
    [-1870, 1890, 3.25],
    "La piste secondaire et l’arche naturelle sont des créations du projet. Le dessin d’Atwiki guide seulement le resserrement du paysage près du départ.",
  );
  trajet(
    "oued",
    "De la citerne au col",
    "Sur le bord des plateaux secs",
    "#fed886",
    "oued balcon",
    "citerne puits terrasses oued falaises col",
    [-3644, 325, 1.65],
    "Le coude de l’aqueduc marque le dernier lit sec avant les hauteurs du midi.",
  );
  trajet(
    "jardin",
    "Le passage du courant",
    "Des hauteurs à la cabane",
    "#96f7ca",
    "mont eau jardin",
    "col rampe grotte courant issue jardin source arbre cabane",
    [-2228, 3705, 4.93],
    "Le profil suit la montée en surface, la descente dans la roche puis le sentier de la source. La géométrie des galeries est proposée.",
    "grotte",
  );
  trajet(
    "hautes",
    "De la faille à la citerne",
    "Le raccourci du plateau sec",
    "#dbce87",
    "pont creux ouest-haut",
    "ravin pont rive creux corniches citerne",
    [-2700, -2500, 4.45],
    "Le prolongement à l’ouest du petit creux est une traverse inventée.",
  );
  trajet(
    "savane",
    "Savane et vallon",
    "La succession des terres de l’ouest",
    "#ffe696",
    "ouest herbes vallon desert",
    "portail toits porte-ouest herbes savane vallon replat aride aiguilles citerne",
    [-2305, -3190, 3.1],
    "Le replat se lit au-dessus du sentier sans entrer dans la distance de marche.",
  );
  trajet(
    "est-ville",
    "Depuis la porte est",
    "Rejoindre Marome sans traverser le marché",
    "#efb391",
    "eglise est dorsale provisions bazar",
    "portail eglise place-est porte-est boucles jonction marome echoppe forge",
    [48, -2884, 3.9],
    "Le livret renseigne une possibilité de quitter Urbus par l’est. La voie rejoint la route des provisions à la jonction de notre plan.",
  );
  trajet(
    "mine",
    "Du vallon aux vergers",
    "Le chemin du minerai",
    "#ffa992",
    "mine rouge",
    "marome croisee front filon carriere verger",
    [2210, -1711, 3.75],
    "Le petit vallon est proche du village dans le récit. Le prolongement par la carrière et le chemin rouge est libre.",
  );
  trajet(
    "quartiers",
    "Quartier nord",
    "De l’arche à la colonne",
    "#e5ff94",
    "nord",
    "portail venelles colonne porte-nord",
    [-1000, -4023, 53],
    "La dernière cour marque le début de la porte, au bord de la mesa.",
  );
  trajet(
    "sucre",
    "Rue des pâtissiers",
    "Une rue, deux coudes",
    "#ffa4a6",
    "ouest-ville sucre",
    "portail toits ruelle patissier",
    [-1036, -3973, 90],
    "On quitte l’axe est-ouest vers le nord, puis on tourne à droite et enfin à gauche. La carte place le commerce sur le côté ouest.",
  );
  trajet(
    "galerie",
    "Les sept ponts",
    "Du portail à la dalle haute",
    "#ffc990",
    "ruelles cour maison haut",
    "portail venelles maison-haute crete disque",
    [-1035, -4021, 54],
    "Après vingt marches et une galerie, l’échelle grimpe verticalement. Sa hauteur apparaît sur le profil sans allonger le parcours à plat. La coupe haute montre les sept ponts.",
    "galerie",
  );
  trajet(
    "taran",
    "Sous les lampes",
    "La rue de la place orientale",
    "#dafff8",
    "taran t-est",
    "porte-t taverne taran place-t tapis lanternes sortie-t",
    [205, 3886, 64],
    "La taverne et l’étal sont sur les côtés. Le chemin termine sa traversée vers l’est, entre deux lampes.",
  );
  const names = { o: "Œuvre officielle", x: "Extrapolation", f: "Apport de fans" };
  const note = (data) => {
    let f = data.niveau_de_verification;
    return f.includes("passage japonais consulté")
      ? "JP"
      : f.includes("traduit") || f.includes("traduct")
        ? "trad."
        : data.support === "Animé"
          ? "image"
          : "";
  };
  const sourceLabel = (n) => {
    const data = A.lectures[n - 1];
    const q = note(data);
    return (titres[n] || data.support) + (q && q !== "image" ? " · " + q : "");
  };
  function qualite(a) {
    if (a.genre !== "o") return names[a.genre];
    const k = a.preuves[0];
    const preuves = a.preuves.filter((n) => n < 49).map((n) => A.lectures[n - 1]);
    if (k >= 30 && k <= 35) return "Livret du film · traduction";
    if (k === 27) return "Manga · page japonaise";
    if (k === 28) return "Aria · image promotionnelle";
    const f = A.lectures[k - 1];
    if (preuves.some((v) => note(v) === "JP") && preuves.some((v) => note(v) === "trad."))
      return "Textes japonais et traductions";
    if (f.support === "Animé") return "Animé de 2012";
    const src =
      f.ensemble === "Série principale SAO"
        ? "SAO"
        : f.ensemble === "Récit annexe"
          ? "Récit annexe"
          : f.ensemble;
    return src + (note(f) === "JP" ? " · japonais" : note(f) === "trad." ? " · traduction" : "");
  }
  for (let r of Object.values(routes)) {
    let courbes = r.lines.map((id) => {
      const shape = document.createElementNS("http://www.w3.org/2000/svg", "path");
      shape.setAttribute("d", lookup[id].d);
      return shape;
    });
    r.long = courbes.reduce((a, b) => a + b.getTotalLength(), 0);
    r.courbes = courbes;
    r.profiles = r.lines.map((id) =>
      lookup[id].link ? A.interieurs[lookup[id].link].spine : lookup[id].profil || null,
    );
  }
  return { images, titres, routes, names, sourceLabel, qualite };
};
