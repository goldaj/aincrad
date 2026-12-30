# Couvert végétal et sols du plateau 001

[Production des extérieurs](README.md) · [Données et filiations de la carte](../cartes/001-v2/donnees/README.md) · [Raccord d’Horunka](../horunka/secteurs.md) · [Réglages de visibilité](../atelier/portees-de-rendu.md)

## Intentions et références

La promenade part du village et du bois. Au coude du sud, deux groupes laissent une ouverture sur les champs. Un hêtre au tronc clair marque le retour. Au nord du village, la lumière descend entre les racines et les hautes herbes. Les arbres se resserrent au seuil de la grotte, puis s’arrêtent sur une courte bande de prairie. Plus loin, les silhouettes du marais, des coteaux et des hauts se distinguent dès le survol.

Les repères L ci-dessous renvoient aux [lectures de la V2](../cartes/001-v2/donnees/lectures.csv) et à leur [registre de sources](../../donnees/sources.csv). La fabrication reprend les relevés de l’atlas. Les originaux n’ont pas fait l’objet d’une nouvelle lecture au cours de cette modélisation. Le statut « japonais » renvoie à un passage consulté pour l’atlas. La série principale de SAO demeure prioritaire, y compris pour l’étendue de la ville au sud. La proportion d’un cinquième reste une indication traduite. L’emplacement précis des plantes, les essences, leur taille et leur palette sont des choix du projet.

