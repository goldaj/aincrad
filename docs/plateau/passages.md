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

### La falaise et la prairie du plateau 002

**Pour voir la sortie directement**, choisissez **M → Passages → 002 · Urbus → Porte de la falaise**. En regardant vers la vallée, descendez à gauche. Pour rentrer dans la tour, tournez-vous vers la tête de taureau et appuyez sur **E**. La descente extérieure et le colimaçon intérieur sont deux escaliers distincts.

**Chantier du 002, phase 1** · Les prises suivantes viennent du projet Godot sur PC, au profil Équilibré. [Le premier regard](passages/seuil_sans_tourner.png) est celui de l’arrivée, sans tourner la caméra. Face au sud, deux coupes fleuries encadrent la prairie. Des dentelles en cuivre reprennent le soleil du palier intérieur. Les trois roses incrustées dans les paliers portent huit, six puis quatre grands rayons à mesure que l’on descend.

| En faisant demi-tour | En revenant de la prairie |
|---|---|
| [![Le taureau au-dessus de l’anneau et du bois chevillé](passages/seuil_relief_taureau.png)](passages/seuil_relief_taureau.png) | [![Les quatre volées devant le front de grès et les retombées de feuillage](passages/seuil_pied_falaise.png)](passages/seuil_pied_falaise.png) |

Pour retrouver la première image, se placer à deux pas de la rambarde, X 915,07 et Z −401,55 dans le repère d’Urbus, puis regarder au nord en levant les yeux de 18°. Pour la seconde, revenir au point 910, −353 et regarder vers 925, −403 en levant les yeux de 24°. La [tête bovine du prologue de *Barcarolle*](../sources/progressive-3.md) vient du rappel en anglais, encore à vérifier en japonais. Le modelé des paupières, les cornes striées, l’anneau, les pierres émaillées et les ferrures sont des choix de sculpture du projet.

