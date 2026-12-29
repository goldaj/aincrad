# Architecture du premier plateau

L’état courant réunit dix bibliothèques et 17 203 poses. Les résultats des passages précédents servent de témoins. Voir la [vérification sur le relief adouci](#vérification-sur-le-relief-adouci) pour les portées, le [contrôle des arrivées](#contrôle-des-arrivées) pour les ouvrages et les [perspectives latérales](#perspectives-latérales) pour la dernière revue à pied.

Le lot couvre les **extérieurs** hors d’Horunka. Le village d’origine, les ponts et leurs tabliers, l’eau des rives, les falaises, le relief, les grottes et les plantations ont leurs propres responsables. Les portes des bâtiments, la lumière du portail et les feux du labyrinthe sont des repères visuels. Les salles, les étages intérieurs de la tour et la téléportation sortent du cadre de cette promenade.

[Carte V2](../cartes/001-v2/README.md) · [Données d’implantation](../cartes/001-v2/donnees/implantations.csv) · [Statut des lieux](../cartes/001-v2/donnees/reperes.csv) · [Registre des lectures](../cartes/001-v2/donnees/lectures.csv) · [Organisation de l’extension](README.md)

## Appuis et choix de représentation

La mise en volume s’appuie sur les relevés du dépôt, relus pour ce lot. Les mentions « japonais consulté » ci-dessous décrivent le niveau de consultation enregistré dans l’atlas. Cette modélisation n’ajoute aucune vérification des originaux. Les minutages sont les repères des fiches de l’animé de 2012. Le modèle est une création du projet. Les formes exactes, teintes, travées, ornements, implantations et adaptations aux pentes relèvent de la conception du jeu sauf indication contraire.

| Secteur | Indications reprises et limites | Réponse du modèle |
|---|---|---|
| Cité au sud | SAO 1 en japonais, relevés L001, L003 et L006 pour les remparts vus de l’ouest, la sortie nord-ouest, la grande place de pierre et le palais sombre. La part d’environ un cinquième reste une lecture des traductions à confirmer dans la phrase japonaise. L043 en traduction complète les trois sorties. | Un seul tracé, celui de la V2, en conservant la grande emprise de SAO 1. La longueur d’un kilomètre tirée d’un autre témoin n’est pas appliquée au périmètre. Trois voûtes traversantes ouvrent sur les boulevards. L’accès oriental comporte une tour sur trompe pour dégager le virage. |
| Place et palais | L016 et L021 en traduction pour la tour-horloge, son portail bleu et les parois métalliques du hall. Le dôme et les pointes suivent les détails compatibles des épisodes [1](../visuel/01.md) vers 02 min 10 s et [12](../visuel/12.md) vers 06 min 50 s. | L’horloge et ses quatre baies dominent les bancs et la couronne de portiques. Le métal bleuté du hall est transposé en façade. Les tambours latéraux et les mâts du palais appartiennent au projet. |
| Rues de la Cité | [Épisode 1](../visuel/01.md) de 02 min 31 s à 03 min 10 s pour les étals, [épisode 11](../visuel/11.md) entre 16 min 49 s et 17 min 15 s, puis vers 18 min 25 s et 20 min 30 s pour les galeries, les grandes ouvertures et la margelle. L’église de l’est 7 suit les rosaces et le pignon de [l’épisode 12](../visuel/12.md) à l’ouverture puis vers 01 min 07 s. | Marché extérieur, façades et enseignes, venelles, puits, deux grandes basiliques de dessin libre distinctes de l’église est 7, oratoire, parc et serre. Les deux toitures jointives de chaque basilique forment un seul volume. |
| Tolbana et la ferme | L033, L036 et L037 en japonais dans Progressive pour le bourg, le moulin, la fontaine, le banc et la ferme à l’est. L039 et L051 en traduction pour la chaux, le pont reliant les deux groupes de maisons, la grange et l’amphithéâtre. [Épisode 2](../visuel/02.md) vers 00 min 11 s, 02 min 17 s, 03 min 20 s et 05 min pour les couleurs et les gradins. | Trois fûts blancs à ailes mobiles avec cloche au moulin central, deux vasques aux huit ajutages, tables rouges, portique nord et hémicycle en pierre. Cinq allées divisent neuf rangs. La cour de ferme conserve son accès bas. |
| Medai et Rēzeru | L034 en japonais atteste la boutique d’objets de Medai. Pour Rēzeru, L099 et L100 sont des témoins de traduction du livret. L’emplacement précis reste une hypothèse. | Enseigne au débouché du chemin de Medai. À Rēzeru, maisons de pierre et portail de bois autour d’une rue tournée vers le rebord. Le garde-corps du sud de la Cité s’interrompt bien avant ce parvis qui reste ouvert. |
| Tour du labyrinthe | L033 en japonais donne 300 m de diamètre et 100 m de haut. [Épisode 2](../visuel/02.md) vers 00 min 11 s et 10 min 53 s à 11 min 03 s pour le fût clair, le seuil brun et ses feux. La porte intérieure d’un niveau supérieur n’est pas reportée au sol. | Centre V2 en (−83, −4 283), rayon 150 m sur 72 pans. Seuil au sud, en retrait du terme du chemin. Les panneaux montent à 100 m, avec une moulure jusqu’à 99,99 m pour la jonction à la dalle. |
| Confins | Les repères `port` et `cabane` de la V2 créditent respectivement gingadude15 sur World Anvil et Project Aincrad, site VierEspada de RUSK et 96_mu. Les variantes et les limites restent dans le registre. | Deux hangars et une cabane sur la terre ferme. Le belvédère, le cadran et l’aqueduc interrompu sont des inventions du projet. Le canal reste au même niveau entre les piles de Dalhari. |

## État intermédiaire du 27 décembre 2026

Le témoin est Horunka 0.2.0, révision `54bb901`. Première passe sur le terrain de l’extension avec Godot 4.8, profil Équilibré, horizon de 750 m, plein détail du profil, champ de 68°, puis revue de l’assemblage par la direction. La comparaison porte sur la promenade à 1,67 m et la lecture des bâtiments en hauteur. Les poses de contrôle hors écran sont définies dans [l’essai de lot](../../outils/plateau/bati_essai.gd). Les images et les journaux de diagnostic restent locaux.

| Contrôle | Constat de la passe intermédiaire |
|---|---|
| Production | Cinq banques, 226 maillages avec leurs relais et 16 793 poses sur 1 696 secteurs. Les 17 226 appuis simples sont complétés par la forme des gradins et cinq pentes convexes. Les matrices et l’index ont été reproduits à l’octet. |
| Plan et géométrie | Les premiers essais en plan ont révélé 17 conflits, notamment à la porte orientale. Un contrôle des triangles a ensuite révélé que le dessous de la tour oblique descendait trop bas. Deux anneaux horizontaux décalés remplacent la section inclinée. Après correction des ponts, 86 axes ont été relus sur 235 136 points au pas maximal de 25 cm pour les appuis et 118 455 au pas de 50 cm pour la projection des triangles aux trois niveaux. |
| Déplacements | Le banc de lot hors écran utilise le marcheur réel et sa fréquence de physique de 90 Hz. Pour les trois portes de la Cité, le portique nord, le portail de bois et le seuil du labyrinthe, les allers-retours ne relèvent aucun choc ni pas hors sol. Les premières marches de pierre provoquaient de brefs décollages. Les cinq surfaces convexes ajustées aux nez de marche ont supprimé les décollages et les chocs sur les cinq montées et descentes contrôlées. |
| Portées et vol | Au retour sur Horunka, même nombre de secteurs, d’appuis et de banques qu’au départ. Les appuis protégés à Tolbana restent les mêmes pendant le vol vers la Cité. À 120 m de visibilité et plein détail jusqu’à l’horizon, tous les secteurs visibles du test sont au niveau le plus fin. |
| Examen du rendu | Deux séries sur copie isolée en Vulkan Forward+ à 1 280 × 720, 24 puis 30 vues. Correction d’un chevron suspendu, d’une rosace coupée, du seuil bleu masqué et du changement de couverture dans le lointain. Ajout du pavement de l’orchestre et des ouvertures sur les profils lointains. La seconde série montre encore le tambour occultant le seuil du palais. La pose du tambour a été reculée. |
| Revue de direction | La porte nord-ouest est retenue. Au pont de Tolbana, le manque de sol travaillé, les maisons trop semblables et la pauvreté des rives sont à reprendre. Il faut aussi singulariser la ferme et Medai, reprendre les arcades lointaines et enrichir le palais. La validation finale de l’ensemble demeure distincte. |

L’essai du dernier pont du boulevard a signalé un chevauchement avec la parcelle E17641. Une recherche de proximité sur les **deux trottoirs de chaque pont**, prolongés de 5 m aux sorties, conduit à décaler sept parcelles extrapolées en conservant leur angle et leurs dimensions. Les écarts ne modifient pas la V2. Les valeurs sont inscrites dans `QUAIS` de [bati_plan.py](../../outils/plateau/bati_plan.py). La marge la plus courte de la série étendue est alors de 1,73 m jusqu’à un obstacle du bâti. Cette mesure ne comprend ni les garde-corps des tabliers ni les arbres. Les sondes du jeu assemblé apportent un contrôle complémentaire.

Les preuves portent sur les trajets identifiés et les vues du banc. Les 16 000 parcelles de la Cité n’ont pas été visitées individuellement. Les validations de l’utilisateur, des casques physiques, de l’Ultra et de Max sur les matériels retenus sont ouvertes.

## Reprise après la première revue

Les 40 parcelles des deux rives de Tolbana et de Medai gardent le centre, les dimensions de référence et l’orientation des parcelles de la V2. Dans [le plan de pose](../../outils/plateau/bati_plan.py), `JARDINS` distribue les façades une à une. La valeur absolue désigne le numéro du patron à partir de 1. Le signe négatif tourne le seuil de 180° vers sa cour. Onze profils sont disponibles à Tolbana et sept à Medai. La vue depuis le pont montre désormais le retour de la tourelle au sud et le perron à l’ouest de la maison nord, sous une couverture de tuiles. Les neuf rangs de gradins et les appuis du pont restent indépendants des maisons.

La montée sur le palier oriental franchit 18 marches et environ 3,57 m de dénivelé. La forme de marche utilise le même principe de pente continue que les allées des gradins. Le point de départ de l’essai est (263,71 m, −3 091,44 m) en coordonnées du plan. En jeu assemblé sur copie de travail, la montée et la descente n’ont relevé ni choc ni perte de contact. L’écart vertical maximal par pas physique atteint environ 1,7 cm à la montée et 2,6 cm à la descente.

La [fabrication des bourgs](../../outils/plateau/bati_bourgs.py) conserve le patron de la maison lors des changements de détail. Les jardinières, treuils, loggias, lucarnes, auvents et fenêtres composent les façades. Les [cours et murets](../../outils/plateau/bati_cours.py) intègrent le dallage, les soutènements indépendants du tablier, les lanternes et les clôtures. Le modèle de Medai garde la boutique, avec une enseigne en forme de flacon et deux vitrines. À la ferme, les croupes de la maison, le grenier à poulie et les stalles de l’écurie donnent des silhouettes distinctes. Les accessoires relèvent de l’extrapolation, comme la spécialité des ateliers et la répartition des couleurs.

La galerie de la Cité suit des secteurs angulaires. La largeur varie entre la file intérieure et la file extérieure. Les travées terminales reçoivent leurs propres colonnes et un pignon. Tous les relais gardent la géométrie des arcs. Le palais présente des tambours à lancettes et des coupoles nervurées. L’horloge garde quatre cadrans et quatre seuils, avec des draperies et une charpente sous sa flèche.

Le [dessin des places de la Cité](../../outils/plateau/bati_ville.py) associe douze pointes longues et douze courtes au pied de la tour-horloge. Les corbeilles de pierre et les deux formats de fanaux suivent les intervalles disponibles entre les rues, les bancs et les plantations. Les étals de fruits, de pain, d’étoffes et de vaisselle ont des auvents et un mobilier propres. Les couleurs des trois portes aident à se repérer, y compris au niveau de détail le plus lointain. Au [pied du labyrinthe](../../outils/plateau/bati_places.py), quatre assises de pierre à joints décalés et quelques médaillons interrompent le rythme des nervures. Ces motifs et la répartition des métiers sont des choix du projet.

## Contrôle du lot remis à la direction

Le relevé après la reprise utilise le même profil Équilibré à 750 m. La série intermédiaire de 26 vues, puis les 46 vues du dernier essai en 1 280 × 720, reprennent notamment le pont dans les deux sens, le perron, la place de l’horloge, le palais, la ferme et Medai. La dernière série inclut quatre distances d’approche pour chacune des trois portes et trois angles du socle du labyrinthe. Les feuillages de jardinières gardent leur point d’attache. Le masque d’herbes de l’équipe végétation tient compte des nouvelles cours et des dalles.

| Vérification locale | Résultat |
|---|---|
| Registre | 17 155 poses sur 1 699 secteurs. Le contrôle relit chaque transformation aux trois niveaux. Les 17 668 appuis simples sont complétés par la forme des gradins et six pentes convexes. Le fichier de 4 032 644 octets et son index sont reproductibles à l’octet. |
| Bibliothèques | Sept GLB et sept sources Blender. Le contrôle du Toolkit retrouve 335 maillages et 1 522 398 triangles avant instanciation, tous les niveaux réunis. Les GLB totalisent 146 949 040 octets. |
| Parvis du palais | Les joints laissaient apparaître le sol vert sur les vues 26 et 55. Un lit de mortier sous le pavement suit la pente du terrain. Les cinq reprises des vues 06, 26, 33, 53 et 55 confirment la continuité du seuil et de ses abords. |
| Circulation | 89 axes dont les sorties des ponts. Sur 235 904 échantillons, la plus petite distance entre axe et appui vaut 1,465 m, devant la boutique de Medai. La projection des triangles sur 118 848 points aux trois niveaux ne trouve aucune saillie dans le gabarit vérifié, rayon 75 cm de 11,5 cm à 2,21 m du sol. |
| Marche | Traversée dans les deux sens des trois portes, du portique de Tolbana, du portail de Rēzeru et de l’approche du seuil du labyrinthe. Montée et descente de chacune des cinq allées des gradins et du perron oriental. Aucun choc ni perte de contact relevés. |
| Portes | À 376, 215, 147 et 43 m du centre, puis dans le sens inverse, un seul modèle de la porte concernée est actif. Les relais se succèdent dans l’ordre silhouette, quartier, proximité, proximité, puis l’inverse. À 376 m, le nombre de poses retrouve sa valeur initiale, 500 à l’ouest, 509 au nord et 416 à l’est. |
| Première arrivée | Sur sept poses sans secteur actif au départ, six secteurs de la Cité conservaient à tort la variante de quartier jusqu’à 22 m au-delà du seuil prévu. La marge de 22 m est maintenant réservée aux secteurs déjà présents. Le rejeu retrouve, pour les sept poses, les mêmes secteurs et les mêmes modèles en chargement progressif et immédiat. |
| Vol et restitution | Au-dessus de la Cité, les sept secteurs de collision du marcheur resté à Tolbana sont conservés. Une fois revenu à Horunka, ce module a rendu toutes ses banques et tous ses appuis. Les trois moulins et les seize jets sont présents sur la pose de Tolbana. |

### Coût du détail et répartition des bibliothèques

Le test vise à éviter de charger les maisons de la Cité pour un banc de Tolbana, le palais pour un fanal ou la boutique de Medai pour la tour. La bibliothèque `commun` rassemble désormais les bancs, puits et deux familles de fanaux. La bibliothèque `tour` réunit le labyrinthe et son seuil. Les cinq autres concernent les maisons de la Cité, les monuments, les remparts, la vallée et les confins. Le partage conserve les mêmes poses. L’approche d’une porte doit garder sa voûte franchissable à chaque changement de détail.

| Pose | GLB requis, passe à cinq bibliothèques (Mio) | GLB requis, livraison à sept (Mio) | Triangles résidents de la livraison |
|---|---:|---:|---:|
| Porte nord-ouest | 102,29 | 62,95 | 471 628 |
| Horloge | 77,13 | 77,68 | 393 048 |
| Palais | 77,13 | 77,68 | 424 390 |
| Marché | 77,13 | 77,68 | 611 686 |
| Pont de Tolbana | 57,48 | 36,14 | 482 782 |
| Ferme | 57,48 | 36,14 | 230 874 |
| Medai | 47,08 | 22,77 | 190 870 |
| Labyrinthe | 25,15 | 4,73 | 40 706 |

La colonne à cinq bibliothèques décrit le dernier essai avant séparation, une fois ajoutés les étals et les fanaux. Les bandeaux de porte et le socle ont aussi été repris dans la dernière passe. La différence inclut donc ces changements de géométrie. Le [calcul de charge](../../outils/plateau/bati_controle.py) additionne le poids des fichiers GLB demandés sur chaque pose fixe avec les 158 m de préchargement. Le total de triangles compte les instances actives, ailes incluses, avant rejet par le champ de caméra et réduction automatique. Il exclut les jets, les ombres et les autres lots. Ces valeurs ne mesurent ni la mémoire vidéo, ni la cadence. Le marché reste la pose la plus dense de cet échantillon. La revue d’ensemble et les mesures de rendu incombent à la direction. La réalité virtuelle physique, Ultra et Max restent à éprouver sur les matériels retenus.

## Fabrication et ressources

Le plan de la V2 emploie les mètres, X vers l’est et Z vers le sud. La conversion vers le repère du jeu ajoute 2 834 m à X et retranche 218 m à Z. Les matrices multiplient les couleurs de sommets en espace linéaire et utilisent les matériaux d’Horunka. Chaque pièce est créée dans Blender en trois variantes. Les rangées de la bibliothèque éditable correspondent à la proximité, au quartier et à la silhouette. Le pivot est recentré au pied pour le GLB. Les ailes ont leur propre axe. Les jets partagent les maillages, les matériaux et les réglages de la fontaine d’Horunka. Les fichiers Blender contiennent les textures de prévisualisation effectivement utilisées. La fabrication n’importe aucun modèle tiers.

Les tutoriels consultés servent à la technique. [Whispy Medieval House](https://gamesartist.co.uk/whispy-medieval-house/) guide le choix des points de pivot, des dimensions des travées et de la préparation des matériaux. [Medieval Castle Production](https://80.lv/articles/001agt-medieval-castle-production-working-with-modular-packs) inspire la répartition des modules de pierre et les interruptions des séries. [Creating Modules for Stylised Environments](https://80.lv/articles/creating-modules-for-stylised-environments) guide les contreforts et la lecture des fenêtres. La documentation Godot sur [les MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html), [les plages de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html), [les repères locaux](https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html) et [le chargement de fond](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) motive respectivement les groupes de 96 m, les marges au changement de niveau, l’axe des moulins et la réception des banques à mesure qu’elles deviennent disponibles.

Les grandes pièces gardent un secteur indépendant. Le rayon du regard et la position de marche sont évalués séparément. Les données de présence des maillages et les appuis possèdent des plages d’octets indépendantes dans `bati.bin`. La caméra en vol ne déplace pas les appuis du marcheur. Les couches de physique 1 et 2 distinguent le terrain des obstacles architecturaux. Le menu transmet son horizon et son plein détail par [le contrat commun](../../jeu/rendu/portees.gd).

Pour la seconde passe, le tutoriel [Tladlokta’s Market](https://gamesartist.co.uk/tladloktas-market/) a servi à la répartition des petits objets selon l’usage du lieu et à la variation des bois. [Stylized Medieval House](https://gamesartist.co.uk/stylized-medieval-house/) a guidé le décalage des poutres et les débords. Le choix de retoucher les maisons depuis les mêmes points de vue, en vérifiant aussi les circulations, reprend la démarche de [Grimwood District](https://gamesartist.co.uk/grimwood-district/). [Italian Courtyard](https://gamesartist.co.uk/italian-courtyard/) a guidé la mise en valeur des angles en pierre, les motifs de dallage et les groupes d’accessoires du marché. Ces références techniques n’apportent aucune indication sur la géographie de l’œuvre.

### Reproduction

Utiliser la [révision du Toolkit](../../PROJECT_TOOLKIT.md) liée au dépôt et l’environnement de [fabrication d’Horunka](../horunka/fabrication.md). Les grilles de terrain, les ouvrages et le registre des chemins doivent être produits avant le contrôle complet. Depuis la racine du dépôt en PowerShell, avec les chemins des deux exécutables dans `$blender` et `$godot` et une copie de travail sur D.

```powershell
& $blender -b -t 2 -noaudio --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/bati_blender.py
python -B outils/plateau/bati.py
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --import
python -B outils/plateau/bati_controle.py --jeu jeu --rejouer
python -B outils/plateau/bati_geometrie.py --jeu jeu
python -B outils/plateau/bati_controle.py --jeu jeu --charge
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 60 --script (Resolve-Path outils/plateau/bati_essai.gd)
```

Le générateur accepte `-- --banque vallee` pour reconstruire une bibliothèque seulement. `-- --sortie` désigne la racine de travail pour Blender et `--sortie` le répertoire des deux fichiers de monde pour Python. `--obstacles` exporte les exclusions destinées aux plantations. Les retouches qui doivent survivre au rejeu se font dans les scripts de génération et les tables de pose. Une modification manuelle d’un fichier Blender doit être conservée dans une source distincte avant sa régénération.

Pour repartir de retouches Blender, `--reprendre` ouvre les planches et réexporte leurs maillages sans réécrire les sources. Conserver les noms, l’origine de chaque pièce, ses deux couches UV `Tissu` et `Surface`, les couleurs de sommets `Patine` et les textures de prévisualisation intégrées. Appliquer les changements d’échelle et de rotation dans Blender. La translation de présentation est remise à zéro dans le GLB. Sur les sept planches de la première livraison, la réouverture avec Blender 4.5.17 LTS puis la réexportation des 335 maillages a donné sept GLB identiques à l’octet aux exports de fabrication. Le même contrôle a porté sur les neuf planches et les 383 maillages après la reprise des rues et des culées.

```powershell
& $blender -b -t 2 -noaudio --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/bati_blender.py -- --reprendre sources/plateau --sortie D:/Codex/tmp/relecture-bati
Get-ChildItem 'jeu/art/bati-*.glb' | ForEach-Object {
    $relecture = Join-Path 'D:/Codex/tmp/relecture-bati/jeu/art' $_.Name
    if ((Get-FileHash $_.FullName).Hash -ne (Get-FileHash $relecture).Hash) {
        throw "Export différent pour $($_.Name)"
    }
}
```

La graine de chaque modèle associe le préfixe `Aincrad001/` à son code sans suffixe de détail. Celle des maisons associe `parcelle-001`, le code régional et les coordonnées originales à deux décimales, séparés par des barres verticales. La numérotation des lignes de l’atlas peut ainsi changer sans déplacer la répartition des couleurs. Les exceptions de pose sont consignées dans `QUAIS`, `JARDINS` et `SOLS`.

### Point de reprise

Repartir des vues 31 et 34 pour le pont de Tolbana, 37 et 39 pour le perron, 17 pour la boutique de Medai, 40 pour la ferme, 26 et 55 pour le palais, 33 et 51 pour la place, 46 à 48 pour le socle, 56 à 67 pour les approches des portes. Le script de contrôle accepte les arguments de jeu `--rendus-bati=<dossier>` et `--vues-bati=31,34` pour une session de rendu dédiée sur copie isolée. Garder les prises et journaux hors du dépôt. Après une évolution du terrain ou des parcours, rejouer les contrôles du bâti puis les trajets de l’assemblage avec le masque des plantations régénéré. Toute collision indésirable, perte d’appui ou rupture d’une arche reste à instruire avant livraison.


## Reprise des bourgs après la contre-revue

Le tableau précédent garde les coûts et les contrôles du premier lot à sept bibliothèques. La contre-revue confronte le premier plan aux [seuils d’Horunka](../horunka/place.png). Les tables identiques de Tolbana, les rangées de flacons de Medai, les maisons en vis-à-vis de Rēzeru, les fanaux et les seuils de la Cité ont motivé une seconde étape. Les travaux ont d’abord été séparés du candidat en cours de validation.

L’[épisode 2](../visuel/02.md) vers 00 min 16 s, repère L061, distribue le gazon, l’arbre et les buissons autour de l’eau et les tables sur les bords. La [planche V2 de Tolbana](../cartes/001-v2/fabrication/sites.cjs) place l’arbre en (193,20, −3 074,65). Les dalles lui laissent une réservation bordée de calcaire. Le choix du tilleul et les plantations relèvent du lot végétal. Le banc de bois du relevé L036 demeure au sud de l’eau. Les trois tables de la bordure pavée présentent des compositions distinctes, avec douze chaises et tabourets, des plateaux de bois, céramiques et tissus. Le dessin du mobilier, les couverts et le parasol sont des inventions du projet.

Les [deux vitrines de Medai](../../outils/plateau/bati_terrasse.py) réservent des vides entre les groupes de pièces. Une balance, des livres et les contenants de tailles et de profils distincts traduisent l’usage de la boutique. Le relevé L034 en atteste l’existence. Les produits et la répartition des vitrines sont libres. Les jeux de couleur de la calade marquent le passage depuis le puits.

Les huit [maisons de Rēzeru](../../outils/plateau/bati_rezeru.py) partagent une maçonnerie en pierre conformément au relevé L100, avec des croupes, pignons, lucarnes, souche et treuil de dessin propre à chaque parcelle. La table `PIERRES` lie le seuil à la pente mesurée devant les vantaux. Ces emmarchements desservent les façades fermées, sans modifier la rue praticable. Le deuxième parvis demeure sans rambarde.

La démarche de [Fantasy Tavern](https://gamesartist.co.uk/fantasy-tavern/) a servi pour les groupes d’accessoires et le choix des détails directement visibles. [Magic Potion Bottles](https://gamesartist.co.uk/magic-potion-bottles/) a inspiré la distinction entre silhouettes de flacons, les bandes et les touches de couleur. [Old Slavic Village](https://gamesartist.co.uk/old-slavic-village/) a guidé le découpage des maisons en parties réutilisables et la comparaison des proportions. Aucune texture ou géométrie de ces ateliers n’est intégrée.

### Épreuves de la terrasse et des fontaines

Les passages à pied ajoutent 24 m dans chaque sens entre les tables et 22,8 m devant les vitrines. Sur la copie d’essai, la marche conserve son appui sans choc à l’aller et au retour. Pour les images, comparer les vues 11, 17, 18, 36 et 68 à 87. À Rēzeru les vues 76 à 86 distinguent les deux côtés de la rue et la situation sur la pente.

L’essai des réglages a révélé qu’une arrivée depuis le village déchargé pouvait laisser les deux fontaines sans eau. Les deux vasques reprennent les surfaces et les matériaux conservés par la fontaine d’Horunka, avec des nœuds et gouttes indépendants. L’essai libère d’abord les nœuds du village puis vérifie la position des jets, leur maintien après un changement de portée, et les axes des trois moulins. La pose du pivot est lue directement dans le bloc de matrices, y compris lors des essais hors affichage. Les essais retrouvent seize jets sur les deux bassins et les trois axes attendus.


Sur le relief d’essai, le lot des bourgs compte 17 155 poses, 17 688 appuis, 1 699 secteurs et 350 maillages. Le nombre de triangles total des bibliothèques, trois distances additionnées, est 1 616 406. Les 89 axes donnent 235 904 points en plan et une marge minimale de 1,465 m à Medai. Les 118 848 points de contrôle de la géométrie des trois distances ne détectent aucun empiétement dans le volume de passage. La figure du présentoir de Medai fait l’objet d’une correction de sens de la balance à la passe suivante.

Les 47 prises comparatives à 1 280 × 720 du contrôle des bourgs couvrent aussi les rues avant la révision de leurs seuils. Les 68, 69 et 70 montrent les trois terrasses. La 72 compare les flacons et la 73 la balance à distance de lecture, la 74 rattache la boutique au puits. Sur les huit demeures de Rēzeru, un quadrillage de 36 × 22 points de l’emprise des murs mesure au minimum 1,19 m d’ancrage des fondations sous le terrain. Les hauteurs dépendent du sol livré et sont à revoir en cas de remodelage du versant.

## Les rues et les commerces de la Cité

Les passages ci-dessous sont repris du [registre des lectures](../cartes/001-v2/donnees/lectures.csv) et des [relevés de l’épisode 1](../visuel/01.md). La présente passe vérifie leur traduction en volumes à partir du dossier documentaire. Elle n’ajoute aucune lecture de l’original japonais.

| Lieu | Ce que permet la source | Choix du modèle |
| --- | --- | --- |
| Armurerie | SAO 1, chapitre 2, passage japonais relevé en L011. La chaussée est pavée et l’armurerie bon marché se gagne par les rues secondaires. | La traverse et le toit d’ardoise suivent la décision unique de la V2. Une enseigne en relief, une petite marche et la grille de fer rendent le commerce repérable depuis cette rue. |
| Auberge | SAO 2, japonais relevé en L014. Une chambre est décrite. Une auberge apparaît aussi au coin d’une rue. L’identification d’un établissement unique demeure ouverte. | Une seule adresse du plan est retenue pour cette façade. Couverture rouge, balcon sur consoles, croissant de laiton, vaisselle et deux bannières sont une proposition de décor. |
| Magasin d’occasion | L026, Rosée matinale en traduction. Un terrain vague est mentionné derrière le commerce du district est 5. | La V2 oriente la façade à l’ouest. Les produits sont sous les stores à l’ouest et la porte secondaire donne à l’est vers la terre battue. Les deux portes restent fermées. |
| Voie du marché et vitrines | L’épisode 1 entre 02 min 31 s et 03 min 10 s montre des pièces de toile colorées et des étals, puis des façades plus nues en retrait. | Les pans varient entre les fruits, les pains, les draps et les pots. Les produits et les huit familles de vitrines des grandes voies relèvent de l’atelier. L’adresse de chacun de ces commerces n’est pas attestée. |

### Poses, travées et longueurs

La fonction `maisons()` du [plan commun](../../outils/plateau/bati_plan.py) affecte les façades avant de dessiner les seuils et de composer les secteurs. Parmi les 16 255 maisons ordinaires, la sélection `Rue` couvre 611 parcelles, les autres gardent leur préfixe `Cite`. La largeur et la profondeur de référence restent de 18 m sur 11,6 m pour les deux familles, avec les échelles de chaque toiture V2. Un demi-tour place au besoin la façade devant la rue. La génération laisse en place les obstacles, les parcelles et les arbres. Dans chaque secteur, un relevé des motifs voisins privilégie à moins de 65 m les commerces encore absents. Le seuil des huit premières compositions varie selon les travées occupées.

[Les devantures](../../outils/plateau/bati_rues.py) réservent 41 cm du rez-de-chaussée aux vitrines. Les volumes, l’enseigne et les produits partagent le repère du seuil. Les grands éléments de couverture gardent leur silhouette de loin. Les pâtes de verre, ferrures, denrées et livres se distinguent à l’approche. La voie de l’horloge associe aux colonnes de la place quatre dessins de fanal, dont une potence sur la rue et une paire de cages au-dessus des trottoirs. Leurs bases de pierre reprennent les appuis du premier relevé.

Pour élargir le contrôle, les huit parcours `seuil-*` suivent les portes principales et cinq des vitrines du retour nord-ouest avec un recul de 2,10 m. Le contrôle `contact_facades` de [bati_geometrie.py](../../outils/plateau/bati_geometrie.py) mesure aussi les fronts droits entre 1,55 et 1,79 m. Il retire le débord maximal du relief au rayon du joueur de 31 cm puis le compare aux 5,4 cm de la caméra avant. Les angles extrêmes, la projection depuis les fenêtres d’étage et les déplacements physiques du casque restent en dehors de cette mesure. Les poses 54, 88 à 99 et 100 à 117 permettent la revue rapprochée depuis le jeu.

### Techniques consultées

[Vertical Slice, Building a Medieval City](https://80.lv/articles/vertical-slice-building-a-medieval-city) a guidé le choix de travées régulières pouvant recevoir une fenêtre, deux volets ou un comptoir. [Café de La Habana](https://gamesartist.co.uk/cafe-de-la-habana/) a servi pour les accents peints, les écarts de teinte aux joints et la composition depuis les angles de marche. [Oil Lantern](https://80.lv/articles/how-to-model-texture-a-photorealistic-oil-lantern-featuring-metal-rust-textures) a servi pour séparer les parties vitrées des cages de métal et les bagues de laiton portées par la tige. Sur les nouveaux pans de toile, le retour de [Medieval Food Stall](https://80.lv/articles/making-a-medieval-food-stall-in-maya-substance-3d-ue4) a guidé la répartition des poids du vent entre les attaches fixes et la bordure mobile. Il s’agit d’études de fabrication. Les formes sont créées dans les sources du dépôt.

### Contrôle des adresses

La comparaison des listes d’exclusion avant et après l’affectation des boutiques retrouve les 17 820 lignes de géométrie à l’identique, hors nom du modèle. La distribution contrôlée comprend 83 boutiques au petit cadran, 62 devantures aux pains, 78 marchands de drap, 86 présentoirs de céramique, 82 vitrines de reliure, 68 fruiteries, 73 comptoirs de cuivre et 79 boutiques d’épices. Deux adresses d’un même dessin se rapprochent au minimum à 66,15 m de centre à centre. Ce chiffre porte sur les boutiques de rue. Les autres maisons partagent des formes à une distance plus courte.

Aux 97 parcours contrôlés en plan correspondent 236 660 points au pas maximal de 25 cm. Les huit traversées ajoutées mesurent de 14,826 à 39,36 m chacune, avec au moins 2,10 m jusqu’au mur à chaque point du relevé. Les vues 118 à 123 complètent les huit types de vitrines. Refaire le calcul du parvis après la génération des adresses avec le même `bati_plan.py`.

### Vérification des auvents

La première projection au sol des contreventements des auvents de l’horloger, de l’armurerie et de l’occasion signalait dix marges à revoir. Une pièce oblique peut descendre au niveau du témoin à son attache et se trouver au-dessus du passage au point suivant. [Le contrôle](../../outils/plateau/bati_geometrie.py) découpe les triangles suspects par les deux horizontales du volume de passage, puis mesure la partie comprise dans ce volume. Les cotes du témoin sont inchangées, du bas à 11,5 cm au sommet à 2,21 m, dans un rayon horizontal de 75 cm. La vérification inclut des triangles témoins, dont une console en pente, une face obstruant le passage, une face sous le seuil et une au-dessus du gabarit.

Les 97 axes et les trois distances de détail ont été relus sur 119 231 points. Dans les 40 groupes proches du gabarit, 245 couples de points et triangles ont demandé la seconde mesure. Aucun triangle ne touche le volume de passage contrôlé. Sur les 16 258 façades droites, la distance estimée des décors à l’œil en butée est au minimum de 6,8 cm à la parcelle E22126, à comparer aux 5,4 cm de la caméra avant. Les seize parcours physiques dans Godot et les six montées et descentes n’ont pas relevé de choc ni de perte d’appui. Les trois portes retrouvent respectivement 500, 509 et 416 poses au retour frontal à 376 m.

Après révision des rues de la Cité, le lot d’architecture du plateau comprend 17 155 poses, 17 688 appuis, 1 699 secteurs et 383 maillages. Le cumul de toutes les distances donne 1 794 498 triangles, hors répétitions du plan. La matrice binaire du lot occupe 4 043 716 octets. L’index et le binaire sont reproduits à l’octet sur la copie d’essai.

### Coût du lot enrichi

Medai et Rēzeru possèdent désormais chacun leur propre bibliothèque. Le cadran isolé en plaine n’impose plus le chargement de ces deux bourgs à la sortie nord-ouest de la Cité. Les ressources d’architecture sont réparties en neuf paires de sources Blender et GLB. Les deux bibliothèques urbaines, logements et accessoires communs, sont plus fournies qu’au lot précédent.

Le calcul de `bati_controle.py --charge` porte sur le profil Équilibré à une première pose, avant rejet selon le champ de vision, hors ombres, gouttes et jets issus d’Horunka. Les colonnes de volumes comparent la taille cumulée des GLB nécessaires aux secteurs retenus, avance comprise. La consommation réelle de mémoire graphique et le temps de rendu dépendent aussi du moteur, des textures et de la composition de la vue.

| Point | Triangles du bâti avant les rues | Après les rues | GLB avant, Mio | GLB après, Mio |
| --- | ---: | ---: | ---: | ---: |
| Porte nord-ouest | 471 628 | 502 659 | 70,23 | 59,48 |
| Boulevard de retour | 757 202 | 853 035 | 40,77 | 57,31 |
| Horloge | 393 048 | 423 151 | 77,68 | 94,22 |
| Palais | 424 390 | 444 736 | 77,68 | 94,22 |
| Marché | 611 686 | 651 624 | 77,68 | 94,22 |
| Pont de Tolbana | 491 690 | 491 690 | 37,50 | 38,07 |
| Ferme | 233 864 | 233 864 | 37,50 | 38,07 |
| Medai | 196 606 | 196 606 | 30,05 | 17,89 |
| Rēzeru | 93 263 | 93 263 | 29,45 | 12,73 |
| Tour | 40 706 | 40 706 | 4,73 | 4,73 |

### Reprise du lot de la Cité

Les neuf sources éditables, rouvertes une à une dans Blender 4.5.17 LTS avec `--reprendre`, donnent neuf fichiers GLB identiques à ceux de la génération. La vérification compare les empreintes des fichiers complets. La copie de contrôle réunit le bâti des rues, les dernières plantations de Tolbana et un masque de parvis recalculé depuis les adresses. L’essai initial comprend 54 poses en 1 280 × 720, profil Équilibré sous Vulkan. La vue 88 a conduit à décaler le point d’attache de l’enseigne de l’armurerie sur le côté de la marquise et à diversifier les écus du présentoir. Le contrôle des seize allers-retours a été rejoué après ces changements.

La seconde série, de quinze prises sur copie de travail, vérifie le déplacement de l’enseigne et la disposition des écus, notamment dans les vues 88 et 113. Les contrôles de proximité et les neuf réexports ont porté sur ce lot corrigé. Les mesures de performance d’ensemble relèvent des essais du jeu assemblé.

### Raccord final des culées de Tolbana

La reprise transversale du relief du pont a déclenché six alertes sur les dalles plates de la rive ouest. La place garde son palier de 13,40 m sur lequel s’arrête le grand dallage. Les pavés du terrain prennent le relais jusqu’au bois. À l’est, la bande de 4,10 m des petits pavés ocre mène entre les fanaux et les grandes dalles rejoignent l’escalier. Leur dessin est une interprétation du projet.

La méthode de [projection axiale de Blender](https://docs.blender.org/manual/en/4.5/modeling/modifiers/deform/shrinkwrap.html) a guidé le choix du décalage vertical. Dans [bati_cours.py](../../outils/plateau/bati_cours.py), les pierres sont découpées sur les mêmes diagonales que la grille du jeu avant projection, sans déplacer leurs joints. En cas de reprise du terrain au pont, produire d’abord `plateau.json` et `plateau_sol.bin` dans `jeu/monde`, puis reconstruire la bibliothèque `vallee` et les poses. Le gabarit d’exclusion des plantations s’étend toujours jusqu’aux parapets.

Sur le relief retenu, les trois maillages du perron est fournissent 25 494 mesures aux sommets et aux centres des faces. Le dessus se situe de 6 à 32 mm au-dessus du terrain. Les 97 axes passent à nouveau, dont 511 couples point et triangle découpés dans 37 groupes. La traversée complète du pont ajoute un dix-septième aller-retour à pied. Elle parcourt 70 m dans chaque sens, sans choc et sans perte d’appui. Les vues 124 à 133 donnent les deux entrées, les sorties et les hautes vues des cours.

Le nouveau GLB reproduit depuis la source Blender pèse 39 566 068 octets. L’ensemble atteint 1 802 636 triangles sur les trois niveaux. Dans le protocole précédent, le pont de Tolbana représente désormais 494 609 triangles et la ferme 237 238. La taille cumulée des GLB à ces deux poses est de 38,90 Mio par pose. Les autres lignes restent inchangées.

## Vérification sur le relief adouci

### Appuis du rempart

Le lissage des talus a modifié 166 299 sommets de la grande grille. Les hauteurs aux centres des 17 155 poses sont identiques au témoin qui suit la reprise des culées. La régénération donne les mêmes fichiers `bati.bin` et `bati.json` à l’octet près, avec 17 688 appuis, 1 699 secteurs et 383 maillages. Les remparts, ouvrages et talus ont été vérifiés ensemble dans une copie du jeu avec les dernières plantations de ce relief.

Pour repérer les appuis touchés autrement que par leur centre, on a englobé chaque disque ou rectangle tourné dans un rectangle parallèle au quadrillage. Les sommets des cellules qu’il recouvre donnent des limites prudentes aux hauteurs possibles sur chaque triangle du terrain. Le rectangle de 50 appuis sur 23 éléments du rempart atteint au moins un sommet modifié. L’écart vertical de ces sommets va de −6 à +5 cm. La face inférieure de ces appuis reste au moins 1,60 m sous le relief. Cette mesure porte sur les volumes de collision.

Les 97 axes gardent une distance minimale de 1,465 m aux obstacles sur 236 660 points. La vérification des triangles porte sur 119 231 points aux trois distances de détail, avec 511 couples découpés. Les 16 258 façades droites gardent au minimum 6,8 cm de recul estimé pour l’œil en butée. Les 25 494 mesures du pavage oriental restent entre 6 et 32 mm. Dans Godot 4.8 hors écran, les dix-sept allers-retours et les six montées et descentes passent sans choc ni perte d’appui.

### Fondu et plein détail

L’ancienne épreuve à 120 m supposait que tout secteur présent appartenait à la zone de plein détail. Elle a signalé un écart après l’ajout du fondu du rempart. [L’épreuve révisée](../../outils/plateau/bati_essai.gd) compare chaque enveloppe de secteur aux limites de présence, de détail et de préparation. À une première arrivée, la présence s’étend désormais horizontalement jusqu’à l’horizon augmenté des 45 m de fondu et du pas de 6 m. La préparation des bibliothèques précède l’horizon de 158 m. Le calcul du plein détail conserve la distance en trois dimensions et les 6 m d’avance.

À l’horizon manuel de 120 m avec plein détail jusqu’à l’horizon, le contrôle en ville prévoit donc 126 m de détail, 171 m de présence et 278 m de préparation. Il relève neuf secteurs proches et onze silhouettes à la première pose. Mille mètres plus haut, les vingt secteurs sont des silhouettes. Les trois bibliothèques nécessaires restent les mêmes. Les deux inventaires correspondent aux 1 699 enveloppes, y compris les secteurs laissés hors du chargement. Au retour frontal à 376 m des portes nord-ouest, nord et nord-est, le jeu retrouve respectivement 640, 640 et 515 poses. L’augmentation par rapport au relevé des rues provient de la couronne supplémentaire de silhouettes.

### Coût du fondu en Équilibré

À 750 m d’horizon, [le calcul de charge](../../outils/plateau/bati_controle.py) retient les secteurs jusqu’à 801 m en plan et leurs bibliothèques jusqu’à 908 m. Les limites de proximité et de quartier à une première pose restent à 62 m et 234 m en trois dimensions. Sur le pont, la hauteur du regard est mesurée depuis le profil du tablier. Les dix inventaires relevés dans Godot totalisent 994 présences de secteur, répétitions entre vues comprises. Tous les niveaux de détail et toutes les bibliothèques correspondent au calcul Python.

| Point de vue | Secteurs présents | Triangles résidents | Dont silhouettes | GLB sources en Mio |
|---|---:|---:|---:|---:|
| Porte nord-ouest | 132 | 516 019 | 149 592 | 59,48 |
| Boulevard | 177 | 874 279 | 189 718 | 57,31 |
| Horloge | 208 | 452 953 | 238 072 | 94,22 |
| Palais | 229 | 463 512 | 259 232 | 94,22 |
| Marché | 217 | 688 758 | 238 966 | 94,22 |
| Pont de Tolbana | 10 | 494 609 | 0 | 38,90 |
| Ferme | 10 | 237 238 | 2 674 | 38,90 |
| Medai | 4 | 196 606 | 0 | 17,89 |
| Rēzeru | 5 | 93 263 | 70 | 12,73 |
| Tour | 2 | 40 706 | 0 | 4,73 |

Le surcroît de triangles concerne uniquement les silhouettes de la Cité sur ces dix vues. La taille des bibliothèques retenues reste inchangée. Comme précédemment, ce relevé précède le rejet par angle de vue et la réduction automatique des maillages. Il ne chiffre ni le temps de rendu ni la mémoire graphique.

## Contrôle des arrivées

Les numéros L renvoient à la [concordance de la carte](../cartes/001-v2/donnees/lectures.csv). Les [positions de travail](../cartes/001-v2/donnees/reperes.csv) sont exprimées en mètres dans le repère est, sud de l’atlas. Les observations ci-dessous reprennent les niveaux de consultation de ces relevés.

### Une voûte au-dessus du virage

Dans *The Next Day* (L043 et L044, traduction anglaise, japonais à vérifier), la plus imposante des trois grandes portes est au nord. L’accès oriental permet de rejoindre les montagnes par Medai. La rivière près de l’église (L018 et L026) laisse ouverts son tracé exact et son franchissement. L’emprise de la Cité conserve la priorité de SAO 1. Le kilomètre de Progressive (L032) ne fixe pas cette limite.

Au nord-est, la chaussée tourne sous la tour à gauche de l’axe principal. Une dalle commençait à 6,90 m au-dessus du seuil, avec un bord libre long de presque 20 m. À partir du centre (1 810,28, 1 996,12) et de la tangente à 39,4°, la rue passe en biais sous le rempart. La galerie transversale dégage 15,52 m entre les piles brutes sur 20,48 m de profondeur. Le départ de voûte est à 3,54 m, la clef à 6,48 m. La grande porte garde son ouverture de 35 m.

La plateforme interrompt deux plans d’eau à des altitudes différentes. À leurs extrémités, les trois arches amont et les deux arches aval sont fermées par des vantaux derrière leurs grilles. Deux tambours maçonnés rattrapent le biais des berges. Cette prise et cet émissaire sont une interprétation du relief, sans écoulement souterrain simulé. La rue garde sa cote. Les taches sombres au-dessus de l’arc venaient du sens des faces du tympan. Le constructeur de voûtes oriente désormais ces faces vers l’extérieur de chaque côté.

### Bordures et façades

- À Rēzeru, le livret de *Memorable Song* (L099 et L100, traduction chinoise, japonais à vérifier) guide la lecture du portail en bois brut, de la pente usée, du pont et de la place basse sans garde-corps. Les huit maisons en pierre gardent leurs implantations. Les murets interrompus, deux tombereaux, trois établis, la margelle à treuil et six piles de bois sont des inventions pour les abords. La descente finale reste ouverte sur le vide.
- À la pointe sud, la protection de la Cité s’appuie sur le contraste de L100. L102, traduction d’un récit audio sans écoute de l’original, évoque un banc de pierre et une protection basse. Le nombre de bancs et leur attribution à cette place sont des choix du projet. Six assises, quatre fanaux et deux bornes se répondent autour d’une rose de bronze de 5,40 m de rayon en (0, 4 971). La bande centrale de 10 m reste libre. Le motif au sol ne bloque pas la marche.
- Au Palais, la masse noire au nord de la grande place suit L006 (SAO 1 japonais). Le dôme et les deux flèches suivent L066 (épisode 12 de 2012, de 06 min 50 s à 07 min 20 s). Les ferrures et les feux bleus transposent au dehors le décor intérieur de L021, SAO 8 en traduction. Les baies en retour, les soupiraux et les raccords de couverture sur les tourelles d’angle complètent la silhouette des ailes sans étendre les appuis.
- À l’oratoire, une seule baie en retrait montre la grande table, selon L103 (récit audio en traduction, sans écoute de l’original). Sa position dans la ville et sa fonction précise restent inconnues. L’oratoire de la carte garde sa place distincte de l’église du quartier 7. Le pan de table de 4,45 m, le chemin de tissu, les chandelles, les ogives et les lanternes sont des choix de dessin. La maçonnerie de cette fenêtre est réellement ajourée, avec un fond coloré derrière la table.
- La serre du balcon en (360, 4 350) est une invention de la carte. L007 et L057 (épisode 1 de 2012, de 02 min 08 s à 02 min 12 s) étayent les jardins urbains. Des pots en relief sur deux tablettes, des fleurs et des tiges grimpantes se détachent devant un fond opalin. Les battants descendent au seuil. La projection de chambre, qui donnait l’impression de voir des oreillers, est exclue des vitrages de la serre, du Palais, de l’horloge, de l’oratoire, de la basilique et de l’église aux trois niveaux. Les embrasures restent des décors extérieurs.

### Procédés consultés avant dessin

Les ouvrages sont produits par les scripts du lot, sans téléchargement de modèle. Les étapes de réglage et de contrôle des joints du [guide de pierres de 3D Tudor](https://3dtudor.com/products/stone-rock-generator-blender) servent aux claveaux et aux lits entre deux chaînages fixes. Le [travail à la cote](https://pandis.blog/code-skills/blender-manual-1-modeling-to-size/) guide le décompte des barreaux et des montants à partir du vide disponible. Pour les fanaux, le chapitrage de [Stylized Bench Scene](https://www.youtube.com/watch?v=pOf0xfq0TIs) de Denis Kozhar, aux repères 08 min et 10 min 20 s, a orienté le dessin des volutes par courbes épaissies.

Les modules d’angle de [Italian Courtyard](https://gamesartist.co.uk/italian-courtyard/) ont guidé les retours du Palais. Le [guide de composition de marché de 3D Tudor](https://threedtudor.artstation.com/blog/44XGw/create-a-stylized-arabian-market-in-blender-from-blockout-to-final-render) a servi pour les petits groupes de matériaux et d’outils indépendants des murs de Rēzeru. Les étapes du [tutoriel sur les arcs gothiques](https://oldetinkererstudio.com/how-to-model-gothic-arches-blender-3d/) ont inspiré le profil répété de l’oratoire. Le sommaire de [Capri, Flower Pots](https://www.blend4web.com/en/community/article/115/) a servi pour les pots à faible nombre de faces et leur contrôle après export.

### Vérifications du lot

Les 17 203 poses et 17 768 appuis occupent 1 698 secteurs et 4 055 724 octets de données binaires. L’évolution depuis le contrôle sur le relief adouci se décompose ainsi.

| Modification | Poses | Appuis |
|---|---:|---:|
| Remplacement du puits de l’anse en (810, 2 290) par le bassin et les deux passerelles du lot des ouvrages | −1 | −1 |
| Pointe sud | +13 | +24 |
| Rēzeru, dont 24 pans de muret en quatre variantes | +36 | +44 |
| Piles, tambours, têtes et retours de grilles de la porte nord-est | 0 | +13 |
| Écart total | +48 | +80 |

Le secteur qui contenait uniquement le puits de l’anse disparaît. Les autres puits restent en place. Les emprises des maisons sont conservées. Les 13 nouveaux prototypes, déclinés chacun à trois distances, ajoutent 39 maillages. Le total de 422 maillages représente 1 950 193 triangles en cumulant les niveaux de détail. Les dix sources rouvertes sous Blender 4.5.17 LTS avec `--reprendre` donnent les dix GLB identiques à l’octet. Les deux fichiers des poses sont eux aussi reproductibles à l’octet.

Le contrôle des appuis parcourt 106 axes sur 242 685 points, espacés de 25 cm au plus. Les neuf ajouts sont les deux passerelles de l’anse, son approche, les itinéraires du théâtre et du reflet, la galerie est, l’aile du Palais, l’oratoire et la serre. La distance minimale de l’axe à l’appui le plus proche est désormais de 1,278 m près de la scène de Tolbana. L’axe de la galerie conserve au moins 2,50 m de marge de chaque côté. Le contrôle distinct sur les triangles, aux trois distances et entre 11,5 cm et 2,21 m au-dessus du sol, examine 122 277 points et 52 ensembles proches du gabarit. Les 511 couples point et triangle découpés ne montrent aucune intrusion. Le contrôle de l’œil en butée garde 68 mm de distance minimale estimée sur 16 258 façades.

À la porte nord-est, 232 triangles des deux tympans regardent vers l’extérieur aux trois niveaux. Sur une grille de 358 211 points espacés de 10 cm aux extrémités du chenal, les 27 715 points où l’eau dépasse le sol sont tous couverts par la projection des appuis, jusqu’au dos des grilles. Au sud, les 5 598 sondes du médaillon donnent 7,5 à 33 mm au-dessus du terrain. Les 25 494 sondes du perron est de Tolbana restent entre 6 et 32 mm.

Le script Godot 4.8 éprouve 24 allers-retours de promenade et six montées et descentes. Les sept ajouts sont la galerie, la pointe sud, la place et le parvis de Rēzeru, l’oratoire, la serre et l’aile du Palais. Attendre la ligne finale `BILAN ÉCHECS []` pour conclure, y compris si un lanceur impose une limite du nombre d’images.

Après assemblage des lots, le trajet de 76 m à la porte nord-est aboutissait avec 40 contacts à l’aller et un écart latéral de 51 cm. Le galet en (1 825,41, 1 977,11), à 37 cm de l’axe, avait un rayon de collision de 58 cm. Le semis corrigé porte à 3,25 m la marge minimale aux troncs et rochers le long de cet axe. La reprise intégrale des 30 trajets dans les deux sens donne 1 805,59 m en 50 024 pas physiques, sans choc ni pas hors sol. Le contrôle dissocie la continuité d’une marche et la seule atteinte du point d’arrivée.

La contre-revue graphique sur copie en Équilibré a porté sur les approches à 1,67 m, les intrados et les survols des portes, les angles du Palais et les baies en vue oblique. Les profils supérieurs et le casque restent à éprouver sur les matériels retenus pour ces essais.

### Restitution des monuments

L’église, la basilique, l’oratoire, le pavillon et la serre forment la bibliothèque `verrieres` (14,89 Mio). Les autres grands édifices de la Cité sont groupés dans `monuments` (29,90 Mio). Les deux bibliothèques conservent leurs silhouettes dédiées. En Équilibré, à 801 m de présence en plan et 908 m de préparation, le contrôle des 15 positions donne 2 087 comparaisons de secteurs et de niveaux. Les résultats du moteur et le calcul indépendant par les boîtes coïncident, y compris pour les listes de bibliothèques.

| Emplacement dans le repère V2 | GLB sources préparés en Mio | Avec les deux bibliothèques toujours solidaires en Mio |
|---|---:|---:|
| (−1 420, 2 600) et (−1 250, 2 800) | 76,29 | 106,19 |
| (−1 150, 3 028) | 53,75 | 83,65 |
| (0, 4 960) | 76,29 | 106,19 |
| (1 180, 3 490) | 53,75 | 83,65 |
| Place de l’horloge | 106,19 | 106,19 |

Le passage de la place aux cinq points périphériques puis le retour confirment la restitution de `monuments` et sa reprise au centre. Les nombres comparent les tailles des fichiers GLB des mêmes modèles. Les temps d’image et la mémoire graphique ne se déduisent pas de ces chiffres. Sur les dix prises de la série précédente, la charge des fichiers passe notamment de 94,22 à 106,19 Mio au centre et de 12,73 à 15,03 Mio à Rēzeru.

## Perspectives latérales

L’examen des débouchés de la rue 40, du rayon 12 de la Cité et des cours de Tolbana complète les marches axiales. Les coordonnées restent celles de la V2, en mètres vers l’est et vers le sud. La lecture des sources est celle du registre du premier plateau, sans nouvelle consultation des œuvres japonaises.

### Observation et interprétation

- Les deux grandes basiliques proviennent du dessin du projet dans [cite.cjs](../cartes/001-v2/fabrication/cite.cjs). Elles restent distinctes de l’église du district est 7, repérée par L018 et L026 en traduction et par L065 dans l’animé. Sur les quatre bouts du transept, un portail à double vantail s’inscrit entre deux baies géminées. Les roses à dix et douze pétales, les émaux, les bannières, les soupiraux, les tambours à douze pans des clochers et les contreforts du chevet sont des inventions de l’atelier. L’espace visitable s’arrête aux portes closes.
- Au Palais, le repère sombre suit L006, SAO 1 en japonais, et sa silhouette L066, [épisode 12](../visuel/12.md) de 06 min 50 s à 07 min 20 s. Le métal et les reflets bleus transposent au dehors le hall de L021 en traduction. Les consoles rivetées au pied des lancettes et les retombées sur les ceintures des tambours appartiennent au projet. Les baies recoupées par une tourelle voisine sont écartées à la construction.
- Sur la rue 40, le massif de la maison E22081 descendait déjà sous la chaussée. Une assise en pierre prolonge chaque pignon jusqu’aux angles et au-dessous du sol. Dans la rangée oblique du sud-ouest, les parcelles E15194 et E15294 conservent leurs anciens pivots, dimensions, teintes de pose et angles. Une maison à deux niveaux sous toit à deux pans et une maison à trois niveaux sous ardoise à croupes y remplacent deux des quatre variantes identiques. La succession des toitures est inventée dans le langage de la Cité de L006.
- Pour la ferme, L037 dans le japonais de Progressive situe l’établissement à l’est de Tolbana près de la prairie. L039 et L051 restent des traductions. L’atelier a choisi les meules à quatre rangs de fibres, les bottes liées, les brancards repliés et les roues calées sur deux essieux. Les mêmes assemblages de bois et de fer équipent la voiture vide du marché de la Cité.

### Construction et niveaux de détail

Les [arcs de l’atelier Olde Tinkerer](https://oldetinkererstudio.com/how-to-model-gothic-arches-blender-3d/) ont guidé le tracé du cintre par secteurs de cercle. Le [travail modulaire d’Alessia Verza](https://alessiaverza.com/modular-gothic-architecture/) sert à répartir les saillies en profondeur et à comparer la silhouette dans le moteur. Au premier relais, des panneaux par baie gardent le rythme et la couleur du vitrail. Le profil de la rosace et les divisions principales restent visibles au second. La [maison médiévale de Games Artist](https://gamesartist.co.uk/whispy-medieval-house/) fournit la méthode pour varier les montages sur des pivots et des dimensions communes.

La [roue de Wintermute Digital](https://wintermutedigital.netlify.app/post/how-to-make-a-low-poly-ferris-wheel/) explique le report radial autour du moyeu. La [discussion de Blender Artists](https://blenderartists.org/t/trouble-modeling-a-wagon-wheel-shape/1158317) distingue les rayons, la jante et le moyeu. L’exposé du [générateur de chaume de 3D Tudor](https://3dtudor.com/products/hay-roof-generator-blender) inspire le recouvrement des rangs et l’irrégularité des retombées. Ici, les bandes de brins sont calculées dans `bati_charroi.py` autour d’un profil polygonal. Aucun modèle, matériau ou générateur tiers n’est embarqué.


### Vérifications des retouches

La remise en place conserve 17 203 poses et 17 768 volumes de collision sur 1 698 secteurs. Les 17 901 emprises du masque de végétation conservent leurs données numériques. Seuls les libellés de E15194 (Cite8) et E15294 (Cite3) évoluent. Sur la base de comparaison au début de la revue, les 1 096 raccords du parvis donnent le même fichier à l’octet près.

Le contrôle `bati_geometrie.py` recherche les quatre arêtes du pignon E22081 dans les trois maillages et relève au moins 1,366 m d’enfouissement à chaque angle. Il vérifie séparément les jantes des deux voitures dans les trois niveaux. Les 24 appuis sont compris entre 29 et 37,46 mm sous le sol. L’axe du trajet reste à au moins 1,278 m du premier appui architectural sur 242 685 sondes des 106 parcours. Les 122 277 positions de la seconde passe ne coupent aucun triangle dans le volume de passage testé.

Sur les cinq bibliothèques comprenant du verre domestique, 5 270 triangles portent un usage uniforme aux trois sommets. Les petits carreaux opaques conservent la valeur 5. Les valeurs 6 et 7 séparent le rez-de-chaussée courant des étages. Les valeurs 8 à 12 désignent les devantures des armes, de la boutique de Medai, du magasin d’occasion, de l’auberge et des bâtiments agricoles. Les vitraux en émail gardent leur propre matière. Les pièces suggérées par les images du vitrage sont décoratives.


### Coût sur disque

Le total des dix bibliothèques GLB passe de 180,41 à 190,34 Mio. La taille de `monuments` passe de 29,90 à 32,56 Mio et celle de `verrieres` de 14,89 à 20,89 Mio. La seconde bibliothèque porte désormais les deux bras du transept, le chevet et la base des clochers. Les mesures comparent les fichiers sources exportés. La consommation du moteur dépend des secteurs actifs, des ressources importées et du pilote.


### Reprise de la vérification à pied

Le réexport de chaque source `.blend` par `--reprendre` donne dix fichiers GLB identiques à l’octet près, soit 422 maillages et 2 052 123 triangles en additionnant les trois niveaux. Le contrôle `--rejouer` reconstitue aussi l’index et les poses à l’identique. Ces totaux décrivent la collection complète. Ils ne mesurent pas la charge d’une image.

La comparaison graphique sur copie utilise Godot 4.8, le profil Équilibré et un œil à 1,67 m. Pour la reproduire sur les mêmes axes, `bati_essai.gd` retient les prises 204 à 211 pour les bras, la nef, le clocher et l’entrée de la basilique, 212 à 213 pour le Palais, 214 à 217 et 223 pour les maisons de la Cité, 218 à 221 pour la ferme et 222 pour la voiture du marché. Exemple de sélection courte avec l’argument de jeu `--vues-bati=204,209,213,215,216,221,222,223`.

Les images ont révélé des mèches détachées au sommet de la meule et le fût nu des clochers en regardant le long de la nef. La dernière construction recalcule chaque naissance de mèche en retrait du rayon de la meule à sa hauteur et ajoute des baies étroites au-dessus des soupiraux des clochers. Les reflets des rosaces peuvent être vifs en contre-plongée. La seconde campagne graphique s’est terminée avec un avertissement de libération d’objet à la fermeture de Godot. Le contrôle détaillé sur la même construction, étendu à trois points supplémentaires, se termine sans le reproduire. La cause reste indéterminée.


La passe physique sur copie complète les 24 parcours et six montées et descentes dans les deux sens, soit 1 805,59 m en 50 024 pas physiques, sans choc et sans pas hors sol. Toutes les reprises du sol sont confirmées. La dernière vérification du lot sur copie précède l’actualisation de la voirie par la direction. Les profils supérieurs et le casque restent à éprouver sur les matériels retenus pour ces essais.

## Finitions à portée de main

### Repères retenus pour la révision 11

Les identifiants L renvoient aux [lectures](../cartes/001-v2/donnees/lectures.csv), les positions aux [repères](../cartes/001-v2/donnees/reperes.csv) et au [plan d’implantation](../../outils/plateau/bati_plan.py). La scène reste dans le premier SAO. Les minutages, les traductions et les cartes de lecteurs documentent des aspects distincts. Aucune cote de sculpture n’est tirée d’une image.

| Lieu | Ce que rapporte le relevé | Réalisation pour la promenade |
| --- | --- | --- |
| Grande margelle | L064, [épisode 11](../visuel/11.md) de 18 min 25 s à 19 min puis à 20 min 30 s. La rue débouche près d’une bordure basse et d’un grand arbre. L026, roman traduit, situe le terrain vague derrière le magasin d’occasion. La [carte du projet](terrain.md#le-terrain-vague-du-district-est-5) y place un puits. Son identité avec le dégagement de la margelle reste indémontrée. | Le modèle interne `Puits` à (345, 3 021) garde le centre à ciel ouvert. Les blocs de rive en pierre claire, les deux assises à joints décalés, les agrafes et le miroir d’eau sont un parti du projet. Aucune poulie ni aucun jet. Le bassin réduit à 64 % à Medai reste une réutilisation libre. |
| Placette au banc | L102, transcription traduite de la fiction audio de Lisbeth associée à *Aria*. Le son reste à vérifier. Le passage désigne un banc de pierre et une direction de marche. L016, roman traduit, indique les rangées de la grande place. | À (−250, 4 728), deux dalles de pierre reposent sur trois pieds. Dossier bas, accoudoirs et petits émaux sont libres. Les 44 autres poses `Blanc` partagent ce profil sur la place de l’horloge et la promenade sud. Leurs rangées blanches suivent L016, la pierre reste extrapolée. |
| Petit parvis et Tolbana | L072, *Gourmet Seekers* en japonais, mentionne un usage ponctuel du banc d’une autre place. L036, *Aria* en japonais, décrit du bois près d’un point d’eau à Tolbana. | Le [modèle de bois](../../outils/plateau/bati_mobilier.py) à (−330, 3 539) et à (202,7 m, −3 066 m) a des tréteaux, une assise plane et des ferrures. Le choix du bois sur le petit parvis est libre. L’usage de table y reste possible, sans décor permanent de cuisine. |
| Palais de Fer Noir | L006, SAO 1 en japonais, situe le repère sombre. L066, [épisode 12](../visuel/12.md) de 06 min 50 s à 07 min 20 s, informe la ligne de toiture. L021 en traduction anglaise décrit le métal et les reflets bleus du hall intérieur. | Les [plats rivetés](../../outils/plateau/bati_ferrures.py), les poignées, l’oculus, les coffres des piédroits et les consoles sont des transpositions originales en façade. Les flèches et les dômes conservent leurs cotes. |
| Portail de Rēzeru | L089 est une présentation japonaise du livret *Memorable Song*. Le bois brut, la pente nue, les maisons de pierre et le petit parvis sans rambarde suivent L099 et L100, traduction chinoise à contrôler sur l’original. | La [charpente](../../outils/plateau/bati_charpente.py) s’assemble au droit des deux poteaux existants. L’entaille des chevrons, le fermoir en losange, les frettes et les lanternes sur potence sont inventés. Le [petit appareil](../../outils/plateau/bati_venelle.py) suit la pente dans les seuls tronçons de muret enregistrés. La descente garde ses interruptions et sa sortie au vide. |
| Cabane du lac | SAO 1 atteste le lac, L001. La cabane est une piste de lecteurs, L136, *Project Aincrad* sur VierEspada, RUSK et 96_mu. | Le [matériel de pêche](../../outils/plateau/bati_rivages.py) est une interprétation. Les avirons sont posés sur des crochets. Filets, cordages et flotteurs sèchent sous les débords du toit, qui porte des perches de maintien du chaume. |
| Medai | L034, roman en japonais, mentionne une boutique d’objets à Medai. Sa situation précise et l’activité de ses deux comptoirs sont libres. | Les [boiseries de la boutique](../../outils/plateau/bati_medai.py) reprennent le vert de l’enseigne et des volets. La face occidentale porte son flacon, les deux comptoirs présentent leurs assemblages et les fanaux de la venelle ont des pieds de pierre travaillés. |

### Apports techniques

Avant le dessin, lecture du [socle de puits de Grant Abbitt](https://grantabbitt.substack.com/p/create-a-low-poly-well-in-blender) pour les joints alternés, les arêtes adoucies et la faible variation d’un bloc au suivant. Les étapes publiques du [siège en bois de Ken Mbesa](https://www.skillshare.com/en/classes/blender-modeling-for-beginners-model-a-realistic-3d-wooden-chair-in-blender-step-by-step/218474602) ont guidé l’ordre de pose des pieds, des traverses et de l’assise. La fabrication [par éléments réutilisables](https://gamesartist.co.uk/modular-structures-kit/) et [celle d’une cathédrale](https://80.lv/articles/cathedral-of-the-dead-environment-production) ont servi à distinguer grandes portées, profils d’assemblage et accents de lumière. L’étude du [bois d’une voiture stylisée](https://gamesartist.co.uk/stylized-wagon/) a guidé les éclats de surface et les abouts de traverse. L’[atelier de village de pêche](https://80.lv/articles/crafting-a-stylized-fishing-village-with-zbrush-gaea-unreal-engine) a inspiré la conduite des cordages sur les appuis.

Le [module de relief](../../outils/plateau/bati_relief.py) construit les chanfreins, les plats de métal à pans coupés et les petits ornements à partir de profils métriques. Les cordes suivent des segments de cônes et les deux diagonales de chaque maille reprennent les mêmes nœuds. Les motifs sont générés avec les matériaux existants. Les tutoriels fournissent des méthodes de travail, sans reprise de leurs modèles.


### Contrôle des appuis et de l’échelle

Le relevé complémentaire compare les trois niveaux de détail des vingt-trois modèles modifiés. On coupe les triangles exportés entre 3 cm et 1,85 m au-dessus du terrain, puis une seconde fois entre 1,50 et 1,83 m. À chaque sommet retenu ou créé par la coupe, on mesure la distance horizontale au plus proche appui de la pose. On inclut les marches dans le premier relevé, puis, pour celui des yeux, on écarte les assises dont la cote supérieure est inférieure à 31,5 cm au-dessus du pivot. Cette estimation échantillonne les angles, les pieds et les reliefs étroits. Elle complète les trajets continus dans le moteur. Elle ne modélise ni le déplacement de tête en VR ni tous les creux entre deux obstacles.

Le côté du grand tambour du Palais avançait jusqu’à 5,35 m à hauteur d’œil au-delà des appuis, notamment vers (41,85 m, 2 983,71 m). Sa naissance est remontée sur consoles, les anciens contreforts du fond reviennent au nu du bas des murs et seuls leurs couronnements se projettent au-dessus du passage. Le Palais présente désormais 22,6 cm de saillie maximale dans la bande des yeux. Les autres maxima y sont 24 cm à la boutique, 23,1 cm à la cabane et 7,2 cm au portail de Rēzeru. Les auvents et leurs lampes sur les côtés amont des maisons du village empiétaient de 1,23 m au-delà des appuis à hauteur d’œil. En remontant la lanterne et ses consoles et en rentrant les chambranles, les huit maisons passent sous 24,8 cm. Avec un rayon de marche de 31 cm, la marge minimale mesurée dans cette bande atteint 6,2 cm. Entre 3 cm et 1,85 m du sol, elle descend à 6,1 cm près du chaperon des fanaux de Medai.

Les 45 poses du banc en pierre livrent 405 contrôles de pied, les deux bancs de bois en livrent 18. Pour chaque appui on prend la cote du sommet de fondation le plus enfoncé, en incluant les trois niveaux de détail. Les pieds pénètrent le terrain d’au moins 16,5 cm pour la pierre et 14,4 cm pour le bois. Le haut de l’assise est à 49 cm et 50 cm respectivement.

Aux trois distances, les jantes des deux tombereaux de Rēzeru s’enfoncent dans la terre de 2,36 à 10,26 cm. L’essieu suit le dévers, sans déplacement des véhicules. Les pierres de la caisse et de l’établi se recouvrent de 6 mm entre assises. Sous les auvents de pignon, les trappes fermées et les jambes de force en bois sont des détails libres de l’atelier. Sur la face ouest de la boutique, les jambes de force s’appuient sur les montants pleins entre les deux paires de volets.

Les deux margelles partagent un disque d’eau de 4,867 m de rayon avant réduction. Sa surface est centrée 65,8 cm au-dessus du pivot, avec au plus 2,4 cm de relief. Les seules faces d’émail à l’usage 15 dans `UV2` sont ses 2 331, 468 et 120 triangles selon la distance. Ces faces sont orientées vers le haut et repérées par le [matériau](../../jeu/rendu/enduit.gdshader) pour le clapot et les reflets. L’émail des cabochons garde son traitement ordinaire. Les vitrages de la cabane portent l’usage 12, déjà retenu pour les bâtiments agricoles.

Sur les ailes du Palais, les lames, les soupiraux et les hauts châssis des retours reprennent la palette de la façade. Ces rythmes de travées et le travail des plaques de fond restent des inventions du projet. Les barres droites s’engagent dans le cadre. Leur dos et leurs extrémités cachés sont omis et le cintre est plié d’une pièce. Le premier relais ne conserve qu’une lame par jour haut. Ces simplifications ont retiré 8 620 triangles entre deux montages des mêmes travées.

### Réexportation et essais de la révision 11

Les six banques retouchées sont `commun`, `confins`, `medai`, `monuments`, `rezeru` et `ville`. La reprise des dix fichiers Blender par `bati_blender.py --reprendre` a rendu dix GLB identiques à l’octet aux modèles de la copie d’essai. L’ensemble des banques passe de 190,337 à 201,597 Mio, de 2 052 123 à 2 167 186 triangles pour 422 maillages. Cette somme comprend les trois distances de représentation. Elle ne donne pas le coût d’une image.

La relecture du plan par `bati_controle.py --jeu jeu --rejouer` a restitué exactement les deux fichiers de poses, avec 17 203 placements, 17 768 appuis et 1 698 secteurs. Les 242 685 sondes des 106 parcours laissent au moins 1,278 m de passage entre l’axe et les obstacles du bâti. Le contrôle `bati_geometrie.py --jeu jeu` a testé les façades et les raccords, puis vérifié 122 277 points sur ces parcours au contact de 54 lots proches. Les 511 couples de points et triangles à découper n’ont révélé aucun obstacle.

Le trajet de `bati_essai.gd` sous Godot 4.8 sans affichage couvre 30 allers-retours, soit 1 805,59 m et 50 024 pas physiques. Aucun choc ni perte de contact au sol sur ces lignes. La campagne visuelle sur copie isolée emploie Forward+ en profil Équilibré à 1 536 × 864, l’œil à 1,67 m. Les trois séries de 44, 61 et 49 vues accompagnent les corrections. Elles ne constituent ni un chronométrage ni un essai en casque.

Pour reprendre quelques angles, les deux premières paires indiquent la position puis la direction visée en mètres du plan V2. L’inclinaison est en radians.

| Vue | Est, sud | Cible est, sud | Inclinaison |
| --- | --- | --- | --- |
| Margelle de la Cité, reflet au bord | 348,34 · 3 025,78 | 345,65 · 3 022,30 | −0,480 |
| Banc de la placette | −250 · 4 724,18 | −250 · 4 728 | −0,282 |
| Palais de face | 0 · 3 069 | 0 · 2 959 | 0,288 |
| Retour du tambour | 50,764 · 2 995,87 | 39,45 · 2 981,747 | 0,284 |
| Portail de Rēzeru | −4 012,27 · 2 679,13 | −4 025,90 · 2 695,57 | 0,140 |
| Porte de la cabane de pêche | −3 347,90 · 2 897,70 | −3 347,50 · 2 892 | 0,039 |
| Retour de la boutique de Medai | 837,84 · −455,33 | 841,68 · −459 | 0,214 |
| Petite margelle de Medai | 813 · −443 | 819 · −446 | −0,184 |

Sur cette copie d’essai, deux blocs de la plaque rocheuse 138 couvrent l’approche du seuil de `Reze7` vers (−4 135,27 m, 2 744,43 m). Ce défaut a été remonté lors de la revue croisée. Il a conduit à une [vérification des huit accès](essais.md#les-huit-entrées-de-rēzeru) sur les triangles des deux ensembles de roches puis à pied dans le jeu assemblé. La copie de contrôle du bâti reste le témoin avant dégagement.

## Pavillon de l’îlot ouest

Le [relevé L057](../cartes/001-v2/donnees/lectures.csv#L58) de l’[épisode 1 de 2012](../visuel/01.md) situe le bassin et ses îlots dans la plongée de 02 min 08 s à 02 min 12 s. La [fiche du pavillon](../cartes/001-v2/donnees/reperes.csv#L47) y distingue un volume couvert. La [direction du regard](../divergences.md#d45) reste incertaine. Le [plan V2](../cartes/001-v2/fabrication/cite.cjs#L817-L837) choisit l’îlot ouest et centre le toit de 49 × 22 m en (−140, 4 061). Les [deux files de cinq colonnes](../../outils/plateau/bati_plan.py#L651-L655) reprennent l’espacement de 8 m du motif dessiné.

Sous les tuiles, la [galerie](../../outils/plateau/bati_pavillon.py) laisse voir les fermes et les deux croupes. Les liens cintrés reposent sur des chapiteaux à feuilles. Quatre petites suspensions encadrent une fleur de verre ambré. Elles reprennent le motif des [passerelles du jardin](../../outils/plateau/ouvrages_blender.py#L269-L292). Ces détails sont des inventions du projet.

Les coupes des empannons au droit de l’arêtier reprennent la [démonstration de Timber Frame HQ](https://timberframehq.com/hipped-pavilion-joinery-detail/) et l’[épure des Deux Ours](https://lesdeuxours.fr/pavillon-rectangle-salieres-biaises-p-62-a-63/aretier/). Le travail d’[Adelyn Sultan sur un moulin](https://80.lv/articles/breakdown-setting-up-a-detailed-windmill-environment-in-3d) a guidé la répartition des planches par fonction. Les liens gardent un fil continu sur la courbe. Pour refaire cette seule banque, employer `--banque verrieres` avec `bati_blender.py` puis le même filtre à la réouverture par `--reprendre`.

Sur copie, les trois modèles ont 22 680, 3 640 et 1 058 triangles. Toutes les pièces rejoignent les appuis. Sous 2,30 m, elles restent à moins de 52 cm de l’axe d’un fût. La suspension la plus basse laisse 3,61 m libres. Le réexport sous Blender 4.5.17 redonne le même GLB à l’octet près. Les douze autres maillages de la banque et les données de pose restent identiques.

Contrôle à 1,67 m sous Godot 4.8, en profil Équilibré à 1 536 × 864 et champ vertical de 68°. La vue depuis (−144,48 m, 4 095,05 m) vers (−142,87 m, 4 061 m), relevée de 0,135 rad, cadre le toit entre les arbres et permet de traverser les deux files en ligne droite. Les 21 allers-retours sur les axes de la galerie, des travées et des arrivées couvrent 1 558,52 m sans heurt ni perte de contact avec le sol. Les vues depuis la passerelle, l’eau et le ciel contrôlent aussi les changements de détail. Les chevrons fins s’effacent au premier changement, les arcs et les cinq suspensions restent visibles jusqu’au suivant.

## Deux passages de la grande margelle

Dans [L064](../cartes/001-v2/donnees/lectures.csv#L65), la rue de la Cité passe sous une arche entre des façades à fenêtres grillagées. L’[épisode 11](../visuel/11.md) montre cette rue entre 18 min 25 s et 19 min, puis un dégagement avec margelle et grand arbre à 20 min 30 s. La ruelle de l’[épisode 1](../visuel/01.md) et [L070](../cartes/001-v2/donnees/lectures.csv#L71) fournissent les repères de hauteur, d’ombre et de maçonnerie. Aucun de ces plans ne fixe une adresse.

Le [dessin V2](../cartes/001-v2/fabrication/cite.cjs#L1131-L1138) propose deux rangées de quatre toits. Deux d’entre eux couvrent la voie radiale nord-est. Sous le toit rouge de 26 × 18 m à (379, 3 009), les volets sont verts. Sous le toit pâle de 33 × 18 m à (311, 3 055), les deux hautes fenêtres du rez-de-chaussée côté arbre ont une croisée de pierre et les volets de l’étage sont rouges. Ces choix et les [arcs obliques](../../outils/plateau/bati_passages.py) reliant les deux piles en L de chaque maison relèvent du projet. Les noms internes `Echoppe0` et `Echoppe1` ne leur attribuent aucun commerce précis.

Le [détail d’encorbellement au mot *Jetty*](https://medieval-carpentry.org.uk/G_to_L.html) a guidé le sens des solives et la pièce diagonale de l’angle libre. Les talons des consoles reprennent l’ordre d’assemblage du [tutoriel de Western Timber Frame](https://www.westerntimberframe.com/diy-pavilion-kit-knee-brace-installation-video-tutorial/). La [méthode de Wang Yifan](https://80.lv/articles/building-a-cozy-sunny-medieval-town-scene-using-custom-modular-assets) a servi à varier les travées en partageant les modules de fenêtres. La charpente est une interprétation visuelle. Refaire la banque par `bati_blender.py --banque ville`, puis rouvrir `Bati-ville.blend` par `--reprendre`.

Chaque pile en L reprend deux rectangles du [plan](../../outils/plateau/bati_plan.py#L359-L366). Les huit appuis, les poses et les 77 autres maillages de la banque restent identiques. La suppression de la seconde passe sur les neuf solives de chaque maison retire 1 008 triangles superposés. On compte désormais 26 490, 4 670 puis 960 triangles à l’est et 28 462, 4 886 puis 1 040 à l’ouest. Toutes les pièces rejoignent leurs appuis. Le réexport sous Blender 4.5.17 redonne le même GLB à l’octet près.

Au-dessus d’une bande de 3,04 m centrée sur la voie, l’intrados laisse au moins 3,84 m libres, variation du sol comprise. À pied, les 23 allers-retours le long des façades et sous les arches couvrent 1 735,62 m sans choc ni perte de contact au sol. Deux vues à 1,67 m dans Godot 4.8 permettent de comparer les consoles et le passage dans les profils Léger et Équilibré à 1 536 × 864 et 68° de champ vertical. Depuis (339 m, 3 018,6 m), regarder vers (344 m, 3 020 m) à l’horizontale. Depuis (346,5 m, 3 051 m), viser le toit pâle à (311 m, 3 055 m) en relevant l’œil de 0,174 rad. Au premier changement de détail, la grille se simplifie et les tuiles en relief s’effacent. Au second, les volets et le vitrage se fondent en un même aplat. Les angles soutenus et l’ouverture de la rue subsistent.

## Les trois entrées du nord

La sortie du [chapitre 3 de SAO 1](../cartes/001-v2/donnees/lectures.csv#L4) reste au nord-ouest vers la prairie et le bois. [D02](../divergences.md#d02) réunit les autres noms. Pour les deux autres portes, [L043 et L044](../cartes/001-v2/donnees/lectures.csv#L44-L45) donnent en anglais une entrée centrale plus imposante et les trois directions, sans cotes. La vérification du japonais reste ouverte pour ces passages de *The Next Day*. Le nom de Rata vient d’un autre récit, voir [D116](../divergences.md#d116). [D114](../divergences.md#d114) rapproche les lacs des prairies du nord-est et les montagnes de la route de Medai.

La plongée de l’[épisode 1](../visuel/01.md) entre 2 min 10 s et 2 min 12 s fournit un motif commun aux trois passages, les deux tours à flèche rousse de part et d’autre de l’axe. L’image ne situe aucune des portes. Le [rempart du dessin V2](../cartes/001-v2/fabrication/cite.cjs#L524-L566) fixe leur position et leur silhouette en plan. Les portes restent traversables à pied dans les deux sens.

En atelier, le [tutoriel d’Antonin Pardon](https://80.lv/articles/breakdown-how-to-create-a-peaceful-fantasy-nature-environment) guide le travail pierre par pierre sur la courbe des arcs. Le [travail de Thanawat Mamak](https://80.lv/articles/building-fantasy-ancient-gateway-in-3d) m’a servi à juger les lignes de moulures à l’échelle de l’œil. J’ai repris de [Jinho Yum](https://80.lv/articles/creating-intricate-filigree-metalwork-patterns-for-a-material-with-substance-3d) l’ordre du dessin des ferrures, du cadre extérieur jusqu’aux petites courbes intérieures. Pour les consoles du nord-est, j’ai regardé la coupe de [tourelle en encorbellement](https://fr.wikisource.org/wiki/Dictionnaire_raisonn%C3%A9_de_l%E2%80%99architecture_fran%C3%A7aise_du_XIe_au_XVIe_si%C3%A8cle/Tourelle) du dictionnaire de Viollet-le-Duc. Les ressauts s’élargissent sous l’anneau haut du tambour et reprennent sa charge depuis la pile décalée, à portée de vue depuis la traverse.

Les portillons de service, les demi-colonnes, la taille des claveaux, les ferrures, l’éclairage et les compositions de draperie sont des inventions de l’atelier. J’ai choisi le rameau et la pointe turquoise à l’ouest pour annoncer les bois, les roseaux et la queue fendue des bannières rouges au nord pour rythmer la grande entrée, les ondulations violettes et le relief de montagne à l’est pour la route des lacs. Ces signes n’attribuent aucune armoirie aux cités. Les vannes visibles depuis le chenal et la voûte sur la route tangente restent une solution aux croisements du plan.

Pour reproduire les volumes, voir [le tracé des tours](../../outils/plateau/bati_enceinte.py), [les baies et les tentures](../../outils/plateau/bati_portes.py) et [la galerie d’eau](../../outils/plateau/bati_vannes.py). Utiliser `--banque enceinte` puis rouvrir `Bati-enceinte.blend` par `--reprendre`. Le réexport sous Blender 4.5.17 redonne le même GLB de 30 885 604 octets. Les neuf maillages des portes passent à 57 912, 14 860 puis 3 722 triangles à l’ouest, 60 560, 15 580 puis 3 922 au nord, 77 137, 22 737 puis 5 986 à l’est. Les 33 autres maillages, les poses de l’ensemble et les 31 appuis restent identiques.

Jusqu’à 2,04 m au-dessus du terrain, les saillies restent à moins de 26 cm des appuis, y compris au pied de la pile décalée. Les tentures restent à plus de 2,50 m du sol. Sur 554 instants espacés d’un quart de seconde, aucune face des tissus ne se retourne à une intensité de vent comprise entre 0 et 1,5. La découpe des triangles du sol et des portes donne une hauteur libre d’au moins 16,43 m sur les 5 m centraux des trois portes et d’au moins 5,46 m sur les 3 m centraux de la traverse orientale.

Sous Godot 4.8, les 29 allers-retours le long des murs et sous les voûtes couvrent 2 936,22 m sans choc ni perte de contact au sol. Pour revoir le premier passage à 1,67 m, viser (−2 106 m, 2 277 m) depuis (−2 193,4 m, 2 227,6 m), œil relevé de 0,212 rad. À l’est, viser (1 799,55 m, 1 980,84 m) depuis (1 807,5 m, 1 982,19 m) en relevant l’œil de 0,241 rad. Comparaison en profils Équilibré et Léger, à 1 536 × 864 et champ vertical de 68°. Lors des trois approches et retraits simulés, chaque porte conserve ses appuis et change deux fois de détail dans chaque sens, sans interruption. Les anneaux de toiture et les grilles se simplifient au premier changement. Au second, les petites consoles et les épis de faîtage disparaissent. Sur les six vues de contrôle, le contour de la porte isolée change sur moins de 1,50 % de la surface couverte par l’une ou l’autre des deux silhouettes superposées, avant les textures et la simplification supplémentaire du moteur.

## L’entrée basse de la tour

La [lecture japonaise d’Aria](../cartes/001-v2/donnees/lectures.csv#L34) donne le fût de 300 m de diamètre et de 100 m de haut tout au nord sur le premier plateau. [D03](../divergences.md#d03) confronte la hauteur à la dalle du deuxième plateau de SAO 1. Le [relevé de l’épisode 2](../visuel/02.md#le-bois-et-la-tour) à 10 min 53 s jusqu’à 11 min 03 s associe une paroi claire, deux battants bruns ornés symétriquement et une paire de feux. La [position de l’entrée au sud](../cartes/001-v2/donnees/reperes.csv#L106-L107) reste celle du projet. Les repères de la salle terminale sont conservés à part dans [D184](../divergences.md#d184).

Le [tutoriel de Sheila Alessandrini](https://80.lv/articles/creating-stylized-mausoleum-from-modular-parts) a servi pour les profils communs à la porte et à la façade, la symétrie du relief et le contrôle de l’échelle des matières en situation. Les pentures et poignées s’inspirent du [relevé technique de Linda Hall](https://www.buildingconservation.com/articles/doors/door_furniture.htm). [ArtisticRender](https://artisticrender.com/rotating-and-flipping-textures-in-blender/) décrit comment changer l’orientation d’une texture par zone directement dans les coordonnées UV pour conserver la rotation à l’export.

Le [modèle de la tour](../../outils/plateau/bati_labyrinthe.py) garde le diamètre de 300 m sur les sommets de ses 72 pans. Les 1 363 assises du parement pâle prennent chacune leur grain et leur teinte. Leur découpe, leurs coordonnées de texture et leurs couleurs se retrouvent à l’identique aux trois distances. Les reliefs des pierres du soubassement et les listels de cuivre se lisent de plus près. Les roses à quatre pointes, les trois pentures de chaque battant, les anneaux bas, les claveaux et les bornes des brasiers sont des choix d’atelier. L’entrée reste fermée et les deux feux gardent leur position et leur silhouette.

La reprise resserre le pied des nervures contre les murs et ancre les garnitures dans les bois et le socle. Le bas enterré du cylindre passe de −4,131 m à −3,98 m pour tenir dans le volume de chargement prévu. Le point haut reste à 100 m.

La [banque `tour`](../../sources/plateau/Bati-tour.blend) contient deux pièces indépendantes à trois niveaux. Les 77 appuis, les 72 points de contact supérieurs à 1 mm près et la position des deux secteurs sont conservés. Le contrôle vérifie la continuité du fond et des jambages sur les neuf combinaisons de détail possibles. Les garnitures dépassent la collision d’au plus 25,5 cm entre le sol et 2,04 m. Le fichier GLB passe de 4 961 768 à 10 953 312 octets. Les trois niveaux comptent 73 362, 25 266 et 11 764 triangles. La dernière vue conserve les quatre cerclages, les douze grands médaillons, la découpe des plaques et les six flammes par foyer. La saillie maximale du dernier niveau rejoint celle du premier, à 151,931 m de l’axe, dans la limite de secteur de 152 m.

La mesure de répétition s’appuie sur six pans répartis à intervalles de 60° à partir de 25° comptés du sud vers l’est. La caméra vise l’axe depuis un rayon de 167 m à 40,50 m de haut. Sur les 384 × 640 pixels centraux, on soustrait à la luminance sa moyenne locale sur 15 × 15 pixels. On cherche ensuite le décalage entre 1,80 et 4,50 m qui reproduit le mieux ce grain. En Équilibré à 1 536 × 864 et 68° de champ vertical, la médiane des six maxima de corrélation normalisée passe de **0,867 à 0,311**. La répétition du grain reste possible sur une même pierre.

Pour comparer les relais sans la forêt, projeter les triangles du fût puis du seuil seuls, à caméra fixe, avant les textures et la simplification éventuelle du moteur. L’écart mesure la part de la silhouette couverte par un seul des deux niveaux dans la surface totale couverte, sur une grille au demi-pixel écran. Les poses ci-dessous sont en mètres V2, œil à 27,47 m d’altitude vers (−83 m, −4 134 m). L’écart ne mesure ni la couleur ni la stabilité de l’ombre.

| Pièce et relais | Œil X · Z | Inclinaison en radians | Avant | Après |
|---|---|---:|---:|---:|
| Fût, proche vers moyen | −81,02048 · −4 069,14 | 0,11267943 | 0,0564 % | 0,0077 % |
| Fût, moyen vers loin | −75,51648 · −3 897,14 | 0,02992350 | 0,2762 % | 0,0056 % |
| Seuil, proche vers moyen | −81,02048 · −4 045,14 | −0,10207964 | 0,0409 % | 0,1869 % |
| Seuil, moyen vers loin | −75,51648 · −3 873,14 | −0,03462020 | 0,5362 % | 0,2123 % |

Le changement du seuil au premier relais est un peu plus marqué avec les reliefs des deux bornes et des claveaux. L’écart du bord supérieur du seuil reste au plus d’un demi-pixel aux deux changements. Au sol, reprendre le sentier depuis (−33,412 m, −4 070,64 m) à 1,67 m au-dessus du terrain, vers (−83 m, −4 134 m), œil relevé de 0,219 rad. En vol oblique sous la dalle, viser l’axe du fût depuis (122,1996 m, −4 099,433 m), altitude 85,44 m et inclinaison de −0,312 rad.

La série de contrôle compte 78 prises Équilibré, dont quatre avec la végétation masquée pour isoler l’entrée, et 13 en Léger. Les 87 allers-retours le long des 72 pans et devant la porte couvrent 2 707,37 m avec le marcheur du jeu, sans choc ni perte de contact au sol. Deux vols aller-retour et 700 positions obliques supplémentaires à l’horizon de 120 m confirment la continuité des deux modèles et des appuis. Le réexport depuis la source Blender redonne le même GLB à l’octet près, sans triangle superposé ni aire nulle.

## Les assemblages des maisons à pans de bois

Le [relevé de l’épisode 11](../visuel/11.md) entre 18 min 25 s et 19 min, puis à 20 min 30 s, rapproche la rue sous l’arche, les fenêtres grillagées et le dégagement de la margelle. [L064](../cartes/001-v2/donnees/lectures.csv#L65) ne donne pas les coordonnées de la rue. [L026](../cartes/001-v2/donnees/lectures.csv#L27) distingue les rues de l’est et les boutiques dans la traduction de la série principale. Le feuillet japonais recoupe la ruelle, sans les numéros de district. Pour les deux bourgs, [L033 et L034](../cartes/001-v2/donnees/lectures.csv#L34-L35) attestent en japonais dans *Aria* la place de Tolbana et la boutique de Medai. Les murs crème et les toits de Tolbana s’inspirent du [deuxième épisode](../visuel/02.md) entre 11 et 18 s. Les détails d’assemblage, la répartition des pignons et leurs motifs appartiennent au projet.

Le [tutoriel de Timber Frame HQ](https://timberframehq.com/fitting-up-a-knee-brace/) recommande d’ajuster une pièce oblique entre deux pièces déjà en place, puis de vérifier les portées avant de percer. Le [croquis de la ville de Sélestat](https://www.selestat.fr/fileadmin/user_upload/VAH/Documents/Patrimoine_b%C3%A2ti/Quai_des_Tanneurs/Depliant_maisons_a_pans_de_bois_selestat.pdf) distingue les goussets au pied des poteaux des aisseliers de tête. La vérification suit la coupe des pièces, y compris les arêtes adoucies, pour contrôler que le centre de chaque bout entre bien dans le bois, le mur ou la tablette. Les entailles intérieures restent implicites. Pour les pignons sur maçonnerie, les profils du [corbeau chez Viollet-le-Duc](https://fr.wikisource.org/wiki/Dictionnaire_raisonn%C3%A9_de_l%E2%80%99architecture_fran%C3%A7aise_du_XIe_au_XVIe_si%C3%A8cle/Corbeau) ont guidé le dessin des joues droites, du nez façonné et de la tablette sous l’entrait. Les deux modèles de jours de grenier près de la margelle adaptent à un cercle les lames inclinées emboîtées dans un cadre décrites dans le [tutoriel de The Barn ToolBox](https://www.barntoolbox.com/gable-vent-construction.htm). Les [étapes de montage d’une équerre par TwoFeetFirst](https://www.twofeetfirst.net/how-to-make-metal-farmhouse-shelf-brackets-with-a-lip/) ont guidé le centrage des têtes de fixation des lanternes de porche et leur retrait par rapport au pli du fer plat.

Dans les rues de la Grande margelle, on trouve le fleuron de bois peint à l’est (`Cite6`), un jour de grenier à cinq lames rouges à l’ouest (`Rue4`) et un second à sept lames brunes au nord-ouest (`Cite2`). Chaque modèle n’apparaît qu’une fois dans un rayon de 65 m autour de la margelle. Le motif se retrouve sur les deux pignons de la maison, puis dans d’autres rues où le même modèle est repris. Les [pignons en débord](../../outils/plateau/bati_maisons.py) reçoivent un entrait de rive avec un retour sous l’enduit. Les [maisons de Tolbana et Medai](../../outils/plateau/bati_bourgs.py) règlent la longueur du gousset sur la travée et la largeur de la baie. Une sablière continue sur cinq poteaux reçoit les chevrons des deux modèles à galerie. Les aisseliers des extrémités raccourcissent avec le débord du toit. Les bracons des balcons s’engagent 52 mm dans la face du mur du rez-de-chaussée, en arrière de la saillie d’étage. Les lanternes de porche des 18 modèles d’habitation des deux bourgs sont fixées plus haut et plus près du mur.

Pour reproduire la passe, limiter les deux commandes Blender ci-dessus aux trois banques avec les options `--banque ville --banque medai --banque vallee`. Le réexport des trois sources éditables restitue les GLB à l’octet près, sans triangle superposé ni aire nulle. Sur 239 modèles, changements de niveau de détail compris, 55 sont repris et les 184 autres gardent tous leurs attributs. La différence totale est de 11 432 triangles et 1 075 668 octets. Les poses, les collisions et les vitrages des maisons sont inchangés. Pour les quatre maisons dont la lanterne latérale donnait le point extrême du modèle, celui-ci rentre de 19,0 à 19,5 cm avant mise à l’échelle.

Pour vérifier les liaisons, évaluer les deux points d’axe des 624 pièces obliques reprises contre les plans des faces des supports. Les 1 248 extrémités ont une marge minimale de 10,5 mm dans le repère du modèle. En situation, les 18 969 couples de pose et de niveau de détail concernés gardent leur place dans les limites du secteur. La garde minimale du bracon, au-dessus du terrain, passe de 2,366 m à 2,628 m sur la maison de Tolbana en (289 m, −3 135 m).

En coordonnées de la carte, à 1,67 m du sol, reprendre le pignon depuis (355,71 m, 3 034 m) vers (366,14 m, 3 034 m), inclinaison de 0,381 rad, puis la rue des boutiques depuis (384,18 m, 3 046,39 m) vers (376 m, 3 042,141 m), inclinaison de 0,406 rad. Pour le bracon le plus bas, viser (287,319 m, −3 130,515 m) depuis (288,780 m, −3 129,886 m), inclinaison de 0,575 rad. Les arrivées latérales ont aussi été examinées depuis 2,06 m de haut. Ces vues ne remplacent pas un essai au casque.

La garde des 64 appliques des 40 maisons se mesure en soustrayant, au sommet le plus bas de chaque triangle, la plus grande hauteur des mailles de terrain sous sa boîte. Le minimum passe de 1,803 m à 2,237 m à Tolbana en (155 m, −3 092 m). Sur le perron à l’étage, la même lampe se mesure depuis le palier à 3,24 m dans le repère du modèle.

La revue comprend 138 prises en Équilibré et 32 en Léger. Trois vols aller-retour sur `Cite6`, `Tol8` et `Med1` ont parcouru les trois niveaux sans absence de maison ni perte de collision. Comme pour la tour, la comparaison des silhouettes porte sur les triangles projetés seuls à caméra fixe. Sur `Cite6`, l’écart de surface rapporté à l’union passe de 0,734 % à 0,724 % au premier changement et de 4,075 % à 4,122 % au second. L’écart maximal du bord supérieur au second reste de quatre pixels à 1 536 × 864.

Sur la copie témoin de cette passe, 80 allers-retours accessibles totalisent 2 856,61 m sans choc ni perte de sol, dont les approches latérales des 17 façades à balcon. Deux sondes supplémentaires vers le nord ont révélé un étranglement antérieur entre le quai et `Tol8` en (212 m, −3 102 m). Le coin nord-est de la collision de la maison en (218,959 m, −3 105,755 m) et le muret à x = 219,555 m laissent 59,6 cm pour les 62 cm de la capsule. Le flanc est accessible depuis le sud sous les deux bracons et le contournement par l’ouest passe de (205,60 m, −3 108,87 m) à (203,88 m, −3 097,45 m). Le changement d’implantation relève de la reprise du quai.


### Rue au bord du pont de Tolbana

La [parcelle V2 E22597](../cartes/001-v2/donnees/implantations.csv) est une extrapolation. Sa largeur de 14 m, sa profondeur de 11 m et son orientation de 8,59° sont conservées. À partir du plan inchangé, la table `QUAIS` de [bati_plan.py](../../outils/plateau/bati_plan.py) décale la maison de 2 m vers l’ouest, à (210 m, −3 102 m). Le petit empilement de caisses près de l’entrée de cour recule de 1,04 m pour dégager le muret. Le quai, les rives, les deux garde-corps et la charpente du pont restent fixes.

Le contrôle compare la nouvelle allée à la rue qui mène à la tour, de l’autre côté de la maison. Les trois décalages de 1,84, 2 et 2,14 m laissent respectivement 1,205, 1,215 et 1,215 m entre l’axe du contrôle et l’obstacle le plus proche côté quai. Côté tour ils laissent 3,20, 3,04 et 2,90 m. Le troisième réduit le passage à l’ouest sans ouvrir davantage l’axe de marche à l’est. La direction retient le deuxième. L’intervalle entre les deux collisions au coin est passé de 0,596 à 2,596 m. La série `--plan` inclut désormais les 189 sondes de `quai-tolbana` parmi les 242 874 échantillons de 107 itinéraires.

## Arrivée sur la grande place

**Choix du 28 décembre 2026.** La promenade commence sur le dallage de la Cité du Départ. SAO 1 donne le cadre de la place et du palais dans les passages japonais relevés pour [L003 et L006](../cartes/001-v2/donnees/lectures.csv). L’horloge et la couleur du portail proviennent ici des traductions relevées pour L016 et L021. Le [relevé de l’épisode 1 de 2012](../visuel/01.md) vers 02 min 10 s renseigne la mise en scène du monument. La direction du regard, la distance et l’écartement des fanaux sont des choix du projet. Le dessin ne prétend pas retrouver les paramètres d’une caméra de l’animé.

| Repère à conserver | Raccord de la promenade |
|---|---|
| `place` et `horloge` dans les [repères V2](../cartes/001-v2/donnees/reperes.csv) | Centre commun en (0, 3 280) m sur la carte, soit (2 834, 3 062) dans le [plan XZ](terrain.md#ce-que-désignent-les-coordonnées) du jeu. |
| Arrivée à pied | X = 2 846, Z = 3 148, à 86,83 m en plan du centre de la tour. À l’arrêt, le relevé sur PC indique une semelle à Y = −0,082 m et l’œil à 1,588 m, soit 1,67 m au-dessus. Le regard monte de 18,56° pour montrer le cadran. |
| Présentation et marche | Sur l’accueil, le décalage de 15° laisse le portail dans la partie libre à droite des boutons. L’entrée rétablit le regard vers l’horloge et l’angle choisi par le joueur. Le [tutoriel 3D de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/introduction_to_3d.html) et la [fiche Camera3D](https://docs.godotengine.org/en/stable/classes/class_camera3d.html) ont servi à distinguer la caméra active et le champ vertical de 65° de la présentation. |
| Décisions à préserver | Garder dégagé le premier pas sur le dallage, entre les mâts, ainsi que l’axe vers la baie sud. Préserver les quatre accès de la tour et les départs de voies autour du parvis. Le portail lumineux est un repère fixe. L’espace intérieur, la cote d’un éventuel seuil traversable et la destination d’un futur transfert restent à déterminer. |
| Révision du plan | Conserver les clés `place` et `horloge` si le monument ou son niveau de détail change. Dans [le jeu](../../jeu/marche.gd), la pose 19 de la série 0.3 sert à la visite. La pose 0 reste celle des comparaisons d’Horunka. Les numéros affichés changent avec les onglets et ne sont pas des clés de sauvegarde. |

Cette fiche applique les [contraintes d’évolution du décor](../strategie-long-terme.md#à-anticiper-dès-maintenant). La visite extérieure et la carte à l’écran n’ajoutent aucun état de progression au monument.

## Jardinières et banquettes

Les premiers plans de la place révélaient trois masses vertes à grandes facettes entre deux rangées de fleurs plates. Monter le réglage de détail conservait ces mêmes silhouettes. Les banquettes et leur décor sont des propositions du projet. Leur fonction est de rythmer la couronne de la grande place sans modifier les axes de marche. Les quatre cadrages privés du joueur ont orienté la reprise des deux faces longues et des abouts. Ils ne servent pas à établir l’aspect de la place dans l’œuvre.

La [banquette double](../../outils/plateau/bati_ville.py) conserve ses deux assises et son appui de 7,128 × 2,432 m en plan. Au-dessus du couronnement en pierre, quatre bacs de 2,918 m entourent une haie basse de onze coussins feuillus. Les feuilles partent de la surface du buisson et se replient autour d’une nervure. Les pointes et les jeunes pousses adoucissent la silhouette. Des hampes inclinées portent les boutons et les corolles. Chaque fleur ouverte a cinq à sept pétales recourbés, parfois sur deux rangées. Un bourrelet de terre et des feuillures en bois relient les pieds aux bacs. Les deux médaillons de chaque face reprennent le bronze et l’émail des ouvrages de la place.

Le [module des bacs](../../outils/plateau/bati_jardinieres.py) sert aussi aux [façades](../../outils/plateau/bati_bourgs.py), aux [murets et aux quais](../../outils/plateau/bati_cours.py). Il distingue la banquette à hauteur de visage des bacs plus petits ou placés à l’étage. Une graine par modèle, position locale et couleur établit la succession des pieds. Les deux premiers niveaux conservent leurs centres. La patine varie avec l’ancrage du mobilier. Le volume de la haie reste continu à distance. Les [notes sur le rendu](../horunka/rendu.md#bacs-de-la-cité-et-des-bourgs-du-plateau) donnent les références techniques.

| Banquette | Triangles par modèle | Détail |
|---|---:|---|
| `Corbeille_0` | 56 400 | Bois, crampons, clous, moulures, médaillons, pousses, boutons et fleurs |
| `Corbeille_1` | 5 914 | Assises, bacs, feuillage réduit, masses colorées aux mêmes emplacements |
| `Corbeille_2` | 409 | Soubassement et profil des onze arbustes |

Reconstruire les banques `monuments`, `vallee` et `medai` avec [la recette Blender du bâti](fabrication.md). Les feuilles et les pétales de ces bacs disposent d’un second UV distinct, de valeur 15 sur les matériaux 46 et 47. Le [matériau partagé](../../jeu/rendu/enduit.gdshader) garde ainsi leur ancrage au bois et réserve la variation de couleur et les nervures aux végétaux concernés.

## Gradins de Tolbana et décor de production

La [contre-lecture de l’épisode 2](../visuel/02.md#deux-décors-de-production-à-rapprocher) confirme les correspondances des décors de production Bamboo avec les gradins puis la salle de la tour. La vérification de la promenade porte sur l’extérieur. Le [dessin des rangées de pierre](../../outils/plateau/bati_plan.py) et [les deux avancées à colonnes](../../outils/plateau/bati_places.py) cadrent déjà la vue depuis l’orchestre. L’image confirme le principe d’ensemble. Le nombre de rangs, le motif du sol et les mesures de la circulation restent des choix du projet. La salle de la tour est hors du trajet.

## De la devanture à la façade du Palais

[L006](../cartes/001-v2/donnees/lectures.csv) retient du passage japonais de SAO 1 le reflet noir et la position du Palais. L066 rapporte la silhouette de l’animé, saison 1 épisode 12, 06 min 50 à 07 min 20. L021 décrit le métal et les flammes bleues *à l’intérieur*, d’après une traduction. Le rappel de ces teintes à l’extérieur relève de l’atelier. L025 distingue les grandes églises de la petite église du district 7. L026 atteste des commerces et d’un magasin d’occasion. Pour L025 et L026 le relevé reste tributaire des traductions et des recoupements japonais disponibles. Les modèles et les motifs suivants sont nos choix. Les plans et les heures de ces détails ne proviennent d’aucun texte de l’œuvre.

- **Horlogerie.** Le [cadran](../../outils/plateau/bati_ciselure.py) du modèle `Rue0` visible sur la parcelle E10923, au-dessus de la porte, présente 60 graduations et 12 chiffres romains. Centre local à X = 0, Y = 5,601 m, rayon 1,097 m. Ses deux aiguilles fixes sont ciselées autour du même pivot aux angles de 2,621 et 0,712 rad. Les montres du comptoir, du panonceau et de l’étal `Occasion` ont leurs propres cuvettes et émaux. Les 83 adresses `Rue0` gardent le même dessin de façade. L’horloge de la place reste indépendante.
- **[Basilique](../../outils/plateau/bati_nef.py).** Sur les deux sites du plan V2, en (−485, 2 800) et (548, 3 370), les quatorze baies latérales de chaque nef gardent leur réservation de 4,223 × 11,415 m dès 6,169 m de haut, avec trois lancettes. Deux assises encadrent chaque roue à huit pétales centrée à 20,449 m. Le calepinage alterne verre bleu, vert, ambre et rubis. L’émail 25 de variante 2,75 utilise U du bord au cœur de chaque pièce pour le joint de plomb filtré. Au soir une partie de la couleur traverse le verre simulé. Le parement intérieur reste fermé.
- **[Palais](../../outils/plateau/bati_pavoisement.py).** Sur l’avant-corps sud, depuis (0, 2 887) en V2, les deux draps de 3,947 × 11,541 m sont fixés par un fourreau aux tringles, à X = ±28 m et Y = 22,87 m. Les broderies suivent les mêmes sommets que l’étoffe. L’ourlet s’écarte des rampes lumineuses. La tête du tissu avance de 82 cm sur ses consoles. Les plaques du fond, les agrafes et les cinq pointes serties par pile prolongent les reflets métalliques.
- **Fanaux.** Le globe d’émail des potences simples et doubles repose entre deux collets de laiton. Les lèvres partagent les mêmes méridiens que le verre, avec un rayon horizontal de 21,3 cm et vertical de 18,1 cm. La couverture garde ses pans et ses joints tombent sur les arêtes. Les tirants reçoivent des axes rivés. Fûts et ancrages restent en place.

### Méthodes consultées avant fabrication

Le tracé par divisions radiales suit le [tutoriel ArtCAM du cadran](https://cnc-info.ru/en/articles/artcam-tutorials-how-to-create-a-clock-face.html). Le [Centre international du vitrail](https://www.centre-vitrail.org/en/the-technique/) décrit la mise au point du carton, les verres colorés et le sertissage. Le [tutoriel de couture du fanion](https://simplysewingmag.com/sewing-patterns/how-to-make-a-fabric-banner) guide le passage de la tringle dans le repli supérieur. Le principe de la révolution d’un profil avec normales lissées reprend le [manuel du modificateur Screw](https://docs.blender.org/manual/en/5.4/modeling/modifiers/generate/screw.html) consulté par extraits. Les profils sont générés en Python pour Blender 4.5.17.

### Fabrication et essai du lot isolé

Utiliser les quatre options `--banque ville --banque verrieres --banque monuments --banque commun` du script `bati_blender.py`. Le lot d’essai reprend les plans existants et conserve les trois relais. Les positions, emprises et collisions restent inchangées. Sur les fanaux à six pans, les couvre-joints sont ramenés sur les arêtes, avec une réduction de la largeur extérieure de 7 à 8 cm par côté au plus près. La vérification des 149 maillages trouve 15 variantes modifiées et 134 identiques. Les quatre sources éditables, vérifiées pour les chemins locaux, redonnent les quatre GLB à l’octet près. Aucune surface dégénérée ni paire de triangles exactement superposés dans le même sens. Sur les trois relais, les ajouts isolés représentent respectivement 43 838, 4 052 et 592 triangles. Les quatre banques augmentent ensemble de 5,55 Mo avant fusion des jardinières.

Les quatre vues PC de contrôle ont été examinées en Équilibré sous Godot 4.8 Forward+, en soirée, à champ de 55°, 1 792 × 920. La seconde inspection de la lanterne a confirmé le raccord de l’anneau inférieur. Cette revue est visuelle. Les mesures de cadence et la validation de la distribution relèvent du jeu assemblé.

## De la galerie aux remises · 0.3.5

Le [relevé de l’épisode 1](../visuel/01.md) donne le rythme des travées de la galerie et l’ambiance du marché. Les ornements, les motifs des verrières et le détail des étals sont des compositions du projet. Les repères et les emprises de la [Cité](../sources/cite-depart.md) restent ceux de la promenade. Les sept reprises du bâti se retrouvent dans le [registre des cadrages](../atelier/feuille-de-route-001.md#finitions-visuelles-en-attente).

- **Arcades, oratoire, serre.** Les [caissons, chapiteaux et rosaces](../../outils/plateau/bati_galerie.py) reprennent le rythme de la travée. La baie ouest de l’oratoire a un tableau en profondeur, une grille et du verre. Le toit de la serre compte davantage de segments. Les ramures et les pots changent d’une travée à l’autre. Les espaces de passage et la fermeture du bâtiment restent en place.
- **Marché et arrière du magasin.** Les [cinq profils de fûts et les cruches](../../outils/plateau/bati_comptoirs.py) gardent le dégagement de la rue. La sortie de service est protégée par un auvent. Les jardinières alternent avec des baies closes ou ouvertes. Les hauteurs des deux seuils et le tour du puits restent réservés.
- **Port des lacs.** Sur le quai, on reconnaît le séchoir à sa menuiserie verte et à ses pièces de tissu. Les avirons et les contreventements marquent l’autre remise. Les deux portes et le passage intermédiaire restent accessibles.
- **Cadran des herbes.** Les index du [cadran](../../outils/plateau/bati_places.py) s’inscrivent dans les voussoirs. Les flèches d’émail différencient les divisions principales. Le seul obstacle reste le pied central. Le couvert herbeux diminue progressivement sur l’anneau.

Les banques ville, monuments, verrières et confins sont éditables dans les quatre fichiers `Bati-*.blend` correspondants. Les [contrôles](essais.md#version-windows-035) portent sur les trois niveaux de détail et les obstacles. Pour préparer les futurs intérieurs, conserver les alignements du magasin avec le puits, la différence de fonction des remises et les deux embrasures de l’oratoire.

### Appui du couchant

Le [plan de l’épisode 1 à 05 min 59 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ01-0359000-prairie-cascade.jpg) de la série 2012, vu directement, montre une verticale sombre en arrière des collines. Le bas disparaît derrière la crête et le haut sort du champ. Le propriétaire retient un pilier de décor. Ni le plan ni le texte consulté pour la [géographie du plateau](../../etages/001.md) ne fixent les coordonnées ou la fonction précise de cet objet.

La [pile](../../outils/plateau/bati_soutien.py) du 001 se dresse en X −1 302 et Z 1 677,9 dans le repère du jeu. L’assise en gradins plonge dans le versant, le fût en pierre grise se termine sous une bague de basalte et des clavettes de bronze marquent le socle à hauteur de marche. Les bases et les retombées s’épaississent par étapes. Le chapiteau s’engage dans la voûte. La nuit tombante, sa silhouette se prolonge dans les bancs de vapeur, par intersection du regard avec la même section dans le monde. Ce prolongement lumineux est un effet de l’air.

Cette création du projet appartient à la banque `confins`. Aucun passage, niveau ou point de voyage supplémentaire. Garder libre la vue depuis la [corniche](terrain.md#la-corniche-au-couchant) et les replis du chemin sous le coteau. Les appuis des autres étages restent dans le [relevé mineur](../atelier/feuille-de-route-001.md#piliers-de-soutènement--backlog-mineur-du-29-décembre-2026).

### Première passe sur la place de l’horloge et le palais de Fer Noir

**Observations du 29 décembre, animé de 2012 fourni.** L’[arrivée devant la coupole](../visuel/01.md) associe au centre le bosquet, le porche et des ouvertures sombres resserrées vers le bas. Le rapprochement se fait sur [l’approche axiale à 01 min 51 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ01-0111000-cite-avenue.jpg), [les arcades de face à 02 min 08 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ01-0128000-cite-arcades.jpg) et [la lumière du soir à 17 min 45 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ01-1065000-cite-retour-lumiere.jpg). La [cour de l’épisode 12 à 06 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ12-0410000-palais-fer-noir-cour-cartouche.jpg) dégage la paire de pointes au-dessus des portiques. Dans la [galerie à 06 min 55 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ12-0415000-palais-galerie-colonnes.jpg), la clarté froide découpe quelques colonnes derrière une balustrade. Les vues montrent les silhouettes et les contrastes. Les distances, les raccords et le fonctionnement des édifices sont des choix du projet.

**Volumes.** Le [beffroi](../../outils/plateau/bati_beffroi.py) reçoit des cadrans à quatre faces, des aiguilles fixes, un carillon ajouré, un bulbe de cuivre, des marches et des incrustations aux portails. L’[horloge vue d’en haut à 11 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ01-0675000-cite-place-couchant.jpg) guide le dôme et les proportions de la caisse. Les [reliefs à l’arrivée, épisode 11 à 16 min 49 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ11-1009000-arrivee-socle-grave.jpg) et le [fût devant les arcades à 16 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ11-1010000-arrivee-monument-arcades.jpg) demandent aussi un repère à hauteur de marche. Les chiffres, le matériau, le dessin du bronze et la hauteur des portails sont interprétés.

Les [arcades](../../outils/plateau/bati_couronne.py) gardent les débouchés routiers et les axes des piliers. Les colonnes fuselées, les balustrades, la clef échancrée et le dessin intérieur suivent le rayon de la place. Le [palais](../../outils/plateau/bati_palais.py) ouvre un hall de surface derrière le [bosquet du parvis](../../outils/plateau/bati_topiaires.py). Une double porte, des colonnes et des rampes remplacent le bloc plein. Préserver la largeur pour une visite future et la vue de profil sur la galerie. La [descente sous le palais](passages.md) reste différée.

**Fabrication.** La lecture de la [révolution d’un profil dans Blender](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html) a servi au choix de l’axe, au raccord du tour et aux sections d’un même objet. Le [travail du biseau](https://docs.blender.org/manual/en/3.0/modeling/meshes/editing/edge/bevel.html) sert à interrompre les arêtes exposées et à doser les segments. Les [profils de construction](../../outils/plateau/profils.py) s’appliquent aux flèches, aux colonnes, aux courbes du beffroi et aux baies. Cintre et voussure partagent les mêmes cotes de vide. Conserver les volumes de collision au niveau du plan des poses, puis refaire les modèles de la banque `monuments` et leurs relais.

**État de la première comparaison.** Dans les prises de vue de jour, le volume de la coupole est trop large. Les pointes et la ligne des arcades se confondent sous certains angles. Le perron et ses abords demandent un rapprochement avec les deux vues de l’épisode 11. Les contrôles d’appui du bâti gardent leur portée technique. La direction maintient la reprise visuelle ouverte.


### Place et galerie du Fer Noir · deuxième comparaison du 29 décembre 2026

**Hypothèse confrontée aux images.** La première coupole couvrait une trop grande partie du ciel. Son demi-diamètre passe de 40,8 à 28 m. Les deux aiguilles principales atteignent 89,3 m sous la voûte, sur un plan plus avancé. Le jeu rassemble 52 travées sur un rayon de 217 m. Quatorze arcs sans nouveaux pieds relient les secteurs au-dessus des rues en ménageant la vue sur le Fer Noir. Le geste se poursuit en marchant vers le buis, puis à droite ou à gauche de son bac pour atteindre le hall. Deux arbres du mail sont replantés latéralement dans le jeu. La floraison et les ombres au sol sont recalculées. La carte et le périmètre de la ville sont conservés.

Le [monument gravé](../../outils/plateau/bati_memorial.py) est posé en retrait, au sud-est du point de prise de vue axial du palais. [Épisode 11 à 16 min 49 s](https://github.com/goldaj/aincrad-visual-references/blob/4958308c20815b0b31b2ded488f7fe3daf43c2f0/etages/001/anime/AJ11-1009000-arrivee-socle-grave.jpg) montre le plateau de pierre, les pointes et les volutes. [Le contrechamp de 16 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/4958308c20815b0b31b2ded488f7fe3daf43c2f0/etages/001/anime/AJ11-1010000-arrivee-monument-arcades.jpg) laisse lire à gauche un fût plus haut. La position retenue, l’identité du monument, la plaque française et les quatre marches de 14,7 cm sont des choix de conception. Les [lettres de l’atelier](../../outils/plateau/lettrage.py) reprennent des noms de la promenade. L’[édition du texte](https://docs.blender.org/manual/en/latest/modeling/texts/editing.html) et les [propriétés de composition](https://docs.blender.org/manual/en/latest/modeling/texts/properties.html) ont servi au centrage, à l’approche et à la conversion du seul contour rempli de la police intégrée de Blender. Le fichier source de la recette conserve les lignes éditables. La gravure, les accents et l’envers clair restent sur le panneau incliné. L’accès repose sur le plan continu des nez de marche, comme au perron de Tolbana. Garder libre le passage entre les pointes et le recul de lecture.

**Fabrication et essai.** Le [Fer Noir](../../outils/plateau/bati_palais.py) possède sa propre banque `palais`. Refaire aussi `monuments` avec [la recette du bâti](../../outils/plateau/bati_blender.py). Le [voile de la place](../../jeu/plateau/forum.gdshader) emploie la normale de la surface vue et le rayon de chaque œil pour le liseré des métaux. Le [tutoriel Godot sur les matériaux visuels](https://docs.godotengine.org/en/stable/tutorials/shaders/visual_shaders.html) a servi au choix du terme de Fresnel et de la pente du reflet. La [profondeur inverse](https://docs.godotengine.org/en/stable/tutorials/shaders/advanced_postprocessing.html) sert au [repérage dans la scène](../../jeu/plateau/atmosphere.gdshaderinc). Les sources extérieures décrivent une méthode technique. Les dimensions et les couleurs proviennent des choix locaux.

La vérification du 001 conserve 107 trajets pour 242 874 positions et une marge minimale de 1,215 m du centre de la voie au premier appui. Le contrôle complémentaire du [placement à pied](../../outils/plateau/points_de_vue.gd) avec `--vues=dome_du_palais,buis_du_palais,salle_fer,stele_oblique,parvis_fer_soir,pied_du_portail --stele` retrouve les six emplacements, la montée, la descente et le retour. Le contrôle des triangles a révélé quatre piles de coin émises depuis leurs deux côtés. Une seule face de la tour porte désormais chaque pile. Le beffroi garde ses quatre cadrans ronds et un lanternon ouvert. Ces vérifications portent sur la géométrie et les appuis.

**Retour de direction.** Les captures en jeu à 55°, 1 600 × 900 et profil Équilibré restent des témoins de travail. Après envoi des paires [place à 02 min 08 s](https://github.com/goldaj/aincrad-visual-references/blob/4958308c20815b0b31b2ded488f7fe3daf43c2f0/etages/001/anime/AJ01-0128000-cite-arcades.jpg) et [allée à 01 min 51 s](https://github.com/goldaj/aincrad-visual-references/blob/4958308c20815b0b31b2ded488f7fe3daf43c2f0/etages/001/anime/AJ01-0111000-cite-avenue.jpg) de l’épisode 1, le propriétaire a signalé des différences importantes. Reprendre le profil des coupoles et des baies, la taille et la matière des piles, la végétation et la lecture du sol aux deux angles avant de statuer sur la reconnaissance. La lumière rouge du [plan de 13 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/4958308c20815b0b31b2ded488f7fe3daf43c2f0/etages/001/anime/AJ01-0795000-cite-annonce-rouge.jpg) est circonstancielle.

### Place et galerie · nouvelle lecture après le retour du propriétaire

**Question.** Retrouve-t-on la même succession de volumes en descendant de la vue générale jusque sous les portiques, puis en entrant dans la cour à hauteur d’œil ? Les deux anciennes prises laissaient un vide au-dessus de l’ogive, des plantes suspendues devant le passage et un sol presque blanc au premier plan. La comparaison suivante prend les deux angles ensemble.

- Sur [AJ01 · 02 min 08 s](https://github.com/goldaj/aincrad-visual-references/blob/cc8fe2ec33794a4b000b0ec83b8c87ffd9ad1a86/etages/001/anime/AJ01-0128000-cite-arcades.jpg), les deux aiguilles encadrent une grande coupole derrière un lanternon plus bas. Sur [AJ12 · 06 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/cc8fe2ec33794a4b000b0ec83b8c87ffd9ad1a86/etages/001/anime/AJ12-0410000-palais-fer-noir-cour-cartouche.jpg), le volume du porche se détache devant elle. Le [narthex](../../outils/plateau/bati_narthex.py) réunit une verrière rayonnante, quatre couvertures latérales de tailles différentes et le petit dôme dans l’axe. Les aiguilles principales atteignent 89,30 m. Le rayon du grand dôme passe à 29,61 m. La clef du porche descend à 27,3 m. Les rayons, hauteurs, charpentes, retours et couronnements sont des cotes de travail. Le faisceau blanc accompagne le métal et s’efface derrière la pierre.
- Sur [AJ01 · 01 min 51 s](https://github.com/goldaj/aincrad-visual-references/blob/cc8fe2ec33794a4b000b0ec83b8c87ffd9ad1a86/etages/001/anime/AJ01-0111000-cite-avenue.jpg), la ligne des socles, la silhouette de l’arbuste jusqu’au bac et les assises courbes des dalles conditionnent la reconnaissance à pied. Le parterre circulaire s’interrompt avant la percée axiale. Les deux files de piles, le soubassement de bronze, les ifs, les plantes retombantes et le buis ramifié sont en volume. L’appareil de l’arcade supérieure et les lignes du sol suivent le centre du mail. Les couleurs varient aussi avec l’exposition. Les ombres latérales restent plus claires que sur le dessin.
- Sur [AJ12 · 06 min 55 s](https://github.com/goldaj/aincrad-visual-references/blob/cc8fe2ec33794a4b000b0ec83b8c87ffd9ad1a86/etages/001/anime/AJ12-0415000-palais-galerie-colonnes.jpg), deux rangées de colonnes sous l’ombre de la galerie se lisent derrière la balustrade. Les fonds et les dispositions hors champ restent interprétés. Le seuil du souterrain [reste au carnet des passages](passages.md).
- Les deux niveaux du monument d’arrivée se lisent à quelques pas de cet axe. Sur [AJ11 · 16 min 49 s](https://github.com/goldaj/aincrad-visual-references/blob/cc8fe2ec33794a4b000b0ec83b8c87ffd9ad1a86/etages/001/anime/AJ11-1009000-arrivee-socle-grave.jpg), les palmes occupent les côtés du palier. Le générateur les aplatit après le tracé cubique pour obtenir un relief à large arête. Les pinacles sont amincis, avec leurs appuis correspondants. Sur [AJ11 · 16 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/cc8fe2ec33794a4b000b0ec83b8c87ffd9ad1a86/etages/001/anime/AJ11-1010000-arrivee-monument-arcades.jpg), la flèche du Fer Noir et les arcades doivent apparaître derrière le fût. La plongée sur la gravure et la contre-plongée donnent des lignes de fuite plus marquées que sur les dessins.

**Lecture critique du témoin à 1 600 × 900.** Comparer le rendu Équilibré à 55° avec l’image originale, avec le décentrement de la reprise à 31 % pour l’allée sur la grille de 960 × 540 du [comparateur](../../outils/plateau/rapprocher.py). Les fenêtres de [nuances](../../outils/plateau/nuances.py) portent sur le même cadre dans les deux images complètes. On lit la médiane des trois canaux de chaque fenêtre et l’écart type de luminance codée sur 255. Les mesures colorimétriques ne mesurent ni la géométrie ni l’agrément. Le cadrage a lui-même changé, la correction porte sur la vue entière.

| Allée de l’épisode 1 · rectangle x, y, x₂, y₂ | Animé | Essai signalé | Reprise |
|---|---|---|---|
| Bronze · 69,185,158,246 | 124 125 99 · 39 | 82 84 59 · 45 | 119 115 91 · 43 |
| Dallage central · 295,354,646,534 | 179 197 175 · 22 | 216 224 211 · 12 | 174 188 173 · 18 |
| Feuillage · 451,138,509,196 | 95 138 70 · 31 | 117 171 74 · 54 | 111 150 73 · 29 |
| Ombre à gauche · 0,387,145,535 | 118 126 122 · 32 | 215 223 210 · 12 | 127 143 126 · 27 |

La quatrième ligne montre un écart encore visible. L’examen doit aussi porter sur l’épaisseur des retours, le fût voisin, le brillant du grand dôme et sur l’accès à l’intérieur de la galerie. Les couvertures sont celles d’un lieu explorable vide de personnages. Les silhouettes de joueurs et les effets qu’ils produisent ne servent ni de remplissage ni de masque.

### Cuivre au soir et prise de vue d’architecture

Sur [AJ01 · 11 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/b38e90c77f993fae5f0ab62bba7cd6f18d47e0d5/etages/001/anime/AJ01-0675000-cite-place-couchant.jpg), le rang de fûts suit le cercle du mail. Le [beffroi](../../outils/plateau/bati_beffroi.py) garde le même perron sur ses quatre faces. Six luminaires se répartissent à 151,61 m du centre. Leurs ombres sont portées vers le côté gauche de la vue. La réduction du pied au sommet est progressive. Un pan de pierre masquait les filets et la ceinture intermédiaire du fût. Il prend maintenant appui sur la naissance de la partie droite. La nouvelle plongée laisse voir le toit, le lanternon, la cloche, les aiguilles et les panneaux jusqu’en bas de l’image. Le cercle du cadran se raccourcit davantage qu’en dessin. Le passage au niveau du sol et le retour en vol restent possibles.

[AJ01 · 13 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/b38e90c77f993fae5f0ab62bba7cd6f18d47e0d5/etages/001/anime/AJ01-0795000-cite-annonce-rouge.jpg) montre le front rouge d’une marche incurvée et ses dalles au pied de la pile. Sept terrasses suivent la courbe au nord de la place. La hauteur du ressaut est voisine de 15 cm. Le réglage du soir à 85 % évoque localement le bain de lumière de l’annonce. À 100 %, [AJ01 · 17 min 45 s](https://github.com/goldaj/aincrad-visual-references/blob/b38e90c77f993fae5f0ab62bba7cd6f18d47e0d5/etages/001/anime/AJ01-1065000-cite-retour-lumiere.jpg) sert à retrouver la lumière sur le Fer Noir depuis l’axe de l’allée. Le ciel s’éclaircit à l’est et les deux moitiés des arcades ont des expositions différentes. L’éclat se resserre autour de la petite coupole. Les percées sur les rues restent ouvertes. Les teintes et la variation autour de 85 % sont un choix d’ambiance sans heure imposée au reste du plateau.

**Prises et contre-épreuves.** La [perspective à décentrement](../../outils/plateau/objectif.gd) et le [contrôle de visée](../../outils/plateau/viser.gd) servent aussi pour les futures constructions. Le guide de [transformation des axes](https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html) a servi à déduire le cap et la pente de la direction de vue. Avec la [projection décentrée de Camera3D](https://docs.godotengine.org/en/stable/classes/class_camera3d.html#class-camera3d-method-set-frustum), on peut redresser les fuyantes sans déplacer l’œil ou incliner le monument. Le cadrage est calculé dans la caméra 3D pendant le rendu. Le contrôle reprojette le point central et deux repères d’aplomb. Les angles sont spécifiques à l’outil de visite. Un champ de 12° sur le palier correspond à un téléobjectif de détail hors des réglages habituels de la promenade. Garder les vues ordinaires à 55° et un déplacement latéral en regard du plan décentré, notamment la lecture de la plaque depuis les marches et le passage au pied de l’horloge.

**Résultats du 29 décembre.** Le contrôle dédié de la promenade sur le 001 conserve 107 trajets, 242 874 positions et une marge minimale de 1,215 m du centre de la voie au premier appui. Les 467 maillages des trois niveaux et les 17 225 poses passent le contrôle des lots. Les fichiers de plantation et d’ombre ont été recalculés. Le contrôle ciblé à pied donne 17 sondes réussies sur les approches et deux déplacements dans chaque sens sur les marches. Une seconde série couvre les cinq cadrages à pied de la place, trois dans l’ouest, les deux escaliers dans les deux sens et le retour, soit 13 sondes réussies. Les images sont prises en PC Équilibré à 1 600 × 900. Le résultat ne préjuge ni du coût en Ultra ou Max, ni de la réalité virtuelle, ni de l’acceptation visuelle du propriétaire.
