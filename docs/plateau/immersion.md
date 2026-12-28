# Promenades en réalité virtuelle

[Premier plateau](README.md) · [Vérifications du jeu](essais.md) · [Réglages et portées](../atelier/portees-de-rendu.md)

## Choisir une promenade

Après avoir branché le casque au PC et démarré le logiciel OpenXR, utilisez `Options\Rift-CV1.cmd` ou `Options\Quest-1.cmd`. Le départ prévu est la grande place de la Cité du Départ. Pour un premier trajet guidé, essayez **Dernier bois → Clairière**. Ce chemin de 60 m permet de voir le cap, de tourner la tête puis de ranger la boussole avant de se lancer dans une traversée.

1. Appuyez sur **X** à gauche. Sur le stick droit, remontez de quatre lignes jusqu’à **Promenades**, puis appuyez sur **A** à droite. Relâchez le stick entre deux crans.
2. **Gauche et droite** changent de famille. **Haut et bas** font défiler ses huit itinéraires. La première ouverture affiche *Routes*. Passez à gauche sur *Découvertes* et descendez de trois lignes. La famille *Traversées* rassemble les longues liaisons. *Détours* permet notamment de longer l’anse ou de rejoindre un ponton. *Cité* relie le marché, les quais et les corniches. *Paysages* réunit les huit [balades courtes](README.md#huit-promenades-de-moins-de-trois-minutes), dont la traversée des deux mares et la montée vers les aiguilles. Les six familles offrent 48 promenades.
3. **A** ouvre la fiche du parcours. Elle indique le départ, l’arrivée et la longueur. **Gauche ou droite** inverse le sens. **B** revient à la liste sans voyager.
4. Appuyez sur **A** pour rejoindre le départ. Un voile précède le changement de lieu. Le regard est orienté vers le chemin, en conservant la hauteur mesurée et l’inclinaison de la tête.

La marche et les bonds restent libres. **B** hors menu bascule entre téléportation seule et marche au stick gauche. Maintenez la gâchette de la main de visée pour examiner le point de chute. Relâchez sur un anneau vert pour vous y rendre. Le stick droit permet de tourner par crans. **Y** recentre hors du menu. La caméra libre reste réservée à l’écran.

Sur **Portail → Bord du vide**, visez le milieu de chaque palier de pierre en descendant vers le pont de Rēzeru. Plusieurs bonds courts permettent de franchir la volée centrale. La même visée fonctionne sur les dalles du Belvédère, aux Ruines et à la sortie de Dalhari. Si l’anneau disparaît près d’un rebord, décalez la visée vers le centre du passage pour laisser assez de place au corps.

## Lire le cap et faire une pause

La boussole apparaît sous la ligne du regard pendant six secondes au départ. En chemin, **A** la rappelle ou la masque. L’aiguille suit le cap de la tête. Vous pouvez lever les yeux sans emporter le repère avec vous. Le panneau s’efface pendant la visée, le voile et l’ouverture du menu.

| Indication | Lecture |
|---|---|
| Vers Horunka · 13,11 km | Distance restante le long du chemin, mesurée en plan. La flèche indique la suite du tracé. |
| Hors tracé · 15 m | À plus de 10 m du chemin, la valeur indique l’écart latéral. La flèche ambrée aide à retrouver la voie. Vérifiez le sol et les obstacles avant de couper. |
| Tracé · 61 m plus bas | Au voisinage de l’arrivée, le niveau du sol attendu diffère d’au moins un mètre. La flèche disparaît. Il faut regagner la bonne hauteur. |

**Pour faire une pause**, ouvrez le menu avec **X**. La marche au stick et la visée sont suspendues. Le casque continue à suivre vos mouvements physiques. Revenez au jeu avec **B** pour abandonner les changements graphiques en attente, ou **X** pour les appliquer. Le parcours reste actif et la boussole reste rangée. Vous pouvez aussi revenir à la fiche du même trajet, dans le même sens, puis choisir **Reprendre ici** pour rappeler le cap sur place.

**Pour quitter le suivi**, ouvrez **Promenades** et sélectionnez **Arrêter le suivi** sous la huitième ligne. Appuyez sur **A**. Vous restez à votre emplacement. À l’arrivée, le suivi s’arrête aussi de lui-même. Choisir une destination ou retourner directement à la place met également fin au suivi.

### De l’anse à la Tour, puis retour à la Cité

- **Bassin de l’anse**. Ouvrez **X**, remontez de deux lignes sur **Destinations** et confirmez avec **A**. Depuis *Ensemble*, un cran à gauche mène à *Haltes*. **Bassin de l’anse** est en tête. **A** vous y conduit. À la prochaine ouverture, le menu retrouve la dernière région consultée.
- **De la Tour vers Horunka**. Ouvrez **Promenades**, passez sur *Traversées* et choisissez la première ligne **Horunka · Tour**. Appuyez sur **A** puis inversez le sens pour lire *Départ Tour* et *Arrivée Horunka*. Confirmez avec **A**. Après quelques bonds, ouvrez le menu pour faire une pause.
- **Retour rapide**. Dans le menu principal ouvert avec **X**, remontez de trois lignes sur **Cité du Départ** et validez avec **A**. Sous le voile, le jeu rétablit le sol et les obstacles de la grande place. Pour le village, choisissez **Destinations → Ensemble → Place d’Horunka**.

## Régler le rendu dans le casque

Ouvrez **X**. Dans le menu principal, le stick droit change de ligne verticalement et modifie la valeur horizontalement. **Qualité**, **Visibilité**, **Plein détail** et **Échelle** forment un groupe. **A** sur l’une de ces lignes applique les changements. **X** applique et referme. **B** abandonne les changements graphiques en attente.

Pour replacer le regard dans l’axe du marcheur, sélectionnez **Recentrer** et confirmez avec **A**. Cette commande abandonne l’aperçu graphique en attente, comme un départ en promenade ou un changement de destination. Les réglages de déplacement et du diagnostic restent ceux que vous avez choisis. Pour conserver aussi un changement graphique, confirmez-le au préalable avec **A** sur une ligne de rendu.

La ligne **Diagnostic** affiche la cadence, le temps de rendu et les deux distances. Au retour du menu, les valeurs suivent les mesures du jeu. Les noms de lieux et les conseils s’affichent temporairement à leur place.

La mention **ajusté** indique que le rendu diffère du préréglage de base. Le Rift CV1 et le Quest 1 démarrent avec des distances adaptées de 450 m et 420 m. Sur la seule ligne **Qualité**, **Y** rappelle les valeurs du préréglage affiché dans l’aperçu. Vérifiez les deux distances avant de valider. Le premier cran manuel de plein détail vaut 50 m. Il peut déjà alourdir le rendu de toute la vue.

Pour retrouver le rendu initial du casque, ouvrez **Réglages → Réalité virtuelle** sur le PC, choisissez le casque puis **Lancer avec le rendu VR par défaut**. Les commandes sont conservées. Voir le [détail des deux distances](../atelier/portees-de-rendu.md#dans-le-casque).

## Repères techniques

Le [menu en casque](../../jeu/immersion.gd) et le jeu sur écran lisent les mêmes promenades du [guide du plateau](../../jeu/plateau/guide.gd). Les 82 destinations viennent du [tableau des lieux](../../jeu/marche.gd). Les catégories, longueurs mesurées sur le réseau du jeu et raccourcis sont des choix de visite du projet.

L’aperçu possède son propre guide et ne change ni la progression, ni la position. Le parcours choisi prend effet sous le même voile que les destinations. La progression suit la projection du pied sur le tracé. À moins de 2,5 m de l’extrémité, avec moins de 3,6 m de tracé restant, le guide commun vérifie aussi le niveau du sol avant d’annoncer la fin. La flèche donne une direction locale. Elle ne calcule aucun détour entre les arbres et les murs.

Lors des essais, la capsule placée aux Ruines pour le départ de deux itinéraires chevauchait le socle d’environ 4 cm avant le premier pas. Après la préparation des appuis, `Marche.placer` sonde les 21,9 cm au-dessus du sol sur la seule couche des marches et assises. Si la face est assez horizontale, le pied démarre sur cette face avec les mêmes 4,1 cm de garde qu’ailleurs. Ce contrôle concerne aussi les voyages sur écran. Il laisse les hauteurs explicites du Jardin des Sources et les niveaux sous les ponts à la charge du choix de sol existant.

La [visée en casque](../../jeu/immersion.gd) retient le premier contact de l’arc. En plus du sol ordinaire, elle admet un appui de la couche des marches si celui-ci appartient aux ouvrages ou à Dalhari et si sa cote s’écarte de moins de 4 mm de la surface calculée pour ce passage. Les trois références sont [l’escalier de Rēzeru](../../jeu/plateau/ouvrages.gd), [les assises du Belvédère](../../jeu/plateau/plateau.gd) et [les deux paliers de Dalhari](../../jeu/plateau/dalhari.gd). La composante verticale de la normale doit dépasser 0,84. La portée de la main reste réglable. Le jeu vérifie le dégagement de la capsule, la profondeur de l’eau et le bord du plateau à la visée puis à nouveau au relâchement.

### Références techniques consultées

- Les tutoriels Godot sur [le déplacement à l’échelle de la pièce](https://docs.godotengine.org/en/stable/tutorials/xr/xr_room_scale.html) et [les actions XR](https://docs.godotengine.org/en/stable/tutorials/xr/xr_action_map.html) ont guidé le recentrage de l’origine et la réutilisation des commandes de chaque main. La fiche [Label3D](https://docs.godotengine.org/en/stable/classes/class_label3d.html) sert au positionnement des titres et à leur ordre de dessin sous le voile.
- Le [tutoriel sur les rayons physiques](https://docs.godotengine.org/en/stable/tutorials/physics/ray-casting.html) et la [requête 3D](https://docs.godotengine.org/en/stable/classes/class_physicsrayqueryparameters3d.html) ont servi à limiter la sonde de départ en hauteur et par couche. Les références [XRServer](https://docs.godotengine.org/en/stable/classes/class_xrserver.html#class-xrserver-method-add-tracker) et [XRPositionalTracker](https://docs.godotengine.org/en/stable/classes/class_xrpositionaltracker.html) ont servi à déclarer deux manettes virtuelles et à injecter les poses et les boutons dans le banc de contrôle.
- Pour la téléportation sur les marches, le même tutoriel et les [requêtes de l’espace physique](https://docs.godotengine.org/en/stable/classes/class_physicsdirectspacestate3d.html) ont servi à distinguer le premier corps touché par l’arc du volume nécessaire pour que le marcheur se tienne debout.

## Refaire les contrôles

Le [scénario de visite](../../outils/horunka/test_promenades_vr.gd) emploie des préférences provisoires. Depuis une copie du dépôt avec les [ressources importées](fabrication.md), placer dans `$godot` le chemin de Godot 4.8 console, puis lancer les essais séparément. La première boucle s’exécute sans fenêtre. La seconde produit des images, à exécuter sur un bureau d’essai. Les fichiers personnels restent hors du dépôt.

```powershell
$visite = (Resolve-Path -LiteralPath 'outils\horunka\test_promenades_vr.gd').Path
foreach ($profil in 'cv1', 'quest') {
    & $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 `
        --script $visite -- "--profil=$profil" --departs --traversees --integrale --marches
    if ($LASTEXITCODE -ne 0) { throw "Échec de la visite $profil" }
}
foreach ($profil in 'cv1', 'quest') {
    $taille = if ($profil -eq 'cv1') { '1600x864' } else { '1568x864' }
    & $godot --path jeu --xr-mode default --rendering-method mobile --windowed `
        --resolution $taille --audio-driver Dummy --max-fps 30 `
        --script $visite -- "--profil=$profil" --stereo
    if ($LASTEXITCODE -ne 0) { throw "Échec de la stéréo $profil" }
}
```

Le contrôle sans fenêtre anime les deux manettes. `--departs` ajoute tous les départs dans les deux sens et les positions de la carte. `--traversees` ajoute la rive du port, les îlots et le trajet inverse du portail. `--detours` parcourt la quatrième famille par bonds dans les deux sens et répète au stick le trajet de l’amphithéâtre. Les itinéraires et le nombre de cas sont lus dans le catalogue actif. En mode `--stereo`, le moteur utilise son interface mobile pour rendre les deux yeux. Le script annonce le dossier de captures sous `user://controle/`. Un résultat nul du processus signale la réussite. Le code 1 signale un écart et le code 2 une interface stéréo indisponible.

`--rues` parcourt la famille *Cité* par bonds dans les deux sens et reprend au stick le trajet *District est 6 → Rive opposée* et son retour.

`--paysages` parcourt les huit chemins courts dans les deux sens à la gâchette puis au stick. Sur les ponts des Hauts, des Châtaigniers et du marais, les bonds doivent atteindre les bons tabliers. `--integrale` ajoute les deux sens de toute la liste à la gâchette et comprend les reprises au stick de `--detours`, `--rues` et `--paysages`. Le test stéréo ajoute le carnet des Paysages, les départs du marais et de la grève, et un demi-tour au sommet de l’éperon.

`--marches` ajoute une visée verticale puis un bond à la gâchette sur les quatre assises reconnues. Le trajet entre le Portail et le Bord du vide est repris dans les deux sens. La vérification inclut le garde-corps du pont et des volumes temporaires qui reproduisent un banc, un palier à une cote erronée, un obstacle latéral et un toit bas.

### Premier passage du 28 décembre 2026

Copie de travail Windows, Godot 4.8, profils CV1 et Quest 1, GTX 1070. La vérification initiale porte sur les trois premières familles, soit 24 tracés et 48 départs. La stéréo porte sur cette version du catalogue, avant le dernier aménagement des parcs.

| Vérification | Résultat observé |
|---|---|
| Deux manettes virtuelles sans affichage | 412 contrôles réussis par profil. Départs libres et en appui après stabilisation, 77 destinations accessibles. |
| Stéréo simulée | 67 contrôles réussis par profil. Menus, sens, reprise, voile, cap, halte, pause, arrêt et retour vus sur les deux yeux. |
| Marche continue au stick | *Dernier bois → Clairière* sur un tracé de 60,44 m et *Bord du vide → Portail* sur 141,17 m. Pas de collision parasite et écart latéral de 25 cm au plus. |
| Téléportation jusqu’à l’arrivée | *Tolbana → Ferme* en 62 bonds sur le pont suspendu, *Pâturages → Petit port* en 175, *Pavillon → Trois îlots* en 100 avec visée à gauche. Progression croissante sur les trois parcours. |
| Détour, rive et hauteur | Déviation de 15,28 m depuis la Place puis retour au tracé. Refus du fond immergé près du Petit port. À la verticale du Jardin des Sources, une extrémité fictive de contrôle au sol reste indiquée 61 m plus bas. |
| Halte et pause | Sélection au stick du *Bassin de l’anse*. Depuis la Tour, pause après 11,32 m pendant 65 pas de physique avec stick et gâchette maintenus. Aucun bond pendant la pause. Reprise jusqu’à 15,08 m puis retour à la place avec les appuis du village. |

La régression comprend aussi les contrôles historiques du village et du vol sur écran, les deux réglages de portée, les départs et escales de la carte, le raccord sud et les [contrôles stéréo de base](../horunka/essais.md#reproduire-les-essais). Les tests fonctionnels ont tourné à priorité basse avec des travaux concurrents. Aucun débit d’images ni confort de port n’en est déduit.

Les manettes simulées rejoignent la zone d’arrivée des cinq itinéraires indiqués dans le tableau.

### Ajout des Détours et contrôle des obstacles

La quatrième famille porte le total à **32 promenades**. Les essais de cette section précèdent la dernière intégration du bâti. La direction du projet refait les contrôles sur le dépôt assemblé. La série de 67 contrôles stéréo ci-dessus reste celle du premier passage.

Sur *Fontaine → Amphithéâtre*, un obstacle bas peut bloquer le marcheur entre deux points de chute possibles. La marche au stick a reproduit la collision du premier semis V15 sur une des pierres près de **(2 993,47 m, −3 317,96 m)** dans le plan local. La projection des positions du pied sur le tracé donne les repères approximatifs suivants. Les deux abscisses sont mesurées depuis Fontaine sur un trajet de 101,53 m.

| Profil Quest simulé, sans rendu | Depuis Fontaine | Depuis l’Amphithéâtre |
|---|---:|---:|
| Position du pied au premier choc, en plan | (2 994,09 m, −3 317,64 m) | (2 992,82 m, −3 318,23 m) |
| Abscisse du pied depuis Fontaine | 48,04 m | 49,44 m |
| Après correction, progression au moment de l’arrivée, depuis chaque départ | 99,16 m | 99,13 m |
| Après correction, écart latéral maximal | 0,309 m | 0,305 m |
| Après correction, contacts parasites | 0 | 0 |

La comparaison ne change que `flore.bin` et son index `flore.json`. L’empreinte SHA-256 du binaire commence par `3f34b24d9e` avant le déplacement des pierres et par `c71c29b6326af` après. Le contrôle au stick complète maintenant les bonds sur ce parcours.

Avec le semis corrigé et les options `--departs --traversees --detours`, les profils CV1 et Quest simulés ont chacun réussi les **619 contrôles sans rendu**, dont les 64 départs et les 77 destinations. Pour chaque profil, les huit Détours parcourus par bonds dans les deux sens totalisent 1 675 bonds avec une progression croissante. L’aller-retour de l’amphithéâtre en compte 27 par sens et celui de l’anse 56 par sens.

### Marches de Rēzeru et retour du menu · 28 décembre 2026

Sur la version témoin, **Recentrer** appliquait l’aperçu Max et le diagnostic gardait une ancienne mesure après fermeture du menu. Les quatre visées sur les marches touchaient la pierre à la cote attendue, mais le jeu refusait le bond. Sur les 141,17 m entre le Portail et le Bord du vide, la progression s’arrêtait à 61,80 m à l’aller et 47,80 m au retour. Ces défauts reproduits sans affichage ont donné un écart sur 141 dans les options et 14 sur 114 avec `--profil=cv1 --marches`.

Après correction, les deux profils simulés réussissent chacun les **108 contrôles** de `--marches`. Les deux interruptions forcées de parcours, qui ajoutaient six contrôles au témoin, ont disparu. Le jeu autorise les quatre appuis, refuse les obstacles et rejoint la zone d’arrivée en 38 bonds par sens, à 2,31 m puis 1,53 m du dernier point. Le [test des portées](../../outils/horunka/test_portees.gd) avec `--balayage --brins` réussit ses 298 contrôles, dont les options. Pour le recentrage, le test vérifie l’annulation de l’aperçu Max sans activer de rendu graphique. Le contrôle court sur écran réussit ses 161 vérifications.

Le premier tour des destinations a aussi révélé un obstacle de végétation à *Chute du ravin* qui décalait le pied d’environ 8 cm. Avancer le point de départ et sa cible de 40 cm dans l’axe du regard a conservé l’orientation. Une sonde ponctuelle a vérifié le dégagement de la capsule jusqu’à 30 cm autour du nouveau point dans 48 directions, par pas de 2,5 cm.

Après ce déplacement, la première boucle ci-dessus a donné **871 contrôles réussis par profil**, dont les 80 départs des 40 promenades et les 82 destinations. Pour chaque profil, les 37 traversées par téléportation totalisent 10 224 bonds et les six marches au stick ne signalent aucun contact parasite. Ces chiffres portent sur la copie d’essai antérieure à la reprise des ouvrages, du parvis et des Rocailles.

**À vérifier sur casque réel.** Contrôler la lisibilité en tournant la tête, le passage du voile, le confort du cap après une rotation, la reprise après perte de suivi et le retour à Horunka avec les deux mains de visée. Les vérifications des autres parcours se limitent aux parties effectivement parcourues et aux contrôles de départ.


### Reprise par la direction après les travaux de voirie · 28 décembre 2026

La version de développement inclut maintenant le nouveau perron des jetées, les Rocailles, la traverse de la porte nord-est, le soubassement de Rēzeru et les changements de point de départ. Le contrôle par manettes simulées, avec les options `--departs --traversees --integrale --marches`, repasse **871 vérifications sur 871** pour chacun des deux profils. Cette édition du parcours précède l’ajout des plantes au départ des jetées.

La stéréo simulée sous Vulkan Mobile, 1 568 × 864 pour le Quest et 1 600 × 864 pour le CV1, repasse **76 contrôles par profil**. Elle écrit 13 paires d’images par séance. La revue des deux yeux couvre notamment les réglages, l’ordre départ-arrivée, le bassin de l’anse et le signal de sortie du chemin. Les vues de la place et du chemin montrent la reprise et le retour. Le voile de transition est opaque. Ces essais se font à 30 images/s au maximum avec le pilote audio muet. Ils ne mesurent ni la fréquence de présentation du casque ni la perception du relief par le joueur.

### Dernière vérification simulée avant la priorité donnée au PC

Une série de développement avec le catalogue des 48 promenades dans les deux sens a produit **19 paires d’images** et **117 vérifications réussies par profil**. Parmi les nouvelles vues figurent l’onglet Paysages, les épis, le regard vers la plaine, l’éperon, les deux mares et la grève orientale. L’essai couvre aussi l’arrêt du guide et l’écart à une bifurcation. Il précède les derniers ajustements du décor et la correction des contacts sur les dix boulevards. Le dénombrement des 96 sens de départ ne mesure pas autant de marches complètes en VR.

La décision du 28 décembre 2026 donne la priorité à l’essai sur écran. Les deux lanceurs PC VR sont inclus et leurs arguments ont été vérifiés. L’appréciation de la stéréo, du suivi et du confort sur matériel réel reste ouverte après la validation du PC. La correction de l’échelle de la fenêtre en 0.3.1 concerne le mode écran.

### Accueil dans la Cité

Avec le départ sur la grande place, le contrôle du village et du retour des secteurs réussit 96 vérifications. Le scénario de menu et de promenade du profil CV1 simulé en réussit 79. Le retour rapide vise la Cité et la destination d’Horunka reste disponible. La mini-carte **Tab** et son raccourci **X** sont réservés au mode écran. Dans le casque, **X** continue d’ouvrir le menu de locomotion et de réglages.