Le [panorama promotionnel d’*Aria*](https://cinema.u-cs.jp/wp-content/uploads/2021/11/SAOP_yuke_visual.jpg), [situé au deuxième plateau par l’équipe du film](https://cinema.u-cs.jp/event/sao-p_sa2/), sert à lire les replats verts au-dessus des pans ocres et la succession des plans dans la brume. La [fiche du 002](../../etages/002.md) consigne l’examen du 28 décembre. Aucun axe du seuil ni gros plan de cette porte n’a été identifié dans les images consultées. L’emplacement des deux petits éperons orientaux et les arbres de la [crête accessible en vol](passages/seuil_vol_dessus.png) sont proposés ici. Le grand fût aperçu sur le panorama reste à localiser.

**État antérieur, avant cette reprise**

| La porte vue depuis le balcon | Les lacets vus de la prairie |
|---|---|
| [![Porte en bois à tête de taureau et anneau](passages/urbus_taureau.png)](passages/urbus_taureau.png) | [![Quatre volées de pierre au pied des strates de la falaise](passages/urbus_falaise.png)](passages/urbus_falaise.png) |

L’[itinéraire 002 V1](../cartes/002-v1/README.md) conserve l’aplomb au point X −83, Z −4 353 m des deux plans. Le visiteur se tient à 1,69 m du départ des marches, face au sud. La fin d’*Aria* en traduction situe la porte à mi-falaise et la descente à gauche en lacets ([L005](../cartes/002-v1/donnees/lectures.csv)). Le texte laisse ouverte la portée du compte de 48 marches. Pour rejoindre la prairie à partir de +32 m, le projet retient **quatre volées de 48 marches**, chacune avec 8 m de dénivelé. Le livret *Curable Pain* propose une sortie sur la mesa de plus de 50 m, désormais contrôlée en japonais ([CPJP p. 4–15](https://sao-p.net/bddvd/sample/), p. 10), variante film. Les deux lectures sont conservées en [D160](../divergences.md#d160). Ces hauteurs sont locales au 002.

[![Dans les herbes au coucher du soleil, chemin et lueur au-dessus de la paroi](passages/urbus_soir_champ.png)](passages/urbus_soir_champ.png)

Le passage japonais de *Scherzo* consulté en [L002](../cartes/002-v1/donnees/lectures.csv) retient les prairies. Depuis le bas de la descente, la lueur au-dessus de la mesa vers l’ouest-sud-ouest reprend un indice du livret **L030**, désormais contrôlé en japonais ([CPJP p. 4–15](https://sao-p.net/bddvd/sample/), p. 10). La teinte des herbes, les groupes d’arbres, les fleurs et l’érosion de la roche sont proposés pour cette vallée. Le chemin entre le seuil et l’arche représente **1 396 m en plan**, lacets et traversée de la ville compris. Le kilomètre approximatif du récit concerne l’approche d’Urbus.

**La prairie de l’arrivée, phase 2.** Entre la première lisière et le découvert, les épillets alternent avec des nappes de fleurs plus basses. À la [fourche du tronc](passages/prairie_ecorce.png), les contreforts du bois rejoignent une touffe de graminées et un départ de fougère. Cette plantation locale est distincte du verger oriental de la V1. La [prairie ouest d’AJ01 à 03:19](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ01-0199000-prairie-ouest.jpg) et la [sortie au couchant à 21:15](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ01-1275000-prairie-sortie.jpg) guident les verts, le contraste à l’ombre et la lumière du soir. Ces deux prises privées de l’animé de 2012 concernent le premier plateau.

| X 629,8 et Z −150, vers la ville, jour | Même point de vue au couchant |
|---|---|
| [![Bois frais à gauche et prairie ouverte à droite](passages/prairie_clairiere.png)](passages/prairie_clairiere.png) | [![Les fleurs prennent la lumière au bord du sentier](passages/prairie_soir_clairiere.png)](passages/prairie_soir_clairiere.png) |

Les [arbres en deux résolutions](../../outils/plateau/urbus_flore.py) gardent leur centre et le tracé des branches principales. Les [plantes basses](../../outils/plateau/urbus_prairie.py) suivent les groupes d’arbres, le dénivelé local et une estimation d’humidité de décor. Le [tutoriel Godot sur les MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) guide le regroupement par parcelles. Le [matériau des deux silhouettes](../../jeu/plateau/feuillage_urbus.gdshader) s’appuie sur la position du pied pour incliner la cime aux deux distances.

Au premier tournant, regardez [la pente derrière la lanterne](passages/abords_balcon.png), puis revenez vers le versant depuis [les arbres au pied de la falaise](passages/abords_contrebas.png). Sur ces deux prises Windows 0.6.2, les bancs de grès, les lianes et les arbres bas raccordent la paroi à la prairie sans barrer la vue vers le sud. Ce relief de proximité complète l’[étude de seuil de la carte 002](../cartes/002-v1/vues/seuil.webp), une image de conception du projet.

Les piles et les arcs des [lacets](../../outils/plateau/urbus_falaise.py) portent chaque volée. Au dernier tournant, regardez entre les garde-corps. La lumière se détache au-delà du chemin et les arbres bas du verger apparaissent à l’approche d’Urbus. Les [plantations](../../outils/plateau/urbus_flore.py) combinent cinq ports d’arbre, des touffes fleuries, des épis, des arbustes au pied des grès et trois types de lianes. Ces choix de végétation et la structure des soutènements sont des interprétations. La bande de marche et la visibilité du repère lointain sont à préserver lors de l’extension de la vallée.

| Depuis le pied des lacets | À la lisière d’Urbus |
|---|---|
| [![Arcs de pierre, anneaux de bronze et piles au pied des quatre volées](passages/urbus_arches.png)](passages/urbus_arches.png) | [![Verger en fleurs, arbre élancé et frondaisons à l’approche de la mesa](passages/urbus_lisiere.png)](passages/urbus_lisiere.png) |

**Autre version, film *Progressive*.** Le [relevé du panorama du 002](../sources/films-decors.md) décrit un premier plan ocre et herbeux, une corniche dans la brume et des tables vertes au loin. La vallée reprend ces familles de relief et de couleur. Le [visuel promotionnel présenté en salle, SAOP_yuke_visual](https://cinema.u-cs.jp/wp-content/uploads/2021/11/SAOP_yuke_visual.jpg), reproduit dans le [compte rendu japonais de Cinema Art Online](https://cinema.u-cs.jp/event/sao-p_sa2/), ne fixe ni le cap de la sortie ni la disposition des rues. Comparaison d’après la [fiche du 002](../../etages/002.md) révisée le 28 décembre 2026.

### Dans les rues d’Urbus

**À la tombée du jour.** Depuis la [terrasse de l’auberge](passages/lueur_soir_terrasse.png), regardez les trois épis dorés sur le battant bleu, puis retournez-vous vers la place. Au bout de quelques instants, deux coups de cloche espacés se répondent. Le son vient des [deux baies sous les flèches du temple](passages/lueur_temple.png). L’échange lent et le faible éclairage de la ruelle s’appuient sur [Rondo, parties 2 et 4](../../etages/002.md), en traduction anglaise. Les deux tours, le motif de la porte et l’intervalle exact relèvent du projet.

Deux traces de roues longent les étals du [marché](passages/lueur_marche.png) puis s’effacent avant les degrés. Des filets bleus et or suivent les joints. Au sud, l’eau qui déborde de la [vasque du carrefour](passages/lueur_soir_source.png) laisse une trace sombre au milieu de l’herbe. Ce sont des détails de conception. Les quatre vues ont été prises en jeu le 29 décembre, pendant la phase 4.

**Reprise du 29 décembre, phase 3.** Regardez la couleur au sommet du [porche sud](passages/cite002_porche_sud.png). Les deux faces d’une porte portent le même émail. On retrouve le rouge au sud, l’ocre à l’ouest, le bleu au nord et le vert à l’est. Ces quatre signes aident à se repérer depuis les rues. Le regard dans l’axe du marché à dix mètres du seuil suit L018. Le projet réserve l’ouverture centrale de cinq mètres entre les piédroits selon L013, en attendant le passage japonais.

| La place apparaît au sommet des marches | Derrière les toits, la porte nord |
|---|---|
| [![Montée vers l’arche. Le temple dépasse des arbres sur la droite](passages/cite002_degres.png)](passages/cite002_degres.png) | [![Fût brisé à droite de la chaussée nord avec ses débris dans le dégagement](passages/cite002_colonne.png)](passages/cite002_colonne.png) |

Pour retrouver le premier axe, se placer à X 0 et Z 49, puis lever le regard de 7° vers le nord. Dans la seconde vue, prise à (−2,29, −116,6), la colonne se dresse à 12,53 m du visiteur. Le [repère V1](../cartes/002-v1/donnees/reperes.csv) place le centre en (6, −126). Le fût simplifié et la seconde colonne de l’ancienne promenade ont fait place à un seul ensemble au bon emplacement. La variante *Curable Pain* traduite, L032, donne la large colonne dégradée près de la porte. Les tambours, les onze débris et la cassure oblique sont des choix du projet. Les arêtes des blocs s’inspirent du [tutoriel de maçonnerie de Grant Abbitt, B3D101](https://www.b3d101.org/en/2.8/Learn/Blender2.8/well.html).

Au centre, les [clochers à l’est de l’arche](passages/cite002_vitrail_haut.png) et les [tuiles sous la passerelle orientale](passages/cite002_haut_est.png) se répondent par les filets de cuivre. Les deux clochers, le vitrail et les sept marques au départ des ponts sont dessinés pour la promenade. Garder la perspective vers l’ouest depuis la future pièce haute. Les [appuis de toiture](../../outils/plateau/urbus_couronne.py) reprennent les pans des modèles avec leur échelle et leur orientation réelles. Des arêtes restent trop raides pour se poser, notamment au droit des lucarnes. Aucun saut obligatoire entre maisons n’a été déduit de L014.

Sur le [comptoir de la venelle](passages/cite002_comptoir.png), des baguettes en laiton bordent les plateaux. Sur la rue principale, les [paniers et les plateaux de balance](../../outils/plateau/urbus_metiers.py) sont fixés aux étals. L’animé fourni guide la lecture des premiers plans. [AJ11, 17:20, rue sous auvents](https://github.com/goldaj/aincrad-visual-references/blob/03a66dcd0de332e6b7744849c833fe79e6511a2e/etages/001/anime/AJ11-1040000-rue-marches-auvents.jpg) et [AJ11, 17:40, récipients devant les baies](https://github.com/goldaj/aincrad-visual-references/blob/03a66dcd0de332e6b7744849c833fe79e6511a2e/etages/001/anime/AJ11-1060000-marche-vases-etal.jpg) viennent du 001. L’[enseigne d’auberge d’AJ05, 11:20](https://github.com/goldaj/aincrad-visual-references/blob/70179f8629fd34a4d37451990bbed78fa496df5a/etages/057/anime/AJ05-0680000-marten-enseigne-auberge.jpg) concerne le 057. Ces liens privés éclairent l’échelle du mobilier et la lisibilité de l’enseigne en biais. Les implantations d’Urbus suivent la V1.

**Prises antérieures de la ville**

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

**Pour rejoindre la crête par les airs**, passez en vol avec **F** et montez au-dessus de l’arche. Visez le disque puis appuyez sur **G**. Le [plan haut](passages/abords_plan_crete.png) fait ressortir les sept ponts sur les toits. Au bout de l’un d’eux, suivez le [chemin de crête](passages/abords_vol_bord.png). Ces captures Windows 0.6.2 montrent le raccord des ponts de 1,65 m avec la couronne de 4 m. Ces largeurs et les sept angles sont des choix de la V1, dans les limites du livret traduit (L033 à L035). Le parcours à pied par la maison du nord complète désormais cette approche sur la branche du 002.

**En 0.6.2, onze points d’intérêt** figurent sur le plan de la vallée et de la ville. La porte au taureau et la prairie précèdent la porte sud, le marché, l’arche, le temple, la pâtisserie, la colonne du nord et l’auberge. Les deux derniers repères ouvrent les pistes à l’ouest et au sud. Survolez les noms dans **M**, alternez entre **Vue vallée** et **Vue de la ville**, ou rendez-vous directement à **Arche d’Urbus**. Sur l’itinéraire retour, **Tab** et **V** gardent la mini-carte à portée de main. Les [contrôles PC](essais.md#version-windows-062) couvrent le retour à la tour et à la Cité.

**À conserver pour la suite.** Garder les ouvertures de la mesa, les perspectives de la rue sud, le dégagement de la fenêtre haute du bâtiment oriental sur la place et les raccords du plateau autour de cette première vallée. Les quartiers au-delà de la zone construite, les autres villes et les intérieurs hors d’Urbus restent à réaliser. Pour toute nouvelle planche du roman ou de l’animé, reprendre la comparaison depuis les points d’intérêt correspondants. Aucune image protégée n’entre dans les ressources du jeu.

### De la maison du nord à la crête

**En partant de la place.** Longez la rue vers le nord. Au bout de 62 m, tournez à gauche, remontez la venelle et prenez de nouveau à gauche. Sur le battant de la dernière maison, cherchez le losange bleu au-dessus du heurtoir. **E** ouvre la maison. Le même emblème signale une pierre au ras du sol. Approchez, pressez **E** puis passez dans l’axe en regardant vers les marches. Le personnage se baisse automatiquement. **L** allume la lanterne.

| [Maison du nord, depuis la venelle](passages/urbus_approche_maison.png) | [La cache après déplacement du panneau](passages/urbus_cache_ouverte.png) |
|---|---|
| [![Montants de grès et heurtoir sous le losange](passages/urbus_approche_maison.png)](passages/urbus_approche_maison.png) | [![Le premier nez de marche apparaît derrière la pierre](passages/urbus_cache_ouverte.png)](passages/urbus_cache_ouverte.png) |

**Dans la maison.** Une [croisée condamnée](passages/urbus_piece_nord.png) laisse pénétrer un peu de lumière entre les lames. Sur le [dressoir](passages/urbus_dressoir.png), la vaisselle ébréchée et les deux jarres suggèrent un abandon ancien, sans l’attribuer au texte. Les poteries sont tournées à partir d’un profil du pied au col et au creux intérieur, selon le [tutoriel Blender sur les surfaces de révolution](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html). Des chevrons usés et des ferrures accompagnent la pierre mobile. Comptez les clous de cuivre sur les renforts de bois dans la galerie, de un à six en approchant du puits.

**La galerie.** Comptez vingt marches jusqu’au premier coude. Suivez les traverses éclairées sur 66 m, puis pressez **E** au pied du puits pour gravir l’échelle. Une deuxième pression inverse le sens. Sur la crête, vous faites face au premier pont. La trappe sous vos pieds ramène dans le puits avec **E**. La halte garde la position, le regard et l’état du panneau à l’intérieur. En marche, la mini-carte passe au dessin de la galerie. **M → 002 · Urbus → Passages** ouvre le [plan du nord](passages/urbus_plan_galerie.png), repères 20 à 23.

| [Au bas des marches, vers l’ouest](passages/urbus_galerie_nord.png) | [Depuis le fond du puits](passages/urbus_puits.png) |
|---|---|
| [![Traverses et lits de pierre du premier couloir](passages/urbus_galerie_nord.png)](passages/urbus_galerie_nord.png) | [![Échelle de bois, ferrures et lumière du jour](passages/urbus_puits.png)](passages/urbus_puits.png) |

**Au débouché du puits.** Depuis (−50, 40, −139) dans le repère d’Urbus, viser le disque au sud-sud-est. Les deux vues du jeu ont la même position. Le premier pont rejoint le disque au-dessus de l’arche. Les toits en contrebas servent de repères au retour.

| [Première passerelle en plein jour](passages/urbus_haut_du_puits.png) | [Même vue en appuyant sur F6](passages/urbus_haut_du_puits_soir.png) |
|---|---|
| [![Première passerelle et lueur de la place](passages/urbus_haut_du_puits.png)](passages/urbus_haut_du_puits.png) | [![Les premières lanternes et les toits au couchant](passages/urbus_haut_du_puits_soir.png)](passages/urbus_haut_du_puits_soir.png) |

**Sources et limites.** Le livret [Curable Pain](https://sao-p.net/bddvd/) en traduction place une maison abandonnée au nord. Il décrit le mur mobile, l’ouverture de 80 cm sur 1 m, les vingt marches, la galerie et l’échelle de bois. L’estimation de la montée autour de 50 m reste en [C057 et D171](../cartes/002-v1/donnees/README.md). Le [plan V1](../cartes/002-v1/donnees/interieurs.json) place les deux extrémités de l’échelle à la même abscisse, de −1 m à +40 m. Les 41 m de montée et les six coudes suivent ce choix. Le décor de la pièce, les sept côtés du motif, la trappe et les éclairages sont propres au projet. Aucune planche consultée n’établit leur dessin. Le [tutoriel Blender sur les répétitions à pas constant](https://docs.blender.org/manual/id/4.5/modeling/modifiers/generate/array.html) a servi pour les vingt girons de 30 cm et les 128 barreaux. Les contacts suivent une rampe qui se termine sur le dernier giron avant le virage.

### La pièce haute du temple

À l’est de l’arche, traversez les deux vantaux ouverts. La première volée suit le mur sud. Sur le palier oriental, traversez la nef puis remontez vers l’ouest. Chaque volée compte 23 marches. La [carte de la nef](passages/urbus_plan_nef.png) et les repères 24 et 25 montrent le trajet et la fenêtre.

| [Entre les vantaux, regard vers l’est](passages/urbus_nef_entree.png) | [Première montée, mur sud](passages/urbus_nef_escalier.png) |
|---|---|
| [![Voûte bleue, tribune et suspensions](passages/urbus_nef_entree.png)](passages/urbus_nef_entree.png) | [![Main courante et palier oriental](passages/urbus_nef_escalier.png)](passages/urbus_nef_escalier.png) |

Le [récit de l’Interlude](../../etages/002.md) place à l’est de la place une salle haute avec fenêtre. Depuis (34, 11, 0), à 1,67 m au-dessus du sol, regardez plein ouest, inclinaison de −11,1°. L’arche se présente de profil. Au centre, la lueur bleue et le cercle au sol indiquent l’axe du portail. Les deux volées, le nombre de marches, le palier et les hauteurs sont des choix de la V1. La scène de la fenêtre de Taran, en L004, relève d’un autre lieu.

| [Place depuis la chambre](passages/urbus_nef_fenetre.png) | [Même fenêtre au couchant](passages/urbus_nef_fenetre_soir.png) |
|---|---|
| [![Profil de l’arche et ombre sur le dallage](passages/urbus_nef_fenetre.png)](passages/urbus_nef_fenetre.png) | [![Lumières de la place et soleil au-dessus du rempart](passages/urbus_nef_fenetre_soir.png)](passages/urbus_nef_fenetre_soir.png) |

**Vérification en mouvement.** À 92 cm du centre de la fenêtre, [d’un côté](passages/urbus_nef_cote_-1.png) puis [de l’autre](passages/urbus_nef_cote_1.png), le tableau de pierre entre dans le champ et le portail reste visible de profil. Ces deux prises de vue proviennent du projet. Aucune planche consultée ne fixe un angle plus précis.

La rosace occupe désormais le fronton au-dessus de la baie. L’encadrement bleu et or, les arcs et les joints des claveaux s’appuient sur le [tutoriel de construction d’arcs dans Blender](https://cgian.com/blender-arch/). Le verre arrête la capsule. Le [contrôle des visées](essais.md#la-maison-du-nord-et-la-nef) vérifie séparément le dégagement devant et derrière lui. La promenade conserve les signets locaux et le retour à la Cité.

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

### La savane et le vallon des deux roches

**Chantier du 002, 29 décembre.** Depuis la porte ouest, suivre la route au milieu des grandes herbes. Elle rejoint la savane après 1 014 m puis redescend sur 700 m entre les roches. Au fond, le chemin tourne vers les terres nues. Les 80 premiers mètres de cette troisième piste sont ouverts. Sur la carte des passages, les boutons **Savane de l’ouest** et **Vallon des deux roches** donnent accès à la fin de chaque grand tronçon. Cette première extension portait le plan du 002 à quinze étapes et six accès.

| [Les hautes gerbes, premier virage](passages/savane_gerbes.png) | [Les grands arbres de la savane](passages/savane_ombelles.png) |
|---|---|
| [![Piste entre les gerbes](passages/savane_gerbes.png)](passages/savane_gerbes.png) | [![Couronnes étalées sur la plaine](passages/savane_ombelles.png)](passages/savane_ombelles.png) |

Les [deux roches](passages/savane_deux_roches.png) s’écartent à l’entrée du vallon. Depuis le [survol](passages/savane_vol_vallon.png), les bancs du sud se succèdent en longues marches. Des cheminées plus hautes découpent la rive nord. Le [plan de la vallée](passages/savane_plan_goulet.png) distingue les deux points voisins, au fond et sur le replat. Ces vues du 29 décembre sont celles du projet. Les formes du grès, les éboulis et les arbres en parasol prolongent les indications du texte. Aucune planche de l’animé de 2012 consultée ne fixe cette perspective.

Le replat est au nord du coude. Pour l’atteindre à pied, suivre la piste vers l’ouest sur une quarantaine de mètres. Remonter le flanc à droite puis longer la rive haute en revenant vers l’est. L’écart vertical de 5 m et l’ordre des paysages viennent du [récit de Rondo, Interlude, témoin anglais](../../etages/002.md). Le côté nord, l’approche à pied et la forme des dalles sont des choix du projet. Garder la vue dégagée depuis la lèvre, le passage bas dans les deux sens et les futures arrivées depuis les terres arides.

| Au pied de la roche | Au bord du replat, regard vers le sud |
|---|---|
| [![Joints de grès et petites touffes dans les ressauts](passages/savane_pied_replat.png)](passages/savane_pied_replat.png) | [![Au pied du guet, la piste reste visible derrière la lèvre](passages/savane_guet.png)](passages/savane_guet.png) |

Pour retrouver ce regard en jeu, se placer environ neuf mètres au sud du repère 15, juste avant le décrochement. Viser le milieu du sentier puis faire un pas de côté et regarder [vers Urbus, à l’est](passages/savane_guet_est.png). L’examen depuis la hauteur des yeux laisse ouverte la vue plus basse du texte.

### Le pont naturel et le creux aux arbustes

Depuis la sortie sud d’Urbus, à la fourche, prendre à droite entre les touffes de chaume. La piste ondule sur 1 128 m dans les pâtures. Arrivé au bord, regarder à gauche puis longer la faille de quelques pas pour voir le jour sous le pont. Passer sur le dos de pierre et suivre la descente sur 321 m jusqu’au creux. Le départ **Pont naturel** mène sur la rive nord-est. **Creux aux arbustes** rejoint l’autre bout du sentier. Les [dix-neuf étapes et huit départs](passages/pont_plan_pont.png) sont répartis sur le plan entre Urbus, Savane et Pâtures.

La [description anglaise dans Rondo](../../etages/002.md) place un creux bordé d’arbres bas après le franchissement. Le fond et le tablier sont séparés de 10 m d’après le témoin chinois, sous réserve du japonais. Les 30 pieds anglais laissent la dimension incertaine ([D276](../divergences.md)). La [V1](../cartes/002-v1/donnees/traces.json) fixe l’axe à −45°, 43 m sur 12 pour le rocher et 113,14 m pour la piste de rive à rive. L’arche irrégulière, le grès et les racines sont nos choix. Aucune planche consultée ne fixe ce cadrage. L’arche du jeu Echoes reste distincte.

À la verticale du centre local (−830, 1 130), le lit est à −4 m, la traversée à +6 m. Pour descendre, décoller avec **F** du côté libre, se placer au-dessus du fond et atterrir avec **G**. La marche passe sous la voûte dans les deux sens. La remontée lointaine vers le sud reste à raccorder. La petite dépression à la sortie du pont et la grande cuvette du sud sont deux lieux différents.

La construction suit le [tutoriel Blender sur les raccords entre boucles](https://docs.blender.org/manual/en/4.2/modeling/meshes/editing/edge/bridge_edge_loops.html). Les sections fermées de l’intrados et du dos du pont sont raccordées dans le même ordre, avec un relief propre à chaque appui. Les rives, les contacts de la voûte et la nappe du fond restent éditables dans la source Blender.

| Du fond de la faille vers la voûte | Depuis le bord gauche du tablier |
|---|---|
| [![Trouée sous le pont et graviers du fond](passages/pont_en_bas.png)](passages/pont_en_bas.png) | [![Lits du grès et fond de la faille](passages/pont_vide.png)](passages/pont_vide.png) |

Sur la [vue en vol](passages/pont_vol_pont.png), repérer le centre du rocher. Au sol, partir 32 m au nord-ouest de ce centre dans la faille puis regarder vers le sud-est. Depuis le pont, avancer de 3,54 m sur la gauche en venant d’Urbus et regarder en contrebas. Les joints se décalent au fil des rives. Des bancs de gravier et quelques plantes soulignent les écoulements anciens.

| Entrée du creux à une trentaine de mètres du coude | Quatre pas dans le bosquet |
|---|---|
| [![Approche de la petite dépression](passages/pont_lisiere.png)](passages/pont_lisiere.png) | [![Les arbres bas au nord-ouest du coude](passages/pont_sous_bois.png)](passages/pont_sous_bois.png) |

Depuis le [sentier de liaison](passages/pont_sentier_sud.png), se retourner vers le coude. La forêt générale de la V1 laissait presque 78 m avant le premier tronc. Pour rendre lisible la bordure décrite par le roman, 109 petits arbres poussent maintenant en bouquets irréguliers. Chênes bas, fruitiers en fleurs, fougères et lupins sont des choix de dessin. La [méthode de distribution de Blender](https://docs.blender.org/manual/id/3.3/modeling/geometry_nodes/point/distribute_points_on_faces.html) a servi pour l’espacement minimal, ici 4,39 m entre pieds des nouveaux arbres. Les trois directions du chemin sont réservées, y compris vers la future citerne.

### La bifurcation des fossiles

Depuis le carrefour des pâtures, suivez la piste qui part à gauche en sortant d’Urbus. Après les fruitiers, la prairie s’ouvre. À environ 776 m du carrefour, la piste de Marome oblique au sud-est et un chemin plus étroit remonte au nord-est. Le premier chemin rejoint désormais la voie venue de la porte est. Le second la croise avant sa limite actuelle, marquée par un échalier. Le menu **M → Passages → 002 → Piste des fossiles** revient au coude en regardant vers le sud.

Au repère 26, cherchez la [borne depuis le chemin](passages/levant_vers_rose.png). Au-delà des herbes, des pierres affleurent dans la pente. Au [coucher du soleil](passages/levant_soir_rose.png), les reflets chauds des pointes suivent le regard. Au repère 27, les [douze traits de la rose](passages/levant_douze_traits.png) entourent un cabochon. Les quatre pointes les plus longues donnent les directions cardinales. Ce sont des vues de notre promenade sur PC, le 29 décembre. Le disque et sa position viennent des [choix de la V1](../cartes/002-v1/donnees/reperes.csv), lignes `pature-ne` et `borne`. Les couleurs des roches, les éclats de laiton, les fleurs et la butte sont des choix de modélisation. Aucune vue de l’animé ou du roman consultée ne situe ici un carrefour ou une rose. Les [textes sur Marome](../../etages/002.md) renseignent la situation du village.

### Les Boucles de l’est

Revenez vers Urbus par la [porte orientale](passages/est_retour_est.png) ou rejoignez son seuil depuis **M → Passages → 002 → Porte est**. En s’éloignant de la ville, le chemin traverse la prairie d’arrivée, contourne une hauteur et rencontre la [piste des fossiles](passages/est_vol_aiguillage.png). Restez sur la piste principale jusqu’à la jonction des deux portes. Depuis son dernier coude, retournez-vous. Sur la [borne au couchant](passages/est_soir_deux_portes.png), les [deux médaillons](passages/est_sous_laiton.png) se lisent de près. L’émail ocre à gauche désigne les pâtures et la rose. À droite, le bleu accompagne le retour à la porte est. Captures de notre promenade PC du 29 décembre. Après la jonction, gardez le cap au sud-est pour atteindre Marome.

Le [détour par l’est](../../etages/002.md) est évoqué dans le récit traduit associé au film, L032. La [page 14 de l’aperçu japonais](https://sao-p.net/bddvd/sample/) appuie les 3 km vers le sud-est. La courbure, les croisements et la position de la jonction appartiennent à la [carte du projet](../cartes/002-v1/donnees/reperes.csv). Le grès étagé, la hauteur du replat, les murets et la borne bicolore sont des créations pour la promenade. Aucune image consultée n’identifie une vue de ce carrefour dans le premier SAO.

### De Marome au filon

En arrivant d’Urbus, la voie des provisions débouche sur la place. Ouvrez **M → Passages → 002 → Marome** pour consulter le [détail des rues](passages/marome_plan_marome.png). L’échelle rapproche aussi les maisons quand on rejoint le village à pied. La halle au sud-ouest et l’étal à la [balance de laiton](passages/marome_balance.png) encadrent la rue du bazar. Suivez cette rue vers l’est. La roue de bois au pignon signale [l’atelier ouvert](passages/marome_forge.png). Faites le tour de [l’enclume](passages/marome_enclume.png) pour vous approcher du [foyer](passages/marome_foyer.png). Images de la promenade PC du 29 décembre, vues à hauteur d’œil sauf le plan. Le sentier de la mine quitte la place vers le sud-est. Son terminus est à neuf mètres du filon, à ciel ouvert.

La distance depuis Urbus et la direction reprennent L032 et la [page 14 de l’aperçu japonais](https://sao-p.net/bddvd/sample/) du récit lié au film. La [discussion de la forge](../divergences.md#d07) distingue le traitement du minerai de la remise en état des armes. L’offre restreinte du village guide le choix des provisions et des outils. Le [plan du projet](../cartes/002-v1/donnees/implantations.csv) fixe la disposition des 22 maisons, 71 arbres, l’échoppe, la halle et l’atelier de 13 × 10 m. Le décor de la mine, le mobilier, l’architecture et le maintien d’un atelier ouvert sont des choix de conception. Aucune des vues étudiées ne fixe ce cadrage du village dans le premier SAO. Les décors d’Echoes restent attribués à ce jeu dans la [fiche d’étage](../../etages/002.md).

Le [modèle de Marome](../../outils/plateau/marome_blender.py) décale les rangées de tuiles et taille les rives d’après le [pas à pas sur la disposition des tuiles](https://blender.stackexchange.com/questions/185130/creating-an-irregular-array-for-these-rooftop-tiles/185134). Pour la [forge](../../outils/plateau/forge_marome.py), les rangs de briques et le rebord du foyer suivent le principe du [tutoriel de 3D Tudor](https://www.patreon.com/3DTudor/posts/how-to-create-in-172607571). Le [guide des auvents](https://superhivemarket.com/products/scaffold-awning-builder/docs) a servi au dessin des plis et de l’ourlet festonné de [l’étal](../../outils/plateau/marome_halle.py). Aucun modèle ni extension de ces exemples n’est nécessaire à la génération.

#### La place et les seuils de Marome

En arrivant de l’ouest, le regard traverse la [place de Marome](passages/marome_place_marome.png) entre les toiles rayées du bazar et le toit bleu du [puits](passages/marome_puits.png). Un cercle de pierre grise borde la margelle. À droite, du côté de la [halle](passages/marome_halle.png), contournez les paniers pour voir les provisions suspendues à la poutre. Les petites voies vers les [potagers et les portes au couchant](passages/marome_soir_porte_vermeil.png) apparaissent sur la carte de quartier. Les maisons restent fermées. Le puits, le calepinage, les murets et les sentiers sont des créations du projet. Les rues et les emprises des bâtiments de la V1 restent en place.

Sur le [front de taille](passages/marome_filon.png), la veine gris-bleu passe derrière les étais de bois. La [charrette chargée](passages/marome_charrette.png) repose à l’ouest de l’extrémité du chemin. Elle laisse le passage vers la roche. Les [gradins vus depuis la piste](passages/marome_front_taille.png) se prolongent sur la butte, obtenue en faisant varier progressivement la hauteur autour de deux centres, d’après l’[exemple de paysage par édition proportionnelle de Blender](https://docs.blender.org/manual/en/latest/editors/3dview/controls/proportional_editing.html). Le profil de la V1 reste prioritaire sur le chemin. Les images de ce paragraphe et du précédent proviennent de la promenade PC du 29 décembre. Le lieu de la veine vient de la carte du projet. Aucune source consultée n’établit la couleur du filon ou l’emplacement des étais.

### De la prairie à la cuvette

À la fourche, partir au sud-ouest. La [voie des pâtures](passages/cuvette_pature.png) franchit une première crête d’herbes, tourne vers le levant, puis rejoint le versant occidental de la vallée. Les [Dents du couchant](passages/cuvette_dents.png) se trouvent à l’écart à l’est. La voie du bassin mesure 2 810,70 m du carrefour à l’entrée du défilé. Son tracé et le groupe des Dents appartiennent à notre carte. Les reliefs des pâturages s’inspirent du paysage de la [fiche du 002](../../etages/002.md).

À l’entrée de la prairie allongée, un sentier de terre quitte la voie principale sur la droite. Il grimpe sur la mesa. Depuis le plan, choisir **Cuvette** puis **Mesa d’observation**. La ligne verte du [plan rapproché](passages/cuvette_plan_cuvette.png) suit la montée. La deuxième page des destinations permet d’arriver directement entre les buissons, le regard vers l’est-sud-est. La [vue de jour](passages/cuvette_observatoire.png), [la même à la lumière du soir](passages/cuvette_soir_observatoire.png) et [le contrechamp sur la mesa](passages/cuvette_contrechamp.png) permettent de repérer la trouée. Au fond, [l’entrée du défilé](passages/cuvette_gorge.png) mène au [coude entre les parois de grès](passages/cuvette_passe.png). Ces captures du 29 décembre viennent de la promenade à hauteur d’œil et de son plan sur PC. L’ovale mesure environ 200 × 50 m dans le passage de *Rondo* traduit en chinois, [L020](../cartes/002-v1/donnees/lectures.csv#L21) et [lecture des pâtures](../sources/progressive-1-2.md). Son orientation, les 21 petits arbres en arc, les cépées au premier plan et les couleurs sont des interprétations de la V1. La première courbe ouvre environ 200 m du défilé. Le japonais du passage reste à contrôler. Aucune planche consultée n’établit le cadrage exact depuis cette mesa.

Le [guide du paysage triangulé en édition proportionnelle](https://docs.blender.org/manual/en/latest/editors/3dview/controls/proportional_editing.html) a servi au choix des profils progressifs de la rampe et à la reprise de la lèvre sur la grille. Le [tutoriel sur le feuillage du diorama](https://80.lv/articles/using-blender-substance-3d-designer-to-make-a-stylized-diorama-in-unreal-engine-5) suggère les groupes de feuilles à normales rayonnantes. Le [guide du bruit de Blender](https://docs.blender.org/manual/nb/4.0/modeling/geometry_nodes/texture/noise.html) a servi à distinguer grandes déformations du grès et fissures de surface. Le calcul du [relief](../../outils/plateau/relief_cuvette.py), le [décor](../../outils/plateau/cuvette_blender.py) et les [buissons du sommet](../../outils/plateau/broussailles_mesa.py) sont reproductibles sans extension. [Mesures et contrôles](essais.md#la-mesa-et-le-défilé).

### Du coude de pierre à la forêt

À la sortie de l’ovale, les bancs de grès montent par étages. Au [coude de pierre](passages/foret_plan_coude.png), la traverse part à l’ouest. Rester entre les [parois ocre](passages/foret_tables.png), puis suivre le sentier de terre dans l’ombre des [grands fûts](passages/foret_grands_futs.png). Chercher le [rideau de lianes](passages/foret_lianes.png) contre la paroi et suivre son pied vers les [grappes fleuries](passages/foret_rideau.png). Les [derniers arbres](passages/foret_foret.png) se séparent là où reparaissent les pavés. Les images du jeu, prises à hauteur d’œil le 29 décembre, suivent le défilé de la V1 sur 3 330 m. Les 300 premiers mètres de la traverse sont ouverts.

Le passage de *Rondo* [L021 et L022](../cartes/002-v1/donnees/lectures.csv#L22), consulté en traduction chinoise, donne les tables de pierre, la forêt méridionale, les lianes, le brouillard, la chaussée et les deux cornes. Le japonais reste à vérifier. Les pins en bouquets, les mousses et les fleurs en clochettes sont une proposition de décor. Dans l’exemplaire fourni de l’animé de 2012, [la forêt du 022, épisode 11 à 06:50](https://github.com/goldaj/aincrad-visual-references/blob/da28921e34e8d656661b234a152025057cd7564d/etages/022/anime/AJ11-0410000-foret-sous-bois.jpg) donne une indication de lumière. Comparer les troncs sombres et les plans de plus en plus verts et diffus avec [le sous-bois du jeu](passages/foret_sous_bois.png) puis [le contre-jour du soir](passages/foret_soir_foret.png). Cette référence privée renseigne le style uniquement. Le contour, les pentes et l’orientation du sentier sont ceux du projet.

Sur la seconde page des destinations, sélectionner [Éclaircie des cornes](passages/foret_plan_lisiere.png). À X = 460, Z = 7 170 et Y = 3,32 m dans le repère d’Urbus, la vue porte vers l’est-sud-est, à 1,50 m du sol. Le centre de la tour est à 2,14 km. Comparer [la trouée](passages/foret_cornes.png) et [la même vue à 4 200 m de portée](passages/foret_cornes_4200.png). La silhouette tient peu de place à cette distance. Les limites de visibilité restent celles du joueur. À ce stade du chantier, les pavés s’arrêtent au bout de 95 m et le socle de la tour attend son terrain. La tour ne s’ouvre pas encore. Réserver la ligne de vue entre les arbres et au-dessus des prochaines terrasses. Préserver la traverse pour un accès ultérieur depuis l’ouest.

Le [guide Godot sur le brouillard](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html) a servi à moduler sa courbe de profondeur sous la canopée et à retirer cet effet en hauteur et à la lisière. L’[exemple de section variable le long d’une courbe](https://blender.stackexchange.com/questions/238204/how-do-i-make-varying-curve-bevel) a guidé le dessin des cornes avec des sections qui s’affinent le long de l’axe. Les sources sont le [décor forestier](../../outils/plateau/foret_blender.py), la [silhouette du 002](../../outils/plateau/silhouette_tour_002.py) et la [scène éditable](../../sources/plateau/Foret.blend). [Vérifications de la traversée](essais.md#la-traverse-et-la-forêt).

### Taran, de la porte du bois au tapis

Depuis l’éclaircie des cornes, [la chaussée forestière](passages/taran_dalles.png) quitte le sous-bois. Au bout de 1 017 m de pavés, elle passe sous la [porte du bois](passages/taran_bois_taran.png). La rue tourne vers la gauche pour atteindre la place. À droite, la venelle mène à la [taverne de la source](passages/taran_taverne.png) et aux [cinq filets d’eau](passages/taran_eau_vive.png). La [porte orientale](passages/taran_portail_est.png) est une hypothèse de la carte. Elle réserve la sortie vers le parvis.

Le japonais de *Rondo* §9 [L001, L003 et L004](../cartes/002-v1/donnees/lectures.csv#L2) situe la ville dans une mesa évidée, la taverne au bord de l’eau et la place ronde à l’est. Il donne une indication de volume bâti et de hauteur relative. Le [dessin V1](../cartes/002-v1/fabrication/bourgs.cjs#L355) choisit un rayon de 95 m et les deux passages. La promenade ajoute les niveaux des maisons, la forme des ouvertures et les matériaux. Les [loges](passages/taran_loge.png) et la [chambre vue de la place](passages/taran_salon_bas.png) servent de repères. Les locaux restent vides. Les 46 autres façades ont des portes fermées et onze galeries de plain-pied sont ouvertes.

Depuis la [place de Taran](passages/taran_plan_taran.png), repartir vers l’ouest et prendre la voie oblique au sud-ouest. Au bout de la ruelle, les [quarante marches](passages/taran_degres_taran.png) conduisent à la [pièce haute](passages/taran_chambre.png). Le [plan intérieur](passages/taran_plan_chambre.png) reprend les quatre points et le volume de la V1. La table est à droite et les [chaises](passages/taran_sieges.png) sont tournées vers la fenêtre. Regarder légèrement à droite du nord, vers le coin nord-ouest de la place. Le [regard de jour](passages/taran_fenetre.png) et [le même au soir](passages/taran_soir_fenetre.png) doivent conserver la vue sur le [tapis de l’atelier](passages/taran_tapis.png). La lumière des dix réverbères arrive sur [le métal des outils](passages/taran_soir_marteaux.png). Le tapis et le mobilier restent un lot séparé sans ancrage dans le sol. Le rangement de l’atelier n’est pas animé.

Le regard V1 est à Y = 11 m, le plancher à 9,40 m, les pavés à 3 m. Entre la fenêtre et le tapis, la ligne oblique fait 39,42 m dans ce choix de plan, compatible avec la borne de plus de 20 m de L003. Le [texte japonais consulté](../../etages/002.md#sources-sur-le-premier-sao) ne fixe ni cette cote exacte, ni le cap, ni le modèle du mobilier. Maintenir le cône libre même quand le détail est poussé jusqu’à l’horizon. Garder la hauteur des rampes et l’espace de demi-tour sur le palier pour les essais au casque.

Les vues liées ici proviennent du jeu le 29 décembre. Les images privées de l’animé de 2012 ont été revues pour l’ambiance, [Taft, 011 · AJ03 à 00:02](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/011/anime/AJ03-0002000-taft-rue.jpg) pour les lanternes et les reflets au bassin, [la venelle du 001 · AJ01 à 03:08](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ01-0188000-cite-venelle-facades.jpg) pour les ouvertures hautes et [la vue derrière la grille du 001 · AJ01 à 20:30](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/001/anime/AJ01-1230000-cite-venelle-vue-fenetre.jpg) pour le contraste entre la salle sombre et la rue. Ces lieux restent distincts de Taran. Aucune planche consultée ne fixe le cadre de la fenêtre du 002. Les couleurs et l’organisation du Taran des jeux dérivés restent documentées à part dans la [fiche d’étage](../../etages/002.md).

Les [soubassements et le salon](../../outils/plateau/taran_blender.py), les [maisons](../../outils/plateau/maisons_taran.py) et la [paroi](../../outils/plateau/enceinte_taran.py) ont une [source Blender](../../sources/plateau/Taran.blend). Le [guide des parois épaisses](https://docs.blender.org/manual/id/4.5/modeling/modifiers/generate/solidify.html) aide à fermer les joues de l’escalier et à donner de l’épaisseur à la couverture. Le [tutoriel de ville médiévale](https://80.lv/articles/building-medieval-city-in-un4) inspire la séparation des toitures et la variation des tons aux sommets. [Zehra Khan](https://80.lv/articles/breakdown-stylized-fantasy-valley-where-elves-live) distingue les grandes masses de roche des cassures et des herbages de crête. Les [volumes de la ville](https://80.lv/articles/making-a-stylized-fantasy-town-in-blender-substance-3d-unreal-engine) et les [menuiseries de l’auberge](https://80.lv/articles/001agt-creating-a-stylized-medieval-pub-diorama) ont guidé le second passage sur les pignons, les oriels et les luminaires. Le [tutoriel sur les répétitions](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/array.html) sert au décalage métrique des rangées d’ardoises au premier plan. Les [accès](../../outils/plateau/taran_carte.py) reprennent le [parcours de Dijkstra](https://www.redblobgames.com/pathfinding/a-star/implementation.html#dijkstra) en pondérant les rues par leur longueur. Le [dessin dans Godot](https://docs.godotengine.org/en/stable/tutorials/2d/custom_drawing_in_2d.html) et le [découpage des rectangles source](https://docs.godotengine.org/en/stable/classes/class_canvasitem.html#class-canvasitem-method-draw-texture-rect-region) ont servi à partager le fond entre les deux cartes. [Contrôles du village](essais.md#la-place-et-la-chambre-de-taran).

### De Taran au parvis du labyrinthe

La [porte est de Taran](passages/taran_portail_est.png) ouvre sur 1 127,44 m de chaussée. Dans le [bois des lampes](passages/parvis_bois_lampes.png), cinq fanaux guident la marche [le soir](passages/parvis_soir_feux.png). Le [coude des piliers](passages/parvis_coude_piliers.png) précède la [rosace de la forêt](passages/parvis_vol_rosace.png). Ses 22 pointes alternent deux pierres blondes. Suivre la branche du nord-est pour voir les [premiers roseaux](passages/parvis_roseaux.png), ou redescendre au sud-est vers le [parvis](passages/parvis_parvis.png). La station des grands roseaux de la V1 se trouve plus loin sur la [piste de la mare](#des-grands-roseaux-à-la-mare-des-racines). Sur le plan, choisir **Parvis** puis [le seuil](passages/parvis_plan_parvis_69.png).

Pour retrouver [la façade depuis la rosace](passages/parvis_front.png), choisir **Rosace de la forêt**, page 2 des accès du 002. Garder les pieds entre les deux piliers et viser un peu au-dessus de la porte. Au pied de la descente, regarder [le relief au-dessus du passage](passages/parvis_relief.png) puis avancer sous [les claveaux](passages/parvis_porche.png). Le couloir de 4,70 m de large sur 4,60 m de haut commence en (2 245, 8 120) dans le repère d’Urbus, à la cote 0. [Regard en arrière](passages/parvis_depuis_seuil.png) depuis les premières nervures. Le seuil extérieur est distinct des deux vantaux de l’arène. Le vestibule s’ouvre désormais par **E** sous le porche.

Le [profil des cornes](passages/parvis_vol_profil.png) et [l’emprise du fût](passages/parvis_vol_tour.png) reprennent la [lecture L021–022](../../etages/002.md) de *Rondo* en traduction chinoise, et les 20 niveaux de L012 en traduction anglaise. Passage japonais à contrôler. Les 250 m de diamètre et les 100 m de hauteur sont les cotes retenues sur le plan. Le pluriel de la traduction anglaise de la hauteur reste consigné en D281. Aucune planche consultée ne fixe le cadrage de ce porche. Les [emprises des piliers et le dessin de la rosace](../cartes/002-v1/fabrication/sites.cjs#L547-L569), les fanaux et le coude viennent du projet. Les bronzes, claveaux, médaillons et couleurs de feuilles sont des choix de décor. Les références du [sous-bois](https://github.com/goldaj/aincrad-visual-references/blob/da28921e34e8d656661b234a152025057cd7564d/etages/022/anime/AJ11-0410000-foret-sous-bois.jpg) et des [lampes](https://github.com/goldaj/aincrad-visual-references/blob/06ea60f6b1a6d885e6b8b4650ffbcb0896e874ae/etages/011/anime/AJ03-0002000-taft-rue.jpg) servent à la lumière. Ces images fournies de 2012 se situent respectivement au 022, épisode 11 à 06:50, et au 011, épisode 3 à 00:02. Les captures de la promenade datent du 29 décembre.

La [répartition radiale d’une arche](https://blender.stackexchange.com/questions/21698/how-would-i-create-an-arch) guide les claveaux du [porche](../../outils/plateau/entree_tour_002.py). Le [travail des chants de piliers](https://80.lv/articles/creating-huge-stone-pillars-in-blender-unreal-engine-substance-3d) a servi pour les [assises et leurs cassures](../../outils/plateau/parvis_002.py). Le même passage de dix mètres sert de raccord au premier niveau. Garder les appuis du fût, la largeur d’entrée et les deux visées depuis la lisière et la rosace. [Contrôles du parvis](essais.md#la-rosace-et-le-parvis). À revoir au même endroit après tout changement de lumière, [la descente](passages/parvis_descente.png), [la vue de face le soir](passages/parvis_soir_front.png) et [l’éclairage du portail](passages/parvis_soir_porche.png).

### Du vestibule à la porte aux racines

Choisir **M → Passages → 002 · Urbus → Parvis**. Avancer de quatre mètres sous le porche. **E** sur le clavier ou **B** à la manette ouvre [le vestibule](passages/labyrinthe_entree.png). À chaque palier, la même commande change de niveau dans le sens indiqué. Au retour, le vestibule redonne sur le parvis. Enregistrer une halte conserve la tour, le niveau, la position et le regard. Un seul niveau et ses deux ensembles de motifs communs sont chargés à la fois.

Le jeu suit les [vingt plans de la V1](../cartes/002-v1/fabrication/interieurs.cjs#L366-L431). Les **vingt niveaux** ont pour appui la traduction anglaise de *Rondo* (L012). L’enchaînement des salles, les branches, les hauteurs intermédiaires et les signes sont des choix du projet. Les chevrons mènent du premier palier au suivant. La halte latérale et les niches varient avec les niveaux, des [cornes du premier repos](passages/labyrinthe_repos_01.png) à la [montée vers le niveau 15](passages/labyrinthe_montee_14.png). Les chiffres romains des seuils indiquent des niveaux intérieurs. Préserver les dégagements au pied et sur les côtés de chaque volée.

Au [niveau 20](passages/labyrinthe_plan_20.png), le repos reste à l’écart de l’arène. Passer sous les [deux vantaux ouverts](passages/labyrinthe_apres_porte.png), avancer de 18 m puis se retourner vers le nord-ouest. L’axe de la porte passe entre [les deux vasques](passages/labyrinthe_vasque.png). Le [chapitre 016 de Progressive manga 4, aperçu japonais](https://bookwalker.jp/dede583534-8dc1-48b9-afe9-2a19c6a9c735/?sample=1) situe les vantaux et leurs bandes aux p. 8–17, les colonnes polygonales et les volutes aux p. 18–20. Le travail de cette séance s’appuie sur le [relevé de ces pages](../sources/mangas.md#progressive-manga-4--chapitre-016-aperçu-japonais), sans nouvelle consultation des planches. Comparer les fûts et la [frise sous le bandeau courbe](passages/labyrinthe_frise.png). La couleur des métaux, la [marqueterie de pierre](passages/labyrinthe_marqueterie.png), les vingt travées et l’oculus sont originaux. Les deux battants restent ouverts. Aucune vue de l’animé de 2012 consultée ici ne fixe ce cadrage.

La [salle circulaire](passages/labyrinthe_arene.png) de 132 m de diamètre suit la lecture chinoise de *Rondo* (L022), qui indique plus de 100 m. Au nord, suivre le couloir puis tourner à droite. La [montée en galerie](passages/labyrinthe_quart_150.png) suit la paroi sur un tour. Les deux arbres noueux de la [porte haute](passages/labyrinthe_porte_racines.png) reprennent le motif du texte. Les [nœuds, bourgeons et feuilles émaillées](passages/labyrinthe_bois_noueux.png) relèvent du décor. Le japonais du passage reste à contrôler. Voir [L022, L027 et les écarts des traductions](../../etages/002.md). Sous le seuil à +100 m se trouve le départ de la spirale à +87,40 m. Le sol guide les pieds en pente continue sous 72 marches visibles de 17,5 cm. La carte et la halte distinguent ces deux altitudes. L’accès au 003 reste fermé.

**Atelier** · L’[héritage en Python](https://docs.python.org/fr/3/tutorial/classes.html#inheritance) a permis de reprendre le découpage du 001 dans [l’adaptateur des plans](../../outils/plateau/labyrinthe_plan.py). La [composition d’un intérieur modulaire](https://80.lv/articles/abandoned-faith-creating-a-modular-environment-in-blender-ue5) a guidé le rythme des travées et le rappel des axes dans le sol. La [construction hélicoïdale de Blender](https://docs.blender.org/manual/en/5.0/modeling/modifiers/generate/screw.html) donne la répartition des hauteurs sur un tour. Le [tutoriel Godot sur les matériaux en 3D](https://docs.godotengine.org/en/stable/tutorials/shaders/your_first_shader/your_first_3d_shader.html) sert à faire varier le reflet de l’oculus à partir de la position de surface et de sa normale. Les rendus viennent du jeu le 29 décembre. [Mesures et réserves](essais.md#les-vingt-niveaux-du-labyrinthe-du-002).

Depuis la racine, `blender --background -t 2 -noaudio --factory-startup --disable-autoexec --python-exit-code 1 --python outils/plateau/labyrinthe_blender.py -- .` refait [la source Blender](../../sources/plateau/Labyrinthe002.blend), les vingt GLB et [le registre](../../jeu/monde/labyrinthe.json). Réimporter sans écran. Vérifier `python -B outils/horunka/ressources.py`, puis les [commandes d’essai](../../outils/README.md#essais-windows-en-arrière-plan).

### Des grands roseaux à la Mare des racines

Depuis la [rosace devant les deux cornes](passages/parvis_front.png), prendre au nord-est. La chaussée cède à la terre battue. Les [grands roseaux](passages/mare_trouee.png) sont à gauche après environ 1 161 m de piste. À la trouée, une sente de 26 m conduit [parmi les tiges](passages/mare_roseaux_haut.png). Une seconde bifurcation, près du terme des 1 900 m de la piste principale, donne accès [à la berge sud](passages/mare_au_bord.png). Rejoindre [les premières lames](passages/mare_lames.png) puis regarder [le soir dans le même axe](passages/mare_soir_lames.png).

La [courbe du ponton](passages/mare_pont_courbe.png) tourne avec la rive. Deux essences de bois, des cordages, quatorze bornes et trois lampes guident les pas. [Face aux nénuphars](passages/mare_mare.png), le regard passe au-dessus du cordage intérieur. La profondeur reste faible, avec un fond portant sous l’eau. Depuis [le coude nord](passages/mare_nord_vers_lac.png) suivre les lames jusqu’à [la sortie](passages/mare_sortie_nord.png) et passer sous les arbres jusqu’au chemin de brume. Pour venir dans l’autre sens, choisir **M → Passages → 002 · Urbus → Mare → Ponton nord**. Le [plan local](passages/mare_plan_mare_76.png) et la [mini-carte](passages/mare_mini_mare.png) suivent les deux rives.

La [forme de la mare](passages/mare_vol_mare.png), les 128 centres d’arbres, les taches de feuillage sur l’eau, les lames et la trouée viennent du [dessin V1](../cartes/002-v1/fabrication/sites.cjs#L511-L534), de [la dépression à +0,50 m](../cartes/002-v1/fabrication/relief.cjs#L312) et des [roseaux](../cartes/002-v1/fabrication/sites.cjs#L666-L673). Les [trois repères](../cartes/002-v1/donnees/reperes.csv#L92-L94) sont des extrapolations du projet. Aucune vue d’animation attribuée à ces lieux. Les captures du 29 décembre viennent du jeu. V1 conserve une ellipse irrégulière de demi-axes 103 et 71 m, inclinée de 0,16 radian. En 3D, reprendre ses trois ondulations principales, les 121 sections du dessin et les deux bois. Les deux retours à terre, les équipements, la disposition des fleurs, la hauteur du tablier à +1,30 m et le cheminement sous les arbres sont des choix de la promenade. Garder les deux arrivées libres sur 3,60 m, le centre des troncs et les haltes sur le platelage.

Le [cours de 3D Tudor sur les ponts procéduraux](https://www.skillshare.com/en/classes/blender-geometry-nodes-for-beginners-procedural-bridge-generator/1072868038) guide le calcul des tangentes et des sections communes du [tablier](../../outils/plateau/ponton_002.py). À chaque rive, la terre descend sous les lames. La [leçon Godot sur la lecture de l’écran](https://docs.godotengine.org/en/stable/tutorials/shaders/screen-reading_shaders.html) a servi à choisir une [surface opaque](../../jeu/plateau/mare_002.gdshader) qui traverse la berge. La normale animée, les variations du fond et le reflet coloré évoquent l’eau sans copie de l’écran. Le reflet reste une approximation du ciel et du couvert. Les [tiges](../../outils/plateau/mare_blender.py) fléchissent selon la hauteur au-dessus du pied. [Mesures et contrôles](essais.md#la-mare-et-le-ponton).

### De la mare à la spire par les Filets d’argent

Depuis le ponton nord rejoindre la piste de brume. La première ouverture donne sur [les Filets d’argent](passages/craie_filets.png). Pour retrouver cette vue après un voyage, choisir **M → Passages → 002 · Urbus → Craie → Filets d’argent** puis fermer la [mini-carte](passages/craie_mini_filets.png). Laisser la cascade à gauche et suivre la terre battue. [À un pas de l’écume](passages/craie_ecume.png), le courant s’étale entre les dalles de chaque ressaut. Le soir, [les hauteurs gardent la lumière](passages/craie_soir_filets.png) longtemps après le pied de la chute. En vol, vérifier que les [cinq ressauts](passages/craie_vol_chutes.png) descendent jusqu’au bassin.

La piste passe ensuite entre [deux groupes de vasques](passages/craie_gours.png). Vues [depuis le bord sec](passages/craie_seuil_craie.png), les lèvres de craie s’étagent derrière la première étendue d’eau. Le [gros plan de la carte](passages/craie_plan_craie_83.png) montre les quatre premières au nord-ouest et les trois dernières au sud-est. En continuant vers la spire on passe sous [l’arche ocre](passages/craie_arche_brume.png), vue à X 4 414, Z 5 129,60 m dans le repère d’Urbus, le regard relevé d’environ 15°. [Le même passage au soir](passages/craie_soir_arche_brume.png) et [la vue depuis l’aiguille](passages/craie_vol_haute_spire.png) permettent de retrouver les deux groupes de pitons.

Ces vues du jeu datent du 29 décembre. Les [trois sites](../cartes/002-v1/donnees/reperes.csv#L89-L91) sont des extrapolations de la carte, sans plan identifié de l’animé. La [V1](../cartes/002-v1/fabrication/sites.cjs#L606-L613) indique vingt traits d’eau et sept petits gours. Le dessin figuratif de deux vasques empiète sur la piste. La [découpe de la craie](../../outils/plateau/craie_plan.py) conserve les deux passages à pied, la chaussée et le décalage entre les bassins. Le niveau d’eau et la hauteur des chutes sont des choix du projet. Les [16 groupes de la spire](../cartes/002-v1/fabrication/sites.cjs#L640-L658) donnent 48 empreintes. L’[arche](../../outils/plateau/spire_002.py) unit en hauteur deux des groupes qui touchent la route. Garder les huit points de réception en vol, le passage sous la pierre et la halte au sol. [Mesures](essais.md#la-piste-de-brume-et-la-spire).

La [démonstration d’Airborn Studios](https://80.lv/articles/airborn-3d-production-of-a-stylized-ue5-animation) a guidé le travail des silhouettes puis des corniches à hauteur des yeux. Le [tutoriel sur les cascades stylisées](https://80.lv/articles/creating-a-stylized-waterfall-in-unity-part-3) a servi au [défilement des deux bruits](../../jeu/plateau/craie_002.gdshader) et aux liserés d’écume. Le [maillage](../../outils/plateau/craie_blender.py) porte le temps de parcours, calculé sur les dalles puis en chute libre. Les [rochers de berge](../../outils/plateau/rives_craie.py) regroupent les petits éclats au pied des grands bancs suivant la méthode de [Building Rocky Ground](https://80.lv/articles/building-rocky-ground-with-substance). Le bruit d’eau existant du jeu sert à deux sources spatiales à des hauteurs et vitesses différentes. Les remous et les reflets restent des effets de matière.

### De la spire aux vergers du levant

Depuis la spire, suivre le flanc vers le nord. **M → Passages → 002 · Urbus → Levant** donne aussi accès au départ de la sente. Au [plan des sources](passages/levant_plan_levant_90.png), quitter la piste au sud-est du cirque et suivre le sentier jusqu’aux [arbres jaunes et aux rigoles](passages/levant_arbres_jaunes.png). En arrivant à X 4 600, Z 4 118, tourner le regard vers l’ouest-nord-ouest. La [rive de travertin](passages/levant_travertin.png) prend le [soleil du soir](passages/levant_soir_travertin.png) sur sa gauche. Les [trois vasques vues du ciel](passages/levant_vol_sources.png) donnent les proportions et la disposition en escalier. Les [sources de la V1](../cartes/002-v1/fabrication/sites.cjs#L494-L510) ont trois auréoles claires, 27 filets dessinés par vasque et 90 arbres. Les hauteurs d’eau, les lèvres de calcaire, les [dépôts](../../outils/plateau/finition_levant.py) et la [sente de 603 m](../../outils/plateau/sente_sources.py) sont des choix de la promenade.

Revenir sur le flanc. Au coude, quatre groupes de grès marquent [le grand balcon au soleil bas](passages/levant_soir_entree_balcon.png). Plus au nord, la route passe sous [la lèvre de l’est](passages/levant_levre.png). Le [dessin V1](../cartes/002-v1/fabrication/sites.cjs#L632-L658) fixe les empreintes des groupes. Les [surplombs](../../outils/plateau/balcon_levant.py) ménagent le passage des deux côtés de l’axe. Les hauteurs et les six replats de réception ont été choisis pour le jeu. Le pourtour du disque reste à terminer au-delà de ces roches.

[Les vergers](passages/levant_vol_verger.png) occupent deux parcelles de part et d’autre de la cour. En arrivant du sud, le [pressoir à tuiles rouges](passages/levant_parvis_pressoir.png) est à droite. Une pomme de cuivre suspendue à la charpente signale l’auvent. On peut entrer jusqu’à [la vis et la cuve](passages/levant_panier.png), traverser vers l’appentis de paille et voir les [claies du séchoir](passages/levant_sechoir_est.png). Au-delà du toit, un passage longe le muret jusqu’à [l’allée plantée](passages/levant_fruitiers_est.png). Le [tracé des parcelles](../cartes/002-v1/fabrication/sites.cjs#L468-L492) et les [implantations](../cartes/002-v1/donnees/implantations.csv#L431-L534) guident les [102 fruitiers, les murets et les deux toitures](../../outils/plateau/verger_002.py). La récolte et le mécanisme de pressage sont fixes.

Ces captures du jeu du 29 décembre concernent uniquement des [lieux inventés pour la carte](../cartes/002-v1/donnees/reperes.csv#L83-L88). Aucun photogramme de l’animé n’a été identifié pour ces cinq repères. Conserver les emprises des cultures, les entrées de plain-pied et les dégagements au-dessus de la piste. [Mesures de la marche](essais.md#les-terrasses-du-levant).

Le [tutoriel sur les reliefs rocheux](https://80.lv/articles/building-rocky-ground-with-substance) a servi à varier la taille des dépôts en gardant des intervalles nus. La [décomposition d’un décor de montagne](https://80.lv/articles/building-a-stylized-mountain-cabin-with-modular-assets-and-custom-shaders) a servi aux branches et aux masses des couronnes. Les [couches de roche](https://80.lv/articles/creating-fantasy-story-rich-scene-using-zbrush-ue5) ont guidé les ressauts. Le [lissage des transitions](https://thebookofshaders.com/05/?lan=fr) et les [coordonnées barycentriques](https://www.scratchapixel.com/lessons/3d-basic-rendering/ray-tracing-rendering-a-triangle/barycentric-coordinates.html) ont servi à caler la sente sur les triangles réellement livrés.

### Du banc des fossiles à la carrière

Depuis la bifurcation, remonter la piste des faluns puis rejoindre le [verger](#de-la-spire-aux-vergers-du-levant) par la corniche et le pigeonnier. La piste rouge ramène au filon de Marome. Ce sont des [implantations de la carte 002 V1](../cartes/002-v1/donnees/reperes.csv#L78-L85). Les captures de la promenade datent du 29 décembre. Aucun plan identifié des œuvres ne fixe ces sites.

- Le [banc incliné](passages/faluns_spirale_route.png) porte une spirale de deux tours avec 40 côtes. La [forme à plat](../cartes/002-v1/fabrication/sites.cjs#L448-L467) fournit le motif. Les coordonnées placent le fossile au sud de la piste, la formulation sur le côté du sentier dans le tableau des repères laisse entendre l’inverse. La vue depuis la piste conserve la position dessinée.
- Monter 139 m jusqu’au [refuge de chaume](passages/faluns_refuge.png). Passer le seuil pour distinguer [les flacons, les tresses et la natte](passages/faluns_reserve_refuge.png), puis se retourner vers [le foyer et le banc](passages/faluns_foyer_refuge.png). Le [plan de la butte](../cartes/002-v1/fabrication/sites.cjs#L615-L620) règle la position. La pièce à 21,66 m reste ouverte sur la vallée. Le mobilier, la couverture et le motif tissé sont des créations pour le passage à pied.
- Traverser le [clocher de cuivre au couchant](passages/faluns_soir_bourdon.png) dans l’axe des deux ouvertures. Passer les huit triplets de la [corniche](../cartes/002-v1/fabrication/sites.cjs#L632-L657). Approcher le [dôme du pigeonnier](passages/faluns_pigeonnier.png) par le nord et avancer jusqu’aux [nichoirs autour de l’échelle](passages/faluns_nichoirs.png). Le [cercle de la V1](../cartes/002-v1/fabrication/sites.cjs#L588-L592) donne l’emprise, les ouvertures et les matériaux relèvent du projet. Conserver ces axes libres de végétation et des appuis des charpentes.
- En venant du verger, quitter la piste rouge pour découvrir le [front brut](passages/faluns_soir_pierre_brute.png). Dix masses stratifiées dépassent des quatre rangées de onze blocs du [dessin de carrière](../cartes/002-v1/fabrication/sites.cjs#L593-L601). S’avancer jusqu’au [marteau et aux traces de coupe](passages/faluns_carriere.png). Les gradins et le recul de la paroi préservent la vue basse et l’accès en vol.

Le travail de [distance aux formes](https://thebookofshaders.com/07/?lan=fr) a servi aux raccords des sentes, celui des [angles adoucis](https://catlikecoding.com/unity/tutorials/rounded-cube/) aux pierres taillées. Les tutoriels sur la [maison de bois](https://80.lv/articles/how-to-make-cozy-wooden-3d-house-with-blender) et les [modules d’un clocher](https://80.lv/articles/breakdown-creating-a-3d-scene-of-a-decaying-orthodox-church-in-a-swamp) ont guidé le débord de chaume, les assemblages et le rythme des travées. Voir les [contrôles en marche](essais.md#la-boucle-des-faluns).

### Les terres nues et le lit de l’oued

Les [lectures L007](../cartes/002-v1/donnees/lectures.csv#L8) de l’interlude de *Progressive* (§§31–38 et 109, traduction à contrôler en japonais) décrivent le passage des herbes au terrain aride par le vallon. [L024](../cartes/002-v1/donnees/lectures.csv#L25) concerne la savane du dérivé *Gourmet Seekers*. Le récit de lecteur [Living in Aincrad](../cartes/002-v1/donnees/lectures.csv#L53) complète cette succession. La position des haltes, l’architecture et les détails de l’érosion sont des extrapolations du [plan de conception](../cartes/002-v1/donnees/reperes.csv#L37-L42). Les vues du 29 décembre viennent de la promenade. Aucune image de l’œuvre identifiée ici pour caler la caméra.

- Le chemin du vallon débouche sur les [aiguilles](passages/oued_aiguilles_sable.png). Les [postes de grès de la V1](../cartes/002-v1/fabrication/sites.cjs#L632-L657) donnent treize ensembles de trois pinacles et neuf de trois banquettes plus au sud. La route haute offre un autre retour vers la savane par les [corniches](passages/oued_sentier_corniches.png). Deux dessus ont été ménagés pour la réception en vol.
- Au point commun des deux chemins, la [citerne](passages/oued_citerne.png) est légèrement décalée vers l’ouest. Depuis la [margelle](passages/oued_margelle_citerne.png), remonter au nord par les dix-huit dalles roses du [dessin V1](../cartes/002-v1/fabrication/sites.cjs#L535-L540). Le chemin vers le sud rejoint le [puits](passages/oued_soir_puits.png). S’approcher pour voir la corde du [seau](passages/oued_seau.png), ses attaches et le cylindre du treuil.
- Après les [terrasses sèches](passages/oued_terrasses_seches.png), les [sept piles](passages/oued_soir_ruines_oued.png) laissent distinguer deux brèches. Leur axe reprend celui de [l’ouvrage dessiné](../cartes/002-v1/fabrication/sites.cjs#L572-L586), à 34 m de la piste. Traverser la [deuxième arche centrale](passages/oued_arches_oued.png) puis se retourner vers [le canal](passages/oued_revers_oued.png). Conserver le dégagement du lit et les passages piétons entre les déblais. Les raccords de rive et les distances jusqu’aux éboulis relèvent du projet.

La [construction d’une arche par répétition angulaire](https://blender.stackexchange.com/questions/21698/how-would-i-create-an-arch) a servi au placement des 17 voussoirs de chaque voûte. La [fabrication du puits de Kitty Kate](https://80.lv/articles/game-ready-old-well-asset-made-with-zbrush-substance-3d-painter) a guidé le détail des fixations et du bois. Les [reliefs à plusieurs échelles](https://www.redblobgames.com/maps/terrain-from-noise/) ont servi aux crêtes, à la transition vers les terres nues et aux rides du sable. Voir les [contrôles sur les pistes de l’oued](essais.md#les-pistes-de-loued).

### La fourche et le fond de la faille

Depuis Marome, quitter la place par le sud en laissant la halle à droite. Au premier embranchement, la voie de la mine part à gauche. Poursuivre à droite. La route des relais passe par la pierre ronde avant d’atteindre la fourche. De là, deux voies rejoignent le pont naturel. Au nord-ouest le chemin du couloir passe sur la rive haute. À l’ouest, le chemin des tamaris retrouve le creux aux arbustes puis franchit le pont.

Au départ [Haut du ravin](passages/fourche_depart_ravin.png), quitter la piste près du [cairn sous l’arbre](passages/fourche_cairn.png). Le rideau de fleurs mauves marque le début de la [descente vers le pont](passages/fourche_vers_pont.png). Ces trois vues du 29 décembre à hauteur de marche montrent les repères imaginés pour le jeu. Le fond s’abaisse jusqu’à dix mètres sous la chaussée. Il continue sur 96 m au-delà de l’aplomb de la voûte. La [fiche d’étage](../../etages/002.md) distingue L011 et L019. Le passage au sud est évoqué au conditionnel et la profondeur vient de la traduction chinoise. L’original japonais de cette phrase reste à vérifier. Les 245 points du parcours de fond, le coude qui évite la route, la pierre ronde, les tamaris et leurs couleurs relèvent du projet. Aucune des images consultées ne fixe la vue exacte dans le premier SAO.

Le [plan de la boucle sud](passages/fourche_plan_ravin.png) distingue le fond bleu du chemin clair de la rive. Depuis le [méandre](passages/fourche_mesa.png), repérer les flancs irréguliers des deux parois. Les [tamaris](passages/fourche_tamaris.png) aux branches roses signalent le coude en direction du creux. Les [meules](passages/fourche_meules.png) aident à retrouver la fourche dans la prairie. Au sud des pâtures, les seize joints de la [pierre ronde](passages/fourche_pierre_ronde.png) rayonnent autour d’une dalle centrale. Leurs formes précises et les meules sont des créations pour la promenade. Captures du jeu sur PC le 29 décembre, à hauteur des yeux sauf le plan. Le [guide Sapling de Blender](https://docs.blender.org/manual/id/4.1/addons/add_curve/sapling.html) a servi pour la répartition des branches et la variation des feuilles. Les petits rameaux utilisent les feuilles pliées de l’atelier, sans extension.

Le [profil des deux rives](../../outils/plateau/urbus_fourche.py) suit la méthode du [guide Blender sur le balayage d’un profil](https://docs.blender.org/manual/en/5.2/modeling/geometry_nodes/curve/operations/curve_to_mesh.html). L’ordre des lits de roche reste le même d’une coupe à l’autre. La hauteur s’amenuise à mesure que le sol rejoint la prairie. Le fond et les deux chemins de surface gardent chacun leur parcours de marche.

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

Le [tutoriel sur la construction d’une surface à partir d’une grille](https://blender.stackexchange.com/questions/295630/generate-terrain-from-heightmap-array/332217) a servi au partage des sommets par lignes et colonnes. La [grille du 002](../../outils/plateau/urbus_plan.py) reste unique. Blender livre deux terrains découpés à X local −425 m, soit −1 425 m dans le plateau, avec la même diagonale de contact et les mêmes coordonnées de texture. La [vérification de jointure](../../outils/plateau/couture_002.py) lit les deux exports. La carte reprend leur interpolation. Les [principes de disposition en grille](https://docs.godotengine.org/en/stable/tutorials/ui/gui_containers.html) servent au rangement des quinze étapes dans deux colonnes du cadre existant.

Le principe des [coupes intermédiaires entre boucles dans Blender](https://docs.blender.org/manual/en/4.2/modeling/meshes/editing/edge/bridge_edge_loops.html) a servi aux plaques du [vallon](../../outils/plateau/urbus_vallon.py). Les points de chaque lit sont reliés dans le même ordre. Les ressauts et les teintes changent avec la hauteur. Leurs faces portent le joueur. Les [lectures en arrière-plan](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) sont lancées ensemble avant de récupérer chaque scène dans Godot.

Pour les cloches, le [guide des sources spatiales de Godot](https://docs.godotengine.org/en/stable/tutorials/audio/audio_streams.html) a servi au choix du lecteur 3D et de sa portée. Le générateur inscrit dans le plan les deux points d’émission issus des volumes de bronze. Les deux lecteurs utilisent le son de cloche déjà présent dans le jeu. Le maître conserve le volume choisi par le visiteur. La réponse reste possible à l’arrêt et s’annule à la sortie du quartier.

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

**Reprise du seuil 002.** Dans la [source Blender](../../sources/plateau/Urbus.blend), les lots `Porte`, `Lacets` et `Roches` isolent les travaux du seuil. Les [profils sculptés](../../outils/plateau/urbus_taureau.py) reprennent le principe des anneaux successifs du [tutoriel sur les sections](https://sinestesia.co/blog/tutorials/python-tubes-cilinders/). Les [agrafes et rosaces](../../outils/plateau/urbus_lacets.py) gardent des arêtes à pans courts d’après la [leçon sur le biseau](https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/vertex/bevel_vertices.html). La [falaise](../../outils/plateau/urbus_paroi.py) réunit les assises dans une coupe continue. Les plants reposent sur les triangles supérieurs, avec des rayons d’exclusion inspirés de [l’échantillonnage de Poisson](https://scipython.com/blog/poisson-disc-sampling-in-python/). Le [matériau du grès](../../jeu/plateau/gres_urbus.gdshader) projette les mêmes textures sur trois plans pour conserver la veine sur les retours verticaux. Le jeu prend ses contacts dans les maillages de la porte et de la paroi. Les marches gardent quatre rampes continues.

### Contacts du terrain du 002

Le [guide Godot sur les formes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) recommande de réserver les surfaces concaves au décor statique et de placer une seule forme sans transformation sur chaque corps pour faciliter la première sélection des collisions. Ici, les dimensions de la grille sont irrégulières et le pont couvre un second sol. Chaque triangle de terrain utile conserve ses trois sommets. Le tablier, les roches praticables, les volées et les toits gardent leurs propres appuis.

Après l’export des GLB, [contacts_002.py](../../outils/plateau/contacts_002.py) regroupe les triangles par cellule de 32 m à partir de leurs coordonnées minimales. Un en-tête puis un index donnent les adresses et tailles des blocs compressés séparément dans `jeu/monde/sol_urbus.bin`. La reconstruction est automatique avec `urbus_blender.py`. Le contrôle `--verifier` recalcule les positions depuis chaque GLB et compare les octets décompressés en ordre de lecture Godot. Le [gestionnaire du sol](../../jeu/plateau/sol_urbus.gd) tient compte des 25 m de débord possibles, même sur une couture de cellule. À pied et en vol, il conserve une zone autour de chaque point utile, pieds et regard. La réservation atteint 64 m de chaque côté, réexaminée après 8 m. Le retrait attend 116 m au-delà du bord des cellules. Une demande distante réserve d’abord le trajet du rayon. Le passage souterrain suspend ces corps avec le reste de la surface. Les [essais des secteurs](essais.md#contacts-par-secteur-du-002) distinguent cette économie de la mémoire des modèles visibles.

**Coques de la forêt et des villages.** Depuis la mare, le même fichier porte aussi les contacts des troncs, des bâtiments et des ouvrages fixes. Les volées praticables de la falaise et la galerie qui remplace la surface gardent leur fonctionnement propre. Depuis les faluns, le format `SU04` ajoute directement les fûts répétitifs à six ou sept côtés aux secteurs. Leur transformée et leur nombre de côtés sont conservés dans le plan. Si le fichier manque ou correspond au format précédent, le moteur reprend les GLB et reconstruit ces fûts à partir de deux gabarits. Les grandes faces de plus de 25 m selon X ou Z restent dans une cellule permanente, hors coordonnées du plateau. Les découper aurait modifié les appuis. Les formes visuelles, le champ de vision et les modèles lointains restent inchangés. Voir les [contrôles sur trois arbres à cheval sur deux secteurs](essais.md#les-troncs-sur-la-limite-des-secteurs).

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