| Secteur | Indication disponible | Interprétation en volume |
| --- | --- | --- |
| Ouest et abord du village | SAO 1 en japonais, L001 et L003. Grande prairie, puis bois profond. Herbe roussissante en fin de journée. SAO 8, L056, illustration en édition traduite. Fûts pâles devant les ombres bleues. [Animé de 2012, épisode 1](https://www.swordart-online.net/aincrad/story/?id=ep01) à 03:19–03:30 et 05:58–06:45, L059. Deux vues du terrain ouest, sans continuité spatiale établie. | Fétuques, hautes canches et vagues de fleurs dans la prairie. Hêtres, trembles, chênes et bouleaux avec des trouées aux approches des chemins. Un sol plus sombre sous la futaie. |
| Sortie nord et grotte | L047 et L048, récit annexe en traduction anglaise. Verger près du village, couvert sombre, herbes hautes et racines, moins de 20 m de prairie au seuil. | Conserver le verger du village. Charmes, ormes et noisetiers en remontant. Les quatre feuillus de la [composition V2](../cartes/001-v2/fabrication/sites.cjs#L626) sont à 9 et 14 m de part et d’autre de l’axe, à 19 et 22 m de la paroi. L’avant-plan reste ouvert sur 15,8 à 19 m. |
| Bois de la tour | L035, *Aria* en japonais. Vieux arbres moussus, ronces fleuries et clairière de 7 à 8 m. [Épisode 2](https://www.swordart-online.net/aincrad/story/?id=ep02) à 10:21–10:53, L062. Grands fûts et lumière jaune-vert. | Frênes et rouvres de forte section. La mousse dorée suit l’écorce et se concentre vers le pied. Couronne de ronces autour d’une clairière herbeuse de 7,5 m de dessin. |
| Rata, lacs, vallées et hauts | L032, *Aria* en japonais, région lacustre au nord-est. L044, L046 et L051, récits annexes traduits en anglais. Herbages, marais, escarpement et vallées vertes. | Massettes, iris et laîches dans les fonds humides, saules et aulnes au bord des lacs. Aubépines et tilleuls dans la vallée. Mêlèzes, pins et sapins aux étages rocheux, avec bruyères et genêts dans les clairières. |
| Vallon de Tolbana | L051, *The Seventh Day* en traduction anglaise. Pont suspendu entre deux groupes de maisons. Le passage ne donne ni dimensions ni description du fond. Le [repère pont-tol](../cartes/001-v2/donnees/reperes.csv) propose un creux sec planté et un tablier de 46 m. | Les [arbres de l’ouest et les affleurements de l’est](../cartes/001-v2/fabrication/sites.cjs#L348) suivent la [coupe du vallon](../cartes/001-v2/fabrication/relief.cjs#L248). Noisetiers en cépée, aubépines fleuries, érables, tilleuls, genêts et bruyères laissent apparaître les porches et les moulins. |
| Place de Tolbana | L061, [épisode 2](https://www.swordart-online.net/aincrad/story/?id=ep02) à 00:16. L’image associe à la fontaine une pelouse bordée, un arbre, des buissons et des tables. Le détail de la [V2](../cartes/001-v2/fabrication/sites.cjs#L420) propose un arbre et quatre massifs. | Tilleul de 13,60 m à l’emplacement exact du [registre des implantations](../cartes/001-v2/donnees/implantations.csv) en (193,20, −3 074,65). Les massifs les plus proches du pont se décalent vers la fontaine pour conserver les dégagements. Le gazon est scindé en deux lits pour préserver le passage pavé vers le col. |
| Rive des Sources | L059 et L068, [épisode 1](https://www.swordart-online.net/aincrad/story/?id=ep01) à 05:58–06:01. Tables amincies portant des bois, chute et petit arc coloré dans l’embrun. Le [repère table](../cartes/001-v2/donnees/reperes.csv) donne une vue possible. | La [position du bassin](../../outils/plateau/escales.py) et son couvert sont propres au projet. Depuis le sud, deux bosquets et un aulne isolé cadrent la chute. Galets, schistes et granite coupent la courbe au ras de l’eau. Les massettes et les iris restent sur les côtés. |
| Cité et est 7 | L006 et L007, SAO 1 et SAO 2 en japonais. Alignements d’arbres, voûte de branches, teinte automnale et fruits jaunes en hauteur. L016 et L018, passages traduits sur la place fleurie et le parc. | Alignements tirés du registre urbain. Les [branches du quartier est 7](#haie-des-fruitiers-et-jardins-de-la-cité) relient les mirabelliers par-dessus les pavés. La [couronne fleurie de la place](../cartes/001-v2/fabrication/cite.cjs#L698) reprend les douze arcs dessinés à 141 m du centre. Leurs bordures basses s’interrompent aux passages. Les bancs relèvent du bâti. |
| Rēzeru | L099 et L100, *Memorable Song* du film Progressive, traduction chinoise de lecteurs. Pente dénudée et petit parvis. Référence complémentaire à l’endroit retenu sur la V2. | Terrains ocre et herbe raréfiée en approchant du village. Aucune plantation dans le disque de 148 m autour de son centre. |

Les [propositions des lecteurs](../../donnees/propositions_fans.csv) participent à la géographie reprise de l’atlas. Les apports de [gingadude15 sur World Anvil](https://www.worldanvil.com/w/aincrad-gingadude15/map/82673267-15c6-4811-ad09-5b3aba48e55f) concernent les abords du lac et d’Horunka (F003 et F004). La carte de [SAOP sur Atwiki](https://w.atwiki.jp/saop/pages/13.html) éclaire l’ordre des trois passages de la falaise (F001). Ces contributions ne déterminent aucune espèce.

## Prairie et bois de la tour

**Prairie de l’ouest.** La [vue de jour à 03 min 19 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ01-0199000-prairie-ouest.jpg) et la [sortie au couchant à 21 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ01-1275000-prairie-sortie.jpg) de l’épisode 1 de 2012 montrent l’ouverture du champ, une bordure très fleurie au premier plan puis des tapis lumineux sous les îles. Le vert vif du jour laisse place aux reflets ambrés du soir. Les [nouvelles plantations](../../outils/plateau/flore_prairie.py) composent des haies de noisetier et d’aubépine, des groupes de pins, mélèzes et sapins plus à l’ouest, et une ceinture d’aulnes et de saules ouverte vers le sud du bassin. Les espèces, le raccord de la sente et la distance entre les plans sont des interprétations. Garder praticables les abords du repère `prairie` et la vue vers les [hauteurs](terrain.md#la-corniche-au-couchant).

**Bois de la tour.** [Épisode 2 de 2012, 10 min 21 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ02-0621000-bois-cartouche.jpg). Le carton japonais situe ce bois sur le premier plateau. Des fûts très rapprochés encadrent une ouverture jaune-vert au-dessus des feuilles basses. La situation dans ce coude du chemin de la tour est celle du projet. Les mousses restent plus froides à l’ombre qu’en pleine lumière. Les frondes, les repousses et les puits de jour occupent la bordure du sentier. La [clairière évoquée dans Aria](../../etages/001.md) est une trouée distincte, conservée plus au nord.

**Essai du 29 décembre 2026.** Sur le chemin à hauteur d’œil en Équilibré à 68°, la première mise en place de frênes, rouvres et nombreux jeunes arbres de plein développement sur le même carré donne une belle profondeur mais des rayons surexposés. Au même repère `sylve`, le compteur de rendu passe de 6,62 à 30,67 millions de primitives. À `ombrelles`, il passe de 6,28 à 30,40 millions. Peut-on garder la trouée, le cadre des fûts et les taches de fougères en remplaçant les jeunes couronnes par des rejets de sous-bois spécifiques ? Rejeter une solution qui expose de nouveau le sol nu, obstrue le passage, réduit une portée du joueur ou conserve plus de la moitié de cette première charge sur ces deux vues. Relire le compteur après stabilisation avec le même matériel et les mêmes poses. Ce compteur inclut les passes de rendu, il ne mesure ni les images par seconde ni l’usage de la carte graphique.

**Résultat.** La [pépinière](../../outils/plateau/rejets_blender.py) comprend une myrtille étalée, un troène à feuilles étroites et les frondes ondulées de la fougère scolopendre. Conserver les anciens indices et ajouter ceux de ces trois plantes à la fin de `SOL`. Deux représentations par plante, six nouveaux maillages et 3 782 triangles source supplémentaires. Les positions des sommets et les nombres de triangles des 65 maillages précédents sont identiques dans les deux GLB. Les [groupes](../../outils/plateau/flore_trouee.py) emploient 117 arbres de structure au lieu de 419 et des rejets traversables. Les deux vues redescendent respectivement à **11,18 et 10,87 millions** de primitives en 1 280 × 720, avec 15 images de stabilisation. La seconde lecture conserve les deux fûts de premier plan, l’ouverture au-dessus du sentier et les contre-jours dans la végétation basse. Un avertissement isolé de libération d’objet à la sortie du premier essai n’est pas réapparu à la reprise avec le diagnostic détaillé. La cause n’est pas établie.

**Lumière.** Les [rais dans les feuillages](../../jeu/plateau/trouees.gd) et le pollen sont groupés par clairière. Chaque [volume](../../jeu/plateau/clairiere.gdshader) s’aligne sur le soleil du jeu et borne son intégrale au premier obstacle opaque en reconstruisant la profondeur selon le [tutoriel Godot sur la projection inverse](https://docs.godotengine.org/en/latest/tutorials/shaders/advanced_postprocessing.html). Ce sont des trouées composées, avec les limites d’une estimation de lumière. Aucune modification du ciel ni de l’éclairage général. La [mise en commun des instances](https://docs.godotengine.org/en/stable/classes/class_multimesh.html) conserve l’origine de chaque tache et la graine du pollen. Les volumes locaux quittent la scène quand le joueur s’éloigne. Vérifier `ombrelles` en entrant depuis le repère `sylve` et le retour vers la piste. La couleur des jeunes pousses, les mouvements des grains et les positions exactes des rais sont des interprétations.

## Fabriquer les formes

Les cinq planches [Blender](../../sources/plateau/) gardent les sujets séparés, les couleurs des sommets et les variantes de distance. La pépinière compte **123 maillages et 1 044 415 triangles source**. Les [paramètres de croissance](../../outils/plateau/flore_especes.py) séparent les choix d’essence, de port et de nuance du [générateur de maillages](../../outils/plateau/flore_blender.py). La graine des branches est commune aux différentes distances d’un sujet.

- `bocage`, `sylve`, `rives` et `parcs` contiennent vingt essences déclinées en trois niveaux, puis deux grands types de cimes pour les lointains, chacun en version normale et en silhouette pour les vues à plusieurs kilomètres. Un rayon de houppier du plan vaut une unité locale du modèle. La hauteur de l’essence intervient séparément. La géométrie complète emploie des fûts, des contreforts, des rameaux et des bouquets en volume. Loin du pied, des ramures découpées allègent la couronne.
- `sol` regroupe vingt-cinq formes à deux niveaux, dont quatre pierres, les fourrés, les troncs tombés, les fleurs, les bordures et la pelouse de la fontaine, les bouquets des prés et le rameau de la voûte fruitière. Quatre familles de graminées et de capitules ont chacune deux variantes. Une touffe supplémentaire prend le relais dans les prés lointains.
- Chaque objet exporté a son pied à l’origine et une seule surface. Le canal `Patine` donne la couleur linéaire. Les UV portent le fil de l’écorce et des limbes. Le premier axe de `UV2` distingue le tronc (5), le fruit (10), les groupes de ramures (11 et 30 à 33), le minéral (28), la mousse (29), le limbe (46) et le pétale (47). Sur le bois, le second axe distingue le collet et les racines qui épousent la pente. La valeur 3 du limbe identifie les feuilles incurvées des fruitiers.
- La [matière proche](../../jeu/plateau/flore_vive.gdshader) reprend les textures d’Horunka et les [crédits des surfaces](../../sources/horunka/surfaces.json). La mousse mêle trois projections pour éviter les zébrures sur les racines. Le minéral reprend le principe de la [projection triplanaire](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html#triplanar-mapping) sur les faces obliques. Les terrasses suspendues réutilisent les arbres avec une matière indépendante dont le paramètre `suspendu` désactive le recalage des racines sur le plateau inférieur. Les [brins](../../jeu/plateau/flore_brins.gdshader), les branches et les fruits plient au même vent. Les brins fléchissent aussi au passage du marcheur. Leurs taches de densité et de couleur sont partagées avec le [sol](../../jeu/plateau/flore_pays.gdshaderinc).

### Tutoriels consultés pour ces choix

La répartition des valeurs entre dessus et dessous du feuillage s’appuie sur [Anime Foliage Pipeline de Trung Duy Nguyen](https://trungduyng.substack.com/p/tutorial-blender-anime-foliage-pipeline). Le volume demeure indépendant de l’orientation de l’œil. Les études de [paysage stylisé](https://80.lv/articles/breakdown-how-to-create-a-peaceful-fantasy-nature-environment) et de [vallée rocheuse](https://80.lv/articles/breakdown-stylized-fantasy-valley-where-elves-live) ont guidé l’asymétrie des frondaisons, les groupes d’herbes et la répartition des lichens.

Pour les herbages, l’étude de [David Holland sur les prairies stylisées](https://80.lv/articles/meadows-creating-stylized-nature-in-ue4) a guidé le partage des grandes variations de couleur du sol et des brins de graminées. L’exercice de [Nikolas Volchenko sur la sculpture des pierres](https://80.lv/articles/stylized-cave-sculpting-rocks-and-setting-up-a-master-material-in-ue4) a inspiré le travail de la silhouette, puis des cassures du schiste, avant le grain et la mousse. Les modèles et les matières sont propres au projet.

L’exercice du manuel Blender sur la [coupe et le déplacement de boucles](https://docs.blender.org/manual/id/5.0/modeling/meshes/editing/edge/loopcut_slide.html), consulté en extrait, a servi à la reprise de la digitale. Un anneau de sommets à la base de chaque pétiole et pédoncule permet à la tige de suivre la même courbe que ses attaches sous le vent. Un calice rejoint les pétales et un bouton termine la hampe.

La reprise des massettes s’appuie sur deux extraits du manuel Blender. L’[exercice de révolution d’un profil](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html) a guidé le choix de l’axe, le raccord des anneaux sur un tour et le sens des faces. Le [guide de lissage](https://docs.blender.org/manual/en/5.1/scene_layout/object/editing/shading.html) distingue la courbure du contour de celle de l’éclairage. Les anneaux resserrés arrondissent donc les deux extrémités, tandis que des normales continues adoucissent la lumière. La [fiche botanique sur *Typha latifolia*](https://plants.ces.ncsu.edu/plants/typha-latifolia/) de NC State Extension, consultée en ligne, inspire l’épi cylindrique brun et l’axe plus clair qui le dépasse après la floraison. L’espèce, ses couleurs et ses dimensions relèvent de l’interprétation du projet pour les fonds humides.

Dans la documentation de Godot, les guides sur les [MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) et les [plages de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) ont servi au regroupement des instances. L’[animation des sommets](https://docs.godotengine.org/en/stable/tutorials/performance/vertex_animation/animating_thousands_of_fish.html), le [premier matériau 3D](https://docs.godotengine.org/en/stable/tutorials/shaders/your_first_shader/your_first_3d_shader.html) et la [référence spatiale](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) ont servi au vent, aux masques et aux paramètres par pied. La séparation entre lecture et montage suit les [précautions sur les traitements parallèles](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html).

## Implanter après le relief et le bâti

Le [semis](../../outils/plateau/flore.py) lit les 450 046 couronnes de la [forêt de fond](../cartes/001-v2/donnees/foret.csv.gz) et les 6 412 arbres des [implantations](../cartes/001-v2/donnees/implantations.csv). Ces effectifs précèdent les exclusions. Des compositions passent en premier pour préserver les vues choisies. Les poses suivantes sont déterminées par les coordonnées des sujets et des groupes irréguliers. La hauteur, l’orientation et la largeur du houppier changent indépendamment. Les rives, les abords des ponts, les fourrés et les îlots de prairie se placent ensuite d’après les champs d’eau, de chemin et de bois du terrain réel.

Dans le repère du jeu en mètres, X vaut l’est du dessin augmenté de 2 834, Z vaut le sud diminué de 218, Y donne l’altitude. La grille de relief de 4 097 × 4 097 sommets a son origine en (−2 240, −5 280) et un pas de 2,5 m. Le [calcul de l’appui](../../jeu/plateau/flore_relief.gdshaderinc) suit les triangles réels, séparés par la diagonale nord-est / sud-ouest. L’interpolation bilinéaire est réservée aux densités du masque.

- Les [plantations du village](../horunka/secteurs.md) gardent la main à moins de 335 m de l’origine locale. Le calcul du seuil inclut l’altitude des arbres. Pour les pierres et les herbes, il s’effectue au sol. Les deux nappes de brins se relaient progressivement entre 322 et 335 m.
- Écarter les pieds des plantations de l’eau, des chemins, des bâtiments et des ouvrages. Quelques pierres du bassin irisé avancent dans les premiers mètres de l’eau. Les tabliers gardent chacun 5 m dégagés de chaque côté et à chaque bout. Au pied d’une paroi ou d’une ruine, la distance à la tangente de l’ellipse orientée réserve la place du tronc. La couronne peut surplomber le bloc.
- Les troncs et les grosses pierres ont un cylindre physique sur la couche 2. Le rayon du tronc vient du collet de l’essence. Les pierres de facteur d’échelle inférieur à 0,51 et les petites plantes restent franchissables. Les racines, branches, feuilles et couronnes ne portent aucune collision indépendante.
- La clairière de la tour reste tondue au centre. Les deux bordures de chaque plate-bande de la Cité montent à 8 cm. Les fleurs sont posées 6,1 cm au-dessus du terrain, sur le lit de terre.
- À Tolbana, le tilleul retrouve sa place à 1,80 m de la découpe des dalles. Les deux pelouses mesurent 6,68 et 12 m de large sur 15,96 m. Leur bord en biseau atteint 7,7 cm, l’herbe 5,9 cm. Elles laissent 4,80 m de dalles entre les deux. Les 454 groupes de fragon, ronces, genêts, bruyères et fleurs restent franchissables. La fontaine et le banc relèvent du bâti.

### Les sept paysages de la reprise du 28 décembre 2026

Les lectures L032, L044, L046 et L051 fixent les grandes familles de paysages. Les [repères V2](../cartes/001-v2/donnees/reperes.csv) situent les voies. Les mises en scène de la prairie, de la vallée et des coteaux sont des choix du projet. Les repères du tableau sont les coordonnées du jeu pour reprendre les vues à hauteur d’œil. La [recette des prés](../../outils/plateau/flore_prairies.py) travaille en coordonnées de la V2, en amont de la translation.

| Lieu | X · Z du jeu, en mètres | Parti retenu et point à contrôler |
| --- | --- | --- |
| Plaine de Rata | 2 590 · 602 | Avoines blondes en vagues et ombelles ivoire des achillées. Une petite cépée laisse l’horizon dégagé. |
| Passage des joncs | 2 555,4 · −295,8 | Premier rideau de saules sur la gauche. Linaigrettes et iris à l’approche du platelage. |
| Marais de Rata | 2 423,04 · −530 | La roselière s’ouvre sur le canyon. Le groupe de saules passe au second plan sur l’autre rive. |
| Col des trois voies | 2 944,6 · −2 600,7 | Un chêne en retrait sur la droite et des genêts plus bas au pied du col laissent voir la vallée. |
| Pâturages de l’est | 4 423,3 · 754,2 | Épilobes corail groupés entre les aubépines. Fleurs ouvertes en bas des tiges, boutons en haut. |
| Route des hauteurs | 3 987,7 · −1 095,6 | Affleurement de schiste en biais sous les pins, bruyères et terre plus froide. Contrôler les creux des strates à contre-jour. |
| Versant des lacs | 4 694,1 · −1 300,8 | Les troncs pâles des bouleaux alternent avec le feuillage retombant des saules. Les iris mauves remontent dans la lisière. |

Les taches végétales s’étendent au-delà des points de vue. Les passages vers ces régions reçoivent 3 203 groupes complémentaires répartis en courtes bandes, dont le tirage est indépendant de celui des bois. Les [teintes de prairie](../../jeu/plateau/flore_pays.gdshaderinc) se retrouvent dans le tapis, les tiges et les fleurs. Les ondulations de quelques mètres restent visibles dans les grandes transitions du paysage.

Sur les voies ouvertes, les anciens groupes minéraux venaient tous à moins de quelques mètres des bords. À pied, deux files de pierres pouvaient se lire à la place du relief. Les nouveaux groupes se déportent le plus souvent de 4,17 à 22,6 m supplémentaires et suivent de courtes cassures obliques. Les quelques éclats conservés près des ornières ont un gabarit réduit. Le tirage des autres plantes garde sa séquence d’origine.

### Haie des fruitiers et jardins de la Cité

Sur la grande place, distinguer les [treize bandes autour de la tour-horloge](flore-place.md) des [bacs qui surmontent les banquettes](bati.md#jardinières-et-banquettes). La mise au point des fleurs conserve le dessin V2 et les percées du réseau.

Le [registre de l’est 7](../cartes/001-v2/fabrication/cite.cjs#L894) expose deux rangées espacées. Les fruits des couronnes restaient visibles isolément, les branches ne se rejoignaient pas. À partir du repère L007, *Rosée matinale* du tome 2, passage japonais relevé pour la V2 aux §1901–1918 et au feuillet F2 p. 204, dix mirabelliers complètent les vingt sujets du quartier. Les feuilles des rameaux bas rougissent et des grappes discontinues de fruits jaunes se détachent dans leur ombre. Le choix du mirabellier et le détail des branches sont des hypothèses de modelage. Le point (3 379 · 3 629) vers (3 380 · 5,808 · 3 643) en repère du jeu montre les deux rangées depuis le dessous de la voûte.

Chaque greffe partage le pied et la hauteur animée du tronc. La charpentière rejoint le centre du passage à plus de cinq mètres de haut dans le gabarit. La structure reste franchissable sous les rameaux, sans appui supplémentaire. Le contrôle Python rapproche les coordonnées et hauteurs des dix paires de pièces. Vérifier également l’attache sous le vent et les intervalles entre les branches depuis le boulevard.

Les quatorze [jardins du plan](../cartes/001-v2/fabrication/cite.cjs#L54) utilisent les [allées et palettes du module des parcs](../../outils/plateau/parcs.py). Chaque ligne donne les **poses retenues sur les candidats de ce module**, en supplément des arbres urbains antérieurs. Les numéros reprennent l’ordre de la table, à partir de zéro. Les détails par essence restent dans le groupe `parc-00` à `parc-13` du registre.

| Jardin | Arbres | Groupes de plantes | Essences retenues |
| --- | ---: | ---: | --- |
| 00 | 20 / 22 | 569 / 577 | 12 tilleuls, 5 érables, 3 charmes |
| 01 | 23 / 23 | 514 / 514 | 11 poiriers, 7 aubépines, 5 mirabelliers |
| 02 | 25 / 31 | 601 / 664 | 15 ormes, 6 hêtres, 4 chênes |
| 03 | 19 / 23 | 606 / 654 | 15 pins, 4 charmes |
| 04 | 31 / 31 | 565 / 565 | 25 bouleaux, 3 hêtres, 3 trembles |
| 05 | 25 / 25 | 660 / 660 | 12 sapins, 9 bouleaux, 4 mélèzes |
| 06, Anse | 26 / 34 | 583 / 714 | 12 saules, 10 peupliers, 4 aulnes |
| 07 | 24 / 28 | 585 / 625 | 17 hêtres, 5 noisetiers, 2 chênes |
| 08, Serre | 20 / 20 | 535 / 535 | 14 mirabelliers, 4 noisetiers, 2 poiriers |
| 09 | 7 / 8 | 221 / 234 | 4 tilleuls, 2 aubépines, 1 érable |
| 10 | 9 / 10 | 150 / 232 | 4 ormes, 4 peupliers, 1 charme |
| 11, bord du chenal | 5 / 8 | 113 / 170 | 4 aulnes, 1 bouleau |
| 12 | 14 / 21 | 351 / 505 | 12 érables, 1 tilleul, 1 tremble |
| 13 | 25 / 28 | 604 / 676 | 19 chênes, 3 noisetiers, 3 pins |
| Total | **273 / 312** | **6 657 / 7 325** | 14 jardins plantés |

Les voies écartent 35 arbres et 508 groupes de plantes. L’eau écarte trois arbres et 119 groupes. Les emprises du bâti écartent 41 groupes, le contact d’un autre tronc écarte un arbre. Le contrôle relit les coordonnées et les essences dans le fichier de poses, puis rapproche les présences et les motifs de retrait des candidats de chaque jardin. Au bord de l’Anse, les quatre élargissements circulaires de rayon 8,25 m et les seize assises de rayon réservé 1,75 m restent libres. L’appui végétal le plus proche se trouve à 5,73 m d’une assise.

Le [masque des parvis](../../outils/plateau/parvis.py) donne les seuils de la ville et trois encarts pour Rēzeru, Tolbana et Medai. Au-delà des contrôles géométriques de voies et d’ouvrages, l’échantillon bilinéaire retire les plantations à partir de 0,169. L’audit exige moins de 0,17 après conversion à la précision du jeu. Les seules exceptions sont le tilleul dans sa margelle, les deux lits de pelouse et les fleurs installées sur ces lits à la fontaine de Tolbana. Les décalages de façade se font après la réservation des pieds déjà acceptés.

### Distinguer les bois

L’[inventaire des plantations](../../jeu/monde/flore.json) ventile les poses par groupe de génération. Les compositions particulières, comme les bosquets du bassin, ont leur propre compte. Les chiffres ci-dessous décrivent donc les peuplements de fond. Les essences et les proportions viennent du [parti de plantation](../../outils/plateau/flore_especes.py) du projet.

| Groupe | Essences | Arbres | Deux repères chiffrés |
| --- | ---: | ---: | --- |
| Bois de l’ouest | 6 | 54 414 | 16 268 hêtres et 10 865 trembles |
| Bois de la tour | 3 | 17 141 | 8 596 frênes et 6 789 rouvres moussus |
| Lacs | 5 | 54 107 | 21 872 aulnes et 10 721 saules |
| Hauts | 4 | 165 483 | 65 841 sapins et 33 302 mélèzes |
| Vallée | 10 | 23 794 | 2 460 tilleuls et 2 443 aubépines |

Le [contrôle](../../outils/plateau/flore_controle.py) relit les matrices des troncs et compare les essences dans un rayon horizontal de 67 m, portée du deuxième niveau en Équilibré. Il vérifie aussi la présence des poiriers de Medai et des mirabelliers de l’est 7. Quatre assortiments distincts ont été trouvés. Le cadrage, le relief et les premiers plans déterminent ensuite ce que le marcheur aperçoit.

| Point de contrôle | Arbres dans le rayon | Essences | Repères retrouvés |
| --- | ---: | ---: | --- |
| Coude au sud d’Horunka | 145 | 7 | Hêtre et tremble |
| Entrée de la grotte | 175 | 8 | Charme et orme |
| Clairière de la tour | 206 | 3 | Frêne et rouvre moussus |
| Centre du bassin irisé | 7 | 5 | Aulne et saule |

Les deux ruisseaux des [repères V2](../cartes/001-v2/donnees/reperes.csv) sont des choix du projet. Les entrées `foret` et `passerelle` distinguent la traversée du bois, la piste de lecteur et les ajouts de terrain. Pour stabiliser le peuplement initial, le générateur retire les deux nappes d’une copie du canal d’eau avec [retirer_affluents](../../outils/plateau/eaux.py). Il vérifie ensuite chaque pied proche contre le masque complet avant de l’inscrire. Le contrôle indépendant vérifie aussi le niveau incliné des deux nappes avec une garde de 4 cm.

### Fichiers et chargement

Les trois fichiers de `jeu/monde` forment un seul lot. [flore.json](../../jeu/monde/flore.json) fixe l’ordre des modèles, le pas, les rayons de collision et les inventaires. `flore_gazon.bin` contient une grille R8 de 4 096 × 4 096 texels, centrés comme ceux du masque du sol, compressée par zlib. Elle retire les brins des appuis bâtis et minéraux. Les brins tiennent également compte du pavage de la Cité et de la pente réelle du triangle de terrain. Son coût décompressé de 16 Mio est compté séparément des matrices.

`flore.bin` est un fichier binaire en ordre petit-boutiste. L’en-tête `<4s7I>` contient la signature FL01, le plateau, le nombre de cellules, le pas de 24 m, le nombre de modèles de pose et les trois effectifs (arbres, pierres, autres). Chaque ligne d’index `<3i3I>` donne la strate (0 arbres, 1 sol), les deux coordonnées entières de maille, l’adresse absolue du paquet et ses tailles stockée et brute. Les paquets de tailles différentes sont compressés par zlib. Chaque groupe commence par deux entiers non signés de 32 bits, indice du modèle puis nombre d’instances. Une instance compte seize flottants de 32 bits, soit les trois lignes de la transformation 3D, la couleur de la cime et la hauteur nominale. La plantation, le plan et les collisions partagent ces données.

Le modèle `Treille` emploie la même structure de données. Le premier canal de couleur vaut −1 pour signaler la greffe au programme de sommets. La hauteur nominale porte alors celle du mirabellier associé. Le rayon de sélection de 7 m est partagé avec le tri des parterres. La géométrie des rameaux reste indépendante du recalage des lits de terre.

Le [lecteur](../../jeu/plateau/flore_lecture.gd) conserve l’index en mémoire et lit les secteurs demandés sur un fil de travail. Le [module de végétation](../../jeu/plateau/flore.gd) crée les lots de rendu et les volumes physiques sur le fil principal. Neuf mailles de contact suivent le marcheur, y compris lorsque la caméra s’en éloigne. Une lecture locale synchrone couvre les arrivées brusques. La commande `plan` relit uniquement les couronnes demandées sans faire entrer leur secteur dans la scène.

| Équilibré à 750 m, plein détail du profil | Pas des mailles de rendu | Portée des représentations |
| --- | --- | --- |
| Arbres | 24, 48, 96 et 192 m | 13, 67, 218 m puis cimes jusqu’à l’horizon |
| Sol, fourrés et pierres | 24 et 48 m | 14 puis 47 m pour les plantes, 102 m pour les pierres et les bordures |
| Brins et taches des prés | 8, 12 et 24 m | 7,63 puis 27 m, avec reprise progressive par la prairie jusqu’à 65 m |

Les distances des arbres sont mesurées à l’enveloppe du sujet. Le tri avance les instances utiles en tête de tampon, avec marge aux limites. Chaque sommet d’un même arbre emploie la même décision de distance, commune aux ombres et à la vue principale. Les touffes prennent plusieurs hauteurs et s’effacent à des distances légèrement différentes. Le réglage du plein détail décale les transitions, dans la limite de l’horizon. L’option « Sans limite » ouvre la dernière bande active. Les demandes étendues se chargent par couronnes successives.

Avec une visibilité étendue, les cimes passent de 36 à 10 triangles une fois la maille entière à plus de 2 km au-delà du plein détail. Le calcul inclut la demi-diagonale du secteur de 192 m, le niveau maximal des cimes et 10,5 m de débord. Un battement supplémentaire de 94 m à l’aller limite les changements répétés. Le tronc conserve deux arêtes croisées, la teinte reste celle de l’essence et le tampon des matrices reste en place. Le seuil dépasse les visibilités nominales des cinq profils d’Économie à Ultra. Lorsque le plein détail est demandé jusqu’à l’horizon, ce relais est inactif. La source conserve les valeurs des réglages dans [portees.gd](../../jeu/rendu/portees.gd).

### Ombres au-delà des cascades dynamiques

La [leçon de Godot sur les ombres directionnelles](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) a servi à choisir la zone de recouvrement avec la dernière cascade. La [recherche d’une intersection avec un champ de hauteur](https://developer.nvidia.com/gpugems/gpugems3/part-iii-rendering/chapter-18-relaxed-cone-stepping-relief-mapping) décrite dans *GPU Gems 3*, chapitre 18, a inspiré la lecture de l’enveloppe vers la lumière. Le nombre de coupes, les valeurs au bord des houppiers et la reconstitution de l’empreinte des pierres sont des choix du projet. Les [fonctions de texture](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/shader_functions.html) précisent l’emploi des dérivées explicites pour filtrer les cimes.

Le [générateur](../../outils/plateau/ombres_futaie.py) relit les matrices du semis livré. L’image RG8 de 3 840 × 3 840 couvre 10 240 m de côté. Le canal rouge mesure la hauteur du couvert au-dessus du terrain, de 0 à 40 m. Chaque houppier suit ses deux axes et l’envergure de son essence. Quand plusieurs branches se superposent, le sommet le plus haut l’emporte. Le canal vert décrit les pierres, qui peuvent être plus petites qu’un texel de 8/3 m. Les deux familles ont des distances de fin de visibilité différentes.

Pour chaque pierre, on enregistre le minimum de la distance au carré au pied moins le carré du rayon, de −6 à 26 m². Le rayon tient aussi compte de la hauteur. Pour une pierre isolée, le filtrage bilinéaire de ce champ ajoute exactement le carré du pas multiplié par `u × (1 − u) + v × (1 − v)`, où `u` et `v` sont les fractions entre les centres des texels. Le [programme de sol](../../jeu/plateau/ombres_futaie.gdshaderinc) retire ce terme. Il reste une incertitude de quantification d’au plus 0,063 m² au pied isolé. Dans un groupe serré, plusieurs pierres peuvent partager une ombre. La limite suit l’assise approximative de chaque bloc.

La profondeur dans l’axe de vue détermine la fin de la dernière cascade. La géométrie des pierres et des arbres dépend de la distance à l’œil. Les deux critères restent séparés. En Équilibré, la transition de la lumière va de 48,8 à 61 m, le premier relais de bois prend fin à 67 m et la roche à 102 m. L’orientation de la lumière et le dévers local guident les lectures. En soirée, la projection reste bornée pour éviter qu’un versant prolonge son ombre jusqu’à la vallée. Le sol de l’ancien village est protégé jusqu’à 335 m, avec un fondu jusqu’à 359 m. L’ombre s’efface avant le bord de l’eau et la limite de visibilité. Les jardins suspendus et les bâtiments se règlent séparément.

Un seul échantillonneur s’ajoute à la matière du sol. Le fichier compressé occupe 6 338 230 octets. Les niveaux de détail générés par Godot portent l’image de 29 491 200 à 39 321 568 octets, soit 37,5 Mio. La matière libère l’image lorsque les ombres sont coupées ou les cascades prolongées jusqu’au bout du monde visible. Les octets de cette image apparaissent séparément dans le bilan de la flore.

## Reproduire et vérifier

Travailler depuis la racine du dépôt. Préparer les [outils partagés de scène](../../PROJECT_TOOLKIT.md#scènes-3d), Python avec NumPy et Pillow, Blender 4.5 et Godot 4.8. Les commandes ci-dessous supposent les exécutables `blender` et `godot` accessibles dans le chemin de recherche. Préparer les données du village, du relief, des ouvrages et du bâti de la version visée, y compris les exclusions de `dalhari.json` et `tables.json`, les seize assises dans `parcs.json` et le masque `parvis.bin`. Le [plan des jardins](../../outils/plateau/parcs.py) s’appuie également sur la définition de `parks` dans la [source V2](../cartes/001-v2/fabrication/cite.cjs#L54).

Pour une reprise du tracé, garder ensemble les deux grilles `plateau_sol.bin` et `plateau_sol_rgba.bin`, la référence `horunka-001.bin`, les exclusions ci-dessus et le plan V2 de la même révision. Le [générateur des poses](../../outils/plateau/flore.py) lit notamment `implantations.csv` et `foret.csv.gz`. Il calcule la voirie depuis `terrain.voies()`, les tabliers depuis `ouvrages.fabriquer()`, les parcs depuis `parcs.plantations()` et les emprises depuis `bati.exclusions(bati.plan())`. Actualiser aussi `chemins.json` et `ouvrages.json` pour les contrôles de circulation.

Pour réexporter les planches éditées, utiliser cette commande. L’option `--lot sol` permet de limiter le travail à une planche.

```powershell
blender -b -t 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/flore_blender.py -- --depuis-blend
```

La commande sans `--depuis-blend` reconstruit les sources Blender et remplace les retouches. Pour essayer une régénération à part, ajouter `--sortie` suivi du chemin d’un répertoire de travail. Les GLB vont dans son sous-dossier `jeu/art` et les sources dans `sources/plateau`. L’import de Godot conserve les niveaux de détail dessinés à la main.

```powershell
python -B -X utf8 outils/horunka/ressources.py
python -B -X utf8 outils/plateau/flore.py
python -B -X utf8 outils/plateau/ombres_futaie.py
godot --headless --path jeu --xr-mode off --audio-driver Dummy --import
python -B -X utf8 outils/plateau/flore_controle.py --toits
python -B -X utf8 outils/plateau/ombres_futaie.py --verifier
godot --headless --path jeu --xr-mode off --audio-driver Dummy --script (Resolve-Path outils/plateau/flore_controle.gd).Path
```

Pour ajouter le test de la vue du disque, compléter la dernière commande par `-- --disque`. Ce parcours hors écran étend la visibilité et conserve le plein détail selon le profil Équilibré. Ajouter `--vallon` aux arguments de jeu pour marcher sous le pont, sur le tablier et entre les deux pelouses. La commande `--fixed-fps 60 -- --disque --vallon` enchaîne les deux contrôles à temps simulé.

Examiner également les diagnostics `ERROR`, `SCRIPT ERROR` et `SHADER ERROR` de Godot. Le contrôle des déplacements peut aboutir même si la compilation d’une matière échoue.

Le semis peut aussi recevoir `--sortie` avec le dossier des données binaires. Le [contrôle Python](../../outils/plateau/flore_controle.py) accepte `--jeu` avec la racine de la copie de jeu correspondante. Il lit le relief de cette copie quand les grilles sont présentes et celui du dépôt pour un export partiel. Lors d’un travail simultané sur les bâtiments, figer les emprises par `python -B outils/plateau/bati.py --obstacles chemin-du-plan.json` et donner le même `--obstacles chemin-du-plan.json` au semis et au contrôle. Relancer ensuite le contrôle sans cet argument sur le plan livré.

Le mode `--toits` requiert les GLB du bâti assortis à son plan. Le contrôle courant des seuils requiert le `parvis.bin` de la version examinée. Pour un export limité aux trois fichiers de flore, les recopier ensemble dans une copie complète du jeu avant le contrôle. Après modification d’un seuil, reprendre le semis depuis le relief et les emprises de la même révision.

La [carte des ombres](../../outils/plateau/ombres_futaie.py) se calcule **après** le semis. Le programme ouvre `flore.json` et `flore.bin` sans les modifier. Il accepte `--jeu` pour choisir la copie contenant ces deux entrées et `--sortie` pour changer le dossier de sortie. Son seul produit est `ombres_futaie.bin`. L’option `--verifier` compare le contenu décompressé au résultat d’un nouveau calcul sans écrire dans le jeu. Refaire cette commande après tout déplacement d’arbre ou de pierre et avant le contrôle des ombres en vol.

## Contrôles du lot

### Massettes de la rive de Rata, le 28 décembre 2026

Dans la vue au ras des joncs, les faces planes de l’épi et la pointe carrée accrochaient la lumière. Le [générateur du sol](../../outils/plateau/flore_blender.py) forme maintenant une seule enveloppe fermée par tige. Avant mise à l’échelle, l’épi brun mesure entre 16,4 et 22,9 cm. Sur la plus petite hampe, l’épi commence à 1,309 m. La flexion maximale du vent intervient juste au-dessous, sur la tige souple. Ce réglage évite un coude au milieu de l’épi. La pointe couleur paille s’infléchit de 3,3 à 5,7 mm selon la tige. Les trois nuances du brun au roux se distinguent au sein du bouquet, avec de petites variations de rayon et de teinte sur le pourtour.

La [planche du sol](../../sources/plateau/Flore_sol.blend) passe de 113 519 à 114 539 triangles. Les deux modèles de massettes passent de 396 à 1 356 triangles au premier plan et de 228 à 288 au second. Les 18 feuilles proches et les 9 du relais conservent leurs sommets, normales, couleurs et coordonnées de texture, jusqu’au dernier octet. Les boîtes englobantes des touffes restent identiques dans les GLB. Les 57 autres modèles de cette planche conservent tous leurs attributs et leurs indices. La comparaison des matrices des 8 147 bouquets de massettes du semis V15 confirme que leur placement reste identique.

Pour reprendre cette seule planche, lancer la [commande Blender](#reproduire-et-vérifier) avec `--lot sol --sortie` suivi du dossier d’essai, une première fois sans `--depuis-blend` et une seconde fois avec cette option. L’export à partir de la source rouverte reproduit à l’identique les 9 184 436 octets du GLB. L’audit des triangles après soudure des positions communes donne trois hampes closes au premier plan et deux au suivant. Chaque arête appartient à deux faces orientées en sens opposés. Le même contrôle réussit sur les maillages importés dans Godot 4.8. Sur le bouquet proche de la caméra, la simulation en simple précision des [courbes du vent](../../jeu/plateau/flore_vent.gdshaderinc) à 241 instants répartis sur 20 s, pour des vents de 0, 100 et 150 %, conserve les jonctions sans triangle aplati aux deux distances.

Les 46 prises en Équilibré à 1 280 × 720 et 68° couvrent 19 points de vue de jour par vent nul, puis normal, et huit au soir avec le vent au maximum. La première reprend le cadrage du marais en altitudes absolues, avec l’œil en (2 567 · 1,699 · −309) vers (2 540 · −0,2118 · −336). Pour examiner la pointe en plongée, partir de (2 566,407 · 2,030 · −309,399) vers (2 566,486 · 1,942 · −309,460). En rapprochant la caméra jusqu’à 13 cm environ, on distingue encore quelques segments dans le contour. L’axe reste joint au centre de l’épi. Au relais, on retrouve deux hampes sur les trois du premier plan.

Sur les 14 paires de vues comparées sans vent, le nombre d’appels de rendu se conserve. Dans la vue au ras des joncs, les primitives de la scène passent de 3 327 381 à 3 449 001 pour 349 appels. Dans le massif dense sous les arbres, elles passent de 3 722 909 à 4 030 649 pour 306 appels. La variante retenue garde les deux extrémités arrondies avec dix pans et 19 anneaux au premier plan. Dans ce dernier cadre, elle économise 146 232 primitives face au modèle d’essai à douze pans et 22 anneaux. Ces relevés concernent des images fixes. Le temps par image reste à mesurer.

### Relais des ombres du 28 décembre 2026

Placement des empreintes contrôlé au pied des 426 288 arbres et des 125 473 pierres. Le contrôle automatique relève une hauteur médiane de 98,4 % de la hauteur théorique au droit des troncs et une surestimation maximale de 0,0622 m² dans le calcul des assises de pierre. Les 98 vérifications de marche et de vol restent valides. Une série de changements de réglage a contrôlé la libération de l’image, sa recréation puis les deux bornes du fondu avec une visibilité de 120 m et un plein détail de 75 m. Elles passent à 75,6 et 84 m.

La comparaison du jour et du soir a repris les cadrages des herbages avec la carte V15 et les essais de floraison du même cycle. Pour la reproduire sur le [banc de comparaison](../horunka/comparaison.md), utiliser un fichier de poses au format suivant avec `--altitudes=absolues --fov=68 --profils=2`. Les valeurs sont en mètres dans le repère du jeu. Refaire une passe avec `--soir=1`. Une copie de travail où seule la multiplication par `ombres_futaie` est retirée du [sol](../../jeu/rendu/sol.gdshader) fournit le témoin sans ce relais.

```json
{
  "large": [-388, 69.67, 1524, -539, -80.9862, 1738],
  "chaume": [2648, 74.67, 749, 2649, 30.4003, 665],
  "arbre": [-309, 37.67, 1612, -274, -27.3084, 1649],
  "petales": [-681, 5.87, 1614, -519, -19.4667, 1621],
  "est": [4525, 66.67, 656, 4577, 39.3827, 671],
  "marais": [2433, 69.67, -445, 2403, -18.6981, -661],
  "village": [-120, 92.67, 234, 1, -12.1939, 1]
}
```

Le premier essai faisait ressortir le contour circulaire de chaque coupe. La variante suivante accumule la lumière interceptée par le couvert. À la tombée du jour, six coupes intermédiaires relient les projections trop espacées. Les comparaisons ont porté sur les bosquets du premier plan, les pierres du pré, les berges en eau, deux larges pans de prairie, les fleurs à hauteur d’œil et le ciel au-dessus d’Horunka. Le vent des plantes a été arrêté pour les paires d’images locales. Les jets d’eau et la cascade conservent leur animation entre les prises.

La copie locale de mesure a alterné le sol témoin et le sol corrigé dans les deux ordres, sans déplacer la caméra. Le [banc](../horunka/comparaison.md) permet de refaire des passages séparés. Le relevé suivant utilise le temps graphique médian en millisecondes par image sur GTX 1070 et Godot 4.8, à 1 280 × 720, avec vent du profil Équilibré. Chaque série comporte 60 images après stabilisation. Les quatre premiers cadrages ont quatre séries par matière et le cinquième deux. L’atlas reste chargé pour que seule la lecture de la matière change pendant la mesure.

| Cadrage | Sans le relais | Avec le relais | Écart |
| --- | ---: | ---: | ---: |
| `large` | 6,951 | 7,362 | +0,411 |
| `chaume` | 4,998 | 5,559 | +0,561 |
| `arbre` | 6,404 | 7,191 | +0,787 |
| `petales` | 6,643 | 6,819 | +0,176 |
| `est` | 5,953 | 6,700 | +0,747 |

Le bénéfice est visuel. Sur `large`, dans la fenêtre comprise entre 32 et 69 % de la largeur et entre 37 et 63 % de la hauteur, 4,65 % des pixels s’assombrissent de plus de 15 unités sur 255 en moyenne sur les trois canaux. Leurs emplacements suivent les arbres. Au centre de la vue du village, aucun pixel ne franchit ce seuil. Les comparaisons à visibilité courte, dans le marais et sur le canal n’ont montré aucune tache laissée par un arbre absent. L’essai des réglages a couvert Léger à 480 m et Équilibré à 120 et 750 m, puis une passe sans ombres. Les durées locales ne préjugent ni du casque ni des profils supérieurs.

Deux variantes ont été écartées sur cette machine. Éliminer les lectures potentiellement vides avec un masque au deuxième niveau de la texture a ajouté de 0,006 à 0,134 ms sur les cinq cadrages et plus de 2 Mo sur disque. Partager un niveau de filtrage calculé dans le programme du sol a donné des écarts allant d’une baisse de 0,088 ms à une hausse de 0,537 ms. Le calcul conservé laisse la carte graphique filtrer chaque coupe avec les mêmes dérivées du terrain.

### Reprise du 28 décembre 2026 après modification des parvis

Le nouveau pavage des cours a été comparé sur une copie de travail au semis V15 décrit plus bas. Le contrôle des anciens pieds a signalé une fougère et une ronce sur les nouveaux seuils de Tolbana. Une génération complète a écarté les deux plantes, ramené le poirier de Medai à sa position V2 et réintroduit un schiste, un granite et une digitale dans les espaces dégagés de Medai. Seuls sept paquets diffèrent. Le masque des herbes reste identique.

Cette copie contient 426 288 arbres, 125 475 pierres et 649 264 autres poses sur 153 103 cellules. Le contrôle de ses 531 121 appuis et des 117 tracés conserve 1,642 m libres au minimum. La mesure précède les nouvelles interventions sur la voirie et les façades.

### Livraison V15 du 28 décembre 2026

Le fichier FL01 livré contient **426 288 arbres, 125 473 pierres et 649 265 autres poses** dans **153 102 cellules**. Le fichier des matrices occupe 51 391 442 octets et le masque des brins 720 528 octets compressés. Une deuxième génération à partir des 17 901 emprises du bâti V9 a reproduit chaque octet de `flore.bin`, `flore.json` et `flore_gazon.bin`. Les arbres des terrasses aériennes restent comptés dans leur module. La planche du sol comporte 113 519 triangles source. Son réexport depuis le fichier Blender rouvert a reproduit le même GLB.

Sur le témoin local du premier adoucissement, les 425 965 arbres se retrouvent avec leur essence, leurs trois échelles et leur orientation. Parmi eux, 300 ont changé de pied pour libérer les toitures, les allées ou les seuils. La distance médiane de ces déplacements est de 3,33 m, le maximum de 26,95 m. Le solde vient des quarante arbres des prés, des dix fruitiers de la voûte et des 273 arbres des parcs. Les reprises des accotements, des nouvelles plantations et des retraits sur les seuils portent les deux autres soldes à 4 399 pierres et 14 979 poses supplémentaires.

Le [contrôle des avancées](../../outils/plateau/flore_toits.py) ajoute une vérification des rayons des troncs contre les triangles des trois niveaux du bâti. Le contrôle initial avait retrouvé l’aulne engagé sous le toit du belvédère et cinq axes dans les arches de l’aqueduc. Le sol sous ces ouvrages doit rester ouvert à la promenade. Les déplacements conservent les formes et dégagent aussi les branches voisines au-dessus des piliers. Un contrôle complémentaire examine les sommets des houppiers proches au repos dans les volumes hauts du belvédère, du pavillon, de la serre, de l’aqueduc et de ses vestiges. Ce sondage ne prétend pas établir l’absence de tout contact ponctuel entre une feuille en mouvement et chaque mur du plateau.

Les 531 120 appuis physiques potentiels ont été contrôlés contre les voies, 17 901 emprises du bâti, 28 tabliers et 2 537 ellipses des reliefs. Le masque R8 décompressé reproduit les exclusions. Les appuis diffèrent du terrain de 0,1583 mm au plus, après correction de la hauteur des parterres. Le calcul du rendu en simple précision atteint au maximum 0,4692 mm. À 5 cm autour des limites de maille, les contrôles couvrent 1 646 et 1 661 pieds de part et d’autre sur X, puis 1 632 et 1 538 sur Z. Les écarts maximaux y sont respectivement de 0,1850 et 0,1898 mm.

Les essais graphiques ont été réalisés hors du bureau du joueur en Équilibré, à 1 280 × 720, avec un champ de 68°. Les reprises ont porté sur les sept herbages, le belvédère, les greffes de l’est 7, les accès de Tolbana et de Medai, les deux fontaines, le pavillon, le survol des quatorze jardins et les approches du canal. Le feuillage de la voûte a d’abord paru trop compact. Ses tiges portent maintenant des limbes individuels en cuillère. Les deux fougères au milieu des gradins ont disparu du pavement.

Les 98 vérifications de marche et de vol ont réussi sur la première passe des nouveaux jardins et de la scène du théâtre, dont les 426 288 cimes en altitude. La correction du passage derrière le théâtre a ensuite retiré deux schistes à l’emplacement de l’allée. La cellule de sol (124, −139) est devenue vide. Les 153 102 autres cellules ont gardé leurs paquets à l’octet près et le masque des brins est inchangé.

La traversée de la porte nord-est a révélé un galet au mètre 13,7 de l’aller. L’axe de 76 m est centré en (1 810,28 · 1 996,12) sur la carte V2 et tourné de 39,4° vers l’ouest depuis le sud. Le semis réserve désormais 2,8 m de chaque côté des axes des trois portes du nord. Les seuls retraits sont ce galet et dix-sept groupes de fleurs aux deux autres portes. Trois paquets changent. Le masque des brins et tous les arbres sont conservés.

Le [contrôle Python](../../outils/plateau/flore_controle.py) projette le centre de chaque appui proche sur les segments des [trajets du bâti](../../outils/plateau/bati_controle.py) et des [traversées complémentaires](../../outils/plateau/flore_prairies.py). Il retranche le rayon de l’appui et compare la distance restante aux 31 cm de rayon du marcheur. Sur les **117 tracés**, le bord le plus proche se trouve à **1,642 m** de l’axe. Au [test de marche du bâti](../../outils/plateau/bati_essai.gd) dans Godot, la capsule a parcouru 1 805,59 m sans choc ni pas hors sol sur le semis corrigé, dont 152,008 m à la porte nord-est.

### Témoin antérieur aux nouveaux jardins

Les 113 modèles ont été réexportés depuis les cinq fichiers Blender rouverts. Les cinq GLB ont retrouvé les mêmes empreintes SHA-256. Un deuxième calcul du semis, en reprenant directement le bâti au lieu des emprises enregistrées, a reproduit les trois fichiers `flore.bin`, `flore.json` et `flore_gazon.bin` à l’octet près. Le contrôle des ressources du village conserve les 91 vérifications d’empreintes, les 168 maillages et les 1 612 secteurs de son témoin.

Le relevé FL01 contient **425 965 arbres, 121 074 pierres et 634 286 autres poses** dans 152 253 cellules. Il inclut les 20 mirabelliers de l’est 7, les 103 segments courbes et les 3 605 bouquets installés sur les plates-bandes de la Cité. Le peuplement des terrasses aériennes est compté séparément par leur module. Le fichier de matrices occupe 50 771 864 octets et le masque des brins 719 967 octets compressés.

L’audit a relu chaque ligne, la structure des groupes et les deux axes de plantation. Les 529 720 appuis physiques potentiels ont été comparés aux voies, aux 17 820 emprises de l’architecture, aux 26 tabliers et aux 2 537 ellipses des reliefs. Le masque décompressé reproduit octet par octet les exclusions calculées. L’écart d’altitude maximal du pied est de 0,1583 mm, après compensation des plates-bandes et des pelouses. Cette mesure ne porte ni sur la déformation des racines ni sur la hauteur des extrémités de chaque pétale.

### Reprises du 27 décembre 2026 avant le nouveau relief

Les options historiques `--avant-vallon` et `--avant` s’appliquent aux témoins successifs de cette journée, conservés localement. Ces comparaisons supposent la même grille de départ hors des raccords de cinq ponts. Pour le jeu livré, employer le contrôle courant sans ces options.

Après la revue visuelle, le vallon de Tolbana a reçu 50 arbres, 159 pierres et 1 075 plantes. Au bassin irisé, 7 arbres, 60 pierres et 592 plantes rompent la régularité des berges. L’option `--avant-vallon` du contrôle Python reçoit le chemin d’une copie du jeu précédant ces deux ajouts. Avant la reprise du mobilier et du dallage, la comparaison avait retrouvé les 1 178 799 matrices antérieures et le masque des brins à l’octet près. Les 1 943 ajouts étaient tous dans ces deux zones. Un recalcul intégral avait retrouvé les trois mêmes fichiers que la reprise locale.

La deuxième intervention porte sur la place de Tolbana et les assises des tables voisines. Un galet a été déplacé et réduit. Quatre petites fougères et une ronce ont cédé la place aux assises. Les ajouts comprennent le tilleul, deux pelouses et 454 groupes de végétaux. L’option `--avant` du contrôle Python reçoit le chemin d’une copie du jeu avant l’une ou l’autre des deux interventions. Avant le dernier calage des ponts, elle avait retrouvé à l’identique les modèles et les matrices de 1 180 736 poses depuis la reprise du vallon et de 1 178 793 poses depuis la version antérieure. Les différences de masque se limitent à 32 texels près de la place et des seuils de Rēzeru.

La reprise suivante associe le réglage d’un tremble au sud du village et le [terrassement de cinq ponts](../../outils/plateau/eaux.py). Sur le témoin de la place achevée, **1 181 073 matrices** se retrouvent à l’identique. Un tremble change d’orientation et 74 pieds suivent les nouvelles altitudes. Le tapis de la fontaine garde son niveau. Les 22 sujets écartés au ruisseau des Châtaigniers et les 24 des Chenaux comprennent un orme dont le pied se serait trouvé à 76 cm sous l’eau. Les autres sont de petites plantes et deux troncs couchés. Le masque R8 d’exclusion des brins reste identique. Le nouveau canal hydrologique du terrain guide la coupure des brins dans l’eau. Depuis le premier témoin, antérieur au vallon et au bassin, le contrôle cumulé retrouve 1 178 672 matrices identiques.

Le 27 décembre 2026, la première composition des grèves de ces deux vallons complète le semis. Douze pierres, 47 fougères, 17 anémones et 15 ronciers accompagnent le ruisseau des Châtaigniers. Aux Chenaux, 11 pierres, 23 groupes de massettes, 31 iris et 13 touffes dorées longent les berges. Le projet réserve des plages de sol nu entre les groupes et maintient les pieds à plus de cinq mètres des tabliers. La comparaison avec le témoin précédant ces 169 ajouts retrouve les 1 181 148 matrices antérieures et le masque d’herbe à l’octet près.

### Sol et appuis du 28 décembre 2026

Après la traversée de 2,52 km, le relief a été adouci le long des routes. La comparaison des grilles relève 166 299 sommets modifiés et 185 texels différents dans le seul canal d’eau. Le masque des brins reste identique. Un second calcul complet du semis, en reprenant les mêmes emprises de bâtiment enregistrées, donne les trois mêmes fichiers à l’octet près.

Sur le témoin précédant cet adoucissement, 1 101 711 matrices restent identiques. Pour 79 467 autres, seule l’altitude du pied change. Les 2 979 arbres, 8 885 pierres et 67 603 autres poses concernés suivent la nouvelle cote à moins de 0,06 mm d’écart entre les deux variations. Les 425 965 arbres gardent tous leur position en plan, leur espèce, leur taille, leur teinte et leur orientation.

Le recalcul des rives retire 61 poses et en place 64 aux Châtaigniers, dont trois près du tablier. Il en retire 78 et en place 80 aux Chenaux. La composition des Châtaigniers compte désormais 7 schistes, 5 galets, 46 fougères, 17 anémones et 16 ronciers. Celle des Chenaux comprend 11 pierres, 30 groupes de massettes, 26 iris et 13 touffes dorées. Les trois plantes près du tablier sont deux fougères et une ronce qui retrouvent le sol sec. Les trois derniers ajouts sont deux digitales et une ronce au sud du même pont. Sur 1,60 m, le dénivelé à ces trois endroits allait de 1,122 à 1,216 m. Il se situe désormais entre 0,198 et 0,224 m. Au total, 139 anciens pieds et 147 nouveaux expliquent les huit poses supplémentaires.

Le contrôle des appuis reproduit aussi en simple précision le calcul de [hauteur des racines](../../jeu/plateau/flore_relief.gdshaderinc) sur les deux triangles du sol. L’écart maximal atteint 0,4692 mm sur l’ensemble des pieds. À moins de 5 cm de part et d’autre des limites des secteurs de 24 m, il atteint 0,1850 mm sur X (1 616 et 1 614 pieds) et 0,1898 mm sur Z (1 602 et 1 505 pieds). Il s’agit du calcul avant animation du vent. La validation de ces derniers ajustements porte sur les grilles, le semis et les parcours hors écran. Les vues des grèves présentées plus bas précèdent l’adoucissement.

### Méthode de contrôle de marche et de vol

Le [contrôle Godot](../../outils/plateau/flore_controle.gd) utilise Économie, Léger et Équilibré sans lire les réglages du joueur. Il vise le hêtre du sud, vérifie son contact et son passage au modèle intermédiaire, lit le verger depuis le plan, part jusqu’à la clairière puis déplace le point de retour. La collision de l’ancien lieu disparaît dès l’installation du nouveau. Une boucle de 240 pas physiques simule ensuite 48 m de progression puis 360 m de vol. Le test compare les effectifs, les tailles des tampons, les lots, les mailles et les appuis avant et après le retour forcé. Un test dédié à un lot de cimes vérifie aussi le contenu du tampon avant et après le changement de silhouette.

Les **63 vérifications** ont réussi, avec 242 cellules non vides retrouvées au retour. Le nombre de reprises synchrones de proximité varie de zéro à quatre selon le passage. Leur nombre dépend de l’ordonnancement des lectures. Le contrôle de la géométrie reste distinct de la marche réelle avec la capsule.

Le parcours optionnel porte l’ensemble à **86 vérifications réussies**. Depuis le centre du disque à 3 500 m d’altitude, il simule un aller-retour vers l’est sur 241 positions espacées de 16 m. Une fois tout le disque chargé, le suivi réutilise les mêmes mailles de cimes tant que la portée, la hauteur, le point de retour et sa réserve horizontale de 36 m le permettent. Sur le témoin avant les jardins, les 425 965 silhouettes lointaines demeurent présentes sur les 241 positions. Le suivi du module seul, sans rendu, a demandé 17 µs en médiane et 30 µs au P95 sur la passe de ce témoin. Sur la révision précédant le nouveau calage des ponts, la médiane se situait entre 16 et 17 µs et le P95 entre 20 et 138 µs, avec des charges de calcul différentes. Ces observations servent à repérer une réindexation coûteuse. Les contrôles couvrent ensuite la verticale du marcheur, le déplacement de son point de retour, la descente à 600 m et la restitution des secteurs au sol. Les [mesures de rendu](../atelier/portees-de-rendu.md) comparent séparément les deux silhouettes lointaines.

Les deux traversées du vallon portent l’ensemble à **94 vérifications réussies**. La première tentative sous le pont déclenchait une reprise de position après 8,30 m. Le contrôle de profondeur du marcheur prenait le tablier pour le sol. Après correction dans le module de marche, la capsule a parcouru 22,018 m sous le pont en 604 pas de simulation et 48,030 à 48,032 m dessus en 1 310 pas selon le lancement. Les deux passages conservent leurs appuis, sans heurt ni reprise. En temps simulé, le contrôle du disque laisse aussi progresser le fil de lecture avant de lancer son trajet.

La traversée de la place porte le total à **98 vérifications réussies**. La capsule a progressé de 18,004 m en 495 pas entre les deux pelouses, le long de l’axe reliant la terrasse au col. Elle n’a enregistré aucun choc, aucune perte d’appui et aucune reprise de position.

### Essais visuels du 27 décembre 2026

Le témoin local isole le terrain, l’eau, le ciel et les plantations étendues. Il laisse de côté le village, les façades, les grands rochers et les ouvrages. Godot 4.8, Vulkan Forward+, GTX 1070, pilote 32.0.15.6094, 1 280 × 720, profil Équilibré, horizon 750 m, champ 68°, hauteur d’œil 1,67 m, vent à 1. Les intervalles se mesurent entre deux débuts d’image avec la synchronisation verticale désactivée. Quatorze images de chauffe précèdent les quarante intervalles retenus à chaque pose. Les autres travaux de fabrication peuvent solliciter le processeur en parallèle. Ces chiffres décrivent le témoin. Les mesures sur le jeu assemblé figurent dans le [suivi de la production](README.md).

Les vues ont été réalisées avec le dernier relief et les nouveaux maillages, avant l’ultime mise à jour des exclusions de cours et des rochers des cascades. Les poses sont données en coordonnées V2, en mètres. Pour la cible, la troisième valeur est la hauteur au-dessus du terrain.

| Vue | Départ (est, sud) | Cible (est, sud, hauteur) | Médiane / P95 en ms | Primitives / appels |
| --- | --- | --- | --- | --- |
| Hêtre au sud | −2 999, 568 | −3 007,61 · 558,15 · 3,8 | 8,88 / 9,77 | 4 306 331 / 357 |
| Prairie ouest | −3 029, 1 812 | −2 537 · 2 019 · 9 | 7,23 / 9,29 | 1 607 856 / 161 |
| Accès au pont | −2 761,9 · 977,3 | −2 738 · 1 035 · 1,2 | 7,51 / 8,44 | 4 542 332 / 416 |
| Entrée de la grotte | −3 275, −1 112 | −3 275 · −1 142 · 1,55 | 8,29 / 9,07 | 5 286 609 / 410 |
| Mirabellier | 561,88 · 3 793,01 | 558,47 · 3 791,71 · 3,54 | 5,54 / 6,88 | 2 294 531 / 220 |
| Clairière de la tour | 25, −4 058 | 16 · −4 072 · 3 | 9,75 / 10,16 | 6 327 321 / 322 |
| Retour au hêtre | −2 999, 568 | −3 007,61 · 558,15 · 3,8 | 8,81 / 9,56 | 4 306 331 / 357 |

Le premier essai au sud soumettait 9 223 780 primitives pour 630 appels. Le tri par pied et les ombres ajustées au profil ont ramené cette vue à 3 169 757 primitives et 291 appels. Une coupure des touffes restait visible vers 7 m en prairie. Les deux dernières passes ont affiné les lames, prolongé la présence des prés, ajouté des panicules, des groupes de fleurs et des sous-bois aux abords des ponts. Elles ont aussi corrigé une projection étirée sur la pierre de la grotte et adouci les feuilles des fruitiers vues de dessous. Le tableau mesure ce dernier état.

Pour examiner les silhouettes d’horizon en gros plan, le témoin les a imposées sur les mêmes lots depuis 366 m au-dessus du terrain aux coordonnées (−3 025, 832). Cette vue oblique dirigée vers le hêtre passe de 550 692 à 216 722 primitives pour 40 appels. Les couronnes paraissent un peu plus ouvertes à cette distance de contrôle. En vue presque verticale depuis 589 m aux coordonnées (−3 039, 811), le nombre passe de 766 820 à 314 394 pour 50 appels. Le seuil du jeu reste supérieur à 2 km. Ces essais de forme n’augmentent ni l’horizon de 750 m ni le profil de qualité.

### Contrôles sur le jeu assemblé

La revue du vallon et des Sources utilise le jeu assemblé en Équilibré, à 1 280 × 720. Depuis les deux entrées du pont aux points V2 (221, −3 083) et (259, −3 083), les plantations occupent les côtés et dégagent les porches. Les vues de dessous à (242, −3 083) et (241, −3 083) prennent la hauteur du terrain sous le tablier. Les deux pieds et les moulins restent visibles depuis le fond du vallon. Depuis (−3 669, 1 956), la trouée du bassin laisse voir la chute et l’arc irisé. Depuis (−3 662, 1 934), les pieds des massettes, les iris et les pierres se distinguent au premier plan.

Sur la place de Tolbana, la seconde revue compare à hauteur d’œil les tables du côté sud, le banc, les massifs aux deux angles et les accès de la fontaine. Elle survole ensuite l’ensemble à 19 m du sol depuis le point (196, −3 060). La pelouse retenue est plus verte que celle du premier essai. Les 9 804 brins triangulaires du second essai produisaient, de loin, un semis de petits traits sombres sur un terrain tondu. Le résultat conserve la patine de l’herbe et les petites touches de trèfle en volume. Au pied du tilleul, des racines s’avancent sur la bordure de pierre. La traversée reste dégagée sur les dalles.

### Répétitions le long des chemins

Dans le jeu assemblé, la revue a porté sur 34 vues à hauteur d’œil et quatre survols à 22,4 m. Cette sélection recherche les endroits où une essence revient souvent parmi les quatorze troncs les plus proches devant le marcheur, jusqu’à 51 m sur les routes. À Rata, le contrôle se déporte sur les berges où poussent les arbres. Il compare le bois au revers de la mare, aux deux platelages et aux vues ouvertes vers Dalhari. Les cadrages privilégient les endroits à risque. Ils ne mesurent pas la fréquence des répétitions dans tout le jeu.

| Site | Départ (X, Z) | Cible (X, Z, hauteur) | Décision |
| --- | --- | --- | --- |
| Retour à Horunka | −135,345 · 423,262 | −145,317 · 405,948 · 2 | Présenter le flanc du second tremble pour séparer les deux fourches. |
| Bois septentrional | −177,117 · −588,360 | −164,948 · −606,688 · 2 | Garder les charmes sombres. Leurs fûts tournés contrastent avec les hêtres plus clairs. |
| Marais de Rata | 2 342 · −343 | 2 332,33 · −323,24 · 1,9 | Les bouleaux et les trembles interrompent la succession de pins. Laisser les abords des platelages dégagés. |
| Pays des lacs | 4 680,739 · −1 294,051 | 4 660,691 · −1 284,992 · 2 | Conserver les aulnes roux entre les saules. Du côté du quai, plusieurs aulnes forment un alignement plus régulier. |

Ces poses emploient les coordonnées locales de Godot. L’altitude est relative au sol, à 1,67 m pour l’œil, avec un champ de 68°, 1 280 × 720 et le profil Équilibré. Pour reprendre la comparaison, utiliser le [comparateur](../../outils/horunka/comparer.gd) et le format des [vues du plateau](../../outils/plateau/vues.json).

Au retour sur le village, les deux trembles de droite se présentaient presque sous le même angle. Leurs hauteurs de 16,9 et 24,0 m se compensaient en perspective. Le plus éloigné, à (−2 964,5 · 610,3) sur la carte V2, a tourné de 75° sur son pied. Cinq vues supplémentaires confirment qu’il présente maintenant un tronc plus droit à côté de la première fourche. Les vues de répétition et la reprise précèdent le dernier terrassement des culées et la mise en eau des deux ruisseaux.

La revue des deux grèves a repris 14 vues avant et après le semis. Pour chaque ruisseau, les deux extrémités, le tablier, les deux rives et un survol servent à contrôler les accès, l’ancrage des pierres et les ouvertures sur l’eau. Les deux autres cadrages reprennent le coude des trembles et la pelouse de la fontaine.

### Attaches de la digitale aux Chenaux, le 28 décembre 2026

En très gros plan, les pédoncules des fleurs roses semblaient détachés de la hampe. Le rendu déformait leurs attaches selon la hauteur alors que la tige ne comptait que deux anneaux. La reprise modifie les deux distances de ce seul modèle. Le détail proche passe de 1 736 à 2 880 triangles, le suivant de 482 à 684. Les 47 autres modèles de la planche du sol conservent leurs données de sommets et leurs indices. À cadrage identique aux Chenaux, le relevé passe de 3 982 335 à 4 034 765 primitives, avec 400 appels dans les deux cas. Cette mesure locale comprend toute la scène.

Deux séries de 14 images ont repris la grève et des vues serrées, en Équilibré à 1 280 × 720, avec un champ de 68° et un vent à 100 %, puis de 55° et un vent à 150 %. Les phases examinées laissent les calices joints aux pétales et les pédoncules reliés à la tige. Pour retrouver le premier plan dans le comparateur, sélectionner les altitudes absolues. L’œil est à (4 514,035 · 8,42 · 524,041) et vise (4 525,748 · 5,428 · 519,851). Pour centrer le bouton, viser (4 525,748 · 9,568 · 525,354).

### Points sombres du talus au sud d’Horunka

Sur la vue `apres` des [poses du plateau](../../outils/plateau/vues.json), deux groupes de points sombres apparaissaient à droite du chemin au voisinage du passage entre le couvert du village et celui du plateau. Les six pervenches du talus de l’[herbier d’Horunka](../../jeu/rendu/herbier.gd) se projettent dans la même zone. Leurs collets sont 9 mm sous le sol. La [matière des plantes](../../jeu/rendu/nature.gdshader) atténue maintenant le relief et relève la lumière d’ambiance des pervenches entre 5,7 et 12,5 m. Le réglage agit sur le dessin des feuilles et conserve les tiges, les emplacements et les volumes. Le soir réduit cet appoint.

Le témoin utilise Équilibré à 1 440 × 810 et 68°, horizon 750 m, plein détail du profil. La comparaison fixe le vent des plantes et vise la fenêtre X 1 002 à 1 099 et Y 474 à 520. Le seuil retenu avant essai est de 35 sur 255 pour la somme pondérée des canaux sRGB de la capture (0,2126 R + 0,7152 G + 0,0722 B). La correction doit enlever plus de la moitié de ces points sur les plantes, garder les silhouettes et conserver les autres espèces.

- La désactivation successive du gazon du village, des brins du plateau et des autres groupes de plantation conserve 32 ou 33 points sous le seuil. Cacher les seules pervenches en laisse 4. Le retrait des six plantes révèle 215 pixels affectés d’au moins 13 unités sur un canal de la fenêtre.
- Cinq variantes ont été comparées sur la même vue. Le biais de filtrage seul compte 12 points, la teinte minimale 5, l’atténuation du relief et l’appoint de lumière 4. Les deux combinaisons supplémentaires restent à 4. Le réglage à 4 points le plus simple garde la couleur des pétales et le filtrage d’origine.
- La reprise sur les deux fichiers définitifs conserve 3 412 190 primitives. Les 29 points sous le seuil relevés parmi les 215 pixels des pervenches disparaissent. Ailleurs dans la fenêtre, aucun pixel ne varie de plus de 12 unités sur un canal. Les vues en marche, en contrechamp et depuis le sous-bois ont également été reprises avec le vent. Cette mesure locale distingue les points des pervenches des pierres et des ombres qui doivent rester visibles.

### Reprise du lot V15

Après une évolution du plan, du terrain, des tabliers, des parois ou des seuils de places, recalculer ensemble le semis et les exclusions. Refaire en priorité les comparaisons du tableau, puis les deux côtés du hêtre, la projection sur la pierre de la grotte, la voûte au-dessus des fruits, le lit des cours pavées et le retour de vol. Les coordonnées du tableau des répétitions sont celles de la V2, en mètres. Reprendre aussi les sept [points des prés](#les-sept-paysages-de-la-reprise-du-28-décembre-2026), exprimés dans le repère du jeu. Contrôler le belvédère en (5 364 · 882) vers (5 369 · 880), puis le passage à gauche du théâtre autour de (2 994 · −3 318). Reprendre également les trois traversées des portes du nord à l’aller et au retour. Après une évolution de leurs axes, reporter les longueurs et les angles du test Godot dans `passages_bati()` et rejouer le contrôle Python. Les captures et les journaux de diagnostic restent sur la machine de test.

Les transitions des arbres restent discrètes par sujet, avec un changement de silhouette qui peut encore se voir sur un fond clair. En vol très rapide, les détails peuvent arriver après le sol. Le compteur `manques` concerne les mailles de proximité sous la caméra. Le volume de matrices actives ne représente ni la mémoire totale du processus ni celle du processeur graphique. Les rendus réels en Ultra, Max et en casque restent à éprouver sur les matériels prévus.



## Au pied des arbres, 28 décembre 2026

### Du bois du sud à la tour

Cette reprise conserve les [lectures utilisées pour la carte](../cartes/001-v2/donnees/lectures.csv), avec les niveaux de consultation indiqués [en tête de cette fiche](#intentions-et-références). Le passage en forêt du sud reprend le bois profond de SAO 1 (L001 et L003) et l’accord entre les fûts pâles et l’ombre bleue de l’illustration de SAO 8 (L056, édition traduite). Au nord, les herbes hautes et les racines suivent le récit annexe disponible en traduction (L048). L’approche de la tour conserve les vieux arbres, la mousse dorée, les ronces et la clairière du passage japonais d’*Aria* (L035). Les éclats jaune-vert s’inspirent du relevé de l’épisode 2 de 2012, de 10:21 à 10:53 (L062). La forme des pousses, les essences et les petites trouées fleuries relèvent du dessin du projet.

### Technique

Le [cours de Neil Blevins sur le tronc et les ramifications](https://artofsoulburn.com/art_lessons/tree_modeling/tree_modeling.htm) montre comment orienter les sections successives le long d’une courbe et réduire leur taille après une fourche. Les études d’[assemblage d’un arbre](https://80.lv/articles/modular-tree-creation-tutorial) et de [racines sur terrain accidenté](https://80.lv/articles/breakdown-how-to-create-a-dark-fantasy-environment-of-ruins-in-a-forest) ont servi pour le raccord entre l’écorce et les racines et pour l’enfouissement des extrémités. Pour le rendu, les passages sur les [ouvertures entre les branches](https://80.lv/articles/creating-animated-painterly-forest-using-speedtree-substance-3d-ue5) et la [répartition de la mousse](https://80.lv/articles/creating-a-mysterious-scene-with-lifelike-foliage-using-speedtree) ont orienté les variations locales de couleur. La partie de cette dernière étude consacrée aux fougères a guidé le dessin des frondes. Les plus longues retombent autour des pousses plus jeunes du centre. Ces lectures techniques ont précédé le travail dans Blender. Les modèles et leur géométrie sont originaux.

Dans [la pépinière](../../outils/plateau/flore_blender.py), chaque racine naît sous un renflement du collet. Les racines tournent, forment des doigts inégaux puis plongent sous le sol en gardant de l’épaisseur. Le dessin du collet et les nœuds de branchement sont communs aux deux premiers niveaux. Les branches latérales naissent au même nœud que la charpentière. Sur certains feuillus, un gourmand feuillé occupe l’emplacement d’une ancienne coupe. Des fougères et des rosettes poussent à l’abri des contreforts de quinze essences, tantôt dressées, tantôt étalées. Une paire de folioles et le rachis de la fougère partagent un nœud, projeté au sol et soumis au même vent. Chaque limbe d’une rosette présente deux faces bombées dont les bords rejoignent une pointe recourbée. Les faisceaux d’aiguilles des conifères prennent plus de volume de près et leurs bouquets intermédiaires sont resserrés pour conserver des fenêtres entre les branches au premier changement de niveau.

Le second canal UV garde les codes de matière de l’atelier. Sa seconde composante distingue, sur l’écorce, les branches (0), le fût (1) et les racines (2). Le code −1 identifie les branches et les feuilles d’un gourmand pour le réserver à certains sujets d’une même espèce. Sur les limbes d’un arbre du plateau, 5, 8 et 10 distinguent les trois bouquets du pied. La [matière commune des collets](../../jeu/plateau/flore_racines.gdshaderinc) ajuste leur hauteur sur les deux triangles du sol et lit le masque des chemins. Le centre de la voie reste dégagé dans le bois de la tour. Au nord d’Horunka, l’enfouissement plus faible laisse les racines remonter jusqu’à l’accotement. Les [herbes](../../jeu/plateau/flore_brins.gdshader) se relèvent par taches sous les houppiers, avec deux prolongements dans le premier coude du Sud et près de la grotte. Les fétuques et les laîches gagnent un peu de largeur au milieu du limbe, avec un retour progressif à la largeur initiale avant le premier changement de modèle. Les positions des mottes et des fûts, les collisions et les données des ombres sont conservées.

Sur les 18 essences sans fruits, les bouquets changent de représentation à tour de rôle pendant la marche. Le générateur leur attribue un groupe compris entre 0 et 255. La valeur stockée dans les UV du GLB est `−2 − groupe / 256`. Le moteur arrondit le numéro de groupe après décompression pour retrouver exactement le même seuil dans les deux maillages. Le relais d’un bouquet a lieu jusqu’à 1,195 m de part ou d’autre de celui du fût. La limite du plein détail et l’horizon conservent la priorité. Les grappes des fruitiers restent solidaires de leur arbre. Sur les 4,25 derniers mètres du premier niveau, le relief de l’écorce s’atténue et la mousse rejoint progressivement la teinte du tronc suivant. Ce fondu emploie la couleur du bois déjà lue pour le rendu de près.

Les trois jardins suspendus des Tables conservent leurs positions en hauteur aux deux niveaux. Leurs bouquets gardent le seuil de leur arbre. Le paramètre `suspendu` y neutralise la projection sur le plateau et les rosettes du bas pays. Les quatre balcons d’Horunka gardent la plantation de [leur propre panorama](../../jeu/rendu/panorama.gd).

### Refaire les formes et les contrôles

Dans une copie complète du jeu, appliquer la [recette des planches](#reproduire-et-vérifier) aux quatre lots `bocage`, `sylve`, `rives` et `parcs`, avec `--lot` suivi du nom. L’export avec `--depuis-blend` et la reconstruction complète par le script ont redonné quatre GLB identiques aux fichiers essayés, empreintes SHA-256 comprises. Réimporter dans Godot et lancer les contrôles `--toits` pour Python puis `--fixed-fps 60 -- --disque --vallon` pour Godot. Le semis et les ombres restent ceux du jeu de départ. Au total, les cinq planches comptent 123 maillages et 1 044 415 triangles source, dont 114 511 pour le sol. Les deux modèles de cime les plus lointains gardent 36 et 10 triangles par arbre.

L’essai de la voie sur la copie locale de travail du 28 décembre porte sur les 44 arbres à moins de 36 m de l’escale du bois de la tour. Pour chaque triangle d’une racine, projeter les trois sommets sur le terrain, puis contrôler leurs hauteurs, celles des trois milieux d’arêtes et du centre du triangle. Le terrain utilise le pas de 2,5 m de [la grille du plateau](../../outils/plateau/terrain.py). La voie désigne ici les points où le plus grand des deux canaux de circulation interpolés dépasse 0,613. Le témoin présentait 223 points au-dessus de la voie, dont 151 à plus de 2,5 cm. Le plus haut dépassait de 19,56 cm près de (2 826,40 · −3 807,12). La reprise donne 911 points de contrôle de racines sur la voie au premier niveau et 210 au second. Aucun ne dépasse le sol. L’échantillonnage varie avec la géométrie des racines et ne constitue pas un contrôle continu de chaque route.

Les 20 fûts détaillés conservent les positions de leurs 11 040 sommets distincts. Le semis de 426 417 arbres, 125 616 pierres et 649 862 autres poses, son registre, les masques de gazon et d’ombrage ainsi que la collection du sol sont identiques au témoin. Le contrôle Python retrouve 117 traversées et 0 contact entre les couronnes et les cinq ouvrages ouverts sur les 660 paires testées. Les 98 vérifications sans rendu incluent le survol du disque en 241 poses et les trois passages de Tolbana. Les 88,054 m sous le pont, sur le tablier et entre les pelouses n’ont produit ni perte d’appui, ni choc, ni reprise de sol.

Dans Godot, relever les valeurs de `ARRAY_TEX_UV2` dont la seconde composante `y` est inférieure à −1,5. Classer les valeurs distinctes de `round((−2 − y) × 256)` par sujet et par niveau. Le contrôle retrouve les 837 groupes de bouquets du niveau proche aux mêmes seuils sur le niveau suivant, soit 1 674 codes relus après arrondi. Sans cet arrondi, la compression des UV cause jusqu’à 0,00026 d’écart dans le second canal, ce qui décale la relève d’au plus 0,63 mm par rapport à la source.

### Vérifier les changements de distance

Le contrôle du premier changement de niveau porte sur sept arbres du plateau et trois des jardins suspendus. De part et d’autre de la limite, l’écart entre les deux poses de la caméra est de 13 cm sur le plateau et de 9 cm aux jardins. Les mesures portent sur les captures de 1 536 × 864, sans compensation des mouvements de la caméra, des ombres ou du vent. Chaque chiffre du tableau est une médiane des valeurs absolues sur les sujets considérés.

| Écart entre deux poses | Témoin | Reprise |
| --- | ---: | ---: |
| Écart moyen des canaux sRGB au centre des couronnes, sur 255 | 16,74 | 14,10 |
| Part des pixels de couronne variant de plus de 45 sur un canal | 16,07 % | 14,55 % |
| Variation de la surface à dominante verte dans les couronnes | 4,98 points | 0,43 point |
| Écart moyen des canaux sRGB en partie basse des sept troncs du plateau, sur 255 | 14,23 | 8,12 |

Le cadre des couronnes va des colonnes 530 à 1 005 et des lignes 0 à 411. Le vert doit dépasser le rouge de plus de 11 unités et le bleu d’au moins une unité. Le cadre des troncs va des colonnes 758 à 777 et des lignes 526 à 611. L’essai des troncs a révélé une brusque variation de la lumière sur le pied des vieux arbres dans une première version. Il a servi à régler le fondu de l’écorce. Le changement de feuilles reste perceptible devant le ciel. Dans le verger suspendu, l’écart de couleur de la couronne passe de 10,10 à 11,62 sur 255.

Un deuxième essai suit un charme, un tremble, un conifère et un vieux feuillu de la tour pendant un recul de 2,574 m. Pour chaque sujet, les dix prises espacées de 28,6 cm donnent neuf écarts successifs au centre de la couronne. La médiane du plus fort écart par sujet passe de 22,15 à 16,68 sur 255. La médiane de la plus forte variation de luminosité moyenne passe de 9,63 à 2,02. En revanche, la médiane des moyennes des neuf écarts passe de 13,92 à 15,38 sur 255. L’échelonnement répartit la transformation des feuilles sur plusieurs pas. La marche laisse donc voir de petits changements sur une plus longue distance.

Au couchant, les vues du Sud gardent des trouées entre les taches de laîches et les touffes fleuries. Devant la tour, la mousse prend la lumière sur le côté du fût et le milieu du sentier reste libre. Avec le profil Économie, les racines à mi-distance deviennent plus anguleuses et les silhouettes des branches se découpent davantage. Les contrôles à hauteur d’œil couvrent les trois profils locaux. Les arbres du verger et les conifères vus en contre-jour restent des points d’attention pour une vérification en casque.

### Réduire le travail sur les touffes hors de portée

Le [guide Godot consacré au coût du rendu](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html) souligne l’importance du travail par sommet sur les nombreux petits triangles. Les sommets d’une touffe ont un pied commun. Pour chaque sommet, le [programme de rendu de l’herbe](../../jeu/plateau/flore_brins.gdshader) vérifie d’abord la distance horizontale de ce pied. Au-delà du rayon extérieur augmenté de 5 cm, il peut écarter la touffe avant de lire l’altitude. Ailleurs, il reconstitue la distance en trois dimensions, puis vérifie la portée avant de lire les masques de terrain. Le test des deux limites, le vent et les fondus restent ceux de la première version. Sur quatorze paires de vues en Équilibré au pas de 1/60 s, les captures de 1 536 × 864 ont les mêmes pixels, les mêmes nombres de primitives et d’appels avant et après cette optimisation.

### Rejouer les neuf vues chronométrées

Pour les mesures de temps de rendu, enregistrer le bloc suivant dans un fichier JSON local. Chaque ligne donne la caméra et sa cible dans le repère du jeu en mètres, altitude comprise.

```json
{
  "tour": [2824.2, 9.302, -3805.2, 2832.6, 9.57114, -3833.9],
  "sud": [-165.03, 7.115, 349.65, -157.6, 7.384, 378.6],
  "racines": [-188.4, 5.044, -530.7, -187.9, 5.31314, -560.6],
  "or": [2817, 2.674, -4268, 2859, 3.05881, -4276],
  "rata": [2363, 6.863, -1175.7, 2372.9, 9.74103, -1203.9],
  "sources1": [-843.81366, 63.96, 1589.21451, -838.8497, 64.86532, 1574.0541],
  "fronde_sud": [-177.49137, 6.40752, 347.86059, -175.74437, 5.35181, 347.47062],
  "sud_vol": [-170, 55.13406, 301, -147, 8.18, 429],
  "panorama": [2745, 103.924, -3833, 2802, 12.73, -4232]
}
```

Utiliser le [banc de comparaison](../../outils/horunka/comparer.gd) et la [révision du Toolkit](../../outils/atelier3d/revision.json) du jeu, en session graphique isolée. `$serie` et `$sortie` désignent les chemins absolus du JSON et d’un dossier de mesures distinct par passage, hors dépôt.

```powershell
$banc = (Resolve-Path 'outils/horunka/comparer.gd').Path
godot --path jeu --xr-mode off --audio-driver Dummy --windowed --resolution 1536x864 `
    --disable-vsync --script $banc -- "--serie=$serie" "--sortie=$sortie" "--vues=tour,sud,racines,or,rata,sources1,fronde_sud,sud_vol,panorama" `
    --altitudes=absolues --profils=2 --fov=68 --images=76 --stabilisation=24
```

### Temps de rendu sur la copie locale du 28 décembre

La mesure porte sur l’état de travail antérieur à la reprise des berges orientales. Le témoin et la reprise emploient le même semis (`AC71A986`), la même grille et les mêmes ombres (`ECE095A6`). Le poste utilise une GeForce GTX 1070 et Godot 4.8. Les essais ne dépassent pas le profil Équilibré. Les vues chronométrées utilisent ce profil, avec un horizon de 750 m et le réglage de détail automatique.

Les huit passages alternent dans l’ordre témoin, reprise, reprise, témoin, reprise, témoin, témoin, reprise. Chacun rend les neuf vues avec 24 images de stabilisation et 76 images mesurées par vue. Pour chaque vue et chaque version, retenir la médiane des quatre résultats. Le pourcentage global est la médiane des neuf taux d’évolution. Le 95ᵉ centile porte sur le temps d’une image complète.

Le premier essai, avant la simplification du calcul des brins, a donné une hausse médiane de **5,59 %** du temps graphique. Deux passages supplémentaires par variante sur la machine déjà sollicitée donnent **7,58 %**. Ces deux campagnes ont motivé la vérification des touffes hors de portée décrite plus haut.

| Vue | GPU témoin (ms) | GPU reprise (ms) | Évolution | Cadence témoin (i/s) | Cadence reprise (i/s) | 95ᵉ centile témoin (ms) | 95ᵉ centile reprise (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| tour | 12,340 | 12,435 | +0,77 % | 80,20 | 79,55 | 13,270 | 13,045 |
| sud | 11,975 | 12,245 | +2,25 % | 82,10 | 80,50 | 13,355 | 13,055 |
| racines | 12,220 | 12,060 | −1,31 % | 80,70 | 81,40 | 13,140 | 13,210 |
| or | 13,475 | 13,285 | −1,41 % | 73,20 | 73,30 | 14,450 | 14,375 |
| rata | 10,845 | 10,495 | −3,23 % | 91,00 | 92,85 | 11,680 | 11,475 |
| sources1 | 5,545 | 5,525 | −0,36 % | 169,05 | 168,50 | 6,750 | 6,705 |
| fronde_sud | 11,985 | 11,425 | −4,67 % | 81,30 | 84,15 | 14,020 | 13,385 |
| sud_vol | 8,140 | 7,740 | −4,91 % | 118,15 | 123,30 | 9,235 | 8,935 |
| panorama | 5,550 | 5,435 | −2,07 % | 170,85 | 170,70 | 6,645 | 6,840 |

Sur les neuf vues, la variation médiane atteint **−1,41 % de temps graphique**, +0,14 % de cadence, −1,70 % pour le 95ᵉ centile et +4,57 % de primitives. La médiane de la mémoire vidéo passe de 1 148,9 à 1 151,1 Mio.

La plus forte hausse du temps graphique par vue concerne le premier coude du Sud, à +2,25 %. La scène demande, selon la vue, entre zéro et trois appels de moins. En comparant chaque passage avec son voisin immédiat de version opposée et en prenant la médiane des vues, l’écart de temps graphique va de −5,84 % à +4,17 %. Cette dispersion invite à retenir un coût proche du témoin sur ces cadrages. Les données ne permettent pas d’inférer la cadence de la promenade complète, du rendu Ultra ou de la réalité virtuelle.

## Bois des balcons

Les [quatre balcons d’Horunka](terrain.md#les-quatre-balcons-dhorunka) conservent 1 113 arbres du semis du village. Le dessin précédent choisissait ses essences selon la parité du numéro de l’îlot. Les quatre numéros conservés étaient impairs. La reprise répartit les espèces par bouquets et libère les garde-corps, le passage sous les arcades et la première vue sur chaque tour. Sur les quatre bois, 269 pieds se déplacent de plus de 1 cm. Le plus grand déplacement est de 10,02 m dans le bois des hêtres.

| Bois | Arbres | Composition avec l’essence dominante en tête | Massifs proches |
|---|---:|---|---:|
| Arches | 282 | Hêtres, charmes, érables. Fougères, digitales et anémones. | 1 028 |
| Flèche | 275 | Érables et chênes. Pavots, trèfles et asters. | 682 |
| Campanile | 281 | Chênes, charmes et hêtres. Bruyères, asters et anémones. | 958 |
| Brumes | 275 | Charmes et hêtres. Anémones, trèfles et fougères. | 705 |

Les 3 373 plantes, les 1 113 troncs et les touffes des hauteurs ont leurs propres effectifs. Les [graminées](../../jeu/plateau/hauts_brins.gdshader) reprennent les gabarits de fétuques, canches et fleurettes. Seuls changent les emprises, la prise au vent, la hauteur, la densité et les tons. Sur les profils courants, les mailles de 8 et 12 m quittent la scène au passage sous le bois. Le réglage de plein détail élargit la distance et la maille comme en plaine. Les deux yeux partagent le même semis.

Le fichier `hauts.bin` contient quatre grilles de 800 × 800 cellules au pas de 25 cm. À chaque centre, les deux premiers octets codent l’altitude en unités de 1/3 200 m au-dessus de 56 m. L’interpolation s’effectue avant le décodage. Le troisième canal fonce l’humus aux racines et le quatrième distingue bord, prairie, piste et seuil. Le coût des quatre plans réunis est de 10 240 000 octets après décompression. Les brins et les extrémités des racines utilisent cette grille. Pour planter les troncs et les massifs, puis pour marcher, on calcule le contact sur les faces elles-mêmes.

Un ancien seuil à 130 m empêchait le relais entre les rameaux et les couronnes après abaissement des îles sous la dalle. Le relais d’altitude entre Horunka et les balcons est à 48 m. Vérifier en priorité l’érable à gauche de la porte rouge sur `balcon_erables`, les digitales de `balcon_hetres` et les silhouettes de profil à `garde_cloches`. Les [cadrages](../../outils/plateau/cotes.json) sont en coordonnées absolues.

### Fleurs autour des ponts · 28 décembre 2026

Le [pont des Jardins](terrain.md#les-ponts-des-boulevards-et-les-rives-du-parc-est) et les autres franchissements urbains suivent les axes de la V2. Les fleurs sont un parti du projet. Les éclaircies laissent voir la rive sous les lanternes et passer vers l’eau. Les jardins du premier SAO ne documentent pas cette répartition.

| Accotement | Dominante | Nouvelles plantes |
|---|---|---:|
| Boulevard 02 | Pavots | 90 |
| Boulevard 04 | Avoine et anémones | 66 |
| Boulevard 07 | Asters, iris et trèfle | 396 |
| Boulevard 09 | Dorées et trèfle | 52 |
| Première passerelle | Iris et linaigrettes | 151 |
| Deuxième passerelle | Achillées, épilobes et iris | 183 |
| Troisième passerelle | Linaigrettes et massettes | 110 |

Les 1 048 poses ajoutées par `ourlets` dans [flore.py](../../outils/plateau/flore.py) obéissent au retrait de 5 m des tabliers, aux emprises du bâti et aux mêmes refus sur les chemins, parvis et étendues d’eau. Le gazon court, issu du masque interpolé, peut seul s’approcher davantage du bord sur les dix boulevards et les cinq passerelles. Le masque corrige 3 643 texels de 2,50 m, tous à moins de 9 m de l’emprise de ces ouvrages. Les groupes changent dans 44 cellules de 24 m. La texture d’ombre reste identique.

Le lot compte à ce stade 426 416 arbres, 125 607 pierres et 651 329 autres plantes, dans 153 188 cellules. Ces quantités excluent le village pilote, les arbres des plates-formes en hauteur et les compositions intégrées au bâti.


### Deux ponts voisins et leurs accotements

Sur la passerelle de rive, les deux retraits de 5 m des Chenaux et des Trois Arches se rejoignaient. Sur trois transversales à 3, 7 et 10 m devant l’œil, 46 des 57 points conservaient un sol favorable au gazon. Le masque du bâti écartait les 46. La même absence de brins se voyait en arrivant de l’autre rive.

Le [masque des brins](../../outils/plateau/flore.py) conserve le recul des troncs, pierres, arbustes et fleurs de composition. Pour les seules pousses basses, le rectangle pris avant filtrage dépasse désormais de 99,3 cm aux deux bouts et de 62,2 cm de chaque côté du tablier. Le champ de distance retire encore 1,32 m avant la remontée progressive des valeurs. Le terrain continue d’exclure les chemins et l’eau.

On a repris les deux ponts, les Châtaigniers, les Joncs, les Brumes puis les Hauts et les jetées de pêche et des barques. La première restitution change 645 texels. L’extension à huit ouvrages en change 939 dans le masque de 4 096 × 4 096, tous dans le sens d’un assouplissement local. Les deux rives, les approches et les départs ont été comparés sur 19 paires de vues à 1 088 × 612. Les herbages recommencent devant la passerelle. Les culées et le chemin restent découverts. La correction vise le gazon du plateau. Les jardins suspendus et les îlots d’Horunka disposent d’un autre sol.

## Col des deux vallées, le 28 décembre 2026

### La ligne de crête

La [fiche du col sur la carte V2](../cartes/001-v2/donnees/reperes.csv#L118) situe la fourche à 158 m à l’est et 2 325 m au nord du centre du disque. Le nom, la fourche et le point de vue sont des extrapolations du projet. Deux passages situent le paysage de Tolbana. [L051](../cartes/001-v2/donnees/lectures.csv#L52), dans le récit annexe *The Seventh Day*, décrit la terrasse entre deux vallées vertes et ses grands moulins. La lecture consignée vient de la traduction anglaise, le japonais reste à vérifier. [L033](../cartes/001-v2/donnees/lectures.csv#L34), dans *Aria* de *Progressive*, place la vallée près de la tour et décrit la ville autour de sa fontaine. La fiche de lecture signale la consultation du japonais pour ce passage. Le choix du sorbier, sa forme, les pierres et les trois bouquets du col relèvent de la direction artistique.

En quittant le carrefour, on aperçoit une crête ouverte avec un arbre qui penche vers l’est sud-est. Près de la première roche, quelques genêts et des avoines indiquent la bifurcation. Les achillées pâles sur le talus intermédiaire laissent deviner le sommet. En haut, la bruyère occupe les creux derrière deux lames de schiste. Le jeune rejet part de la souche dans la direction opposée à la grande branche. En revenant, on retrouve la fourche des routes dans le jour entre la ramure et l’herbe.

### Le sorbier

Le modèle suit la [leçon de Blender sur le port des arbres](https://docs.blender.org/manual/en/3.6/addons/add_curve/sapling.html), en particulier la diminution des rayons, la répartition des embranchements et le choix du nombre de sections suivant la courbure. La [fiche du Woodland Trust sur le sorbier](https://naturescalendar.woodlandtrust.org.uk/what-we-record-and-why/species-we-record/trees/rowan/) a servi pour les feuilles composées et les fruits rouge orangé. La forme en drapeau s’inspire des [observations du National Park Service sur la croissance dans le vent](https://www.nps.gov/romo/wind.htm). Ces trois appuis techniques et botaniques servent à construire un arbre original.

Les points de charpente sont exprimés en mètres. L’axe X du modèle suit le vent de `rendu/vent.gdshaderinc` une fois le sujet orienté. Le tronc porte onze départs dessinés à la main. Au premier plan, deux sections intermédiaires adoucissent la courbure de chaque segment sans déplacer les fourches. La feuille possède cinq paires de folioles en relief et une foliole terminale. Le corymbe proche porte seize petites baies, chacune sur son pédicelle. Quand le promeneur s’éloigne, chaque rameau passe à la représentation suivante avec ses feuilles et ses fruits. Les trois niveaux se trouvent à droite de la planche éditable `sources/plateau/Flore_parcs.blend`.

Le [plan de plantation](../../outils/plateau/flore_col.py) ajoute le sorbier après le peuplement général, au point V2 (164,20 m, −2 395,55 m), soit (2 998,20 m, −2 613,55 m) dans le jeu. Le pied reprend la silhouette physique de l’aubépine d’indice 15, avec un rayon de tronc de 19,2 cm et une hauteur de référence de 4,90 m pour les cimes. Les 45 identifiants de peuplements et l’ordre des entrées FL01 sont conservés. Dans les totaux de `flore.json`, le sujet est donc compté avec les aubépines. Le registre `variantes` associe les coordonnées et l’indice parent aux modèles `Sorbier_Pres`, `Sorbier_Moyen` et `Sorbier_Loin`. Au-delà, les deux silhouettes communes du bocage prennent le relais.

La fabrication vérifie que le maillage propre au sorbier peut être affecté à son lot entier. Aucun autre sujet du gabarit parent ne partage son carré de 192 m, même après regroupement des cellules de 24 m. Le contrôle vérifie les quatre tailles de lots et l’adresse du pied. Si une autre implantation de même indice arrive dans le carré, il faudra isoler les deux lots avant la prochaine fabrication.

Les douze roches et les 118 touffes passent par les exclusions du semis courant. Cinq calcaires, trois schistes et quatre galets accompagnent 41 bruyères, 32 avoines, 24 genêts et 21 achillées. Une autre intervention ponctuelle concerne le schiste au premier plan du repère 47, aux coordonnées locales (3 992,46 m, −1 105,25 m). Une rotation de 73° sépare visuellement ses veines de celles des deux pierres voisines.

### Refaire le lot

Reprendre les entrées de terrain et de bâti décrites plus haut, le masque `parvis.bin` et `chemins.json` de la même révision, avec le trajet `vue-moulin`. À la racine d’une copie de travail, la première commande réexporte la planche éditable. Pour refaire aussi la planche depuis le générateur, retirer `--depuis-blend` après en avoir conservé un exemplaire.

```powershell
blender -b -t 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/flore_blender.py -- --lot parcs --depuis-blend
python -B -X utf8 outils/plateau/flore.py
python -B -X utf8 outils/plateau/ombres_futaie.py
godot --headless --path jeu --xr-mode off --audio-driver Dummy --import
python -B -X utf8 outils/plateau/flore_controle.py --toits
python -B -X utf8 outils/plateau/ombres_futaie.py --verifier
godot --headless --path jeu --xr-mode off --audio-driver Dummy --script (Resolve-Path outils/plateau/flore_controle.gd).Path -- --col
```

Ajouter `--avant` suivi du chemin de l’ancien dossier `jeu` à la commande `flore_controle.py` pour comparer deux peuplements sur les mêmes entrées. L’option `--col` de Godot conserve le marcheur au débouché du sentier et promène l’œil à 8, 24, 100, 24 et 8 m du sorbier. Elle vérifie la présence de son cylindre de collision et des trois maillages au fil de l’aller-retour.

### Conditions du contrôle comparatif

L’ajout permet-il de s’approcher de la souche et de se retourner vers la vallée sans compromettre la fluidité de la traversée ? Le témoin est le jeu assemblé juste avant le col, avec les mêmes routes et le même relief. Les contrôles de conservation visent exactement 131 ajouts et une seule rotation, aucune autre matrice modifiée, aucun changement des quinze modèles existants de la planche et une grille R8 identique. Un cylindre à moins de 31 cm de la ligne du parcours ou un maillage absent pendant le passage d’un relais à l’autre invalide l’essai.

Pour cette comparaison locale, les seuils de réexamen fixés avant la mesure sont un surcoût médian supérieur à 2 ms côté GPU, une hausse de mémoire vidéo supérieure à 16 Mio ou un 95e centile du temps entre images au-dessus du plus grand des deux budgets suivants, 16,67 ms et la valeur témoin majorée de 2 ms. Le banc compare les deux versions en alternant l’ordre de passage. Chaque série comporte 24 images de stabilisation et 180 images mesurées par point, en Équilibré à 1 536 × 864, angle vertical de 68°, de jour, sans synchronisation verticale. Les cinq cadres couvrent le retour face à la fourche, le dessous des branches, l’approche du sorbier, la crête depuis le carrefour et le schiste au repère 47. Le contrôle visuel du moulin se fait aussi à 55° depuis la crête.

### Contrôles sur la copie du col

La comparaison porte sur les entrées de terrain antérieures à l’éperon de Dalhari. Les deux copies utilisent le même `chemins.json` avec le nouveau point d’arrêt. Les 70 régions antérieures gardent leurs effectifs, 1 203 351 matrices restent identiques et le schiste conserve sa position, ses dimensions et sa couleur. Les 131 ajouts portent le total à 426 417 arbres, 125 619 pierres et 651 447 autres plantes. Sur les 153 190 paquets de la reprise, 153 181 gardent leurs octets compressés, sept sont modifiés et deux sont nouveaux. Le masque d’herbe R8 reste identique. Le recalcul des ombres modifie quatre valeurs du canal des cimes et 46 du canal des pierres, toutes sur les deux groupes de roches du col.

Le contrôle des appuis relève 2,597 m entre l’axe du détour et le premier cylindre de pierre, 1,642 m au minimum sur les 118 tracés vérifiés en projection. L’écart maximal au relief atteint 0,1583 mm, hors flexion des racines. Aucun contact avec les charpentes dans les essais sur les 17 203 implantations et les cinq ouvrages ouverts. Les quinze anciens modèles de la planche des parcs gardent les mêmes données de sommets et d’indices. Le sorbier mesure 4,89 m au-dessus du pied dans le maillage proche au repos. Ses trois niveaux comptent 91 564, 7 775 et 1 182 triangles.

Les 96 vérifications hors écran passent. Les 29 groupes du sorbier présentent les mêmes codes sur les deux premières représentations après import Godot. Aucun triangle n’est partagé entre deux groupes. Sur 14 points de vol oblique, le passage du premier au deuxième niveau s’étale entre 11,86 et 13,99 m de l’enveloppe. Le profil de la couronne reste incliné à 67 m, avec un feuillage plus ajouré. À 218 m, la silhouette commune devient plus ronde et plus claire. Le tronc reste en place. Ces distances sont comptées depuis l’enveloppe du sujet, avec le plein détail selon le profil Équilibré.

Le point de vue du moulin se situe en (3 003 m, 23,08 m, −2 620 m), à 1,67 m au-dessus du sol. Le moyeu réel (3 006,529 m, 31,95 m, −3 317,356 m) se voit à environ 697 m dans l’ouverture entre les deux lisières. Les pales sont petites à 68° et se lisent mieux à 55°. Une portée inférieure à cette distance peut masquer le moulin. Pour le retour, viser (2 998 m, −2 596 m) en relevant le regard de 0,022 radian. Le col reste repérable par le sorbier.

Le deuxième tirage du semis reproduit à l’octet près le FL01, le registre et le masque d’herbe. La seconde fabrication de la planche dans Blender 4.5.17 et le réexport du fichier éditable conduisent au même GLB de 28 153 408 octets. L’empreinte des ombres a également été relue et recalculée.

Pour comparer les mêmes vues avec le [banc d’Horunka](../../outils/horunka/comparer.gd), donner ce fichier JSON à `--serie` et employer `--altitudes=absolues --profils=2 --fov=68 --images=180 --stabilisation=24 --vues=fourche,sousvent,epaule,cretes,schiste`. Les triplets sont l’œil puis la cible, dans le repère local du jeu.

```json
{
  "fourche": [3003, 23.08, -2620, 2998, 23.6194, -2596],
  "sousvent": [3002.65, 23.0218, -2612.3, 2998.2, 23.26, -2613.55],
  "epaule": [3001, 22.63, -2602, 2999, 23.63, -2613.55],
  "cretes": [2992, 19.8, -2543, 2998.2, 23.7, -2613.55],
  "schiste": [3987.7, 12.8032, -1095.6, 4013.5, 13.6419, -1110.8]
}
```

Le banc Godot 4.8 sur GeForce GTX 1070 a enchaîné huit passages dans l’ordre témoin, col, col, témoin, col, témoin, témoin, col. Chaque cellule donne les médianes de quatre séries par version, du témoin vers le col.

| Vue | Images par seconde | 95e centile en ms | Temps GPU en ms | Appels |
|---|---:|---:|---:|---:|
| Retour vers la fourche | 114,85 → 103,20 | 9,60 → 10,65 | 8,32 → 9,41 | 272 → 325 |
| Sous le vent | 116,10 → 99,10 | 9,44 → 10,97 | 8,26 → 9,80 | 291 → 337 |
| Approche de la crête | 115,75 → 104,35 | 9,56 → 10,37 | 8,29 → 9,32 | 345 → 399 |
| Départ du carrefour | 110,15 → 106,05 | 10,01 → 10,42 | 8,67 → 9,17 | 404 → 439 |
| Schiste de la route des hauteurs | 93,45 → 92,60 | 11,39 → 11,66 | 10,54 → 10,61 | 350 → 350 |

Le surcoût maximal mesuré sous les branches atteint 1,54 ms côté GPU. La mémoire vidéo augmente de 4,65 Mio au plus, carte de végétation comprise. Les seuils de réexamen sont respectés dans les cinq cadres. Ces prises fixes sur la copie du col ne mesurent ni le chargement continu, ni les performances du jeu exporté, ni la stéréo en casque.


### Assemblage avec la sente de Dalhari et le quai de Tolbana

La [sente](terrain.md#un-détour-au-bord-de-dalhari) réserve 1,88 m de chaque côté de son axe et les emprises des roches au nouveau tirage. Comparaison avec la copie du col, dans la fenêtre locale X de 1 680 à 2 020 m et Z de −2 000 à −1 680 m. Les 792 arbres gardent leur place en plan, leur modèle, leur rayon et leurs variations individuelles. Le pied de 31 arbres remonte avec le sol, dont 20 de plus de 50 cm. Le plus grand déplacement vertical atteint 6,605 m. Aucun abattage.

Dans la réserve de l’éperon, le tirage retire une pierre calcaire, un granite, deux schistes, un aster, sept bruyères et quatre fougères. Seules 18 des 153 190 cellules changent de contenu. La distribution réunit **426 417 arbres, 125 615 pierres et 651 435 autres poses** dans cette banque. Les plantations propres au village, aux ouvrages et aux îlots se comptent séparément.

Le masque des brins change en 109 points près de l’éperon et 13 près du quai. Les ombres gardent le canal des cimes intact et changent en 29 points du canal des pierres. Les modifications de ces deux lieux respectent notamment les groupes du col et la dalle de schiste de la route des hauteurs.

## Lisières, grèves et prairies · 0.3.5

L’[ancienne série de cadrages](../atelier/feuille-de-route-001.md#finitions-visuelles-en-attente) a servi à reconnaître les répétitions. Les espèces, les petits groupes et les silhouettes sont des choix paysagers du projet dans les milieux existants. La position des voies, les trouées vers la cabane et les réservations des seuils restent prioritaires.

- Dans les [prairies](../../outils/plateau/flore_prairies.py), une traînée oblique d’avoine, de pavots et d’achillées rejoint les trembles de Rata. Côté pâturages, les épilobes se groupent autour du granite. Des nappes de trèfle beaucoup plus basses ouvrent le premier plan.
- Le [semis des bordures](../../outils/plateau/flore_bordures.py) ajoute dans le Bois du sud 14 jeunes arbres et cépées, dont huit noisetiers. Trois troncs couchés, 84 fougères et des groupes de fragon, d’anémones et de digitales étagent le bord du chemin.
- Le même semis a retenu 180 poses le long du chemin du lac, 204 en aval de la chute, 110 dans le district est et 320 en face. Ces nombres comprennent les pierres et les plantes. Les massettes, iris et linaigrettes suivent les dessins successifs de la grève. Les taches rocheuses portent des bruyères et genêts à Dalhari, plus de fougères et de fragon dans le défilé. La combe de Rēzeru reste sèche et dénudée.
- À la hauteur du cadran, le [matériau des brins](../../jeu/plateau/flore_brins.gdshader) ménage les graduations en réduisant localement les touffes. La zone centrale conserve de l’herbe.

Le registre FL01 compte désormais 426 431 arbres, 125 727 pierres et 652 520 autres poses. Les mêmes exclusions s’appliquent aux troncs, aux toits et aux couloirs de marche. [Fabrication et vérification](fabrication.md#reprises-de-la-promenade-035).

### La prairie de la chute et ses versants · reprise du 29 décembre 2026

Les [hauteurs de la prairie au couchant, épisode 1 à 05 min 59 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ01-0359000-prairie-cascade.jpg) et la [rive de la chute à 05 min 40 s](https://github.com/goldaj/aincrad-visual-references/blob/f84f57670d763228df532e37b13130865d284036/etages/001/anime/AJ01-0340000-cascade-arc-en-ciel.jpg) montrent des bandes d’arbres sombres entre des épaulements éclairés. Le plan du jeu garde sa géographie. Le [semis du vallon](../../outils/plateau/flore_prairie.py) fait passer les lisières en biais sur la pente, interrompues près de la rive. Une bande plus étroite de conifères sépare deux replis au second plan. Les iris, rosettes, fleurs et pierres gardent deux accès pour voir le revers de la chute. Les espèces, le détail de chaque touffe et les courbes des pâtures restent propres au projet.

Sur la [corniche](terrain.md#la-corniche-au-couchant), les chaumes suivent la trace et s’abaissent au passage entre les pointes de travertin. Les premières mèches, trop hautes dans la vue en marche, cachaient le pied du jet. Le bouquet du premier plan, ses pétales, le gravier et les brins courts appartiennent au modèle fin. Les autres bouquets utilisent le même mécanisme de relais que les jardins. Une modification ultérieure du contour de l’eau nécessite de reprendre les dégagements, les appuis et les ombres.

Après le modelage du bassin et des pentes en deuxième passe, le semis des extérieurs donne 433 019 arbres, 125 703 pierres et 655 308 autres plantes. La médiane de la couverture au pied des arbres vaut 0,983. Les graminées orientées par le vent et les plantations propres aux îlots sont décomptées séparément. La [comparaison locale](../../outils/README.md#confronter-les-deux-images-sur-le-poste-de-travail) conserve une réserve sur la densité de la lisière au nord de l’eau.

### Îlots de la Cité et saules des Sources · 29 décembre 2026

Dans la [plongée de l’épisode 14 à 14 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/27e5e8fed3cc8a50e8a425556fc047bb6ec290d5/etages/001/anime/AJ14-0890000-cite-bassin-et-place-vue-fin.jpg), les îlots du jardin sont bas, avec quelques silhouettes élancées au milieu de l’eau. Les [peupliers de la promenade](../../outils/plateau/flore_bassin.py) constituent une interprétation de ce port. Six essences forment les rives. Le registre ne déduit aucune espèce de l’image. À la première génération, quelques têtes dépassaient les 40 m que code le canal rouge de l’ombre. La hauteur cible est désormais ajustée avant export, le contrôle d’origine est inchangé. Le [pavillon](../../outils/plateau/bati_pavillon.py) garde ses deux rangs de colonnes sous l’étage vitré. La vérification des couronnes englobe le nouveau haut des rampants.

La même relecture a révélé que la reprise de la lèvre devant la [cascade de l’épisode 1 à 05 min 40 s](https://github.com/goldaj/aincrad-visual-references/blob/27e5e8fed3cc8a50e8a425556fc047bb6ec290d5/etages/001/anime/AJ01-0340000-cascade-arc-en-ciel.jpg) avait supprimé les deux saules. Leurs anciens pieds étaient dans l’eau. Deux saules sont replacés au nord-ouest, sur terre ferme et en dehors du couloir de visée. Sur le premier état corrigé, les 432 568 cimes sont encodées. L’écart maximal d’appui au sol est inférieur à 0,16 mm hors flexion des racines. Aucune des 393 proximités de troncs et des 658 proximités de couronnes autour des ouvrages suivis ne donne de contact. Refaire le contrôle ciblé `flore_controle.py --toits` après changement d’un de ces gabarits.

#### Retrouver les prés sur la rive des Sources

Sur [AJ01 · 05 min 40 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ01-0340000-cascade-arc-en-ciel.jpg) et [AJ01 · 05 min 59 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ01-0359000-prairie-cascade.jpg), les bosquets sombres laissent voir les prés obliques. Les deux images ont été examinées directement. L’emplacement précis des couloirs de vue, les essences et le nombre de pieds sont des choix de promenade.

L’[éclaircissage](../../outils/plateau/flore_prairie.py) fait varier la taille et la densité de plusieurs bosquets en suivant les replis du terrain. Le premier essai avait aussi supprimé une essence témoin du bassin. Les bouquets de la halte aux iris, dont les saules implantés à la main, gardent maintenant leur place. Dans les 67 m autour du bassin, le contrôle passe de 292 arbres de onze essences à 113 arbres de neuf essences dont aulne et saule. La carte d’ombre est recalculée sur les 431 133 arbres du plateau. Les 125 724 pierres et 655 209 autres plantes sont l’état du semis de cette passe. Sur les 119 traversées relues, le dégagement latéral minimal est de 1,642 m. Les 420 couples de proximité avec le bâti et les 658 voisinages de couronnes autour des cinq ouvrages restent sans contact. Conserver le débouché du sentier de la halte et les deux vues entre les arbres.

**Rives du parc · 30 décembre 2026.** Sur [AJ14 · 14 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ14-0890000-cite-bassin-et-place-vue-fin.jpg) du fonds fourni, les trois masses de végétation posées sur l’eau n’ont pas la même silhouette. [AJ01 · 02 min 11 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ01-0131000-cite-panorama.jpg) donne leur échelle dans la ville. La présence de petits arbres et la répartition des espèces relèvent du projet. Dans [le semis du bassin](../../outils/plateau/flore_bassin.py), `berges` laisse les peupliers comme sujets hauts. Les noisetiers et les aubépines se regroupent sous leurs cimes. Les fougères et le fragon passent vers l’ouest, les iris près du milieu et les asters vers l’est. La traversée et le seuil du pavillon gardent leur dégagement. La méthode de [placement des instances dans Godot](https://docs.godotengine.org/en/stable/tutorials/3d/using_multi_mesh_instance.html) sert ici à varier l’orientation et la taille dans les groupes de chaque cellule.

Après l’exclusion d’un ligneux et de 41 plantes au droit du bâti, la région `parc-berges` contient 10 noisetiers, 6 aubépines et 461 plantes basses. Ces ajouts et le [retour des ateliers](bati.md#du-jardin-aux-toits--30-décembre-2026) donnent ensemble 430 909 arbres, 655 624 autres végétaux et 125 723 pierres sur le plateau. Refaire le semis après l’implantation des ateliers. Recalculer les ombres et les saillies à partir du même état avant de relire `flore_controle.py --toits`. Le premier essai conservait un auvent en travers d’un tilleul à chacun des trois niveaux de détail. Après recalcul, 540 rapprochements de tronc et de charpente et 666 vérifications de couronnes sur les ouvrages ouverts donnent zéro contact. Les 119 tracés vérifiés laissent au moins 1,642 m en latéral. Revoir aussi à pied `bassin_rive` et `galerie_lac`, à hauteur des touffes et sous la galerie. Ces deux vues sont extrapolées.

### Luzerne et épis au couchant

La prairie de [AJ01 · 03 min 19 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ01-0199000-prairie-ouest.jpg) montre une herbe rase très verte entre deux bordures fleuries, quelques pierres et un trait de terre nue. Dans [AJ01 · 21 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ01-1275000-prairie-sortie.jpg), le contre-jour transforme un champ plus haut en bandes d’or, de cuivre puis de brun. Les deux vues ont été examinées directement. Leur distance, leur raccord par le col, les espèces et l’heure du retour sont des choix de la promenade. Garder la [traversée de la prairie](terrain.md) libre dans les deux sens et les deux positions de marche à découvert.

**Fabrication.** La [répartition des plantes](../../outils/plateau/flore_prairie.py) fait varier les massifs de chaque côté de la sente. [Fétuques](../../outils/plateau/fetuques.py) pose 91 946 touffes en 74 cases de 6 m, indépendantes du premier semis. Le [chargement](../../jeu/plateau/fetuques.gd) utilise des MultiMesh à proximité. Le [tutoriel de GDQuest sur l’herbe dans le vent](https://godotshaders.com/shader/stylized-grass-with-wind-and-deformation/) a servi pour la flexion sous les pas et la variation de l’amplitude entre le pied et la pointe. Chaque touffe porte sa propre énergie, sa position dans le massif, la maturité de ses épis et une graine de variation. Les sept lames gardent leurs attaches au sol. Le [calcul de la lumière du pré](../../jeu/plateau/epis.gdshaderinc) est commun aux deux tailles de brins. La première tentative, qui colorait tout le champ en fonction du rayon du regard, traçait des lignes continues. La teinte dépend à présent des positions dans le monde et varie d’une touffe à l’autre.

**Contrôle.** Après régénération, le semis principal contient 433 172 arbres, 125 713 pierres et 655 410 autres plantes dans 153 085 cellules. `python -B outils/plateau/fetuques.py --verifier` relit les 3 573 702 octets et trouve au plus 0,129 mm d’écart entre le pied d’une touffe et le sol. En Ultra avec les mêmes poses et 1 920 × 1 080, la médiane RVB du cœur du pré de jour passe de (180, 244, 128) à (167, 239, 105) pour (157, 242, 95) dans le plan animé. Le champ du soir passe de (207, 112, 80) à (207, 138, 114) pour (212, 145, 113). Rectangles de [nuances.py](../../outils/plateau/nuances.py) ramenés à 960 × 540, (398, 204)–(674, 317) puis (355, 231)–(605, 332). Ces mesures complètent la lecture des silhouettes. La sente paraît encore plus courte, les fleurs sont plus fournies et la pointe du jardin du soir descend plus droit que dans les deux plans. Les figures et les incrustations de l’animé restent hors du décor.

#### Relecture à hauteur de marche · 30 décembre 2026

Les deux vues de la prairie de 2012 se comparent depuis le même sol en Équilibré à 1 600 × 900. Sur [AJ01 · 03 min 19 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ01-0199000-prairie-ouest.jpg), garder la diagonale claire de gauche et les deux petits cailloux au-delà de la cuvette. Sur [AJ01 · 21 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ01-1275000-prairie-sortie.jpg), viser les strates de paille blonde et de terre rouge jusque sous l’île des Ardoises. Les fétuques, les fleurs sur les bords, le relief de la cuvette et le choix des essences sont des extrapolations. Le [semis](../../outils/plateau/flore_prairie.py) réduit les trois pierres du milieu, modifie le dessin des bouquets du col et abaisse les fleurs des épis. La [lumière des prés](../../jeu/plateau/pres.gdshader) rend les bords à l’herbe rase près de la piste et sépare adret et revers au coucher du soleil. Conserver les deux côtés du passage à pied et la lecture du [profil des îles](terrain.md#sous-la-lèvre-le-même-crochet-au-revers--30-décembre-2026).

Bilan du semis du plateau à ce stade après la reprise des jardins de Tolbana. Relancer `flore.py`, `ombres_futaie.py` puis `flore_controle.py`. Le lot donne 431 024 arbres, 125 723 pierres et 655 163 plantes. Sur les 25 098 implantations, les 537 couples proches d’axes et les 658 couples de couronnes retenus autour des cinq ouvrages ouverts restent sans contact. Les grands prés conservent des îlots de fleurs plus fournis que le dessin. Les feuilles et les brins changent avec le vent.

### Les quatre fourches du bois de la tour

Dans le [plan de la forêt à 10 min 21 s de l’épisode 2](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-0621000-bois-cartouche.jpg), le cartouche identifie le champ forestier du premier étage. Examen direct de l’image de 2012. Deux grands fûts moussus encadrent des troncs plus minces. La limite des fourrés monte à droite, le bord ocre d’une piste interrompt le vert au milieu. Le jour arrive de la gauche. Les essences, les distances, le tracé de la sente et sa position précise par rapport à la tour sont des interprétations. La seconde lecture remplace le cadrage d’essai, qui ouvrait le ciel au-dessus d’un tronc unique. Conserver la distinction avec la clairière du roman.

**Accès.** `lierre` place l’œil à 2 867 / 7,432 / −3 913 m dans le jeu, à 1,67 m du sol, soit X 33 et Z −3 695 m sur la V2. Regarder à 47,25° à l’ouest du nord, inclinaison −6,37°, champ vertical 40,94°, maintien de l’aplomb 0,97. La [marche entre les coudes](../../outils/plateau/cotes.json) fait environ 29,42 m dans un sens. Tourner devant le premier orme puis contourner le galet à la sortie. Avant tout nouvel accès à la tour, garder le passage libre dans les deux sens et conserver le jour à hauteur d’œil. La position et la visée sont transmises à la carte par les données de travail du 001.

**Construction.** Les [arbres de la trouée](../../outils/plateau/flore_trouee.py) s’élancent au-dessus des rejets. Les nouveaux sujets mesurent de 24,86 à 34,14 m. La [forme des fourches](../../jeu/plateau/rameaux.gd) varie avec la tige. Le [tutoriel sur SurfaceTool](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/surfacetool.html) a servi pour les attributs avant chaque sommet et les normales lissées après indexation des triangles. Une première greffe flottait après le rejet de son orme. Les listes de [la pépinière](../../outils/plateau/flore.py) lient à présent chaque branche à la pose réelle et à la hauteur de flexion de son hôte. Un emplacement refusé pour l’un des quatre arbres arrête la génération. La relecture des poses et des tailles trouve exactement deux hêtres et deux ormes aux quatre endroits. Les [graminées](../../outils/plateau/fetuques.py) ajoutent ici 13 385 touffes localisées. Le couvert forestier n’exclut plus les laîches de cette zone. On continue d’écarter routes, dalles et eau.

**Lumière.** Le [guide de Godot sur les volumes de brume](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html) a orienté la répartition des variations de densité. Les grandes masses appartiennent à [l’air sous les cimes](../../jeu/plateau/penombre.gdshader), les détails fins aux mousses sur l’écorce. Les [trouées](../../jeu/plateau/trouees.gd) éclairent la poussière jusqu’à la première surface opaque. La brume de premier essai avait effacé les rangées du fond, le reflet s’étendait à droite sur le tronc voisin. L’ouverture qui éclaire la clairière est maintenant située dans le bois et son reflet dépend de l’orientation du regard.

**Résultats au 29 décembre.** 433 196 arbres, 125 713 pierres, 655 694 autres poses. Les trois semis fins totalisent 105 331 touffes en 86 cases, avec 0,129 mm d’écart maximal à la racine. Après le détour devant l’orme, 18 sondes réussissent avec [points_de_vue.gd](../../outils/plateau/points_de_vue.gd) et `--vues=lierre --relier=entreeFutaie,aupreOrme,chablis,lierre,fougeres,grandsFuts,pasGalet,reversBois,debouche`. Le contrôle `flore_controle.py --toits` exclut tout contact pour les 414 couples d’axes et les 658 couples de couronnes retenus. Les images du coude à 55° montrent la continuité dans les deux sens. Elles n’attestent pas le confort dans un casque.

En Ultra, 1 920 × 1 080, même position et même décentrement, le premier rendu conservait une dominante sombre dans l’écorce gauche et un reflet à travers le hêtre de droite. Sur la grille 960 × 540 de [nuances.py](../../outils/plateau/nuances.py), la médiane RVB dans (175, 260)–(230, 382) est passée de (57, 82, 56) à (103, 142, 95) pour une référence à (104, 142, 95). L’herbe dans (392, 345)–(584, 388) est passée de (92, 127, 73) à (110, 147, 80) pour (112, 152, 83). Le premier plan conserve des frondes plus grandes que celles du dessin. Les intervalles entre les troncs arrière laissent voir plus de lumière. L’absence de silhouettes humaines fait partie du périmètre de la promenade.

#### Le coude des hêtres à l’aller et au retour · 30 décembre 2026

**Relecture en Équilibré.** Comparer [AJ02 · 10 min 21 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ02-0621000-bois-cartouche.jpg) et le regard `lierre` à 1 600 × 900. Le tronc de droite porte un éclat oblique au-dessus d’une zone sombre. Au fond, une bande d’ocre traverse les jeunes pousses. Le [traitement du sous-bois](../../jeu/plateau/penombre.gdshader) s’appuie sur les positions des fûts et la profondeur devant chaque rayon. Le revers de l’écorce reçoit une lumière plus froide. La largeur et la pente des ouvertures dans les frondaisons sont inventées. Le premier essai produisait deux bandes pâles trop franches. Une passe à pied devant les fougères et au retour révélait aussi des stries dans les plans lointains. L’échantillonnage de l’ombre portée utilise à présent une maille plus large et un niveau filtré de la texture.

Sur la grille de 960 × 540, le pied droit dans (761, 337)–(843, 456) passe d’une médiane de (115, 140, 80) lors d’un essai intermédiaire de cette reprise à 1 280 × 720 à (80, 103, 52) pour (72, 101, 59) sur la planche. La zone d’herbes dans (455, 359)–(600, 398) donne (113, 149, 75) pour (113, 155, 79). Les jours autour de la piste restent plus larges et les frondes plus nettes que dans l’animé. La lumière varie pendant la visite. Garder la trouée ouverte lors de tout nouveau semis.

### Sous le tilleul de Tolbana

Sur la [vue d’ensemble de jour](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-0015000-tolbana-place.jpg) et le [retour du soir](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-0490000-tolbana-nuit.jpg) de l’épisode 2, directement examinés, la bordure change de direction au droit d’un groupe de buis. Le [jardin de la place](bati.md#le-jardin-et-le-porche-de-tolbana) garde le tilleul en V2 à 193,20 et −3 074,65. Treize fourches rejoignent le bois, les petits bouquets de feuilles occupent le pourtour de la cime. Les deux massifs d’origine sont couverts par un seul jardin. Les lits de fétuques s’arrêtent avant la pierre, le tronc, la caisse et le bassin. Le semis du 001 porte à 140 021 le nombre de touffes sur 106 cases, y compris les prairies occidentales et la forêt. Écart de cote maximal de 0,129 mm pour leurs pieds au repos. Les 433 196 arbres, 125 713 pierres et 655 671 autres plantes du fichier général restent contrôlés séparément. Le découpage est une interprétation pratique des deux vues. Vérifier les silhouettes de profil et de face avant de reprendre cette taille de buis ailleurs.


Les [quatre buis sous la lumière du soir](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ02-0490000-tolbana-nuit.jpg) forment trois silhouettes distinctes dans la vue plongeante. Leurs pousses basses sont portées par les mêmes axes que les couronnes. Les ombres suivent leurs rayons, de 0,19 à 0,45 m environ. Le [retour dans le jardin](bati.md#de-la-toile-carmin-à-la-vasque--30-décembre-2026) explique pourquoi le buis isolé reste en retrait du chemin. Lors d’une reprise du massif, vérifier la jonction de l’herbe et des premières branches à pied dans la rue et en vol à 4,30 m.
