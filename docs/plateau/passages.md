# Passages et ascension de la tour · 0.6.2

**[Installer et jouer sur Windows x64](https://github.com/goldaj/aincrad/releases/download/v0.6.2/Aincrad.zip)** · [Version portable](https://github.com/goldaj/aincrad/releases/download/v0.6.2/Aincrad-Portable.zip) · [Notes de version](https://github.com/goldaj/aincrad/releases/tag/v0.6.2) · [Installation](README.md#première-sortie) · [Prochaines étapes](../strategie-long-terme.md#du-premier-au-deuxième-plateau)

À l’ouest de Dalhari, on peut quitter le bois d’Horunka, traverser la montagne par la grotte et ressortir sur le belvédère. À l’est, une seconde voie passe sous les ruines de Medai. Au nord du plateau, la tour rejoint le [plateau 002 et Urbus](#de-la-tour-à-urbus) par ses vingt niveaux. Les trois visites se font en solo sur écran. Les [dix bâtiments d’Horunka](../horunka/interieurs.md) restent ouverts.

## Choisir une promenade

Dans le ZIP principal, lancez `Installer-Aincrad.exe` puis choisissez **Installer et jouer**. Avec `Aincrad.exe`, **Entrée** vous place sur la grande place de la Cité du Départ. Ouvrez **M → Passages**, choisissez un lieu et cliquez sur un accès extérieur à droite. Choisissez la grotte d’Horunka pour commencer au pied de la falaise.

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

## Sous le palais de Fer Noir

**Priorité importante, lot différé en entier par le propriétaire le 29 décembre 2026.** Les [indications du plateau 001](../../etages/001.md) situent l’accès au-dessous du Palais. Ne pas confondre ce nouveau donjon avec la tour de Tolbana, la grotte d’Horunka ou les ruines de Medai. Aucun nouveau seuil de jeu ni repère de voyage n’en découle dans la passe des décors de surface.

Plans de [l’épisode 12 de 2012](https://www.swordart-online.net/aincrad/story/?id=ep12) examinés dans le fonds privé du projet. Les heures de montage donnent l’ordre de lecture. Elles ne mesurent ni distance ni profondeur.

| Vue | Indices à préserver lors de la reprise |
| --- | --- |
| [AJ12 · 07 min 40 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-0460000-palais-souterrain-escalier.jpg) et [AJ12 · 07 min 45 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-0465000-palais-souterrain-voute.jpg) | Grande volée de pierre sous un éclairage bleu, puis arcades sur colonnes et bord irrégulier de roche. Conserver un espace de retournement avant la descente. |
| [AJ12 · 09 min 29 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-0569000-palais-souterrain-plongee.jpg) et [AJ12 · 10 min 13 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-0613000-palais-voute-briques.jpg) | Reprendre les bandes latérales du dallage dans la vue en plongée. Contrôler aussi les joints des voûtes de briques depuis le dessous. |
| [AJ12 · 13 min 30 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-0810000-palais-couloir-porte-lumineuse.jpg) et [AJ12 · 13 min 45 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-0825000-palais-seuil-pierres-gravees.jpg) | La porte blanche donne un axe au couloir. Deux pierres coniques accidentées, marquées de rouge, détachent le seuil. Le bleu du passage précédent varie dans cette séquence. |
| [AJ12 · 14 min 00 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-0840000-palais-salle-blanche-bloc.jpg) et [AJ12 · 16 min 40 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-1000000-salle-blanche-vue-axiale.jpg) | Volume pratiquement vide, sol clair et réfléchissant, entrée rectiligne qui cadre le pavage sombre. Le bloc est sur l’axe d’arrivée. La vue haute ne montre que trois parois. |
| [AJ12 · 18 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/efd1c7417863315c60f5f62231e7612e54ebd51b/etages/001/anime/AJ12-1095000-salle-blanche-bloc-veine.jpg) | Le texte japonais, conservé dans la [fiche 001](../../etages/001.md), décrit un cube noir. Pour le dessin, retenir la table de faible hauteur et de plan rectangulaire montrée à l’écran, ses veines vert-gris et ses deux reflets allongés. La nature du matériau reste à choisir. |

La future promenade devra garder un retour praticable vers la cour. Vérifier depuis le pied des marches la lecture des retombées de voûte, puis dans la salle le contraste de la porte avec ses parois. Les cotes, les jonctions entre ces plans et la distribution des embranchements restent à établir.

## Tour du labyrinthe

[![Entrée méridionale de la tour, battants bruns et deux feux](passages/tour.png)](passages/tour.png)

[![La sphère armillaire du vestibule et le cadran au fond](passages/vestibule.png)](passages/vestibule.png)

**Finition 0.5.1.** Une sphère armillaire éclaire la rose du vestibule. Les salles latérales se distinguent par leurs panneaux, leurs plafonds à caissons et leurs objets de pierre ou de métal. Les banquettes de la halte portent des rouleaux de voyage, une besace et des feuilles dessinées. Au-dessus du dernier escalier, les suspensions et les nervures soulignent le pourtour de la verrière. Ces objets sont des repères de décor. Le palier marquait alors la fin de la visite.

La porte sud conduit au **premier niveau d’une seule tour du plateau 001**. Repérez la salle de repos aux bannières rouge et bleue. Au-delà, suivez les arches vers l’est, puis le grand axe des colonnes. Une verrière circulaire éclaire la dernière volée. Au palier, avancez face à la porte et appuyez sur **E** pour entrer au niveau 2 de la tour. Vous pouvez aussi redescendre.

| La salle de repos | La montée au palier |
|---|---|
| [![Pierre claire, bannières et rose des vents](passages/repos.png)](passages/repos.png) | [![Volée sous la verrière](passages/escalier.png)](passages/escalier.png) |

**Origine des repères.** Le [passage japonais d’*Aria* indexé en L033](../cartes/001-v2/donnees/lectures.csv) situe tout au nord le fût de 300 m de diamètre et de 100 m de haut. Les traductions [L040 et L042](../cartes/001-v2/donnees/lectures.csv) indiquent des dalles de pierre froide dans les salles de repos. Elles placent au **vingtième niveau interne** la grande salle et le passage derrière le trône. Le [colimaçon](../sources/aria.md) vers le plateau 002 appartient à cette autre extrémité de la tour. Son tracé et le seuil à mi-falaise du plateau suivant sont distincts. La confrontation de ces détails au texte japonais reste ouverte.

**Choix du projet.** Le plan `tour-01` propose un axe de 436 m et de 5,25 m de large, 67 salles et 115 tracés secondaires. Le couloir courant laisse 4,23 m sous plafond. À la rotonde, une trémie porte la voûte à 8,92 m et donne la place nécessaire aux 26 marches. Le palier est à **+4,60 m**. La position des salles, les rosaces, le code des étoffes, les luminaires, le pas vertical et la volée droite sont proposés pour ce premier essai. Le niveau témoin a permis de régler les hauteurs libres et le retour avant d’ouvrir les dix-neuf suivants.

[![Plan du niveau témoin, joueur à la salle de repos et parcours principal en surbrillance](passages/plan.png)](passages/plan.png)

## De la tour à Urbus

La promenade de la **0.6.2** relie les deux cartes sur PC. Depuis la Cité, ouvrez **M → Passages → Tour du labyrinthe → Entrée du niveau 1**. Comptez environ **25 minutes de marche** ou **16 minutes de course** dans le sens de la montée pour les 9,49 km du trajet principal jusqu’à la place d’Urbus, hors pauses, détours et franchissements. On peut rentrer par le même chemin.

**Reprendre en cours de route.** Arrêtez-vous à pied dans la tour ou dans la vallée. Dans **M**, cliquez sur **Enregistrer ma position**. La nouvelle halte remplace la précédente. Le niveau, la position et la direction du regard sont mémorisés dans le [profil local](../../jeu/plateau/halte.gd). Utilisez **Reprendre ma halte** à l’accueil ou **Reprendre** sur le plan de la tour ou d’Urbus. En cas de changement du sol, le jeu privilégie l’accès sûr. Le départ par **Entrée** reste la place de la Cité.

### Les dix-neuf paliers

Les filets de cuivre longent les galeries. Les chevrons montrent le sens de la montée. Aux portes, les chiffres romains annoncent le niveau d’arrivée. Sur le palier, regardez la porte et faites **E** ou **B**. Le retour se fait de la même façon à l’autre bout du niveau. Le [plan du niveau 20](passages/tour_plan20.png) illustre la différence entre le tracé principal et les galeries latérales.

| Le jardin des racines, niveau 4 | La bibliothèque de schiste, niveau 11 |
|---|---|
| [![Lianes sous la corniche, feuilles en médaillon et rose de pierre verte](passages/tour_halte_04.png)](passages/tour_halte_04.png) | [![Rayonnages, bougies et dalles sous la voûte claire](passages/tour_halte_11.png)](passages/tour_halte_11.png) |

Les [plans du premier plateau](../cartes/001-v2/donnees/README.md#galeries-et-tour) règlent la position des escaliers et des embranchements. La galerie des marées, les jardins, les citernes, les cloches et les autres [haltes](../../outils/plateau/haltes.py) sont des créations du projet. Les alcôves, l’éclairage, les incrustations, les objets et le dessin des [galeries](../../outils/plateau/ouvrages_tour.py) varient dans une même architecture. À la montée, levez les yeux vers la [verrière au-dessus de la volée du niveau 2](passages/tour_escalier_02.png).

Dans les galeries des niveaux 2 à 19, les 298 travées de plafond aident à reconnaître le lieu. Le bois divise la voûte en caissons dans la bibliothèque. À l’approche de la Rotonde du pendule, un anneau soutient un luminaire entre deux arcs de métal. Les travées suivent la longueur des segments droits. À la jonction d’une galerie et d’une pièce, les nervures s’arrêtent pour laisser apparaître l’ouverture.

| Bibliothèque, niveau 11 | Rotonde du pendule, niveau 13 |
|---|---|
| [![Caissons, piles et rayonnages dans la galerie de la bibliothèque](passages/tour_voute_11.png)](passages/tour_voute_11.png) | [![Anneaux dorés sous la croisée des nervures bleues](passages/tour_voute_13.png)](passages/tour_voute_13.png) |

### Niveau 20 et colimaçon

[![Perspective entre deux files de colonnes sous la voûte colorée](passages/tour_nef.png)](passages/tour_nef.png)

**Références visuelles.** Dans l’[épisode 2 de 2012](../visuel/02.md), la [salle sombre à 11:15](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ02-0675000-tour-sombre.jpg) laisse deviner le fond surélevé. Les [traverses à 13:50](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ02-0830000-tour-plafond.jpg) coupent la lumière en hauteur. À [17:55, la vue plongeante](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ02-1075000-tour-salle.jpg) permet de lire les deux rangées de piliers et l’entrelacs au sol. Ces trois vues ont été revues sur l’exemplaire fourni, accessible avec les droits du dépôt privé. Le projet retient le bleu violacé de la salle calme et la profondeur de l’axe. Les [verrières](../../jeu/plateau/verre.gdshader) sont dessinées par le jeu. Les couleurs de chaque panneau, les cotes et le rythme des travées restent des choix de conception.

Au niveau 20, les battants se voient de face dès le vestibule. Les deux rangées de dix socles reposent sur le dallage, puis sur l’estrade pour la dernière paire. La bordure claire des rubans d’émail suit les croisements du motif. À pied, on longe la bande rouge sans franchir de bourrelet. Les vitraux se distinguent par leurs réseaux de plomb et la couleur des panneaux.

| En arrivant du niveau 19 | Sur le dallage |
|---|---|
| [![Les battants ouverts et les braseros encadrent la vue vers le trône](passages/tour_battants.png)](passages/tour_battants.png) | [![Deux rubans rouges et un filet clair s’entrecroisent à fleur de pierre](passages/tour_incrustation.png)](passages/tour_incrustation.png) |

[![Marches de l’estrade et siège au fond de la salle](passages/tour_trone.png)](passages/tour_trone.png)

Dans le même exemplaire, les [marches à 21:00](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ02-1260000-tour-marches.jpg) et la [porte du fond à 22:00](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ02-1320000-tour-porte-haute.jpg) montrent une sortie surélevée. Ces images ne montrent pas le paysage au-delà. Le passage derrière le trône et l’escalier terminal suivent les [traductions d’*Aria*](../sources/aria.md). Les motifs du siège et de la porte, la position du virage et les deux tours du colimaçon sont des propositions du projet. La vérification des passages en japonais reste ouverte.

**Pour sortir**, montez sur l’estrade et longez le trône par la droite. Passez la petite porte, suivez les flèches autour du noyau, puis appuyez sur **E** devant la double porte au sommet. Le premier palier se trouve à +4,60 m, le niveau 20 à +87,40 m, le trône à +89,20 m. Les 60 marches du colimaçon terminent la montée à +100 m dans le repère du 001.

| Derrière le trône | Les deux tours du colimaçon |
|---|---|
| [![Petite porte dans l’ombre de l’estrade](passages/tour_derriere.png)](passages/tour_derriere.png) | [![Colimaçon, noyau métallique et oculus](passages/tour_colimacon.png)](passages/tour_colimacon.png) |

Sur le [dernier palier](passages/tour_sortie.png), les deux vantaux réunissent les moitiés d’un soleil. Leur dessin annonce les cornes du taureau visibles de l’autre côté du seuil. Les proportions de la porte et cet ornement sont libres. Conserver le dégagement de la main courante et l’arrivée à pied devant les poignées.

#### Retrouver la salle dans le dernier niveau du 001

Les cinq plans ci-dessous ont été consultés directement dans le lot privé de l’épisode 2 de l’animé de 2012. Le tableau décrit une seule salle visitable. Sa géométrie, le dessin précis des plombs et le déplacement de la lumière sont des interprétations du projet. Les captures déjà publiées plus haut illustrent l’état antérieur.

| Plan de l’animé | Vue d’atelier | À comparer en regardant le décor vide |
|---|---|---|
| [AJ02 · 11 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-0675000-tour-sombre.jpg) | `salle_endormie` · à pied | Les deux fûts latéraux, les premières boucles brunes et le fond qui s’efface dès l’entrée. Un filet de jour reste sur les dalles pour guider les pas. |
| [AJ02 · 13 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-0830000-tour-plafond.jpg) | `nef_irisee` · à pied | Depuis le milieu, lever les yeux. Les linteaux interrompent le verre, les plombs débordent sur les côtés, l’éclat change d’une travée à la suivante. |
| [AJ02 · 17 min 55 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-1075000-tour-salle.jpg) | `sol_entrelacs` · en vol | Sur la gauche, en regardant vers l’estrade, la bande centrale passe sous les deux files de chapiteaux. La perspective du dessin ne fixe ni le nombre de dalles ni la focale. |
| [AJ02 · 21 min 00 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-1260000-tour-marches.jpg) | `degres_lunes` · en vol | Regarder vers le sol depuis le haut de l’aile gauche. Distinguer l’arc du bord, les dix nez rayonnants, le joint transversal et le pied de la vasque. |
| [AJ02 · 22 min 00 s](https://github.com/goldaj/aincrad-visual-references/blob/384d7bde86016ee0502d886d3768639905efd2da/etages/001/anime/AJ02-1320000-tour-porte-haute.jpg) | `issue_jour` · à pied | Derrière le trône, la colonne sur la gauche, les deux frises, l’ouverture décentrée et les petits traits turquoise en bas de l’image. Le voile froid se dissipe au passage. |

**Ce que le déplacement change.** L’[atelier de la nef](../../outils/plateau/nef.py) place 17 motifs à hauteurs alternées, une assise par fût et deux volées latérales. La paire qui longe les marches est en retrait de 1,39 m vers les murs pour que les socles laissent le passage libre. Les vasques et la montée droite de 3,63 m au milieu sont des ajouts. La montée suit la pente continue sous les nez de pierre. L’axe de transit, le contournement du siège et le retour vers le niveau 19 restent libres. Conserver cette largeur et la visibilité des débouchés si des scènes habitées sont envisagées plus tard.

La [pierre](../../jeu/plateau/nef.gdshaderinc) et les [verres](../../jeu/plateau/verre.gdshader) partagent une [transition réversible](../../jeu/plateau/iris.gdshaderinc) selon la position des yeux. Le seuil, la travée lumineuse et le fond violacé condensent trois ambiances de moments différents. La palette n’impose aucune heure à la surface. Les [réglages HDR de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html) ont servi à distinguer émission des panneaux et éclat à l’écran. La [référence des matériaux spatiaux](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) a guidé le fondu local de la brume. La valeur transparente hors volume préserve la lumière du mobilier et du colimaçon.

**Reproduction PC.** Les six coordonnées des cinq entrées de [cotes.json](../../outils/plateau/cotes.json) sont ici en mètres dans le repère du niveau 20, dont l’origine Godot vaut (2 751, 87,42, −4 501). Le [lecteur intérieur](../../outils/plateau/viser_passage.gd) ajoute le champ vertical, le décentrement, le roulis en degrés et la lanterne (0 ou 1) à chaque pose avant de prendre la vue. L’angle de roulis agit sur la fenêtre de projection pour garder l’axe au centre. Les vues rapprochées utilisent un objectif de visite. Les deux plongées demandent le vol. Les hauteurs des trois vues au sol comptent 1,67 m au-dessus des dalles. Les personnages, leurs effets et les éléments de bataille restent absents.

**Contrôle du 29 décembre 2026.** Les cinq cadrages sont rejoués dans la même salle sous Godot en Équilibré, à 1 600 × 900, lanterne éteinte. Les fenêtres de la voûte, le débord des chapiteaux et le dessin fin de la frise restent différents des images. L’option `--sol` de la même commande remplace les captures par la traversée. Au premier essai, le personnage butait contre les deux flancs convexes. Le dégagement de 1,20 m avant la première marche et l’écartement des fûts ont libéré la voie. Le dernier aller-retour donne 18 appuis sur le chemin du trône et 30 de chaque côté, avec un écart maximal de 5,92 cm entre la consigne et la pose après arrêt. Les vingt socles ont aussi été relus sur les volumes visibles et de contact. La génération complète avec [les scripts de la tour](../../outils/plateau/ascension_blender.py) restitue [la source éditable](../../sources/plateau/Ascension.blend) et les mêmes vingt banques glTF que le projet. Seuls changent les trois maillages du niveau 20, les lumières et motifs de ce niveau. Ces vérifications portent sur la visite PC. La vue en casque et les performances de la tour n’ont pas été mesurées ici.

#### Du vestibule au revers du trône · 30 décembre 2026

**Revue du décor en mouvement.** En revenant sur [AJ02 · 11 min 15 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ02-0675000-tour-sombre.jpg), la deuxième paire de colonnes disparaissait trop tôt et les boucles changeaient de largeur avant le premier appui. La pénombre conserve les deux paires, les chants des dalles et le retour plus large de la frise. Dans [AJ02 · 13 min 50 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ02-0830000-tour-plafond.jpg), les plombs débordent de la traverse. Un raccord sombre coupait la verrière en trois panneaux. Le verre descend maintenant devant les corniches, les tirants s’appuient à des hauteurs différentes et les grandes cellules se prolongent sur les retombées. Les courbes, oxydes et volutes sont calculés dans le repère du volume. Aucune image n’est projetée depuis le regard.

Les trois autres plans servent à contrôler la même salle sous un autre angle. La plongée de [AJ02 · 17 min 55 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ02-1075000-tour-salle.jpg) passe entre les chapiteaux, avec une visée reprise sur les deux files de socles. Le déroulé des dix nez de pierre bleutés de [AJ02 · 21 min 00 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ02-1260000-tour-marches.jpg) garde le joint de sol et la vasque dans le cadre. Pour [AJ02 · 22 min 00 s](https://github.com/goldaj/aincrad-visual-references/blob/b3e671ecf4c448625ee615975bf39136ef9b6562/etages/001/anime/AJ02-1320000-tour-porte-haute.jpg), l’œil se place à 1,67 m sur le palier derrière le trône, à gauche du seuil. Les deux frises, le décrochement du socle et les fils turquoise du premier plan se lisent ensemble. Les [positions](../../outils/plateau/cotes.json) sont les mêmes pour la visite et la prise de vue.

**Vérifications.** La fabrication complète dans Blender 4.5.17 a donné 19 autres banques et un plan identiques octet pour octet. Le nouveau maillage du niveau 20 conserve les trois allers-retours de 18, 30 et 30 appuis, avec un écart maximal de 5,92 cm. Les cinq prises de la promenade ont été relues à 1 600 × 900 en Équilibré sous Godot 4.8, sans lanterne. La direction retient la continuité du verre et les cinq points de vue pour la visite PC. Les courbes de la tresse, les divisions du verre et l’angle des lignes de fuite restent interprétés. Un second fût se voit encore au bord droit de la porte et l’axe vide laisse apercevoir le trône. La décision visuelle du propriétaire reste ouverte.

### La falaise et la prairie du plateau 002

**Pour voir la sortie directement**, choisissez **M → Passages → 002 · Urbus → Porte de la falaise**. En regardant vers la vallée, descendez à gauche. Pour rentrer dans la tour, tournez-vous vers la tête de taureau et appuyez sur **E**. La descente extérieure et le colimaçon intérieur sont deux escaliers distincts.

| La porte vue depuis le balcon | Les lacets vus de la prairie |
|---|---|
| [![Porte en bois à tête de taureau et anneau](passages/urbus_taureau.png)](passages/urbus_taureau.png) | [![Quatre volées de pierre au pied des strates de la falaise](passages/urbus_falaise.png)](passages/urbus_falaise.png) |

L’[itinéraire 002 V1](../cartes/002-v1/README.md) conserve l’aplomb au point X −83, Z −4 353 m des deux plans. Le visiteur se tient à 1,69 m du départ des marches, face au sud. La fin d’*Aria* en traduction situe la porte à mi-falaise et la descente à gauche en lacets ([L005](../cartes/002-v1/donnees/lectures.csv)). Le texte laisse ouverte la portée du compte de 48 marches. Pour rejoindre la prairie à partir de +32 m, le projet retient **quatre volées de 48 marches**, chacune avec 8 m de dénivelé. Le livret *Curable Pain* propose une sortie sur la mesa de plus de 50 m, désormais contrôlée en japonais ([CPJP p. 4–15](https://sao-p.net/bddvd/sample/), p. 10), variante film. Les deux lectures sont conservées en [D160](../divergences.md#d160). Ces hauteurs sont locales au 002.

[![Dans les herbes au coucher du soleil, chemin et lueur au-dessus de la paroi](passages/urbus_soir_champ.png)](passages/urbus_soir_champ.png)

Le passage japonais de *Scherzo* consulté en [L002](../cartes/002-v1/donnees/lectures.csv) retient les prairies. Depuis le bas de la descente, la lueur au-dessus de la mesa vers l’ouest-sud-ouest reprend un indice du livret **L030**, désormais contrôlé en japonais ([CPJP p. 4–15](https://sao-p.net/bddvd/sample/), p. 10). La teinte des herbes, les groupes d’arbres, les fleurs et l’érosion de la roche sont proposés pour cette vallée. Le chemin entre le seuil et l’arche représente **1 396 m en plan**, lacets et traversée de la ville compris. Le kilomètre approximatif du récit concerne l’approche d’Urbus.

Au premier tournant, regardez [la pente derrière la lanterne](passages/abords_balcon.png), puis revenez vers le versant depuis [les arbres au pied de la falaise](passages/abords_contrebas.png). Sur ces deux prises Windows 0.6.2, les bancs de grès, les lianes et les arbres bas raccordent la paroi à la prairie sans barrer la vue vers le sud. Ce relief de proximité complète l’[étude de seuil de la carte 002](../cartes/002-v1/vues/seuil.webp), une image de conception du projet.

Les piles et les arcs des [lacets](../../outils/plateau/urbus_falaise.py) portent chaque volée. Au dernier tournant, regardez entre les garde-corps. La lumière se détache au-delà du chemin et les arbres bas du verger apparaissent à l’approche d’Urbus. Les [plantations](../../outils/plateau/urbus_flore.py) combinent cinq ports d’arbre, des touffes fleuries, des épis, des arbustes au pied des grès et trois types de lianes. Ces choix de végétation et la structure des soutènements sont des interprétations. La bande de marche et la visibilité du repère lointain sont à préserver lors de l’extension de la vallée.

| Depuis le pied des lacets | À la lisière d’Urbus |
|---|---|
| [![Arcs de pierre, anneaux de bronze et piles au pied des quatre volées](passages/urbus_arches.png)](passages/urbus_arches.png) | [![Verger en fleurs, arbre élancé et frondaisons à l’approche de la mesa](passages/urbus_lisiere.png)](passages/urbus_lisiere.png) |

**Autre version, film *Progressive*.** Le [relevé du panorama du 002](../sources/films-decors.md) décrit un premier plan ocre et herbeux, une corniche dans la brume et des tables vertes au loin. La vallée reprend ces familles de relief et de couleur. Le [visuel promotionnel présenté en salle, SAOP_yuke_visual](https://cinema.u-cs.jp/wp-content/uploads/2021/11/SAOP_yuke_visual.jpg), reproduit dans le [compte rendu japonais de Cinema Art Online](https://cinema.u-cs.jp/event/sao-p_sa2/), ne fixe ni le cap de la sortie ni la disposition des rues. Comparaison d’après la [fiche du 002](../../etages/002.md) révisée le 28 décembre 2026.

### Dans les rues d’Urbus

| En venant de la porte sud | La venelle de la pâtisserie |
|---|---|
| [![Auvents colorés et étals de la rue du marché](passages/urbus_marche.png)](passages/urbus_marche.png) | [![Petits gâteaux exposés à la fenêtre sous un auvent](passages/urbus_venelle.png)](passages/urbus_venelle.png) |

La [voûte de la porte sud](passages/urbus_passage.png) cadre le marché. Depuis l’intérieur, la même [ouverture vers la prairie](passages/urbus_retour.png) retrouve la ligne du chemin.

La rue du marché file vers le nord. Montez l’escalier de pierre pour voir l’arche au centre et le temple à l’est. La mesa creuse de 300 m de diamètre, l’arrivée par le sud, le grand escalier et l’ouverture de 5 m sans barre ni battant s’appuient sur l’*Interlude* en traduction ([L006, L013 et L018](../cartes/002-v1/donnees/lectures.csv)). Les maisons, les étals, les fanaux et les couleurs des auvents relèvent du projet. Les enseignes d’auberge au crépuscule reprennent un motif de *Rondo* en traduction, **L009**. La position précise de l’auberge est proposée. Les façades restent fermées.

[![L’arche d’Urbus au couchant, au centre de la place sous le disque de pierre](passages/urbus_soir_arche.png)](passages/urbus_soir_arche.png)

Sur la place, levez les yeux. Sept passerelles relient un disque d’environ 10 m au bord de la mesa, à 40 m au-dessus de la ville. La colonne abîmée du nord et les passerelles proviennent de la variante *Curable Pain* traduite, **L032 et L033**. Les dimensions 40 m et 300 m de la mesa sont recoupées en japonais p. 13, non les sept ponts. L’affectation des rues suit le [plan d’Urbus](../cartes/002-v1/README.md). La géométrie des ponts et leur répartition autour du disque restent des choix de modélisation. L’arche est un repère de la promenade. La circulation entre plateaux passe par la tour.

**À regarder de près.** Sous les auvents, les lanternes éclairent les fruits et les bouquets. Les six comptoirs sont tournés vers l’allée. À la pâtisserie, regardez le plateau de tartelettes au bord de la fenêtre. La porte bleue de l’auberge et ses tables sont installées sur un replat qui laisse les deux seuils dégagés.

| Près des étals | Auberge de l’est au crépuscule |
|---|---|
| [![Pommes, cagettes et bouquets suspendus sous le store rayé](passages/urbus_pomme.png)](passages/urbus_pomme.png) | [![Boiseries bleues, tasse suspendue et petites tables à hauteur de marche](passages/urbus_soir_terrasse.png)](passages/urbus_soir_terrasse.png) |

Depuis l’arche, regardez vers l’est. La rosace au-dessus du portail situe le temple entre ses deux flèches. Longez ensuite le mur sud pour voir les baies de profil. De retour sur la place, les sept paires de pétales du dallage reprennent le rythme des passerelles. Le [parvis](../../outils/plateau/urbus_parvis.py), le vitrail et les objets au [bord des rues](../../outils/plateau/urbus_rues.py) sont des créations du projet. Aucune planche consultée ne fixe le dessin de ces détails. Conserver les portes, la place de l’arche et la largeur des rues pour les circulations futures.

| Le temple vu de la place | Sur le parvis |
|---|---|
| [![Deux flèches de cuivre et une rosace polychrome au-dessus du porche](passages/urbus_temple.png)](passages/urbus_temple.png) | [![Meneaux des hautes baies et clefs de l’arc du portail](passages/urbus_vitrail.png)](passages/urbus_vitrail.png) |

**Pour rejoindre la crête**, passez en vol avec **F** et montez au-dessus de l’arche. Visez le disque puis appuyez sur **G**. Le [plan haut](passages/abords_plan_crete.png) fait ressortir les sept ponts sur les toits. Au bout de l’un d’eux, suivez le [chemin de crête](passages/abords_vol_bord.png). Ces captures Windows 0.6.2 montrent le raccord des ponts de 1,65 m avec la couronne de 4 m. Ces largeurs et les sept angles sont des choix de la V1, dans les limites du livret traduit (L033 à L035). L’échelle et la galerie de la maison du nord restent sur la carte 2D.

**Onze points d’intérêt** figurent sur le plan de la vallée et de la ville. La porte au taureau et la prairie précèdent la porte sud, le marché, l’arche, le temple, la pâtisserie, la colonne du nord et l’auberge. Les deux derniers repères ouvrent les pistes à l’ouest et au sud. Survolez les noms dans **M**, alternez entre **Vue vallée** et **Vue de la ville**, ou rendez-vous directement à **Arche d’Urbus**. Sur l’itinéraire retour, **Tab** et **V** gardent la mini-carte à portée de main. Les [contrôles PC](essais.md#version-windows-062) couvrent le retour à la tour et à la Cité.

**À conserver pour la suite.** Garder les ouvertures de la mesa, les perspectives de la rue sud, la pièce haute du bâtiment oriental à prévoir avec vue sur la place et les raccords du plateau autour de cette première vallée. Les quartiers au-delà de la zone construite, les autres villes et les intérieurs du 002 restent à réaliser. Pour toute nouvelle planche du roman ou de l’animé, reprendre la comparaison depuis les points d’intérêt correspondants. Aucune image protégée n’entre dans les ressources du jeu.

### Les premières pistes autour d’Urbus

**Sur PC, en 0.6.2.** Dans **M → Passages → 002 · Urbus**, les boutons du bas mènent aux deux nouvelles haltes. On peut aussi y aller à pied depuis l’arche. Sur le [plan de la vallée](passages/abords_plan_carrefour.png), le trait bleu-vert suit les limites de la visite. **Tab** ouvre la mini-carte, **V** en change l’échelle. Une [traverse de bois aux chapiteaux bleus](passages/abords_fin_ouest.png) ferme chacune des trois pistes à son extrémité. Ces vues et celles ci-dessous viennent de l’exécutable Windows 0.6.2, en Équilibré.

| En quittant l’arche par l’ouest | En repartant vers le sud |
| --- | --- |
| [![Piste entre les herbes hautes au soleil couchant](passages/abords_soir_herbes.png)](passages/abords_soir_herbes.png) | [![Le carrefour entre le poteau et l’abreuvoir sous l’arbre](passages/abords_carrefour.png)](passages/abords_carrefour.png) |
| **10 · Hautes herbes.** Traversez la porte ouest. La terre s’éclaircit après le coude. Les premiers épis, les fleurs mauves et les grès accompagnent les [derniers mètres praticables](passages/abords_mini_herbes.png). Au retour, [la lumière de l’arche dépasse la crête](passages/abords_soir_ville.png). | **11 · Carrefour des pâtures.** Traversez le marché et continuez droit sur 180 m après la porte sud. Les [trois bras du poteau](passages/abords_poteau.png) indiquent le retour à Urbus, le départ vers le ravin à droite et la direction de Marome à gauche. Seules les amorces sont ouvertes. |

Approchez du [bec de cuivre de l’abreuvoir](passages/abords_bec.png). Les rides naissent au point de chute du filet d’eau. Le son de bassin existant suit la source et s’éteint à distance. Sur la piste de gauche, les [bottes serrées sur le séchoir](passages/abords_sechoir.png) se détachent devant la mesa. Le [râteau posé contre le montant](passages/abords_rateau.png) se voit de l’autre côté. L’abreuvoir, les clôtures, le fanal et les outils sont des inventions du projet. Ils restent sans interaction.

**Ce que retient le dessin.** Le [relevé des passages](../cartes/002-v1/donnees/lectures.csv) distingue le souvenir des prairies dans *Scherzo* en japonais (L002), la sortie ouest de *Progressive* dans la traduction de l’interlude (L007) et le trajet des pâtures dans les traductions de *Rondo* (L011, L019). Le japonais de ces derniers passages reste à contrôler. Le rapprochement des roches et des herbes dans *Gourmet Seekers* (L024) et la plaine occidentale du livret du film en traduction (L031) sont des compléments. Pour l’ouest, la [V1](../cartes/002-v1/README.md) mentionne aussi le contraste coloré proposé par Dlayeth dans *Living in Aincrad* (L052). La fourche, les positions exactes et l’amorce dorée avant la savane sont des choix de conception. Les œuvres ne situent aucun de ces accessoires.

**Comparer la lumière et le relief.** Le [plan de prairie de l’animé de 2012, épisode 1 à 03:19](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ01-0199000-prairie-ouest.jpg) provient de l’exemplaire fourni, conservé en privé. Il montre le 001. Sa prairie vive et la perte de contraste au loin servent à juger l’ambiance. Pour les tables et les talus, le [panorama promotionnel du 002 dans *Aria*](https://cinema.u-cs.jp/wp-content/uploads/2021/11/SAOP_yuke_visual.jpg) est décrit dans la [fiche d’étage](../../etages/002.md) d’après l’examen du 28 décembre. Aucun angle ni écartement ne peut s’en déduire. Aucune planche consultée ne fixe le dessin précis du carrefour, du séchoir ou des grès à la sortie de la ville.

**Limites sur le plan.** L’origine locale est l’arche. Le rectangle précédent allait de −244 à +1 094 m en X, de −463 à +293 m en Z. Deux ouvertures le prolongent, pour une augmentation de **74 620 m²** de l’enveloppe en plan, soit **7,38 %**. Cette mesure comprend les obstacles et les parois. Les distances des pistes incluent la partie déjà dans le rectangle.

| Secteur | Limites ajoutées en mètres locaux, Z vers le sud | Axe repris du [plan 002 V1](../cartes/002-v1/donnees/itineraires.json) |
| --- | --- | --- |
| Ouest | X de −389 à −244, Z de −85 à +195 | 249,8 m depuis la porte. La halte 10 reste en amont du repère cartographique `herbes`. |
| Sud | X de −135 à +135, Z de +293 à +419 | Le repère 11 est à (0, 330), puis 79,9 m vers le sud-ouest et 124,9 m vers le sud-est. |

La prochaine passe porte sur les détails à l’intérieur de ce contour. Garder la visibilité des débouchés et la place pour les raccords ultérieurs. Le pont naturel, le grand vallon, Marome, la savane et le reste du disque demeurent hors de cette promenade.

## Reconnaissance et raccords

**Avis sur les décors.** Dans l’[épisode 2 de 2012, AJ02](../visuel/02.md), les plans de 00:11–00:18 et 10:53 donnent à voir la tour claire, presque uniforme, en partie noyée dans le ciel. Vers 10:59, un double battant brun à reliefs symétriques apparaît entre deux feux. La coupe laisse la position exacte de cette porte incertaine. Pour le seuil sud, le jeu conserve cette symétrie, les feux latéraux et l’opposition entre le bois et le fût clair. L’encadrement bleu et or, les motifs et la lumière extérieure relèvent du projet. Les files de colonnes de la salle terminale, visibles plus tard dans l’épisode, ne fixent pas la distribution de ce niveau.

Aucune planche de roman identifiée dans le [corpus consulté](../lectures.md) ne permet ici de fixer le dessin des trois parcours. Pour la grotte, la comparaison porte sur la lumière derrière les aiguilles et la taille de la chambre. Pour Medai, seul le type de passage est étayé. Le canal couvert sert à s’orienter dans la création du projet. Garder les [comparaisons iconographiques](revue.md#contrôle-de-reconnaissance-des-lieux-emblématiques) ouvertes si une planche est retrouvée. Les images de cette page sont exclusivement des captures du jeu créé pour l’atlas.

**Points de vue.** Œil à 1,67 m du sol, champ vertical de 68°, cadre 16:9. Les [poses de contrôle](../../jeu/rendu/visite_passages.gd) utilisent des coordonnées locales converties ici en coordonnées du jeu. Sans indications à l’écran, on peut comparer les profils de la roche à contre-jour dans la grotte (X −283, Z −1 634, nord), la perspective du canal à Medai (5 054, −1 924, ouest) et l’axe des vantaux de la tour (2 751, −4 331,50, nord). En réaffichant la carte, les cinq accès conduisent devant les ouvertures. Les points intérieurs servent à lire le plan. Le voyage rapide dessert les accès extérieurs. La halte personnelle peut restituer une position intérieure.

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

Dans la grotte, les ruines et au premier niveau, seul le volume demandé accompagne les motifs partagés. Le monde extérieur est masqué, son traitement est suspendu et les contacts changent de couche. Le plateau garde ses secteurs en mémoire pour ces visites locales. La suite de la tour et la vallée utilisent la [suspension des secteurs](#chargement-et-fabrication-de-la-liaison).

### Chargement et fabrication de la liaison

Le [calcul de la tour](../../outils/plateau/ascension_plan.py) conserve les 20 axes du plan V2 et vérifie que chaque extrémité rejoint l’origine suivante. Les paliers ont une interaction à pied. Au fondu, le [gestionnaire des passages](../../jeu/plateau/passages.gd) remplace le volume actif, avec des maillages de décor communs à plusieurs niveaux. Chaque sol, obstacle et escalier a ses contacts propres. Les marches visibles du [colimaçon](../../outils/plateau/couronnement.py) recouvrent une rampe hélicoïdale. La reprise utilise les coordonnées relatives au volume.

À partir du niveau 2 et dans la vallée, le [premier plateau](../../jeu/plateau/plateau.gd) suspend le suivi. Il libère les instances du terrain, de l’eau, de la végétation et du bâti par secteur, y compris les maisons ouvertes. Les index et des ressources communes restent en mémoire. La [vallée](../../jeu/plateau/urbus.gd) utilise son propre relief, son éclairage et son repère. L’origine d’Urbus est à X −1 000, Z −3 950 m sur le disque de 9 920 m du 002. Les coordonnées du 001 et du 002 restent distinctes. Au retour, le sol et les contacts sont rétablis autour de l’arrivée.

Pour la [tour](../../outils/plateau/ascension_blender.py) et la [vallée](../../outils/plateau/urbus_blender.py), les indications du [guide des bibliothèques de maillages Godot](https://docs.godotengine.org/en/stable/tutorials/3d/using_gridmaps.html) ont servi à distinguer les motifs réutilisables des coques et des contacts. Le [tutoriel MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) motive la répartition des objets par lots pour la visibilité. Le [modèle de maillage Blender](https://docs.blender.org/api/current/bpy.types.Mesh.html) guide l’écriture des faces, des couleurs et des matériaux. Le [relief et les rues](../../outils/plateau/urbus_plan.py) déterminent les cotes des [façades et des étals](../../outils/plateau/urbus_artisans.py).

Pour la 0.6.1, le principe des [retraits à épaisseur régulière de Blender](https://docs.blender.org/manual/id/4.5/modeling/meshes/editing/face/inset_faces.html) a servi au dessin des filets et des panneaux. Le générateur construit ces formes dans le maillage. Dans Godot, les [portées et la marge de changement de représentation](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) ont guidé le relais des couronnes et des lianes. La [gestion du couvert](../../jeu/plateau/urbus.gd) mesure la distance à chaque boîte en trois dimensions et conserve 7 m de marge au retrait. Les réglages manuels et Max restent prioritaires. Le [masquage des volumes cachés](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html) emploie des boîtes en retrait des façades et de la mesa lorsque le moteur active ce calcul. Les quatre ouvertures et les toits restent dégagés.

Pour la 0.6.2, les [anneaux de sommets en Python dans Blender](https://sinestesia.co/blog/tutorials/python-tubes-cilinders/) ont servi au profil de la [vasque, du bec et du seau](../../outils/plateau/urbus_abords.py). Les [formes de collision de Godot](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) ont guidé le choix d’un appui simple sous chaque volée extérieure. La longueur, la normale et la largeur de sa face haute suivent le rectangle `AppuisVolee` correspondant dans Blender. Les quatre appuis distincts portent le total de la tour et de la vallée à 234 maillages dans 22 banques GLB. Les [ressauts du versant](../../outils/plateau/urbus_relief.py) reprennent au contraire les faces irrégulières de la roche. Le [principe de la projection sur trois axes](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html#triplanar-mapping) se retrouve dans le [matériau de la vallée](../../jeu/plateau/urbus.gdshader). L’herbe se projette horizontalement et la pierre selon les deux axes verticaux, en fonction de la pente.

Les [épis et arbres de la lisière](../../outils/plateau/urbus_lisiere.py) reprennent le principe de [l’animation par sommet](https://docs.godotengine.org/en/stable/tutorials/performance/vertex_animation/animating_thousands_of_fish.html). Le vent bouge les pointes des épis. Leurs pieds restent en place. Chaque parcelle de chaume de 32 m crée ses instances détaillées à l’approche et les libère à l’éloignement. La silhouette lointaine conserve les mêmes positions. Le seuil des herbes dépend du profil et de la portée manuelle. Les groupes de la falaise tiennent compte de la hauteur des plantes suspendues. Voir la [comparaison sur le trajet](essais.md#version-windows-062).

Le [fond du plan](../../outils/plateau/urbus_carte.py) et la [mini-carte](../../jeu/interface/plan_passage.gd) utilisent le même contour que les contacts. Le fond est à 1 m par pixel. Les bâtiments, les clôtures et les plantations proviennent des poses de la scène. Les routes et la position restent vectorielles. Les sept ponts s’affichent à partir de +38,5 m dans un rayon de 172 m autour de l’arche. Après une modification des cotes ou de l’implantation, reconstruire le fond après les volumes. Le mode `--verifier` compare le plan avec la V1 puis recalcule les pixels sans réécrire la texture.

Depuis la racine, dans l’[environnement de fabrication](fabrication.md), reconstruire seulement la scène concernée. Les deux premières commandes réécrivent les sources et les registres de placement. Pour garder une retouche de maillage dans Blender sans changer de pivot ni de cote, choisir le réexport seul.

```powershell
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/ascension_blender.py -- .
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/urbus_blender.py -- .
python -B outils/plateau/urbus_carte.py
python -B outils/plateau/urbus_carte.py --verifier

# Pour un simple réexport depuis les sources éditables
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/ensembles_blender.py -- sources/plateau/Ascension.blend .
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/ensembles_blender.py -- sources/plateau/Urbus.blend .

godot --headless --path jeu --import --xr-mode off
python -B outils/horunka/ressources.py
```

En 0.6.1, la réouverture d’[Ascension.blend](../../sources/plateau/Ascension.blend) et d’[Urbus.blend](../../sources/plateau/Urbus.blend) dans Blender 4.5.17 a reproduit à l’octet près les 20 [fichiers de la tour](../../jeu/art/ascension) et les deux [fichiers de la vallée](../../jeu/art/urbus). Le [contrôle de livraison](../../outils/horunka/ressources.py) confrontait alors 193 maillages aux registres [ascension.json](../../jeu/monde/ascension.json) et [urbus.json](../../jeu/monde/urbus.json). Le niveau 1 et les motifs communs restent fournis par la source des passages.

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

Pour la tour complète et l’arrivée à Urbus, voir les [essais de la 0.6.2](essais.md#version-windows-062) et la [revue de la 0.6.1](essais.md#version-windows-061). Le bilan ci-dessous conserve le périmètre des versions 0.5.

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

**Réserves.** Ces essais à pas fixe et sortie audio muette laissent à apprécier le confort, l’écoute réelle, la lisibilité sans tracé et le retour au jour. Ils ne donnent aucune mesure de fluidité sur une autre machine, en Ultra ou en Max. La visite des trois passages est réservée à l’écran. Les essais personnels du joueur et la suite en casque restent distincts. La 0.5.1 restait dépourvue de halte personnelle, de rencontre et de traversée vers le plateau 002.

La [séquence retenue](../strategie-long-terme.md#du-premier-au-deuxième-plateau) demandait de préparer l’arrivée et Urbus sur le plateau 002 avant d’ouvrir les niveaux supérieurs. La 0.6.0 réalise la jonction.
