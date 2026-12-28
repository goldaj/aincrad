# Passages du premier plateau · 0.5.1

**[Installer et jouer sur Windows x64](https://github.com/goldaj/aincrad/releases/download/v0.5.1-passages/Aincrad-Windows.zip)** · [Version portable](https://github.com/goldaj/aincrad/releases/download/v0.5.1-passages/Aincrad-v0.5.1-Windows-x64.zip) · [Notes de version](https://github.com/goldaj/aincrad/releases/tag/v0.5.1-passages) · [Installation](README.md#première-sortie) · [Prochaines étapes](../strategie-long-terme.md#du-premier-au-deuxième-plateau)

À l’ouest de Dalhari, on peut quitter le bois d’Horunka, traverser la montagne par la grotte et ressortir sur le belvédère. À l’est, une seconde voie passe sous les ruines de Medai. Au nord du plateau, la tour s’ouvre sur un premier labyrinthe. Les trois visites se font en solo sur écran. Les [dix bâtiments d’Horunka](../horunka/interieurs.md) restent ouverts.

## Choisir une promenade

Dans le ZIP principal, lancez `Installer-Aincrad.exe` puis choisissez **Installer et jouer**. Avec `Aincrad.exe`, **Entrée** vous place sur la grande place de la Cité du Départ. Ouvrez **M → Passages**, choisissez un des trois lieux et cliquez sur un accès extérieur à droite. Pour commencer devant la grotte, utilisez directement **`Aincrad-Passages.cmd`**.

| En promenade | Commande |
|---|---|
| Entrer ou sortir | Approchez à pied et regardez le seuil. À l’invitation, appuyez sur **E** ou sur **B** à la manette. Un bref fondu marque le changement de décor. |
| Observer la lumière naturelle | **L** ou **haut de la croix directionnelle** éteint et rallume la lanterne. |
| Se repérer sans interrompre la marche | **Tab** affiche ou masque la mini-carte. **V** alterne entre le couloir, les environs et le plan entier. La flèche indique la position et le regard. |
| Chercher son chemin | **M** ouvre directement le plan du lieu. Survolez un nom pour le situer. **Masquer le tracé** retire le fil du parcours sur les deux cartes. Le bouton **Plateau** ramène à la carte extérieure. |
| Changer de point de vue | **F** détache la caméra. **G** permet de se poser sur un sol accessible. **F** revient au point de départ du vol. Les seuils se franchissent à pied. |
| Rentrer immédiatement | **R** ramène devant la tour-horloge de la Cité. Pour le village, **M → Plateau → Maisons** donne accès aux dix perrons. |

## Grotte d’Horunka

[![Reliefs de la grande chambre sans lanterne, jour entre les aiguilles au fond](passages/grotte.png)](passages/grotte.png)

À la première fourche, tournez à gauche pour trouver la poche des gouttes. Éteignez la lanterne près du bassin. De retour à la fourche, prenez cette fois à droite et gardez la direction du belvédère. Dans la chambre des aiguilles, le jour découpe les silhouettes des concrétions. Les 64 marches du fond font passer de 10,40 à 21,80 m. Pour changer la lecture de la descente, repartez du belvédère.

[![Rive irrégulière du bassin et concrétions sous le puits de jour](passages/bassin.png)](passages/bassin.png)

**Finition 0.5.1.** Les lèvres de calcite au bord des deux bassins n’ont plus la même courbe. À la verticale des impacts dans l’eau, les concrétions rejoignent la roche. Des cristaux clairs, des mycènes et des plantes basses ponctuent les creux. Les deux versants portent des feuillages différents. La sortie haute laisse la place dégagée devant le belvédère.

[![Mini-carte en marche au premier embranchement de la grotte](passages/fourche.png)](passages/fourche.png)

**Appui narratif.** Dans le premier SAO, le récit annexe *The Seventh Day* situe la voie naturelle au nord d’Horunka. Le [relevé en traduction anglaise, L046 et L048–050](../cartes/001-v2/donnees/lectures.csv), distingue sous-bois, brève prairie, terre et herbes à l’entrée, gravier, fissures humides et au moins deux embranchements. La lumière arrière se perd. La grande chambre d’environ **20 × 35 m** reste lisible sans torche grâce au jour du fond. La longueur de l’ensemble et la hauteur des voûtes restent inconnues. Le texte japonais de ces passages reste à contrôler.

**Choix du projet.** À partir du [plan V2](../cartes/001-v2/donnees/interieurs.json) `grotte`, la visite suit 487,89 m d’axe, une largeur de référence de 4,70 m, neuf salles et six tracés secondaires. La forme des dépôts, les deux poches d’eau, les champignons, les reflets colorés, l’éclairage d’appoint et les marches sont des choix de conception. Conserver la ligne de vue entre les aiguilles à l’entrée de la chambre. Elle permet de repartir sans dépendre de la carte.

## Ruines de Medai

[![Les deux files de colonnes et le canal sec, au cœur des ruines](passages/medai.png)](passages/medai.png)

En partant de la porte en ruine, descendez au parvis englouti. Le jour tombe entre les colonnes sur une rosace. Après les niches, retrouvez l’axe du canal sec. Près de la remontée, une bifurcation permet de rejoindre les dalles fendues. Le palier des fougères annonce les deux dernières volées. Le portique du haut s’ouvre sur l’autre versant.

[![Le puits de jour du parvis, les colonnes et les niches de pierre](passages/parvis.png)](passages/parvis.png)

**Finition 0.5.1.** La frise verte des fûts extérieurs revient sur les marches. En bas, les chapiteaux intacts alternent avec des tambours couchés et des cassures à nu. Les joints portent du lichen, les voûtes du canal ont perdu des pierres et les vasques sur le côté sont à sec. Garder dégagés le fond du canal, les passages entre les piles et les deux paliers.

**Appui narratif.** [L046](../cartes/001-v2/donnees/lectures.csv) place le franchissement oriental dans des ruines au nord de Medai. Le canyon et la grotte occupent deux voies distinctes. La traduction de *Memorable Song* [L098](../cartes/001-v2/donnees/lectures.csv) conserve un motif souterrain oriental dans la version du film *Progressive*. Cette variante reste séparée du premier récit. Aucune de ces indications ne cote le parcours.

**Choix du projet.** Le plan `ruines` donne 421 m d’axe, une largeur de référence de 6,40 m, onze salles et huit tracés secondaires. Les colonnes, l’atrium, le canal de 57 × 15 m, les lichens et les lianes donnent des repères aux bifurcations. La première volée descend de 8,50 à 1,30 m sur 42 marches. Après la galerie en pente douce, les trois autres remontent de 4,20 à 8,20 m, puis à 12,20 et 22,40 m en 24, 24 et 60 marches. Préserver les paliers, le débouché du portique et les vues en travers du canal si les ruines changent.

## Tour du labyrinthe

[![Entrée méridionale de la tour, battants bruns et deux feux](passages/tour.png)](passages/tour.png)

[![La sphère armillaire du vestibule et le cadran au fond](passages/vestibule.png)](passages/vestibule.png)

**Finition 0.5.1.** Une sphère armillaire éclaire la rose du vestibule. Les salles latérales se distinguent par leurs panneaux, leurs plafonds à caissons et leurs objets de pierre ou de métal. Les banquettes de la halte portent des rouleaux de voyage, une besace et des feuilles dessinées. Au-dessus du dernier escalier, les suspensions et les nervures soulignent le pourtour de la verrière. Ces objets sont des repères de décor. Le palier ne commande aucune transition.

La porte sud conduit au **premier niveau d’une seule tour du plateau 001**. Repérez la salle de repos aux bannières rouge et bleue. Au-delà, suivez les arches vers l’est, puis le grand axe des colonnes. Une verrière circulaire éclaire la dernière volée. Au palier, la porte est fermée. Revenez en sens inverse ou choisissez un accès extérieur sur la carte.

| La salle de repos | La montée au palier |
|---|---|
| [![Pierre claire, bannières et rose des vents](passages/repos.png)](passages/repos.png) | [![Volée sous la verrière](passages/escalier.png)](passages/escalier.png) |

**Origine des repères.** Le [passage japonais d’*Aria* indexé en L033](../cartes/001-v2/donnees/lectures.csv) situe tout au nord le fût de 300 m de diamètre et de 100 m de haut. Les traductions [L040 et L042](../cartes/001-v2/donnees/lectures.csv) indiquent des dalles de pierre froide dans les salles de repos. Elles placent au **vingtième niveau interne** la grande salle et le passage derrière le trône. Le [colimaçon](../sources/aria.md) vers le plateau 002 appartient à cette autre extrémité de la tour. Son tracé et le seuil à mi-falaise du plateau suivant restent à traiter séparément. La confrontation de ces détails au texte japonais reste ouverte.

**Choix du projet.** Le plan `tour-01` propose un axe de 436 m et de 5,25 m de large, 67 salles et 115 tracés secondaires. Le couloir courant laisse 4,23 m sous plafond. À la rotonde, une trémie porte la voûte à 8,92 m et donne la place nécessaire aux 26 marches. Le palier est à **+4,60 m**. La position des salles, les rosaces, le code des étoffes, les luminaires, le pas vertical et la volée droite sont proposés pour ce premier essai. La suite comprendrait dix-neuf autres niveaux internes, à étudier avant de les ouvrir.

[![Plan du niveau témoin, joueur à la salle de repos et parcours principal en surbrillance](passages/plan.png)](passages/plan.png)

## Reconnaissance et raccords

**Avis sur les décors.** Dans l’[épisode 2 de 2012, AJ02](../visuel/02.md), les plans de 00:11–00:18 et 10:53 donnent à voir la tour claire, presque uniforme, en partie noyée dans le ciel. Vers 10:59, un double battant brun à reliefs symétriques apparaît entre deux feux. La coupe laisse la position exacte de cette porte incertaine. Pour le seuil sud, le jeu conserve cette symétrie, les feux latéraux et l’opposition entre le bois et le fût clair. L’encadrement bleu et or, les motifs et la lumière extérieure relèvent du projet. Les files de colonnes de la salle terminale, visibles plus tard dans l’épisode, ne fixent pas la distribution de ce niveau.

Aucune planche de roman identifiée dans le [corpus consulté](../lectures.md) ne permet ici de fixer le dessin des trois parcours. Pour la grotte, la comparaison porte sur la lumière derrière les aiguilles et la taille de la chambre. Pour Medai, seul le type de passage est étayé. Le canal couvert sert à s’orienter dans la création du projet. Garder les [comparaisons iconographiques](revue.md#contrôle-de-reconnaissance-des-lieux-emblématiques) ouvertes si une planche est retrouvée. Les images de cette page sont exclusivement des captures du jeu créé pour l’atlas.

**Points de vue.** Œil à 1,67 m du sol, champ vertical de 68°, cadre 16:9. Les [poses de contrôle](../../jeu/rendu/visite_passages.gd) utilisent des coordonnées locales converties ici en coordonnées du jeu. Sans indications à l’écran, on peut comparer les profils de la roche à contre-jour dans la grotte (X −283, Z −1 634, nord), la perspective du canal à Medai (5 054, −1 924, ouest) et l’axe des vantaux de la tour (2 751, −4 331,50, nord). En réaffichant la carte, les cinq accès conduisent devant les ouvertures. Les points intérieurs servent à lire le plan. Le déplacement rapide s’arrête dehors.

### Retrouver les cinq seuils

Le [registre de jeu](../../jeu/monde/passages.json) conserve les centres, les cotes, les stations et les courbes des [plans V2](../cartes/001-v2/donnees/README.md#galeries-et-tour). Le nord est vers Z décroissant. X du jeu vaut X de la carte + 2 834 m et Z du jeu vaut Z de la carte − 218 m. Les altitudes Y sont en mètres. Le paramètre de lancement `--repere` part de 1. Les indices du [code des seuils](../../jeu/plateau/passages.gd) partent de 0.

| Accès extérieur | X | Z | Y extérieur | Y intérieur | Lancement après `--` |
|---|---:|---:|---:|---:|---|
| Grotte, bouche sud | −441 | −1 360 | 3,45 | 3,45 | `--repere=18` |
| Grotte, belvédère | −283 | −1 701 | 21,80 | 21,80 | `--repere=34` |
| Medai, porte en ruine | 5 126 | −1 810 | 8,434 | 8,50 | `--repere=50` |
| Medai, portique supérieur | 4 964 | −2 009 | 22,40 | 22,40 | `--repere=51` |
| Tour, porte sud | 2 751 | −4 351 | 0,02 | 0,02 | `--repere=43` |

La déclivité devant la porte en ruine explique les 6,6 cm entre terrain et plancher. Le fondu place les pieds de part et d’autre du seuil. L’invitation commence à 5,85 m devant la façade dans l’axe du passage. À l’intérieur, revenez à moins de 3,90 m de l’issue. Le retour dépose le visiteur face au chemin extérieur, à 3,17 m du seuil choisi. Garder indépendants les accès d’un même lieu. Pour une future reprise de partie, associer l’identifiant du lieu au seuil, au niveau, à la position et au regard. Les numéros du menu ne constituent pas une identité durable.

## Fabrication et lumière

Le [calcul du plan](../../outils/plateau/passages_plan.py) réunit les couloirs et salles avant de bâtir les murs. Un contour découpé sur une grille suit la grotte. Les maçonneries partagent les mêmes coupes aux changements de pente. Le [générateur Blender](../../outils/plateau/passages_blender.py) et les [motifs réutilisables](../../outils/plateau/passages_motifs.py) produisent trois volumes indépendants et une bibliothèque de formes. Les graines de variation restent dans les scripts. Les exemplaires répétés s’appuient sur les pivots de cette bibliothèque.

- Les sections des concrétions et des strates se raccordent par des boucles ordonnées, avec un départ commun pour éviter la torsion. Le [tutoriel Blender 4.5 sur le raccord entre boucles](https://docs.blender.org/manual/fi/4.5/modeling/meshes/editing/edge/bridge_edge_loops.html) a guidé cette construction.
- Le marcheur garde sa capsule. Sol, murs et obstacles principaux utilisent des surfaces statiques sur la couche de masque 32. Sous les marches visibles, les rampes évitent les secousses. Les petits ornements restent hors collision. Voir le [guide des formes de collision 3D de Godot](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html).
- Le [guide Godot des environnements et du post-traitement](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html) a servi au réglage de la lumière ambiante, du brouillard, des halos et de la courbe ACES. Un environnement propre aux deux caméras garde le ciel extérieur intact. Les [surfaces](../../jeu/plateau/passages.gdshader) et les [rais](../../jeu/plateau/rais.gdshader) suivent les réglages du joueur. La sélection des lumières suit aussi la caméra en vol.
- Le [son](../../jeu/ambiance.gd) reprend le clapot du projet près des bassins. Les pas passent par une réverbération propre au lieu. La sortie restaure les sons et les matériaux du sol extérieur.

- Les projections sur trois axes du [guide des matériaux de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html#triplanar-mapping) servent à raccorder le grain des pans obliques. Les pentes de la roche sont mélangées près de la caméra dans le [matériau des passages](../../jeu/plateau/passages.gdshader). Le mouvement de l’eau suit les impacts sous les pointes.
- Le [guide du biseau dans Blender 4.5](https://docs.blender.org/manual/id/4.5/modeling/meshes/editing/edge/bevel.html) a servi pour les filets des appliques, les sertissages des [bronzes](../../outils/plateau/passages_bronzes.py) et le [portail extérieur](../../outils/plateau/bati_labyrinthe.py). Les chanfreins sont construits dans les profils. Les générateurs de la [grotte](../../outils/plateau/passages_calcaire.py), de [Medai](../../outils/plateau/passages_medai.py) et de la [tour](../../outils/plateau/passages_tour.py) restent séparées. Les [plantes des seuils](../../outils/plateau/passages_lisieres.py) se greffent sur les pierres du lieu.

À l’entrée, seul le volume demandé accompagne les motifs partagés. Le monde extérieur est masqué, son traitement est suspendu et les contacts changent de couche. Le monde reste en mémoire. La sortie libère la salle, ses lumières et ses ressources locales avant de rétablir les contacts et la vue du plateau. Cette solution tient pour une visite locale. Le futur changement de plateau nécessitera une politique de chargement distincte.

### Reproduire les passages

Depuis la racine du dépôt, avec Blender 4.5.17 et Godot 4.8 sur le chemin des exécutables, choisissez entre reconstruction et réexport. La reconstruction réécrit les sources Blender. Conservez toute retouche manuelle avant de la relancer.

```powershell
# Reconstruction depuis les plans et les scripts
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/passages_blender.py

# Pour les seuls abords extérieurs, reconstruire aussi les seuils et le portail
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/dalhari_blender.py
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/bati_blender.py -- --banque tour

# Ou réexport des maillages après une retouche de la source
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/ensembles_blender.py -- sources/plateau/Passages.blend .

# Puis import des ressources et contrôles du projet
godot --headless --path jeu --import --xr-mode off
python -B outils/horunka/ressources.py
python -B outils/horunka/source_blender.py
```

La [source éditable](../../sources/plateau/Passages.blend) contient 91 objets. Le réexport des trois scènes réouvertes a reproduit à l’octet près les quatre [GLB des passages](../../jeu/art/passages), les treize de [Dalhari](../../sources/plateau/Dalhari.blend) et la [banque de la tour](../../sources/plateau/Bati-tour.blend). Le réexport seul conserve le registre des emplacements. Si l’axe, les cotes, les pivots ou les obstacles changent, mettre les générateurs en accord et reconstruire également le registre. Dans la tour, `axe` ajoute le point de retour sur le palier au tracé du plan. Les `cotes` décrivent le sol du niveau 1. La hauteur du palier vient de `volees`.

## Revue de direction sur PC

La [0.5.0](https://github.com/goldaj/aincrad/releases/tag/v0.5.0-passages) avait reçu un avis technique favorable. Le joueur a ensuite jugé sa finition en dessous du niveau d’Horunka. La direction retient la **0.5.1** pour diffusion le 28 décembre 2026 après comparaison de 27 cadrages des deux versions en Équilibré, le soir à 55°, puis revue des vues à hauteur d’œil de la distribution installée. Les cadrages personnels restent locaux.

Ont compté dans cette décision la continuité de la rive et des gouttes, la lecture du jour au-delà des aiguilles, les ruptures et la végétation de Medai, la variété des salles et la séparation claire entre le vestibule et le palier. Le contrôle a repris la tour claire et les deux battants avec feux décrits dans [la comparaison AJ02](#reconnaissance-et-raccords). Aucun nouveau document ne fixe la forme des intérieurs. **L’appréciation de la nouvelle finition par le joueur reste ouverte.**

| Contrôle sur la distribution Windows x64 | Résultat et portée |
|---|---|
| `--passages` | 91 sur 91. Arrivées par la carte, marches depuis les cinq accès, lanterne, mini-carte, plan, vol et retour au sol, sorties, reprise du chemin, libération, retour à la Cité. |
| `--passages --album-passages` | 63 sur 63. Contrôle avec rendu Forward+ sous Vulkan, GTX 1070, en 1 440 × 810. Les prises de vue utilisent des positions fixes. |
| `--logis` | 114 sur 114 pour les dix visites du village. |
| `--secteurs --marche` | 353 sur 353. Trajets extérieurs, retour au sol, chargement, mesure des allures et franchissement du perron du restaurant à la marche puis en courant. |

Les deux sens de la grotte totalisent 973,35 m et ceux des ruines 839,29 m. Avec les 881,74 m aller-retour de la tour, le corps du joueur parcourt **2 694,38 m** à l’intérieur. La distance parcourue commence après le fondu et inclut les pentes. Aucun choc, rattrapage ou défaut d’appui relevé sur les cinq axes parcourus. Le plus grand déplacement vertical atteint 33,88 mm par pas de physique à 90 Hz.

Les branches ont fait l’objet de **3 014 sondages** du sol et du dégagement de la capsule, en écartant l’emprise de la montée centrale. Les rayons vers le haut partent à 6,1 cm au-dessus du sol. Le minimum jusqu’au plafond de collision atteint 3,90 m pour 465 points de la grotte, 6,26 m pour 482 points de Medai et 4,17 m pour 2 067 points de la tour. Ces sondages complètent les marches sur les axes principaux. Ils ne couvrent pas les recoins au pied de chaque décor.

Depuis le dossier décompressé, relancer uniquement le contrôle concerné par une modification.

```powershell
.\Aincrad.exe --headless --fixed-fps 60 --audio-driver Dummy --xr-mode off -- --controle --passages
.\Aincrad.exe --windowed --resolution 1440x810 --disable-vsync --fixed-fps 20 --audio-driver Dummy --xr-mode off -- --controle --passages --album-passages
.\Aincrad.exe --headless --fixed-fps 60 --audio-driver Dummy --xr-mode off -- --controle --logis
.\Aincrad.exe --headless --fixed-fps 60 --audio-driver Dummy --xr-mode off -- --controle --secteurs --marche
```

**Réserves.** Ces essais à pas fixe et sortie audio muette laissent à apprécier le confort, l’écoute réelle, la lisibilité sans tracé et le retour au jour. Ils ne donnent aucune mesure de fluidité sur une autre machine, en Ultra ou en Max. La visite des trois passages est réservée à l’écran. Les essais personnels du joueur et la suite en casque restent distincts. Aucune sauvegarde de progression, rencontre ou traversée vers le plateau 002 n’est activée.

La [suite prévue](../strategie-long-terme.md#du-premier-au-deuxième-plateau) commence par l’arrivée et Urbus sur le plateau 002, puis l’étude des deux extrémités de la liaison. La tour du premier plateau conserve son palier fermé pendant ces travaux.
