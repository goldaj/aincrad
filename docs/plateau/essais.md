# Vérifications de la promenade

## Friben et le lac annulaire · 1er janvier 2027

Sur la cible `2752879aa`, la branche `decors/008-friben` apporte dix ensembles de volumes, le disque et les [passages du 008](passages.md#le-lac-annulaire-et-les-quartiers-de-friben--008). Le dernier changement du banc est `c979591c7`. Les 22 essais retenus sur PC comptent **1 184 contrôles sans écart**. Le total inclut les reprises ciblées et les essais des voisins. Il exclut les premiers essais en échec et les séries de mise au point.

| Vérification dans Godot 4.8 | Contrôles | Résultat observé |
|---|---:|---|
| Onze voies de Friben | 51 | 22 tronçons à pied et 94 962,47 m en cumulant les deux sens. Aucun choc, aucune perte d’appui et aucun repositionnement. Le rejeu de la voie 10 après pose du camp est exclu de la distance. |
| Tour des Nacres | 154 | Vingt niveaux et quarante traversées sur 5 607,08 m, sans incident de marche. Retour au parvis. |
| Liaisons du 006 au 007 et du 007 au 008 | 26 | Un aller-retour par le dernier palier de chaque tour. |
| Cartes, halte et vol | 364 | Trente destinations du 008, trois du 007 et trois du 006. Les deux chevrons sont actionnés et les onglets visibles sont contrôlés avant le choix de la destination. |
| Captures de jour et du soir du 004 au 008 | 369 | Vues principales et latérales, reprise de huit regards, carte et mini-carte sur sept stations du 008. |
| Accès aux tours des 006 et 007 | 16 | Voies 6 et 3, 5 062,72 m en quatre tronçons, sans incident de marche. |
| Démarrage du 001 | 204 | Cité, Horunka, marche, course et plans sur écran. |

**Vol.** Sur cinq sites couverts, un même X/Z correspond à deux surfaces. La descente sous l’abri est vérifiée séparément de la pose sur la terrasse, le sommet de la porte, la branche, le tablier ou la galerie. La verticale de la taverne passe à 29 cm du socle du portail. Le rayon atteint la terrasse à 57 m, mais le jeu doit refuser la capsule de 31 cm et conserver le vol. Une translation de 80 cm vers l’ouest permet de se poser. La géométrie du joueur et les tolérances restent inchangées.

**Rendu.** Les premières vues de la prairie et de Suruva montraient des feuilles détachées au-dessus des arbres. La matière des feuilles fixes relisait le relief du 001. La correction `3fbee3b1a` laisse les placements locaux aux matériaux des 004 à 008 et conserve le vent des feuilles animées. Le contrôle visuel porte notamment sur les cyprès de la porte royale, le beffroi et la place de Suruva sous deux lumières, la source du désert, les abords du casino, le relais des pilotes, la place moussue et les bains de Shiyaya. La relecture des vues du premier essai a aussi fait orienter la caméra vers la porte de la fourche et les jardins des serres.

**Limites.** La lecture à l’échelle de la rue souffre de l’agrandissement du fond dessiné. Les anciens seuils de l’ouest restent volontairement très bas. Les abords de la place des Trois Chênes restent clairsemés. Les contrôles par secteurs et les images témoins ne valent ni examen artistique de chaque détour, ni avis du propriétaire, ni mesure sur casque ou en qualité Max. Le passage au 009 reste fermé.

Hors décompte, les huit suites Python ont passé 38 tests. Les vérifications supplémentaires de l’entête des intérieurs, des volées et des projections du 001 et de Galey passent respectivement 6 187, 10 et 1 169 contrôles. Les [commandes du banc](../../outils/README.md#essais-windows-en-arrière-plan) décrivent la reprise. Les journaux, réglages d’essai et captures restent hors du dépôt.

## Assemblage du 001, du 004 et du 005 avec le 007 · 1er janvier 2027

Sur la cible `3a0d59802`, la copie d’intégration reçoit les douves `778d9ae56`, la butte et les calfats `19543f76c`, les bains et la citerne `d90005fb9`. Les ajouts concurrents de cette fiche ont été conservés. Le nouvel import Godot 4.8 termine sans diagnostic. Les 271 descripteurs réécrits ne diffèrent que par les fins de ligne.

| Épreuve sur la copie assemblée | Contrôles réussis |
|---|---:|
| Onze départs autour du chantier, de la butte et du défilé du 004, carte et vol | 143 |
| Treize départs du 005, des herses à la citerne, carte et halte | 143 |
| Témoins du plan de Stachion et de la liaison de Lexio | 42 + 13 |
| Cinq voies du 004 dans les deux sens | 122 |
| Bains et citerne du 005 dans les deux sens | 15 + 15 |
| Deux séries sur bureau isolé, six repères du 004 et huit du 005, avec contrechamps | 111 + 144 |

Les **748 contrôles de jeu** passent. Les relevés des 26 tronçons aller et retour totalisent 4 891,37 m sans choc, perte d’appui ou repositionnement. Les vues relues montrent la grève sous le pavillon, les chutes étagées, le quai des calfats, la place de Shiyaya, les claustras des bains et les retombées d’eau de la citerne. Le module du 001 restitue 60 stations. Les dix témoins Python sur les assises, les charpentes navales et les profils de chute passent aussi. Les essais PC sont distincts de la validation des performances, du casque et de l’avis du joueur.

## Lexio et les liaisons du 007 · 1er janvier 2027

Le lot `33142e614` prolonge le 006 de `046e8e9f1`. Les 14 essais retenus sur PC totalisent **1 128 contrôles sans écart**. Le banc reprend aussi les cartes de Karluin et de Stachion, le trajet du 006 à son parvis, ses dix niveaux et la restitution du plateau voisin. Les 36 destinations du 007, les menus, les atterrissages, la halte, la porte du vent et les vingt niveaux des aiguilles sont éprouvés avec les ressources importées dans Godot 4.8.

Le premier banc attendait le sol sous deux couvertures et une distance de moins de 36 m entre le parvis et le centre de toute tour. À Pramio et dans l’ouest, le rayon rencontre en réalité les couvertures inclinées. L’essai vérifie leur refus et l’atterrissage dégagé dans le même vol. La voie 3 rejoint le centre du fût à plus de 53 m du parvis. Le [contrôle de l’axe](../../jeu/rendu/visite_plateaux.gd) exige le centre du plan, le passage par le seuil et son recul dans l’axe de la porte. Les deux approches du 006 et du 007 ont été rejouées. Sur les **17 voies de Lexio**, 34 traversées totalisent **80 517,57 m**, sans choc, perte d’appui ou repositionnement.

La lecture des vues de jour montre l’axe d’arrivée et le contrechamp de l’escalier, les verrières de Tripla, les terrasses de Volupta, la roue et les engrenages de Pramio, les passerelles de Harin et les passages du fût. Garder à la reprise la variété des abords du pont, le mobilier de l’écurie, la plage et les deux grands dégagements au débouché des voies. Les rives, les crêtes et les vues du haut de la tour restent à reprendre sous d’autres lumières. Cette intégration technique ne clôt pas la direction artistique et ne vaut ni mesure en casque ni livraison Windows.

## Légendes et demi-paliers du 001 · 1er janvier 2027

Sur l’écran d’atelier de 1 440 × 810, les 50 destinations de la maison E00016 réservaient chacune 10,16 unités de hauteur au bouton. Le texte en demandait davantage. Au milieu des volées, le seuil historique de 2,775 m laissait aussi voir deux niveaux ensemble. La revue des images a précédé la correction.

Au-delà de 20 entrées, la légende propose deux colonnes de neuf repères par page. Les flèches permettent de tourner les pages dans les deux sens. La numérotation des repères ne change pas. Le libellé complet reste accessible au survol. Au demi-palier, le plan prend le même étage que l’indication de hauteur. Les marches qui y conduisent restent visibles.

[Essai de disposition](../../outils/plateau/verifier_entete_interieurs_001.gd) avec Godot 4.8 sans écran, polices et boutons du jeu. Treize effectifs de 1 à 73 couvrent les deux bascules de présentation, la dernière page incomplète et le cas de 50 entrées. Le contrôle vérifie les surfaces, la pagination en boucle, la sélection, la place des libellés, les hauteurs et les cinq paliers. 6 187 contrôles passent sans écart, en comptant les témoins préexistants d’entête. Cette épreuve de disposition précède la nouvelle recette des maisons.

## Intégration de six plateaux · 1er janvier 2027

L’essai commun assemble `77846edb8` pour le 001, `8c0a55d07` pour le 004, `112eaecd9` pour le 005 et `1686755dc` pour le 006. Travail sur PC, avec les sources importées par Godot 4.8. L’essai des quatre lots a révélé une erreur absente de la seule montée du 006. Dans le plan historique du 001, la marche rejoint un point ajouté après les cotes. La généralisation prenait la dernière altitude du couloir à 0 m. Le visiteur arrivait à 4,623 m. Le palier lit désormais la hauteur réelle de la dernière volée à 4,6 m. Les tours suivantes gardent leurs propres hauteurs.

| Épreuve | Contrôles réussis |
|---|---:|
| Seuils du Palais, douves, intérieur et accès | 76 + 111 |
| Album de la tour du 001 sur le bureau isolé, cinq escaliers et grande salle | 54 |
| Rovia, puis vol et carte | 456 + 1 025 |
| Karluin, cristal et carte, puis lointain | 204 + 56 + 583 |
| Carte et vol de Stachion, puis album de la tour des dunes | 359 + 94 |
| Galey, voies 12 et 11 dans les deux sens | 9 |
| Montée et descente continues des quatre tours, liaisons et retour | 640 |
| Raccords, appuis et réouverture des intérieurs du 001 | 45 |

**Bilan de cette combinaison, 3 712 contrôles sans écart.** La marche continue des quatre premières tours parcourt 149 634,48 m. Ses 166 tronçons comprennent deux traversées de chaque niveau des quatre tours et les six marches entre les tours. Aucun choc, reprise ou pas sans appui enregistré. Rejouer avec `--controle --ascension --continu` puis `--controle --ascension --raccords`. La recette spécifique des niveaux du 005 et du 006 reste distincte.

Le [témoin des tracés](../../outils/plateau/controle_traces.gd) se lance sans écran avec `--path jeu --script <chemin absolu du témoin>`. Les 1 169 points conservent leur projection. Le chemin ouest du 001 n’a que deux coordonnées et aucune substitution. Le sentier de Galey conserve son altitude pour la marche, le plan prend X et Z. Le 12 parcourt 635,16 m puis 635,07 m sans choc, reprise ni perte d’appui. Écart de hauteur maximal de 3,09 cm à l’aller, 3,51 cm au retour. Les vues des escaliers 1, 7 et 19 conservent le dégagement des marches, la vue vers le palier et l’ouverture haute. Sur le 006, une vue de retour au niveau intérieur 9 cadre surtout le mur courbe. Elle ne suffit pas à juger la salle.

Les huit groupes Python des gabarits, profils, trajets, nappes, échelle et raccords de l’atlas, actions et créneaux de publication totalisent 37 tests sans écart. Ni la VR physique, ni les grandes portées sur le poste de référence, ni un export Windows de cette combinaison ne sont validés ici.

## Du pavillon à la lande · 006 en atelier

Un même trajet sur le plan ne donne pas toujours une position de départ praticable. Sur le 006 on trouve, à la même adresse en plan, le lit de la rivière, le pont et les étages. Au pavillon, la carte place l'axe du passage au centre du vantail. Le départ de marche reprend donc la pose réellement accessible et les départs sur tablier tiennent compte de la cote du modèle. La grande voie 0 passe sur 4 818,67 m à l’aller, sans choc et sans perte d’appui. La voie 2 a donné 3 586,44 m puis 3 586,39 m. Les passages sous les balcons, le toit à +16,48 m et le retour depuis le ciel ont été contrôlés séparément. La première série a décelé trois départs sous le quai, une confusion entre salon et terrasse et un départ sur le vantail. Les reprises passent sur les deux premières villes et leurs raccords.

Les 28 rues du damier parcourues après la pose des 333 aménagements passent les 87 contrôles aller-retour du banc. Les 18 contrôles de marche des étals, de la teinturerie, des fours, du kiosque et du grenier et les 18 contrôles de voirie d'Aralo passent également. Les 70 contrôles en rendu isolé aux départs 702, 704, 710 et 712 passent. La relecture des vues 710 et 704 confirme le retour de la lumière sur le quai occidental et le dégagement devant l'auberge. La surface encore dégagée de la place de Suribus appelle une composition propre. Les chiffres précèdent la reprise du relief au droit des galeries. Ils ne valident pas encore les nouvelles découpes.

### Réemployer les contrôles de marche en trois dimensions

Un [carnet de travail](../../outils/plateau/carnet_trajets.py) reprend les points XYZ des vérifications géométriques. Le [banc des plateaux](../../jeu/rendu/visite_plateaux.gd) le lit sur demande en contrôle. Chaque chemin repart au-dessus du bon sol et revient sur ses pas. Une différence de cote de 19 cm ou plus, une collision ou un rattrapage font échouer le contrôle. Depuis la racine, créer le carnet à côté des mesures locales avec Python.

~~~powershell
python -B outils/plateau/carnet_trajets.py $carnet --galey --galeries 1 3 5 16 17
~~~

Ajouter `--stachion --trajets --carnet=...` aux arguments de l'essai avec le chemin du carnet. La sélection `--voies=galey_pont,galey_porte` isole deux parcours. Le document ne sert qu'à l'atelier. Pour une nouvelle série, réutiliser les fonctions `ajouter` et `consigner` avec les mêmes trajectoires que pour les contacts et les appuis du modèle.

### De la galerie nord à l’évent de Galey

Sur la copie de raccord des plateaux, lancer les essais de [contrôle isolé](../../outils/README.md#essais-windows-en-arrière-plan) avec `--stachion`. Les décomptes correspondent à des séries distinctes. Les mêmes approches peuvent être rejouées par plusieurs séries.

| Passage ou situation | Vérification du 1er janvier 2027 |
|---|---|
| Départs | 146 contrôles sur les 37 destinations. En marchant, trajectoires aller-retour sur Goskai (21), ses onze rues d’approche (37) et les jardins (13). |
| Cinq souterrains | 19 contrôles de marche sur 8 475,96 m dans chaque sens, sans choc et avec les cotes du plancher. La couche d’atelier contient les hauteurs pour surveiller les écarts sous la roche. |
| Tour du désert | `--tour` donne 82 contrôles sur dix niveaux et 580 marches dans les deux sens. Chanfreins aux paliers 1, 4, 6 et 7. Le centre du niveau chargé est désormais local. Aux coordonnées du plateau, l’erreur de contact créait un ressaut atteignant 16,58 cm. L’ancien centre reste disponible pour la carte. |
| Cristal du 005 | `--karluin --cristal --carte` donne 56 contrôles, dont l’aller par E et le retour par B. Se présenter de dos conserve la porte fermée. Les commandes de la galerie d’Urbus ont été séparées de celles du cristal. Le test `outils/tests/test_actions_passages.py` surveille ce partage. |
| Rives et galeries | 46 contrôles des pilotis, 9 de la levée et de la liaison 15. Là où le platelage rentre dans le talus, le contrôle suit le plus haut du sol et du tablier. Talpha et la grève donnent 19 contrôles. Les séries de vues de ce lot, des souterrains et du bord de l’eau passent 98, 196 et 52 vérifications. |
| Grès et quartiers | 82 contrôles au relais, 46 au damier, 30 sur les détours et 154 sur les vues de reprise. Sur le trajet 6, le marcheur atteint le seuil utilisable à moins de 30 cm de l’axe et vérifie l’action disponible avant de repartir. Rejoindre à pied le centre géométrique de la tour depuis le dehors traverserait sa façade. |
| Vol | Deux cibles de la première série complète aboutissaient sous une toiture. Les reprises 715 et 732 vérifient le contact depuis le haut puis la marche sous abri. Les 41 contrôles de la série ciblée passent. |

L’évaluation sur écran ne mesure ni les performances du casque, ni son confort. Les vues des créations sans planche utilisable font l’objet d’une revue d’atelier. L’avis du propriétaire reste distinct.

Les 7 contrôles de la boucle de la faille passent dans les deux sens après déplacement des deux traversées des fourrés. La hauteur du couloir d’essai comprend les obstacles dès 4,5 cm du sol. À Galey, 37 contrôles couvrent les onze parcours de la cour et 84 les cinq départs 714 à 718, leurs retours et leurs plans. Sur les vues GPU, la frondaison découpe le ciel depuis l’entrée, les racines plongent dans l’eau à hauteur d’œil et le revers de la couronne montre la grille. La sortie du tablier sur le sable à l’opposé des tours reste très franche.

### Un même relief de la carte au jeu

`outils/plateau/relief_atlas.py` écrit les secteurs, relie les normales, découpe les nappes et assemble les profils des cartes à partir du 007. Sur le 006, seule la partie commune remplace l’ancien écrivain. `python -B outils/plateau/stachion_plan.py --verifier` confirme l’identité binaire du relief et de l’eau avec l’ancien calcul. Pour garder la coupe des lieux, définir les corrections de cote et les seuils de subdivision dans la classe du plateau. Les axes documentaires restent disponibles dans `voies`. Si le chemin réellement praticable contourne un bâtiment, on fournit sa polyligne dans `lacets`. La carte et l’essai de marche emploient alors les mêmes points, avec la hauteur quand il y a plusieurs planchers.

`python -B outils/tests/test_relief_atlas.py --atlas` charge les 94 cartes du 007 au 100, vérifie les raccords et sonde le relief provisoire aux 1 514 repères. Les 709 axes et 34 857 implantations sont lisibles. Ces nombres mesurent les données disponibles. La fabrication de chaque paysage, les passages et la revue visuelle restent à faire étage par étage.

## Grande salle de la tour du 001 · 1er janvier 2027

**But.** Avant cette reprise, cinq cadres désignaient le verre, le sol, l’allée sombre et l’estrade. Les quatre plans supplémentaires de l’épisode 2 demandaient deux vrais seuils, une vue plongeante sur la pierre colorée et une marche latérale que le sol plein de l’estrade ne permettait pas. Les [neuf repères de caméra](passages.md#retrouver-la-salle-dans-le-dernier-niveau-du-001) se rejoignent dans le même décor. Les références et les prises de vue de travail restent hors du dépôt public.

**Essai et mesure.** Blender 4.5.17, un fil. L’export isolé de `tour20` produit le même GLB octet pour octet et les mêmes données de niveau que la reconstruction complète. Il écarte dix-huit autres secteurs et la bibliothèque lors d’un ajustement de sculpture. La [commande de contrôle](passages.md#portes-entrelacs-et-chapelle-basse--1er-janvier-2027) relit les 24 banques des passages et de la montée. Les vingt de l’ascension réunissent 124 maillages et 783 020 triangles. Sur cette série, les triangles superposés à géométrie identique passent de 2 480 à zéro, aucun triangle d’aire nulle. Dans le plan exporté, seules les lumières du niveau 20 ont changé. Les balustres et le dessin des chiffres romains des autres paliers changent dans les maillages du 001.

| Épreuve | Résultat dans la copie du chantier |
|---|---|
| Débattement à 33 positions par panneau | 3,075 m libres au seuil bas et 1,980 m au seuil haut. Joints fermés respectifs de 28 et 44 mm. Les battants ne se touchent pas. |
| Appui de la pierre et des contacts | Vingt pieds relus dans les deux maillages. Le fût étroit à l’ouest est aussi sondé à son emplacement réel. La bande de parement gravé appartient aux sculptures. |
| Axes, pieds et carte | 51 stations d’atelier, 45 plans distincts et 21 repères V2 sur l’ensemble du plateau. Les neuf vues de ce niveau passent dans le jeu sur PC sans écart de pied. L’erreur de centrage de la visée reste inférieure à 0,001 pixel. |
| Branches et pieds des colonnes | Les 34 218 sondages hors axe des niveaux 2 à 20, dont 912 au niveau 20, trouvent un appui accessible. |
| Marche physique en Équilibré sous Godot 4.8 | 18 points sur l’axe, 30 par aile, 24 dans la chapelle basse et 8 dans le bas-côté. 110 appuis aller et retour. Plus grand écart à la cible de 10,31 cm dans la double volée, avec le personnage au sol. |

**Contre-vérification.** En début d’essai, seize sommets d’une paroi à la chaux prenaient la rotation des vantaux. Le code de pivot se confondait avec une hauteur de mur. Le test et le matériau relisent à présent aussi la nature de la surface. Une autre passe a inversé le biais des marches, affiné le fût et reculé le retour du parement qui masquait le premier panneau. Les deux jambages libèrent la vue sur le voile froid dès le plan de 22 min 00 s. La prise de vue à la suite d’un déplacement, les vues latérales et les revers restent indispensables en complément de l’épreuve géométrique.

**Relecture de direction du chantier.** Sous Windows, bureau isolé, son muet, profil Équilibré, 1 280 × 720, sans lanterne dans la nef. Les neuf comparaisons conservent la planche à gauche et le jeu à droite. Les volutes d’améthyste s’enchaînent, les portes s’ouvrent avant le passage et les deux compositions de l’estrade sont accessibles à hauteur d’œil. La retombée du verre, les croisements de rubans, le jour des deux foyers et la largeur du retour de gauche restent interprétés. Il n’y a ni figurants ni combat. L’inclinaison de certains plans et le décentrement de l’optique se reproduisent exactement dans le viseur d’atelier. En jeu libre, le joueur retrouve l’emplacement et la direction. La comparaison artistique du propriétaire et l’essai sur casque restent distincts de cette relecture.

## Neuf cadrages sous le Palais · 1er janvier 2027

Sur `decors/001-interieurs` après `77846edb8`. Les [planches de la galerie et de la chambre blanche](passages.md#sous-le-palais-de-fer-noir) avaient déjà été [confrontées aux angles du jeu](#relecture-du-palais-et-des-douves--1er-janvier-2027). Il manquait la possibilité de les retrouver dans la même série que les vues de surface. Les commandes restent dans l’atelier.

- **Depuis le seuil 1002.** Les sept vues en hauteur ont une position de marche sur leur aplomb. Les vues des colonnes et des briques se prennent à pied. La visée et la focale proviennent des neuf prises de la pièce. Une modification de la banque ne demande donc aucune recopie des axes. La sélection des prises reste dans [la fiche des regards](../../outils/plateau/regards.json).
- **Pour une autre pièce.** Reprendre la clé du plan dans `interieur`, le repère de la carte dans `repere`, le nom de la vue dans `prise` et la hauteur du sol local dans `sol` uniquement en vol. [Le repère local d’une scène](https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html) sert à conserver le bon décalage entre la pièce et le monde. Le [contrôle de projection](https://docs.godotengine.org/en/stable/classes/class_camera3d.html#class-camera3d-method-unproject-position) porte sur la cible après activation de la vraie salle.
- **Résultat.** 60 stations pour 54 plans et 21 identifiants V2. Les neuf séries de coordonnées des douves et celles du générateur de visées sont identiques. Dans le jeu, les neuf appuis et les neuf directions sont retrouvés sans erreur de salle. Écart maximal de centrage inférieur à 0,001 pixel, écart d’appui inférieur à 0,1 mm. Retour par la place et restitution des options vérifiés. Ces écarts mesurent le fonctionnement du viseur et ne quantifient pas la ressemblance du décor avec l’œuvre.
- **Appel depuis un autre outil.** Le calage fonctionne aussi par import Python depuis la racine. Vérifier avec `python -B -c "from outils.plateau.caler_regard import axes; from outils.plateau.preparer_regards import ICI; assert len(axes(ICI)) == 60"`. Pour cette révision, le script et le module donnent les mêmes 60 identifiants. Les neuf prises des douves correspondent aux vues du lieu.
- **Direction.** Le raccord au repère du Palais est contrôlé dans la fiche d’échange. L’affichage sur la carte est du ressort du chantier d’intégration. Les écarts de perspective et de matière consignés lors de la relecture restent valables. Aucun changement de moteur, de carte, de rendu ni d’interface du jeu dans cette étape.

## Intégration du Palais, de la forêt et du cristal · 1er janvier 2027

Sur la cible `5e2e52b1b`, le lot du Palais `753ed0456`, les sylves du 004 `8b42008d3` et le cristal du 005 `0c65f40b2` ont été repris successivement. La réunion `54d048e45` a été importée sans diagnostic dans Godot 4.8. Sur Windows, les dix exécutions ont totalisé **524 contrôles sans écart**. Le total inclut les contrôles communs aux séries avec et sans rendu.

| Vérification sur la copie réunie | Contrôles |
|---|---:|
| `controle_interieurs_001.gd` puis `verifier_acces_001.gd` avec `--lieu=palais,douves` | 76 + 111 |
| `--rovia --porte`, carte aux départs 533, 573, 574 et 579, puis trajets 73 et 74 | 10 + 57 + 77 |
| `--karluin --porte`, carte et revers aux départs 616 à 621, puis `--karluin --cristal --carte` | 13 + 59 + 49 |
| Bureau isolé, Rovia en vol et contrechamps 583 et 579, puis traversées et plans du cristal | 24 + 48 |

Les rives de l’escalier des douves ont été mesurées à 0,37 pixel d’écart maximal dans la projection contrôlée. Les deux accès du fût permettent les quatre traversées. La carte montre trois altitudes distinctes à l’entrée, au chemin de ronde et au palier terminal. L’ouverture vers le pavillon du 006 dépend encore de son lot. Les angles examinés à l’écran confirment les garde-corps et plantations de la forêt et le cadrage du port. Les vérifications ne valent ni avis du propriétaire ni test en casque.

Les calculs de dégagement du cristal et de son dédale, les cinq cas d’assise végétale, les quatre cas de gabarit et les quatre cas des raccords de plans passent sur les mêmes sources. Les 30 différences locales d’import à la sortie de Godot portaient sur les fins de ligne.

## 1er janvier 2027 · du jardin de Rovia aux seuils de Karluin

Sur `integration/etages-0101`, base `ced9fb3e`, les lots `a45a25cc` (raccord et optique du fanal), `a3815ea4` (implantation des deux accès du 005) et `30c5fe42` (gabarits sur pente) ont été rapprochés dans cet ordre. Les nouveaux accès du 005 sont à ce stade des ancrages de conception. Le 006 continue sur sa branche.

Godot 4.8 a achevé l’import sans diagnostic. Les 79 descripteurs changés uniquement par leurs fins de ligne ont retrouvé leur état de départ après comparaison. Sur cette combinaison, le [contrôle isolé](../../outils/README.md#essais-windows-en-arrière-plan) a donné les résultats suivants.

| Arguments de l’atelier | Contrôles | Écarts |
|---|---:|---:|
| `--rovia --porte` | 10 | 0 |
| `--karluin --porte` | 13 | 0 |
| `--rovia --optique --carte --vol --vues=580,581,515,534` | 55 | 0 |
| Même série avec `--court --album`, en rendu isolé | 73 | 0 |

La contre-vérification des vues 534 et 581 distingue la montée du fanal, le chemin au jardin et les arches depuis la barque. La grande pente de l’arrière-plan garde une trame répétitive. Le profil de travail sur écran ne mesure ni les performances du casque ni celles du profil Max. La réception par le propriétaire reste distincte.

Les quatre essais de `test_gabarit_trajet.py`, les quatre de `test_raccords_plan.py` et le passage de `karluin_gabarits.py` sur les modèles du 005 réussissent. Les tests de pente portent sur le code ajouté après la première série du moteur. Le contenu chargé en jeu est inchangé depuis cette série. Ces contrôles ne constituent pas une livraison Windows.


[Point de reprise](../atelier/feuille-de-route-001.md#reprise-par-le-prochain-agent) · [Critères annoncés](README.md#protocole-avant-le-premier-essai--27-décembre-2026) · [Reconstruction](fabrication.md) · [Rapports d’Horunka](../horunka/essais.md)

## Le petit théâtre des coulisses · 31 décembre 2026

**Objectif.** Retrouver l’[assemblée sous les colonnes](bati.md#le-petit-théâtre-des-coulisses--31-décembre-2026), prolonger la marche derrière les deux avancées et atteindre l’orchestre par la loge. Les décors de coulisses sont inventés. Le plan du parterre provient des images AJ02 à 02 min 17 s et 03 min 20 s. Le point `theatre` répond au nom « Amphithéâtre » dans les données du jeu.

**Cadrage.** Pour `tribune` en 960 × 540, 18 repères participent au calcul. L’erreur quadratique moyenne par coordonnée pondérée est de 5,64 px. La distance moyenne entre points dessinés et projetés est de 7,66 px, contre 9,86 px avec la caméra précédente sur cette même géométrie. Trois témoins indépendants restent à 6,65 px au pied de la baie, 15,44 px à l’angle du mur et 42,54 px à la première marche de l’allée de la loge. La différence devant la loge se voit encore. Le trottoir courbe garde de la place pour sortir du tunnel avant de monter. L’escalier au centre de l’estrade et la largeur du grand passage sont aussi des choix de circulation. Les limites de 6 et 44 px détectent une dérive du calcul. Elles ne suffisent pas à valider l’image. À comparer à la main avec les deux plans, référence à gauche et jeu à droite. Les 47 stations, 41 cadrages distincts et 7 chapitres du relevé existant sont conservés.

**Marche.** L’essai inclut les cinq montées et descentes, les deux portes de l’atelier, le pupitre de couleurs, la galerie, la loge, le virage depuis la loge vers l’orchestre, la fontaine, la traversée de scène et trois arrivées à deux hauteurs sur la loge et sa rive. 109 contrôles sur 271,86 m sans choc ni perte de sol, en simulation à 90 Hz. Pour la géométrie décentrée, les volumes convexes ramenés au milieu du volume donnaient un saut vertical de 4,49 cm en montée. Le repère tangent ramenait un ressaut de 3,97 cm sur une autre allée. Convertir les points autour de l’origine du théâtre avant de former les deux triangles de chaque plan de contact donne au maximum 2,36 cm à la montée et 3,10 cm à la descente. Même moteur, vitesse et extrémités, plafond inchangé à pente égale. La dépose au-dessus de la voûte et celle sous son plafond ont le même XZ.

**Raccords.** Le test en plan a signalé huit passages serrés sur quatre tracés hérités. Les détours des rues de Tolbana passent désormais à côté du pavillon de garde et des jardinières. Le début et la fin restent ceux de la V2. `voie-haute` hérite du tronçon de `tour`. Sur les 107 trajets du jeu, 242 912 échantillons donnent une marge minimale de 1,019 m entre axe et premier obstacle pris en compte. Les quatre trajets modifiés ont été joués dans les deux sens, soit 4 386,06 m cumulés sans choc ni perte de sol. La marge en plan n’est pas une largeur de porte ni une mesure de tout le terrain.

**Fabrication.** La relecture des maillages a repéré 104 triangles en double aux attaches des tentures, puis 685 sous les céramiques de l’étal. Chaque attache a désormais un seul propriétaire. Le profil de révolution ferme déjà le fond des coupes. Le disque rapporté a été supprimé. Sur les 95 modèles de la banque de la ville, le [contrôle des banques](../../outils/audit/banques.py) confirme 93 modèles identiques. Seuls changent les vases de `Etal3_0` et les 21 cageots de `Etal0_0` dont la quincaillerie était restée dans le générateur. Les espaces du potier, du primeur et des épices qui utilisent la même poterie ont été réexportés. La reconstruction avec `bati_controle.py --rejouer` passe pour les 608 modèles du bâti extérieur, soit 7 433 719 triangles. Elle restitue à l’octet près les données de 25 443 poses, 21 620 appuis et 1 737 secteurs. Ce contrôle ne couvre pas les banques séparées des intérieurs.

**Rejouer.** Après la [fabrication des banques](../../outils/README.md), exécuter depuis la racine avec Godot 4.8. Pour juger la lumière, reprendre dans le jeu le parterre, le dessous de la voûte, la rue du fond et le castelet en Équilibré de jour et de nuit. Les mesures de trajectoire ne mesurent ni le débit d’images ni le confort au casque.

```powershell
python -B outils/plateau/bati_controle.py --plan
python -B outils/plateau/caler_regard.py outils/plateau/alignements.json --verifier --axes outils/plateau
& $godot --headless --path jeu --audio-driver Dummy --xr-mode off --fixed-fps 30 --script "$PWD/outils/plateau/bati_essai.gd" -- --theatre
& $godot --headless --path jeu --audio-driver Dummy --xr-mode off --fixed-fps 30 -- --controle --court --traversee=quai-tolbana,theatre,col,tour
```

## Les deux rues du tilleul · 30 décembre 2026

**Question.** Peut-on [traverser les trois maisons de Tolbana](passages.md#les-deux-rues-du-tilleul) par leurs portes de rue, retrouver les ouvertures extérieures à l’étage et circuler entre les meubles sans traverser un ornement ?

**Méthode.** Les trois clés sont `beffroi lueurs reliure`. Refaire [le relevé et le contrôle](../../outils/README.md#raccorder-plusieurs-portes-sur-une-même-façade), puis le parcours PC `--jouer --lieu=beffroi,lueurs,reliure --cadre=tout`. L’examen visuel en Équilibré porte sur les façades, le palier haut et bas, les ateliers, la vue vers le tilleul et les fenêtres opposées. Les vues de la place à 00 min 15 et 00 min 30 de l’épisode 2 permettent de juger les dehors. L’agencement intérieur est inventé.

**Constats.** Dans Lueurs, le passage entre la balustrade et la cuve bloquait la marche. Le dos d’un tableau et un rideau de l’auberge entraient dans les portes malgré un trajet praticable. Le sondage du décor posé reproduit les deux empiètements. Après dégagement des passages, 544 rayons franchissent les trois ouvertures de chambre et 476 les deux passages de la reliure. Le même contrôle passe sur les 18 ouvertures de la ferme et de l’auberge de la Cité, soit 4 165 rayons supplémentaires. Pour les trois nouvelles volées, 396 sondes de trémie. Ce maillage de rayons peut manquer une petite saillie.

La première déformation du papier du relieur repliait des mailles. Contrôler les deux triangles de chacune des 11 856 cellules des trois dessins dans le plan de la feuille. Réduire la torsion, puis choisir la diagonale qui maximise la plus petite aire signée. Refuser toute inversion à la fabrication. La cuve et les feuilles en train de sécher gardent les mêmes veines.

**Résultat.** Huit accès dans les deux sens, trois escaliers et 23 stations. Sur 342,45 m de marche cumulée, 418 contrôles réussis, avec retour en rue. Les 354 poses de quartier, dont neuf voilures, sont présentes en rendu. Pas d’écart sur les 555 contrôles des trois moulins avec la vue de vallée commune, ni sur les 202 contrôles courts du jeu et des plans. Les ailes ne sont visibles qu’en partie depuis la fenêtre ouest du relieur. L’angle dépend de l’endroit où l’on se place et du moment de la rotation. La presse masque la vue si l’on reste au milieu de la pièce. Les contrôles portent sur les sources PC, sans mesure de fréquence ni validation en casque.

## Place du tilleul · 30 décembre 2026

**Question.** Retrouve-t-on à la fois le point de vue du marché, le porche en retrait et les buis éclairés sans déplacer le décor entre les plans ? Comparer les trois [vues privées de l’épisode 2 et les angles](bati.md#le-jardin-et-le-porche-de-tolbana) en Équilibré à 1 280 × 720, avec la référence à gauche. Revenir au sol à 1,67 m. Regarder les dos, les passages entre les maisons, le retour le long du quai et les raccords du marché, puis le même terrain au couchant.

| Contrôle | Constat |
| --- | --- |
| Cadrage en 960 × 540 | 21 repères annotés. À géométrie finale identique, la cote antérieure donne une erreur quadratique pondérée par coordonnée de 10,15 px. La nouvelle donne 5,16 px. Les calculs utilisent des arrondis de dessin et des poids de 0,31 à 1,755. Les cinq points du relieur ont un poids nul. Sur ces témoins, trois croisées et le seuil restent à moins de 6 px de leur cible. L’écart du versant est de 22,75 px. Les tolérances de reprise sont propres à ce dessin. |
| Outil | [Calage](../../outils/plateau/caler_regard.py) avec et sans décentrement, essai sur dix couples de poses synthétiques avec axe bloqué et point aberrant. La médiane des autres résidus baisse avec le seuil robuste dans les dix cas. Dix résultats de l’ancien modèle à sept paramètres sont retrouvés, huit entrées invalides rejetées. Les [points de contrôle](../../outils/plateau/alignements.json) permettent de mesurer le cadrage enregistré sans réajuster l’œil. |
| Visibilité | Un tronc générique se superposait au modèle. Le pied et les ombres restent dans la plantation, la forme visible est portée par le verger aux trois distances. Les retours depuis le quartier et les vues lointaines à plus de 90 et 300 m montrent les raccords. Dans le contrôle, une matière étrangère ou un pied décalé font échouer chacun des trois niveaux. |
| Sol et charpentes | 430 909 axes et 25 443 implantations. Le premier contrôle confondait les trois représentations du tronc avec les toits. Après séparation du bois et des feuilles du sujet raccordé, trois raccords vérifiés et aucun contact de charpente sur 540 voisinages et 666 proximités de couronne. La vérification finale du maillage du tilleul conserve les trois ancrages. 154 122 touffes dans 110 cases, écart d’appui maximal de 0,129 mm. Les 24 cases modifiées du semis proche restent autour du tilleul. |
| Parcours | 36 sondes réussies avec le détour de la fontaine dans les deux sens et retour au départ. Le point de contrôle sous les lanternes était trop près du muret. Recul de 65 cm et vérification de l’appui. Les 202 contrôles communs passent. Les trois registres d’abords des moulins sont à jour, les vues depuis le fournil et le chemin de ronde du carillon passent 128 vérifications. |

L’écart numérique s’applique aux coordonnées relevées dans la référence. Un recouvrement, une couleur, un changement de volume autour d’un repère ou l’effet d’un éclairage restent à juger à l’œil. Les silhouettes humaines du dessin ne font pas partie du décor. Les références et les prises de travail restent hors du dépôt public.

## Moulins de Tolbana · 30 décembre 2026

**Question.** Peut-on atteindre les machines, voir les trois jeux d’ailes et redescendre sans accroc dans chacune des tours ? La [méthode de reconstruction](../../outils/README.md#ouvrir-une-tour-de-meunier) sépare appuis, géométrie visible et poses des abords. La [planche de la fontaine](bati.md#du-four-au-rouet-des-moulins) ne montre pas les chambres de travail.

| Contrôle | Constat sur PC |
| --- | --- |
| Appuis | Au premier essai, la réserve du carillon empiétait sur le gabarit au pied des marches. Après déplacement, 4 563 sondes de la géométrie des douze volées et 555 contrôles hors affichage sans écart. Vérification des nez de marche et des trémies, du sol, des portes et de la place au-dessus de la tête. |
| Ailes | Un tour complet des voiles du moulin central coupait la toiture avant réduction du rayon de 6,4 %. Garde minimale obtenue sur l’ensemble des sommets et des trois niveaux de détail, 0,609 m au toit et 0,493 m aux souches. Au revers des ailes, 0,199 m devant le bord externe de la galerie avant application de l’échelle de la tour, soit au moins 0,175 m. L’arbre, les galets et les pilons partagent la phase de la rue. Un arrêt du vent suspend la transmission. |
| Parcours et carte | 945 contrôles sans écart, sur 557,36 m en marche cumulée. 202,58 m au carillon, 168,95 m à l’huilerie et 185,83 m à la papeterie. Dix-neuf stations, trois entrées, trois tours complets de galerie dans chaque sens, retours par la porte et par la carte. |
| Équilibré | 433 contrôles dans le jeu avec 102 cadres de pièce, les trois approches, seuils, premières vues et plans. 347 contrôles en pièces isolées au couchant, sans lanterne portative. Les 348 poses de rue sont retrouvées dans 269 nœuds, dont les matrices non lisibles hors affichage. Images à 1 280 × 720, sans affichage sur le bureau. |
| Abords | Depuis l’huilerie les ailes passent devant la vue du pont, depuis la papeterie les premières maisons cachent la base du tilleul. Reprendre le panorama au prochain changement du quartier. Au pavillon, les trois passerelles des nénuphars suivaient le mauvais niveau du profil. L’abaissement de 0,93 à 0,95 m reprend les cotes des tabliers de rue. Les 54 vérifications de ce retour passent. |

Sur les dix seuils déjà ouverts qui portent du feuillage en pot, le [contrôle des banques](../../outils/README.md#ouvrir-une-tour-de-meunier) relève seulement la correction d’ancrage des feuilles. Une substitution volontairement fausse est refusée. Les 454 vérifications de chargement, de carte et d’accès à ces dix lieux à 960 × 540 passent. Les vérifications portent sur la version de développement et la cohérence des vues, sans mesure de performances ni essai au casque.

## Observatoire des eaux · 30 décembre 2026

**Question.** L’ouverture du pavillon conserve-t-elle la traversée de l’îlot et la vue du bassin depuis les galeries superposées ? Base `8912fbc9`. Voir les [images consultées et leurs limites](bati.md#grille-du-jardin-et-loge-vitrée), [le plan](passages.md#observatoire-des-eaux) et [les commandes](../../outils/README.md).

| Contrôle | Constat |
| --- | --- |
| Sous le pavillon | Trois stations à hauteur des yeux, 42 segments à pied, porche chargé, restitution et retour sur la place. 48 vérifications sans écart. Les 1 367,45 m correspondent aux axes en plan du nouvel essai. Les 21 allers-retours historiques ne suivaient pas ces mêmes lignes. |
| Salle vitrée | 114 contrôles sans affichage. Onze repères, 26 vues, deux volées, sept familles de pièces mobiles. À hauteur des yeux, la première position du coin lecture empiétait sur un support. Recul corrigé et vérifié. |
| Jeu sur PC | 163 contrôles sans écart, dont 430,70 m de marche dans l’essai du seuil, du mobilier et du retour par les deux volées. Entrée par la carte, marche, vol libre, zoom, mini-carte, sortie et restitution. Les prises de vue utilisent la caméra de vol aux positions contrôlées. |
| Panorama | Le premier cadrage sous la verrière déplaçait la base des arbres en hauteur et le premier cadrage à l’est s’arrêtait avant la rive. Après correction, 1 884 exemplaires de rue répartis entre 499 nœuds. Le contrôle sans affichage compte les 1 735 matrices de groupes sans pouvoir les relire. Le rendu sur PC retrouve les 1 884 transformations, sans manque ni pose supplémentaire. Il s’agit du nombre de nœuds, sans estimation du débit d’images. |
| Image | Équilibré à 1 280 × 720, du seuil à la coursive puis au couchant, sans lanterne portative. L’ancienne arrivée montrait un montant. Le nouveau débouché présente la maquette à gauche et le cadran de trois quarts. La rampe coupait la lecture du centre des roues. Reprendre `face` et `ciel` au plus près de la rambarde, puis s’en écarter. Le soin porté aux feuillages proches, à la rive et à la lumière du soir est vérifié depuis `bassin` et `lac`. |
| Vue d’ensemble | Relecture des cadrages des épisodes 1 et 14 avec une portée de 5 600 m pour ces prises lointaines. Le profil de départ à 750 m ne couvre pas la distance au panorama. Toit et implantation conservés. Les toits voisins, la largeur perçue de la voie et la végétation restent à examiner lors des raccords du 001. |

Le [profil tourné de Blender](https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/screw.html) a servi pour la continuité des lèvres de la fontaine et le nombre de pans des bagues. Les [groupes d’instances de Godot](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) ont guidé le découpage des voisins par modèle et cellule de 182 m. L’essai réel a été effectué sur Godot 4.8. Le contrôle de pièce isolée ne charge pas le ciel du plateau. Les vues panoramiques se jugent en passant par le seuil dans le jeu. Aucun avis du propriétaire, essai en casque ou résultat Ultra déduit de ces contrôles.

## Marché et maisons sur arcade · 30 décembre 2026

**Question.** Les fixations de l’étal résistent-elles au changement d’angle et les volées cachées dans les piles des passages débouchent-elles dans une pièce réellement traversable ? Base `d3b5461b`, branche `decors/001-interieurs`. Géométrie et essais PC sur les sources du 001.

| Contrôle | Constat |
|---|---|
| [Marché](bati.md#les-montants-de-la-banne-bleue-et-les-quatre-étals) | Les poses de `rue_marche` et de `panier` sont retrouvées à 1 mm près. Passage de 28,87 m à pied dans les deux sens, écarts de 44 et 45 mm. Cinq sondes réussies avec le retour. Les emprises restent les mêmes après les dernières reprises d’aspect. |
| Plans verticaux [de cadrage](../../outils/README.md#cadrer-un-lieu-emblématique) | 41 vérifications, dont 36 retours projection puis intersection, roulis compris. Refus des plans inaccessibles. Le repère de la fixation en (0,362 · 0,154) situe le point (2 877,514 · 2,059 · 3 536,396) sur le plan X choisi. La profondeur reste une décision de construction. |
| [Banques statiques](../../outils/README.md#reprendre-un-passage-sous-une-maison) | 82 objets identiques sur 95 dans la ville. Seuls changent les deux détails proches des arcades et les onze objets des étals. Neuf objets repris dans le bazar. Une liste d’autorisations vide fait échouer le contrôle sur cette banque. |
| [Escaliers](../../outils/plateau/tremies.py) | 5 280 sondes Blender sur les 30 volées des 17 intérieurs à marches, dont 888 pour les deux maisons. Témoin négatif local sur la deuxième volée avec l’ancien plafond de rue, puis sur la quatrième avec une cloison de 5 mm. Les deux sont détectés. Aucun obstacle sur les sources corrigées. |
| [Maison des enseignes et salon de thé](passages.md#deux-maisons-sur-arcade) | 150 vérifications de volume et 357 en jeu sans écart. 4 seuils, 8 volées, 19 stations et 38 vues. La marche à 30 Hz couvre 236,81 m dans l’atelier et 240,45 m au salon, y compris la sortie sur le revers et la rentrée avant de revenir vers le seuil initial. Plans, mini-carte, vol et retour à pied compris. |
| Examen personnel, Forward+ Équilibré · 1 280 × 720 | Les deux angles du marché, les quatre étals de l’avenue avec leurs dos, les six références du passage haut et du puits, les rues des deux maisons, les paliers, salles et objets. Vérification du salon et des marches le soir sans lanterne portative. |

**Reprises.** L’un des montants passait dans la jarre. Après déplacement, la banne ne débordait plus assez. Des supports déportés la portent maintenant au-delà des deux récipients. La première version des abords manquait de sol depuis les fenêtres. La sous-face ajoutée ensuite franchissait la cage d’escalier, bien que le gabarit physique passât. Le découpage suit maintenant les deux trémies. Dans la rue, réduire le recul de la caméra d’examen évite de traverser le voisin. Aux seuils, l’orientation accompagne le virage.

**Limites.** La lumière du marché, la hauteur du fond de rue, la teinte des jarres et la distribution exacte des fruits diffèrent encore des images. L’ouverture derrière le passage haut et la profondeur de la cour sont des choix de raccord. Les pièces et les objets extrapolés restent à l’appréciation du propriétaire. Aucun essai de casque ni de débit sur ce lot.

## Appuis du pays des ruines

**Question du 30 décembre 2026.** Les secteurs du 005 conservent-ils les joints, les cinq descentes et les appuis du dessin hors ouvrages ? Le témoin est le [registre 005-v1](../cartes/005-v1/donnees/README.md), avec 27 repères, 840 implantations, 11 grands tracés et 50 rues. La grille de départ a un pas de 10 m. Le sol de jeu varie de 20 à 1,25 m suivant la pente aménagée, la voie, le bord et les ouvertures. Un sommet de joint différent, une face inversée, une ouverture comblée, une absence d’appui en dehors des réservations ou une pente de plus de 50 % sur les axes de terrain échoue au contrôle. Ce dernier critère ne juge ni la capsule ni le confort de marche.

Le premier maillage a échoué au bord des secteurs (19, 26) et (20, 26). L’ouverture du sous-sol du château touchait la frontière. Après déplacement de 2,5 m vers l’est et maintien du raffinement des cinq bouches à toutes les échelles, la [relecture du binaire](../../outils/plateau/controle_relief_005.py) trouve 788 secteurs, 1 542 330 sommets, 3 001 656 triangles et 40 322 comparaisons de joint, y compris les normales et les deux masques. Les ouvertures projetées font 150 m² aux catacombes, 225 au puits de remontée, 400 à la mine, 125 au château et 300 à la citerne. Sur les axes de surface de ce premier état, 53 513 sondes dont 113 dans les ouvertures à franchir. La pente maximale mesurée approche 37,01 %. Les plans du tunnel et du haut du rempart sont distincts.

Le terrain, les [départs](../../outils/plateau/karluin_lieux.py) et le fond de plan ont été régénérés à l’identique. Le chantier reprend les modules communs du 004, dont `secteurs_plan.py`, `rovia_normales.py`, `relief_jeu.py` et `fabrique_blender.py`. Les premiers essais combinés sont faits dans une copie séparée, avec le 004 à `1520feca` et la cible à `826aa3a3`. Refaire `python -B outils/plateau/karluin_plan.py --verifier`, `python -B outils/plateau/controle_relief_005.py` et `python -B outils/plateau/karluin_carte.py --verifier` après toute modification des niveaux du [pays des ruines](passages.md#le-pays-des-ruines).

Le contrôle isolé depuis le niveau 20 de la tour du 004 puis dans l’autre sens réussit 13 vérifications avec E et B. Le premier album du pavillon échouait deux fois car le test cachait la mini-carte pendant son recentrage. Après réouverture de l’affichage et attente des images, le contrôle passe aussi par V et examine la position du joueur à chaque échelle. Les points 601 et 628 passent 41 vérifications de jour avec contrechamps et 35 au couchant avec les largeurs corrigées du plan. Cette visite juge le fonctionnement du pavillon. La perspective sur Karluin, les autres départs et les chemins restent à construire.

**Sur la route de Karluin.** Le début de la pente passe de 34 à 19 m du centre du pavillon. Une terrasse supplémentaire porte le bastion du sud-ouest. La seconde génération comporte 1 545 495 sommets et 3 007 930 triangles. Les 40 350 joints et les 53 513 sondes restent cohérents. Le premier aller-retour du pavillon à la ville a trouvé huit contacts à l’aller, sept au retour, sur une même plinthe. Après écartement des deux fûts rompus sans déplacer le regard sur la ville, le trajet fait 1 258,7 m par sens sans choc. L’entrée du bastion, ses deux escaliers, la rue de la nécropole et les axes vers l’auberge et le château passent aussi dans les deux sens avec les premiers îlots en place. Aucun pas sans appui, rattrapage ou choc sur ces six parcours. Le lot est encore en cours de composition. Les rues secondaires et le bas des maisons restent trop vides sur le premier album.

Sur la copie combinée, employer le [contrôle isolé](../../outils/README.md#essais-windows-en-arrière-plan) avec `--karluin --trajets --voies=descente,porte_des_heures,courtine,1,4,5`. Les échantillons entre les départs se prennent avec `--karluin --album --echantillons --coupes=0,51,816,1260` pour la dernière approche avant la ville. Le deuxième nombre donne le pas en mètres, les deux suivants les bornes. Un angle en degrés et une hauteur de sonde peuvent compléter la série.

**Nécropole.** L’essai des 31 rues a révélé une interruption de la première rue au-dessus de la volée. Avec la voûte, les 730 m de cet axe, l’approche et l’escalier passent dans les deux sens, 12 contrôles sans heurt. La première vue a motivé la correction des normales du drapé, des ailes et de la fixation des lanternes. La seconde passe de jour, `--karluin --album --carte --vues=606,631`, réussit ses 35 vérifications. Le repère 631 regarde le jour depuis le bas. Le prolongement vers la chapelle reste à vérifier.

**Du logis à la chapelle.** Le sixième vide du plateau est la trémie de 50 m² du logis. La nouvelle géométrie donne 1 549 106 sommets, 3 014 834 triangles, 40 498 points de jointure et 53 502 sondes sur les axes de surface. Le [tutoriel de physique de Godot](https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html) sert à conserver le déplacement dans le pas de physique. La [capsule](https://docs.godotengine.org/en/stable/classes/class_capsuleshape3d.html) impose un ordre de correction entre la hauteur et le diamètre. Les poses de marche et de reprise en tiennent compte. Le premier essai sous la dalle trouvait le bon sol mais la sonde se heurtait au plafond au chargement de la halte. Le gabarit de 49,9 cm garde la marge pour la vérification d’appui.

| Épreuve du 005 en copie combinée | Observation sur écran ou sans affichage |
|---|---|
| `--karluin --trajets --voies=profil,tabletiers` | 17 contrôles réussis, avec mesure du volume et de l’œil aux deux passages et retour à la posture debout. Emprise transversale maximale 23,32 cm. Regard à moins de 43,66 cm sous la dalle. 162,37 m à l’aller, 162,34 m au retour jusqu’au devant de la maison. |
| `--karluin --album --vues=643,607,644,645 --carte --revers` | Deux écarts à la première passe sur 67. Après reprise, 67 vérifications réussies, dont la halte dans le boyau. L’album de douze vues intermédiaires a fait reprendre les arcs qui dépassaient de la trémie et les fuites de jour près des paliers. |
| `--karluin --trajets --voies=2,seconde_ronde,troisieme_ronde,ex_voto,faille,trappe,lanternes,pontons,geodes,cadrans,atelier,sanctuaire,vigie,nef,puits` | 48 contrôles réussis avant l’ouverture du logis. De la place au débouché du puits, 4 879,09 m puis 4 879,01 m de progression horizontale enregistrée, sans choc, reprise ou pas sans appui. La polyligne fait 4 879,49 m. C106 indique environ trois miles dans la traduction, avec des extrémités moins précises. L’essai distinct de la voie 3 s’interrompt à l’ouverture du puits de mine encore sans appui. |
| `--karluin --album --vues=607,632,633,634,635,636,637,638,639,640,641,642,609 --revers --carte` | 184 contrôles de jour, puis 184 au couchant, avec correction des cadrages des caveaux. Le vent déplaçait la rosace de la chapelle. L’emploi du laiton et le contrôle de matière ont supprimé ce défaut. Les vues des deux portes le confirment. |
| `--karluin --album --echantillons --coupes=2,179,35,4839` | Une vue tous les 179 m dans le passage, à la hauteur de la marche. Le premier relevé complété par les vues est et ouest de la chapelle passe 91 contrôles. Reprise des joints des murs et de la distribution des lumières après cette passe. |

Après raccordement, les 71 vérifications des galeries et du logis réunis passent, avec les deux sens de la première rue, les deux étranglements et l’escalier sous les statues. Les douze vues intermédiaires reprises en 40 vérifications montrent la trémie dégagée depuis l’atelier et les paliers fermés sous la rue.

Le trajet souterrain mesure les appuis, les franchissements et la succession des motifs. Les vues de la maison et du puits vers les ruines extérieures restent en chantier. Ces essais ne mesurent ni la cadence en casque ni la qualité Ultra.

**Mananarena et les filons.** Le [guide des formes de collision de Godot](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) conduit à réunir les surfaces fixes dans chaque chantier. Les gardes, les appuis du pont et le volume des bennes en stationnement ont des coques simples. La [lecture de profondeur](https://docs.godotengine.org/en/stable/tutorials/shaders/advanced_postprocessing.html) et le [tutoriel sur les textures de vue](https://docs.godotengine.org/en/stable/tutorials/shaders/screen-reading_shaders.html) servent à mesurer la couche d’eau devant les rochers. Le [matériau](../../jeu/plateau/onde_karluin.gdshader) reprend la profondeur de la vue en cours, recherche le reflet des cristaux et des passerelles, et passe au ton de la voûte si le rayon sort du champ. La recherche de reflet dépend du profil.

| Épreuve du 005 en copie combinée | Observation |
|---|---|
| Relief, fond et raccords | L’ouverture de 45 m de côté occupe 2 025 m² de la cuvette. 1 548 066 sommets, 3 012 754 triangles, 40 458 échantillons de bord communs, 53 502 sondes sur les chemins. Reconstruction du relief et de la carte identique après élargissement. |
| `--karluin --trajets --rues --voies=chevalement,3,cuvette,cote_nord,rue_31,rue_32,rue_33,rue_34,rue_35,rue_36,rue_37,rue_38,rue_39,rue_40,rue_41,rue_42,rue_43` | L’orientation de la dernière corde des rues au lieu de la première donnait onze écarts. Après reprise, 36 contrôles ciblés puis 39 avec le chevalement, 54 avec les berlines du parvis, sans heurt. La voie 3 rejoint le fond en 431,50 m, retour en 431,45 m. |
| `--karluin --album --vues=611,646,647,648 --revers --carte` | La première passe confond la hauteur du regard et celle du pied au premier palier. Après correction, 67 vérifications réussies. Les 28 contrôles au sol et au-dessus du parvis, repris après ouverture du chantier des dalles, montrent le raccord circulaire sans carré saillant. |
| `--karluin --trajets --voies=filons,lac,chevalement` | 12 contrôles sans écart. À l’aller, 115,95 m entre la surface et la jetée, puis 97,14 m pour la boucle. Au retour, 97,10 m et 115,91 m. Distances horizontales de la capsule, sans transport par benne. |
| `--karluin --album --vues=646,647,648,649,650,651 --revers --carte` | 93 contrôles réussis, avec reprise à la dernière halte. Les 40 contrôles complémentaires sur douze vues intermédiaires motivent la reprise du toit de roche en éventail et de deux cadrages tronqués. |
| `--karluin --trajets --voies=filons,lac,chevalement,verrier` | 15 contrôles réussis, avec le balcon et les deux bornes du passage latéral, 41,04 m à l’aller puis 40,99 m au retour. |
| `--karluin --album --vues=646,647,648,649,650,651,652 --revers --carte` | 106 contrôles réussis, avec une roche visible devant le joueur et dans l’étagère au retour. Après déplacement des blocs, le [test des volumes libres](../../outils/plateau/karluin_gabarits.py) trouve encore 106 faces de roche et 40 de gouttes lumineuses devant le balcon. La nouvelle taille dégage la visée. Sur la reprise, 106 contrôles et les 15 contrôles de marche passent, puis 37 sur onze étapes de l’escalier et des tables. Après différenciation des postes, les 316 084 triangles visibles respectent les quatre volumes. Les quinze vues de l’atelier et du chemin passent leurs 49 contrôles. |

Le relevé des formes d’appui et la relecture personnelle de l’image sont complémentaires. La mine inondée reste une proposition de décor du 005. Le village autour de l’ouverture reste à réaliser à ce stade. Aucune validation au casque ou du propriétaire dans cette série.


### Les maisons de Mananarena et la galerie de pesage

État après le lot du [village étagé](passages.md#les-gradins-de-mananarena), dans la copie d’essai du raccord au 004. Les visites passent par le contrôle isolé. Les principes retenus des tutoriels Godot sur les [formes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) et les [MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) servent ici à séparer les deux plans de marche des vingt-cinq nez de marche et à regrouper par voisinage les travées qui se répètent.

- Pour les 240 emprises, contrôle du sol en façade, 51 vérifications de marche et 43 contrôles de prises de vue. Les vues en plongée ont montré un panorama derrière un toit et des talus sans retour de maçonnerie.
- Après la galerie de pesage, 12 contrôles à pied, puis 27 contrôles au droit des quatre volées et du grenier. Les quatre départs `--karluin --vues=610,653,654,611 --carte --revers --album` ont donné 67 contrôles sans écart. Rapprochement de la lisse pour la vue vers le nord et déplacement en biais pour voir les deux plateaux de la balance. Ces deux retouches ont été relues parmi 15 vues de travail, à l’œil et en vol, 46 contrôles réussis.
- Première passe des escaliers de rue avec 19 écarts. La lèvre haute de la dernière marche s’arrêtait au-dessus de la fin de la pente. Après prolongement jusqu’au replat, 48 escaliers et 304 soutènements. La [série de marche](../../jeu/rendu/visite_karluin.gd) `--karluin --trajets --rues --voies=3,cuvette,cote_nord,rue_31,rue_32,rue_33,rue_34,rue_35,rue_36,rue_37,rue_38,rue_39,rue_40,rue_41,rue_42,rue_43,bascule,chevalement` donne 57 contrôles sans écart. Dix-huit trajets dans les deux sens, 15 980,80 m cumulés avec recouvrements, zéro choc, perte d’appui ou rattrapage. Plus grand pas vertical de 5,14 cm. La montée jusqu’à la lisse prend 116,79 m à l’aller, 116,74 m au retour.
- La conduite d’essai distingue les défauts de franchissement et ceux de la composition. Les cours, la végétation, le café et les liens avec le paysage restent en chantier.


### Le café traversant

Le [café de Mananarena](passages.md#le-café-de-la-couronne) tient dans l’emprise de 16 × 10,88 m, prolongée côté fosse par 4,46 m de galerie. Dans le tutoriel Godot sur [l’éclairage et les ombres](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html), les sections sur la portée et l’atténuation des sources ponctuelles ont servi à distinguer le foyer de la lumière diffuse du comptoir. Les gâteaux et les tasses ont leur propre [source éditable](../../outils/plateau/karluin_tasses.py).

- `--karluin --vues=612,655,656 --revers --carte --album` donne 54 contrôles sans écart pour les trois premières vues et leurs contrechamps. Le premier essai à pied enregistrait huit chocs dans chaque sens sur la terrasse, tandis que la boucle de la rue et l’impasse des tables passaient déjà.
- La [sonde des volumes visibles](../../outils/plateau/karluin_gabarits.py) a localisé la table de droite et repéré ensuite des pétales en relief au-dessus du sol de la salle. Après déplacement du guéridon et pose de la rosace à plat, les cinq gabarits passent sur 107 832 triangles du bâtiment et 93 082 du mobilier. `--karluin --trajets --voies=cafe,veranda` passe les neuf vérifications. Traversée de 45,05 m, retour de 45 m, détour jusqu’aux tables en 7,96 m puis 7,92 m.
- Quatorze vues de travail de jour puis les mêmes au couchant, 45 contrôles réussis à chaque visite. Reprise des chenets, des braises et des becs au-dessus des tasses entre les deux séries. L’essai du soir utilise le 004 à `39bf83c6`. Les abords du bourg font l’objet d’un autre contrôle.


### Les petites halles et les métiers de Mananarena

Les [ramures du 005](../../jeu/plateau/ramure_karluin.gdshader) conservent les branches plissées du 004 et les deux textures communes du projet. Les feuillages suivent ici la brume du plateau sec. Le [tutoriel Godot sur les niveaux de détail des maillages](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html) explique le choix à l’échelle de la boîte de chaque MultiMesh. Les groupes de troncs et de fruits gardent les petites cellules de 76 m et des portées distinctes.

1. Pose des vingt-cinq arbres de la V1. Douze vues des pieds, houppiers et rues, 37 contrôles réussis.
2. Cinq allers-retours aux comptoirs, 18 vérifications sans écart. Deux visites des [halles](passages.md#les-cours-de-la-mine), 49 contrôles réussis de jour, puis 49 au couchant après avoir reposé les caisses et la vaisselle sur les plateaux. Le dessin des apports [autour des voies](../../outils/plateau/karluin_cours.py) tient compte des emprises et de la hauteur aux quatre coins.
3. Premier tirage avec 77 arbres supplémentaires et 978 aménagements. Deux séries de 49 et 55 contrôles d’image. `--karluin --trajets --rues --voies=3,cuvette,cote_nord,rue_31,rue_32,rue_33,rue_34,rue_35,rue_36,rue_37,rue_38,rue_39,rue_40,rue_41,rue_42,rue_43,bascule,chevalement,veranda,cafe,halle0,halle1,halle2,halle3,halle4,filons,verrier,lac` donne 87 contrôles sans écart sur 28 trajets dans les deux sens, 16 715,70 m cumulés. Aucun choc ni manque d’appui. Contrôle distinct des vues des axes, encore dégagées aux entrées.


### Câblerie du 005 · 30 décembre 2026

Le fichier `karluin_cable.py` donne les mêmes points à la gorge du maillage dans `TransportDuMinerai005.blend`, au plan et au mouvement dans `treuil_005.gd`. Les [courbes par distance](https://docs.godotengine.org/en/stable/tutorials/math/beziers_and_curves.html) et le [suivi sur une boucle](https://docs.godotengine.org/en/stable/classes/class_pathfollow3d.html) ont servi à régler la vitesse en mètres par seconde. L'[orientation de la base](https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html) permet de garder les suspentes verticales dans les pentes et d'incliner le godet en gare. Le petit balancement est animé. La chute suit la pesanteur à partir de la lèvre, sans calcul de stock.

- Dans la copie de raccord au 004, `--karluin --trajets --voies=quai,depot,tambour,bascule` a révélé deux extrémités de collision au-dessus du tablier. Après réduction des fûts sous les lames, 15/15, sans arrêt ni perte d'appui.
- En rendu isolé, `--karluin --vues=657,658,659,610,653,654,611,612,655,656 --revers --carte --album` a donné 145/145, avec les vues latérales et les retours du café et du grenier. Les vues des pentes en direction du carreau montrent des dégagements à reprendre.
- En mouvement, `--karluin --vues=659 --bennes --album` a donné 32/32 avant la reprise de l'alimentation basse. Sur 3 493 pas réguliers répartis sur 520,418 m, l'écart maximal entre la corde et le pas demandé reste sous 0,12 mm. Sous l'enveloppe du godet pendant le demi-tour, le quai garde 3,297 m de hauteur libre. Le pas est mesuré dans le jeu sur une boucle, sans déduire une précision du relevé de l'œuvre.


La seconde passe de la câblerie ajoute l'alimentation par goulotte au tambour. Avec `--karluin --vues=657 --bennes --album`, les six phases du déversement depuis le quai, quatre vues en vol à hauteur du godet, les deux charges, la libération de la banque mobile et la restitution de la Cité donnent 40/40. Il s'agit du contrôle de l'éditeur Windows en bureau isolé, sans casque.


### Les deux chemins de fer des ateliers · 30 décembre 2026

Les rails passent sur deux gradins de la cuvette de Mananarena. Dans `karluin_voirie.py` le centre et les deux extrémités de chaque tronçon sont vérifiés sur les deux côtés avec les cotes arrondies comme dans le fichier de pose. Une coordonnée négative presque nulle suffisait à sélectionner deux cases différentes à la division. Le [tutoriel sur la distribution d'un MultiMesh](https://docs.godotengine.org/en/stable/tutorials/3d/using_multi_mesh_instance.html) a guidé le choix de varier les dimensions et l'orientation des touffes en conservant les coordonnées du support. Chaque case s'efface selon sa portée.

- Éditeur Windows, copie du raccord au 004. Les trente et un itinéraires de Mananarena, du puits de remontée au quai et au lac, donnent 96/96. Les deux sens cumulent 16 875,57 m, sans heurt ni perte de sol. Au plus 5,14 cm de variation de hauteur sur un pas de contrôle.
- La première distribution de végétation passait sur certains carrefours. Les dégagements sont désormais communs aux deux séries de rues. La reprise de dix itinéraires dont les deux rues ferrées, la bascule et la gare donne 33/33. Seize vues de jour, dont trois en vol, donnent 49/49. Au couchant deux sondes partaient 1,82 et 2,84 m sous la pente. Après repositionnement, quatorze vues en marche donnent 46/46. Il reste des talus très dégagés et des pans de soutènement à relire sur les vues d'ensemble.


### Les deux étages du Blink & Brink

Les essais se font sur la copie de raccord du 005 avec le 004. Les cadres et les parcours sont à hauteur de joueur. Les montées sont essayées dans les deux sens. La relecture complète la capsule par une recherche de triangles visibles dans les passages libres.

- [Rue](../../outils/plateau/karluin_ruelle.py), [terrasse](../../outils/plateau/karluin_rebord.py), [auberge](../../outils/plateau/karluin_auberge.py), [restaurant](../../outils/plateau/karluin_banquet.py), [chambre](../../outils/plateau/karluin_chambre.py). Séparer marches, dessous et volumes d'appui sur le principe des [formes de collision à part sur les tuiles dans Godot](https://docs.godotengine.org/en/stable/tutorials/3d/using_gridmaps.html). Le projet garde ses propres secteurs. Pour les festons et la courtepointe, reprendre du [tutoriel de maillage](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/arraymesh.html) l’ordre des faces et partager les points de la lisière avec la surface. Les volumes restent éditables dans les cinq sources Blender.
- Le [brouillard volumétrique](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html) dépend de la portée de l’effet et de la définition des volumes. Ici les nuages occupent la dépression sous la terrasse. Le [ciel de Godot](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/sky_shader.html) fournit la direction et les couleurs. Le [tutoriel sur la profondeur](https://docs.godotengine.org/en/stable/tutorials/shaders/advanced_postprocessing.html) sert à retrouver la position sur le rayon du regard dans [le matériau du 005](../../jeu/plateau/stratus_karluin.gdshader). La première passe laissait des strates visibles sur les côtés. Décaler l’échantillon initial sur les rayons, conserver l’arrêt sur la pierre, le garde-corps et les objets au premier plan. La stéréoscopie physique reste à examiner.
- [Gabarits](../../outils/plateau/karluin_gabarits.py) désormais étendus aux instances et à leurs rotations et échelles. Six volumes au niveau du restaurant, dont les 2,24 m de largeur et 2,149 m de hauteur examinés au travers du passage central. Sept volumes dans la chambre, dont la ligne de vue de la lunette, le palier et les deux côtés de la table basse. Au premier essai, le passage de service frôlait la cheminée. Recentrer le virage, écarter la rangée de chaises du foyer, déplacer le vase en haut de la montée et espacer les divans. La contre-vérification ne trouve plus de triangle dans les volumes étudiés. Les autres passages gardent leurs propres essais physiques.
- Refaire `--karluin --trajets --rues --voies=4,auberge,corniche,paradis,service,chambre,rue_01,rue_02,rue_17,rue_19`. Sur les dix allers-retours, **5 434,41 m**, aucun choc, aucune perte d’appui, pas vertical maximal de 4,82 cm, 33 contrôles réussis. L’essai des [départs 604, 660 à 665](../../outils/plateau/karluin_lieux.py) avec `--carte --revers --album --couchant` passe les 106 contrôles. Revues de jour et du soir, dont les dessous d’arche et les visées de la longue-vue. Les problèmes de proximité du mobilier se voient notamment de côté. Le premier retour montrait le bout de la desserte dans la colonne et la lunette dirigée sur le rideau. Après les reprises, revoir ces deux angles et les abords. La carte et les 788 secteurs se régénèrent à l’identique. Pas d’avis du propriétaire déduit de ces séries.


### Les plans intérieurs du 005

Le [générateur](../../outils/plateau/karluin_emprises.py) lit les surfaces de collision des mêmes GLB que le moteur et place les huit tables répétées avec leurs matrices du registre. Il emploie les coupes d’appui du chantier de Rovia repris au commit `963a1408` dans la copie d’essai. À 1,423 m les murs et les hautes armoires arrêtent le passage. Dans les salles meublées les coupes à 0,477, 0,756 et 0,81 m réunissent chaises, tables basses, guéridons et comptoirs. La trémie du Blink & Brink relie le restaurant à la chambre. Les limites de la chambre excluent les piles extérieures. Les pieds du joueur fixent le niveau et la position des points sur la coupe locale. Le plan du plateau garde l’implantation de la V1.

`python -B outils/plateau/karluin_emprises.py --verifier` compare le fichier par octets. Huit niveaux obtenus, deux au Blink & Brink, un au café et cinq entre le plancher des tabletiers et le palier bas. Les quatre volées y sont dans le sens montant. Vérification des 30 et 31 décembre 2026 en UTC avec la copie de raccord. Les cartes des départs 662, 663, 604, 664, 665, 643, 655 et 656 donnent 130 contrôles réussis, puis 75 sur la reprise du mobilier (662, 663, 655, 656). Contre-épreuve sur les plans 533, 573, 574 et 579 du 004, **57 contrôles réussis**. Pour ces essais, utiliser `--karluin --carte --vues=662,663,655,656` ou `--rovia --carte --vues=533,573,574,579`. Ajouter `--album` sur le bureau isolé pour contrôler visuellement les échelles.


### Gabarit sur une voie en pente

Depuis la racine, avec NumPy, lancer `python -B outils/tests/test_gabarit_trajet.py`. Quatre essais couvrent un modèle réorienté et étiré, la montée et la descente, un coin vide malgré le recouvrement des boîtes, deux largeurs et le rejet des voies impossibles. Les 18 vérifications de décor de `python -B outils/plateau/karluin_gabarits.py` ont conservé leur résultat au passage à la méthode commune.

Une voie est une suite de points de pied **X, Y vertical, Z** en mètres. Depuis un outil de `outils/plateau`, créer `test = Degagement({"lieu": points})` avec `from gabarit_trajet import Degagement`. Passer le chemin du dossier et les noms sans suffixe à `test.lire(dossier, noms)`. Pour les modèles placés par `Fabrique.pose`, donner en troisième argument le dictionnaire du registre des quartiers. Terminer par `test.verifier("lieu")`. Les sources des modèles et les volumes de contact utilisent les mêmes sept valeurs de pose que le jeu.

La hauteur par défaut est 2,079 m. Pour les contacts, le passage laisse 36,9 cm de part et d’autre de l’axe à partir de 4,2 cm du sol. Le décor visible laisse 54,2 cm par côté au-dessus de 24,5 cm pour tolérer les nez de marche. Les arguments `contact`, `visible` et `hauteur` modifient ces dimensions. Le cisaillement suit la pente entre deux paliers. Les virages restent à contrôler en marchant, tout comme les surfaces de soutien, l’ouverture des portes et la hauteur des rampes.

### 005 · Les deux entrées du dédale et la chambre de cristal

Base du 1ᵉʳ janvier 2027 sur `decors/005-karluin`. Les sources de travail sont les recettes Blender `cristal fut rempart dedale`, la V1 du 005 et le [dossier de l’étage](../../etages/005.md). Depuis la racine, en reprenant les exécutables et dépendances de [l’atelier](../../outils/README.md), les commandes PowerShell sont les suivantes.

```powershell
python -B outils/plateau/karluin_plan.py --verifier
python -B outils/plateau/karluin_carte.py --verifier
& $blender --background --threads 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/karluin_blender.py -- . cristal fut
& $blender --background --threads 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/karluin_blender.py -- . rempart dedale
python -B outils/tests/test_gabarit_trajet.py
python -B outils/plateau/karluin_cristal_plan.py
python -B outils/plateau/controle_cristal_005.py
& $godot --headless --path jeu --audio-driver Dummy --xr-mode off --import
python -B outils/horunka/controle_isole.py $godot $sortie --projet jeu --delai 1200 -- --karluin --cristal --carte
```

Donner un dossier vide distinct à chaque essai. Après modification du tracé, relancer les deux premières commandes sans `--verifier` avant la fabrication. La ligne des pieds sert au plan, à la mesure des longueurs et au contrôle par triangles. La marche dans le moteur reste libre de prendre ou de perdre appui.

| Contrôle | Constat |
|---|---|
| Terrain | 788 secteurs. 40 457 joints, 53 482 sondes et 11 236,91 m du tracé central vérifiés. La régénération retrouve le terrain, les 40 981 sommets de bord, les données du plan et la carte à l’octet près. Les derniers mètres de chaque accès s’arrêtent devant les battants. |
| Gabarit | 343 tronçons dans le fût et 168 au-dehors. Les deux premiers défauts concernaient l’entrée latérale sur un nez de marche et l’approche du colimaçon. Après correction, 406 286 triangles dans la tour et 6 699 263 dans les décors du dédale et du rempart, sans contact avec les volumes testés. |
| `--karluin --cristal --epreuves` | 83 contrôles réussis, avec reprise à chaque volée testée. |
| `--karluin --cristal --carte` | 49 contrôles réussis. Les deux allers et les deux retours passent sans choc, perte d’appui ni reprise. L’écart vertical maximal au palier est 6,7 cm. Les directions au retour sont contrôlées à la fois sur le cap et l’inclinaison. Le premier essai comparait le cap seul à la projection d’un regard incliné. |
| `--karluin --porte` | 13 contrôles réussis, avec le retour par le 004. |
| `--karluin --vues=616,617,618,619,620,621 --carte --revers` | 59 contrôles réussis après correction de la cote du chemin devant les coupoles. |
| `--karluin --trajets --voies=prises,terrasse_du_ciel,dedale` | 12 contrôles réussis. La voie basse depuis le dernier tournant avant les coupoles mesure 1 317 m à l’aller. |

Les recettes s’inscrivent dans le registre commun des ensembles par `ateliers_005.SCENES_005`. Un appel à la fabrication n’a plus à modifier ce registre à la volée. Pour un parcours en hauteur, transmettre à `gabarit_trajet.Degagement` des polylignes nommées en (est, hauteur du pied, sud). Le même contrôle lit les volumes placés à la main et ceux répétés par le registre. Il complète la marche en détectant aussi les triangles décoratifs qui entrent dans le passage.

Les [formes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) ont guidé la séparation des marches visibles et des contacts continus. Les [ombrages spatiaux](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) servent à ramener le regard dans le repère du cristal. Les [plages de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) et les [lots de modèles](https://docs.godotengine.org/en/stable/tutorials/3d/using_multi_mesh_instance.html) permettent de séparer les sept portions de rempart et de répartir les 1 175 travées dans les cellules existantes. Les treize murs courbes et leurs refends sont découpés en 186 parois, soit environ 13,94 km. Les moulures sont chargées à proximité. Les grandes masses gardent la portée demandée au jeu.

La revue à hauteur d’œil a conduit à avancer les deux huisseries devant le soubassement, décaler le regard du belvédère, éclairer le pont et mieux cadrer le fût. Les quatre vues extérieures corrigées passent 19 contrôles. Les dix vues du pont au dernier palier en passent 38. La marche au sommet reste visible de chaque côté de la spirale. Le traitement des terrains nus, de l’horizon au belvédère et des abords reste à poursuivre.

Le contrôle du dernier palier entre directement par le 311. Il ne valide pas le franchissement réel depuis le 006. Les essais PC en atelier ne valident ni le casque physique, ni les performances Ultra ou Max, ni l’appréciation du joueur.

### 005 · Réserver les noms à l’export

Une maquette séparée du marché de Karluin employait `halles.glb`, déjà occupé dans le jeu par les cinq halles de Mananarena. L’essai a permis de changer ce nom avant fabrication sur la branche et de garder le modèle de la mine intact.

Dans une fabrique de quartier, appeler `garde_lots.reserver(racine, plateau, nom, lots, modeles=banques)` avant le premier enregistrement. L’argument `modeles` reçoit les banques déclarées par la recette. Un essai de fabrication des maisons de Shiyaya a révélé que la liste des poses pouvait être complète alors que les modèles n’avaient pas été ajoutés aux volumes à exporter. Le cinquième test ci-dessous intercepte cet oubli avant l’écriture et accepte une recette qui ne fait que placer des modèles existants. Conserver la liste rendue dans `exports`, comme le fait la fabrique de `karluin_pierre.py`. Aucun import de Blender n’est requis pour tester la réservation. Une scène peut emprunter les modèles d’une autre pour ses propres poses. Elle ne peut pas se les attribuer à l’export. La comparaison ignore la casse. Cette vérification protège les noms dans la copie de travail, elle ne sérialise pas deux écritures concurrentes du registre. Garder une seule fabrication à la fois par dossier.

```powershell
python -B outils/tests/test_garde_lots.py
python -B outils/plateau/controle_quartiers_005.py
```

Le premier essai reproduit le conflit, le réexport légitime, la réutilisation de poses et la collision de noms avant import. Quatre essais passés. Le second contrôle chaque recette, sa source Blender, les volumes et modèles employés par le jeu, les contacts de série, les cellules et les transformations. Il réutilise les lectures du 004 dans `verifier_quartiers.py`. L’audit porte sur les en-têtes et les poses. Le contrôle par triangles et la marche restent nécessaires.

Les anciennes recettes ne sont pas toutes réexportées pour enrichir le registre. Leurs lots de terrain restent connus. Leurs modèles déjà présents sur disque sont réservés face à une nouvelle recette. L’attribution individuelle des anciens modèles progresse au fil des réexports.

### 005 · Les deux côtés du marché et les marches du guet

**Fabrication.** La [V1 du 005](../cartes/005-v1/README.md) fixe les rues. Le témoin japonais [L001](../cartes/005-v1/donnees/lectures.csv#L2) situe la grande rue désertée après la fête. La répartition des ateliers, la structure du dais, le motif des fruits et les cinq volées appartiennent à cette proposition. Le [travail par groupes](https://docs.godotengine.org/en/stable/tutorials/3d/using_multi_mesh_instance.html) a servi à distribuer les façades, pots, comptoirs et textiles existants dans les cellules du marché. Les [lumières de proximité](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) restent limitées aux abords. La [construction des faces](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/surfacetool.html) et la [lecture des coordonnées secondaires](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) guident les coutures et les pans de toile. Les [formes de contact](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) suivent le nu des pierres et la pente des marches.

```powershell
python -B outils/plateau/karluin_lieux.py
& $blender --background --threads 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/karluin_blender.py -- . marche guet
python -B outils/plateau/controle_quartiers_005.py
python -B outils/plateau/karluin_gabarits.py
python -B outils/plateau/karluin_emprises.py --verifier
& $godot --headless --path jeu --audio-driver Dummy --xr-mode off --import
python -B outils/horunka/controle_isole.py $godot $sortie --projet jeu --delai 1200 -- --karluin --trajets --voies=gradins,etals,fruits,cuirs,teintures,loges
```

**Contrôles du 1ᵉʳ janvier 2027.** Les deux nouvelles recettes portent le relevé à 37 sources, 115 banques et 32 313 placements. Réutiliser les modèles du mobilier et des toiles évite de les exporter à chaque modification des allées. Le contrôle par triangles a repéré le pied d’une colonne dans la première approche du guet. Une fois le virage déplacé, les 82 tronçons sont libres sur 4 556 792 triangles. Cinq coupes de palier extraites des contacts portent le total local à treize. La rue garde son plan de surface.

- La commande courte couvre douze traversées et 21 contrôles réussis. En ajoutant les rues contiguës, la route du château et les boutiques du centre, 102 contrôles réussis sur 66 trajets, soit 18 636 m cumulés. Aucun choc, perte d’appui ou rattrapage. Le plus grand pas vertical est inférieur à 4 cm.
- `--karluin --vues=602,603,666,667 --carte --revers` couvre les quatre départs, la carte, les coupes, les trois échelles et la reprise de halte. Les 51 contrôles passent après ajout des cinq paliers. Le contrôle par triangles, les 21 contrôles à pied proches et les 51 contrôles de carte ont été rejoués après la retouche du guet.

**Revue du guet.** La [composition promotionnelle d’Aniplex, 2 juillet 2022](https://www.aniplex.co.jp/lineup/sao-p2/news/detail/SYS/CONTENTS/675afcdb-cc05-44a3-ac48-5f4783ecb29e/w709) est en hauteur et de nuit. Au 666, l’escalier borde le mur aux fenêtres verticales, les feuilles retombent sur les pierres, les agrumes sont visibles au premier plan et les baies du quartier éclairent la vue plongeante. L’axe de la ville, le dais à coupoles, les lanternes et le dessin des toiles sont originaux. Les créneaux au-dessus de la loge se lisent de plus loin. La capture du couchant est plus chaude et plus claire que l’affiche. Aucun personnage ni feu d’artifice permanent. L’adresse de l’escalier reste une hypothèse. La première vue du 667 butait sur le mur du guet. Le déplacement du 667 entre l’oranger et l’auvent donne sur les fruits, avec les piles de la terrasse de l’auberge à l’ouest. Des agrumes du dernier parapet semblaient sans attache. Une branche palissée, des montants et des queues de fruits suivent maintenant les assises. Les deux repères corrigés, face, côtés et revers au couchant, passent 17 contrôles. Les douze visées de jour à l’intérieur des halles, sous les tentes et sur les ruelles en passent 40. Les feuillages à contre-jour et la répétition des toits en fond de ville demandent encore une passe avec les îlots voisins.

### 005 · Nuages au pied des murailles

Le [dossier du 005](../../etages/005.md) place une ouverture sur le ciel gris-bleu à l’est. La nappe sous le rebord et la perspective entre les murs sont des propositions. Le même volume de bruit qu’à l’auberge occupe désormais le dehors du cercle à 4 840 m. Le rayon de chaque œil rencontre le relief des nuages dans le repère du monde. Sa profondeur s’arrête à la première pierre. Le couchant reste visible de l’autre côté du plateau. Les échantillons conservent le budget du profil choisi.

Le [tutoriel sur la profondeur et le rejet hors champ](https://docs.godotengine.org/en/stable/tutorials/shaders/advanced_postprocessing.html) a servi à placer la face support près du regard quand elle est active. Aucun fichier de texture supplémentaire. Deux emplacements vérifiables en atelier, avec un dossier isolé neuf par exécution.

```powershell
python -B outils/horunka/controle_isole.py $godot $sortie --projet jeu -- --karluin --vues=619,604 --revers --carte
```

Le 1ᵉʳ janvier, les itinéraires vers les deux portes (`--trajets --voies=0,10`) passent huit contrôles, à l’aller et au retour. Pour les deux bords, 31 contrôles sans écran avec les cartes. Les premières vues d’essai couvrent le belvédère, l’auberge et le pavillon au couchant, puis huit visées de jour à l’est. L’axe initial du 619 laissait trop de place au sol et au parapet. Le nouveau départ approche de la rambarde pour voir la mer de nuages à côté du fanal. Les nouvelles vues de jour du 619 et du 604 dans les quatre directions passent 17 contrôles. Les nuages se lisent par la trouée du rempart. Les battants, la terrasse et le restaurant de l’auberge restent visibles au retour. Les trois visées finales au couchant passent 15 contrôles. Depuis le pavillon, les masses de la ville à l’horizon restent à renforcer. Ces vérifications sur écran ne mesurent pas la restitution dans un casque.

### Contrôler le sommet d’un lot pendant la marche simulée

Lors d’une passe de `gabarit_trajet.Degagement`, la boîte de chaque bloc de triangles sert déjà à éviter des intersections inutiles. Le sommet se relève lors de ce passage, y compris pour les objets loin du chemin. La pose tient compte de l’échelle et du décalage. Si l’objet est basculé, la cote maximale se mesure sur les sommets transformés. Après `test.lire(...)`, l’appel facultatif `test.sous_dalle(hauteur)` renvoie la cote ou signale le premier maximum au-dessus de la limite. La hauteur dépend de la zone. Exclure les volumes qui traversent la dalle par conception.

```powershell
python -B outils/tests/test_gabarit_trajet.py
python -B outils/plateau/controle_cristal_005.py
```

Le 1ᵉʳ janvier, six essais de méthode passent, dont une pointe hors du sentier et un bloc tourné. Même résultat pour les passages existants du 005, soit 343 et 168 tronçons. La première maquette du vieux château montait à 111,63 m aux herses et 110,55 m à l’enceinte pour une dalle à 108,44 m. Le réglage des flèches ramène le maximum à 105,614 m sur ces lots. La méthode évite de relire les triangles pour ce contrôle.

### Volées communes aux marches et aux cartes du 005

Les coupes n’ont besoin que de la cote basse, de la cote haute, des deux positions et de la largeur. Dans [profil_volees.py](../../outils/plateau/profil_volees.py), `profil(debut, fin, marches, largeur, repos)` répartit le giron dans le plan après déduction des repos. Les points sont exprimés en mètres est, altitude, sud. `points(volees)` redonne les arêtes du trajet en montée ou en descente, `volee.coupe()` garde toujours l’ordre bas–haut attendu par `niveaux_plan.batiment`. Les nombres de marches peuvent différer par volée. Le contrôle `python -B -m unittest discover -s outils/tests -p "test_profil_volees.py"` vérifie les repos en diagonale, la descente, les arêtes communes et le rejet des profils impossibles. Quatre essais réussis. Les seuils de pente du lieu et le contrôle en jeu restent à la charge de la recette.

### 005 · Les deux jardins, la loge et les caves du vieux château

Le plan initial réserve le point du château et l’entrée du sous-sol. Le chantier lit les coordonnées du relevé et utilise le même [profil de volée](../../outils/plateau/profil_volees.py) pour répartir les marches à giron constant, réserver la longueur de chaque palier et remettre les extrémités dans l’ordre bas–haut des cartes. Le [contrôle de secteur](../../outils/plateau/karluin_gabarit_site.py) ajoute aux GLB locaux les exemplaires placés dans le registre, y compris les banques réemployées d’un quartier voisin. La [patine des lices](../../outils/plateau/karluin_lichen.py) peut aussi couvrir les murs d’un autre site sans répéter ses lacunes à l’identique. Les choix de couleur, de voûte, de limon et de garde-corps restent dans la fabrique locale. Les 148 marches de la loge gagnent 26,64 m. La descente en compte 64 puis deux fois 28, de 49 à 28,408 m.

Les [exemples d’occlusion de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html) ont servi à interposer des piles et des tympans pleins entre les salles. Pas de calcul d’occlusion précuit. Les [plages de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) servent à séparer les silhouettes lointaines des ferrures, feuillages et joints de proximité. Les [limites du rendu par MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) motivent le découpage des vergers et du mobilier en cellules du registre. Les deux salles enterrées gardent leur portée propre.

```powershell
python -B -m unittest discover -s outils/tests -p "test_profil_volees.py"
python -B outils/plateau/karluin_lieux.py
& $blender --background --threads 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/karluin_blender.py -- . fonte courtine
& $blender --background --threads 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/karluin_blender.py -- . donjon preau barbacane
python -B outils/plateau/karluin_emprises.py
python -B outils/plateau/karluin_emprises.py --verifier
python -B outils/plateau/controle_chateau_005.py
python -B outils/plateau/controle_quartiers_005.py
```

Après import, les [contrôles isolés](../../outils/README.md#essais-windows-en-arrière-plan) prennent `--karluin --vues=608,668,669,670,671,672,673 --carte --revers` pour le plan, les trois échelles et les retours, puis `--karluin --trajets --voies=5,9,herse,loge_haute,est_ouest,clefs,cloche,aula,carillon,miroirs` pour la marche aller-retour. Pour la contre-revue, ajouter `--album` aux vues en séries courtes et conserver les quatre directions. La surface et les caves se contrôlent séparément.

Le 1ᵉʳ janvier, les 79 contrôles des sept départs, dont les six nouvelles coupes, passent. La contre-revue du jeu a relevé un reflet de maison dans les vitraux de la galerie, une entretoise sans appui et une rosace de façade reportée au sol par erreur. Les vues des caves (51 contrôles) et celles des quatre départs extérieurs (72) ont été reprises après correction. La marche et le contrôle de gabarit ont aussi conduit à dégager les deux jardins et à abaisser deux flèches. Le point culminant est à 105,614 m pour une dalle à 108,44 m. La vérification finale porte sur 2 752 085 triangles et 97 tronçons. 42 scènes, 124 banques et 32 941 poses au registre du plateau.

Avant la dernière reprise des abords, les dix parcours aller-retour totalisaient 16 948,97 m sans choc, perte d’appui ou repositionnement. Après reprise des lices, les huit parcours locaux rejoués dans les deux sens totalisent 2 269,31 m avec un pas vertical maximal de 39,59 mm, sans choc, perte d’appui ou repositionnement (27 contrôles). La vue depuis la herse montre encore le terrain nu au-delà des lices. Ces essais sur PC ne valent ni avis du propriétaire ni test du casque.

### 005 · Appuis sur la pente et cellules de bord de voie

Le [calcul d’assise](../../outils/plateau/assise_sol.py) lit le relief triangulé au centre et sur un quadrillage de la semelle orientée de chaque modèle. Le pas est une borne supérieure. La plus forte cote admissible laisse le minimum de recouvrement sous le point bas. La plus faible cote évite de noyer le modèle au point haut. En cas d’incompatibilité, la place reste libre pour une autre forme. C’est un sondage aux points de la semelle. Il faut ensuite contrôler les volumes rapportés et marcher sur les deux bords.

Le 005 réutilise la [ligne du 004](../../outils/plateau/rovia_lieux.py) et les [cellules comprimées RP01](../../outils/plateau/secteurs_plan.py) des berges. Le [contrôle d’annexe](../../outils/plateau/controle_annexe.py) réemploie le lecteur de blocs et de poses du 004 sans dépendre de ses noms de banque. Il vérifie la continuité des données du fichier, la présence des modèles, l’orientation finie, l’échelle positive et les limites des cases de 76 m. Sur les essais du 1ᵉʳ janvier, les cinq cas d’assise et les trois cas d’annexe passent, y compris les ruptures de niveau, les abscisses négatives et une fin de fichier non référencée. Les [plages de visibilité de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) ont servi à distinguer la portée du gros œuvre de celle des petits reliefs et des pousses. Les réglages de plein détail du joueur restent prioritaires.

```powershell
python -B outils/tests/test_assise_sol.py
python -B outils/tests/test_controle_annexe.py
```

### 005 · Les deux marches sous l’eau, les bains et la place

Les [masques de détail de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) ont servi à distinguer le parement de sa couverture végétale. Sur la place moussue, les lacunes du tapis de lichen suivent les lits de pierre et les parapets par morceaux. Le feu et la couleur locale du soir sont indépendants des réglages de la carte. Pour les deux salles d’eau, la [lecture de l’écran en 3D](https://docs.godotengine.org/en/stable/tutorials/shaders/screen-reading_shaders.html) montre pourquoi une surface transparente ne peut pas compter sur la présence d’une autre dans la couleur opaque. Les anneaux de bronze et les pierres affleurent réellement. Les filets des robinets et de la vasque partagent le même [profil de chute](../../outils/plateau/karluin_chute.py). La seconde ordonnée de texture du lot d’eau distingue ciel ouvert, réserve sous roche et filets. Les [sorties de matière](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) séparent le poli et le grain du granite de l’opacité de la vapeur. Les deux becs rejoignent la cote de l’eau. Le contrôle de Shiyaya inspecte les trois surfaces transparentes du bain sans les compter comme des obstacles.

```powershell
python -B outils/plateau/karluin_lieux.py
& $blender --background --threads 2 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/karluin_blender.py -- . parvis citerne bains
python -B outils/plateau/karluin_emprises.py
python -B outils/plateau/karluin_emprises.py --verifier
python -B outils/plateau/controle_quartiers_005.py
python -B outils/plateau/karluin_parvis_plan.py
python -B outils/plateau/karluin_citerne_plan.py
python -B outils/plateau/karluin_bains_plan.py
```

Après import, compléter `--karluin` dans le [contrôle isolé](../../outils/README.md#essais-windows-en-arrière-plan) avec chacun des arguments suivants.

- `--vues=605,614,626,674,675,676 --carte --revers`
- `--trajets --rues --voies=ruines_nord,ruines_ouest,travee,foyer,margelle,angle_froid,rue_01,rue_04,rue_05,rue_07`
- `--trajets --voies=7,acces_citerne,quai_citerne,vasque,citerne_haute`
- `--trajets --voies=bains,palmes,chaises,pignon`
- En image, `--album --vues=605,614,676 --revers --carte`, puis `--album --vues=626,674,675 --revers --carte` et `--album --couchant --echantillons --point=feu,378.16,19.74,3552.37,351.76,19.81,3561.43`.

Le 1ᵉʳ janvier, les vérifications ont conduit à écarter le puits du kiosque, à dégager les deux traversées de la place et à déplacer une poterie et des feuillages autour de la citerne. La contre-revue du premier bain montrait des rides sans filet sous les becs. Les filets sont maintenant visibles des deux côtés et la seconde passe a étoffé le contour de la trémie, les canalisations et le seuil du canal. Le paramètre `couches_eau` du matériau partagé reste inactif par défaut. Seul Karluin l’active pour ses toits et ses jets. Le 006 conserve le traitement de ses rives.

Les gabarits de la place, de la réserve et des bains couvrent respectivement 29, 41 et 36 tronçons. 45 sources, 132 banques de modèles, 33 120 poses, 76 départs et 24 coupes dans le registre du 005. Sur PC, les six départs passent 75 contrôles de pose, de vue de retour, de halte et de carte. Vingt trajets à Karluin et dix-huit autour des pièces d’eau, dans les deux sens, donnent 10 666,05 m au cumul des deux séries. Aucun choc, aucune perte d’appui ni reprise. Le plus grand pas vertical mesuré est de 3,82 cm. Contre-revue des captures à hauteur d’œil, dans l’escalier, au bord et dans l’eau. La reprise des becs et celle de la citerne passent 40 contrôles chacune. La place au couchant en passe 37, la vérification des deux extérieurs de jour avec la carte en passe 41. Le dos de la place donne encore sur une rue peu meublée. La sélection explicite des couches a été isolée à la clôture du lot. Vérifier de nouveau les eaux des deux étages dans la recette intégrée. Pas de mesure au casque.

## Les huit maisons de métier · 30 décembre 2026

**Décision à vérifier.** Peut-on rouvrir [une maison par façade](passages.md#les-huit-maisons-de-métier) en gardant les dimensions des meubles, les niveaux des fenêtres et les marches praticables malgré les échelles différentes des parcelles ? Lot `decors/001-interieurs` issu de `e0c0fc29`. Cible `main`. Les seuls changements côté jeu sont les seuils, les pièces, leurs données et l’éclairage des baies des intérieurs du 001. Le banc et les recettes Blender reprennent ces mêmes identifiants.

| Vérification PC | Observation |
|---|---|
| Volume au profil Équilibré | 587 contrôles sans écart. 8 seuils, 19 sols répartis dans les maisons, 11 volées, 77 repères et 145 cadrages. Les hauteurs des deux volées de chaque maison à trois niveaux sont indépendantes. |
| Jeu complet, 30 Hz de simulation, `--cadre=tout` | 1 191 contrôles sans écart sur 1 653,23 m à pied. Vérification des pages d’adresses et du changement d’onglet, entrée, mini-carte, parcours aller-retour, reprise après le vol, sortie et restitution du secteur. |
| Forward+ Équilibré en 1 280 × 720 | Façades, vues depuis chaque seuil, arrière et côtés des volumes, plans et détails à hauteur des yeux. Contre-épreuve nocturne sans lanterne portative à la librairie et chez le dinandier. |
| Contrôle court commun avec les plans | 202 vérifications sans écart. |

**Corrections après examen.** Le soleil du planétaire masquait les montures. Le recul et la luminance ont changé. La cuisson, les tresses et les parois nues du fournil ont été reprises. Le volet du drapier occultait les tissus du balcon. Le tour du potier était hors champ dans la vue de l’argile. Dans la librairie, l’appui de la table basse était perpendiculaire au plateau. Chez le primeur, le nouveau pot imposait un détour que le premier parcours coupait. Le cuivre a retrouvé ses reflets et les lanternes suspendues leurs couleurs. À l’échoppe d’épices, le premier essai groupé a rencontré une impasse entre l’estrade et le pied de l’escalier. En raccourcissant le support et en le rapprochant de la façade, on passe de 0,24 à 1,17 m libres entre les deux emprises. Le trajet d’essai emprunte le passage ainsi rouvert.

**Portée.** Le rapprochement porte ici sur la vitrine existante et son revers. Les plans fournis ne documentent pas l’intérieur de ces huit maisons. Les distances cumulent les deux sens et les reprises d’allée. Le pas de simulation ne mesure pas les performances. Aucun essai physique au casque ni mesure Ultra ou Max. Validation du propriétaire à venir sur ces pièces. La 0.7.0 installée reste antérieure à ces travaux.

## Armurerie et magasin d’occasion · 30 décembre 2026

**Décision à vérifier.** Les [deux devantures du 001](passages.md#armurerie-des-petites-rues) doivent rester reconnaissables depuis la rue et depuis le comptoir. Conserver une allée traversante dans la brocante et une vue oblique dégagée sur les armes croisées. Lot `decors/001-interieurs` issu de `41fb65bb`. Changements limités au 001, à ses outils, à ses banques de porches et à sa documentation. Les modèles se refont avec [les commandes des intérieurs](../../outils/README.md#ouvrir-un-intérieur-du-001).

| Contrôle PC | Observation |
|---|---|
| Banc des deux commerces en Équilibré | 232 contrôles sans écart. Appuis des 19 repères et des 59 cadrages, rampes, banques, séries et réglages de pivots |
| Jeu complet à 30 Hz de simulation, `--lieu=armurerie,occasion --cadre=tout` | 357 contrôles sans écart. 253,68 m à pied dans l’armurerie puis deux sens sous l’horloge et deux niveaux du magasin pour 630,60 m cumulés. Trois portes, plans, mini-carte, mouvements de caméra, reprise de la marche et libération |
| Rendu Forward+ en 1 280 × 720, profil Équilibré | Rue, arrivée, revers, deux vues depuis la galerie, objets proches. Deux prises du cadran au même point au crépuscule, lanterne éteinte. Les aiguilles avancent à des vitesses différentes, le poids change de côté et les deux roues voisines tournent en sens opposés |
| Contrôle court commun avec les plans | 202 vérifications sans écart |

**Corrections.** Les flammes saturées ont été reprises et les braises séparées. La poutre qui traversait l’écu depuis la galerie est cintrée. Le parcours d’essai finit son virage sur le palier. Le volume de la hotte est repris dans la sellerie, équipée de peaux plissées et d’outils sur les tables. Dans l’autre boutique, les tapis ont reculé pour dégager le virage, l’éclairage a baissé au droit de la porte et l’axe d’une vue sur les poteries s’écarte du poteau. Les deux compositions prolongent le bâti du jeu. Sans cadrage intérieur fourni, aucune correspondance exacte avec un plan de l’animé n’est revendiquée.

**Limites.** La fréquence fixée sert au déplacement reproductible. Elle ne donne aucune cadence réelle. Ni essai physique au casque, ni mesure Max, ni validation du propriétaire sur ces intérieurs. La 0.7.0 distribuée n’inclut pas ce lot.

## Auberge de la Cité du Départ · 30 décembre 2026

**But.** Donner de la profondeur à la [façade au croissant](passages.md#auberge-de-la-cité-du-départ) sans laisser les trois niveaux se confondre. Il n’existe pas de vue d’animé attribuée à ces chambres dans le corpus consulté. Le point de comparaison est ici la façade dans la rue et la lecture du même axe de l’autre côté du vitrage. Le hall, les usages des chambres et la verrière relèvent de la création.

**Problèmes observés et reprises.** La première version ne montrait que les maisons derrière le balcon. La venelle, la chaussée et les arbres manquaient. La nouvelle vue utilise les mêmes données de bâtiments, les deux masques de terrain et les plantations du plateau. Les matériaux discrets étaient interpolés sur le grand sol, d’où des stries alternant bois, herbe et pierre à l’horizon. L’indice est maintenant constant par triangle. L’examen de près a aussi fait déplacer la tablette qui masquait les clés, redimensionner le fourneau et reprendre les sièges du buffet. La lumière de la verrière reprend le quadrillage et les anneaux du lustre. Les projections des fenêtres et les ombres d’arbres sont des approximations locales. Le contrôle final inclut le journal des erreurs de compilation de la carte graphique.

| Contrôle sur PC | Résultat |
|---|---|
| [Pièce isolée](../../outils/plateau/controle_interieurs_001.gd), profil Équilibré | 126 contrôles, aucun écart. Deux volées, 17 repères, 34 vues et intégration des deux banques |
| [Jeu complet](../../outils/plateau/verifier_acces_001.gd), fréquence de simulation fixée à 30 Hz | 195 contrôles, aucun écart. 652,83 m à pied, les huit chambres à l’aller et au retour, plan, vol, retour au sol et libération |
| Godot 4.8, Forward+, GTX 1070, Équilibré, 1 280 × 720 | 38 vues dans le jeu, dont la rue, l’arrivée et le plan. Relecture de six vues au crépuscule sans lanterne |
| [Source de fabrication](../../outils/plateau/interieur_auberge.py) | 66 formes réutilisées pour 330 poses. 33 013 644 octets de volumes et 21 740 716 octets de séries. Une seule source Blender |

Les 30 Hz servent à la reproductibilité de la marche. Le débit réel, Ultra et le casque physique ne sont pas mesurés. Au-delà des fenêtres, les arbres sont repris dans un rayon de 191 m et le sol est tangent au seuil. Les maillages de l’horizon restent plus simples que dans la rue. Cette passe n’ajoute aucune distribution.

## La ferme et ses dépendances · 30 décembre 2026

**Décision.** Conserver [les trois bâtiments sur leur cour](passages.md#ferme-à-lest-de-tolbana) et charger chaque maison au seuil. Les volumes, les ouvertures et les accessoires de la ferme ont été examinés dans Godot 4.8 sur PC, profil Équilibré à 1 280 × 720 sur GTX 1070. La vérification s’appuie sur les indications du roman. Le dossier du premier plateau contient 57 images à cette date, sans cadrage de ces intérieurs. Aucune concordance d’image n’est revendiquée.

| Vérification | Résultat et correction |
|---|---|
| Cuisine et étage | Le pavage de la cour débordait sous la table à pain. On l’exclut désormais de l’emprise de la maison. La table de tissage bloquait le passage à la réserve. Le décalage met l’ouverture en face de l’allée. Fermeture des jours sous les pans du toit. |
| Fenêtre et bain | Un fruitier occultait l’écurie. L’arbre a changé de position sur la cour et dans le champ depuis le séjour. Les reflets formaient des traits verticaux sur la brique du bain. La projection suit maintenant la face. Vérification du bec, de la cuve, de l’évacuation et de la vue depuis la partie sèche. Six vues complémentaires au soir, lanterne de main éteinte. |
| Charpente, sellerie et appuis | Un coffre gênait l’accès à l’escalier du fenil et un entrait coupait le regard à l’étage. Déplacement du coffre et relèvement de l’entrait. Contrôle du cuir, des brides, des outils, des stalles et des ombres des barreaux. |
| Cadres et plans | 41 cadres, 25 repères et deux volées. Sur les trois bâtiments, le contrôle du seul appui et de la tête laissait passer cinq cadrages trop proches des meubles et un repère dans le foin. Repositionnement puis 160 contrôles sans écart. Au palais, dans la salle blanche et dans l’église, cinq repères sont passés de l’objet à la place du visiteur. Sur une pente, le point de contact de la capsule est tangent au plan incliné. 308 vérifications locales sans écart sur les six lieux. |
| Jeu | 307 contrôles sans écart et 441,37 m à pied sur la ferme. Les six lieux réunis donnent 639 contrôles sans écart et 1 687,18 m de marche. Entrées depuis le plateau, itinéraires d’essai aller et retour, plan, changement de page, mini-carte, lanterne et libération par la porte et par la carte. |
| Taille sur disque | Modèles intérieurs de 39,55 Mo pour le logis, 7,35 Mo pour la grange et 10,83 Mo pour l’écurie. Le fond commun des fenêtres pèse 6,28 Mo et est distinct des trois seuils. Ces tailles mesurent les GLB du projet, aucune cadence n’en est déduite. |

**Reprise.** Voir les [commandes et les outils communs](../../outils/README.md#ouvrir-un-intérieur-du-001). La matière des vues au-delà des ouvertures et le ciel filtré restent une approximation du lointain. Les courtes marches n’évaluent ni le casque physique, ni les profils extrêmes, ni un export Windows. Les mesures portent sur les sources postérieures à la 0.7.0.

## Église du district est 7 · 30 décembre 2026

**Décision.** Conserver le réfectoire et le salon de thé dans leur secteur, ajouter la nef et le logis de l’autre côté du vestibule. Le [parcours et ses sources](passages.md#église-du-district-est-7) distinguent les trois plans fournis des pièces interprétées. Après comparaison des plans à gauche et du jeu à droite, le pignon, les allées entre les tables et le petit service gardent leur composition. Les feuillages de part et d’autre du parvis sont moins denses à moyenne hauteur, les montants des chaises sont plus nets et le bois du salon moins sombre. Aucun occupant n’est représenté.

| Contrôle sur PC | Résultat et correction |
|---|---|
| Comparaison en Équilibré à 1 280 × 720, GTX 1070 | `rosaces`, `nappeHaut`, `nappe` et `the` sur le plateau. Dans l’église, examen de vingt cadres de la nef à l’écritoire. Contrôle du plan et des seuils dans le jeu, 149 vérifications sans écart. Six cadres complémentaires au soir après avoir déplacé un tableau que masquait un poteau. |
| Accès et dégagements | La chambre des roses empiétait sur la trémie, malgré des points de vue tous utilisables. Reprise des cloisons et du mobilier. Le banc local suit maintenant le gabarit du joueur sur chaque volée. 44 contrôles sur le modèle final. Le trajet en jeu valide 183 contrôles, dont 510,18 m de marche cumulée, montée et retour, porte de jardin, réfectoire, plan, vol et retour au sol. Aucun écart relevé. |
| Lecture à courte distance | Premier contrôle du livre et des fleurs en défaut, le support et les objets appartenaient à des repères distincts. Correction du repère, reprise du drapé, des feuillets et de l’ombre de contact. Sur les petites fleurs, un point surexposé à distance disparaissait sans halo. Le bornage des couleurs interpolées avant la racine carrée a permis de garder le halo. Le test sans lanterne seule ne corrigeait pas ce défaut. |
| Partage des répétitions | À contenu égal, 81 514 256 puis 43 705 408 octets de GLB avec les premiers modèles partagés. Après ajout des tentures, rosaces de tissu, tableaux, serrures et enluminures, 46 927 688 octets, 20 formes partagées et 170 occurrences. Le fichier contient 452 112 triangles uniques, soit 816 020 après restitution de toutes les poses, appuis compris. C’est un comptage géométrique hors ligne. Il ne donne ni les triangles affichés à une image donnée ni les performances du GPU. |

Les [lumières locales de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) apportent le reflet du feu sur les surfaces voisines. Le [plafond HDR du halo](https://docs.godotengine.org/en/stable/classes/class_environment.html#class-environment-property-glow-hdr-luminance-cap) limite l’étalement autour des vitraux. Pour garder les travées occultables indépendamment, l’atelier partage le maillage entre des instances distinctes, en tenant compte des [limites de visibilité des groupes MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html). [Commandes de reproduction](../../outils/README.md#ouvrir-un-intérieur-du-001).

Validation interne sur la copie de travail, hors de la distribution 0.7.0. Les vues de la nef et des chambres sont une interprétation du texte. Leur correspondance à un plan de l’animé, le casque physique, les performances Ultra et Max et l’avis du propriétaire sur ces nouveaux volumes ne sont pas établis.

## Relecture du palais et des douves · 1er janvier 2027

**But.** Une marche peut avoir le bon nombre de degrés sans retrouver la perspective du plan. Distinguer trois contrôles. Vérifier la géométrie après export, la convergence des deux rives puis l’image réellement vue en jeu.

**Géométrie.** Les attaches circulaires du palais reprennent le [serti en onglet](../../outils/horunka/sertis.py). Le [contrôle des surfaces](../../outils/plateau/surfaces.py) porte sur les 35 GLB associés aux 26 lieux de `jeu/monde/interieurs_001.json`, banques de série incluses, en dehors du circuit des maisons ordinaires. L’état initial comptait 4 160 triangles sans aire et 2 465 répétitions. La correction concerne entre autres les arêtes d’ornements, les fonds de meubles et les raccords de pétales. Les modèles déjà corrigés dans `fc75dc20` sont conservés. Après nouvelle fabrication du hall et des douves, aucun des deux défauts sur les 1 146 maillages relus. Le contrôle par maillage ne détecte pas à lui seul un objet à peine détaché du mur ni deux surfaces proches de profondeur différente.

**Cadrage.** Pour [la montée vue du palier, épisode 12 à 07 min 40 s](https://github.com/goldaj/aincrad-visual-references/blob/62952eba8d7ef7f585f09bcc76d1c2ab07ed2a54/etages/001/anime/AJ12-0460000-palais-souterrain-escalier.jpg), la lecture manuelle à 554 pixels de largeur situe les deux rives vers 264 et 383 au bord supérieur, puis 1 et 548 à l’ordonnée 285. Projeter les droites du bord des marches entre `(x, −3,40, −23)` et `(x, −12,92, −43,16)`, pour x de 36,60 puis 27,40 m, à l’aide du regard `escalier` et de son champ vertical. La première pose donnait 161 et 484 en haut, −101 et 628 en bas. La nouvelle donne 264 et 383, puis 1 et 548 après arrondi. Ces nombres portent sur les droites idéales, avant relief des pierres et masquage par les rives. Le repère sert à juger une perspective. Il ne valide ni une dimension canonique ni la qualité du rendu.

Lancer `python -B outils/plateau/controle_rives.py` depuis la racine. Le [contrôle](../../outils/plateau/controle_rives.py) relit la deuxième volée, le regard et le GLB. Avant correction, l’écart maximal atteint 102,71 px. Après correction, il reste 0,37 px pour une tolérance de 5 px. Les sept sondes atteignent la géométrie des marches après exclusion des appuis physiques invisibles. Pour une nouvelle volée, passer un relevé JSON avec `--releve` sur le modèle de `DOUVES`. Mesurer au moins deux largeurs à différentes hauteurs et choisir des points de contrôle à l’intérieur des marches. Vérifier visuellement les lumières, les ornements mobiles, les éléments instanciés à part et les transparences.

**Méthode.** Le [guide Godot sur les matériaux projetés](https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html) a servi à distinguer le détail de surface du volume porteur. Les [limites des effets d’écran](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html) motivent le calcul du reflet de la baie avec les dimensions de la pièce. Les deux approches évitent de plaquer la référence sur le décor.

**Détail vu d’en bas.** Le premier essai sous les arcs a révélé des pointes claires. Les joints de retour montaient suivant un cercle au lieu de l’ellipse des claveaux. Désormais une seule fonction donne les trois profils. La rubrique facultative `sommets` du relevé vérifie aussi la hauteur maximale d’un matériau dans un maillage. Dans `Voûtes_0`, le grès des doubleaux atteint −2,063 m dans le repère du lieu. Les [bornes de la salle blanche](https://github.com/goldaj/aincrad-visual-references/blob/62952eba8d7ef7f585f09bcc76d1c2ab07ed2a54/etages/001/anime/AJ12-0825000-palais-seuil-pierres-gravees.jpg) de l’épisode 12 à 13 min 45 s se distinguent par leur assise, la pente de leur pointe érodée et la direction des éclats. Le décalage se retrouve sur le plan des appuis. Le point de vue `veines` montre le bloc par l’angle opposé afin d’écarter le reflet de la porte hors champ sans rouler la caméra.

**Marche et remise en place.** Les contrôles sans écran de la place et des plans (202) servent de témoin sur cette copie. L’essai des intérieurs a réussi ses 150 contrôles. Le [parcours aux seuils](../../outils/plateau/verifier_acces_001.gd) a couvert 149,12 m dans le hall et 586,51 m sous les douves, avec 111 contrôles cumulés. Après déplacement des deux bornes, la traversée des douves et le retour ont repassé 66 contrôles sur la même distance. Les volées, le tracé, les salles et les accès restent inchangés.

**Contre-revue du 001.** Profil Équilibré sous Godot 4.8, 1 280 × 720, bureau isolé, sans son. Dans le hall, les six prises de vue de face, de biais et au revers (31 contrôles) gardent la ligne d’inscriptions lisible et le double reflet des montants. Dans le souterrain, comparer côte à côte les neuf regards associés aux plans AJ12, puis les marches et les deux sens de la chambre à hauteur d’œil. La recherche d’angle a écarté un point de contre-plongée contre la paroi ouest, occupé à pied. Le point retenu à 1,67 m passe la vérification d’appui. La série de douze vues (59 contrôles) a conduit à adoucir la rupture lumineuse devant la deuxième descente. Six vues affectées rejouées ensuite, 40 contrôles sans écart. La profondeur des arcades et la surface du bloc se lisent dans le rendu direct du jeu.

La correspondance la plus précise porte sur les rives et le bloc. La [vue de la voûte à 10 min 13 s](https://github.com/goldaj/aincrad-visual-references/blob/62952eba8d7ef7f585f09bcc76d1c2ab07ed2a54/etages/001/anime/AJ12-0613000-palais-voute-briques.jpg) garde un angle de doubleau plus oblique et les dalles prennent plus de lumière par endroits. Le [carrefour à 13 min 30 s](https://github.com/goldaj/aincrad-visual-references/blob/62952eba8d7ef7f585f09bcc76d1c2ab07ed2a54/etages/001/anime/AJ12-0810000-palais-couloir-porte-lumineuse.jpg) laisse ouverts les accès à la herse et à l’éboulis. La vue en hauteur n’impose aucune focale à la marche. Les cadrages de diagnostic ne font pas partie de l’interface du jeu. Reste la revue de direction lors de l’intégration. Ni validation artistique du propriétaire ni test en casque dans cette passe.

## Palais et douves du 001 · 30 décembre 2026

Travail dans les sources après la 0.7.0. Fabrication sous Blender 4.5.17 LTS avec un fil de calcul. Contrôles sous Godot 4.8, environnement de test séparé, sans charger les préférences du propriétaire. La [procédure](../../outils/README.md#ouvrir-un-intérieur-du-001) indique les commandes.

- **Accès sur PC** — Le jeu a ouvert les deux adresses depuis la carte. La capsule a marché 149,12 m dans le hall et 586,51 m sous les douves, retours inclus. Les 145 contrôles passent, dont les seuils, le plan, la mini-carte, le changement de focale en vol, le retour à pied et la libération des lieux. Le réglage de la focale reste manuel.
- **Rendu** — GTX 1070, Forward+, Équilibré, 1 280 × 720, bureau de test non affiché. La vérification courte a donné 85 contrôles sans écart. Comparaison séparée de [neuf plans de l’épisode 12](passages.md#sous-le-palais-de-fer-noir) à gauche avec les cadrages accessibles à droite. Les vues hautes se retrouvent en vol. Contrôle du hall à hauteur des yeux, des côtés, du revers et des lettres tout près. Les niveaux de texture réduisent le moiré de la frise. Les 10 000 inscriptions du décor sont distinctes. La voûte, le relief des bornes et les reflets résultent de la géométrie et des matières. Aucun plan de l’animé n’est incrusté.
- **Mesure** — Le [réglage de la perspective](../../outils/plateau/caler_regard.py) retrouve une caméra d’essai connue à moins de 0,001 pixel d’erreur quadratique sur sept points de profondeurs différentes. Cette mesure porte sur le calcul. Les proportions des œuvres, l’effet des matériaux, le contraste et les différences de mise en scène se jugent sur les images.
- **Régression** — Le contrôle court du jeu et des plans a réussi 202 vérifications avant les ajouts au palais. Deux attentes du premier essai des menus XR ne tenaient pas compte de la couche Maisons. Après correction de l’ordre attendu, les 19 contrôles ciblés passent en simulation.

Aucune mesure de fluidité généralisable à Ultra ou Max, aucun casque physique et aucune validation personnelle de ces ajouts. La 0.7.0 installée reste indépendante de cette branche. Les prises de réglage restent locales et temporaires.

## Version Windows 0.7.0

**30 décembre 2026 · [Aincrad](https://github.com/goldaj/aincrad/releases/tag/v0.7.0).** La [fusion du 001 et du 002](#fusion-des-promenades-du-001-et-du-002) est le point de départ. Le chantier `decors/003-zumfut` reprend la porte aux racines des deux côtés et prolonge la promenade jusqu’à la [porte à la barque](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/003_barque.png) de la tour sombre. Premier export à [c8f6434](https://github.com/goldaj/aincrad/commit/c8f6434f0837b15ca51fb469b95960401fde08c8), correction de fermeture à [c5e89d0](https://github.com/goldaj/aincrad/commit/c5e89d0754211e3fc31ece889fce8ecf308565b3). Le jeu ne change qu’à la sortie de l’arbre de scène avec affichage. Les volumes, les contrôles du parcours et les outils de livraison sont identiques. Godot 4.8, Blender 4.5.17, Python et [Agent Toolkit](../../PROJECT_TOOLKIT.md#scènes-3d). Les [choix et sources du décor](passages.md#la-forêt-des-trois-troncs) distinguent la lecture des œuvres du relief et de la composition retenus.

### Du pied de la première tour au sommet de la troisième

**467 contrôles réussis, retour compris.** Le [parcours continu](../../outils/README.md#essais-windows-en-arrière-plan) utilise la capsule, les collisions et les entrées du jeu Windows sans écran. Il commence devant la première tour par le repère du plan. Après ce départ, aucune halte, aucun vol, aucun voyage par la carte. La simulation suit le sol et franchit chaque palier. **E** déclenche les montées, le bouton **B** le retour par les deux portes extérieures. Les secteurs du 001 restent suspendus pendant la visite des plateaux supérieurs. Les plans et la mini-carte sont consultables sur le trajet.

| Partie mesurée à l’aller et au retour | Distance parcourue |
|---|---:|
| 20 niveaux de la tour du 001 | 16 198,214 m |
| Porte au taureau, arche d’Urbus, Taran et parvis du labyrinthe | 26 332,701 m |
| 20 niveaux du labyrinthe du 002 | 14 286,305 m |
| Porte aux racines, Zumfut, passe occidentale, Dessell et parvis de la tour sombre | 24 060,703 m |
| 20 niveaux de la tour sombre | 16 874,892 m |
| **Total des 124 tronçons mesurés** | **97 752,815 m** |

Les 120 traversées de niveaux et les quatre trajets de surface ne comptent aucun choc, aucune perte d’appui et aucune reprise automatique. Le plus grand déplacement vertical entre deux pas de simulation est de 7,01 cm. Les distances cumulent les mouvements mesurés par le personnage. Le tronçon entre la place de la Cité et la première tour est hors de ce total. La porte du 004 reste fermée. Au retour, le seuil du 001 rend le masque de collision extérieur. Le contrôle de la porte du 002, lancé séparément avec `--ascension --labyrinthe --depuis=20`, passe **40 contrôles**, dont la halte haute, la restitution du regard et le retour. Les deux processus quittent avec le code 0.

Le [lecteur des bilans](../../outils/plateau/visites_002.py) recoupe neuf témoins propres à la traversée. Leur retrait un à un, le bilan du seul dernier niveau et un arrêt forcé après un bilan correct donnent tous un refus. Le lecteur accepte le résultat complet et celui de l’ancienne ascension lorsqu’on sélectionne le bon trajet.

### Chemins et intérieurs du 003

Les cinq sorties du [générateur de terrain](../../outils/plateau/zumfut_plan.py) se reproduisent à l’octet près avec `--verifier`. Le [contrôle des ressources](../../outils/horunka/ressources.py) retrouve 1 393 secteurs, 333 926 arbres, 41 arrivées, 20 volumes de tour, 19 paliers et 96 marches de la spirale supérieure. Deux corrections ont suivi les premiers trajets. La piste au lac passe à côté du poteau. Les deux tracés latéraux de la dernière nef contournent les socles des piles.

### Onze visites sur le même export

Le premier export de la 0.7.0 termine les onze visites du 003, soit **554 contrôles réussis**. Le [lanceur](../../outils/plateau/visites_002.py) vérifie les empreintes des fichiers du jeu au départ et à l’arrivée. Les 112 mesures de déplacement avec compteur de chocs totalisent 103 836,774 m. Aucun choc, perte d’appui ou rattrapage. Certaines rues et la route de la tour figurent aussi dans d’autres essais. Ces longueurs ne s’additionnent donc pas à celles du parcours continu pour mesurer le réseau.

| Visite | Contrôles | Portée |
|---|---:|---|
| Départs | 115 | 41 appuis, plans locaux, mini-carte, vol et retour au sol, reprise depuis la Cité |
| Rues | 47 | Les quatorze rues des deux villages dans les deux sens |
| Atelier | 14 | Deux tours d’escalier, halte et descente |
| Passerelles | 16 | 777,81 m sur les deux escaliers, les ponts et la loggia avec retour au départ |
| Camp | 18 | Entrée des tentes et chemin de rive |
| Grottes | 38 | Sol couvert, deux sous-sols, deux arbres isolés |
| Crête | 14 | Faille, passe, vasques et sources |
| Anse | 60 | Rive du lac, moulin, colliers, belvédère |
| Embranchements | 25 | 19 381 sondes sur 195 branches sans défaut de passage |
| Tour sombre | 160 | Entrée depuis le parvis, vingt niveaux aller et retour et halte haute |
| Voies | 47 | 76 334,198 m pour les quatorze voies dans les deux sens |

### Fermeture après une visite illustrée

Lors des essais sur le premier export, quatre sessions se sont bloquées après leur bilan. Deux séries de six images en mode Léger, une série identique en rendu standard et les vues de la tour sombre avaient enregistré leurs images et leur résultat sans erreur. Elles ont dépassé leur délai de sortie. Ces quatre exécutions restent des échecs. Les parcours courts Équilibré et Économie (204 contrôles chacun) et les deux profils stéréo simulés (37 chacun) se sont fermés normalement. Trois répétitions successives de la même série en Léger ont aussi quitté normalement.

Le [signalement Godot 126038](https://github.com/godotengine/godot/issues/126038) décrit une attente de fin de processus avec des travaux à basse priorité en file, notamment pendant la compilation des pipelines graphiques. Cette explication est compatible avec les observations locales. Le diagnostic ne démontre pas l’origine des blocages. La correction dans [la sortie du jeu](../../jeu/horunka.gd) place une tâche légère dans la même file après la sortie des scènes. Elle laisse les travailleurs l’atteindre avant de récupérer son résultat. La boucle de consultation est bornée à dix secondes et le résultat est ensuite recueilli avec [WorkerThreadPool](https://docs.godotengine.org/en/stable/classes/class_workerthreadpool.html). Ce traitement ne s’active qu’à la fermeture d’une session avec affichage.

**Export corrigé.** Les trois cas initialement en défaut ont chacun été relancés trois fois avec un profil neuf. Les trois séries en Léger et les trois en rendu standard portent sur la porte aux racines, la place et la hauteur de Dessell. Les trois séries de la tour couvrent dix niveaux, la spirale et la dernière porte. Avec les deux passerelles, ces dix processus ont produit **135 images et 307 contrôles réussis**. Les dix ont quitté normalement, sans erreur remontée par le banc. Les deux parcours courts sur écran (204 contrôles chacun) et les simulations stéréo Rift CV1 et Quest 1 (37 chacune) ont également quitté avec succès. Ces quatorze sorties sans blocage décrivent ce poste et ces parcours. Elles ne garantissent pas la disparition de l’incident sur toutes les configurations.

### Dernier passage sur l’export corrigé

Les six visites de livraison ont réussi **797 contrôles**. Le parcours continu retrouve les 97 752,815 m du tableau et ses 467 contrôles. Les départs, la montée à l’atelier, les passerelles, les embranchements et la tour sombre totalisent les 330 autres. Sur le même paquet, quatre vérifications des transferts, des secteurs, du parvis et des branches du 002 passent 138 contrôles. Le [bilan de la liaison 001 ↔ 002](#fusion-des-promenades-du-001-et-du-002) reste celui de l’export intermédiaire.

**Échantillons sur PC.** Sur GTX 1070 et i5-6600K, le parcours `--zumfut --cadence --mesure=2` passe 12 contrôles en Équilibré à 1 920 × 1 080, échelle interne 100 %. Après 22 images sur place, [le chronomètre](../../jeu/rendu/visite_ascension.gd) retient de 126 à 144 images en avançant sur 3,45 à 5,26 m. Une visite sans écran et le transfert des archives tournaient aussi sur le poste. Les médianes de ces fenêtres sont comprises entre 8,19 ms dans la nef et 14,33 ms sur la place. Le 95ᵉ centile atteint 15,17 ms sur la place et 14,26 ms au pont du sud. Ces séquences excluent l’arrivée, le chargement et la première compilation. Elles ne décrivent ni le pire passage en forêt ni la durée d’un parcours complet.

### Distribution Windows

La [construction](../../outils/horunka/livrer.py) reprend l’exécutable et le paquet testés avec `--existant`. Le jeu se lance à la racine du dossier portable. Le mode Léger, les commandes de mesure et les profils de casque restent dans `Options`. Les préférences du joueur conservent le même emplacement.

| Fichier | Octets | SHA-256 |
|---|---:|---|
| [Aincrad.zip](https://github.com/goldaj/aincrad/releases/download/v0.7.0/Aincrad.zip) | 1 506 202 914 | `b52f54e41b394f0810e56202c151a3214459a4ef45bcca411060d0af4b9220a0` |
| [Aincrad-Portable.zip](https://github.com/goldaj/aincrad/releases/download/v0.7.0/Aincrad-Portable.zip) | 1 495 568 430 | `c8a25b5286c7bf0d9818502edfb8b1c4497bc10d18ac02e8b82f4fd9ed43a3b4` |
| Aincrad.exe | 104 458 752 | `9b79a92c78868088a0d7549ac7c1e8898061f7f6897acaaf543b986df95d1c38` |
| Aincrad.pck | 1 671 817 932 | `4436af1981f27da48ccdb32c99d9e139d57b55dde602358dbb91271ed2ef81aa` |

L’essai de l’installateur utilise un dossier temporaire avec espace et accent, sur le bureau privé, avec `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /Verification=1`. Les 14 fichiers installés ont les mêmes empreintes que la version portable. La porte aux racines fonctionne dans les deux sens depuis cette copie installée, avec **40 contrôles réussis**. La désinstallation de cette copie a terminé avec le code 0.

Les trajets des plateaux supérieurs restent sur écran. Le son a été désactivé sur le bureau d’essai privé. La promenade en casque physique, l’écoute, les profils Ultra et Max sur un PC plus puissant et l’appréciation des cadrages par le propriétaire restent à part.

## Recette Windows du disque du 002

**29 décembre 2026 · Branche `decors/002-reliefs`.** La version de travail d’Aincrad garde la base 0.6.2. L’export des sources `f05b193` inclut les deux tours jouables, les 48 départs de la vallée et la [vue de la falaise](#la-lueur-au-pied-de-la-falaise). Aucun ajout de la branche parallèle du 001. Les mises à jour de la documentation jusqu’à `25029b3` laissent identiques le jeu, ses sources de volumes et ses outils. Les contrôles et les images brutes restent sur le poste, hors dépôt public.

| Archive locale | Fichiers | Octets | SHA-256 du ZIP |
|---|---:|---:|---|
| Avant la trouée | 14 | 1 199 494 386 | `5ea05947184372c338dc542fa2d31f6093a6007de156d90fa25192b927fea360` |
| Après la trouée | 14 | 1 199 518 988 | `54b25485f132ec08c98220731f0eb621f85abc32269680abb4a3ea0a2d5f095b` |

### Les 27 visites

Le [lanceur](../../outils/plateau/visites_002.py) ouvre des sessions successives sans rendu, avec préférences isolées et sortie sonore factice. La première série a relevé un écart sur 2 424 contrôles, dans la forêt. La [confrontation au maillage](#la-lueur-au-pied-de-la-falaise) a fait corriger l’attente du contrôle de visée. Sur la seconde archive, chacun des 27 rapports porte la mesure attendue de sa visite. Les comptes des journaux et des rapports concordent, les processus se terminent normalement et les empreintes des fichiers `Aincrad.exe` et `Aincrad.pck` avant et après essai correspondent aussi aux octets relus dans le ZIP.

**2 426 contrôles sur 2 426 réussis.** Les 543 mesures de marche qui enregistrent ensemble distance, chocs, perte d’appui, pas vertical et reprises représentent 234,50 km cumulés, avec répétitions, retours et liaison du 001. Aucun choc, perte d’appui ou rattrapage enregistré sur ces séquences. La longueur des 48 tracés de surface du 002 en plan reste 57,37 km. Les deux sens dans la deuxième tour représentent 14,29 km parcourus. Le contrôle distinct de ses 1 981 branches latérales a fait 64 491 sondages, sans défaut.

| Essai | Contrôles | Essai | Contrôles | Essai | Contrôles |
|---|---:|---|---:|---|---:|
| Transferts | 30 | Parvis | 75 | Mare | 77 |
| Secteurs | 10 | Forêt | 72 | Craie | 85 |
| Balcon | 32 | Cuvette | 69 | Terrasses | 100 |
| Galerie | 39 | Fourche | 71 | Faluns | 96 |
| Taran | 185 | Marome | 125 | Oued | 110 |
| Traversée | 405 | Boucles | 57 | Confins | 110 |
| Liaison du 001 | 162 | Levant | 60 | Jardin | 107 |
| Tour du 002 | 161 | Pont | 60 | Réouvertures | 21 |
| Annexes du 002 | 23 | Savane | 62 | Toits | 22 |

La réouverture de la vallée dans le même processus après libération prend 6,12, 5,38 et 5,32 secondes. Sur un plateau déjà chargé, la médiane des six sélections par la carte est de 129,87 ms, avec un maximum de 522,23 ms pour les hautes herbes. Le contrôle des secteurs retrouve 18 978 sondages dont 6 867 aux joints, écart maximal 6,89 cm et aucune reprise. Les relevés du chargement donnent un 95ᵉ centile à 1,23 ms et un maximum à 28,79 ms. Ces mesures sans affichage ne donnent pas le temps de présentation de la première image.

### Images et fluidité du disque

Hors des 27 essais, les deux albums du balcon de la dernière archive passent chacun 48 contrôles, dont la lueur depuis la prairie. La simulation stéréo Quest passe 37 contrôles du jeu. Les passages et la visite du 002 restent réservés au PC sur écran. Aucun essai au casque ni écoute sur le poste. Les arrêts autrefois inachevés de quelques sessions Mobile ne se sont pas reproduits sur cette archive. Leur cause reste à établir.

Les commandes `--ascension --cadence --mesure=2`, `--abords --cadence --mesure=2` et `--abords --taran --cadence --mesure=2` ont été lancées deux fois sur la livraison finale, avant et après les visites. PC partagé, GTX 1070, Équilibré à 100 %, 1 920 × 1 080, affichage isolé. Les stations du 002 donnent les temps en millisecondes par image. Chaque paire conserve l’ordre des essais.

| Station | Médianes | 95ᵉ centiles |
|---|---:|---:|
| Falaise | 11,41 et 11,12 | 12,23 et 12,67 |
| Marché d’Urbus | 11,73 et 11,59 | 12,57 et 12,74 |
| Place d’Urbus | 10,06 et 9,99 | 10,91 et 10,50 |
| Balcon des marches | 10,12 et 10,31 | 11,12 et 11,23 |
| Sortie sud | 13,42 et 13,69 | 14,52 et 14,89 |
| Carrefour | 15,37 et 14,91 | 16,60 et 16,34 |
| Pâture | 13,97 et 13,87 | 15,49 et 14,72 |
| Coude | 14,18 et 14,00 | 14,88 et 14,99 |
| Herbes | 11,85 et 11,93 | 13,06 et 12,82 |
| Balcon des marches au départ de la série Taran | 10,71 et 10,16 | 30,76 et 10,96 |
| Grands fûts | 20,94 et 20,00 | 32,18 et 21,01 |
| Lisière | 17,38 et 16,57 | 19,25 et 17,65 |
| Bois avant la porte | 23,60 et 22,94 | 25,29 et 24,66 |
| Porte du bois | 13,48 et 13,49 | 14,47 et 14,60 |
| Place de Taran | 16,26 et 16,38 | 16,75 et 17,67 |
| Source de Taran | 16,84 et 16,41 | 18,36 et 17,47 |
| Escalier de Taran | 9,14 et 9,06 | 10,42 et 10,57 |
| Porte est | 20,15 et 20,05 | 20,98 et 21,94 |

Le bois avant la porte de Taran demeure le plus coûteux en médiane, à près de 21,16 millions de primitives et 1 170 appels. Cela représente environ 42 à 44 images par seconde sur ces courtes séquences. Le premier passage de la série Taran présente aussi deux pointes au balcon et aux grands fûts. Ne pas généraliser à tout le trajet. Le plein détail, Ultra et Max restent à mesurer sur le PC plus puissant retenu par le propriétaire. Ces essais ne mesurent ni le confort en réalité virtuelle ni l’appréciation de la fidélité des vues par le propriétaire.

## La lueur au pied de la falaise

Le passage japonais du livret *Curable Pain*, [p. 10–11](https://sao-p.net/bddvd/sample/), place l’indice lumineux à l’ouest-sud-ouest depuis le bas. Sur la [vue d’origine](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/prairie_avant_lueur_basse_4200.png), à 4 200 m de portée, les arbres cachaient la ville. Le jeu filtre 65 arbres du premier semis dans une bande irrégulière entre 54 et 288 m en avant du visiteur. Les mêmes troncs disparaissent des contacts, soit 1 040 triangles de moins. Les autres arbres restent en place. La clairière reçoit 1 029 groupes d’herbes et de fleurs. [Même visée en journée](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/prairie_lueur_basse_4200.png) et [avec F6](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/prairie_soir_lueur_4200.png), PC, 29 décembre. La portée du joueur reste prioritaire. À 750 m, la ville est hors portée depuis ce pied.

Le [tutoriel Godot sur les rayons](https://docs.godotengine.org/en/stable/tutorials/physics/ray-casting.html) explique le choix du masque et les coordonnées globales de `PhysicsRayQueryParameters3D`. Dans le jeu, passer par `passages.sonder` pour faire venir aussi les contacts des secteurs distants. Neuf rayons traversent l’ouverture depuis X 917, Z −368 et les côtés à ±80 cm, vers trois hauteurs au-dessus de la place, 55, 65 et 74 m. L’arche basse reste derrière la paroi.

**Le feuillage à l’image.** Avec `--abords --balcon --album`, comparer deux vues successives à 1 440 × 810 en changeant uniquement la portée de la lueur entre elles. Le champ vertical est de 68°, l’œil à 1,67 m. Entre les hauteurs projetées de 52 et 78 m, compter les colonnes ayant au moins trois pixels où l’écart dépasse 0,027 de bleu et 0,016 de vert. Deux colonnes et un maximum supérieur à 0,055 de bleu sont requis. Une fois la trouée ouverte, le trait occupait quatre colonnes sur les sept échantillonnées, maximum 0,067. Le cœur du voile s’élargit progressivement entre 360 et 935 m, dans la même géométrie. Le nouveau rendu donne sept colonnes dans les deux profils, pic de 0,114 en Forward+ et 0,071 en Mobile. Les deux albums du projet passent chacun 48 contrôles. Cette différence mesure la présence du repère au centre de l’image. Elle ne juge pas la fidélité artistique.

**Du bois à la tour.** L’ancien contrôle de la forêt attendait une vue libre jusqu’au centre de la tour, depuis la lisière. L’enveloppe installée après la première silhouette arrête désormais le rayon. En recoupant les triangles visibles de `Tour002_Lointaine` dans `foret.glb`, le premier contact attendu est à (2 207,52, 54,78, 8 156,50) m. La physique trouve (2 207,518, 54,784, 8 156,502), à moins de 5 mm. Les visées doivent rester dégagées jusque 55 cm avant cette surface et les deux pointes, avec le premier contact du relief à moins de 2 cm de la mesure. La caméra s’arrête à 24 cm de la pierre en vol.

**Disque et raccords.** Le contrôle des ressources relève 325 776 centres d’arbres, 310 697 troncs produits en secteurs depuis les motifs et 14 846 331 triangles de contact répartis sur 75 549 secteurs dans 119 026 079 octets. L’essai des secteurs passe 10 contrôles sur 10, 18 978 sondages dont 6 867 aux joints, écart maximal 6,89 cm et aucune reprise. L’essai du balcon passe 32 contrôles, l’album du seuil 34. La relecture des 7 370 160 triangles de sol confirme le joint unique et les mesures du [disque](#le-disque-et-le-balcon).

## De la maison nord à la porte aux racines

### Voyages sur le même plateau

Le 29 décembre, la visite `--abords --transferts` passe par M pour choisir successivement l’arche d’Urbus, la rosace, la citerne des sables, la grotte, les hautes herbes et la porte de la falaise. Les numéros testés sont 202, 221, 238, 248, 203 et 201. Le compteur commence juste avant l’activation du bouton. La seconde mesure inclut les quatorze images de simulation suivantes. Les essais du projet ont lieu sur PC partagé, sans affichage à 60 pas fixes par seconde. Ils mesurent le travail du jeu, sans garantir le délai perçu au premier rendu sur un autre matériel.

| Variante | Médiane des six activations | Avec quatorze images | Maximum d’activation | Réemplois |
|---|---:|---:|---:|---:|
| Rechargement, avant la reprise des pelouses | 9 140,79 ms | 9 557,01 ms | 10 761,40 ms | 0 / 6 |
| Rechargement, profil du balcon à 421 points | 6 346,38 ms | 6 741,19 ms | 15 386,94 ms | 0 / 6 |
| Même profil, conservation de la vallée | 180,36 ms | 190,07 ms | 193,16 ms | 6 / 6 |
| Après reprise du courant | 163,76 ms | 173,44 ms | 174,43 ms | 6 / 6 |

Les deux lignes centrales comparent le même décor. Les 29 vérifications communes passent, ainsi que celle ajoutée sur l’identité de la scène. Les six arrivées gardent la position, le cap, le contact, la lanterne éteinte et la suspension du 001. Maximum de 37 secteurs actifs. La [routine de voyage](../../jeu/plateau/passages.gd) réserve ce chemin aux déplacements de surface hors galerie et hors transition. Changer de plateau, entrer dans le labyrinthe ou revenir à la Cité conserve la libération. Le contrôle `--urbus --charge` demande trois réouvertures complètes après libération.

### Reconnaissance et marche

- À Urbus, le retour de la [maison au nord](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/urbus_approche_maison.png) reprend la rue puis la place jusqu’à [la nef](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/urbus_nef_entree.png), avec le décalage prévu devant les piédroits. La visite revient sur ses pas. Le repositionnement à la porte du temple est conservé pour l’essai court de la nef seule. Marche de la galerie 39 contrôles sur 39 et album de la galerie 62 sur 62.
- À Taran, la marche passe par les deux côtés de la fenêtre et revient au centre. Les neuf visées supplémentaires retrouvent le tapis et les outils. [Côté gauche](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/taran_fenetre_gauche.png) et [côté droit](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/taran_fenetre_droite.png), captures en perspective du 29 décembre. La [situation dans la place](passages.md#taran-de-la-porte-du-bois-au-tapis) est attestée, ces décalages latéraux relèvent du contrôle du projet. Marche 185 sur 185 et album 72 sur 72.
- Sous la mesa, les 79 contrôles de l’album passent avec le nouveau courant, puis avec les [anses et les îlots de gravier](passages.md#le-courant-et-le-jardin). L’index de contact reste identique. Les végétaux de rive rejoignent les lots de proximité.

### Première livraison Windows avec la tranche complète

L’archive de travail conserve la base 0.6.2. Elle contient **14 fichiers** et pèse **1 199 494 386 octets**. Empreinte SHA-256 `5ea05947184372c338dc542fa2d31f6093a6007de156d90fa25192b927fea360`. Le rendu léger du jardin sur l’exécutable valide 79 contrôles et produit 47 images. Les six transferts donnent 30 contrôles réussis et une médiane d’activation de 131,781 ms hors affichage. La [série de visites](../../outils/plateau/visites_002.py) garde les empreintes des deux fichiers de jeu et un résultat distinct par essai. Son lecteur de bilan a été éprouvé sur quatre réussites, un écart réel de terrain et six cas synthétiques de résultat incomplet ou invalide.

## Le disque et le balcon

### Ce que couvrent les mesures

Le 29 décembre, le [contrôle de la V1](../../outils/plateau/couverture_002.py) retrouve les **129 centres**, les **48 tracés** et leurs **57 366,74 m**. La surface projetée au garde-corps est de 76,6442 km² sur 77,2882. Ce calcul ne retire ni les bâtiments ni les pentes abruptes. La [table de progression](../atelier/feuille-de-route-002.md#mesures-de-couverture) mesure chaque grandeur séparément.

- Le contour comporte 1 520 cordes à 4 939,3 m du centre aux sommets. Le joint de la partie visible est à 4 942,5 m. Le [contrôle après export](../../outils/plateau/couture_002.py) relit avec `--disque` les 7 370 160 triangles indexés du terrain. Aire horizontale de 76 743 568,907 m², à moins de 0,01 m² du polygone. Les 16 386 arêtes extérieures forment une seule boucle. Aucune face nulle ou inversée. Rayon maximal de la tranche de 4 959,8805 m. `--sud` conserve le contrôle des coordonnées et de la texture entre banques.
- La banque de la tranche pèse 57 002 852 octets pour 79 maillages. Le pourtour en représente 76, le belvédère en a deux visibles et un d’appui. Le fond au mètre de 9 880 × 9 880 pixels reste réparti en neuf tuiles. L’index du sol occupe trois parties et 119 033 939 octets pour 75 549 secteurs, 14 847 371 triangles et 310 697 troncs reconstruits.
- La première marche complète passait, mais l’interpolation entre les 36 jalons s’écartait de 17,11 cm au maximum du sol près des joints. Aux ordonnées locales −416 et −480 m, les versants changent de pente entre deux jalons. Le [profil du sentier](../../outils/plateau/belvedere_002.py) reprend le sol tous les mètres au plus en conservant les 36 jalons. La reprise sur **421 points** donne 10 contrôles sur 10 avec `--abords --secteurs`. Sur les 18 978 sondes dont 6 867 aux joints, aucune perte ni reprise. Écart maximal de 6,89 cm sur l’ensemble des parcours. Pic de 100 secteurs et 102 862 triangles. Le suivi atteint 2,173 ms au 95ᵉ centile et un maximum de 349,936 ms. Sur le premier essai mené en parallèle avec d’autres chargements, le maximum atteignait 4 772,722 ms. Le profil de marche et les temps de chargement se contrôlent séparément.

### À pied et en vol

Le [chemin depuis le palier](passages.md#du-balcon-des-tables-au-pourtour) et le retour donnent **31 contrôles sur 31**. Sur les cinq étapes, 1 509,84 m parcourus, pas vertical maximal de 7,01 cm, aucune collision, perte d’appui ou correction. Les contrôles passent aussi par la Cité et la reprise aux deux haltes. Au milieu des 1 520 côtés, les deux visées intérieures par côté trouvent toutes le terrain. Aucune des 1 520 visées extérieures ne trouve d’appui. Les cinq déposes par G couvrent le couchant, les coutures à l’est et au sud-est ainsi que les deux pentes du nord.

Le [contrôle des ressources](../../outils/horunka/ressources.py) retrouve 65 banques, 325 841 centres d’arbres distincts et les 16 856 points du champ des chemins. Le premier contrôle après densification comptait encore les 36 jalons dans le profil interpolé. Il attend désormais les 421 points, l’épaule à l’indice 230 et le sommet du sentier. La [couverture](../../outils/plateau/couverture_002.py) contrôle séparément le départ, les 35 autres jalons dans l’ordre et la distance maximale entre les points intermédiaires.

Les albums standard et léger produisent chacun 33 images et réussissent leurs 46 contrôles. Les deux portées sont comparées au même endroit et la valeur initiale est rétablie. Le mode léger sur PC reste distinct d’un essai en casque.

### Export précédent du col au jardin

Le paquet Windows testé avant la fermeture du disque contient 14 fichiers. Le contrôle de livraison indique 1 161 636 622 octets, empreinte SHA-256 `57a0367c5a2f666173f206ce84aa4fa2eedad3ac901986500870478276fccd80`. Les sept essais isolés cumulent **939 contrôles réussis**. Secteurs 10, raccord du col 45, jardin 107, galerie 37, traversée des abords 405, Taran 173 et ascension depuis le 001 162. Les essais suivants doivent reprendre la mesure sur l’étage complet.

## La traversée du jardin

Le 29 décembre, sur la branche du plateau 002, les [deux accès et les six jalons du courant](passages.md#le-courant-et-le-jardin) s’ajoutent au parcours du col. Il reste 48 destinations de voyage sur quatre pages. Le jardin n’est pas une destination de voyage direct. La galerie a son propre plan. Sa ligne et les neuf salles proviennent des données intérieures V1. La mini-carte passe du chemin de surface au réseau quand la position entre dans une salle ou un couloir à la bonne hauteur.

Le premier album montrait une rangée de pavés de Taran sous la voûte et une façade trop droite devant le sentier. Les 75 contrôles de cet album passaient pourtant, de même que les 105 de la marche. L’examen de la [planche de conception](../cartes/002-v1/vues/jardin.webp) a conduit à réserver le pavage à la chaussée de l’est, ouvrir les parois sur les deux bouches, élargir le dos de la mesa et ajouter des frondes, des roches et des herbes au pied des contreforts. Le dénivelé suit les cotes V1. La glissade du texte n’est pas un déplacement imposé au joueur.

Après retouche, `--abords --jardin` réussit **107 contrôles**. Les 27 étapes totalisent **7 194,85 m** en comptant les retours, sans collision, perte d’appui ni reprise de position. Plus grand pas vertical de 1,73 cm. Les trois profils de la rampe, du courant et de la clairière restent libres au centre et des deux côtés. Leurs 1 167, 324 et 51 sondes donnent un écart maximal respectif de 1,08 cm, 5,03 cm et 0,71 cm. Le test va jusqu’à l’intérieur de la cabane et revient au col. Les 79 contrôles de l’album standard portent sur 47 captures, dont le [plan sous la mesa](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/jardin_direct_erosion.png), le retour à la vallée et les trois échelles en marche.

L’[atelier](../../outils/plateau/urbus_blender.py) et le [contrôle des ressources](../../outils/horunka/ressources.py) relisent les 64 banques de la traversée, les 16 856 points du champ des chemins et 196 980 centres d’arbres distincts. Les 60 081 secteurs contiennent 10 600 875 triangles et 181 836 troncs reconstruits. Les trois parties du sol pèsent ensemble 85 888 267 octets. Le fond de carte de 9 418 × 8 953 pixels, les secteurs et les coutures ont été vérifiés après la seconde passe.

Le rendu léger réussit aussi les 79 contrôles sur 47 captures. Les 10 contrôles de secteurs passent sur le projet et sur l’exécutable. Sur le projet, 18 497 sondes dont 6 807 aux coutures donnent un écart maximal de 6,89 cm. Le temps par interrogation atteint 2,143 ms au 95ᵉ centile et 52,791 ms au maximum sur la machine partagée. Ces durées ne mesurent pas la cadence des images.

## Les confins du couchant

La [boucle du col](passages.md#de-la-selle-au-col-des-clochettes) du 29 décembre relie le défilé et l’aqueduc. Dans le projet isolé, `--abords --confins` parcourt 27 étapes en 15 639,71 m, avec retours sur les sentes et les deux axes principaux. Le premier passage a réussi 109 contrôles, aucune collision, aucune perte d’appui ni reprise de position. Les deux albums de 29 vues ont chacun réussi 44 contrôles. L’examen au sol a révélé le manque de relief derrière les sources et des pieds de roche trop nus. Une seconde passe ajoute les ressauts du cirque et répartit les herbes par petites touffes. La [vue à l’entrée du cirque](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/confins_ocres.png) et celle de [l’arche](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/confins_arche_face.png) montrent cette seconde passe.

Le [contrôle de projection](../../outils/plateau/couverture_002.py) inclut le départ sur la piste dans les huit points du passage sous la grande arche. Le centre tombe donc en cinquième position. Le contrôle des [16 383 échantillons des chemins](../../outils/horunka/ressources.py) a aussi permis de corriger une hypothèse sur le champ R8. Six points au bout de la traverse et sur la piste des ocres dépassaient la tolérance fixe de 0,68. Pour chaque point, le maximum admissible découle désormais de la distance réelle au centre du texel de 50 cm, du facteur 4,76 divisé par la largeur de la piste et du demi-pas d’arrondi 6/255. La valeur de 0,706 observée au croisement sur la grille est conforme. Le contrôle se resserre près des centres des texels.

Après retouche, le parcours garde les 109 contrôles, les 27 étapes et la même distance au centimètre près, sans choc ni perte d’appui. Les 10 contrôles de secteurs réussissent sur 17 563 sondes dont 6 471 de couture. Écart maximal de 6,89 cm, aucun manque, 93 secteurs actifs au plus. Sur cette machine partagée, 95 % des suivis restent sous 2,003 ms, pointe à 86,931 ms. Ce sont des temps de suivi et non des mesures de cadence. Le nouvel album standard réussit ses 44 contrôles.

Le format `SU05` garde un seul index de contact et deux parties binaires ici. La vérification reconstruit 57 553 secteurs, 9 514 975 triangles, 150 048 troncs inclus, 77 316 855 octets après les reprises de décor. Essai réduit de découpage sur 52 secteurs et 352 triangles, neuf parties sous un plafond forcé de 1 879 octets. Déplacer un octet à la partie suivante laisse la concaténation inchangée mais la validation rejette bien la coupure en plein secteur. Le chargement sur l’exécutable exporté reste à éprouver.

## Les pistes de l’oued

Le paquet local **Faluns et corniches** issu des corrections du 29 décembre contient 14 fichiers. Le ZIP vérifié pèse 1 117 919 329 octets, empreinte SHA-256 `b1b8976d47ed58490ffd36a08ab8e6d2f0f408c644f834eb6c0439febb370854`. Il précède les confins. Sur cet exécutable, 1 118 contrôles cumulés en onze lancements, aucun écart signalé. Les raccords en comptent 45, les secteurs 10, l’oued 108, les faluns 94, la traversée 359, l’ascension depuis le 001 162, la galerie 37 et Taran 171. Les trois autres essais reprennent chacun 44 contrôles et les 29 vues du même album en profil léger. Ces répétitions testent également la fermeture. Avant l’export, un essai du projet sur ce profil avait consigné ses 44 succès puis cessé de répondre à la fermeture. Seul ce processus d’essai a été arrêté. Les trois sorties normales sur l’exécutable ne suffisent pas à exclure une récidive. L’origine du blocage reste à établir. La [vue des corniches](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/oued_sentier_corniches.png) a été renouvelée après correction du sol.

Le 29 décembre, sur `decors/002-reliefs`, la [route des terres nues](passages.md#les-terres-nues-et-le-lit-de-loued) ouvre sept sentes, quatre destinations et huit stations. Le premier essai en projet, `--abords --oued`, réussit ses 108 contrôles, dont les atterrissages sur les deux tables, avec 27 trajets cumulant 13 500,40 m, aucun choc, aucune perte d’appui ni reprise. Les 4 143 sondes des pistes du désert, de la voie haute, de l’oued et du début du balcon restent à moins de 6,44 cm de la cote. Les deux albums de 29 vues ont chacun passé 44 contrôles.

**Retouches après essai.** Le contrôle des fichiers a détecté un défaut visuel dès le deuxième point de la piste du désert. Le champ de distance s’étend désormais jusqu’à X −3 968 m. Une exception héritée de l’emprise précédente avait laissé cette piste hors du dessin. Après réintégration de l’axe et suppression de l’exception de contrôle, le vérificateur de ressources accepte les 15 056 points testés. Les fonds de la carte se répartissent sur neuf tuiles. La première vue depuis la citerne laissait un horizon presque rectiligne. Les nouvelles ondulations des sables et les berges de l’aqueduc donnent une profondeur au lit. La seconde génération conserve les jonctions de terrain et les 50 151 secteurs. Elle porte 8 292 025 triangles de contact sur 67 309 736 octets.

Le premier essai de secteurs a relevé un pic de 479,78 ms pendant la fabrication du décor suivant. Le 95ᵉ centile était à 2,68 ms. Refaire le trajet avec la machine disponible pour la mesure avant de conclure sur ce pic.

**Corniches.** Après l’ajout des rides du sable, les deux marches de la sente des corniches et les deux mesures des secteurs ont échoué malgré le passage libre. La dernière cote avait dérivé de 34,8 cm. L’export intermédiaire n’est pas retenu. Le modelage exclut désormais aussi les corniches et le seuil du vallon. `Quartier.verifier_approches` vérifie les sept approches avant l’export des volumes. Le plus grand écart à ces points est revenu à 0,93 mm. La correction maintient 50 151 secteurs et 8 292 025 triangles, répartis sur 67 309 656 octets.

Les dix contrôles de secteurs repassent après correction. Sur 15 163 appuis dont 5 577 sondes aux coutures, l’écart maximal est de 6,89 cm, sans perte ni rattrapage. Au départ, 37 secteurs et 15 291 triangles sont actifs. Le suivi atteint 2,17 ms au 95ᵉ centile et un pic de 58,51 ms pendant l’essai sur le projet. Les essais de marche sur la sente seule retrouvent 3,17 mm à l’aller, 4,90 mm au retour.

La dernière génération repasse les **108 contrôles** des 27 trajets, 13 500,40 m, aucun choc, aucune perte d’appui ni reprise, pas vertical maximal de 1,42 cm. `ressources.py` accepte 143 813 centres d’arbres distincts, 63 banques et 1 009 maillages. Le contrôle de terrain et des cartes vérifie les sept nouvelles jonctions et les neuf tuiles.

## La boucle des faluns

Sur `decors/002-reliefs` le 29 décembre, la [boucle](passages.md#du-banc-des-fossiles-à-la-carrière) couvre les 711 points des faluns, 407 de la piste rouge et 260 des vergers. Sur la première génération, les 38 contrôles de profils passent. Les trois axes donnent 4 134 sondes et un écart maximal au tracé de 3,47 cm. La charge de la végétation passe les 21 contrôles, dont 15 903 344 examens du relais des plantations. Le premier album de 28 vues a motivé une seconde passe sur les reliefs derrière les gradins, le sol des tailleurs et le mobilier du refuge. Après cette passe, un arbre a été retiré du front de taille.

Les deux générations passent chacune les 93 contrôles de `--abords --faluns`. Le second parcours de 25 tronçons cumule 17 000,72 m, retours inclus, avec un pas vertical maximal de 1,67 cm. Aucun choc, perte d’appui ou rattrapage enregistré. Les 36 destinations se répartissent sur trois pages. Le contrôle ouvre les sept stations des faluns et traverse les accès au refuge, au clocher et au pigeonnier.

**Appuis des arbres.** Avec la nouvelle emprise, le nombre de centres distincts passe de 58 787 à 142 802. Garder les coques répétées dans les GLB aurait alourdi les banques et les imports. Les 128 668 fûts signalés dans le plan rejoignent directement le fichier de secteurs, les autres gardent leur coque. La [leçon Godot sur les formes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) a guidé le regroupement dans une forme statique par corps. La banque de forêt passe de 81 460 492 à 6 880 812 octets, celle de brume de 36 471 248 à 18 443 140. Le fichier des appuis passe de 24 664 383 à 57 138 295 octets.

Sur la première génération, comparer seulement les 44 918 fûts dont l’implantation et le gabarit sont communs avec la version des vergers. Les 562 388 sommets de contact sont retrouvés à 1,01 mm près. Cette comparaison exclut les arbres déplacés ou remplacés. Un essai indépendant du repli sans secteurs sous Godot reconstruit 2 000 troncs sur deux corps, soit 44 000 triangles et moins de 0,25 mm d’écart radial ou vertical. Le contrôle reproductible des secteurs porte sur les maillages générés et les 18 rayons au contact des troncs.

L’index des intervalles horizontaux du contour a aussi été comparé au test polygonal antérieur sur 586 306 points dont 113 646 intérieurs, sans différence. Sur ce lot et cette machine partagée, le temps Python est passé de 42,37 s à 0,285 s. Ce test concerne la préparation des ressources.

Les albums normal et léger passent chacun 46 contrôles pour 32 images. En léger, l’intérieur reçoit davantage de lumière et la végétation lointaine se raréfie. La lecture du relief, du métier de taille et de la réserve a été comparée sur les deux profils. Sur le projet final de cette étape, les 10 contrôles de secteurs passent, dont 12 944 appuis et 4 746 sondes de couture, sans manque ni reprise. Écart maximal de 6,89 cm. Les 18 rayons retrouvent les mêmes distances. Au départ 37 secteurs sur 39 179 chargent 15 491 triangles sur 7 103 141. Le suivi atteint 2,67 ms au 95ᵉ centile et un pic de 68,27 ms à réexaminer. Ces mesures sur le projet ne valident ni le casque physique ni le débit en Ultra.

## Les terrasses du levant

Les [sources, le balcon et les vergers](passages.md#de-la-spire-aux-vergers-du-levant) prolongent le flanc sur la V1. La piste suit 824 points sur 4 114,35 m. La piste rouge et celle des vergers commencent dans l’autre sens au pressoir. La projection au sol couvre 14,4322 km² sur 77,2882. Le contour contient 97 centres sur 129 et 36 449,08 m sur 57 366,74 m de tracés de surface, dont 37 en entier, 6 en partie et 5 hors contour. La sente d’environ 603 m ajoutée aux sources reste hors de ces longueurs V1.

Le premier atelier a cherché des contacts absents sur une scène de terrain. Le deuxième a rencontré un fond entièrement extérieur au périmètre de marche dans la banque centrale. Les contacts s’appliquent aux pièces accessibles. La comparaison de la surface visible contrôle aussi les fonds. Les **18 jonctions** ont conservé les mêmes positions XYZ et les mêmes UV0. Le contrôle de ressources a vérifié 59 banques, 768 maillages de tour et de vallée, 58 787 centres d’arbres distincts, 12 435 positions sur le champ des chemins et 91 fichiers par empreinte. Les six fonds couvrent 7 401 × 8 873 m au pas du mètre.

La première marche du projet a passé **100 contrôles**. Les 17 parcours totalisent 10 557,78 m, sans choc, reprise ou perte d’appui. Le plus grand pas vertical mesure 25,31 mm. Les 2 472 sondages du flanc ont un écart maximal de 7,56 mm. L’essai inclut les fonds des trois vasques, l’accès depuis la route, les quatre allers-retours entre les rangées, le séchoir et le pressoir, neuf appuis sur chacun des six sommets et deux poses en vol. L’album initial comporte 37 vues sur 53 contrôles. La craie et son raccord conservent 85 contrôles conformes.

Le test de secteurs passe 10 contrôles sur 10. Les 10 892 sondages comprennent 3 990 points de jonction. Les 18 visées contre les troncs conservent leurs trois distances à moins de 1 mm. À la porte, 37 secteurs sur 15 910 et 16 411 triangles sur 3 060 379 sont chargés. Le 95ᵉ centile vaut 2,569 ms. Le pic à 364,613 ms sur le parcours technique exige une nouvelle mesure isolée avant de conclure sur la fluidité. La stéréo simulée ne valide pas le confort en casque.

Après la [défaillance de l’export précédent](#export-de-la-cascade-et-de-la-spire), le contrôle ciblé des toits passe 22 sur 22. Les rayons atteignent les 246 versants des 123 bâtiments avec **0,196 mm** d’écart maximal. La pente autorise 182 des 246 poses et le joueur se pose sur le toit ouest. La montée complète depuis la tour du 001 et le retour passent **162 contrôles sur 162** dans le projet.

Après l’examen des vues, des concrétions interrompent le contour régulier des vasques. Les pentes des vergers et les claies du séchoir portent feuillage et récolte. Le second parcours passe les 100 contrôles du premier. L’album léger donne 37 vues sur 53 contrôles. Un dernier filtre écarte 136 éléments de prairie ou éclats de roche du périmètre des eaux, y compris un recul de 8 % autour des vasques. Après ce retrait, l’essai de charge du projet passe 21 contrôles.

L’export Windows **Sources et vergers** du 29 décembre est un jalon de la branche du 002. Les 14 fichiers du ZIP pèsent ensemble 1 044 437 906 octets après compression. Empreinte SHA-256 de l’archive `8a18facd8cdb907e60f8ba3fa1d1d127d7fedfacad95690a4c8124ab2a1ea95d`. Les 37 vues illustrant la finition proviennent de l’essai de cet exécutable avec 53 contrôles conformes.

Sur cette archive, les **11 essais** donnent **956 contrôles conformes** au total, avec répétitions entre parcours. Les 53 de l’album et les 22 des rampants s’ajoutent aux 10 des secteurs, 100 du flanc (10 557,78 m), 37 de la galerie, 11 de la nef, 37 en stéréo simulée, 162 de l’ascension depuis le 001, 173 de Taran, 45 du raccord et 306 des abords avec leurs 30 destinations. Dans la vallée, 10 892 sondes portent sur le terrain, dont 3 990 sur les coutures. L’écart maximal aux coutures atteint 6,27 cm. Au départ, 37 secteurs portent 16 411 des 3 060 379 triangles. Le suivi passe sous 1,38 ms au 95ᵉ centile et atteint 31,34 ms au maximum dans cet essai. Les mesures fluctuent avec les travaux simultanés. La stéréo simulée laisse ouverte l’épreuve du casque.

## Export de la cascade et de la spire

Le paquet local issu de `4da1789` contient 14 fichiers. Le ZIP pèse 989 797 848 octets et porte l’empreinte SHA-256 `7a74e0b83d6dbd66db88b092fbcf6d338b4a0f77f57e371843549882669ca84d`. Les dix essais de cet exécutable donnent **784 contrôles réussis sur 785**. La cascade (82), la mare (74), la charge (21), les secteurs (10), la stéréo simulée (37), les vues en mode léger (38), le sommet du labyrinthe (35), les abords (281) et les raccords (45) passent. Les relevés incluent 26 vues légères et deux vues stéréo. Les 9 161 sondages de sol comprennent 3 378 échantillons de jonction. À l’arrivée, 37 secteurs et 16 043 triangles sont actifs sur les 2 825 165 triangles découpés.

Le dernier essai, la montée du 001, donne 161 sur 162. Le contrôle `urbus_rampants` a signalé 230 écarts sur 246 versants. Depuis le seuil, les rayons de cet essai interrogeaient le monde physique directement, sans charger les secteurs des maisons éloignées. Les mesures de la nef et de Taran procédaient aussi par requête directe. La révision suivante passe par `Passages.sonder` pour ces visées, les appuis et les déplacements en vol. Elle conserve les normales, la hauteur attendue et la tolérance de 6 cm sur les toits. L’archive initiale conserve son résultat d’origine.

## La piste de brume et la spire

Le [chemin entre les vasques](passages.md#de-la-mare-à-la-spire-par-les-filets-dargent) porte la surface accessible à **12,4654 km² sur 77,2882** en projection horizontale. Le contour inclut 92 des 129 centres, soit 71,32 %. Il contient 32 071,33 m sur 57 366,74 m de pistes de surface, soit 55,91 %. Sur ces tracés, 36 sont entiers, 6 partiels et 6 extérieurs. L’aire, les abscisses et les centres mesurent trois couvertures différentes. La piste de brume compte 467 stations d’échantillonnage et le début du flanc 24. Les mêmes coordonnées se lisent depuis la mare dans le sens inverse de la V1.

Le premier export de la bande a révélé un import de module manquant. Après correction, le premier essai visuel donnait cinq échecs de zoom. La vue d’ensemble persistait au-delà du dernier repère de la mare. En marche le passage central était praticable, mais le profil droit au point 216 rencontrait le débord de la première dalle de la cascade. Le pied du ressaut a été rétréci et décalé, les bords plantés et la matière de l’eau reprise. La cote du bassin a été relevée de 4,706 à 4,984 m après comparaison à la hauteur du terrain. Le défilement des filets suit le temps croissant mesuré dans les UV exportés.

Après ces corrections, l’album du projet passe **38 contrôles et 26 vues**. Le parcours à pied passe **80 contrôles**. Les cinq trajets totalisent 4 884,55 m, sans choc, reprise ou appui perdu. Les 1 401 sondes du profil de brume sont libres, avec un écart maximal de 12,1 mm. Les huit vasques ont un fond portant. Neuf sondes sur chacune des huit cimes précèdent un atterrissage par G sur la plus haute, à +31,16 m. Douze lignes de jonction sont continues en XYZ et UV0. La vérification des ressources couvre 55 banques, 712 maillages, 58 248 centres d’arbres distincts dans les plantations, 11 559 positions du champ des chemins et 2 825 165 triangles dans 13 650 blocs. Les petits aulnes fixes de la berge appartiennent aux maillages. Le contrôle de proximité sonore vient après cette série. L’écoute au casque reste ouverte.

## Les troncs sur la limite des secteurs

Le 29 décembre, sur le périmètre de la mare, le format SU03 reprend les 1 304 810 triangles de terrain et 1 302 107 faces de contact du décor. [Principe et exceptions](passages.md#contacts-du-terrain-du-002). Vérification des **2 606 917 triangles** par relecture des GLB et décompression des 12 895 blocs. Le fichier passe de 10 942 295 à 20 938 496 octets. À la porte de la falaise, 15 803 faces de cette famille sont actives dans 37 blocs, dont un permanent.

Sur le projet, trois entrées successives par version avec `--urbus --charge`. Le délai de préparation interne médian passe de **9,685 s à 3,216 s**. Les trois valeurs avant sont 12,579 s, 9,685 s et 9,008 s. Après, 3,216 s, 3,166 s et 3,608 s. Le temps de création des coques du défilé et de la forêt descend sous 2 ms. La lecture des banques et le travail reporté au déplacement sont comptés séparément. 24 199 lots recensés, 1 355 préparés et 1 062 visibles au départ à chaque ouverture. Les deux séries donnent 21 contrôles réussis et 9 389 212 décisions de relais vérifiées par série.

Avec `--abords --secteurs`, trois troncs à X = 3 456, 3 328 et 3 680 m traversent une limite. Deux sens, avant déplacement, sur place, puis après libération. Les 18 valeurs sont identiques avant et après à la précision du moteur. L’arrêt se fait à 593,0, 441,9 et 614,3 mm des axes, marge du joueur incluse. Les deux essais passent 10 contrôles chacun. Aucun défaut aux 8 470 appuis, dont 3 123 près des joints. En revanche le 95ᵉ centile du suivi des secteurs passe de 1,62 à 3,32 ms sur ces essais, avec des maxima de 518 et 227 ms qui incluent des sauts de caméra. La machine était partagée. Ces durées isolées ne donnent ni la cadence en promenade, ni une garantie de temps d’ouverture sur un autre matériel.

## La mare et le ponton

Le 29 décembre, dans le projet, test de la [boucle des berges](passages.md#des-grands-roseaux-à-la-mare-des-racines) sur le contour à 166 sommets. La piste des grands roseaux mesure 1 900,071 m sur la V1. Le chemin de brume commence à son extrémité et se parcourt sur 269,702 m jusqu’au dernier pas avant l’échalier. Le tracé par les deux sentes et le platelage est une promenade supplémentaire. Le plan du jeu propose 80 stations et 24 destinations.

- Au premier essai, le mur du contour était en diagonale sur le revers du parvis et le dernier échalier se trouvait encore à l’intérieur du secteur. Les deux tests ont échoué. Rétablissement du coude à (2 510, 7 968) et déplacement de l’échalier à (3 742,848, 6 874,304). Vérifier maintenant à la construction que chaque segment du contour est horizontal ou vertical. Le premier lancement de capture a été interrompu après une erreur de typage dans le contrôle du tablier. La correction est vérifiée sur les deux moteurs de rendu.
- **Marche** · 73 contrôles sur 73, dont 510 sondes à trois positions transversales sur les 170 points du guide. Quinze trajets totalisent 5 057,74 m au compteur, aucun choc ni pas sans sol. L’écart vertical d’un pas au suivant reste sous 1,32 cm. Le vol se termine sur le point du platelage de la V1. Reprise d’une halte sur le bois au retour de la Cité.
- **Rendu** · 36 contrôles sur 36 et 25 vues pour chacun des profils Forward+ et Mobile. Depuis la trouée, la piste de terre remplace les pavés qui débordaient depuis Taran. Fougères au sol, feuilles sur l’eau et ancrage des tiges sont vérifiés en gros plan. Refaire le trajet à l’échalier après toute extension de la piste.
- **Relief et chargement** · Les huit lignes communes entre banques conservent leurs XYZ et UV0. Sur 12 894 secteurs et 1 304 810 triangles porteurs, 36 secteurs et 2 788 triangles restent actifs à l’arrivée. Les neuf contrôles de secteurs passent, dont 8 470 sondes et 3 123 contrôles de joints. Aucune reprise. Sur cette exécution, 95 % des déplacements prennent au plus 1,211 ms avec une pointe à 109,256 ms. Son origine reste à étudier en charge comparable.
- **Masque des chemins** · Le champ s’arrêtait à X 3 712 avant la dernière borne, repéré à X 3 713,811 par le contrôle des ressources. Le dimensionnement suit maintenant les maxima du contour avec une marge de tuile. Les fonds restent identiques. Après recalcul du seul champ, sa relecture passe, de même que les 11 123 points de contrôle de chemins et les 91 fichiers vérifiés. Les 52 592 centres d’arbres du 002 sont distincts.

## Exports de Taran puis du labyrinthe

Deux exports locaux du 29 décembre depuis `decors/002-reliefs`. Décompresser dans des répertoires distincts, lancer `Aincrad.exe` et conserver les options à part dans `Options`. Les deux paquets s’appellent `Aincrad.zip`. Les journaux détaillés sont locaux. Les mesures sur ces exécutables restent séparées de celles dans le projet.

| Contenu | Taille et empreinte SHA-256 du ZIP | Contrôles dans l’exécutable correspondant |
|---|---|---|
| Taran et parvis, contenu du jeu de `459a1f2` | 904 544 800 octets · `7e69dd45cdc2171ecd07e8ed851cf4b907ac90e6480692261811f414dec7e390` | 1 414 sur 1 414 dans 19 séances et 208 captures. Les portes de Taran, le porche, les abords en marche, les contacts de secteurs, les pistes, la galerie, les toits, la charge de la végétation, la stéréo simulée et la tour du 001 sont inclus. Cet export s’arrête au porche. |
| Labyrinthe et racines, contenu de `8b65e48` | 923 942 621 octets · `e3fe20a4269d360c29beffd26eb7380ee4595a1bd4474deb9c6abc8b2929c5f6` | 590 sur 590 en huit séances et 29 captures. Le sommet seul passe 35 contrôles, les branches 23, l’album du sommet sur le moteur mobile 57, l’aller-retour complet 161, les raccords du 001 45, le parvis 70, la stéréo simulée 37 et l’ascension du 001 162. |

Chaque archive contient quatorze fichiers contrôlés. Les 27 processus de visite se sont terminés avec le code 0, sans erreur signalée. Le cumul indique le nombre de contrôles exécutés, plusieurs portent sur les mêmes gestes. La dernière version permet de traverser le vestibule depuis le parvis et de revenir à la Cité après une halte haute. Ni la VR physique ni le profil Ultra sur le PC plus puissant ne sont validés ici.

## Les vingt niveaux du labyrinthe du 002

Le 29 décembre, dans le projet à pas fixe, depuis le [parvis et le vestibule](passages.md#du-vestibule-à-la-porte-aux-racines). Une erreur sur le niveau, la tour chargée ou le palier invalide le parcours. La V1 compte 6 981,835 m d’axes. Le guide de marche passe par les paliers, soit 7 153,635 m en plan dans un sens. Le compteur du marcheur inclut les pentes et la tolérance d’arrêt aux points successifs. Le test de ressources relit les 19 correspondances, le raccord au parvis, le tour complet de la galerie et ses 289 cotes, ainsi que les 52 banques de la tour et de la vallée.

| Essai | Constat |
|---|---|
| Première marche dans les deux sens | 152 contrôles sur 152. Sur les quarante parcours, 14 286,25 m au compteur, aucun choc, aucune perte de sol, saut de hauteur par pas au plus 3,96 cm. Les deux sens du porche, les 38 transitions et la halte haute font partie de l’essai. |
| Branches secondaires | 23 contrôles sur 23. Les 1 981 tracés passent 64 491 sondes de sol et de gabarit. Les 22 arrivées dans l’axe d’une volée contournent l’escalier par la rotonde. Ces sondes complètent la marche sur la piste principale. |
| Révision de la spirale | 35 contrôles sur 35 du niveau 20 seul, dont dix sélections et annonces à cinq hauteurs. La légende retient le départ à +87,40 m, la porte à +100 m. Enregistrer en haut, revenir au 001 et recharger replace le visiteur au seuil haut. Le clavier ne permet pas de franchir la porte du 003. |
| Deux rendus | 178 contrôles sur 178 en Forward+ et autant sur le moteur mobile du profil Économie. 79 vues chacun. Les pieds portent et la capsule tient à chaque pose. Un premier cadrage masquait le feu derrière le piédroit. Recul dans la salle, décalages de part et d’autre et nouvel examen de la frise. |
| Voisinage | 45 contrôles de raccord, 70 du parvis et 162 de l’ascension du 001 passent. Les 37 contrôles de stéréo simulée passent aussi. |

Le premier rendu éteignait le relief des colonnes à travers l’arène. Un apport diffus lié au rayon et à la normale garde leur lecture en dehors de la portée des lampes. Le reflet de la verrière suit le regard. Les volumes des deux arbres ont reçu des nervures d’écorce et de petites feuilles en relief. À contrôler encore avec un casque réel et en Ultra sur le PC de référence. Les passages entre étages sont actuellement prévus pour la visite sur écran. Les fichiers d’essai, de diagnostic et de halte restent locaux.

## La rosace et le parvis

Le [chemin de Taran](passages.md#de-taran-au-parvis-du-labyrinthe) rejoint le fût de la tour du 002. Essais du 29 décembre dans le projet. Les axes et largeurs du jeu concordent avec la V1, y compris les 99,74 m de la branche des roseaux relus dans le sens opposé. Le jeu compte 72 stations, 22 destinations et 24 pistes hors axe d’accueil.

- Sept coutures de terrain concordent sur les positions et les premières coordonnées de texture, y compris les 231 points du joint oriental de 1 150 m. Les 10 707 points de contrôle de la chaussée passent. Le sol compte 1 220 338 triangles porteurs indexés dans 12 201 secteurs. Les 7 805 appuis et 2 874 sondes de couture du premier assemblage passent. Les contacts du terrain sont identiques après reprise des arbres.
- `--abords --parvis` passe 70 contrôles. Promenade dans les deux sens jusqu’à 8 m sous la voûte, aller et retour à l’échalier, trois déposes depuis le vol et deux haltes, sur la rosace et sous le porche. La lecture des positions extérieures valide le disque de 4 960 m autour de (1 000, 3 950) dans le repère d’Urbus, puis le jeu sonde le sol réel après chargement. L’ancienne limite à 2 400 m par axe rejetait les nouveaux secteurs.
- Trois visées depuis la rosace atteignent les deux extrémités des cornes et le chanfrein. Le premier contrôle du mufle demandait à tort que le rayon traverse le relief vers le cœur du cylindre. La cible réelle est sur le parement, à 40,50 m de hauteur. L’album en rendu Forward+ donne 39 vues, 49 contrôles, sortie normale. Le dallage suit maintenant la galerie, la sous-face du 003 reprend son appui au-dessus du fût et le point de vue s’ouvre entre les arbres.
- Les sélections de la campagne de Marome et de la forêt du sud avaient 3 501 centres en commun. Le grand couvert a priorité sur le feuillu bas au même point. Les dégagements de la tour, de la trouée et du décor de la route écartent aussi 80 centres. Sur les 40 498 centres restants, quatre ont changé d’essence ou de taille par espacement des arbres voisins. `outils/horunka/ressources.py` refuse maintenant la superposition de deux troncs.

Deux passages courts avant et deux après dans le projet Windows, GTX 1070 en Équilibré à 100 %, mêmes neuf poses en mouvement, `--abords --taran --cadence --mesure=2`. Mesures en millisecondes par image. Au bois, le premier relevé passe de 28,21 à 20,84 millions de primitives et de 611 à 598 appels. La charge reste élevée. La médiane de la lisière monte légèrement et le balcon varie entre passages. La seconde passe comprend également le dallage et la sous-face de la tour. Des travaux en arrière-plan ont pu peser sur ces chronos. Ne pas attribuer tout le gain à un seul changement, ni le généraliser au casque et aux profils hauts.

| Station | Médianes avant | Médianes après | 95ᵉ centiles avant | 95ᵉ centiles après |
|---|---:|---:|---:|---:|
| Balcon | 9,83 et 9,85 | 9,79 et 11,16 | 10,82 et 10,91 | 10,96 et 12,20 |
| Grands fûts | 17,88 et 18,39 | 17,60 et 17,64 | 18,56 et 19,36 | 18,75 et 18,74 |
| Lisière | 14,64 et 14,75 | 14,85 et 14,90 | 15,60 et 15,76 | 16,14 et 16,00 |
| Bois avant la porte | 24,08 et 23,69 | 19,99 et 19,87 | 25,64 et 25,41 | 20,94 et 20,96 |
| Porte du bois | 10,69 et 10,79 | 9,96 et 9,61 | 11,70 et 11,73 | 10,71 et 10,45 |
| Place | 15,61 et 15,52 | 13,18 et 13,23 | 16,62 et 16,54 | 14,35 et 14,31 |
| Source | 15,08 et 15,42 | 13,67 et 13,51 | 16,61 et 16,29 | 14,45 et 14,50 |
| Escalier | 8,59 et 9,16 | 8,26 et 8,25 | 10,03 et 10,18 | 9,55 et 9,29 |
| Porte est | 21,63 et 20,97 | 16,81 et 16,86 | 23,10 et 22,66 | 17,89 et 18,09 |

## La place et la chambre de Taran

Essais du 29 décembre dans le projet. La [chambre de Taran](passages.md#taran-de-la-porte-du-bois-au-tapis) se rejoint à pied depuis la place. Au premier essai, la capsule butait contre le plancher à Z 7 909,88 m. La rampe finissait derrière le nez du palier. Le dernier des quarante girons rejoint maintenant le plancher à sa hauteur.

- `--abords --taran` passe 167 contrôles après correction et après la seconde passe de détail. Les 46 approches de porte se parcourent à l’aller et au retour. Quatre visées depuis la chambre couvrent la table, la place, le tapis et ses outils. Les murs de la mesa portent au nord, à l’est et à l’ouest. Les portes des maisons restent closes.
- `--abords --taran --album` puis le même contrôle avec `--leger` produisent chacun 51 vues et passent 70 contrôles. Les trois échelles de la mini-carte, le plan de la chambre, la jonction des tuiles et les vues du soir sont compris. Les deux programmes se ferment normalement. Le plan de la vallée est maintenant réparti entre six textures.
- Les secteurs passent neuf contrôles, dont 7 419 sondes et 2 727 vérifications de joints. À l’arrivée, 36 secteurs sur 11 674 et 2 788 triangles de terrain sur 1 180 434 sont actifs. Les 21 contrôles de charge couvrent 8 583 336 décisions de relais. La forêt passe 65 vérifications et la galerie 37, dont les deux boutons dont le test était devenu caduc après l’ajout de stations. La stéréoscopie simulée passe 37 contrôles. Le casque réel et les profils hauts restent à éprouver.
- La traversée générale `--abords` passe 233 contrôles. Cette série ne comprenait pas encore de reprise de halte à Taran. La limite historique de lecture de 2 400 m autour d’Urbus est insuffisante pour les nouvelles destinations. Reprendre ce point avec le parvis.

Sur la GTX 1070 en Équilibré à 100 %, deux parcours courts de neuf poses en mouvement avec `--abords --taran --cadence --mesure=2` donnent les valeurs suivantes en millisecondes par image. Le bois avant la porte est la première priorité d’optimisation. Les valeurs sont des mesures locales dans le projet, sans garantie de cadence sur l’ensemble de la promenade.

| Station | Médianes | 95ᵉ centiles | Primitives du premier passage (millions) |
|---|---:|---:|---:|
| Balcon | 9,92 et 9,76 | 10,78 et 10,55 | 4,33 |
| Grands fûts | 17,27 et 17,43 | 18,39 et 18,50 | 16,54 |
| Lisière | 14,45 et 14,78 | 15,62 et 15,76 | 13,78 |
| Bois avant la porte | 22,39 et 22,35 | 24,01 et 24,34 | 26,36 |
| Porte du bois | 10,34 et 10,18 | 11,32 et 10,64 | 8,52 |
| Place | 12,50 et 12,62 | 13,45 et 13,68 | 8,21 |
| Source | 14,89 et 15,34 | 15,87 et 16,74 | 12,95 |
| Escalier | 8,69 et 8,58 | 9,86 et 9,60 | 4,63 |
| Porte est | 12,17 et 12,34 | 12,70 et 13,42 | 11,91 |

## Export de la forêt et du défilé

Le 29 décembre, l’exécutable Windows issu de `00b8f72` va de la [cuvette](passages.md#de-la-prairie-à-la-cuvette) à [l’éclaircie des cornes](passages.md#du-coude-de-pierre-à-la-forêt). Cette construction locale suit le dernier paquet de la fourche. Elle précède le chantier de Taran. Les 14 fichiers d’`Aincrad.zip` ont été contrôlés, 880 466 641 octets, SHA-256 `98edf2630140142ee3d99b073074f9b5e7526a6a3f37237f6c896c1ceb0bea85`. Pas de nouvelle publication générale.

Les 15 programmes d’essai terminent avec le code 0, sans écart dans les 1 000 vérifications exécutées. Certains contrôles de sol et de retour sont communs à plusieurs parcours.

| Exécutable Windows du 002 | Contrôles |
|---|---:|
| Défilé et forêt / cuvette / fourche | 62 / 60 / 62 |
| Marome et filon / pont / maison du nord et nef | 116 / 46 / 35 |
| Toits / chargement / contacts par secteurs | 22 / 21 / 9 |
| Abords depuis le 001 / vingt niveaux de la tour du 001 | 222 / 162 |
| Stéréo simulée Quest | 37 |
| Économie sur le PC, albums cuvette / forêt / Marome | 45 / 48 / 53 |

Les trois albums Économie ont produit 34, 38 et 44 images. Les deux arrêts tardifs observés depuis les sources ne se sont pas reproduits. Une reprise avec sortie détaillée en Économie depuis les sources a aussi quitté normalement. Le problème de fermeture reste intermittent. Sur l’exécutable, les 7 052 sondes de terrain ont donné 0,68 ms au 95ᵉ centile et un maximum de 14,51 ms lors de cet essai. Même sol, aucun contact manquant. Évaluation visuelle sur la machine disponible, sans validation Ultra de référence ni casque physique.

Réserve identifiée en préparant Taran. Le contrôle détaillé des plans de la galerie et de la nef avait gardé une sortie anticipée à 42 stations dans le programme des essais. Le trajet complet et le nombre actuel de boutons étaient contrôlés. L’ouverture individuelle de ces deux plans est à reprendre sur le lot suivant. Ce défaut de couverture n’affecte pas les commandes du joueur.

## La traverse et la forêt

La [forêt au bout du défilé](passages.md#du-coude-de-pierre-à-la-forêt) est testée depuis les sources du 002, après `25b224d`. Les sols sont joints à Z = 4 575 m sur 772 sommets, positions et UV communs. Les 11 256 secteurs représentent 1 148 250 triangles portants. À l’arrivée, 36 secteurs et 2 788 triangles restent actifs. Sur 7 052 sondes dont 2 595 aux coutures, aucun appui ne manque, écart maximal de 6,27 cm. Temps au 95ᵉ centile de 1,14 ms et maximum de 182,52 ms. Ce pic isolé demande une nouvelle mesure. Lors de trois entrées, 1 354 lots sont prêts sur 21 419, dont 1 062 visibles. Ouvertures de 4,82 à 5,27 s sur ce PC. Les 8 310 572 décisions de distance concordent avec la lecture exhaustive. La taille des banques et le temps de préparation restent à surveiller.

Le premier aller-retour passe sans choc mais deux rayons de 166 m touchent la limite de chantier à Z = 7 250. Cette barrière arrête le vol libre. La mesure reprend chaque direction jusqu’à 55 cm avant la première frontière. Les visées couvrent maintenant 183,25 m, 159,32 m et 162,19 m depuis la lisière. Cette portée doit croître avec le terrain. La vue à 4 200 m se juge aussi sur l’image, feuillages compris. La première série révélait une tour trop lointaine affichée à travers la brume malgré le réglage de portée. Le contrôle vérifie désormais la distance à sa boîte englobante au même titre que les bosquets. Depuis la lisière, elle disparaît à 750 et 1 800 m, apparaît à 4 200 m.

Après reprise, 62 contrôles de marche, visée, carte et pose au sol, 48 sur les 38 vues Forward+, neuf sur les secteurs et 21 sur le chargement sont réussis. L’aller complet du défilé représente 3 329,29 m simulés et moins de 2 cm d’écart vertical. La traverse et les premiers pavés sont pris dans les deux sens. Aucun essai au casque physique.

**Fermeture sur le rendu Mobile.** L’album Économie de la cuvette avait quitté normalement avant la dernière correction de la lèvre. À la reprise, 45 contrôles et 34 vues ont précédé un blocage à la fermeture. Le seul processus de test a été arrêté après observation de ses 31 fils en attente. L’album de la forêt a également donné 48 contrôles sans écart et 38 vues, puis le contrôleur a arrêté le processus au délai de 218 s malgré la clôture du journal. Les deux sorties restent en échec. La cause n’est pas identifiée. Diagnostics locaux conservés hors dépôt. Reprendre sur l’export et vérifier la fin effective du processus.

## La mesa et le défilé

Sur la branche du 002, à la suite de `fc6a3dc`. La bande sud partage son bord à Z = 2 675 m avec la [cuvette](passages.md#de-la-prairie-à-la-cuvette). Les 772 sommets du raccord ont les mêmes positions et les mêmes UV. Le relief et son décor sont exportés depuis [Bassin](../../sources/plateau/Bassin.blend). L’accès libre sur le versant suit 102 points depuis le 500ᵉ point de la voie du bassin et monte de 2,60 m à 24,94 m. Sa longueur dans le plan est de 201,21 m. Cet accès imaginé ne fait pas augmenter la longueur officielle du tracé de la carte.

Premier essai. Les 18 voies disposent de trois profils de contrôle, à l’axe et de part et d’autre. Le contrôle échoue désormais sur un obstacle même si la hauteur du sol est exacte. Les bords de la voie `bassin` donnent un écart maximal de 5,36 cm sur 1 692 contacts et ceux du défilé 3,29 cm sur 123 contacts. Les 5 928 sondes des secteurs, dont 2 178 aux raccords, retrouvent les appuis de la rampe et des voies. Les quatre poses depuis la caméra libre sont vérifiées aux Dents, au centre de l’ovale, au seuil du défilé et sur la mesa.

Trois visées sont d’abord signalées en défaut. La fonction de pose refusait les normales trop inclinées, y compris loin sous la ligne de vue. Le contrôle suit maintenant le segment réel depuis un œil à 1,50 m, au centre et à deux angles du carré de 1 m entourant le point de la V1. La requête de vol charge les secteurs traversés. Les neuf segments atteignent une cible à 25 cm au-dessus du sol aux deux extrémités et au centre de la cuvette. La marche et le menu passent ensuite 57 contrôles. Les feuillages sans contact se jugent à l’image.

La première série visuelle montre des pointes au pied des parois, des ressauts trop réguliers sur les Dents, un couvert discontinu dans les pâtures et un chevauchement de la dernière ligne de destinations avec la mention des sources. Le pied du relief a été repoussé derrière le parement, les bancs de grès inclinés et des touffes ajoutées dans le vent. Le voyage rapide dispose de pages, avec accès direct à la page du lieu sélectionné.

Après élargissement du pied des parois, le nouveau contrôle détecte une obstruction effective vers le sud. La ligne des yeux passait 1,37 m sous un pli du terrain près de Z = 4 302 m. Le raccord de la paroi commence maintenant à Z = 4 311 m. La dernière construction retrouve les 57 contrôles, dont les neuf visées, et 45 contrôles sur 34 cadrages. L’écart maximal sur les profils de la voie du bassin est ramené à 1,08 cm. Les 211 contrôles du parcours général, réalisés avant cette dernière reprise de la lèvre, couvrent les 16 accès de la carte. La dernière scène présente 9 251 secteurs de contact, 968 000 triangles de terrain, 457 maillages dans 28 banques pour la tour et la vallée et 5 952 sondes sur les chemins.

## Export de la fourche et du ravin

Sur Windows, le parcours de la branche `decors/002-reliefs` au commit `fc6a3dc` a été exécuté sur le binaire livré. Les 11 séries totalisent 756 contrôles réussis, avec 58 sur la boucle, 112 à Marome, 9 sur les secteurs, 37 en stéréo simulée, 22 sur les toits, 37 dans la galerie et la nef, 21 sur le chargement, 43 autour du pont, 202 sur les abords, 162 dans la tour et 53 sur les 44 vues de Marome en Économie. Le contrôle automatique des voies signale les écarts de hauteur. L’accessibilité de chaque bord doit être réexaminée dans le lot suivant, car le premier signalement d’un obstacle dans le journal ne changeait pas à lui seul le verdict du profil.

Les 4 882 sondes sur l’exécutable retrouvent les contacts de la boucle, dont 1 815 aux coutures. Écart maximal de 6,27 cm. Sur ces déplacements, le 95ᵉ centile du suivi des secteurs atteint 0,726 ms et la pointe 16,942 ms. La stéréo sur écran ne mesure ni le confort en casque ni la cadence du mode Ultra sur l’autre ordinateur.

Archive Windows locale `Aincrad.zip`, 14 fichiers vérifiés, 836 231 183 octets, SHA-256 `f76946057b3c9ad61055036efc0a4c351120b3416fffaa6f06b195e250824aee`. La limite jouable au sud reste à l’amorce de la voie du bassin. Cet export précède les travaux de la cuvette.

## Texture des chemins de la fourche

29 décembre, sur le périmètre de `3ad3a90`, après intégration de `origin/main` par `1f2ca75`. Le champ de distances des voies passe de 7 920 × 5 472 échantillons R8 à une texture de 1 980 × 1 914 et une table RG8 de 124 × 86. Les données brutes des deux textures demandent ensemble 3 811 048 octets contre 43 338 240, soit 91,2 % de moins. Ce calcul exclut les autres textures, les allocations du pilote, les géométries et le temps de rendu. Le fichier livré passe de 969 939 à 564 076 octets.

Le nouveau lecteur reconstitue exactement l’ancien champ, bords des tuiles compris, avec les mêmes coordonnées d’origine. Dix-huit cas complémentaires couvrent les images uniformes et aléatoires de 1 à 777 pixels de côté, dont des dimensions multiples de 64. Les 5 371 sondes des pistes et accès de Marome passent. Le calcul du plan par bandes de 128 lignes avec rappel d’une ligne voisine reproduit les 4 337 × 3 063 pixels du plan précédent.

Sur les 41 vues à 1 440 × 810 de la fourche avant et après le changement, l’écart moyen absolu des canaux RVB sur une vue a une médiane de 0,016 et un maximum de 0,061 sur 255. Quelques valeurs individuelles diffèrent davantage, jusqu’à 140. Les images comprennent les herbes, l’ombre et la lumière. La comparaison porte sur toute l’image, sans attribuer chaque différence au changement de texture. Aucun joint apparent sur les cadrages relus. La fidélité du champ de distances est contrôlée séparément sur les valeurs avant filtrage.

Avec le nouvel atlas, les deux séries de la fourche comptent chacune 50 contrôles réussis et 41 captures, en Équilibré et en Économie. Les 44 vues de Marome et du filon en Équilibré passent 53 contrôles. Les essais sur les deux moteurs de rendu ont lieu sur la même GTX 1070.

## La boucle de la fourche

29 décembre, après `64c38c5`. Les [deux rives](passages.md#la-fourche-et-le-fond-de-la-faille) desservent la fourche à 1 403,66 m du creux et à 2 380,49 m par la route des relais depuis Marome. Le chemin du couloir rejoint celui du creux, à 46 cm du point d’échantillonnage le plus proche. La même chaussée poursuit jusqu’à la fourche. Les deux amorces suivantes mesurent 115 m vers le bassin et 145 m vers l’ouest. Depuis le fond du ravin, un parcours indépendant de 745,25 m au sol en projection horizontale rejoint la rive haute. Pente maximale mesurée sur les tronçons de cette ligne, 10,23 %.

Le premier essai retrouve les largeurs de marche sur les 17 voies de surface. Sur la remontée, aucun choc ni pas perdu dans les deux sens. Trois défauts sont relevés. Deux barrières étaient derrière la limite de marche. Les marges des boutons de la carte laissaient les surfaces de clic se recouvrir. Le générateur utilise maintenant le premier échantillon après le dernier pas de la piste et vérifie que les deux pieds de chaque échalier sont à l’intérieur. La carte répartit ses six groupes sur deux lignes et réduit les marges intérieures.

Le premier passage sur le terrain découpé retrouve les 4 882 appuis dont 1 815 sondes de couture. Au départ, 36 secteurs sur 7 060 sont chargés, soit 2 788 triangles de contact sur 764 654. Le maximum observé en sondage à distance atteint 92 secteurs. La pointe de 243 ms sur un déplacement du test demande une reprise des mesures après les opérations de disque. Le résultat ne préjuge pas du temps d’une image en jeu.

Après correction, la marche de la fourche passe les 58 contrôles, y compris quatre atterrissages. La deuxième mesure sur le terrain donne un 95ᵉ centile à 1,289 ms et une pointe à 53,812 ms. La [vue du départ](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/fourche_depart_ravin.png) suit la direction du lit. Le cairn a été décalé à 4,62 m du tronc et les derniers bancs rocheux ont été enfoncés dans le versant. La reprise sur cette géométrie donne de nouveau 58 contrôles réussis, 50 pour les 41 vues et 9 pour les secteurs. Sur les mêmes 4 882 sondes, on retrouve tous les appuis avec un écart maximal de 6,27 cm, un 95ᵉ centile de 1,168 ms et une pointe de 31,666 ms. Les variations entre essais ne permettent pas d’attribuer l’écart de durée à une cause précise.

Les trois lignes de jonction aux coordonnées X = −425 m, Z = 900 m et X = 1 220 m partagent respectivement 328, 772 et 748 sommets, positions et UV comprises. Avant le déplacement du cairn, les 21 contrôles du chargement donnent 5 515 808 choix de relais sans erreur. Vérifier de nouveau sur l’exécutable après le rangement du champ des chemins.

## De la jonction au filon

29 décembre, sur le chantier du 002. Les [accès au village](passages.md#de-marome-au-filon) reprennent une seule chaussée jusqu’à la place. Depuis le carrefour d’Urbus, le tracé mesure 2 872,03 m. Le dernier tronçon de 1 588,58 m porte aussi le nom de voie des provisions. Le centre du village est à 2 999,55 m à vol d’oiseau du centre d’Urbus. La rue du bazar ajoute 50,16 m jusqu’à l’approche du seuil. La mine est à 560,28 m par le chemin. Les 125 premiers mètres vers le relais restent ouverts.

Dans le projet, `--abords --marome` réussit les 57 contrôles, dont les parcours aller et retour des rues et les deux sens autour de l’enclume. L’album réussit ses 42 contrôles. Les vues montrent des sols trop verts sous la halle et entre les portes ainsi qu’un front de taille très isolé. Reprendre le détail du sol, les façades et les raccords rocheux avant de continuer. Les tests de secteurs et de chargement passent respectivement 9 et 21 contrôles.

La nouvelle banque orientale recoupe les trois précédentes à X = 1 220 m. Le contrôle des segments et des UV0 relève 328 sommets à l’ouest, 772 au sud et 734 à l’est. Les 3 798 cellules de contact regroupent 404 302 triangles de terrain. Le contour couvre 48 centres de repères sur 129, 24 tracés entiers et 7 partiels, soit 14 330,85 m sur 57 366,74 m de tracés de surface, recouvrements compris. Cette longueur ne mesure pas la finition du décor.

### Finition de la place et du filon

Le [calcul des accès](../../outils/plateau/cours_marome.py) part des rues et évite murs et troncs sur une grille de 50 cm. Le tracé se simplifie seulement si le segment laisse les obstacles à distance. Le [générateur des jardins](../../outils/plateau/marome_jardins.py) s’écarte de ces voies lors de la pose des murets. Le dessin des sentiers, le matériau du sol et le contrôle de marche utilisent les mêmes points. De la rue au pied des seuils, les 22 branches mesurent au total 343,05 m. Elles ne s’ajoutent pas aux longueurs de référence de la V1.

Premier essai de cette passe, 44 allers ou retours réussis aux portes, deux défauts ailleurs. Au faîtage du puits, le contact tombait sur l’extrémité d’un pan de toiture dont la normale verticale valait 0,52. Le faîtage a reçu son propre appui. Sur les derniers mètres vers la veine, le test intervertissait altitude et profondeur. La lecture de la position a été corrigée dans le test. Les deux albums de 42 vues, en Équilibré et Économie, avaient chacun passé 51 contrôles. Les étais d’abord engloutis dans la roche ont été avancés et reliés à la coupe par des traverses. Une charrette permet de lire la taille des déblais.

Après correction, les 109 contrôles de marche et de repérage passent dans le projet, dont les 44 trajets aux maisons, le tour du puits dans les deux sens, ses trois contacts de toiture et l’aller-retour depuis le terminus de la mine jusqu’à 3 m de la veine. Les 44 vues finales totalisent 53 contrôles réussis. Les 1 458 sondes des sentiers et les 1 191 sondes des rues tombent dans la texture du chemin. Les trois coutures et les 3 798 secteurs de contact sont conformes. Les ressources de la tour et de la vallée totalisent 393 maillages dans 26 banques.

### Export Windows de Marome

Sur la branche `decors/002-reliefs` au commit `64c38c5`, avant la boucle de la fourche. L’exécutable local passe 109 contrôles à Marome, 9 des secteurs, 22 des toits d’Urbus, 37 de la galerie, 21 de chargement, 40 du pont, 191 des abords et 162 de l’ascension aller et retour. Les 37 contrôles stéréo avec le profil Quest sont une simulation sur écran. Le port du casque, le confort et les performances d’Ultra ou Max sur le PC de référence restent à éprouver.

Lors des trois ouvertures du plateau 002, les durées mesurées sont de 2,095 s, 2,197 s et 3,376 s. Le test sans affichage retrouve 10 751 lots et 4 171 388 décisions de visibilité conformes. Il ne relit pas les transformations sur la carte graphique. Les essais sont réalisés sur une machine partagée et ces durées ne constituent pas une comparaison à charge égale.

Les 44 vues du profil Économie sur l’exécutable passent leurs 53 contrôles. L’archive locale `Aincrad.zip` contient 14 fichiers vérifiés, 822 742 157 octets. SHA-256 `ec766e83eb2c3fb0b4e90a565532ec84e9f3bda4ad569a34e1460a1ae79d5f64`. La [place](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/marome_place_marome.png), les [jardins en fin de journée](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/marome_soir_porte_vermeil.png) et la [charrette](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/marome_charrette.png) sont illustrés avec les vues du projet en Équilibré au même stade.

## Des Boucles de l’est à la jonction

29 décembre, après `0cfb73c`. [Marche et provenance](passages.md#les-boucles-de-lest). La sortie est part au bout de la rue de l’auberge, à 150 m du centre. Le trajet V1 de 1 451,466 m rejoint la piste du sud à 1 095 m à l’est et 950 m au sud de l’arche. Garder la jonction exacte et l’échantillon voisin à 22,5 cm de là. La piste de Marome est ouverte jusqu’à 1 333,622 m du carrefour, celle des terrasses jusqu’à 539,79 m du coude. Le contour inclut 40 centres sur 129 et 10 445,79 m sur les 57 366,74 m de tracés de surface, tronçons communs compris. Ce résultat précède la construction du village.

Le [guide Godot d’import des images](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_images.html) décrit les effets de la compression avec perte sur les textures de données. Le [générateur du plan](../../outils/plateau/urbus_carte.py) livre ici la distance à la piste la plus proche en R8 à deux échantillons par mètre, compression sans perte. On ramène chaque distance à la largeur du matériau avant de prendre le minimum. Le champ conserve les deux axes aux croisements, y compris le raccourci de la porte est à travers la prairie. La vérification contrôle 642 points sur les trois pistes. Un seul terrain continu porte la marche.

Premier essai, 35 contrôles de déplacement et 31 de vues. En revenant de la jonction, les deux chaussées se distinguent du ciel mais le regard trouve peu de repères. Reprise de la hauteur des Boucles, des pierres de la piste des fossiles et de la borne bicolore. La [leçon B3D101 sur les assises](https://www.b3d101.org/en/2.8/Learn/Blender2.8/well.html) a servi pour alterner plusieurs longueurs de pierre et décaler les joints le long des deux murets. Le second essai passe 38 contrôles de la sortie est, 41 de la rose et 9 des secteurs, avec 2 247 appuis dont 849 contrôles sur les joints ou juste à côté. Une série de 30 vues du jeu donne 41 contrôles sans écart. Reste à dégager les fleurs devant les émaux et à adoucir les facettes de la hauteur.

### Éclairage des pentes et partage des sommets

Le troisième passage dégage le [devant de la borne](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/est_sous_laiton.png) en conservant les touffes des côtés. Pour l’éclairage, la [référence Blender 4.5 des maillages](https://docs.blender.org/api/4.5/bpy.types.Mesh.html) guide l’application de normales par sommet. Le gradient tient compte de l’espacement irrégulier et se calcule sur la grille continue avant le découpage. Seul le terrain reçoit ces normales. Les parois et les pierres gardent leurs propres arêtes.

Le [comparateur de terrain](../../outils/plateau/couture_002.py) avec `--temoin` relit les triangles des trois GLB avant et après. Les 864 526 triangles de relief ont gardé exactement leurs sommets XYZ et leurs UV0 dans le même ordre. Les 328 sommets de couture ouest et 812 du sud sont conformes. Les trois banques complètes passent de 245 175 448 à 158 212 088 octets, soit 35,47 % de moins. Le changement de lumière est visible sur la pente des Boucles. Cette mesure de taille ne donne ni gain de cadence ni mesure de la mémoire GPU.

Après la reprise de l’éclairage, les Boucles passent 38 contrôles de marche et 41 d’album pour 30 vues. Les 9 contrôles des secteurs, les 180 des abords et les 162 de l’ascension passent aussi dans le projet.

## Contacts par secteur du 002

Le 29 décembre, après `95b06e6`, la [construction du sol](passages.md#contacts-du-terrain-du-002) donne 2 699 cellules non vides et 303 770 triangles, tous vérifiés contre les trois GLB. La lecture de 2 453 782 octets de fichier complet est évitée en jeu grâce à l’index. Au seuil, 36 cellules portant 2 788 triangles remplacent les 303 770 triangles du terrain chargés précédemment. Les maillages visibles restent en mémoire.

Dans le projet, `--abords --secteurs` fait parcourir les dix pistes au regard tout en laissant les pieds à l’arrivée. Les 1 451 sondes comprennent 546 lectures au droit des limites de cellule et à ±8 mm. Aucun appui manqué, aucun chargement de rattrapage lors des sondes proches. Écart maximum de 6,27 cm aux hauteurs du tracé. Le suivi atteint 92 cellules et 31 564 triangles au plus puis retrouve le compte de l’arrivée. Le temps local de mise à jour des contacts au 95ᵉ centile vaut 1,19 ms, le pic 8,76 ms. Ces mesures portent sur le code des secteurs, hors rendu et physique de l’image entière.

Trois réouvertures de la vallée, avant puis après, donnent 2,916 / 2,890 / 3,574 s puis 2,939 / 2,544 / 2,706 s. La médiane de la partie assemblage des trois banques de surface passe de 1,895 à 1,209 s. Les autres travaux de la machine, les caches et les lectures rendent les temps globaux variables. Seule la réduction du nombre de triangles physiques en mémoire est établie sur tous les passages. Le relais de végétation conserve 3 275 496 décisions conformes au témoin. La galerie passe ses 37 contrôles et la promenade de la rose ses 38 contrôles avec le nouveau sol. Après correction d’une erreur de typage dans le contrôle des joints, la traversée générale passe ses 175 contrôles.

### Export Windows de la rose

Le ZIP local du 29 décembre correspond à `0cfb73c` et à la branche du plateau 002 avant les Boucles de l’est. Les quatorze fichiers ont été relus et comparés à l’export testé. Taille 802 578 013 octets, SHA-256 `6c051c10c31944fe17e10045e16a0213c2bd610bbce804f805374331ac462b75`. Le jeu se lance par `Aincrad.exe`.

Sur ce binaire, 9 contrôles des secteurs, 38 du coude et de la rose, 37 des passages d’Urbus, 21 du chargement, 37 en stéréo simulée, 175 des abords et 162 de l’ascension passent sans écart. Trois réouvertures prennent 1,871 / 1,917 / 1,931 s. Sur les trois parcours accélérés du sol, les 95ᵉ centiles des mises à jour des contacts valent 0,935 / 1,262 / 1,740 ms. Pics de 156,599 / 13,887 / 27,485 ms. Le premier pic appelle un suivi en jeu. Sa cause reste inconnue. Les trois parcours retrouvent les mêmes 36 secteurs au seuil et ne perdent aucun des 1 451 appuis. Le casque réel et les grands profils restent à éprouver.

## La bifurcation des fossiles

29 décembre, chantier 002. [Accès et vues du jeu](passages.md#la-bifurcation-des-fossiles). La piste commune des fermes utilise les premiers 775,72 m de `marome`. La limite de promenade passe de l’échantillon 25 au 165, à 824,149 m du carrefour. Le départ de `falun` ajoute 44,983 m vers le nord-est. La [carte](../cartes/002-v1/donnees/reperes.csv) place le centre de 39 repères sur 129 dans le contour. 8 604,86 m sur 57 366,74 m de tracés de surface y passent, y compris les portions communes à plusieurs itinéraires. La marche se mesure séparément. Les deux interfaces du terrain conservent 328 et 792 sommets de position et de texture identiques.

Première version, 37 contrôles de déplacement et 24 de rendu. La pierre se perd dans les herbes depuis le départ. [Rotation autour d’un axe dans Blender](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html) pour répartir les douze pointes et [édition proportionnelle](https://docs.blender.org/manual/en/latest/editors/3dview/controls/proportional_editing.html) pour relever le terrain à 4,39 m sur la butte avec une transition douce qui préserve les hauteurs routières. Le chemin de pierres permet de la repérer de loin. À hauteur d’œil depuis la bifurcation, on découvre le motif seulement en montant. Les 15 vues de la seconde passe incluent la mini-carte, le plan, la marche, le vol et le soir. Le repère 27 ouvre le plan des pâtures après le passage par la carte de la maison.

La traversée générale donne 175 contrôles sans écart. L’essai ciblé révèle ensuite un arrêt sur le rebord du disque. Élargissement de la base du contact jusqu’aux pierres périphériques et ajout du franchissement dans huit directions. Le nouvel essai ciblé passe ses 38 contrôles, y compris les quatre marches de la bifurcation sans choc, la montée et la dépose en vol. Les 498 sondes sur la piste de Marome et 30 sur le départ de `falun` restent respectivement à 2,11 cm et 0,95 cm au plus des cotes attendues.

## La maison du nord et la nef

Le 29 décembre, essais sur le projet après l’ouverture des [deux passages d’Urbus](passages.md#de-la-maison-du-nord-à-la-crête). À la première descente, le retour de la paroi de l’escalier coupait le premier coude. Après recoupe, six pas de simulation restaient sans appui au changement de direction. La tangence de la capsule sur la pente faisait perdre quelques centimètres à la sortie latérale. La rampe s’arrête à présent sur les derniers 24,4 cm de marche, avant le virage. Sur le trajet final, 73,14 m à l’aller, 73,10 au retour, aucun choc, aucune perte d’appui et aucun rattrapage. Écart vertical mesuré aux points de contrôle inférieur à 3 mm.

Le trajet complet de la rue du nord au disque, le retour par l’échelle et la visite de la nef passent 36 contrôles, y compris le demi-tour à la montée et la reprise d’une halte enregistrée au fond. Les deux sols restent aux mêmes coordonnées qu’en V1, avec les contacts de la surface suspendus dans la galerie. La nef est directement reliée à la place. Quatre rayons depuis les yeux traversent l’ouverture jusqu’au voisinage de l’arche. Le premier essai s’arrêtait au contact du verre. Le second contrôle la position du vitrage, les limites de l’ouverture puis le reste du segment. Aucune collision dans les deux volées, 51,63 m au retour.

L’album comprend 18 vues pour 55 contrôles. Un défaut d’automatisation accédait à l’ancien bouton des passages après l’ouverture directe du plan par **M**. Le contrôle utilise maintenant le même plan que le visiteur. Une dernière reprise du [plan de la nef](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/urbus_plan_nef.png) a déplacé l’annotation de la fenêtre qui sortait du cadre. La série dédiée à la nef passe 16 contrôles pour cinq images.

### Export Windows des passages du 002

Au commit `1b096b9`, contrôles sur le même binaire. Galerie 36/36, nef en rendu léger 16/16, toits 22/22, rues d’Urbus 27/27, abords 169/169, ascension 162/162, raccords 45/45, stéréo simulée 37/37. Les 14 fichiers de l’archive locale ont été vérifiés. Taille 799 892 936 octets, SHA-256 `3ef26553d2c8977e8c727208366153bf60faae7143135cb7f5f086a9d2cb9ecb`.

Le lot de finition suivant ajoute le dressoir et les pièces de bois, les deux regards décalés à la fenêtre et un essai d’éclairage à la lanterne dans la salle souterraine. Le trajet passe 37 contrôles et les 22 vues passent 60 contrôles dans le projet. L’appui reste continu en passant devant les jarres, dans la descente et au retour. Le plan de la nef place le nom de la fenêtre au-dessus du tracé. Les 15 contrôles de chargement passent. Les trois temps de réouverture du projet vont de 2,94 à 5,28 s sur le poste partagé, dont 0,46 à 2,35 s pour les mêmes contacts à l’ouest. Cette variabilité et la différence entre le projet et l’export ne permettent pas de mesurer ici le seul coût des petits ouvrages. Reprendre les contacts de la vallée avant de charger le village de Marome.

## Coût des pâtures après le pont

Sur le binaire du 29 décembre, trois passages par version en alternant l’ordre sur la GTX 1070. Même contenu, mêmes directions, profil Équilibré à 100 %, 144 images par station. Pour répéter le trajet, ajouter `--savane --pont` à `--abords --cadence --mesure=2`. Le lot précédent est `d7acf8e`. Le suivant regroupe les pailles par carrés de 96 m après le choix de détail dans chaque maille de 32 m. Le [tutoriel Godot sur les MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) signale le compromis entre le regroupement et l’élimination des éléments hors champ. Les tiges proches gardent leur découpage. Les médianes de chaque mesure portent sur les trois passages.

| Station | Appels avant → après | Millisecondes par image avant → après | 95ᵉ centile avant → après |
|---|---:|---:|---:|
| Carrefour | 799 → 675 | 12,93 → 12,59 | 14,53 → 13,70 |
| Coude ouest | 1 170 → 1 011 | 14,68 → 14,06 | 17,72 → 15,20 |
| Grandes herbes | 897 → 744 | 12,44 → 12,15 | 15,15 → 13,42 |
| Savane | 552 → 442 | 11,28 → 10,65 | 14,05 → 11,63 |
| Prés sud | 532 → 406 | 11,76 → 10,74 | 14,62 → 11,68 |
| Pont | 349 → 349 | 9,98 → 9,42 | 13,02 → 10,90 |
| Sous la voûte | 306 → 292 | 10,57 → 9,98 | 13,45 → 10,75 |
| Bosquet | 343 → 344 | 15,90 → 15,76 | 19,58 → 16,34 |

La charge varie même là où le nombre d’appels ne change pas. Le PC est partagé, avec notamment des exports pendant certains essais. L’amélioration des temps ne peut pas être attribuée au seul regroupement. Le bosquet atteint encore 15,38 millions de primitives. Sur 214 groupes et quatre profils, les contrôles portent sur 3 092 360 décisions de visibilité. La première tentative de lecture des matrices sans rendu a retourné des identités. Dans ce mode on vérifie les effectifs, les modèles et les seuils. Le passage graphique relit aussi les axes et positions de 291 376 exemplaires sélectionnés au cours de la visite, retours et grands sauts compris. Les deux tests sont complémentaires.

### Export Windows des pâtures

Exécutable du chantier `decors/002-reliefs` au code de `5c82353`, après les corrections d’instrumentation. Les quinze contrôles de chargement passent aussi bien en mode sans rendu que sur le bureau graphique séparé. Les 291 376 transformations sont lues dans le second passage. Contrôles sur ce binaire, sans écart relevé au pont (35), aux abords (169), sur la liaison par les vingt niveaux (162), aux raccords (45), à l’ouest (37) et en stéréo simulée (37). L’archive locale de 798 596 098 octets contient 14 fichiers vérifiés. SHA-256 `c2ea1ef5c9041d9b98da6f50573cc861d00281ba14732c39d9e11e78945758c8`. Elle précède l’ouverture de la maison du nord. Validation sur casque réel et sur le PC de référence Ultra en attente.

## Finition du creux et de la faille · Phase 7

Le 29 décembre, l’essai sur le projet retrouve 109 arbres supplémentaires dans les quatre quadrants à moins de 57 m du coude. Le premier tronc est à 8,84 m. Piste de descente parcourue dans les deux sens sans choc ni reprise, écart vertical maximal de 6,3 cm. Les deux poses et les deux trajets dans la faille passent. Total 35/35 pour la promenade du pont. Album 34/34 pour 29 vues de jour, du soir, en vol ou sur plan. [Points de vue et limites des sources](passages.md#le-pont-naturel-et-le-creux-aux-arbustes).

## Des pâtures au creux · Phase 6

Le 29 décembre, la poursuite de la piste au sud raccorde le pont et le creux. La [carte du jeu](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/pont_plan_pont.png) regroupe les départs par région. La vérification géométrique des GLB retient 328 sommets et 327 segments à X = −425 sur 1 650 m puis 792 sommets et 791 segments à Z = 900 sur 4 550 m, en position et en UV, jonction triple comprise. Le contour contient 37 centres parmi les 129 de la V1 et 7 214,45 m de tracés de surface sur 57 366,74 m. Cela mesure une emprise, pas la qualité de chaque lieu.

Le premier sondage a manqué quatre contacts sur la diagonale de triangles à plat. En cas d’échec dans la vallée, le rayon est repris 2 mm de chaque côté. Il faut deux faces praticables du même corps à moins de 3,6 mm d’écart vertical. Le pont retrouve ses 78 appuis sur 26 profils. L’essai du pont passe 34 contrôles dont 96 m à pied sous le tablier dans chaque sens et deux atterrissages à la même verticale. Parcours des abords 169/169 et chargement 14/14 dans le projet. Album 31/31 et 26 vues après déplacement d’une caméra initialement sur la pente. À la sortie, le bosquet de la V1 paraît trop lointain pour border le creux.

## Finition du vallon · Phase 7

Le 29 décembre, le premier essai après le relief a trouvé un contrefort en travers de la voie au point 120. Le générateur réserve désormais la distance à la piste, la demi-longueur d’un segment et la largeur du passage avant de construire chaque avancée. Les 423 points testés dans le vallon redeviennent libres. Le parcours dédié passe 34 contrôles. Il atteint à pied la lèvre sud du guet, sonde le regard vers le fond et revient par la rampe ouest. Depuis le point local (−1 640, 9,647, 744,101), le rayon atteint (−1 640, 3,2, 750) sans obstacle. [Positions et rendus](passages.md#la-savane-et-le-vallon-des-deux-roches).

Le relief lointain est visible au-delà de l’enceinte de la visite. La construction des contacts s’arrête désormais à une bande de sécurité de 16 m autour du contour, cellules tangentes comprises. Les trois scènes sont demandées ensemble. Les 506 176 triangles du terrain ont été comparés dans les GLB avant et après découpage, indépendamment de leur ordre. Mêmes positions, même orientation et mêmes coordonnées UV, dont 266 112 triangles du côté d’Urbus et 240 064 à l’ouest. Parmi eux, 186 508 conservent une surface de contact. L’épreuve de jointure contrôle toujours les 352 segments.

Dans le projet sans écran, deux séries dédiées de trois réouvertures donnent 3,42 / 3,56 / 3,48 s avant puis 2,24 / 2,07 / 2,40 s après. Le poids principal reste la construction des contacts. Les deux changements sont mesurés ensemble. Un premier passage avec d’autres travaux simultanés allait de 6,27 à 10,96 s avant le découpage. Ces résultats ne garantissent pas le temps de transition sur une machine occupée. Après découpage, les 2 591 840 comparaisons du relais des lots sont conformes. L’album du secteur donne 33 contrôles et 28 prises de vue. La traversée générale du projet compte 149 contrôles réussis.

### Export Windows avec le vallon

Essais sur le binaire du chantier `a53d2f7` avant la branche du pont. Sous Windows, 162 contrôles d’ascension, 45 de raccord, 149 des abords, 34 du vallon, 14 de chargement et 37 de stéréo simulée réussis. Médiane des trois réouvertures à 1,95 s. L’écoute, le casque physique et les essais sur un PC plus puissant restent ouverts.

Trois passages de chaque export dans un ordre alterné, mêmes conditions de vue que [la comparaison précédente](#mesures-sur-les-exécutables-avant-le-prolongement-à-louest). La GTX 1070 travaille sur une machine partagée. Les deux valeurs sont les médianes de la durée médiane et du 95ᵉ centile, en millisecondes par image.

| Poste | Avant la savane | Avec la savane |
|---|---:|---:|
| Jardin du 001 | 9,58 / 10,20 | 9,35 / 18,87 |
| Nef du 001 | 7,45 / 8,55 | 7,25 / 8,65 |
| Falaise | 11,29 / 12,00 | 12,29 / 13,73 |
| Marché | 12,81 / 13,43 | 13,96 / 15,68 |
| Place | 11,57 / 11,79 | 13,75 / 21,14 |
| Balcon | 9,35 / 9,79 | 9,41 / 19,70 |
| Sortie | 9,35 / 9,82 | 10,39 / 13,69 |
| Carrefour | 11,01 / 11,31 | 12,52 / 16,26 |
| Pâture | 10,23 / 10,54 | 11,66 / 14,84 |
| Coude | 11,78 / 12,11 | 13,99 / 15,49 |
| Herbes | 9,80 / 10,22 | 12,04 / 12,34 |
| Raccord | — | 11,37 / 11,80 |
| Grandes herbes | — | 10,47 / 10,68 |
| Savane | — | 10,74 / 11,02 |
| Goulet | — | 8,67 / 9,08 |
| Vallon | — | 8,24 / 8,59 |

Le témoin du jardin, où la géométrie n’a pas changé, signale une forte variabilité. Les mesures ne suffisent pas à attribuer les pics au seul agrandissement. La hausse des appels à l’ouest de la ville est réelle. Au troisième passage, la sortie à hauteur des herbes passe de 435 à 874 appels dans la même direction. Reprendre le découpage et la mise en visibilité sans raccourcir les portées.

## De la porte ouest au vallon · Phase 6

Le 29 décembre avec le projet Godot. Le [contrôle des GLB](../../outils/plateau/couture_002.py) confirme 353 sommets identiques en XYZ et UV et 352 arêtes continues sur les 2 250 m du raccord. Le [bilan de la V1](../../outils/plateau/couverture_002.py) trouve 32 centres de repères sur 129 dans le contour et 5 327,92 m sur 57 366,74 m de tracés de surface. Ces mesures en plan incluent les chemins qui traversent la zone sans avoir été réalisés.

Sur les trois pistes ouest, 612, 423 et 51 sondes libres. L’écart maximal entre le contact du terrain et la cote de chaque profil reste sous 7 mm. Le parcours indépendant `--abords --savane` passe 31 contrôles, dont la montée de 103 m par le flanc, le retour, le dénivelé du guet et l’atterrissage. La marche générale `--abords` en passe 146, avec six accès, sauvegarde de la halte, sept traversées sur la crête et retour jusqu’à l’arche. Les 29 côtés du contour sont éprouvés en vol.

Les 1 800 m du contrôle des silhouettes ne couvrent plus tous les lots depuis la place. Le premier essai supposait que chaque lot couplé était affiché au moins au loin. Après correction, le contrôle vérifie aussi la disparition des deux représentations hors portée. `--urbus --charge` réussit ses 14 contrôles, avec 2 651 592 comparaisons sans écart. Au seuil, 1 333 groupes prêts dont 1 041 actifs. Le chargement initial inclut encore les deux terrains et leurs contacts. À reprendre avant de multiplier les régions.

Les 28 premières prises de vue de la savane montrent la continuité des gerbes mais aussi une paroi lisse sous le guet et un accotement trop régulier dans le vallon. Reprendre les assises et les variations de sol en phase 7, puis comparer le résultat en marche.

## Suivi du paysage du 002 · Phase 5

Le 29 décembre, sur la branche `decors/002-reliefs`. Le parcours `--urbus --charge` ouvre la vallée depuis la carte et la libère trois fois. Après chaque réouverture, il simule 200 déplacements du regard de la falaise vers la porte sud. Les temps de suivi comprennent l’actualisation des lots, sans la marche, le rendu ou la synchronisation avec l’écran. Le nombre de lots actifs au seuil compte les représentations dans la portée du joueur avant élimination par la caméra. Aucune option personnelle n’est enregistrée.

| Mesure au seuil puis sur la ligne de sondage | Avant, projet | Après, projet à découpage identique | Après, export avec maisons réparties par 24 m |
|---|---:|---:|---:|
| Groupes de positions | 5 061 | 5 061 | 5 101 |
| MultiMesh préparés | 7 347 | 1 293 | 1 333 |
| MultiMesh actifs | 1 041 | 1 041 | 1 041 |
| Médiane des trois temps médians de suivi | 5,37 ms | 1,02 ms | 0,63 ms |
| Médiane des trois 95ᵉ centiles | 9,10 ms | 1,70 ms | 1,25 ms |
| Médiane des trois réouvertures synchrones | 2,19 s | 2,20 s | 1,48 s |

Le projet et l’export ne partagent pas le même mode d’exécution. La charge du PC peut varier. À découpage identique, la réouverture n’est pas sensiblement plus rapide. L’économie porte surtout sur la quantité de tampons de positions et le temps de calcul au fil du trajet. La géométrie des modèles reste en mémoire tant que la vallée est active. Ces essais n’établissent pas la capacité à charger tous les arbres du plateau.

Pour chaque boîte de végétation, la distance au prochain seuil donne une borne sur le trajet avant le prochain changement. La marche est arrondie au-dessus et la marge au-dessous, par pas de 4 m. Un saut de 512 m réexamine tout, une modification de profil réinitialise les seuils. Les 7 m de retrait sont conservés. Comparaison lot par lot à la recherche exhaustive sur 97 positions, quatre portées dont « Sans limite », aller, retour, changements de hauteur, petits déplacements et sauts. Aucun écart sur 1 963 668 vérifications à découpage initial et 1 979 188 sur l’export. Le projet contrôle aussi les deux représentations après Max. Aucun débit Max n’en est déduit.

En ville, les lots plus petits permettent aux [masques statiques de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html) déjà placés dans les murs de masquer les maisons qui se trouvent entièrement derrière. Le sol évite de lire la matière de terre quand sa contribution est nulle. Le halo humide près de la source la conserve. Même lumière, mêmes modèles et mêmes réglages de portée.

Le premier enchaînement complet a révélé une erreur du banc d’essai. À la fin de la marche, le contrôle d’atterrissage plaçait le visiteur sur le toit ouest avant de rechercher la porte de la falaise. Trois vérifications ont échoué. L’aller-retour depuis le niveau 20 conserve maintenant la position de fin de marche. La visite indépendante `--urbus` et sa variante `--toits` conservent le test de la lucarne et de la pose sur le toit.

### Mesures sur les exécutables avant le prolongement à l’ouest

GTX 1070, Windows, Forward+, profil 2 à 100 %, mêmes réglages et même itinéraire pour les trois exécutables. Dans `--ascension --cadence --mesure=2` et `--abords --cadence --mesure=2`, laisser passer 22 images puis en mesurer 144 en avançant. Ordre alterné entre l’export témoin et ceux du 002. Pour chaque station, les deux nombres sont les médianes des temps médians et des 95ᵉ centiles, en millisecondes par image. Les cinq passages témoins comprennent deux reprises entre les mesures du dernier export. Les deux premières stations sont des témoins dans la tour du 001.

| Station | 0.6.2 · 5 passages | Après la phase 4 · 3 passages | Après la phase 5 · 3 passages |
|---|---:|---:|---:|
| Jardin | 9,86 / 10,51 | 9,96 / 11,06 | 9,74 / 10,82 |
| Nef | 7,36 / 8,41 | 7,51 / 8,58 | 7,42 / 8,42 |
| Falaise | 11,02 / 12,12 | 11,85 / 13,19 | 11,21 / 12,25 |
| Marché | 11,73 / 12,66 | 12,64 / 13,59 | 12,11 / 13,31 |
| Place | 10,82 / 12,07 | 11,13 / 12,06 | 10,80 / 11,82 |
| Balcon | 9,76 / 11,05 | 10,22 / 11,33 | 9,83 / 10,59 |
| Sortie | 9,73 / 10,77 | 10,74 / 11,63 | 9,90 / 10,95 |
| Carrefour | 11,15 / 12,65 | 12,48 / 13,69 | 11,46 / 12,60 |
| Pâture | 10,73 / 11,71 | 12,18 / 13,17 | 10,52 / 11,68 |
| Coude | 12,11 / 12,93 | 13,41 / 14,82 | 11,82 / 12,88 |
| Herbes | 10,23 / 11,29 | 11,05 / 11,95 | 9,63 / 10,33 |

Le marché reste la station la plus coûteuse du dernier export. Le découpage réduit les primitives soumises d’environ 5,82 à 4,95 millions à cette station. Écart résiduel avec la 0.6.2 de +0,38 ms en médiane et +0,65 ms au 95ᵉ centile. La charge de la machine partagée varie et les parcours sont courts. Ils ne mesurent ni les pauses de transition ni le débit de l’ensemble du plateau.

Dernier export local du 002, avant la savane. Les vingt niveaux dans les deux sens et la marche jusqu’à l’arche passent 162 contrôles. Raccords 45/45, abords 127/127, toits 22/22, chargement 14/14, vues de l’arrivée 34/34 avec 28 images. Stéréo simulée Quest 37/37, deux vues. Les essais PC VR en casque et les mesures Ultra et Max sur une machine plus puissante restent ouverts. Le binaire de travail ne change pas la version publique.

## Le soir à Urbus · Phase 4

29 décembre, projet sur PC. Dans `--urbus --toits`, 22 contrôles réussis, dont neuf consacrés aux cloches. Les deux sources sont placées à moins d’un centimètre des valeurs de la scène. L’essai utilise des instants imposés, de jour, hors de la ville puis près de la terrasse. Dans un rayon de 132 m, après 1,65 s d’attente au crépuscule, la première cloche sonne. La suivante répond 3,10 s plus tard. Il n’y a pas de reprise en boucle. Le jour réarme les deux lecteurs. La sortie factice permet de vérifier les états de lecture sans écouter ni juger l’équilibre sonore sur des enceintes.

`--urbus --album` donne 62 contrôles réussis, 57 vues. `--abords --album` en donne 65 et 60 vues. Vérification visuelle de la [terrasse, de la façade du temple, des degrés et du marché](passages.md#dans-les-rues-durbus), de la source et de ses abords à deux heures du jour. La provenance du décor et les limites de comparaison sont indiquées à côté des vues.

## Urbus · Phase 3

[Les nouvelles vues du marché, du parvis et de la crête](passages.md#dans-les-rues-durbus) sont prises sur le projet Windows dans le même environnement que les deux phases précédentes. `--urbus --album` donne 57 images et 62 contrôles réussis. Le cadrage à dix mètres du seuil sud est distinct de la vue du bas des marches. L’ancien modèle à l’ouest de la route nord disparaît. Contrôle du nom du lieu depuis la voie, du sommet de la colonne et de 96 appuis sur le dégagement.

- `--urbus --toits` réussit ses 13 contrôles. Sur les 123 bâtiments d’habitation et de commerce, les 246 sondes de toiture s’écartent au plus de 0,21 mm de leur hauteur calculée. Sur 182 points, la normale autorise une tentative de pose. Une lucarne a fait échouer la première tentative de dépose réelle par G. Le contrôle conserve maintenant ce refus et vérifie aussi la pose au-delà de la lucarne, sur le même versant. La réserve ne garantit pas la marche sur chaque arête.
- `--urbus` réussit les 18 contrôles. Sur 2 792,02 m entre le balcon, l’arche et le retour, le plus grand pas vertical est de 7,01 cm. Aucun choc, perte d’appui ou rattrapage.
- `--ascension --raccords` réussit les 45 contrôles. Inclut les haltes, les accès et le relais entre le plateau 001 et la vallée. Le contrôle de portée maximale vérifie l’activation des lots, sans mesure de cadence à cette portée.
- `--abords` réussit les 127 contrôles, dont les sept ponts et la boucle de crête. 247 maillages de la tour et de la vallée et 91 fichiers par empreinte. Les captures n’évaluent ni le son ni la tenue de la cadence pendant un trajet complet.

## Prairie du 002 · Phase 2

Sur le même chantier Windows, les [deux vues de la clairière](passages.md#la-falaise-et-la-prairie-du-plateau-002) montrent la transition entre les fruitiers et le découvert. `--abords --album --prairie` et le même essai avec `--leger` ont donné chacun 19 vues et 24 contrôles réussis. Vérification visuelle de la fourche des troncs, du dessous des feuillages, du bas-côté et des masses depuis le ciel. Les couronnes de la première tentative formaient des pointes. Les petits bouquets ont maintenant deux rangs de feuilles plus courtes.

Les 127 contrôles de la traversée à pied et en vol réussissent sur ce même état. Les positions des arbres et des champs de chaumes sont inchangées depuis la phase 1. Le nombre de poses passe de 30 681 à 46 436 pour la vallée, dont 3 851 groupes de fougères, 2 220 de ronces et 9 685 de graminées basses. Contrôle du plan régénéré à partir de 115 coupes de falaise avec les rebords des éperons. 237 maillages vérifiés pour la tour et la vallée, 91 fichiers contrôlés par empreinte. Les durées d’affichage de la végétation restent à isoler dans la phase 5.

## Seuil du 002 · Phase 1

29 décembre 2026 · Branche `decors/002-reliefs`. Godot 4.8, projet importé sur Windows. Essais sur bureau séparé, sortie audio factice. La [vue réelle d’arrivée](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/seuil_sans_tourner.png) et les [cadrages de retour](passages.md#la-falaise-et-la-prairie-du-plateau-002) viennent du profil Équilibré à 1 440 × 810. La comparaison conserve une première série avec les volumes de la 0.6.2, puis les nouvelles prises après réimport.

| Essai | Constat |
|---|---|
| `--abords --album --arrivee` | 34 contrôles réussis, 28 prises. Comparaison du premier pas, des trois roses, de la tête de face et de biais, des vues depuis le pied et des deux côtés de la crête. Les deux tables latérales ont été aplanies après examen de leurs pointes. |
| `--abords` | 127 contrôles réussis. 576 appuis libres sur 192 marches, écart maximal 0,036 mm sous le profil théorique. Montée et descente de chaque rive, plans, limites et haltes. |
| `--ascension` | 147 contrôles réussis, montée et retour par les vingt niveaux, visite de la vallée et retour au premier plateau. |
| Retour de vol par G | Les points locaux (915, −417) et (925, −412) portent le joueur à +63,948 et +63,959 m. À (915, −406,4), aucun plancher haut dans le vide. L’appui de la corniche est à +40,1205 m. |
| Ressources | Plan recalculé puis vérifié. 22 banques pour la tour et la vallée, 234 maillages. Contrôle de 91 fichiers par empreinte. |

Les contrôles en vol et à pied ne mesurent pas la cadence. Attendre la phase 5 pour comparer les exécutables sur les mêmes trajets. Le casque réel, Ultra et Max restent à éprouver sur les matériels retenus.

## Fusion des promenades du 001 et du 002

Le 30 décembre 2026, [bc25655](https://github.com/goldaj/aincrad/commit/bc256555c91afe4db517529cadfe5fa225dae9fc) réunit les [décors du 001](../atelier/feuille-de-route-001.md#remise-des-décors-du-001-à-lintégration--30-décembre-2026) et [le disque du 002](../atelier/feuille-de-route-002.md). Le numéro interne du témoin reste 0.6.2. L’export dédié a son propre dossier. L’ancienne publication reste intacte.

La version Windows 0.6.2 publiée passe les 341 contrôles de secteurs, les 147 de la montée et les 121 des premiers abords. Sur l’exécutable fusionné, `--controle --ascension` passe **162 contrôles sur 162**. Les déplacements de la capsule totalisent **18 990,25 m** sur les 40 traversées de niveaux et l’aller-retour à l’arche. Au vingtième, la sortie donne sur la falaise à +32 m. Après le retour par le taureau, le visiteur reprend le colimaçon, redescend et retrouve le sol du 001. Le retour direct à la Cité restitue le masque extérieur. Le contrôle sans écran s’achève normalement. Le ZIP portable local reprend les quatorze fichiers contrôlés de cet export. L’essai porte sur la liaison et exclut le casque et la reconnaissance artistique.

## Version Windows 0.6.2

**Critères retenus le 29 décembre avant le premier essai des abords.** Garder les vues de l’arrivée et de la ville, le retour au 001 et les portées manuelles. Limiter l’agrandissement à deux ouvertures de moins de 150 m sur la 0.6.1. Comparer les cotes, contrôler à la capsule les quatre tracés dans les deux sens et les limites, le retour de vol, les changements d’échelle en carte et la halte. Examiner les silhouettes, contacts et répétitions en marche à hauteur d’œil et au soir. Comparer les mêmes stations de la 0.6.1 sur les deux exécutables Windows en Équilibré. Mesurer séparément le coût des nouveaux lieux. Examiner toute dégradation reproductible avant de livrer. Le témoin passe 341 contrôles de secteurs et 41 de raccords sur ce PC.

**[Aincrad pour Windows x64](https://github.com/goldaj/aincrad/releases/download/v0.6.2/Aincrad.zip)** · [Archive portable](https://github.com/goldaj/aincrad/releases/download/v0.6.2/Aincrad-Portable.zip) · [Visiter les deux pistes](passages.md#les-premières-pistes-autour-durbus) · [Reconstruire la scène et son plan](passages.md#chargement-et-fabrication-de-la-liaison)

### Marche et appuis du 002

La [visite des abords](../../jeu/rendu/visite_abords.gd) passe **121 contrôles sur 121** dans la distribution Windows et dans l’installation d’essai. Les 43 sections parcourues à la capsule totalisent **5 120,56 m**, retours et répétitions compris. Cette longueur mesure l’essai. L’avancée des limites se borne à **145 m vers l’ouest et 126 m vers le sud**.

| Parcours | Sections | Distance cumulée | Plus grand pas vertical |
|---|---:|---:|---:|
| Deux côtés des quatre volées extérieures, montée et descente | 16 | 233,18 m | 42,5 mm |
| Sept ponts dans les deux sens et tour de la crête | 15 | 3 000,81 m | 3,3 mm |
| Depuis l’arche, rues et quatre tronçons de piste dans les deux sens | 12 | 1 886,58 m | 18,2 mm |

Aucun choc, aucune perte d’appui et aucun rattrapage de position sur ces sections. Les maxima du tableau sont arrondis par excès au dixième de millimètre. Le relevé du sol de chaque piste sur l’axe et les côtés donne 393 points de contrôle et un écart inférieur à 6,3 mm. Les douze côtés de la limite, le passage de la carte au vol, l’atterrissage, les deux haltes, les quatre départs et le retour à la Cité sont contrôlés séparément. La [vue de la vallée](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_plan_carrefour.png), la [mini-carte en marche](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_mini_herbes.png) et le [plan des sept ponts](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_plan_crete.png) utilisent les coordonnées de la même scène.

- **[Volées de la falaise](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_balcon.png)** — Au premier essai complet, la capsule a subi un pas vertical de 123,5 mm en début de pente. Le contrôle a échoué au seuil de 110 mm. Chaque volée repose maintenant sur un appui plein dont le dessus suit le plan incliné du modèle. Les 576 sondes aux 192 nez de marche retrouvent la pente à moins de 0,04 mm. Cette mesure géométrique est distincte du mouvement de la capsule.
- **[Crête d’Urbus](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_vol_bord.png)** — La première coupe du couronnement au-dessus des portes laissait 102 des 2 976 points sous la cote de +40 m. La reprise du corps de roche conserve les passages en dessous. Les 2 976 appuis de la crête et les 3 255 des ponts ont le dégagement attendu. La marche autour du bord couvre 929,82 m.
- **[Sorties de ville](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_carrefour.png)** — Le premier guidage de la capsule butait sur le pied de l’arche. Le tracé d’essai s’écarte des appuis et retrouve la ligne du plan à la porte. L’implantation de la carte 002 V1 reste inchangée.

La [montée et le retour](../../jeu/rendu/visite_ascension.gd) entre le pied de la tour du 001 et l’arche d’Urbus passent **147 contrôles sur 147**. Sur les **18 990,24 m** de cet autre trajet, le plus grand pas vertical vaut 70,1 mm. Aucun choc, perte d’appui ni rattrapage. Les 41 contrôles de raccord et de portée, les 91 des passages, les 114 des intérieurs et les 353 des secteurs avec marche passent également. Les hauteurs et distances proviennent des calculs de la scène, sans valeur de mesure sur les œuvres.

### Rendu, cartes et limites de l’essai

Les albums Windows de la tour, d’Urbus et des abords passent respectivement **54, 53 et 65 contrôles**. Les 60 vues des abords comprennent le [soir dans les herbes](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_soir_herbes.png), le [pied de falaise](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_contrebas.png), l’[écoulement dans la vasque](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_bec.png) et le [séchoir](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/abords_rateau.png). La [fiche de la visite](passages.md#les-premières-pistes-autour-durbus) situe les sources d’ambiance et les choix propres au projet. Les prises de vue publiées proviennent du jeu.

Les [essais sur bureau séparé](../../outils/README.md#essais-windows-en-arrière-plan) emploient une sortie audio factice. Ils vérifient l’activation du son d’eau et sa libération à distance. Le niveau perçu reste à écouter. La première commande stéréo forçait `--xr-mode off`, ce qui désactivait les shaders nécessaires aux deux vues et a interrompu le test. Le lanceur conserve maintenant les paramètres XR du projet pour la simulation. Les profils Quest 1 et Rift CV1 passent **37 contrôles chacun**, avec deux vues différentes de 784 × 864 et 800 × 864 pixels par œil respectivement. Ces essais portent sur le simulateur de la promenade. L’accès au 002 reste sur écran. Le port du casque, le confort, le suivi physique et les contrôleurs restent à éprouver.

**Fermeture en Économie.** Les contrôles courts standard et Économie passent chacun 204 vérifications. Lors du développement, un premier processus Mobile a persisté après le bilan. Sur l’exécutable final, un album complet et un album de détail ont respectivement terminé leurs 65 et 21 contrôles, puis dépassé les délais de 158 s et 95 s. Le banc a arrêté ces deux processus. Les six relances en Économie sur la même distribution (trois albums complets, deux de détail et le parcours court) se sont fermées normalement. Deux essais d’un export de diagnostic avec traces de fermeture ont aussi atteint la fin des scripts surveillés puis quitté. La cause reste indéterminée. Un [incident de même aspect](../horunka/essais.md) figure déjà au relevé d’Horunka. Surveiller la disparition du processus en plus du bilan.

### Mesures du 29 décembre sur la GTX 1070

Godot 4.8, Windows x64, Forward+ Vulkan, profil Équilibré à 100 %, 1 920 × 1 080, synchronisation verticale désactivée. Les exécutables des deux versions tournent successivement sur le même PC, sur bureau Windows séparé, avec son factice. La machine reste disponible pour les usages du propriétaire. La charge concurrente n’est pas maîtrisée. Les essais de la veille sur le bureau courant restent à part.

Pour chaque exécutable, trois passages de `--ascension --cadence --mesure=2` avec les mêmes poses et directions. Le premier témoin 0.6.1 a précédé les réglages. Les deux autres sont intercalés entre les trois passages de la distribution finale. Après 22 images de préparation, chaque échantillon a atteint les 144 images prévues avant la borne des 5,24 m. Les temps sont exprimés en millisecondes par image, dans l’ordre des essais de chaque version. Une durée plus basse correspond à une image calculée plus vite.

| Section | Médianes 0.6.1 | Médianes 0.6.2 | 95ᵉ centiles 0.6.1 | 95ᵉ centiles 0.6.2 |
|---|---:|---:|---:|---:|
| Jardin du niveau 4 | 9,01 / 9,75 / 9,73 | 9,58 / 9,99 / 9,85 | 9,33 / 11,03 / 10,72 | 10,36 / 10,96 / 10,86 |
| Nef du niveau 20 | 6,78 / 7,15 / 7,21 | 7,27 / 7,48 / 7,22 | 7,11 / 8,05 / 8,54 | 8,25 / 8,67 / 8,49 |
| Falaise | 9,63 / 10,16 / 10,90 | 10,90 / 11,09 / 11,07 | 10,88 / 11,14 / 11,67 | 11,93 / 12,55 / 12,12 |
| Marché | 10,66 / 11,66 / 11,71 | 11,57 / 11,67 / 11,76 | 12,28 / 12,60 / 12,63 | 12,48 / 12,74 / 12,90 |
| Place de l’arche | 9,68 / 10,48 / 10,39 | 10,61 / 10,73 / 10,79 | 11,15 / 11,42 / 11,43 | 11,95 / 11,77 / 11,78 |

La falaise coûte davantage sur les trois passages. La médiane des trois médianes passe de **10,16 à 11,07 ms**. Le premier essai des nouveaux versants en lots larges atteignait 6,88 millions de primitives et 255 appels par image à cette station. Des lots de 16 m pour les retombées, 20 m pour les arbres et 26 m pour les plantes basses, avec séparation verticale des lianes, ramènent la charge à 4,76 millions de primitives pour 474 appels. Le témoin 0.6.1 reste à environ 3,87 millions et 119 appels. Le compromis conserve les plantes et leurs portées. Aux autres stations, les différences de temps varient avec les passages, y compris dans les deux salles inchangées.

Deux passages distincts de `--abords --cadence --mesure=2` sur la 0.6.2, selon le même protocole. Les [positions de départ](../../jeu/rendu/visite_abords.gd) couvrent le palier, les deux sorties et les amorces des pistes.

| Section | Médianes en ms | 95ᵉ centiles en ms | Millions de primitives par image |
|---|---:|---:|---:|
| Balcon de la falaise | 9,90 / 9,81 | 10,90 / 10,89 | 5,69 / 5,69 |
| Sortie sud | 9,44 / 9,71 | 10,17 / 10,65 | 4,89 / 4,89 |
| Carrefour | 11,06 / 11,20 | 12,12 / 12,31 | 5,80 / 5,80 |
| Pâture | 10,27 / 10,21 | 11,48 / 11,33 | 5,53 / 5,53 |
| Coude à l’ouest | 11,60 / 11,55 | 12,70 / 12,76 | 6,62 / 6,62 |
| Hautes herbes | 9,75 / 9,49 | 10,91 / 10,76 | 5,29 / 5,29 |

Dans les essais préparatoires depuis le projet, réduire localement la taille des groupes de plantation à 36 m pour les arbres et 32 m pour les plantes basses a fait passer le carrefour de 9,90 à 5,80 millions de primitives par image. Un découpage plus fin y augmentait les appels et le temps médian. Ces essais courts excluent les chargements. Ils ne mesurent ni la cadence de toute la traversée ni les performances Ultra ou Max sur le PC plus puissant.

### Fichiers et installation de la 0.6.2

Le contrôle des ressources retrouve 234 maillages dans les 22 banques de la tour et de la vallée. La réexportation du fichier Blender redonne les deux GLB à l’identique. La vérification du fond du plan contrôle ses pixels et la correspondance avec les tracés de la V1. Le contrôle de livraison a aussi rejeté dix modifications volontaires sur des copies en mémoire, dont une altitude de départ erronée et une jonction décalée. Les 24 tests Python de l’atelier passent.

Les deux archives ont été vérifiées localement. Les 14 fichiers installés dans un dossier d’essai incluant espaces et accent ont les mêmes empreintes SHA-256 que ceux de la version portable. La marche des abords a été rejouée avec cette installation. La désinstallation silencieuse a ensuite retiré la copie d’essai. Les raccourcis, le démarrage automatique et les dialogues de l’installateur étaient désactivés. Les exécutables sont diffusés sans signature de code.

| Archive | Octets | SHA-256 |
|---|---:|---|
| [Aincrad.zip](https://github.com/goldaj/aincrad/releases/download/v0.6.2/Aincrad.zip) | 759 438 816 | `a04baa856889c314c47060f9b3da170458a6042bfe4d8c93b33acb9519d81dff` |
| [Aincrad-Portable.zip](https://github.com/goldaj/aincrad/releases/download/v0.6.2/Aincrad-Portable.zip) | 753 503 572 | `294704eec05f3ebe96ff7b58acb40a33bf693a059f585677a2f86e1e15aab298` |

## Version Windows 0.6.1

**[Installer et jouer](https://github.com/goldaj/aincrad/releases/download/v0.6.1/Aincrad.zip)** · [Archive portable](https://github.com/goldaj/aincrad/releases/download/v0.6.1/Aincrad-Portable.zip) · [La montée et la vallée en images](passages.md#de-la-tour-à-urbus) · [Refaire les maillages](passages.md#chargement-et-fabrication-de-la-liaison)

**Revue de direction PC du 28 décembre 2026.** Avis favorable à la diffusion. Le contrôle final a porté sur la lecture de l’axe en marchant, l’appui du décor, les vues depuis les seuils dans les deux sens et la tenue des détails en lumière rasante. La promenade conserve le départ à la Cité, les accès du premier plateau, les vingt niveaux de la tour et la portion du deuxième plateau déjà ouverte. Le joueur pourra apprécier ces retouches à sa prochaine visite.

### Écarts observés et décisions de finition

| Lieu | Constat sur la 0.6.0 | Contrôle en 0.6.1 |
|---|---|---|
| Galeries du 001 | De longs plafonds uniformes atténuaient les différences entre niveaux. | Les 298 travées des niveaux 2 à 19 tiennent compte de la largeur et des croisements. Comparaison de la [bibliothèque](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/tour_voute_11.png) et de la [rotonde](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/tour_voute_13.png) depuis l’allée. |
| Grande salle | La hauteur d’une baie servait à implanter le socle suivant. Neuf colonnes de droite commençaient 4,82 à 5,59 m trop haut. Le défaut touchait aussi les contacts. | Le contrôle a échoué sur les deux maillages de la 0.6.0. Sur l’export 0.6.1, les vingt socles et leurs contacts atteignent le sol ou le haut de l’estrade à 25 mm près. Les deux battants sont visibles depuis le vestibule. [Axe](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/tour_nef.png) et [sol](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/tour_incrustation.png) ont été revus à hauteur d’œil. |
| Dernier seuil | Le reflet central effaçait le relief du bois. Les appuis des volées extérieures étaient peu lisibles depuis la prairie. | Les [lumières latérales](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/tour_sortie.png) laissent les poignées visibles. Les [piles et les arcs](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/urbus_arches.png) reprennent la pente. La sortie et les quatre volées se franchissent à pied. |
| Urbus | Certaines maisons laissaient un jour sous les fondations. La pente enfouissait en partie la porte de l’auberge. La rangée ouest du marché présentait son dos aux visiteurs. | À la fabrication, contrôle des quatre angles et des deux perrons des 121 maisons et deux boutiques. Inspection du [marché](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/urbus_marche.png), du [temple](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/urbus_temple.png), des [tables de l’auberge](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/passages/urbus_soir_terrasse.png) et de la pâtisserie. |
| Vallée | Les arbres perdaient leur port de loin. Les plantes suspendues gardaient leur maillage de proximité à grande distance. | Les silhouettes reprennent la charpente des cinq variantes. Vérification du relais des arbres et lianes et de leur plein détail à l’horizon dans les réglages de Max. |

### Vérifications sur la distribution

Le [contrôle de marche](../../jeu/rendu/visite_ascension.gd) a parcouru **18 990,24 m** sur l’axe aller-retour du pied de la tour à l’arche. Montée de 8 098,28 m, vallée aller-retour de 2 792,02 m et descente de 8 099,93 m. La capsule n’a subi aucun choc, aucune perte d’appui et aucun rattrapage de position. Les plus grands pas verticaux mesurés sont respectivement de 54,8 mm, 41,0 mm et 39,6 mm. Les **147 contrôles de parcours** et les **41 contrôles de raccord, d’appui et de portée** sont conformes. Les branches ont fait l’objet de 34 218 sondages. La marche continue concerne l’axe. Les reprises de halte et le retour à Horunka ont été essayés.

Les deux albums de contrôle ont donné 54 et 53 résultats conformes sur le rendu Windows. La revue des images comprend les cadrages des [références disponibles](passages.md#niveau-20-et-colimaçon), les neuf repères de la vallée, les changements d’échelle du plan et les vues du marché en fin de journée. Les aperçus publiés viennent du rendu du jeu. Les comparaisons avec les planches restent limitées aux vues effectivement disponibles pour chaque lieu.

### Comparaison courte sur la GTX 1070

Deux exécutables Windows x64, Godot 4.8, Forward+ Vulkan, profil Équilibré à 100 % en 1 920 × 1 080, synchronisation verticale désactivée. Même commande `--controle --ascension --cadence --mesure=2`, 22 images de préparation puis 144 images au plus ou environ 5,24 m. L’essai utilise le dossier jouable 0.6.0 et l’installation isolée du ZIP 0.6.1. Les temps proviennent d’un passage par version. Une durée plus basse correspond à une image calculée plus vite.

| Section | Médiane 0.6.0 en ms | Médiane 0.6.1 en ms | 95ᵉ centile 0.6.0 en ms | 95ᵉ centile 0.6.1 en ms | Images 0.6.0 / 0.6.1 |
|---|---:|---:|---:|---:|---:|
| Jardin du niveau 4 | 14,69 | 14,87 | 15,84 | 16,05 | 123 / 121 |
| Nef du niveau 20 | 11,61 | 12,02 | 12,60 | 12,91 | 144 / 144 |
| Falaise | 14,02 | 14,92 | 15,05 | 15,86 | 130 / 122 |
| Marché | 17,41 | 16,81 | 18,39 | 17,75 | 104 / 107 |
| Place de l’arche | 16,60 | 16,05 | 17,58 | 17,27 | 109 / 113 |

Le marché et la place sont un peu plus rapides sur ces sections. À la falaise, l’habillage des soutènements et des corniches s’accompagne d’environ 0,89 ms de plus en médiane. Le compteur moyen de primitives descend de 6,58 à 5,08 millions au marché. Ces mesures brèves excluent les chargements. Elles ne suffisent pas à prédire la cadence sur tout le trajet. Le lancement depuis le projet reste séparé des exécutables. L’appréciation sur matériel Ultra, le débit réel en Max et les essais en casque restent ouverts.

### Archives Windows

L’[outil de livraison](../../outils/horunka/livrer.py) a vérifié les deux archives. Les 14 fichiers installés dans le dossier d’essai ont les mêmes empreintes SHA-256 que ceux du dossier jouable. Cette installation a passé 194 contrôles courts et huit contrôles de cadence. La désinstallation d’essai s’est achevée sans redémarrage. Le mode silencieux exclut les dialogues, la création de raccourcis et l’ouverture automatique du jeu. Les exécutables sont diffusés sans signature de code.

| Fichier de la [publication](https://github.com/goldaj/aincrad/releases/tag/v0.6.1) | Octets | SHA-256 |
|---|---:|---|
| [Aincrad.zip](https://github.com/goldaj/aincrad/releases/download/v0.6.1/Aincrad.zip.sha256) | 748 768 658 | `74b9991581ed584aff7f479b563f1ba63bfcf06d1b38bc58a95edd8da825c564` |
| [Aincrad-Portable.zip](https://github.com/goldaj/aincrad/releases/download/v0.6.1/Aincrad-Portable.zip.sha256) | 742 873 920 | `0e96e7036b263da74d1a187460352512c526ca204b01c6d022a9e736e67fd5a1` |

## Version Windows 0.6.0

**[Installer et jouer](https://github.com/goldaj/aincrad/releases/download/v0.6.0/Aincrad.zip)** · [Version portable](https://github.com/goldaj/aincrad/releases/download/v0.6.0/Aincrad-Portable.zip) · [De la tour à Urbus en images](passages.md#de-la-tour-à-urbus) · [Reconstruction](passages.md#chargement-et-fabrication-de-la-liaison)

**Revue de direction PC du 28 décembre 2026.** Avis favorable à la diffusion pour la promenade sur écran. Les vingt niveaux, le passage derrière le trône, le colimaçon et la descente extérieure sont reliés dans les deux sens. La vallée et les rues d’Urbus constituent la première zone du 002. L’appréciation de la nouvelle promenade par le joueur reste ouverte.

| ZIP de la [publication](https://github.com/goldaj/aincrad/releases/tag/v0.6.0) | Octets | SHA-256 |
|---|---:|---|
| [Aincrad.zip](https://github.com/goldaj/aincrad/releases/download/v0.6.0/Aincrad.zip.sha256) | 745 768 615 | `ed1f92cc4e7f924069c774cd6455723508f87167f30029befa04ea6e705d682c` |
| [Aincrad-Portable.zip](https://github.com/goldaj/aincrad/releases/download/v0.6.0/Aincrad-Portable.zip.sha256) | 739 896 082 | `c6fbf7eaf7a0cbad506f84fdf6425468d69c2d6c9cd19d0f11e12f868eae8799` |

### Traversée et retour

Le [parcours de contrôle](../../jeu/rendu/visite_ascension.gd) commande la capsule sur le chemin principal. Les commandes de porte sont envoyées à pied, dans la zone de contact. Le test part du pied de la tour. Il exclut le voyage de la Cité à la tour et la durée des fondus. Le contrôle final depuis l’export a donné **147 résultats conformes**.

| Parcours au sol | Distance effective | Plus grand déplacement vertical par pas de physique |
|---|---:|---:|
| Niveaux 1 à 20, colimaçon compris | 8 098,28 m | 54,8 mm |
| Plateau 002, falaise → place d’Urbus → falaise | 2 792,03 m | 41,0 mm |
| Niveaux 20 à 1 | 8 099,93 m | 39,6 mm |

Sur **18 990,24 m**, aucun choc, aucune perte d’appui ni reprise automatique de position. Les légers écarts de distance dans les deux sens viennent des points d’arrêt aux seuils. Les 37 contrôles de raccord supplémentaires couvrent 34 218 sondages d’appui et de dégagement des branches des niveaux 2 à 20, deux cycles entre le sommet et la falaise, la reprise de position et d’orientation au niveau 13 et à Urbus, le retour au restaurant d’Horunka, sa libération puis la réouverture de ses contacts. Les sondages ne représentent pas une marche continue dans chaque impasse. Les abords immédiats des volées sont vérifiés sur l’axe en mouvement.

La revue visuelle porte sur les chambres de repos et leurs entrées, la hauteur du couloir derrière l’estrade, la sortie du colimaçon, le premier regard vers la vallée, le retour vers la porte au taureau et la lecture de la place sous deux éclairages. Le garde-corps du colimaçon et les extrémités des rambardes dans les lacets ont été repris après détection de points d’arrêt. Les chevrons, les variations des haltes, la lueur au-dessus de la paroi et les détails du marché ont été revus à hauteur d’œil. Les [repères et leurs sources](passages.md#de-la-tour-à-urbus) distinguent le roman, l’animé et l’interprétation du projet.

Sur le premier export Windows de cette version, les deux albums en 1 440 × 810 ont donné 46 et 36 contrôles conformes. Les passages précédents en ont donné 91, les logis 114 et les secteurs avec marche 353. Une fermeture très rapide pendant les lectures des logis a ensuite révélé un avertissement de Godot. Le jeu récupère désormais les requêtes en attente avant de quitter et lors de la suspension du premier plateau. Le dernier export inclut cette correction sans modification des maillages ni des matériaux. Le parcours et les raccords ci-dessus ont été rejoués sur cet export.

### Mesure locale de cinq sections

Sur la GTX 1070, Windows x64, Godot 4.8, Forward+ Vulkan, Équilibré, rendu à 100 % en 1 920 × 1 080, synchronisation verticale désactivée. Le test commence après 22 images de préparation par section. Il avance à commande partielle et s’arrête à 144 images ou vers 5,24 m. La médiane et le 95ᵉ centile sont en millisecondes par image. Les distances et le nombre d’images diffèrent donc entre essais.

| Section | Depuis le projet, médiane | Premier export, médiane | Installation finale, médiane | Installation finale, 95ᵉ centile | Images du dernier essai |
|---|---:|---:|---:|---:|---:|
| Jardin du niveau 4 | 9,77 | 14,30 | 14,53 | 16,00 | 124 |
| Nef du niveau 20 | 7,13 | 11,17 | 11,46 | 12,68 | 144 |
| Falaise | 9,69 | 13,60 | 13,84 | 15,00 | 131 |
| Marché | 12,03 | 17,17 | 17,38 | 18,40 | 104 |
| Place de l’arche | 11,05 | 16,03 | 16,19 | 16,77 | 112 |

La rue du marché reste la section la plus coûteuse de ce petit échantillon. La cause de l’écart entre le lancement depuis le projet et les exports reste indéterminée. Pour une prochaine mesure, conserver le même binaire, le même cadre, le même parcours et le même profil. Ces sections excluent les chargements et ne prédisent ni la cadence de toute la traversée ni celle d’un autre PC. Les essais Ultra, Max et en casque physique restent ouverts.

### Vérification du ZIP final

L’[outil de livraison](../../outils/horunka/livrer.py) a relu les deux ZIP. L’installation silencieuse isolée selon le [protocole 0.5.1](#installation-et-désinstallation) a restitué **14 fichiers identiques** par SHA-256. Sur cette installation, 194 contrôles courts et 8 contrôles de cadence ont réussi. L’avertissement de fermeture a disparu. Le désinstalleur a supprimé la copie d’essai sans redémarrage. Cette vérification exclut la confirmation graphique, les raccourcis de l’installateur et le lancement automatique. Les exécutables sont distribués sans signature de code.

Pour rejouer uniquement l’essai nécessaire depuis le dossier du jeu, utiliser l’une des commandes ci-dessous. Le mode de contrôle isole son fichier de halte de celui du visiteur.

```powershell
.\Aincrad.exe --headless --fixed-fps 60 --audio-driver Dummy --xr-mode off -- --controle --ascension
.\Aincrad.exe --headless --fixed-fps 60 --audio-driver Dummy --xr-mode off -- --controle --ascension --raccords
.\Aincrad.exe --windowed --resolution 1440x810 --disable-vsync --fixed-fps 20 --audio-driver Dummy --xr-mode off -- --controle --ascension --album
.\Aincrad.exe --windowed --resolution 1440x810 --disable-vsync --fixed-fps 20 --audio-driver Dummy --xr-mode off -- --controle --urbus --album
.\Aincrad.exe --windowed --resolution 1920x1080 --disable-vsync --audio-driver Dummy --xr-mode off -- --controle --ascension --cadence --mesure=2
```

## Version Windows 0.5.1

**[Installer et jouer](https://github.com/goldaj/aincrad/releases/download/v0.5.1/Aincrad.zip)** · [Version portable](https://github.com/goldaj/aincrad/releases/download/v0.5.1/Aincrad-Portable.zip) · [Les passages en images](passages.md) · [Dix bâtiments d’Horunka](../horunka/interieurs.md#revue-de-direction-sur-pc)

Le 28 décembre 2026, la version Windows x64 réunit la promenade, les dix maisons et les trois passages sur écran. Les synthèses précédentes restent datées dans cette page.

| ZIP de la [publication](https://github.com/goldaj/aincrad/releases/tag/v0.5.1) | Octets | SHA-256 |
|---|---:|---|
| [Aincrad.zip](https://github.com/goldaj/aincrad/releases/download/v0.5.1/Aincrad.zip.sha256) | 715 450 628 | `88928f93a095f52a1059b1f22fb2e1e2972a94b85037b571e9bc84c669cea134` |
| [Aincrad-Portable.zip](https://github.com/goldaj/aincrad/releases/download/v0.5.1/Aincrad-Portable.zip.sha256) | 709 821 270 | `e63e4ba8cfd82f597e7b5c342d0a261365369462ce1f41c27cbbf2d20bc38a16` |

### Déplacements sur écran

Le test de [marche](../../jeu/controle.gd) mesure une demi-seconde à allure établie sur terrain plat à Horunka, puis la distance jusqu’à l’arrêt après relâchement. La physique tourne à 90 Hz, la simulation à 60 images par seconde. Les mesures portent sur la commande à fond.

| Allure | 0.5.0 | 0.5.1 réglée | 0.5.1 mesurée | Freinage mesuré |
|---|---:|---:|---:|---:|
| Marche | 3,32 m/s | 6,25 m/s | 6,249 m/s | 0,17 m |
| Course, Maj | 6,25 m/s | 10,00 m/s | 9,999 m/s | 0,47 m |

L’[accélération au sol](../../jeu/marche.gd) passe à 43 m/s², le freinage à 96 m/s². La cadence sonore tient compte de la distance parcourue. Le stick garde son débattement progressif. Les allures du casque et de la caméra libre sont inchangées. Les quatre trajets de mesure graphique gardent par commande partielle leur référence de 3,32 m/s sur quatre secondes, pour conserver leurs cadrages.

Les contrôles du binaire ont donné 353 résultats conformes en `--secteurs --marche`, 114 en `--logis` et 91 en `--passages`. Le perron du restaurant a été franchi aux deux vitesses, porte ouverte et sans collision. Les [mesures des cinq trajets et les réserves](passages.md#revue-de-direction-sur-pc) distinguent marche réelle de la capsule et sondages de branches.

### Installation et désinstallation

Le [constructeur des deux archives](../../outils/horunka/livrer.py) garde la même liste de 14 fichiers. Seul `Aincrad.exe` lance le jeu à la racine. Le dossier `Options` regroupe six commandes techniques. Il relit les ZIP et compare les octets. L’[installateur français](../../outils/horunka/installer.iss) repose sur Inno Setup 7.1.1. Les réglages suivent les guides du [mode par utilisateur](https://jrsoftware.org/ishelp/topic_setup_privilegesrequired.htm), de la [page de confirmation](https://jrsoftware.org/ishelp/topic_setup_disablereadypage.htm) et du [lancement en fin d’installation](https://jrsoftware.org/ishelp/topic_runsection.htm). Le profil du joueur reste en dehors du dossier installé.

Exemple depuis la racine du dépôt, sur un export déjà contrôlé. Utiliser un dossier de publication neuf, Godot 4.8 et ISCC sur le chemin des exécutables. Sans `--iscc`, la commande produit uniquement la version portable.

```powershell
python -B outils/horunka/livrer.py --existant --godot godot --iscc ISCC.exe export/Windows-0.5.1 publication/Aincrad-Portable.zip
```

Le test local a extrait l’unique exécutable du ZIP, puis installé le jeu dans un dossier temporaire avec espaces et accent. Les [options silencieuses](https://jrsoftware.org/ishelp/topic_setupcmdline.htm) `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART`, le dossier donné par `/DIR` et l’option du projet `/Verification=1` ont laissé les raccourcis et l’[enregistrement Windows](https://jrsoftware.org/ishelp/topic_setup_createuninstallregkey.htm) du joueur intacts. Les 14 fichiers installés étaient identiques à l’export. L’exécutable installé a produit les 46 images du contrôle `--passages --album-passages`, avec 63 contrôles conformes. La désinstallation du dossier d’essai a réussi sans redémarrage.

La confirmation graphique, les raccourcis créés par l’installateur et le lancement automatique sont désactivés pendant cet essai silencieux. Le jeu a été lancé séparément depuis le dossier installé. Les exécutables sont distribués sans signature de code. Aucun test de cette livraison sur un autre PC, en Ultra, en Max ou en casque.

**Diagnostic de fermeture.** Le contrôle abrégé sans affichage (`--court` seul) a signalé deux puis quatre objets Godot non libérés à la fermeture après 194 contrôles conformes. L’avertissement n’est pas apparu sur les trois parcours complets ni sur l’essai court avec affichage, marche et capture F9 (228 contrôles conformes). Sa cause reste à établir. Les nouveaux fichiers de diagnostic et les captures utilisent le préfixe `aincrad_`. Le chemin des préférences reste inchangé.

[Version Windows 0.3.5](#version-windows-035) · [Arrivée sur la place](#grande-place-et-version-windows-032) · [Revue de direction](revue.md) · [Correctif 0.3.1](#redimensionnement-de-la-fenêtre--031) · [Bilans de la 0.3.0](#cinquième-export-windows--promenade-030) · [Écrans et carte](#visite-et-carte) · [Accès au casque](immersion.md)

Les résultats ci-dessous portent sur des versions successives. Les premières comparaisons conservent les défauts et les reprises qui ont guidé la fabrication. Pour le bilan historique des extérieurs, commencer par les [résultats de la version 0.3.5](#version-windows-035), puis lire les [vérifications des parcours](#couverture-des-151-axes) et les [contrôles des deux portées](../atelier/portees-de-rendu.md).

## Lire les contrôles

- **Mesure de marche**. Les relevés antérieurs à la 0.5.1 utilisaient une marche à 3,32 m/s. Cette allure reste celle des quatre mesures comparatives du rendu. La marche à pleine commande sur écran est désormais de 6,25 m/s. Un aller-retour sur un axe est continu. Le changement d’axe indépendant place la capsule au départ suivant. Les longs trajets assemblés permettent de vérifier les jonctions. Une perte d’appui, un choc, une tuile absente ou une arrivée manquée fait échouer le contrôle.
- **Sondage des voies**. Le jeu charge les appuis et les obstacles le long de la polyligne, interroge le sol et le volume de la capsule tous les 50 cm au plus, extrémités comprises. Il signale les trous, les anomalies de pente, les écarts verticaux supérieurs à 23 mm, l’eau profonde et les obstacles. Les sondages et la distance marchée sont comptés séparément.
- **Fluidité**. Pour chaque trajet, les mesures portent sur les temps d’image observés par le jeu, après les cinq premières images. Le 95ᵉ centile, ou P95, laisse les 5 % d’images les plus lentes au-dessus de la valeur affichée. Les vérifications sans rendu à pas fixe servent uniquement à la géométrie, aux états et aux entrées. Les résultats d’un casque simulé ne mesurent pas la latence du suivi physique.
- **Mémoire**. L’échantillonnage Windows du processus est distinct de la mémoire vidéo attribuée au rendu par le moteur. Un maximum de mémoire résidente est relevé pour la session. La variation entre deux échantillons stabilisés inclut les caches du moteur et les allocations de la visite. Les comptes d’objets avant et après retour complètent cette mesure.

## Premier raccord

Le [témoin 0.2.0](../horunka/essais.md) a été rejoué avant l’extension. Les 169 contrôles de marche et de secteurs sont passés, avec les 444 secteurs nécessaires à la vue du village. Le test de mesure en Équilibré a passé ses 19 contrôles. Les P95 étaient de 17,02 ms sur la place, 20,23 sous la treille, 19,13 dans le sous-bois et 13,75 aux racines. Une autre instance du jeu était présente au début de la séance. Ces quatre passages restent des points de comparaison locaux. L’ancienne marche s’arrêtait à 300 m.

La [sortie sud](terrain.md#raccord-dhorunka) dure environ quatre minutes, avec détour, survol et pose. À partir du même export de développement de la 0.3.0, l’option `--raccord-seul` borne à 595 m le chargement visuel des nouveaux secteurs, avec les mêmes appuis, le même village et la même végétation proche. L’autre passage rétablit les 750 m de l’Équilibré. Cette comparaison mesure le supplément de visibilité entre ces deux portées. Elle ne supprime ni les grilles communes ni le coût local du nouveau voisin.

Deux premières sessions, toutes deux à dix contrôles réussis, ont enregistré des pointes de 2 108,33 et 135,49 ms pendant les allers. Des lancements concurrents de fabrication et de test avaient lieu sur le même poste. La série suivante réserve le créneau de la machine aux mesures de l’équipe, sans arrêter les services du propriétaire. Elle permet d’isoler le coût en usage normal. Elle ne prouve pas l’origine exacte de chacune des deux pointes précédentes.

| Ordre | Portée des nouveaux secteurs | P95 aller / retour en ms | Pointe aller / retour en ms | Résident maximal en Mio | Hausse entre relevés en Mio |
|---:|---:|---:|---:|---:|---:|
| 1 | 750 m | 17,51 / 21,47 | 20,39 / 24,66 | 1 400,38 | 23,10 |
| 2 | 595 m | 18,20 / 21,31 | 24,13 / 24,66 | 1 398,58 | 4,60 |
| 3 | 750 m | 18,35 / 21,56 | 56,70 / 24,91 | 1 399,94 | 30,06 |
| 4 | 595 m | 18,21 / 21,32 | 50,46 / 24,61 | 1 411,89 | 26,61 |

Les quatre passages de 818,6 à 818,8 m passent chacun dix vérifications. Aucune perte d’appui, collision ou tuile manquante. Écart vertical maximal observé de 13,57 mm. Chacun a conservé 23 appuis de hauteur autour du corps pendant le vol accéléré. Les deux tests à 750 m retrouvent 108 tuiles visibles, ceux à 595 m en retrouvent 72 contre 74 à l’ouverture. La position et le dernier centre de sélection dans le rayon d’actualisation ne sont pas strictement identiques entre l’entrée et la sortie. Les entrées et sorties durant le survol confirment la restitution des tuiles.

Le P95 des mises à jour du plateau mesuré côté processeur atteint 0,19 ms et la mémoire vidéo relevée en fin de branche 1 161,49 Mio au plus. Les relevés du résident comparent les échantillons Windows à environ 7,5 s du début et deux secondes avant fermeture. Cette courte série ne révèle aucune dérive de 20 % du P95 dans un sens ou l’autre. Elle ne permet pas de départager finement les deux portées. Maintien du réglage Équilibré à 750 m. Les essais suivants de la version assemblée intègrent les dernières reprises des seuils, du tilleul, du bâti et de la dalle.

## Corrections pendant l’assemblage

- Le premier passage de la piste du port a échoué sur un flanc du cours d’eau à 49°. Le [viaduc des Trois Arches](terrain.md#eaux-et-ouvrages) suit la courbe au-dessus du bras découvert pendant l’essai. À la passerelle suivante, des sondes sur toute la largeur ont fait reprendre un talus qui traversait le bord du plancher.
- Deux bollards condamnaient un départ de ponton. Des vérifications transversales ont aussi fait dégager sept façades de la Cité et leurs perrons. Dans le ravin de Tolbana, le calcul du sol choisissait le pont au-dessus du marcheur. Le contrôle vérifie désormais la marche en dessous, sur le tablier et à ses extrémités.
- À Rēzeru, des volumes de marche séparés faisaient perdre le contact du pied dans la descente. Après correction, le contrôle passe autant par les trois volées que par les paliers. La pose en vol essaie séparément cinq girons et recherche la hauteur de la marche sous les pieds.
- Les nouveaux passages de l’interface vérifient le tracé et le cap dans les deux sens. La première jonction `districts` → `venelles` ajoutait une desserte en impasse qui exigeait de repartir sur ses pas et perturbait la projection sur le tracé. Les deux itinéraires d’étude sont conservés. `passage-est` quitte le premier au carrefour. Le jeu a refait ses 2 087 m à pied dans les deux sens. Les 48 mises au départ et les 48 approches finales ont ensuite été vérifiées dans le moteur. Ces essais se déroulent sans périphérique physique.
- Un shader de nénuphar mal assemblé a laissé passer des vérifications logiques qui ne dépendaient pas de son image. Après correction, contrôle des journaux du moteur, y compris les messages de compilation, et lecture des prises en complément du bilan automatique.

### Deuxième export de développement

Avant le dernier lissage des accotements, l’export a passé 398 contrôles à pas fixe, sans rendu. Le total de 129 452,81 m additionne des allers et retours, des itinéraires qui se recouvrent, les trois grandes liaisons et les trois jardins. Aucun des 128 passages n’a manqué son arrivée. Aucun choc de marche, secteur absent ou perte d’appui sur 1 171 017 images de simulation. L’écart vertical maximal pendant le mouvement est de 96,21 mm, nez de marches inclus.

Les 58 relevés distincts ont sondé 102 563 points sur 45 678,89 m de tracés. Écart maximal de 0,076 mm entre le rayon au repos et l’appui calculé. Pente maximale de 29,95° par arrondi supérieur. Les 59 escales ont été contrôlées dans le même lancement.

### La sortie du bois

Un aller et retour continu avec rendu à 1 600 × 900 et 18 prises par sens a fait ressortir une arête de terre au milieu du chemin à environ 982 m d’Horunka. Elle était invisible dans les taux d’échec de la capsule. Le rendu peut aussi montrer une coupure de la courtine quand le secteur suivant sort de la portée de l’Équilibré. Le premier essai employait une simulation à 12 images par seconde, avec écriture de PNG pendant la marche. Ce mode sert à l’examen visuel.

Le [contrôle de profil](../../outils/plateau/controle.py) passe une coupe de 16 m tous les cinq mètres environ, avec 33 cotes séparées de 50 cm. Il examine le terrain sous les tabliers, y compris les fossés. Le dévers est la valeur absolue de la différence de hauteur divisée par la distance horizontale. Dans la bande centrale de 10 m, on compte également les coupes dont au moins une pente dépasse 25 %.

| Axe | Dévers P95 initial | Avec raccord | Part des coupes > 25 % avant | Après |
|---|---:|---:|---:|---:|
| Horunka → porte nord-ouest | 27,6 % | 13,4 % | 25,0 % | 3,2 % |
| Bois du nord | 17,9 % | 13,8 % | 12,5 % | 7,3 % |
| Rata | 16,8 % | 5,8 % | 9,6 % | 0 % |
| Porte nord-est → ruines | 17,0 % | 5,4 % | 10,7 % | 0 % |
| Ferme, témoin local | 2,9 % | 2,9 % | 0 % | 0 % |

Les seuils de non-régression sur `ouest`, 17 % de P95 et 6 % de coupes fortes, sont fixés après cette comparaison. L’ajustement change 166 299 cotes et 185 valeurs du masque de rive. Il préserve les hauteurs de l’eau, les trois points du premier raccord et les 59 121 sommets communs avec Horunka. Les 26 tabliers, les bases de Dalhari et celles des jardins ont été recalculés. Après enregistrement, réouverture et export des trois scènes Blender, les 30 GLB correspondent à l’octet près aux sorties de la première génération.

Les dernières silhouettes de maçonnerie emploient désormais le même fondu que le sol. Les secteurs restent disponibles jusqu’au bout de la transition, 45 m après le rayon demandé en plan. La sélection du détail garde la distance réelle, hauteur comprise. Le mode sans limite n’ajoute pas ce fondu.


## Distance aux pistes

Essai du 28 décembre 2026 sur les segments de la V2 transposés en coordonnées du jeu. L’objectif est de conserver la trace des roues entre les texels tout en évitant une carte très dense sur 100 km². [Le programme](../../outils/plateau/usure.py) calcule la distance signée en mètres à la ligne la plus proche. Pour chaque tronçon, il relit le résultat au milieu, sur l’axe et à 76 cm de part et d’autre. Il écarte les lectures de force absolue inférieure ou égale à 0,35 aux embranchements et aux changements d’usage. Ainsi le nombre de lectures varie légèrement. Le P95 retenu est celui du chemin ayant le P95 le plus élevé.

| Côté | RG8 décompressé | Lectures | Plus grand P95 | Plus grand écart |
|---:|---:|---:|---:|---:|
| 1 536 | 4,5 Mio | 16 949 | 8,04 cm | 205,71 cm |
| **2 048** | **8 Mio** | **16 954** | **3,91 cm** | **24,94 cm** |
| 2 560 | 12,5 Mio | 16 951 | 2,79 cm | 17,88 cm |

Le petit format coupe trop tôt la distance dans les virages. Le format retenu préserve le dessin pour un coût inférieur de 4,5 Mio au plus grand. L’écart isolé le plus fort du format retenu se trouve sur la piste de la tour. Les seuils de régression de 8 cm de P95 et 30 cm au maximum sont fixés après la comparaison. Pour reprendre l’essai depuis `outils/plateau`, appeler `list(ecart(compiler(n=n)))` avec les fonctions de `usure.py` pour chacun des trois côtés.

Le contrôle visuel en Équilibré a porté sur 25 vues avant et après ajout des traces et de la projection verticale dans les escarpements. La première passe conservait des droites trop nettes près des roseaux. La seconde associe le même léger déport aux herbes et à la terre. La [recette complète](fabrication.md) a aussi permis de retirer les 64 derniers texels de l’ancien puits de l’anse sur le plan. Les onze fichiers se reproduisent ensuite à contenu identique.

## Rebord et nuées

Le banc enregistre les six poses absolues de [la série de la couronne](../../outils/plateau/cotes.json) dans l’ordre du tableau. Fenêtre de 1 920 × 1 080, champ 68°, profils automatiques sur le même écran, sans limite de cadence, processeur graphique GTX 1070. Les colonnes donnent le P95 en millisecondes par image à chaud. Chaque profil garde sa propre résolution interne. L’œil au sud est exceptionnellement placé **au-delà du garde-corps** pour examiner la matière de la lèvre par comparaison avec le parvis accessible à Rēzeru. Les six mesures fixes sont distinctes des marches.

| Pose | Ancien fond, Équilibré | Nuées en pleine résolution, Équilibré | Demi-résolution, Équilibré | Avec la nouvelle couronne, Équilibré | Léger | Économie |
|---|---:|---:|---:|---:|---:|---:|
| `rezeBas` | 5,41 | 22,16 | 6,15 | 6,80 | 4,60 | 2,43 |
| `sudDebout` | 3,95 | 17,99 | 4,89 | 5,52 | 4,34 | 1,75 |
| `nues` | 1,92 | 17,63 | 3,21 | 3,21 | 2,33 | 1,11 |
| `plateau` | 7,87 | 19,35 | 9,82 | 9,70 | 6,25 | 2,75 |
| `fuite` | 4,33 | 11,57 | 5,18 | 5,61 | 3,76 | 1,35 |
| `soleil` | 3,14 | 17,26 | 4,02 | 3,91 | 2,82 | 1,17 |

Le premier passage à moindre résolution laissait des stries en visée rasante et coûtait encore 12,63 ms à Rēzeru. Les essais suivants ont séparé la transmission précalculée, les petites déchirures des nuages et la découpe des rayons. Les trois dernières colonnes couvrent les mêmes 170 images par prise sur la révision avec les joints du rebord et la voûte mobile. Ces écarts portent sur des révisions de travail successives et le décor évoluait entre les prises. Ils indiquent le coût de la scène, sans attribuer chaque différence au seul matériau.

Le contrôle des nuées exige que les deux tranches extrêmes soient vides et que la variation au raccord horizontal reste inférieure à 1,5 fois la variation moyenne entre voisins. Le masque au-dessus de 16/255 occupe 45,7 % du volume. Les douze sorties du [générateur](fabrication.md) se reproduisent après décompression et normalisation des fins de ligne.

### Saut, diagonale et dépose

`--controle --corniches` exerce la marche, le saut et la caméra libre. Le garde-corps à 4 m du bord arrête le marcheur avant la limite du disque. À Rēzeru, l’essai initial laissait la capsule à 78 cm du sol en maintenant la marche pendant un saut. En biais, l’avancée latérale s’arrêtait à 55 cm. Le rejet de tout le déplacement annulait aussi la chute. La nouvelle réponse fait rejouer le déplacement autorisé par le moteur physique, gravité comprise. Au bassin des Sources, la première tangente s’arrêtait dès qu’une section de terrain différait de la précédente. Une correction de profondeur limitée à 17 mm de déplacement horizontal suffit ici à franchir le raccord.

- Les 28 contrôles sans affichage passent à 13, 30 et 60 images simulées par seconde. Le pas de physique reste identique. En deux secondes, le trajet oblique parcourt 4,51 m le long du parvis et 3,65 m le long de la rive. La bordure laisse au moins 44 cm au centre du marcheur. La profondeur sous les pieds reste inférieure à 31 cm.
- À l’arrivée au parvis, la vue charge 8 pans de couronne sur 112 en Équilibré. Elle en chargeait 112 parce que le sol local se situe sous zéro. Le choix du pan tient désormais compte de la distance à son axe radial. Au retour à Horunka, les 8 pans sont restitués.
- Les essais de dépose dans le vide, sous le rebord, au centre du bassin et au large échouent comme prévu. Le retour par **F** conserve l’appui du marcheur.


Une vérification indépendante a montré que le premier cas « sous le rebord » se trouvait à 5 172 m du centre, donc déjà à l’extérieur du disque. La commande **G** pouvait alors remonter à travers la dalle. Trois nouvelles sondes sous le parvis, sous la place et à 13 cm sous les pieds vérifient le refus des poses ascendantes. Un **F** reçu entre la demande de pose et le pas suivant doit également annuler la demande. Les 33 contrôles de corniche passent à 13, 30 et 60 images simulées par seconde après correction.

### Portée de la voûte

La première grille perdait ses reliefs au plus tard à 268 m, même en portée manuelle. Le [contrôle de la dalle](../../outils/plateau/test_dalle.gd) couvre onze couples de distances, du retour au réglage du profil jusqu’au plein détail sans limite. Il vérifie la portée du matériau, le passage aux plaques, la couverture du disque par visée et le retour à la grille mobile. Une première sonde à 47 km appelait la dalle directement sans la réduction du regard d’index que réalise le lecteur. Avec le chemin réel, 98 contrôles réussissent sans affichage. Les 268 plaques fines et les 112 pans de couronne sont demandés sans limite. Les plaques fines ne sont plus demandées au retour à 750 m selon le profil.

J’ai aussi examiné le zénith, le survol de la forêt, la prairie, la jonction de la Tour et le bord de Rēzeru en Équilibré à 896 × 504, puis avec la seule voûte étendue à 400 m. Les joints se prolongent vers la fuite de l’horizon sans rupture de carreau. Cette vérification ne mesure pas Max sur le PC de destination.

```powershell
& $godot --headless --path jeu --xr-mode off --script "$PWD\outils\plateau\test_dalle.gd"
```

### Herbe et ombres en vue haute

Pour départager le tapis uniforme et les nappes qui reprennent le mouvement des brins, neuf poses en Équilibré à 1 920 × 1 080, 163 images par pose. La première variante laissait des cases en vol, la deuxième traçait des bandes trop régulières. La troisième déforme l’ondulation et réduit les éclats. L’ajout des ombres lointaines à cette troisième version donne les temps suivants.

| Vue | P95 avant, ms | P95 retenu, ms | Temps graphique avant puis après, ms |
|---|---:|---:|---:|
| Plaine de haut | 11,76 | 13,54 | 10,46 → 12,54 |
| Chaumes à 72,78 m | 9,12 | 11,41 | 8,06 → 10,31 |
| Est | 9,73 | 11,24 | 8,88 → 10,49 |
| Arbre | 10,34 | 12,23 | 9,22 → 11,21 |
| Pluie de fleurs | 9,47 | 9,95 | 8,19 → 8,73 |
| Pétales | 10,92 | 11,70 | 9,73 → 10,57 |
| Feuillage | 12,85 | 12,97 | 11,88 → 12,34 |
| Anse | 10,45 | 11,91 | 9,65 → 11,32 |
| Marais | 9,58 | 11,42 | 8,01 → 10,06 |

La dégradation de 25 % sur les chaumes déclenche une comparaison par retrait sur une copie unique. À 137 images par essai, le P95 de 11,51 ms redescend à 9,97 ms sans les ombres, à 10,81 ms sans la couverture des herbages et à 11,43 ms sans les irrégularités du chemin. Les écarts ne s’additionnent pas. Je garde les deux effets. Les cimes restent ancrées quand les ombres dynamiques s’arrêtent, les fleurs ne virent plus d’un coup au vert en montant. Les vues de marche testées restent sous la cible. Ces poses fixes ne mesurent pas les arrivées de secteurs.

### Fenêtres et fermeture du comparateur

Une série de deux vues du village en 864 × 486 a écrit ses deux images et ses deux mesures, puis dépassé les 140 s accordées au processus. Une attente comparable était déjà survenue avec le témoin. Aucune cause isolée. Sur copie, avec les mêmes douze images de préparation et des marqueurs de sortie autour du retrait du journal, de la libération du village et de la fin de la boucle, les trois nouveaux essais se sont terminés en 12,24 s, 7,58 s et 7,05 s. Les premiers essais lancés sans le dossier de vues explicite sur cette copie sont écartés. Le jeu garde ses attentes de fin des lectures et des captures en cours. Un avertissement de ressource encore en vie à la fermeture de l’une des séries de l’atelier du bâti ne s’est pas répété en mode détaillé.

### Marcher dans la Cité

Le premier essai sur 47 traits et 21 variantes a trouvé un obstacle, une pente ou une limite sur 19 traits et 4 variantes parmi 210 457 sondes. Cette mesure comprend des points de travail, comme le premier départ décalé près du Palais. Après les [reprises de voirie](terrain.md#du-trait-de-la-carte-au-passage-entre-les-maisons), le deuxième essai en copie a vérifié 195 329 points sur 83 377,66 m sans obstruction. La version réintégrée lit les décimales d’origine pour tous les points conservés. Une subdivision à 50 cm disparaît à l’arrondi. Le troisième essai couvre les mêmes 83 377,66 m et **195 328 points**, avec un écart maximal au sol de 0,041 mm et une pente maximale de 4,25°.

Le deuxième relief intervient seulement dans la campagne et dans les raccords de l’eau quand le chemin est déplacé. En tout, 37 097 hauteurs changent dont le plus grand écart atteint 2,42 m. Le sol, la nappe, les tuiles, les masques, Dalhari, les semis et les appuis du bâti sont recalculés. Les 28 ouvrages, les trois tables et les 13 nouveaux centres de jardin conservent les mêmes définitions. Les empreintes des seuils comprennent 16 442 parcelles et 1 120 jonctions.

À 30 images simulées par seconde, les départs et fins de trajet des 40 promenades dans chaque sens, les escales, les sondes et les 47 survols aboutissent à **476 contrôles sans écart**. Le vol rapide a traversé 674 secteurs cumulés en 6 004 images. Aucun secteur manquant, aucune perte du point de retour et 47 poses au sol, à moins de 0,32 mm du niveau attendu. Cette vérification accompagne la marche continue. Les contrôles sans rendu n’indiquent pas la fluidité de la promenade.


La marche en continu sur la copie des rues précédant le dernier arrondi a passé 333 contrôles avec vol. Les 94 parcours à 24 images simulées par seconde représentent 166 745,97 m et 1 206 051 images de marche. Aucun choc, perte d’appui ou secteur absent. Le plus grand écart vertical de marche vaut 14,68 mm par arrondi supérieur. Les tests de la version assemblée reprennent ces rues avec leurs coordonnées de livraison.

### Jardins au sol et passages en vol

Les 22 chemins traversent les huit préaux dans les deux axes et font le tour des cinq fontaines et de la serre. Le banc a parcouru 3 380,96 m en 44 trajets, sans choc ni perte d’appui. Les 4 144 sondes sur 1 690,30 m et la marche ont passé 114 contrôles. L’écart vertical maximal de la marche est de 2,87 mm.

Le premier vol groupé a passé 377 des 379 tests. À Medai, le son de la terre restait audible sur la mosaïque. Aux ruines orientales, une dépose par **G** visait le sol sous les dalles situées environ 85 mm plus haut. La [carte des parvis](terrain.md#seuils-et-circulation) couvre désormais les placettes, la détection de pierre suit le dessin des deux seuils et la dépose cherche d’abord tout dallage proche sous les pieds. La seconde passe a réussi 380 contrôles, dont les refus de dépose dans les cinq vasques et la restitution des fontaines après éloignement.

Les 84 vols à environ 64 m au-dessus des axes, ouvrages et jardins ont traversé 443 secteurs cumulés en 3 244 images sur 47 753,87 m. Le pilote déplace la caméra par bonds de 16 m au plus. À chaque arrivée, il vérifie le retour de la caméra aux pieds, refait le vol puis demande la pose à l’autre bout. Aucune absence de tuile requise, aucune perte du point de retour. Les 84 déposes ont abouti. Le plus grand écart à la surface du terrain est de 84,8 mm, sur les dalles elles-mêmes.

### Pré du couchant

La retouche de la [crête de l’ouest](terrain.md#le-pré-du-couchant) a changé 5 027 sommets du relief. Le bassin, les masques de voies et les positions des ouvrages, jardins et bâtiments restent identiques. Les implantations végétales reprennent les hauteurs du sol. Depuis l’œil à 11,598 m, l’essai relève 7 001 points de terrain vers le reflet à −5,20 m et autant vers la porte à 28,89 m. Dégagement minimal de 1,64 m sur le terrain seul. Le contrôle automatique garde une marge minimale de 1 m. Les prises à hauteur d’œil en Équilibré avec visibilité portée à 2 km, champ de 68° et lumière du soir à 100 % vérifient les feuillages et la ligne de remparts. Un premier reflet trop rouge a été repris. Le dernier essai ajoute le contre-jour d’un banc de nuages bas à l’ouest.

Le lot `--traversee=couchant --releve=couchant --survol=couchant --escales --corniches` a passé 166 contrôles à 30 images simulées par seconde. Les 303 sondes du sentier de 129,52 m relèvent une pente maximale de 11,93° et un écart inférieur à 0,016 mm. Aucun choc ni appui manqué. La dépose après le vol est à moins de 0,29 mm de l’appui prévu.

### Suivre la flèche en marchant

La marche de contrôle habituelle vise les points successifs du chemin. Ici, `--boussole=tout` oriente le marcheur d’après la seule direction proposée à l’écran, actualisée par le pilote toutes les 0,2 s. Cette première campagne porte sur les 40 promenades disponibles à ce stade, dans les deux sens. La simulation rejette un choc, une perte d’appui, un écart de 3 m, un trajet dépassant 125 % de la longueur et 5 m de marge ou trois secondes sans progrès. On peut isoler le premier tronçon d’un itinéraire ou un groupe, numéroté à partir de zéro, par exemple `--boussole=theatre,entre-quais` ou `--boussole=2` pour les Traversées.

- Avec une visée à 9 m, cinq des 44 premiers trajets ont touché un obstacle à l’amphithéâtre, sur les parvis et le long des quais. Le retour entre les quais s’est arrêté après 728 m. La [nouvelle visée](../../jeu/plateau/guide.gd) raccourcit la corde du virage si elle s’éloigne des sommets intermédiaires de plus de 27 cm. Sa portée minimale est de 1,55 m. Huit trajets de reprise ont parcouru 7 034 m sans choc, en restant à moins de 50 cm du tracé.
- À la grande place, le parcours nord cumulait deux fois le même accès de 10 m. Le point projeté repartait vers l’entrée au retour sur cette portion. Les quatre passages bloqués sur les liaisons Horunka–Tour et porte nord-ouest–Tolbana sont à moins de 30 cm les uns des autres. La [liaison longue](../../outils/plateau/chemins.py) quitte désormais l’anneau au carrefour. L’accès à la place reste intégral pour ceux qui y arrivent ou qui en partent. Le contrôle de fabrication signale les doublons adjacents et les demi-tours sur place sur les 144 parcours.


Les seize trajets du groupe Traversées rejoués après modification ont couvert 98,10 km sans choc, à 84 cm au plus de leur tracé. À l’issue du correctif sonore ci-dessous, les cinq groupes ont passé ensemble **85 contrôles**. Les 80 trajets de 40 promenades ont parcouru **184 411,8 m simulés** en cumulant les deux sens et les tronçons communs. Les 80 arrivées étaient valides, avec appui, sans choc et à moins de 89 cm du tracé pendant toute la marche. Banc du projet sur Godot 4.8 standard, sans rendu, pas fixé à 20 images/s et sortie audio Dummy. Les distances sont tirées des bilans de trajet. Le rapport du premier banc conservait seulement un booléen par ligne. La version suivante distingue le détail `boussole_…` de la réussite `passage_boussole_…` dans `resultat.json`.

### Interruption native sur les marches accélérées

Trois parcours précédents ont quitté le processus Windows pendant les trajets 16, 26 et 76, sans bilan final. Sur le troisième, le débogueur et les symboles de Godot 4.8 standard ont localisé la violation d’accès dans le thread du mélangeur audio, lors de la [copie des réglages de bus](https://github.com/godotengine/godot/blob/4.8-stable/servers/audio/audio_server.cpp#L227-L231). La même pile s’est présentée à la seconde notification.

Les [anciens réglages](https://github.com/godotengine/godot/blob/4.8-stable/servers/audio/audio_server.cpp#L1455-L1469) sont libérés après une image supplémentaire. La [mise à jour audio](https://github.com/godotengine/godot/blob/4.8-stable/main/main.cpp#L5161-L5163) suit le traitement de la scène. L’hypothèse est que le thread du mélangeur est parfois retardé pendant la copie, alors que le jeu sans rendu enchaîne plusieurs centaines d’images par seconde. La pile établit le point de la faute. Elle ne démontre pas à elle seule l’ordre des accès.

Le [pilote muet](https://github.com/godotengine/godot/blob/4.8-stable/servers/audio/audio_driver_dummy.cpp#L62-L69) tient le verrou pendant son travail. [Ambiance](../../jeu/ambiance.gd) le prend et le relâche aussitôt pendant le traitement de chaque image et à la fermeture, sans calcul ni attente volontaire entre les deux opérations. Le but est de laisser finir le bloc audio déjà en cours avant le retrait des réglages anciens. Voir [AudioServer.lock](https://docs.godotengine.org/en/stable/classes/class_audioserver.html#class-audioserver-method-lock) et le [passage du verrou au pilote](https://github.com/godotengine/godot/blob/4.8-stable/servers/audio/audio_server.cpp#L1496-L1502).

Une répétition complète sur ce banc a franchi 1,11 million d’images avec une moyenne de 22,6 µs pour l’appel et une pointe de 147,3 ms pendant des travaux concurrents. Il faut mesurer le comportement en jeu rendu à part. Le compteur de l’export donne le numéro de l’image la plus lente et le nombre d’attentes dépassant 1, 16 et 60 ms. Un parcours réussi avec Dummy n’écarte pas tout risque d’intermittence et ne mesure aucune sortie matérielle.

Sur l’export Windows d’essai antérieur aux retouches du district est 5, la même commande passe **86 contrôles sur 86** avec le relevé de synchronisation actif. Les 80 trajets cumulent 184 411,5 m. Le plus grand écart à la ligne atteint 0,884 m. Le processus se termine normalement après 1 112 489 images, 15,7 µs en moyenne pour l’appel, 8 755 attentes de plus de 1 ms et 15 de plus de 16 ms. Deux dépassent 60 ms. Les pointes de 74,15 et 75,41 ms coïncident avec la préparation de la végétation et le lancement d’un autre contrôle graphique. Les journaux n’établissent pas de lien de causalité.

### Balcons et retour à la plaine

Le premier contrôle des quatre îlots a couvert 648,17 m. Le second ajoute la marche jusqu’aux quatre portes, les empreintes des pas, la présence de l’herbe en relief et son retrait. Sur le banc sans rendu à 30 images simulées par seconde, `--controle --balcons` passe **58 contrôles**, 12 trajets, 6 490 images et 710,28 m. Les 12 arrivées sont franchies sans choc, sans trou ni perte d’appui. Écart vertical maximal du marcheur de 33,5 mm. Les quatre déposes sur les tours sont refusées. La pose en haut puis au sol sous chaque île fonctionne. À Horunka, les quatre groupes de collisions ont été restitués, sans banque, touffe ou objet de ces îles restant dans le gestionnaire de proximité.

Les 4 486 positions des arbres et massifs présentent au plus 1,58 mm d’écart par rapport aux triangles importés, après prise en compte de l’enfouissement des racines. Sur ces mêmes positions et les 138 jalons des sentiers, le quadrillage des touffes donne un écart de 3,82 mm au P95 et 17,20 mm au maximum par rapport aux cotes. La marche emploie les triangles. Vérifier la lisibilité des seuils à `porte_hetres`, `porte_erables`, `porte_cloches` et `porte_brumes` dans les [cadrages](../../outils/plateau/cotes.json).


### Accès à Rēzeru

Le contrôle local `--controle --corniches --traversee=vallon --releve=vallon --survol=vallon` passe **43 contrôles** à 30 images simulées par seconde après la reprise du sol. Le trajet depuis la prairie et son retour représentent 4 504,41 m et 40 725 images, sans choc ni perte de pied. L’écart vertical maximal est de 29,2 mm. Le relevé indépendant couvre 4 983 sondes. Après les 17 changements de secteur en vol, la pose à l’extrémité s’écarte de 1,72 mm de la cible. Trois rayons atteignent bien les nouvelles arêtes. Les appuis se libèrent au retour.

La [vérification des maillages](../../outils/plateau/controle.py) sépare les 1 114 pierres exportées par composantes connexes après réunion des coutures. Chacune traverse le nu du terrain. Le pied le moins enfoncé reste à 19,3 mm sous ce nu. Les 122 silhouettes physiques ménagent le passage des axes de marche. Les douze comparaisons Vulkan Équilibré vont de la croupe au dernier dégagement. La première passe sur la pierre laissait filer quelques joints dans la terre. La correction limite leur relief à l’emprise pavée. Six prises figurent dans les [cadrages absolus](../../outils/plateau/cotes.json) sous `reze_`.


### Carte et chaussées du troisième export de développement

Avant la nouvelle passe sur les jardins et les talus, l’export 0.3.0 de travail sur Windows passe 192 contrôles avec `--court --plans`, puis 215 avec `--escales --album-plateau`. Les vues des 82 arrivées et les 11 onglets ont été examinés à 1 536 × 864 en Équilibré. Le premier regard au Jardin des Sources était tourné vers l’abri et laissait la fontaine hors champ. Le second cadrage suit le canal depuis la bordure du chemin. Les séances suivantes reprennent cet emplacement.

Le même binaire avec `--headless --fixed-fps 30 -- --controle --traversee=rues --releve=rues --survol=rues` donne **380 contrôles réussis**. Les 94 traversées couvrent 166 742,51 m et 1 507 534 images, sans choc imprévu, perte d’appui ou secteur absent. L’écart vertical maximal atteint 58,1 mm. Les 47 relevés cumulent 195 328 sondes sur 83 377,66 m, avec 4,25° de pente maximale. Les 47 survols traversent 674 limites de carreau. Chaque retour au point d’ancrage et chaque pose à l’autre bout ont abouti, à moins de 0,32 mm du point visé.

Le moteur sans affichage a partagé le PC avec les essais de l’atelier. L’attente du mixage sur cet essai a une moyenne de 14,0 µs, avec 11 attentes au-delà de 60 ms et un maximum de 549,9 ms. Une mise à jour des secteurs pendant les survols a pris 673,3 ms. Ces événements sont conservés dans le bilan local. Cet essai vérifie les trajets. Les mesures de cadence nécessitent un rendu à vitesse réelle et une session isolée.

### Transition des arbres du panorama

Question de la revue visuelle du 28 décembre. Une avance de 64 cm autour de 78 m éclaircissait une grande partie de la couronne des quatre îlots à la fois. Pour vérifier le raccord, conserver le centre et l’axe d’approche de la cellule la plus peuplée de chaque île, le profil Équilibré, le champ de 68° et la résolution de 1 536 × 864. Deux paires de vues par île encadrent les changements à 78 et 286 m. Comparer à l’œil puis mesurer la variation maximale des trois canaux sRGB par carré de 8 × 8 pixels dans le cadre central, en retenant les carrés dont le vert dépasse le bleu de quatre niveaux dans l’une des deux images. Garder la médiane, le 95ᵉ centile et les cas qui dépassent quinze niveaux. Le cadre mesure 336 × 240 pixels au premier seuil et 144 × 96 au second. L’image bouge et les brins ondulent. Il s’agit d’un indicateur de saut collectif, sans interprétation en fidélité colorimétrique absolue.


Les seize positions `front_` sont dans le [jeu de cadrages](../../outils/plateau/cotes.json). Pour chaque paire, les valeurs ci-dessous donnent la médiane, le 95ᵉ centile et le nombre de carrés au-dessus de 15. Le déplacement au deuxième seuil est de 71 cm.

| Îlot | 78 m avant | 78 m après | 286 m avant | 286 m après |
|---|---:|---:|---:|---:|
| Hêtres | 4,9 · 46,7 · 376 | 2,3 · 9,1 · 8 | 0,9 · 9,3 · 1 | 0,7 · 2,6 · 0 |
| Érables | 4,2 · 50,6 · 327 | 2,2 · 8,5 · 5 | 0,8 · 5,9 · 2 | 0,6 · 2,5 · 0 |
| Cloches | 9,3 · 42,0 · 474 | 2,4 · 9,2 · 10 | 1,1 · 12,8 · 2 | 0,7 · 2,2 · 0 |
| Brumes | 3,3 · 51,0 · 241 | 2,1 · 10,2 · 22 | 0,9 · 8,3 · 0 | 0,8 · 2,5 · 0 |

La bascule d’une cellule entière cède la place à un fondu par houppier. Chacun a le même centre dans ses trois représentations. Le facteur de couleur des deux modèles légers varie selon l’essence. Le plan des Érables conserve sa dominante au franchissement de la limite et les huit paires montrent une baisse du 95ᵉ centile. Un point des Brumes atteint encore 37,4 sur 255. Les bordures, le déplacement de la caméra et les feuilles en mouvement contribuent tous à la mesure. Ces couples fixes ne mesurent ni le scintillement en mouvement continu ni le confort au casque.


Le parcours accéléré avec affichage, `--controle --balcons --escales` en Vulkan Équilibré à 1 366 × 768 et pas de temps imposé à 12 images/s, réussit 194 contrôles. Il couvre le nouveau toit des pavillons, les vignes, les pelouses et les quatre bois en altitude. La vérification suivante relit les 1 113 centres des couronnes sur les trois niveaux par l’interface de rendu. Les positions coïncident au centimètre, la marge minimale de visibilité au-delà du fondu est de 6 cm. La lecture des transformations d’instances rend des valeurs factices avec un serveur sans affichage. Elle a été séparée du [balayage des distances](../../outils/horunka/test_portees.gd) qui contrôle les bornes, les effectifs et les réglages. Celui-ci donne 292 contrôles réussis avec `--balayage --brins`, y compris les refus d’écriture simulés.

### Voyages du troisième export de développement

Le 28 décembre, la séance Windows sans affichage à 30 images/s de simulation enchaîne les contrôles ci-dessous dans le même processus, en plus de la séance des rues. Elle précède la nouvelle finition des bords de chute et le dégagement des perrons de Rēzeru. Le parcours de la boussole et les franchissements repassent volontairement sur plusieurs tronçons. Les distances parcourues ne représentent donc pas des kilomètres de voies différentes.

```powershell
$epreuves = @(
    '--traversee=tout', '--traversee=ouvrages', '--traversee=jardins',
    '--traversee=voie-haute,chemin-est,vallon,passage-est,reflet,couchant',
    '--balcons', '--escales', '--corniches', '--departs', '--voyage-guide',
    '--releve=tout', '--releve=ouvrages', '--releve=jardins',
    '--releve=passage-est,reflet,couchant', '--survol=tout',
    '--survol=ouvrages', '--survol=jardins', '--survol=couchant'
)
& .\Horunka.exe --headless --audio-driver Dummy --xr-mode off --fixed-fps 30 -- --controle @epreuves
```

Les **1 084 contrôles** aboutissent. Les 202 marches totalisent 166 896,05 m et 1 509 262 images. Aucun choc imprévu, perte d’appui ou secteur absent. Le plus grand écart de la semelle à la cote sous l’axe de la capsule atteint 90,3 mm sur le retour de `sortie`. Les 87 relevés couvrent 50 942,12 m avec 114 698 sondes. La différence maximale entre le sol calculé et son appui physique est de 0,058 mm. La pente longitudinale la plus forte du relevé atteint 23,43° au pont de Rēzeru.

Les 85 survols couvrent 47 884,05 m, soit 446 changements de secteur en 3 254 images. Tous les retours et atterrissages aboutissent, le plus grand écart à la cible étant de 84,8 mm sur `est`. Les chargements en vol atteignent ponctuellement 2 274 ms au `parvis-r` et 1 729 ms à `sud-cite`. Le contrôle du mixage donne 14,5 µs en moyenne, 9 attentes au-dessus de 60 ms et 277,8 ms au maximum. Le survol accéléré coïncide avec la fabrication et l’import de plusieurs scènes sur le poste. La mémoire physique disponible est descendue à environ 540 Mio. La suite des mesures isole les changements de zone à vitesse réelle des passages accélérés.

### Les huit entrées de Rēzeru

Le contrôle de rue laissait de côté le court trajet perpendiculaire qui mène aux maisons. Lors de la revue croisée, les captures de l’atelier de bâti ont révélé des ardoises à la place du perron de la huitième maison. La première vérification sur les maillages a reproduit l’empiétement sur `Plaque_138`. Sur l’ensemble des plaques, seize ardoises entraient dans la réserve des façades, bûchers ou marches. Le remplacement de la roche par une zone dénudée conserve l’exclusion de semis à l’identique. Quatre éclats du second lot ont laissé place aux accès, sans altérer la graine des 1 110 autres.

La [vérification des seuils](../../outils/plateau/controle.py) lit séparément les triangles des affleurements et des falaises, à leurs deux niveaux de représentation. Dans la première correction, les 57 220 triangles des secteurs proches laissent les huit axes dégagés. La plus petite saillie des éclats est de 2,7 mm. Le premier essai `--corniches --escales --balcons` étendu à la marche sur ces huit accès passe 247 contrôles sur 248. Le passage devant `Reze7` est libre. En amont du perron de `Reze6`, la capsule signale un choc en montant la berge du ravin, bien qu’aucune ardoise ne se trouve dans ce couloir. L’écart entre le pied et le sol atteint 14,4 cm. Il faut vérifier la pente transversale en plus de la pente le long du passage.

Objectif pour la reprise du relief. Garder la faille sous l’arche, le terrain d’appui de ses deux culées, les huit maisons et leurs perrons. Obtenir les seize trajets sans collision ni perte du sol. Reprendre la même série au pas de 12 images/s, vérifier aussi à 30 et 60 et examiner les vues de l’entrée et de la sortie du couloir à hauteur d’œil. Refaire le trajet de la place au rebord.


La reprise resserre l’érosion au droit de l’accès de `Reze6`, puis adoucit la pente au pied de la première marche. Sur 4 100 sondes, le nez reste de 13,2 à 13,4 cm au-dessus du terrain et la pente locale culmine à 7,86°. La modification touche 61 sommets du terrain. Les huit venelles rejoignent la voie à moins de 3 mm et laissent chacune un passage de 96 cm jusque devant la première marche. Au maximum, la pente atteint 11,76° sur ces bandes. Le [cadrage](../../outils/plateau/cotes.json) `porte_rezeru7` retrouve l’entrée autrefois recouverte, `porte_rezeru6` le perron dégagé et `passage_rezeru6` le pont vu depuis la maison.

| Répétition du contrôle `--corniches` | Contrôles | Seize passages cumulés | Écart maximal du pied à la cote sous l’axe |
| --- | ---: | ---: | ---: |
| 12 i/s simulées, sans rendu | 53 sur 53 | 443,82 m | 32,5 mm |
| 12 i/s simulées, avec rendu Vulkan en 1 366 × 768, `--escales --balcons` | 249 sur 249 | 443,83 m | 32,5 mm |
| 30 i/s simulées, `--traversee=vallon --releve=vallon --survol=vallon` | 61 sur 61 | 440,80 m | 70,7 mm |
| 60 i/s simulées, `--traversee=parvis-r` | 57 sur 57 | 439,57 m | 73,6 mm |

Aucun choc, aucun secteur absent, aucune perte du sol. Le point de demi-tour se situe au premier échantillon à moins de 28 cm du dernier repère. La distance parcourue varie donc légèrement avec le pas de temps. La répétition à 60 i/s avec la position de l’écart maximal situe les 73,6 mm en quittant la première marche de la voie principale pour `Reze4`. À 1,782 m de l’axe, le centre dépasse le bord latéral de la dalle de 1,2 cm, alors que le talon de la capsule repose encore dessus. Le pied est à −0,806 m pour une dalle à −0,8084 m et une terre voisine à −0,880 m. La traversée du vallon donne 4 504,40 m sur les deux sens et 4 983 sondes au sol, sans trou, avec un écart maximal de 0,055 mm entre le calcul et la collision. Le retour après le survol de 17 secteurs aboutit, l’atterrissage se trouve à 1,72 mm de la cible. La vérification distincte entre la place et le rebord couvre 282,33 m. Les cadences imposées servent à vérifier les contacts. Pour les performances, employer une exécution sans `--fixed-fps`.

### Les deux chutes

La première vue depuis l’amont révélait une lame d’eau transversale au-dessus de la brume. La grille de la rivière dépassait de 70,75 cm la trajectoire théorique de la chute. La transition est maintenant en retrait sous le rideau et se confond avec la rivière en amont. Pour chacun des deux sites, 89 187 sondes vérifient le couloir central, jusqu’à 34 % de la largeur de part et d’autre de l’axe. Au maximum du clapot, la marge minimale au rideau théorique est de 5,1 cm aux lacs et de 5,2 cm au ravin. Les bords de ce couloir passent sous les pierres. L’examen en vol, de face et à la lèvre complète les sondes.

L’essai `--escales` lit les ancrages des deux nappes et trouve les huit appuis de berge au lancer de rayon. L’écart mesuré au contact avec le lit atteint 0,492 mm aux lacs et 0,122 mm au ravin. Les [vues](../../outils/plateau/cotes.json) `chute_lacs` et `chute_ravin` se complètent par `_seuil` et `_vol`. Les sinuosités des rives modifient 1 819 et 1 686 sommets de terrain, 1 045 valeurs du masque d’eau et 328 hauteurs de nappe. Sur 153 157 cellules de semis présentes dans l’une ou l’autre fabrication, 30 changent aux lacs et 39 au ravin. Toutes les autres conservent leur contenu binaire.


### Le terrain derrière le magasin

Le premier examen du repère `Terrain vague` ne montrait qu’une tache de terre sur un espace traversé par le boulevard. Le [relevé de la cour](terrain.md#le-terrain-vague-du-district-est-5) distingue le passage du roman et les compléments dessinés. La première implantation ajoutait un orme et 93 plantes. Les retours de murs en écartent trois. Le dernier semis ajoute au quartier 24 asters, 13 digitales, 33 fougères et 20 fragons. Les six cellules ajoutées à l’échelle de 24 m sont toutes dans le quartier. Le masque d’herbe et celui des pieds d’arbres sont recalculés séparément.

Les [prises à hauteur d’œil](../../outils/plateau/cotes.json) gardent la vue d’arrivée `arriere_cour`, le treuil de biais `arriere_puits`, la coupe du seau devant l’eau `arriere_seau`, les trois caisses, la porte du magasin et les deux porches. `arriere_vol` permet de revoir les murs le long du boulevard et les sorties libres.

Avec `--escales --traversee=rue-36,rue-37 --releve=rue-02,rue-26,rue-36,rue-37,rue-39,venelles,passage-est` à 20 i/s simulées, 168 contrôles sur 168 passent. La [marche dans la cour](../../jeu/plateau/verification.gd) assure les deux sens de la traversée nord-sud, le passage de la porte arrière jusqu’au puits et une boucle complète à son pied, soit 380,40 m, sans choc et à moins de 2,82 mm de la cote du sol. Le bruit de pas passe du pavé à la terre. La touche G conserve le marcheur sur son dernier appui dans les sept tentatives de descente à l’intérieur des caisses, du puits, d’un pilier ou d’un mur. Les sept itinéraires totalisent 26 103 sondes sur 11 277,94 m, sans défaut de passage.

Le second essai remplace `--releve` par `--traversee` et `--survol` sur la même liste de sept parcours, à 12 i/s simulées. Les 53 contrôles passent. Les quatorze marches cumulent 22 554,83 m sans choc, perte d’appui ou secteur absent. Les sept vols passent 87 changements de secteur avec retour au sol à moins de 0,30 mm de la cible. Sur les deux essais, pas de rendu et pilote audio muet. Les distances incluent les tronçons communs.


### Banc, pavillon et margelle

L’examen de la placette montrait le banc posé sur un dallage uniforme. Le [pavé, les jardinières et les six fosses](terrain.md#la-placette-sud-et-la-margelle-de-la-cité) donnent au marcheur un repère de face comme de dos. Les 366 plantes supplémentaires se limitent à six cellules du semis, avec 66 achillées, 82 anémones, 30 asters, 56 épilobes, 71 fougères, 29 fragons et 32 trèfles. Les empreintes des arbres et des pierres restent identiques. La comparaison du revêtement de la Cité montre 4 644 valeurs différentes dans la seule emprise de la placette à la précision du masque, soit 1,50 m.

Le premier chargement du contrôle a demandé d’expliciter trois booléens. Deux séries de comparaison du sol ont été écartées par le banc à cause de variables en conflit avec le relief et la texture d’usure. Les vues conservées après correction comprennent les deux côtés du banc, une vue en surplomb, le pied du troisième tronc et les deux floraisons de profil. Les [cadrages](../../outils/plateau/cotes.json) `margelle_visite`, `margelle_blocs` et `margelle_reflet` contrôlent la lecture de la rue et de la rive. `pavillon_visite` reprend la traversée validée au [pavillon de l’îlot ouest](bati.md#pavillon-de-lîlot-ouest).

- Essai sans affichage à 20 i/s simulées, `--controle --escales --traversee=rue-43,rue-10 --releve=rue-03,rue-43,rue-10,rue-32`. Les 172 contrôles passent. Les boucles du banc et du bassin totalisent 166,43 m, les deux chaussées 5 012,82 m aller et retour. Pas de choc, d’appui perdu ou de secteur manquant. Écart au sol sous 2,84 mm. Les 30 678 sondes couvrent 13 083,60 m d’axes sans obstacle ni trou.
- Essai affiché en Équilibré à 1 536 × 864, 68°, 12 i/s simulées, `--controle --corniches --escales --album-plateau --balcons`. Les 346 contrôles passent, dont les 82 arrivées et les 46 marches à pied sur 1 832,91 m. Les 168,02 m du banc et de la margelle donnent au plus 2,81 mm d’écart. Le contrôle fait le tour de la margelle et passe des deux côtés du banc. Le sol de chacune des six fosses est distinct du pavé voisin pour les bruits de pas.
- La relecture des maillages a repéré des doublons sur le pont de Tolbana et deux toitures. Les câbles répétaient les 23 traverses, soit 644 triangles de trop. Les deux versants des abris `Ormes` et `Fuseaux` répétaient chacun 424 triangles aux angles. Après correction, les 12 fichiers des ouvrages et les 6 des parcs sont reproduits à l’octet depuis les scènes rouvertes. Les six familles du [contrôle](../../outils/plateau/controle.py) passent le test des faces reprises et celui des surfaces nulles. Le contrôle des feuilles et pétales fermés réunit 334 568 triangles.

### Préparation de la mesure de la tour des Brumes

Dans la série `--balcons` à douze images/s simulées, la marche de la tour des Brumes dépasse deux fois la cible de 33,33 ms au 95ᵉ centile. À 1 366 × 768 les deux sens donnent 40,2 et 43,1 ms. À 1 536 × 864 les valeurs sont de 47,5 et 47,0 ms. Le profil est Équilibré à 68°. La flèche des Érables atteint 33,9 ms au retour dans la seconde série. Ce sont des signaux en essai fonctionnel.

Pour isoler la charge, reprendre des poses sur ces chemins à 1,67 m, regarder aussi vers la plaine, puis dans les branches. Départager le coût des ramures fines, du panorama d’arbres, du sol, des herbes, des ombres et du plateau visible autour des îlots. Les retraits de familles ne servent qu’au diagnostic sur copie. Comparer les temps du moteur et les primitives mesurés après stabilisation, sans plafond, sur la GTX 1070. Contrôler les chemins et les transitions sur les deux autres îlots. Conserver les quantités, les teintes et les portées. En cas de solution technique, alterner le témoin et la candidate au moins deux fois et inspecter les mêmes prises de jour. Une baisse obtenue par retrait d’un détail visible serait à rejeter.

### Les appuis vus à travers les triangles · 28 décembre 2026

Deux départs en rase-mottes devant le pont des Jardins ont révélé un obstacle visible que la capsule ignorait. À 12 mm du bord, le dépassement maximal de la maçonnerie allait de 0,286 à 0,481 m selon le boulevard. Le même contrôle a trouvé 71 mm sur le vieux pont de Rēzeru. Au premier essai après reprise, une fissure horizontale dépassait encore de 20,2 mm sur ce dernier. Son profil a été repris. Un joint du plancher lointain des Châtaigniers descendait 117 mm sous l’appui, au milieu du passage.

Le contrôle `assises` de [controle.py](../../outils/plateau/controle.py) lance des verticales à travers les triangles des GLB le long de cinq ou sept lignes par modèle. L’écart mesuré est la plus haute intersection sous 2,10 m au-dessus du profil, moins la hauteur du profil linéaire de [la marche](../../jeu/plateau/ouvrages.gd). Le pas longitudinal ne dépasse pas 5 cm. La première et la dernière sonde sont à 12 mm du bord. Sur les deux jetées, les lignes restent dans la bande entre les casiers. Les potelets et les rives du platelage ne sont pas assimilés au passage.

| Surface | Modèles | Sondes | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Bois de près | 11 | 43 481 | −33,7 mm | +4,3 mm |
| Bois de loin | 11 | 43 481 | −48,9 mm | −25,3 mm |
| Pierre de près | 17 | 196 320 | −11,9 mm | +9,6 mm |
| Pierre de loin | 17 | 196 320 | −37,0 mm | −2,5 mm |

Les creux du bois comprennent les joints au-dessus de la sous-face continue. Le dessin ne règle pas l’altitude du marcheur. Les deux versions gardent les mêmes profils, appuis et angles. Les 12 GLB de la scène `Ouvrages.blend` rouvrent sur 56 maillages et 909 310 triangles, avec des réexports identiques. Les six ensembles de décor et les 422 maillages du bâti passent un contrôle commun des triangles écrasés et des faces de même orientation superposées. Les faces de contact opposées entre deux pierres restent admises. Les limbes et les pétales détaillés vérifiés sur les parois, terrasses, chutes, corbeilles et murs comptent 359 912 triangles. Toutes leurs arêtes ont une contrepartie en sens inverse.

### Tour des Brumes, mesure et décision · 28 décembre 2026

**Diagnostic.** La pose `brumes_couronne` de [cotes.json](../../outils/plateau/cotes.json) se trouve au-dessus du sentier. La première vue vers les érables s’appelle `erables_couronne`. Utiliser les altitudes absolues, 68° de champ, le profil 2 et Forward+. Toutes les mesures graphiques ci-dessous emploient la GTX 1070. Sur copie, en 1 536 × 864, la pose chargée passait de 38,99 à 10,96 ms de temps graphique quand on masquait les rameaux, de 38,99 à 36,95 ms en masquant les arbres de fond et à 34,77 ms en coupant toutes les ombres. Le témoin sans retrait revenait à 38,94 ms. Au retour, les deux premiers temps étaient de 36,45 et 12,90 ms. Ces masquages n’existent pas dans la distribution.

Dans la vue d’aller, le volume réellement demandé aux rameaux, effectifs des objets répétés compris, atteignait 16 913 100 triangles et 40 380 756 sommets. Le compteur de primitives du banc compte une géométrie par groupe et ne mesure pas seul cette charge. L’indexation garde le nombre de triangles et ramène le total des sommets soumis à environ 21,67 millions. Avec la sélection directionnelle on relève 13 801 500 triangles et 17 738 204 sommets en 1 280 × 720 au même rapport 16:9. Répartir chacun des six départs d’un rameau dans un lot distinct ne laissait espérer qu’environ 5 % de triangles en moins pour un risque de sextupler les appels concernés. Cette hypothèse de calcul est restée en dehors du jeu.

**Poses fixes.** Comparaisons sans plafond en 1 920 × 1 080, 94 images par vue après préparation, sur les six cadrages ci-dessus, dans l’ordre `brumes_couronne`, `brumes_retour`, `brumes_lisiere`, `brumes_feuilles`, `erables_couronne`, `brumes_sentier`. Les résultats représentent le plus haut 95ᵉ centile des six temps par image et la moyenne des six temps graphiques. Ordre des essais H, J, K, F, J, K, F, H. Le témoin F possède déjà le plateau, les nouveaux sous-bois et les quatre îlots accessibles.

| Variante | P95 maximal, deux passages | Moyenne GPU, deux passages |
|---|---:|---:|
| F, herbier non réindexé | 48,06 et 53,60 ms | 38,78 et 41,99 ms |
| H, réindexation et limite sphérique | 33,50 et 39,76 ms | 24,97 et 30,30 ms |
| J, pas d’observation raccourci | 32,89 et 35,49 ms | 24,23 et 28,18 ms |
| K, boîte et sphère projetées | 31,68 et 37,28 ms | 24,03 et 28,47 ms |

Seconde série sur les quatre premières poses, 86 images après préparation. Ordre K, L, M, M, L, K. K atteint 31,56 puis 36,98 ms. L, avec les deux programmes réservés aux cimes, 31,42 puis 33,26 ms. M, avec une transformation manuelle des sommets, 31,89 puis 34,31 ms. Les fréquences médianes de calcul de la carte sous charge ont baissé de 1 784 à 1 506 MHz au fil de cette série. Les écarts de quelques dixièmes ne départagent pas les programmes à fréquence constante. L a été retenu pour sa simplicité et remis à l’épreuve en marche.

**Contrôle d’image.** Vent nul et pas de temps imposé pour 20 paires en 1 536 × 864. La réindexation seule laisse deux images identiques. Les autres présentent au plus deux niveaux sur 255 d’écart par composante. Le passage à H donne 20 images identiques à la réindexation seule. Une variante abandonnant les tangentes changeait des valeurs de plus de 200 niveaux. Elle a été écartée. La marge de rotation du choix L a ensuite été étendue jusqu’au bout du rameau. Ses enveloppes restent prudentes à 150 % de vent.

Par rapport à la seule réindexation, cette sélection plus précise laisse 18 images identiques. Elle modifie deux pixels de la glycine de moins de deux niveaux et 48 pixels d’un hêtre en `brumes_retour`, dont huit dépassent deux niveaux. Dans une série séparée de trois poses, ce dernier écart disparaît quand on élargit la marge de vue de 1,50 m, et les deux versions sont identiques si l’on impose le niveau de maillage maximal. Le changement d’enveloppe du groupe influe donc sur le niveau automatique. Le biais de 1,125 de la version retenue garde ce hêtre détaillé. Dans les 20 paires, 17 images deviennent identiques, la différence de la glycine reste limitée à un niveau, et deux autres vues montrent le modèle plus détaillé du hêtre. Dans ces deux vues, 19 et 2 pixels sur 1 327 104 s’écartent de plus de deux niveaux, avec des pointes à 59 et 76. Les positions des plantes, silhouettes et densités sont inchangées.

**Marche à vitesse normale.** `--controle --balcons` dans une copie du jeu de développement, en 1 920 × 1 080 sans synchronisation verticale ni plafond. Le profil de départ est Équilibré. Les 59 contrôles comprennent les quatre allers-retours et les trajets des seuils. Les deux valeurs de P95 du tableau concernent la tour des Brumes. La pointe couvre l’ensemble des quatre îlots.

| État | P95 aller | P95 retour | Pointe | Distance sur les quatre îlots |
|---|---:|---:|---:|---:|
| H | 35,5 ms | 35,3 ms | 42,2 ms | 710,12 m |
| L | 32,8 ms | 31,6 ms | 35,8 ms | 709,78 m |
| Choix avec marge de rotation étendue et biais de 1,125 | 32,3 ms | 32,5 ms | 36,5 ms | 709,61 m |

La dernière marche représente 11 038 images. Aucun choc, perte d’appui ou secteur absent. Le plus grand écart entre la position du pied et la surface évaluée sous son axe est de 3,29 cm. Le retour des Érables atteint 26,1 ms au P95. La carte est passée de 63 à 85 °C avec une pointe à 87 °C, sans intervention sur les réglages matériels. La marge à 33,33 ms est étroite. Ce résultat porte sur la promenade dans cette version de développement et ne garantit ni le coût de chaque visée fixe ni le comportement de la machine Ultra.


Vérification complémentaire de la préférence de 1,125. En portant cette valeur à 128 dans une copie, pour imposer les triangles détaillés des rameaux, les 20 vues restent identiques sur les trois composantes de couleur. Le gain de précision relevé sur les deux vues de hêtre correspond bien au niveau le plus détaillé de ces modèles. Ce constat est limité à la série.

### Mesurer le changement de feuillage depuis le dessous des Érables

Une relecture du calcul de portée a signalé un cas manquant. Le feuillage détaillé prenait la portée du village jusqu’au moment où les yeux franchissaient le plan Y = 48 m. La silhouette de relais utilisait la portée des îlots pendant tout le vol. À 40 m de plein détail, un rameau du bord pouvait donc avoir déjà disparu alors que le relais était encore transparent.

Dix images de référence à 1 536 × 864, puis dix avec [le choix par arbre](../../jeu/rendu/frondaison.gd). Profil Équilibré, plein détail 40 m, 68°, pas fixe de 1/60 s. L’œil est en X = 861,246 et Z = 882,035. La cible est (819,905, 64,9, 853,282). Faire varier Y entre 47,12 et 52,4 m. Les sept images à partir de 48,02 m sont inchangées à l’octet près en RVB. Sur celle de 47,98 m, 1 274 pixels changent de plus de 16 niveaux sur 255 sur au moins une composante. Ils se trouvent tous sur les couronnes. De 47,98 à 48,02 m, l’écart d’une image à la suivante dépasse ce seuil sur 29 293 pixels du témoin et 28 496 du candidat. Dans la bande des cimes repérée après examen, X de 262 à 1 273 et Y de 380 à 458, on passe de 2 625 à 1 828. Le mouvement de la caméra contribue aussi aux différences.

### Ruines, grottes et marches du levant

Le scénario `--controle --seuils` approche chacun des [quatre fronts de Dalhari](terrain.md#descendre-sous-le-rempart-revenir-à-la-lumière-du-col) sur trois lignes dans les deux sens. Les deux premières volées à arêtes vives laissaient la capsule sans appui pendant 2 à 16 images dans les essais en échec. La première série limitée aux ruines a échoué à 12 contrôles sur 29. Après ajout des biseaux aux surfaces de contact, deux répétitions ont passé les 29 contrôles. Le terrain réentaillé change 54 sommets. La reproduction du semis conserve le contenu des 153 188 cellules considérées.

| Relevé sur les fichiers de jeu | Volée basse | Volée haute |
|---|---:|---:|
| Sondes de la pierre au-dessus de la terre | 120 790 | 217 422 |
| Dégagement minimal et maximal | 6,3 à 37,2 cm | 1,4 à 44,3 cm |
| Sondes sur le parement, écart minimal | 3 094 à −29,0 mm | 5 902 à −4,0 mm |
| Sondes sur les triangles d’appui | 3 770 | 6 786 |
| Centres de rangs retrouvés par le moteur | 30 sur 30 | 54 sur 54 |

Le creux des rainures est compris dans la mesure du parement. La différence de cote des 84 centres contrôlés reste sous 0,002 mm. Le test de fermeture touche les quatre fonds sur neuf rayons chacun. Douze déposes par G, depuis 18 m sur les ruines et 2,143 m dans les deux abris, retrouvent le sol attendu. Les 13 fichiers de décor ouverts depuis `Dalhari.blend` redonnent les mêmes empreintes après réexport. La vérification des fleurs, frondes et feuilles fermées de l’ensemble du décor couvre alors 611 468 triangles.

La première série étendue passe les 47 contrôles. Une autre instance du moteur a démarré pendant cette session accélérée. La pointe de 2,056 s a motivé une répétition seule à vitesse normale. Sur le poste local, en développement, Équilibré 1 920 × 1 080, la répétition passe les **47 contrôles**. Les 24 trajets couvrent 404,52 m en 9 212 images, sans choc imprévu, perte d’appui ou secteur absent. Le P95 le plus élevé est de 19,30 ms et la pointe atteint 22,59 ms. L’écart vertical maximal sous l’axe du corps est de 9,69 cm lors des passages d’une marche à l’autre. L’attente du mixage en sortie muette culmine à 1,875 ms sur 9 563 images du processus.

La lecture d’image a porté d’abord sur 72 vues des anciens seuils puis, après les reprises de maçonnerie, sur 78 vues des portails et des grottes. Les 34 dernières vues des deux abris confirment les fougères en bas et les fleurs groupées sur quelques fissures en haut. Les 14 cadrages à reprendre sont dans [cotes.json](../../outils/plateau/cotes.json).


### La faille, les portes et les deux jetées

**28 décembre 2026.** Les premiers madriers restaient sous la terre jusqu’à 3,63 m à la cabane de pêche et 4,84 m au petit port. Après la reprise des profils, 205 971 sondes à la cabane et 312 471 au port placent le dernier contact à 17 et 7 cm du bord. On compare les deux surfaces tous les centimètres sur 71 lignes. L’écart d’entrée reste sous 6 mm et le bois dégage la terre de plus de 2 mm dès 30 cm. Sur la traverse de la porte nord-est, 7 373 lectures du pavement donnent au moins 123,8 sur 255 après filtrage, pour une valeur écrite de 127.

Dans la gorge de Rēzeru, le rayon vertical trouve l’intrados à 5,375 m au-dessus du lit sec. `G` permet de se poser dessous. Deux sondes latérales au pied des maçonneries y interdisent la pose. On entendrait de la terre en bas et de la pierre en haut, d’après les deux matériaux retournés. Le relevé des huit entrées examine 72 230 triangles. Les 1 359 pierres de la gorge et du bourg comprennent 172 roches qui subsistent de loin. Aucun nez de marche ne dépasse 13,4 cm sur le perron de la faille.

Les 19 fichiers de `Tables`, `Ouvrages` et `Rocailles` reproduisent leurs empreintes après réouverture des scènes Blender. Les montages des végétaux dans les quatre banques détaillées contrôlées par [`plis`](../../outils/plateau/controle.py) comptent 580 540 triangles fermés après redistribution des touffes sur les parois des cascades. Les 156 contrôles de la voûte passent avec les nouvelles consoles.

`--seuils` reprend les quatre seuils du levant et du couchant, les trois grandes portes dans l’axe du rempart, la galerie nord-est et le passage sous l’arche. Sur le jeu de développement, le premier essai sans affichage élargi aux ouvrages, aux huit rues et aux escales passe **304 contrôles**. Les 86 marches totalisent 2 843,11 m. Puis la commande suivante isole les temps en marche au réglage Équilibré, à 1 920 × 1 080, sans limitation du débit.

```powershell
& $godot --path jeu --rendering-method forward_plus --windowed --resolution 1920x1080 --disable-vsync --audio-driver Dummy --xr-mode off -- --controle --seuils --traversee=jetee-peche,port-est,pont-rezeru,vue-moulin
```

Le test graphique passe **78 contrôles**. Les 42 trajets totalisent 1 461,25 m et 35 038 images sans perte de secteur, choc imprévu ou image sans appui. Le maximum des P95 vaut 19,04 ms à la sortie basse de la grotte, la pointe générale 22,95 ms. L’écart à la cote sous l’axe de la capsule atteint 96,8 mm dans les escaliers. Les attentes de mixage donnent 16,7 µs en moyenne et 1,91 ms au maximum sur les 35 607 images de la session.

### Reprise isolée des quatre survols

Après les [ralentissements en charge concurrente](#voyages-du-troisième-export-de-développement), `--controle --survol=parvis-r,sud-cite,est,direct` reprend les quatre itinéraires sans autre fabrication lourde sur le poste, sous le même rendu graphique à 1 920 × 1 080. Le programme avance la vue par bonds d’au moins 11 m, sauf le dernier de chaque tronçon. Les temps de ce tableau mesurent le travail du plateau, hors reste de l’image.

| Survol | Tracé | Images | Secteurs rencontrés | P95 | Pointe |
|---|---:|---:|---:|---:|---:|
| Parvis de Rēzeru | 142 m | 10 | 2 | 3,24 ms | 3,30 ms |
| Sud de la Cité | 2 270 m | 160 | 15 | 4,61 ms | 5,04 ms |
| Porte nord-est vers Medai | 5 060 m | 338 | 43 | 5,86 ms | 6,96 ms |
| Grande porte nord vers Rata | 3 077 m | 206 | 24 | 4,33 ms | 6,04 ms |

**16 contrôles sur 16**. Chaque `F` conserve l’appui du marcheur et retrouve sa position. Chaque `G` aboutit à moins de 2 mm de la destination. Le plus long délai de mixage atteint 1,30 ms. La forte pause n’est pas reproduite dans ces conditions. Le faible nombre de mesures au parvis et les changements de contenu depuis le troisième export empêchent d’attribuer cet écart à une cause unique.


### Le terrain, les sons et les distances

L’épreuve `--escales` ajoute neuf contrôles pour les sons de Tolbana. Elle examine la position du pignon et la lecture unique de la cloche. Elle vérifie la détection du changement d’heure aux valeurs limites, l’entrée et la sortie de portée des meules et des deux fontaines, l’accélération des ailes et l’arrêt du vent. La session sans affichage associée aux seuils passe **292 contrôles**. Aucun signal horaire n’est attendu pour une arrivée juste après l’heure ou avec le son coupé. Les mesures de la boucle finale donnent une crête à −7,01 dBFS et un saut de quatre unités d’échantillon sur 32 768 au raccord. La cloche culmine à −4,5 dBFS environ 92 ms après son départ. L’écoute dans le moteur reste à faire sur les enceintes ou le casque du joueur.

Au cours de la préparation du rapport, l’essai sur Windows a montré qu’une demande de création de dossier pouvait renvoyer un résultat positif alors que le chemin visait déjà un fichier. [`controle.gd`](../../jeu/controle.gd) vérifie que le répertoire existe effectivement, vérifie les sorties du compte rendu et signale les erreurs de compilation. Vingt vérifications locales du rapport passent, y compris les quatre fautes provoquées. Elles couvrent l’emplacement occupé, les échecs d’écriture JSON et texte et une erreur de shader.

Le [test des portées](../../outils/horunka/test_portees.gd) avec `--balayage --brins` passe **304 contrôles**. Le calcul porte aussi bien sur les pieds des arbres que sur les origines de leurs rameaux. Les 3 205 arbres du village et du raccord donnent une plage de 0,70 à 36,56 m. Les 1 113 arbres des quatre balcons donnent 62,44 à 82,09 m. La séparation à 48 m est donc applicable sur le CPU et dans les deux programmes de feuillage. Le passage à l’horizon sans limite appelle 3 206 tuiles de relief et 524 d’eau. Le retour à 750 m à la place du village retrouve 108 tuiles de relief et une d’eau. Les quatre mailles centrales du relief sont prises en charge par le terroir fin.

Une séance graphique distincte vérifie `--leger --seuils --escales --album-plateau --survol=parvis-r,sud-cite,est,direct` sous Vulkan Mobile, 1 280 × 720, à 20 images/s de simulation. L’option `--leger` sélectionne le profil de secours Économie, horizon confirmé à 290 m. **321 contrôles** passent et les 82 vues d’arrivée sont produites. Il s’agit du jeu sur écran en développement, avant les massifs de rive, sans mesure du débit graphique.

### La terre au bout des planches

Les 24 vues témoins montraient un dégagement d’herbe rase sans trace d’usure devant les premiers madriers. Après la pose des galets et des bouquets, la première version a passé **179 contrôles** avec `--controle --traversee=jetee-peche,port-est --escales`, dont 15 sondes par jetée, de la terre à la planche. La lecture des sommets a cependant montré que trois feuilles de la cabane et neuf du port restaient entièrement dans le terrain. L’attache passe de 21 à 9 mm sous le pied de la rosette et le départ de chaque limbe se rapproche de l’axe.

| Jetée, matière | Pièces jointes par leurs sommets | Pied le plus haut | Sommet le plus bas |
|---|---:|---:|---:|
| Cabane, galets | 235 | −2,62 mm | +1,86 mm |
| Cabane, feuilles | 2 038 | −7,22 mm | +11,24 mm |
| Port, galets | 294 | −2,68 mm | +1,90 mm |
| Port, feuilles | 2 197 | −7,21 mm | +5,87 mm |

Les [sondes sur le GLB](../../outils/plateau/controle.py) rassemblent les sommets aux coutures des normales et des coordonnées de texture, puis isolent chaque feuille et chaque pierre. Les onze flotteurs de grès du filet de chaque ponton sont décomptés séparément. Les 12 banques d’ouvrages se reproduisent après réouverture des deux versions. Seule `amarrages.glb` change. La vérification d’épaisseur de l’ensemble des quatre familles couvre alors 639 640 triangles fermés. La revue de 30 puis 16 vues, à hauteur humaine et en surplomb, a conduit à prolonger le sentier jusqu’au pas de la cabane.


### Profil Léger et nouveau passage par les mares

Le même parcours de contrôle que sur Économie a été refait avec `--controle --mesure=1 --seuils --escales --album-plateau --survol=parvis-r,sud-cite,est,direct` sous Vulkan Mobile, 1 280 × 720, à 20 images/s de simulation. Le parcours régional prend la priorité sur la mesure de la place. L’horizon lu au départ et au retour est de **480 m**. La version en développement, avec la première plantation de Rata et la tour détaillée, passe les **323 contrôles**. Les 82 escales ont une image et un contact au sol vérifié. Les quatre vols couvrent 10,55 km sans perte de secteur, avec retour et atterrissage. Un calcul Blender distinct s’est déroulé pendant une partie de la séance. Ces résultats portent sur le fonctionnement.

Les 36 vues témoins des deux mares et des jetées montraient une rive claire, de nombreux points d’écume et des accès peu plantés à Rata. La première reprise distingue les deux teintes d’eau et les épis. La lecture des sommets confirme l’attache des 4 160 feuilles et 243 hampes. La revue des 36 mêmes vues sur écran montre encore deux bandes de terre régulières à côté des entrées. La seconde version introduit des touffes basses, de petites rosettes et des pierres aux teintes de la berge. La relecture des [GLB](../../outils/plateau/controle.py) donne les résultats suivants.

| Tablier | Feuilles de rive | Hampes | Galets | Pied végétal le plus haut | Rayon du modèle |
|---|---:|---:|---:|---:|---:|
| Joncs | 3 605 | 94 | 99 | −8,72 mm | 24,687 m |
| Brumes | 3 452 | 149 | 98 | −8,65 mm | 20,148 m |

Les deux versions ont redonné les 12 fichiers d’ouvrages à l’octet près depuis la source réouverte dans Blender. Seule la banque `pilotis.glb` change par rapport à la livraison des jetées. Les contrôles portent sur l’enracinement, la largeur disponible, la hauteur du sommet de chaque feuille sur la berge et la continuité de la prise au vent des tiges. Les plantes peuvent être partiellement immergées. Les 197 galets recoupent le sol. Les 79 feuilles flottantes de ces deux franchissements se comptent séparément.

### Revue de Rata et de la tour sur le jeu assemblé

La direction a contrôlé les nouvelles ressources dans le jeu après les vérifications de l’atelier. Série de 34 cadrages du jour et de 18 vues du soir, 1 120 × 630, champ vertical de 68°, Équilibré, en plus des séries consacrées à la [tour](bati.md). Les vues `joncs_pilotis`, `joncs_boue`, `rata_epis` et `rata_nympheas` du [carnet](../../outils/plateau/cotes.json) laissent distinguer les groupes bas, les hautes tiges et les parties dégagées au milieu de l’eau. La sente rejoint aussi la porte de la cabane de pêche en vue inverse depuis les premières lames.

Les anneaux et la patine des attaches restent lisibles de près au pied de la tour. Les deux bornes restent distinctes derrière les arbres au soleil bas. Les quatre vues `tour_vol0`, `tour_vol1`, `tour_loin1` et `tour_loin2` conservent les liserés du fût sous la voûte. La légère variation de silhouette du premier relais du seuil mesurée en atelier est acceptée. Elle épargne le sol et le débouché du sentier. Les deux ensembles sont retenus pour la distribution.


### Des chemins courts sur l’écran et sur le terrain

Le volet **Paysages** porte le catalogue à 48 promenades. Les séries `--court --plans` sont passées à 199 contrôles réussis, à 1 536 × 864 sur Forward+ et à 1 280 × 720 sur Mobile avec `--leger`. Les marges des boutons prennent en compte la largeur des lettres dans la police du jeu. Le test vérifie les six onglets dans leur ordre d’affichage, la sélection de **Corniche → Aiguilles** et ses 256,13 m. Ces prises limitées à 40 images par seconde servent à l’examen de l’interface.

Sur la copie de travail, la [sente de Dalhari](terrain.md#un-détour-au-bord-de-dalhari) modifie 554 points sur deux tuiles, pour une surélévation maximale de 8,55 m. Dans l’image des accès, 552 cellules changent à Dalhari et 80 à Tolbana autour de la maison déplacée. Les tuiles de l’eau, les lits de pierre sous la corniche et le reste du disque conservent leurs données. La banque proche de Rēzeru est restée identique à l’octet.

L’essai à 3 m de large laissait 109 des 5 274 sondes préliminaires au seuil du son sur terre ou en dessous. À 3,50 m, le tracé du jeu atteignait encore une valeur de 68/255 dans un virage. Après passage du centre à 91/255, les 5 278 sondes de l’axe restent à 71/255 ou plus dans la lecture ponctuelle du pas et à 82,1/255 ou plus dans la lecture bilinéaire du sol. La pente longitudinale maximale atteint 25,2 %. À l’arrivée, 34 833 sondes couvrent 17 visées vers le sud sur 57° et 232 m. Ces lignes contrôlent le relief seul.

Les trois banques de `Rocailles.blend` ont été réexportées à l’identique. La lecture des sommets et des faces du GLB rattache au sol les 434 pierres de l’éperon. La base la moins enterrée pénètre de 24,8 mm dans la terre. Les cercles contenant les triangles des 74 appuis laissent au moins 2,253 m entre leur bord et l’axe de la sente.


### Regroupement du col, du quai et de la sente

Après les essais des [plantations](flore.md#assemblage-avec-la-sente-de-dalhari-et-le-quai-de-tolbana) et du [bâti](bati.md#rue-au-bord-du-pont-de-tolbana), la direction a rejoué les onze allers-retours le long de la maison déplacée. Les 287,28 m ne donnent aucun heurt ni perte de contact. La plus forte montée entre deux pas atteint 2,45 mm et la descente 1,44 mm. On voit la sortie vers le pont dans l’intervalle entre les jardinières et le garde-corps. La contre-plongée au ras des lanternes et le retour depuis le pont conservent le passage libre.

Sur PC, le complément de contrôle sur les conseils de promenade porte les deux séries `--court --plans` à **203/203** chacune. Dans la vue du sorbier, le premier réglage oriente vers les ailes du moulin et le second vers les baies orange. Aucun bouton ne recouvre la ligne de conseil aux deux résolutions testées.

Série hors rendu, `--departs --boussole=5 --escales` et les neuf itinéraires `eperon,chataigniers,couchant,deux-mares,defile,vue-moulin,pont-hauts,greve-est,quai-tolbana` donnés à `--traversee`, `--releve` puis `--survol`. **453 vérifications réussies** sur l’assemblage, avant la reprise de la lèvre devant l’éperon.

| Exercice | Résultat |
|---|---|
| Suivre la flèche dans les deux sens sur Paysages | 16 directions, 3 423,14 m, aucun choc, écart latéral maximal 0,767 m |
| Parcourir les neuf axes et les escales dans les deux sens | 36 marches, 4 229,27 m, 38 291 images, aucun choc, aucun secteur requis absent, aucun pied décollé |
| Sonder les axes | 4 115 sondes sur 1 777,96 m, aucun trou ni passage obstrué |
| Survoler puis revenir au sol | 9 parcours, 1 780,28 m, écart maximal 1,72 mm |

La série `--paysages` du [banc VR](immersion.md) sur le profil CV1 simulé passe 310 vérifications. En plus de ses témoins locaux, elle parcourt les huit itinéraires dans les deux sens par le stick, puis par téléportations successives. Ces vérifications fonctionnelles à pas forcé n’établissent aucune cadence graphique.


### Les deux mares et les jetées à vitesse réelle

Le premier essai à 1 920 × 1 080 a atteint sa limite de 330 s avant le retour de la dernière terrasse. Il ne valide pas toute la série. La reprise sur le jeu assemblé, après la plantation de Dalhari et avant la reprise de son front de pierre, passe **187 contrôles sur 187**. Exécution de développement, Godot 4.8, Vulkan Forward+, Équilibré sans plafond ni synchronisation verticale, pilote audio Dummy, sans autre essai lourd. Commande `--controle --mesure=2 --traversee=pont-joncs,pont-brumes,jetee-peche,port-est --escales`. Les marches régionales remplacent le parcours de mesure de la place dans cette commande.

| Aller-retour | Distance réelle | Images de marche | Plus grand P95 des deux sens | Pointe |
|---|---:|---:|---:|---:|
| Joncs | 83,15 m | 2 376 | 12,26 ms | 13,69 ms |
| Brumes | 87,15 m | 2 469 | 12,24 ms | 22,07 ms |
| Jetée de pêche | 73,90 m | 2 575 | 11,73 ms | 13,32 ms |
| Port de l’est | 109,92 m | 3 073 | 13,48 ms | 17,77 ms |

Avec les autres escales, les 26 parcours couvrent 1 026,09 m sur 26 611 images, sans choc ni perte de contact ou de secteur requis. Le P95 le plus élevé est celui du retour de la rose de pierre, à 18,90 ms. La pointe absolue atteint 26,60 ms. Les limites de travail de la marche sont respectées ici. Pic résident du processus de 1 768,18 Mio et plus grand relevé vidéo du moteur de 1 351,63 Mio. La synchronisation du mixage a pris en moyenne 15,85 µs et au plus 1,95 ms sur 27 169 images, transitions comprises. La carte graphique atteint 85 °C pendant la séance. Ces résultats ne valent que pour les vues et trajets mesurés.


### La vue depuis l’éperon

La première série à hauteur d’œil suivait les pierres de la fourche, la trouée, l’entrée sous les arbres et la vue de retour. La forêt cachait bien les aiguilles jusqu’à la montée. En s’avançant de quelques mètres, le marcheur voyait une rangée presque uniforme de rochers. La direction a demandé une reprise des formes de la lèvre à partir des mêmes poses, puis une seconde lecture à la hauteur des failles et depuis la plaine.

Le [profil retenu](fabrication.md#le-front-gris-depuis-la-corniche) creuse le milieu du panorama entre deux bancs inclinés. Six genévriers s’attachent aux failles, une forme relevée à droite dans le champ du marcheur et plusieurs formes rampantes plus basses. La première implantation emprisonnait des rameaux dans la pierre. Les deux petits sujets sur le revers poussaient dans un lit recouvert par une dalle. Même après déplacement, le pied d’un tronc restait 42,9 mm au-dessus du rocher dans les triangles livrés. La correction projette les troncs après la création de tous les bancs et lit les diagonales du maillage via Blender.

| Contrôle sur la dernière géométrie | Résultat |
|---|---|
| Réouverture de la source | 13 GLB reproduits à l’octet, dont 4 identiques à ceux d’avant la reprise de la lèvre |
| Contact du front | 482 bancs traversent le terrain. Les 573 feuillets ont au moins un point de base à 30,7 cm ou plus sous le dessus de la pierre. |
| Continuité | Les triangles de pierre du nouveau front gardent les mêmes positions dans les banques proches et dans la silhouette utilisée pour les contacts. |
| Six troncs | À la base, le sommet de maillage le plus enterré de chaque tronc pénètre d’au moins 11,3 cm dans la banque proche et 9,9 cm dans la silhouette. |
| Feuillage à l’arrêt | 50 054 positions distinctes proches et 3 198 au relais, au moins 16,7 cm au-dessus des pans du front. Cette mesure verticale porte sur les sommets des éventails. |

La direction retient les prises de jour et du soir, respectivement 31 et 25 cadrages lors de la dernière revue, en Équilibré à 1 120 × 630 et 68°. La lumière basse permet de suivre le fil ocre de la cassure. Le houppier se détache du bois du fond. Les poses `dalhari_fourche`, `dalhari_humus`, `dalhari_versant`, `dalhari_percee`, `dalhari_seuil`, `dalhari_arret` et `dalhari_retour` gardent le parcours du marcheur dans le [carnet](../../outils/plateau/cotes.json). Les poses `dalhari_racines`, `dalhari_genevrier` et `dalhari_rampant` utilisent la caméra de vol à proximité des plantes.

### Reproduction avant le quatrième export

- Deux reconstructions dans des dossiers neufs reproduisent les 15 sorties de `controle.py --refaire` après décompression et normalisation des fins de ligne. La dernière vérifie aussi le pied des genévriers. Dans les banques proches des parois, terrasses, chutes, corbeilles et murs, 824 400 triangles de limbes et pétales forment des volumes fermés.
- `bati_controle.py --rejouer` reproduit `bati.json` et `bati.bin` à l’octet. Les 17 203 implantations restent en place entre les trois niveaux. Le registre de 1 698 secteurs comporte 17 768 obstacles. Les 242 874 sondes sur 107 parcours laissent au moins 1,215 m de marge latérale.
- `flore_controle.py --toits` vérifie 531 347 obstacles, 28 tabliers et 2 611 volumes de relief. Les 119 axes et passages transversaux laissent 1,642 m libres au moins. L’écart d’appui maximal est de 0,1583 mm, hors flexion des racines. Aucune des 312 proximités entre troncs et bâti, ni des 660 entre houppiers et ouvrages ouverts, ne donne de contact. `ombres_futaie.py --verifier` confirme les deux canaux du masque, 29 491 200 octets après décompression.


## Quatrième export Windows · promenade 0.3.0

**Version comparée.** Copie figée à l’issue du contrôle des crêtes, Windows x64, Godot 4.8 stable. Même scène pour les mesures et les essais de déplacement. Les numéros d’export permettent de distinguer les essais de développement de la promenade distribuée. Les rapports et les images de diagnostic restent sur la machine.

| Fichier | Octets | SHA-256 |
|---|---:|---|
| `Horunka.exe` | 104 458 752 | `b89a96d8d8ad76bbe63f35d7311301b6c44e6208c06da40139980577ad0a8cf2` |
| `Horunka.pck` | 663 526 528 | `599d06adae2a8c2e0aa828b77c98d5a531958bdb6c01554f1ce2911a7b2842cf` |

### Les quatre marches témoins sur les deux versions

Conditions du [protocole](README.md#protocole-avant-le-premier-essai--27-décembre-2026), Intel Core i5-6600K, GTX 1070, pilote 32.0.15.6094, Vulkan Forward+, MSAA 2×, scène à 100 % de 1 920 × 1 080, option `--controle --mesure=2`. La fenêtre reste sur le bureau d’essai, sans fenêtre mise au premier plan sur le bureau du joueur. Les essais ne font tourner ni Blender ni les parcours longs en parallèle. Le rapport du jeu indique une visibilité de 750 m et le plein détail selon le profil.

Sur la place, le premier relevé isolé de la nouvelle version, 20,98 ms au P95, dépassait de 23 % les 17,02 ms du premier passage de la 0.2.0. Cette différence a déclenché la comparaison rapprochée prévue au-delà de 20 %. Trois passages de chaque version, dans l’ordre **0.2, 0.3, 0.3, 0.2, 0.3, 0.2**. Sur les fenêtres de charge relevées, la médiane de fréquence du processeur graphique passe de 1 797 MHz sur la première série à 1 506 MHz sur les trois dernières. Température maximale de 84 °C. Le tableau donne les médianes de chaque indicateur par version.

| Étape | P95 0.2 en ms | P95 0.3 en ms | Écart | Images/s 0.2 → 0.3 | P95 GPU 0.2 → 0.3 en ms |
|---|---:|---:|---:|---:|---:|
| Place | 20,64 | 21,76 | +5,4 % | 54,6 → 52,0 | 20,39 → 21,40 |
| Treille | 25,38 | 26,49 | +4,4 % | 50,1 → 45,1 | 24,94 → 26,17 |
| Sous-bois | 23,14 | 24,86 | +7,4 % | 46,9 → 43,7 | 22,66 → 24,19 |
| Racines | 16,21 | 17,57 | +8,4 % | 64,7 → 61,0 | 16,01 → 17,30 |

Les six séries passent leurs contrôles, 19 par passage dans la 0.2 et 20 dans la 0.3. Aucun secteur absent sous les pieds, aucun choc. Le surcoût médian se confirme, sans retrouver le dépassement de 20 % sur la place. Le P95 le plus élevé des douze marches de l’extension atteint 26,51 ms. La mémoire vidéo rapportée par Godot au village augmente d’environ 478 Mio sur ces quatre marches, pour un maximum médian de 1 261,41 Mio. Le pic résident le plus haut du processus atteint 1 693 Mio, contre 1 099,1 Mio pour le témoin. Les deux valeurs portent sur des mémoires différentes. Cette comparaison inclut l’ensemble des changements de la version et ne permet pas d’attribuer l’écart à une seule ressource.

### Visite et carte

Les deux séries suivantes portent sur l’exécutable de distribution. Chacune démarre dans une aire de test distincte de celle du joueur, utilise le pilote audio muet et se termine d’elle-même. Les options de la dernière colonne se placent après `-- --controle`.

| Affichage | Contrôles réussis | Images de contrôle | Options |
|---|---:|---:|---|
| Vulkan Forward+, 1 920 × 1 080, Équilibré | 388 sur 388 | 44 | `--marche --secteurs --plans` |
| Vulkan Mobile, 1 280 × 720, Économie | 203 sur 203 | 23 | `--court --leger --plans` |

La première session vérifie les dix bâtiments du village, les contacts de marche, les appuis pendant le vol et après le retour, le déclenchement de la capture et la navigation dans les écrans. La seconde repasse la carte et les réglages sur une fenêtre plus petite. À 1 280 × 720, les onze onglets de destination tiennent sur une ligne. La liste de huit chemins de *Paysages* et les deux actions de départ et d’inversion restent lisibles. En Économie, l’échelle de 70 % et la visibilité de 290 m s’affichent ensemble. L’aperçu d’une combinaison très coûteuse prévient du risque de saturation. L’essai du menu n’applique ni Ultra ni Max à la scène.

Le plus long passage dans la synchronisation du mixage est de 1,711 ms sur les 1 829 images de la première session et de 0,756 ms sur les 228 de la seconde. La présence de prises d’écran dans ces sessions réserve la comparaison de fluidité au protocole précédent.

### Entre Horunka et la porte nord-ouest

La session de mesure utilise l’exécutable Windows en Équilibré, à 1 920 × 1 080, sans plafond d’images ni capture, en reprenant les conditions de la comparaison des quatre marches. La cadence est celle de la machine. Le promeneur quitte la place à 3,32 m/s, atteint la porte, fait demi-tour et revient sur ses pas. Les 505 jalons suivent 2 517,71 m du plan par sens. On peut rejouer intégralement ce trajet depuis le dossier contenant l’exécutable.

```powershell
.\Horunka.exe --rendering-method forward_plus --windowed --resolution 1920x1080 --xr-mode off --disable-vsync --audio-driver Dummy -- --controle --mesure=2 --traversee=ouest
```

**Pointe à l’aller.** À 97 m environ du bout du tracé, près du point local (640,85, 1,11, 2 009,07), l’intervalle entre deux mesures du trajet atteint 230,80 ms. Le journal de suivi des images enregistre 242,17 ms dans la même seconde. Les horloges encadrent des parties différentes de l’image. Ce seul épisode dépasse le seuil des 60 ms pendant l’aller. Cinq nouveaux appuis de terrain ont rejoint le voisinage lors du franchissement de X = 640 m. Le moniteur de physique indique 227,64 ms dans le relevé suivant. Dans les relevés voisins, le coût des mises à jour visuelles du plateau culmine à 3,08 ms et la synchronisation du mixage à 2,25 ms. La coïncidence avec une frontière ne désigne pas encore une cause.

**Décision avant répétition.** Extraire dans une copie de mesure les points 476 à 490 inclus de `ouest`, indexés depuis zéro. Refaire cinq allers-retours avec le même profil. Relever les temps de création des appuis, du glissement, de la vérification des accès et du pas de physique. Séparer ces prises du temps d’image observé sur le binaire distribué. Repasser ensuite les 5 km complets sur ce dernier. Si l’épisode se reproduit au même endroit, isoler la partie coûteuse avant livraison. Dans les deux cas, conserver le premier résultat et les occurrences au-dessus du seuil. La méthode du [profileur de Godot](https://docs.godotengine.org/en/4.8/tutorials/scripting/debug/the_profiler.html#measuring-manually-in-microseconds) motive les compteurs temporaires en microsecondes. Le [moniteur de physique](https://docs.godotengine.org/en/4.8/classes/class_performance.html#class-performance-constant-time-physics-process) porte sur un pas physique.

**Premier aller-retour sur la distribution.** Huit vérifications réussies en environ 25 min 25 s, démarrage compris. La marche totalise 5 035,10 m et 97 047 images. Aucun choc, aucun décollage et aucun secteur absent sous les pieds. Le départ est retrouvé à environ 3,3 cm en plan. Le retour compte de nouveau 108 tuiles de relief et 21 appuis du plateau. Les 186 entrées de secteurs de bâti ont toutes une sortie. La mémoire résidente culmine à 1 683,44 Mio, avec une médiane de 1 653,58 Mio entre les secondes 10 et 20 contre 1 617,46 Mio sur la fenêtre symétrique de fin. Le processeur graphique a atteint 86 °C. Les journaux de diagnostic sont conservés en local.

| Sens | Images | Temps médian | P95 du trajet | Pointe du trajet | Plus grand écart au sol | Mémoire vidéo à l’arrivée |
|---|---:|---:|---:|---:|---:|---:|
| Horunka → Cité | 49 809 | 14,77 ms | 18,50 ms | 230,80 ms | 13,57 mm | 1 296,23 Mio |
| Cité → Horunka | 47 238 | 15,45 ms | 21,97 ms | 66,45 ms | 11,2 mm | 1 260,99 Mio |

Au retour, la pointe est située sur l’approche du pont des châtaigniers en (88,80, 2,27, 797,76). Le suivi enregistre 77,01 ms puis une mesure de physique à 63,39 ms. La synchronisation du mixage a connu son maximum de 35,58 ms ailleurs. Ajouter cinq boucles autour du pont, points 179 à 193 inclus. Observer la matière sous le pied et le déclenchement du son à chaque changement de support.

Les **P95 par partie du trajet** ci-dessous utilisent les temps d’image du suivi du jeu. Chaque seconde est rattachée à la position de fin d’intervalle. Les limites sont donc approximatives à quelques mètres. Les deux sens présentent des points de vue différents.

| Distance depuis Horunka | Vers la Cité | Vers Horunka |
|---|---:|---:|
| Village et premiers champs, 0 à 410 m | 19,20 ms | 27,04 ms |
| Bois, 410 à 804 m | 19,22 ms | 20,32 ms |
| Châtaigniers, 804 à 1 039 m | 18,43 ms | 17,84 ms |
| Prairie, 1 039 à 2 318 m | 16,95 ms | 17,17 ms |
| Porte, 2 318 m à l’arrivée | 15,53 ms | 14,60 ms |

**Reprises instrumentées des deux franchissements.** Les mesures proviennent d’une copie de travail avec compteurs supplémentaires. Le retour sur le binaire de distribution reste un contrôle distinct. Les fenêtres couvrent chacune environ 70 m dans chaque sens, avec cinq allers-retours. Les deux séries réussissent chacune 24 contrôles. Aucun choc, perte d’appui ou secteur absent au cours de ces 1 399 m.

| Emplacement | Images en marche | Plus haut P95 d’un passage | Plus longue image | Mise en place de cinq appuis | Plus longue attente du mixage |
|---|---:|---:|---:|---:|---:|
| Avant la porte, X = 640 m | 13 877 | 17,83 ms | 28,9 ms | 0,885 à 1,068 ms | 2,016 ms |
| Près du pont, Z = 800 m | 11 197 | 23,29 ms | 31,8 ms | 0,880 à 1,103 ms | 1,859 ms |

Deux passages du code chronométré à la porte dépassent 1,5 ms, avec un maximum de 2,45 ms. Au pont, aucun ne dépasse 1,5 ms, et le traitement d’un son de pas reste sous la milliseconde. L’écart vertical maximal mesuré est de 2,9 mm à la porte et 5,5 mm au pont. Les vingt franchissements ne reproduisent pas les pointes longues. Le coût courant des changements d’appui ne suffit pas à les expliquer.

### Un échantillon de rues chargées

**Sélection avant mesure.** La porte donne sur un espace dégagé. Pour mesurer aussi le coût du bâti dense, prendre dans le registre les 77 tracés de moins de 1 450 m dont tous les points ont une coordonnée Z locale supérieure ou égale à 1 200 m. À un sommet sur cinq, calculer en plan les intersections des disques de rayon 62, 234 et 801 m avec les boîtes de secteurs du [bâti](../../jeu/monde/bati.json). Ces trois distances reprennent les seuils de première apparition en Équilibré. Ignorer pour cette estimation la hauteur de l’œil, l’orientation du regard et la marge de maintien des modèles déjà présents. Pour chaque famille de modèles, la taille du bloc moins les huit octets de chaque groupe, divisée par 64, donne le nombre d’instances. Les trois lectures donnent bien 17 203 instances sur le disque entier.

- `rue-34`, près du district est 7, présente le maximum de poses dans les secteurs proches de cet échantillon, 78 au voisinage le plus dense.
- `oratoire` rassemble en moyenne 129 groupes dans les 234 m, jusqu’à 138 sur cette voie.
- `allee-fuseaux`, au jardin, atteint 347 poses au même rayon.
- `vers-transept` donne un autre type d’approche, de la grande place à la basilique.

Les disques se recouvrent. On ne doit pas additionner ces comptes. Ils servent à choisir les points de mesure. Le jeu effectue ensuite sa propre sélection du détail et le moteur détermine les objets réellement dessinés. Reprendre le protocole de marche en remplaçant le dernier argument par `--traversee=rue-34,oratoire,allee-fuseaux,vers-transept`. Cible P95 de 33,33 ms, examen des pointes au-delà de 60 ms et contrôle de l’appui dans les deux sens.

### Album du plateau sur écran

Le test `--controle --escales --album-plateau`, sur le quatrième export en Équilibré sous Vulkan Forward+, réussit 253 contrôles. Les 82 images de 1 920 × 1 080 sont distinctes et ont été relues. La série en Léger sous Vulkan Mobile, 1 280 × 720, avec `--controle --mesure=1 --seuils --escales --album-plateau --survol=parvis-r,sud-cite,est,direct`, donne 323 contrôles réussis et 82 vues distinctes. Les pas de temps imposés à 15 et 20 images/s et la prise de vues ne servent pas à juger la fluidité.

Le [guide](README.md#six-haltes-à-hauteur-dœil) utilise des prises de la première série. Sur les deux panneaux urbains, le profil Équilibré montre d’abord le rempart à travers les fleurs, puis les feuilles rousses au-dessus des pavés. Sur les vues de forêt, distinguer la lisière du champ, le chemin du verger et les vieux troncs du bois de la tour. Les répétitions de façades sont plus visibles hors des places principales. Douze paires ont aussi fait l’objet d’une comparaison visuelle entre ces profils. En Léger, le détail au sol et les ombres proches sont plus discrets, la porte de la Cité entre plus tôt dans la brume. Le bouquet de la tour, la voûte de feuillage, l’arc du bassin irisé et les couleurs des balcons restent lisibles.

### Contrôle des deux seuils de l’est

L’exécutable du quatrième export donne un premier tour des rues à **380 contrôles sur 380**, dont 94 traversées, 47 relevés et 47 survols. Sur les autres secteurs, deux contrôles sur 1 288 échouent, puis un sur 78 pour le dernier lot de raccords. Les échecs concernent les relevés `est`, `est-raccord` et `chemin-est`. Les marches sur ces mêmes chemins vont à leur terme. Les deux vérifications observent le terrain de façon différente.

- Au portique du levant, six sondages par approche relèvent un écart de 7,05 à 16,05 cm. Deux tracés empruntent cette même arrivée.
- Au seuil haut, douze sondages du départ vers le col relèvent jusqu’à 4,95 cm.
- Le contrôle interrogeait seulement la couche 1 du terrain à ces endroits. La dalle de marche appartient à la couche 4, que le marcheur prend en compte. Les rayons passaient au travers de la dalle jusqu’au sol en dessous. Une copie de contrôle compare les deux masques à chaque position. Pour les 24 observations signalées, la surface sur la couche 4 appartient bien à la géologie des ruines et suit la cote prévue. Le même contrôle couvre `fin-est`, `sortie`, `vallon`, `pont-boulevard07` et `rue-13`. Sur ces huit tracés, le plus grand écart à la surface attendue descend à 0,055 mm environ.
- La [sonde](../../jeu/plateau/verification.gd) retient maintenant les appuis de ces deux paliers en plus des marches de Rēzeru et de Dalhari. Les perrons des maisons restent exclus du sondage des routes. Le seuil de 23 mm, la limite de pente et les appels à la capsule restent inchangés. Refaire le relevé de tout le réseau sur un nouvel export.

### Revoir les tabliers des boulevards

Le premier aller sur `rue-13` réussit les contrôles d’arrivée et d’appui. Il présente cependant un écart de **58,09 mm** sous la surface du pont `Boulevard07`. Des relevés sur chaque pas de physique à 90 Hz, sur le jeu de développement avec les mêmes données, retrouvent le mouvement en (4 193,759, 0,107, 3 697,679). Le rayon vertical reste à 0,04 mm de la cote du modèle dans cette fenêtre. Le corps descend de 59,96 mm et remonte de 58,76 mm aux deux pas consécutifs, en gardant le statut d’appui. Ce défaut peut être manqué en observant une image sur trois.

Le [guide des formes de collision](https://docs.godotengine.org/en/4.5/tutorials/physics/collision_shapes_3d.html) distingue la précision de la surface triangulée et celle du contact. Voir aussi les propriétés [du corps et de son appui](https://docs.godotengine.org/en/4.5/classes/class_characterbody3d.html). Le moteur de la visite est GodotPhysics3D. Conserver la capsule de rayon 31 cm, sa marge de 3 mm et son rappel au sol de 244 mm. Faire varier uniquement les triangles de contact. À section constante, chaque rectangle de 22 m de large sur environ 1,964 m de long avait deux triangles. Le partager en cinq ou onze bandes sur la largeur conserve la pente et les deux extrémités. Sur les 18 m centrés sur le point d’alerte, les deux variantes donnent un déplacement vertical maximal de 5,26 mm, les deux sens et les deux approches confondus.

**Départage sur les dix boulevards.** Dans une copie d’essai, marcher entre les abscisses −53 m et +53 m du tablier en 27 tronçons égaux. Faire l’aller et le retour sur l’axe et aux déports ±1,099, ±4,02, ±6,61 et ±9,46 m. Soit 180 passages par configuration. Interroger les appuis à 90 Hz, indépendamment de la cadence simulée à 30 images/s. Vérifier le rayon, l’appui, la distance à la cote et les variations d’un pas au suivant. Compter les sauts de plus de 12 mm et de 24 mm sur ces pentes régulières. Préférer une variante sans saut au-dessus de 12 mm et sans enfoncement au-delà de 12 mm. À résultats comparables, retenir la solution qui demande le moins de triangles. La mesure porte sur le contact. Les modèles visibles et le jeu de textures restent inchangés.

La comparaison en cours distingue nettement le découpage d’origine de ceux à cinq et onze bandes. Étendre l’essai à **deux puis trois bandes** avec les mêmes neuf lignes et critères pour déterminer le plus petit maillage à retenir. À trois bandes sur 22 m, le rapport de la largeur à la longueur d’un rectangle est proche de celui des Trois Arches, le plus allongé des dix-huit autres tabliers.

Le passage à deux et trois bandes produit encore des variations de plus de 12 mm. Essayer aussi quatre bandes. Vérifier les dix-huit autres tabliers avant d’appliquer la décision, avec neuf tracés de même orientation. Sur chaque tablier étroit, garder 2,6 m jusqu’à chaque extrémité et 0,85 m jusqu’à chaque bord, pour éviter de confondre contact sur le tablier, franchissement et collision latérale. Mesurer aussi les huit écarts et l’axe sur la largeur restante. Toute collision volontaire avec une borne doit être identifiée à part.

**Dernier contrôle, en biais.** Un découpage ajoute des joints parallèles à la chaussée. Pour les traverser aussi de biais, reprendre les mêmes neuf déports et les 27 tronçons en inversant progressivement le déport entre les deux extrémités. L’axe reste droit. Entre les variantes à quatre et cinq bandes, appliquer les mêmes critères aux lignes transversales et aux lignes parallèles.

**Résultats au pas sur les 180 passages parallèles.** Chaque configuration réussit les 364 contrôles ordinaires, qui portent notamment sur l’appui, le chemin parcouru, les retours et la restitution des secteurs. Le compteur ajouté dans la copie d’essai lit le corps et le rayon à chaque pas de simulation durant le trajet. Le tableau donne les maxima sur l’ensemble de la série. La petite différence des nombres de pas vient des points de passage et des reprises d’appui.

| Bandes | Pas relevés | Sauts > 12 mm | Dont > 24 mm | Descente sous la surface | Variation la plus forte |
|---:|---:|---:|---:|---:|---:|
| 1 | 517 686 | 556 | 8 | 57,54 mm | 62,33 mm |
| 2 | 517 677 | 20 | 8 | 57,81 mm | 62,44 mm |
| 3 | 517 614 | 2 | 0 | 12,04 mm | 16,67 mm |
| 4 | 517 638 | 0 | 0 | 0,62 mm | 5,97 mm |
| 5 | 517 734 | 0 | 0 | 0,67 mm | 5,97 mm |
| 11 | 517 596 | 0 | 0 | 0,61 mm | 5,97 mm |

**Autres tabliers.** Sur les 319 passages lancés, les 324 645 pas relevés donnent un maximum de 10,98 mm, sans perte d’appui. Sept contrôles de passage sur 642 échouent à cause des paniers de pêche qui occupent une partie des deux jetées. Cinq allers interrompus ne déclenchent pas de retour. Les arrêts aux abscisses locales −4,73 m, 12,53 m, 12,54 m et −6,68 m correspondent aux trois groupes de paniers élargis du rayon du marcheur. Deux trajets glissent le long du panier de la petite jetée. Le joueur doit pouvoir les contourner, et les collisions doivent rester en place. En écartant ces obstacles des lignes de marche, soit des déports de 25 cm au maximum sur la petite jetée et 80 cm sur la grande, les 36 passages et les 76 contrôles réussissent. La variation maximale sur 30 510 pas atteint 2,70 mm.

**Contrôle reproductible.** Sur l’export, exécuter la commande suivante pour reprendre les 90 lignes et leurs retours. La variante intégrée observe le corps dans [`_physics_process`](https://docs.godotengine.org/en/4.5/tutorials/physics/ray-casting.html), après la mise à jour des déplacements. Elle ajoute les instants de stabilisation en bout de trajet et les mesures de fidélité au tablier dans `resultat.json`. Garder les mesures de cadence séparées.

```powershell
.\Horunka.exe --headless --fixed-fps 30 --xr-mode off --audio-driver Dummy -- --controle --boulevards
```

Le test rejoué avec le contact d’origine signale 48 lignes sur 90 au-delà de 12 mm sur au moins un pas, dont 36 avec un enfoncement au-delà de 12 mm. Sur ces 522 546 pas, le mouvement vertical maximal atteint 62,44 mm. Le rayon et la cote du profil concordent à moins de 0,05 mm.

**Décision.** Les 180 passages en biais donnent 520 770 pas à quatre bandes et 520 746 à cinq. Les deux variantes restent à 5,97 mm de variation maximale, sans perte d’appui. La descente maximale sous la cote atteint respectivement 0,73 mm et 2,52 mm. Retenir **quatre bandes** pour les dix tabliers de 22 m. Au droit de l’alerte sur `rue-13`, le contrôle local sur 18 m donne aussi 5,26 mm avec quatre bandes, dans les deux sens. Les dix-huit autres tabliers gardent un rectangle par section. Aucun changement de profil, de largeur ni de silhouette.

### Écouter les passages du jeu

Trois séries ont été enregistrées en interne sur les sources du jeu de développement du quatrième export. L’atelier de test ajoute [AudioEffectCapture](https://docs.godotengine.org/en/4.5/classes/class_audioeffectcapture.html) à la fin de la chaîne d’effets du [bus principal](https://docs.godotengine.org/en/4.5/tutorials/audio/audio_buses.html). L’effet fournit des paires d’échantillons stéréo en virgule flottante, avant le réglage de sortie. Le bus de jeu est à 56 %, soit −5,04 dB. Le pilote Dummy laisse les haut-parleurs muets. Aucune entrée audio, aucune capture des autres applications. La lecture se fait en continu dans un tampon de trois secondes. Compter les échantillons écartés, mesurer la crête et la moyenne quadratique stéréo, puis écouter des extraits autour des changements de sol et des moulins. Les durées correspondent aux paires reçues à 44 100 Hz. L’horloge du pilote muet peut s’écarter du temps réel.

| Allers et retours | Durée audio | Crête en dBFS | Niveau efficace en dBFS |
|---|---:|---:|---:|
| Pont des Joncs | 24,52 s | −8,22 | −27,38 |
| Châtaigniers, vue du moulin, pont de Tolbana, quai, ferme, jetée de pêche et allée des Aulnes | 396,41 s | −7,54 | −27,85 |
| Éperon, pont des Hauts, grève orientale et théâtre | 356,84 s | −8,15 | −27,58 |

Les 60 vérifications de trajet réussissent. Aucune des 34 299 904 paires n’a été rejetée par le tampon. Aucun échantillon ne touche la limite numérique. Sur les Joncs, le suivi des pas dénombre 14 appuis sur terre et 93 sur bois. Sur les Châtaigniers, le roulement des pas change au tablier et on entend l’eau sous la traversée. Sur l’éperon, l’ambiance de feuilles monte sous les arbres. Au théâtre, la trajectoire passe à environ 15 m du mécanisme le plus proche. Les relevés distinguent les pas en pierre du mouvement de la roue. Les sources et le mixage sont contrôlés, l’écoute sur le matériel du joueur reste à faire.

## Cinquième export Windows · promenade 0.3.0

Un nouveau relevé des empreintes de `jeu/`, hors cache d’import, isole les changements depuis le [quatrième export](#quatrième-export-windows--promenade-030). Le fichier [ouvrages.gd](../../jeu/plateau/ouvrages.gd) raccourcit les triangles de contact sur les dix boulevards. Le fichier [verification.gd](../../jeu/plateau/verification.gd) observe les dalles dans les ruines, comme le fait le marcheur, et ajoute l’épreuve des boulevards. Garder les mêmes cadrages et les mêmes seuils que pour le quatrième export.

Les empreintes SHA-256 des 612 fichiers du projet concordent avec celles du répertoire utilisé pour l’export de distribution. Tous les essais ci-dessous utilisent la sortie muette et des répertoires de préférences distincts de ceux du joueur. Les mesures de cadence portent sur des marches avec rendu, à vitesse réelle. Les séries à pas fixe servent à contrôler les passages, les distances, les images ou les commandes.

### Reprise des essais sur le projet exporté

Depuis le projet Godot ayant servi à l’export, les commandes de [fabrication](fabrication.md) et les contrôles du [profil Max](../atelier/portees-de-rendu.md) donnent les résultats suivants en simulation à pas fixe.

| Vérification | Résultat |
|---|---:|
| Portées, options seules | 144/144 |
| Portées, balayage et brins, options comprises | 307/307 |
| Village et vol extérieur | 96/96 |
| Plafond et sous-face | 156/156 |
| Disque forestier, vallon et col | 131/131 |
| Carte, menus et parcours courts en VR simulée | 79/79 pour chaque profil |

Le test des plantations examine 241 poses sur la banque de 426 417 arbres. La simulation des réglages ne charge pas le plateau entier en rendu Max sur le matériel du test.

### Dalles de l’est et ponts de la Cité

Le [contrôle de contact](#revoir-les-tabliers-des-boulevards) avec `--boulevards --releve=est-raccord,est,chemin-est,fin-est,sortie,vallon,pont-boulevard07,rue-13` réussit **463 vérifications sur 463** dans le projet. Sur 53 923 sondages, on mesure un écart maximal de 0,055 mm avec le sol attendu, sans trou, obstacle ni pose inaccessible.

Les 90 lignes et leurs retours donnent **522 498 pas de physique**, sans perte d’appui. Sur les dix tabliers, l’enfoncement maximal mesuré est de 0,62 mm, le mouvement vertical maximal par pas de 5,97 mm et l’écart maximal à la surface de 3,92 mm. Auparavant, le même contrôle signalait 48 lignes sur 90. Les deux sens cumulent 19,08 km, parcourus plusieurs fois sur des voies parallèles.

Sur l’exécutable Windows, `--controle --boulevards` réussit aussi les **455 contrôles**. Les 180 passages reproduisent les 522 498 pas, 5,97 mm de variation maximale et 0,62 mm de descente sans aucune perte d’appui. Ce test n’active ni la carte graphique ni une présentation en temps réel.

### Version remise pour l’essai sur PC

L’exécutable du dossier portable a réussi **203 contrôles sur 203** en 1 920 × 1 080, sous Vulkan Forward+ en Équilibré, avec `--controle --court --plans` et une cadence plafonnée à 30 images/s. Le contrôle vérifie notamment les deux présentations de la carte. Un démarrage ordinaire sans `--controle`, avec un exemple de préférences Équilibré de la version 0.2.0, a atteint le menu, affiché la scène et quitté normalement. Le fichier antérieur reste identique. Ce contrôle emploie une fenêtre de test, une limite de 30 images/s, le pilote audio muet et l’arrêt après 181 images. Aucune préférence du joueur ne sert de fichier d’essai.

- Les [ressources extérieures](../../outils/horunka/ressources.py) concordent sur 91 fichiers. Le contrôle des références d’import et des identifiants a vérifié 283 entrées du projet.
- L’[outil de livraison](../../outils/horunka/livrer.py) a assemblé l’exécutable et son paquet de données avec `--existant`. Les empreintes des 14 fichiers extraits concordent avec celles du dossier de la distribution. L’ouverture du ZIP par le script et l’extraction sous Windows ont été contrôlées séparément.
- Les six fichiers de commande extraits ont été copiés dans un répertoire contenant espaces, accents, parenthèses et esperluette. Au lieu de charger le moteur pour cet essai de chemin, un programme de contrôle y a relevé le répertoire initial et chaque argument transmis. Les deux profils de casque, le lancement léger et les trois niveaux de mesure donnent le bon dossier et la commande attendue. Cela vérifie le passage de `--mesure=5` au lancement, sans mesurer le rendu de Max.

| Fichier | Octets | SHA-256 |
|---|---:|---|
| `Horunka.exe` | 104 458 752 | `b89a96d8d8ad76bbe63f35d7311301b6c44e6208c06da40139980577ad0a8cf2` |
| `Horunka.pck` | 663 529 104 | `a31953d18cc074d0e35b2334fb9b957b0aa95b580ed1c7001888d888bca9e717` |
| Archive PC d’essai 0.3.0 | 610 499 144 | `a58048161787ee572b04c01bfd71eec7af8de63aeffab8be44fb78dd0b80d6a3` |

La version de test PC est installée à côté du témoin 0.2.0. Pour l’essai du joueur, les traversées automatiques restantes sont isolées de la partie, sans fenêtre de rendu, avec des préférences séparées et en priorité minimale. La consigne du 28 décembre donne la priorité à l’essai sur écran. Les contrôles VR déjà réalisés sont conservés dans le [bilan d’immersion](immersion.md). Les captures d’arrivée relues sur le quatrième export restent celles du guide. Les changements sur ce cinquième export portent sur le contact des tabliers et la vérification des appuis.

## Redimensionnement de la fenêtre · 0.3.1

L’essai PC de la 0.3.0 a montré un écart entre les dimensions calculées dans les réglages et l’échelle réelle après agrandissement de la fenêtre. La scène restait à 100 % alors que le jeu prévoyait 55 % en Équilibré avec Auto. L’écart change fortement le nombre de pixels calculés par la carte graphique. Les parcours à taille de fenêtre fixe ne testent pas ce changement.

La [notification de redimensionnement](https://docs.godotengine.org/en/stable/classes/class_node.html#class-node-constant-notification-wm-size-changed) est réservée au nœud Window. La scène de promenade est un enfant de cette fenêtre. Elle écoute maintenant [le signal de changement de taille](https://docs.godotengine.org/en/stable/classes/class_viewport.html#class-viewport-signal-size-changed) de la fenêtre principale. Elle attend 300 ms après la dernière variation avant de réévaluer la résolution. Un réglage manuel ou un aperçu encore ouvert dans le menu garde sa valeur propre. Les commandes et le texte conservent la résolution de la fenêtre. La vue du casque et les niveaux de détail du décor restent inchangés.

**Contrôle ciblé.** La [procédure](../../jeu/controle.gd) modifie la taille de la fenêtre Godot du test, sans présentation à l’écran et sans toucher aux paramètres du joueur. Sur le projet, les **12 contrôles** passent. Les valeurs sont relevées sur la propriété d’échelle 3D de la vue, en plus de la préférence. Elles ne mesurent pas la fluidité sur la carte graphique.

```powershell
.\Horunka.exe --headless --max-fps 30 --xr-mode off --audio-driver Dummy -- --controle --fenetre-auto
```

| État de la fenêtre d’essai | Échelle appliquée | Aperçu dans les réglages |
|---|---:|---:|
| 1 280 × 720 au départ | 100 % | — |
| 2 560 × 1 440 puis 3 840 × 2 160, en rafale | 55 % | — |
| 2 560 × 1 440, menu ouvert | 80 % | 80 % |
| 1 920 × 1 080, édition manuelle en cours | 100 % | 75 % |
| 3 840 × 2 160, échelle manuelle validée | 75 % | — |

L’essai utilise le même plafond de pixels et les mêmes crans que la version précédente. Il complète le contrôle des [deux portées](../atelier/portees-de-rendu.md) en isolant la résolution.

### Distribution Windows 0.3.1

Le binaire livré donne **12 vérifications réussies sur 12** au contrôle de fenêtre. La comparaison des versions 0.3.0 et 0.3.1 porte sur les 612 fichiers du projet, en excluant le cache de l’éditeur. Seuls changent le raccordement du signal de fenêtre, le contrôle dédié, la version de l’application et des lignes vides en fin de fichiers. Les données du monde, les modèles, les textures et les sons sont identiques. La marche et le guide conservent leur code. Les contrôles de parcours ci-dessus gardent le numéro du binaire sur lequel ils ont été effectués.

| Fichier | Octets | SHA-256 |
|---|---:|---|
| `Horunka.exe` | 104 458 752 | `b6f5ef8465ce15949756ec7ab8645a60aedbdb38d25d319c612f1d4dcc04d736` |
| `Horunka.pck` | 663 530 288 | `8f55fdd088eaff0170bdf75e3c125da21ed8fc4b8ee00f7c7eee0014d01217d4` |
| Archive locale Windows 0.3.1 | 610 499 920 | `68d748aad0965e7a201c6f9d755e49badcebcf1800731da8a564a9f5123702e7` |

Le programme reprend le nom du premier village pour garder les habitudes de lancement et le dossier des préférences. La version installée à part permet de quitter la première partie à son rythme. Les deux programmes lisent les mêmes préférences de la série 0.3.

Les 14 fichiers extraits du ZIP ont les mêmes empreintes que les originaux. Les six lanceurs sont identiques à ceux éprouvés avec le dossier d’essai, y compris le lanceur Max. Les versions du produit et de l’exécutable Windows sont toutes deux `0.3.1.0`.

Pour vérifier la reprise depuis Git, l’atelier a extrait de l’index 755 fichiers du jeu, de la carte, des sources de données et des outils dans un répertoire vide. Les 612 fichiers du jeu sont présents. Les contrôles retrouvent les deux index de placement à l’octet près, sans écart de contenu sur le reste de la sélection après prise en compte des fins de ligne des fichiers texte. Aucun cache de moteur n’est versionné.

### Contrôle sur écran depuis le ZIP 0.3.1

Avec le même exécutable extrait du ZIP, `--controle --marche --secteurs --plans` sous Windows x64, Vulkan Forward+, donne **388 vérifications sur 388**. La fenêtre mesure 2 560 × 1 440. Le profil Équilibré a la résolution automatique active. Sur les **73 relevés** du journal, dont 17 de menu, 48 de marche et 8 en vol, l’échelle effective vaut 80 % pour une cible 3D de 2 048 × 1 152. La lecture de la page Affichage à cette taille confirme la valeur présentée. Parmi les 44 prises du test, la comparaison visuelle porte notamment sur les quatre poses de marche, le sol et le pied des arbres.

| Trajet de comparaison | Images | P95 par image | Pointe | P95 d’écart de l’œil |
|---|---:|---:|---:|---:|
| Place | 203 | 20,21 ms | 23,42 ms | 0,053 mm |
| Treille | 186 | 23,12 ms | 24,10 ms | 0,037 mm |
| Sous-bois | 177 | 22,40 ms | 23,64 ms | 1,058 mm |
| Racines | 220 | 17,63 ms | 18,30 ms | 0,341 mm |

Le lot parcourt 52,11 m sans choc, perte d’appui ni secteur manquant. Les quatre trajets restent dans la cible de 33,33 ms au P95. Aucun échec de compilation de script ou de matériau. Aucun temps d’attente du mixage au-dessus de 16 ms. La mémoire vidéo du moteur mesurée à la fin de chaque trajet va de 1 352,07 à 1 354,90 Mio. La séance démarre avec un plafond de 30 images/s et la marche de mesure lève le plafond. La sortie audio est muette.

Ce contrôle a lieu après la fermeture de la partie sur écran, en parallèle de contrôles logiques en priorité minimale et de la préparation de la publication. Le nombre de pixels de la scène diffère du témoin de 1 920 × 1 080. Cette mesure atteste le fonctionnement de la grande fenêtre et le budget sur les quatre trajets. Elle ne sert pas au calcul d’une variation de vitesse par rapport au témoin.

### Périmètre des reprises après le premier essai PC

Pour respecter la priorité donnée à l’essai sur PC et limiter les répétitions, conserver [les premiers 5 km chronométrés et leurs deux alertes](#entre-horunka-et-la-porte-nord-ouest), les vingt franchissements locaux supplémentaires et les [quatre essais alternés](#premier-raccord). Le dernier contrôle graphique reprend les quatre marches de référence sur la version corrigée. Le second aller-retour chronométré de 5 km et l’[échantillon chronométré de rues chargées](#un-échantillon-de-rues-chargées) restent des protocoles disponibles si le jeu présente de nouveaux ralentissements. Les parcours à pas fixe ci-dessous contrôlent les déplacements. Leurs temps d’image seraient trompeurs pour juger la fluidité du jeu.

## Couverture des 151 axes

La vérification du 28 décembre 2026 réunit les rapports des versions PC d’essai suivantes. Les deux exports ont la même géométrie, les mêmes index, le même registre des chemins, le même calcul de déplacement et le même guide. La reprise de 0.3.1 porte sur la taille de la fenêtre. La [procédure](fabrication.md#vérifier-les-accès-sans-oublier-les-raccords) permet de produire les lots depuis le registre et de vérifier les rapports.

| Lot à pas fixe, sans affichage | Contrôles réussis | Marches, avec les détours de la séance | Sondes | Vols |
|---|---:|---:|---:|---:|
| 0.3.0 · réseau principal, ouvrages, jardins et compléments | 1 288 sur 1 288 | 276 · 172 134,42 m | 118 378 | 92 |
| 0.3.0 · rues | 380 sur 380 | 94 · 166 742,36 m | 195 328 | 47 |
| 0.3.1 · liaisons et compléments depuis le ZIP | 78 sur 78 | 14 · 15 095,76 m | 60 510 | 12 |

Le [rapprochement par nom, points et longueur](../../outils/plateau/couverture.py) retrouve **151 axes sur 151** dans chacune des trois familles. Les 162,442 km en plan comprennent les portions communes. En ne retenant que les allers et retours de ces axes, les **302 marches** totalisent 324 859,12 m, sans choc imprévu, perte d’appui ou secteur manquant. Les 384 marches de l’ensemble des séances, détours compris, couvrent environ 354 km. Le plus grand écart entre la semelle et la cote sous l’axe du corps est de 90,26 mm au retour de `sortie`, au franchissement de marches par la capsule de 31 cm de rayon.

Les **374 216 sondes** ne rencontrent ni trou, ni obstacle, ni point inaccessible, ni absence d’appui sur les tracés. L’écart maximal entre le sol physique et la cote calculée atteint 0,122 mm en arrondissant par excès sur `greve-est`. Les 151 survols aboutissent, avec retour au point initial et dépose à destination. Le plus grand écart à la cible vaut 4,58 mm sur `pommiers`. La couverture porte sur les axes du registre. Elle laisse hors mesure les déplacements possibles entre ces axes.

Sur la 0.3.0, l’épreuve indépendante `--controle --boussole=tout` réussit **102 contrôles sur 102**. Les **48 promenades dans les deux sens** aboutissent en suivant le cap, soit 96 trajets et 187 835,87 m, avec appui à l’arrivée et sans choc. L’écart le plus grand au tracé atteint 0,885 m en arrondissant par excès. Ces mesures à pas fixe portent sur le cheminement.

## Grande place et version Windows 0.3.2

L’[accueil](bati.md#arrivée-sur-la-grande-place), le bouton **Partir de la Cité**, les premiers pas puis la reprise sur place après pause ont été contrôlés sur Windows x64 en Vulkan Forward+. Le contrôle lit les coordonnées, le contact, la direction vers la tour, le libellé et l’état des obstacles du village. Après la caméra libre, **R** ramène à la Cité et la sélection du village rétablit ses obstacles. La vérification inclut l’examen de l’image de la [grande place](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/plateau/vues/grande-place.png), du plan d’ensemble et du retour à Horunka.

Le contrôle court du projet réussit **210 vérifications sur 210**. L’exécutable PC **0.3.2** à 1 920 × 1 080, `--controle --marche --secteurs --plans`, en réussit **395 sur 395**. Le contrôle de redimensionnement dans l’archive locale en réussit **12 sur 12**. Le lancement direct `--jouer` avec un profil vierge rejoint la marche en Équilibré. Les 14 fichiers extraits sont identiques aux originaux. Les six lanceurs, déplacés dans un dossier avec espaces, accents, parenthèses et esperluette, transmettent le dossier et les arguments attendus à un programme de contrôle. Les mesures de haute qualité et les casques restent à essayer sur leur matériel.

| Fichier de la version intermédiaire | Octets | SHA-256 |
|---|---:|---|
| `Aincrad.exe` | 104 458 752 | `8f46c12fa9c667d1e1ea3e5bb23509da79e04196d3bc9e98f49cda9c8f539d89` |
| `Aincrad.pck` | 663 531 440 | `1cdffc0265c352f4938037e4a2e211969bcbf1820a6510f4f23fa7488ebc4633` |
| Archive locale Windows 0.3.2 | 610 500 777 | `1228cf67d25add5a5a13d394ebc0d3d1a6edb95ce1148f68194b055fed8ad368` |

## Carte pendant la marche · 0.3.3

La version intermédiaire 0.3.3 a servi à la visite sur écran pendant la reprise des décors. Sur PC, les essais de **Tab** et **V** en marche et en vol couvrent les trois échelles et le changement de direction. La vérification inclut le passage au voyage, le suivi et le retrait d’une ligne de promenade, la pause, **F2**, **X** et le clic du stick droit par événements de manette simulés.

Le contrôle court de cet export enregistre 226 réussites sur 227. `mini_marche` comparait la position du corps en mouvement à celle de la carte au début de la mise à jour suivante. Dans [le contrôle corrigé](../../jeu/controle.gd), la comparaison porte sur la même image terminée, avant de relâcher la marche. Dans le projet à 1 536 × 864, les 227 vérifications réussissent, avec un écart mesuré de 0 m pour une tolérance de 1 mm. Cette correction concerne le moment de la mesure. L’empreinte de l’archive locale 0.3.3 est `0af9c137be00d0627c655c6af1632201e2612f483ce7d7a0335d67af2c3bbe69`.

## Détails de la Cité

Les retours sur le jeu PC 0.3.2 concernent onze angles. Les [jardinières et banquettes](bati.md#jardinières-et-banquettes), les [parterres de la place](flore-place.md), les [façades et les fanaux](bati.md#de-la-devanture-à-la-façade-du-palais) et la [rive du jardin](berge-aux-ilots.md) ont été travaillés puis vérifiés ensemble. Les prises personnelles, les coordonnées complètes des caméras et les journaux de partie restent sur la machine de test.

**Comparaison visuelle.** Le [banc de prises](../horunka/comparaison.md) a repris les onze cadrages dans les copies de développement 0.3.3 et 0.3.4, à 1 792 × 920, en Équilibré sous Godot 4.8 Forward+, à 55° au soir, avec 750 m de visibilité et le plein détail selon le profil. Neuf images de stabilisation précèdent chaque prise. Sur les neuf premiers angles, les yeux et les cibles restent aux mêmes coordonnées. Sur les deux derniers, le nouveau sol déplace les yeux de −2 et +753 mm. La cible reçoit le même décalage. Le recalage préserve l’inclinaison du regard et montre la rive à hauteur de marche.

**Charge de dessin.** Une prise de mesures brève, à 1 600 × 822 après dix images de stabilisation et sur douze images par position, compare les mêmes réglages sur la GTX 1070. Elle porte sur les copies de développement. Sur les neuf poses fixes, le nombre de commandes de dessin augmente de zéro ou un par vue. La somme des primitives envoyées passe de 18 987 534 à 20 167 104, soit +6,21 %. L’augmentation maximale sur une seule vue atteint +18,26 % face aux fleurs d’un bac. Les deux vues au bord de l’eau sont exclues de ce calcul, car leur hauteur a changé.

| Indicateur sur les neuf vues fixes | 0.3.3 | 0.3.4 |
|---|---:|---:|
| Médiane des commandes de dessin | 391 | 392 |
| Médiane des durées GPU moyennes par vue | 5,94 ms | 6,67 ms |
| Médiane des P95 des temps par image | 7,82 ms | 7,58 ms |
| Médiane de la mémoire vidéo annoncée par le moteur | 1 243,5 Mio | 1 253,4 Mio |

Les prises sont trop courtes pour conclure à une différence de fluidité sur une partie. Les valeurs à l’arrêt ne décrivent ni le défilement de nouveaux secteurs, ni les réglages plus élevés employés sur certaines captures du joueur. Les petits éléments proches ont volontairement reçu plus de géométrie. Les niveaux de détail des modèles de fond et les portées des profils sont conservés.

## Version Windows 0.3.4

**Exécutable livré.** Le programme démarre sur la [grande place de la Cité du Départ](bati.md#arrivée-sur-la-grande-place). Le [guide](README.md#se-repérer-en-marchant) montre comment afficher la mini-carte en marchant ou en vol. L’écran de départ, la place, les trois échelles et la superposition du guide ont été relus sur des images de cet export. Le test de la carte en mouvement relève 0 m d’écart entre le marqueur et le déplacement du joueur, sur l’image examinée.

| Contrôle Windows x64 | Résultat et portée |
|---|---|
| `--controle --marche --secteurs --plans` | **412 sur 412**. Affichage à 1 920 × 1 080, Vulkan Forward+, profil Équilibré. Entrée et premiers pas, **R**, marche, caméra libre, retour, guide, carte, appuis et restitution. Le contrôle utilise un pilote audio muet. Aucun échec de compilation de script ou de shader relevé. |
| `--controle --fenetre-auto` depuis le ZIP | **12 sur 12**. Vérification du changement d’échelle 3D automatique et du maintien d’un réglage manuel après agrandissement et réduction. |
| `--controle --traversee=rue-01,ilot --releve=rue-01,ilot --survol=rue-01,ilot` depuis le ZIP | **20 sur 20**. Sans affichage, à pas fixe, aller et retour autour du boulevard et sur l’axe des îlots, survol puis dépose. |

Les quatre marches témoins à Horunka couvrent respectivement 13,07 m sur la place, 13,07 m à la treille, 12,98 m en sous-bois et 13,02 m aux racines. Aucune collision, perte d’appui ou absence de secteur. Le P95 de l’écart de déplacement de l’œil reste inférieur à 0,89 mm sur chaque marche. L’assemblage de l’archive s’effectuait en parallèle de cette vérification fonctionnelle. Les [mesures comparatives des profils](../horunka/comparaison.md#comparer-deux-pc-depuis-la-distribution) se font séparément.

Les quatre traversées ciblées totalisent **9 832,78 m** dans les deux sens, sans choc, passage hors sol ni secteur absent. Les **11 639 sondes** du boulevard et de la liaison des îlots ne rencontrent ni trou, ni obstacle, ni point inaccessible. Les deux survols et les retours réussissent, avec dépose à moins de 0,30 mm de la cible. La [sonde verticale du quai](berge-aux-ilots.md#refaire-le-contrôle-sur-pc) contrôle séparément le parement, le sol physique et la limite de l’eau. Les autres axes conservent leurs [résultats des versions antérieures](#couverture-des-151-axes).

**Intégrité.** Les 620 fichiers du projet de jeu figé pour l’export sont identiques aux sources de travail contrôlées. Les 287 identifiants sont cohérents. La reproduction du bâti retrouve les 17 203 poses et leurs index à l’octet près, avec 17 768 appuis et 1 698 secteurs. Les six sources de bâtiments reprises et la planche végétale du sol redonnent les sept GLB livrés. Les 91 fichiers du catalogue de ressources extérieures ont leurs empreintes attendues. Les 14 fichiers extraits du ZIP sont identiques aux fichiers emballés par `livrer.py --existant`.

| Fichier | Octets | SHA-256 |
|---|---:|---|
| `Aincrad.exe` | 104 458 752 | `beff6412ad5f7d04d43d3de434ec87fe3f67e4323872c092704bcb3c5ff81008` |
| `Aincrad.pck` | 669 730 484 | `028ccecc7a2466396577de2aba19d45ba2ed563512aa08a7cffdd5a0b5940593` |
| [Archive Windows 0.3.4](https://github.com/goldaj/aincrad/releases/download/v0.3.4-plateau/Aincrad-v0.3.4-Windows-x64.zip) | 616 406 006 | `7d3502612b8a82a4435f41d0fa55faaf49657da46fc595bf88ee42dbc1463967` |

Le contrôle sur écran est prioritaire pour cette livraison. Les [réserves de direction](revue.md#essais-qui-demandent-un-autre-matériel) restent ouvertes pour les profils lourds, l’écoute et les casques physiques. L’alerte observée lors d’un passage à la porte nord-ouest reste consignée dans [le relevé de marche](#entre-horunka-et-la-porte-nord-ouest).

## Version Windows 0.3.5

Le propriétaire a validé sur son PC la promenade 0.3.4 sous réserve de [18 finitions](revue.md#finitions-après-livraison). Le 28 décembre 2026, reprise des 17 situations au sol et de la jonction en vol. [Régénération des sources](fabrication.md#reprises-de-la-promenade-035). La 0.3.4 est le témoin conservé pour la comparaison.

| Contrôle sur l’exécutable Windows x64 | Résultat |
|---|---|
| `--controle --escales --album-plateau --mesure=2` | 253 contrôles sans écart. Rendu Vulkan Forward+ sur GTX 1070. Les 82 destinations ont un appui et une image. |
| `--controle --secteurs --marche` | 327 contrôles sans écart dans chaque version en mode sans rendu. Chargement, marche, vol, retour au sol et restitution locale des secteurs. |
| `--controle --corniches --seuils --releve=defile,eperon,peche,rue-40,oratoire` | 116 contrôles sans écart sur la 0.3.5. Simulation sans rendu à pas fixe de 60 images par seconde. Les cinq relevés sont des sondes distinctes des allers-retours aux seuils. |

**Revue des images.** Comparaison de 15 départs sur les deux distributions et de six poses du banc Godot sur leurs sources respectives. Équilibré de jour, 1 440 × 810, ouverture de 68°, horizon à 750 m, plein détail selon le profil. [Positions complémentaires](../atelier/feuille-de-route-001.md#retrouver-les-vues-et-clore-une-reprise). Les images et les journaux de diagnostic restent sur le poste de mesure. Le vent et l’eau se déplacent entre deux prises. Aucune conclusion de fluidité ne découle de ces prises ni des passages à pas fixe.

**Géométrie.** Le registre du bâti rassemble 17 203 placements, 17 768 obstacles et 437 modèles répartis sur les trois niveaux. Les 107 parcours de contrôle gardent une marge minimale de 1,215 m sur les 242 874 échantillons de la première passe. Aucun contact tronc/toit. Sur la corniche, le premier ajustement des fractures a enterré des feuilles de genévrier. La reprise conserve les bancs porteurs du côté est et redresse les rameaux bas. Les feuilles restent à 13,5 cm au moins de la pierre au repos sur le maillage proche, et à 16,5 cm dans la silhouette. À Rēzeru, les huit portes restent accessibles. Les 149 appuis du pierrier de l’éperon gardent au moins 2,253 m de marge sur la sente.

**Distribution.** La vérification des 91 fichiers de ressources, puis celle des 14 fichiers lus dans l’archive, n’a signalé aucune différence. Godot 4.8 stable. Les [réserves matérielles](revue.md#essais-qui-demandent-un-autre-matériel) et la pointe ponctuelle de la porte nord-ouest restent ouvertes.

| Fichier | Octets | SHA-256 |
|---|---:|---|
| `Aincrad.exe` | 104 458 752 | `1171fbcc11204e3ec66de4d9ad4c14b34042fe79dfc821ca78aa12c59126b30c` |
| `Aincrad.pck` | 708 827 780 | `1923f2816f04bba79a504d9e1ddc54dad874ae6f4f14857082263ed4c6b6c426` |
| [Archive Windows 0.3.5](https://github.com/goldaj/aincrad/releases/download/v0.3.5-plateau/Aincrad-v0.3.5-Windows-x64.zip) | 652 534 551 | `6b2a486bc65096bdd51322c2be48d0d2dd1e0b0b875bdce07a8f7dc1a46be00a` |


## Intégration Windows 0.8.0 — 31 décembre 2026

Intégration des trois chantiers interrompus : 001 (`fc75dc20`), 004 (`90300f4a`), 005 (`337f8cab`), et du raccord indépendant 004–005 (`75018b68`). Les trois instantanés ont été conservés sur leurs branches avant fusion. Les deux sections documentaires concurrentes des passages ont été conservées. Les dix fichiers d'import absents des nouvelles ressources de Karluin sont suivis (`c943ce5f`). La version 0.8.0 a été exportée sous Godot 4.8 stable à partir de cette arborescence.

| Contrôle sur l'exécutable Windows exporté | Réussis | Écarts |
|---|---:|---:|
| `--controle --court` (Vulkan Forward+, GTX 1070, bureau isolé) | 204 | 0 |
| `--controle --rovia --porte` (sans affichage, raccord 003–004) | 10 | 0 |
| `--controle --karluin --porte` (sans affichage, raccord 004–005) | 13 | 0 |
| Total | 227 | 0 |

Import, export et les trois contrôles : code de sortie zéro. Les journaux d'erreurs des trois contrôles sont vides. Les tests de passages vérifient les transitions et le retour, pas l'intégralité des décors. Aucun nouvel essai casque physique, ni validation artistique exhaustive, ni mesure de performances. L'export est local ; la distribution publique 0.7.0 demeure inchangée.

| Fichier | Octets | SHA-256 |
|---|---:|---|
| `Aincrad.exe` | 104 458 752 | `d11322ff544730371950d9ecf96b2715def163449c9d1356eb0b2612f53655c1` |
| `Aincrad.pck` | 2 682 208 612 | `1e60b3bd8fce05e283914dd51b8b3e3229dbdfda10242eebb7a00ed6d0e9eb41` |

### Cordonnerie E00003 — contrôle final du 31 décembre 2026

Témoin intégré : Godot 4.8 stable 6b1d9928d, GTX 1070 Vulkan Forward+, profil Équilibré 1440 × 810, audio Dummy, bureau isolé Win32, jamais le bureau du joueur. Source scène révisée `3bd4412a1cd922797bb1bcc29160eb7c69cf96c5`, intégration `5545f114` ; code de carte/clavier et prise finale `b0915b84` ; GLB SHA-256 `b61c1fee9ad9d5af048fc5e2f08d8cf712e6bd4f917ff182cb701cada7cf72ef`, plan JSON canonique SHA-256 `511abfc9e272d90d504eb5514a30c3672a9660873b92aca20f7b2474a1cd95de`, Blender SHA-256 `cc40a66029950411676f240bf780e50a68eec261391d1eae0a55cee33bfceb7e`. Les contrôles portent sur ce décor seul et les témoins historiques ; le jeu a été testé en mode projet, pas un nouvel exécutable de distribution. Les images et journaux de diagnostic sont locaux ; empreintes ci-dessous pour vérifier les preuves.

| Contrôle | Résultat observé | SHA-256 du journal |
|---|---|---|
| `controle_interieurs_001.gd` sans écran, Équilibré | 33/33, zéro écart | `30a16f61ce1273ced936cf4fd4c42e09f84e35b8874105eeee1b9cf5678108d3` |
| `verifier_acces_001.gd --jouer --lieu=e00003 --clavier`, sans écran | 103/103, 122,95 m à pied | `edf16aebbff608f75295b316a0fe0e7bc6ca9059f6f4e25965b54e13d2a16391` |
| Jour, même parcours plus clavier, rendu Vulkan réel | 121/121, 122,95 m, 14 vues | `ee9243a867ee7987768e36d8eca67f12e2cf34d1a3bc4f0480277bcda521dbeb` |
| Soir, sans lanterne, rendu Vulkan réel (banc précédent sans attente de titre prolongée, mêmes assets) | 119/119, 122,95 m, 14 vues | `d147c0ebea733d0bae8215c6037734a3a438582996c0e4095594bf31d6898afd` |
| Régression `--court` graphique générale, avant retouche artistique (même moteur hors banc) | 204/204, allure marche 6,249 m/s, course 9,999 m/s | `65527d4260c4598e362b4f836791419aae513e57cadf241fcae3583fea065a32` |
| Horloger, boulanger, reliure locaux, sans écran | 245/245, 34 matrices de reliure restent à vérifier par rendu | `4e01c1259038c9ae9903bfd78e53ca3ff3757e1cff464d2b5db0fb81a4cd9bc8` |
| Horloger, boulanger, reliure, accès dans jeu sans écran | 411/411, 524,14 m à pied | `4c3d281abd7d35c04902822aaf7876ccb3f4a129ba9d5bfdade68df51c0a9a81` |

Tests complémentaires : 160/160 contrôles index Godot sur 19 783 positions (19 745 candidats + 38 anciens seuils), 68/68 contrôles d'entête six résolutions, 5/5 index Python, 10/10 inventaire, 6/6 lanceur. Fenêtres, appuis, stations, meubles et deux niveaux vérifiés à hauteur d'œil ; après retouche 159 sondes Blender de la volée, 30 maillages et 54 307 faces, contrôle des surfaces sans écart. Rendu réel jour couture des chaussures visible et rideaux dégagés ; nouvelle carte niveau 0, champ de recherche lisible, E sortie visible sans titre incongru. Empreintes vues jour : présentoir `b7b5a3ffbe12b0f5d0a163f62d6181284f2ec0db98200df89febbb00d2084fda`, plan `cfdc1c2506c003087507a7ae6bfaa02e9c345c2bc496cb4f711f8f9bef56f5e4`, retour intérieur `f6d5c05875762999a0dd3fd326d2bf436b2059e5feba0cc7aee75a249ee6b245` ; vue atelier haut au soir `c9872ca2ce23175868ff1e512d8c56c2faba3adb70d9710b011424fe44d2ac45`.

Échecs conservés dans le journal d'atelier local : parse initial (double variable q, `--check-only` exit1 malgré import exit0) corrigé, deux cadrages de volée occupés (28/30), corrigés puis 30/30, première revue artistique refusée (rideau et oreiller intersectés, présentation et ambiance), reprise puis 33/33 local et 96/96 marche, ajouté clavier/niveau 103/103. Un premier lanceur graphique appelait deux bancs simultanément à cause d'un argument superflu : arrêt de l'essai, lanceur corrigé, reprit les essais sans injection de `--controle` dans le banc personnalisé. Ne pas traiter les exécutions en erreur comme preuves. Avis de l'utilisateur, Ultra, VR et FPS en jeu libre ne sont pas vérifiés.

Revue indépendante : 14/14 vues du jour et 14/14 vues du soir, confrontées aux cinq témoins Horunka sur le même profil. Direction favorable à l'intégration : détails de chaussures, étagère sans collision de rideau, chambre et atelier, matériaux et garde-corps à l'échelle, entrée et retour lisibles, corrections UI validées. Le verre diffus et les vitrines extérieures héritées limitent la fidélité aux vues de rue ; aucune prétention canonique ni validation personnelle du joueur. Les éclairages plus nuancés du soir gardent la circulation lisible ; l'Ultra et la VR ne sont pas testés.

Audit distinct de l'outillage central : code retour 0, `ok=true`, `issues=[]`, neuf signatures géométriques de mobilier primaire distinctes ; 15/15 paires primaires disjointes sur les six premiers candidats, une applique partagée non primaire. Manifeste final SHA-256 `b5e4def31b9dd5baaa129ae4e1d02277cd8c3a0e09562cffbd98bf089f694532`, revue indépendante `871f87dfeebfd8388841640f2e8cf12d19d676a040ae800164d5ced986a9af9e`, rapport d'audit `e6a999a58929ff9814d40aea28e127c7b6eb29bc42e8418b576d726f0e1f95f3` (preuves conservées localement). Validation de direction, distincte du retour du joueur.

## Atelier des couleurs de rivière E00004 — contrôle final du 31 décembre 2026

Godot 4.8 Vulkan Forward+ GTX 1070, Équilibré 1440 × 810 en bureau isolé, intégration `2d8c41bd`. Vérification de l'accès via E, carte locale, niveaux, marche clavier, sortie et retour de la rue. Fichier GLB exact `83e3c17285ae9fb1f19a8d87d5475de17b3df11437777dfe6f4cc81041500685`. [Fabrication et retouches](../atelier/001/e00004.md).

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| Géométrie sans écran | 47/47 | `7014ea456c62ab61c0bd62615fc78fa652f97a5fc716200c5085a8feb92fb24a` |
| Accès et marche clavier sans écran | 144/144, 182,50 m | `c25f90599d1f5a46cd51eb689d0ef607a010fe9cdd6ec11c1e66dcb576c554a4` |
| Cadrage réel, fixture collision | 9/9 | `32da5fc3e35e8278c441dcde70699ae2c89a1d8527acb127dbfbed5229a04de0` |
| Rendu jour | 166/166, 182,50 m, 18 vues | `e78963741f35074c7b93e3ab4b667b625fef0d2f861317eacae53cba8591ca5f` |
| Rendu soir | 166/166, 182,50 m, 18 vues | `6372fdc53110899650820456f81b12f8378ec17bc62fd25616d9de52cb247ed8` |
| Régression accès cordonnerie E00003 | 104/104, 122,95 m | `d9b923a60d05c13cbb068b805d55bd67fe07d64ab308eb6c04d7f8338bca5ea7` |

Première tentative artistique refusée malgré 151/151 jour et soir : vide autour des cuves et de l'escalier, capture de façade contre un mur. Reprise du décor, nouveau banc de recul libre (7,085 m, FOV 91°), puis nouvelle marche et 36 captures finales réellement relues. La revue indépendante confirme une qualité comparable à Horunka et à la cordonnerie : détail du métier à tisser, variations de tissus, cuves de tailles différentes, nuancier, zone de rinçage, panneaux et tapis, seuil et carte lisibles. Réalisme du liquide stylisé limité, vitres opaques et vitrines historiques extérieures héritées ; petit coin d'obstacle haut gauche non bloquant. Aucun verdict VR/Ultra ni avis joueur. Le banc de collisions n'est pas une preuve de l'absence de toute intersection de triangles. Aucun objet canonique modifié.

Audit diversité indépendant : `ok=true`, `issues=[]`, 13 signatures géométriques primaires distinctes. Manifeste final SHA-256 `77020da3a99b11b095015828f870006ffea46dbe496fb87d8bf95173a213b9be`, revue `b9e130d4916b0220e0461d8feae001250ddc4bed54d2dff2790740da8e21e1b0`, audit `8acdfd0f866e43aae95cd137e9a39ffaab808e41727579f13546e59d74b0647d` ; preuves locales non publiées. 13 tests de la file QA passés, parse du banc exit 0. La file automatise le contrôle technique et n'approuve jamais une maison.

## Officine des six feuilles E00002 — contrôle final du 31 décembre 2026

Godot 4.8 Vulkan Forward+ GTX 1070, Équilibré 1440 × 810 en bureau isolé, intégration `79634f66`. [Fiche de fabrication](../atelier/001/e00002.md) ; GLB exact `1dc37a58eefe74aeffedbfcdd61637579f4907bf93f660dbd617184f37f63052`. Entrée et sortie E, carte d'adresse séparée, deux niveaux, chemin clavier et retour de la rue. File QA commune exécutée entièrement, provenance et empreintes vérifiées, 420 contrôles techniques, 36 vues, et revue indépendante distincte de l'agrégation.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| Géométrie sans écran | 52/52 | `5cdc6569f20e10fd5efc9a779c182365a8abd085fc0d4694c57b03ec6a57679f` |
| Accès et marche clavier sans écran | 108/108, 128,64 m | `e2717c6ac140d405c7b09bfe8c6ee6695c071fe2c9232f1a3b713b5bad6dee6b` |
| Rendu jour | 130/130, 128,64 m, 18 vues | `a810adbfeca7c7da03ee3db08d90abab116d54ae5704328e0d882879ef3c95b8` |
| Rendu soir | 130/130, 128,64 m, 18 vues | `f392543b1c2e03d186beb018a64dd16fbc395c983c009580d1cefa5a0b7d6692` |
| Régression accès teinturerie E00004 | 144/144, 182,50 m | `cbbee6953589107a4570da24fb0abd4effe4b24c19fb10734a998aafae62adbf` |

Deux refus artistiques malgré premiers résultats moteur verts : conduite de l'alambic interrompue, puis intersections entre flacons/support de la console et aisselier. Reconstruction de la conduite continue, trappe, enrichissement mural, herbier différencié ; ensuite abaissement de la console. L'audit ciblé initial comptait 178 paires strictes traversantes dans la région ; en prenant en compte toutes les traversées d'une paire de triangles, 180 avant et zéro après. Ce contrôle inter-lots est ciblé, non une preuve globale. Le banc de file a aussi révélé qu’une vue de recette nommée `arrivee` pouvait écraser la preuve de marche : préfixage `vue-arrivee`, refus des doublons restants, 13/13 tests et parse du banc réussis. Les deux vues sont maintenant présentes.

Revue finale indépendante : 18/18 jour et 18/18 soir examinées, dont rapprochements de l'alambic, de la console et de la charpente. Dégagement visible, tuyau continu, détail des flacons et herbier, composition comparable à Horunka et E00003/E00004. Fenêtres opaques et apparence de liquides stylisée ; aucune prétention canonique ni verdict joueur, Ultra ou VR. Audit final `ok=true`, `issues=[]`, trois lots primaires agrégés distincts ; ce n'est pas une affirmation de différence de chaque petit objet. Contrôle inter-maisons E00002/E00003/E00004 : 3/3 paires de signatures primaires sans intersection, Jaccard maximal 0 selon la méthode de signature, et non une preuve qu’aucun détail commun n’existe.

Manifeste `859208e87887b475b815b9292ff37bf603ba4aa6ff5d644207c373e3ce947b65`, revue `9eb6678348416ecf1e0621679f028fe2ee32c9731a3a0cb9475bfa3fbe105b1f`, audit `3913bb2582846efcc4e3d6a5f53c3dfe4793927423e33d292f8be7382016cf54`, rapport file QA `5a59ed5dcf52bfa410e3309ade3ce093cf6d01a0a2d79a6afd03a0a8da05e06f`. Preuves locales non publiées. Aucune maison n'a été validée par la file seule.

## Cartes superposées et précontrôles des poses — 31 décembre 2026

La première revue E00008 a constaté que la carte du niveau 0 affichait également une volée des niveaux supérieurs. Filtre désormais partagé par plan et mini-carte : afficher les volées qui touchent le niveau affiché, avec tolérance métrique pour l'appui, sans modifier les plans historiques ni les cartes non superposées. Album de tous les niveaux requis par la file QA ; compteur distinct de volées par niveau, rétablissement de la sélection. Aucun intérieur non validé n'entre dans ce changement du moteur.

Fixture de volées : 26/26 (dont plans E00008/E00015/E00003, altitudes au niveau et +0,061 m), en-tête 68/68, tests de file 15/15, parse du banc exit 0. Régression d'accès et compteurs de niveaux sur les trois intérieurs validés, sans écran :

| Adresse | Contrôles | Marche | SHA-256 journal |
|---|---|---|---|
| E00002 | 112/112 | 128,64 m | `82a3dd64c3f1a9c9292aa27776f4f40ba0cf773faf00e8c3600cfcfd2f244f1e` |
| E00003 | 108/108 | 122,95 m | `f603e0f45a658137bc16458619ffb4115d81d48dc60ddb04364bb86e53387431` |
| E00004 | 148/148 | 182,50 m | `cb4013f69b8a0bcc015aac934fed6c5f27825c11fe3850dd6938a5aa78638bc4` |

Les nouvelles images de tous les niveaux doivent encore être revues pendant la prochaine QA graphique. Le banc de recette et les contrôles du moteur ne constituent pas une approbation automatique. Le [diagnostic des poses de série](../../outils/plateau/AUDIT_INTERIEURS_POSES.md) est complémentaire : 8/8 fixtures et reproduction des 2 285 traversées structure et 114 entre poses du témoin E00026 avant correction, zéro après dans le périmètre audité. Les joints et contacts voulus sont documentés et aucun zéro ne constitue une preuve globale. Le GLB de production n'est pas modifié par ce précontrôle.

## Fournil des trois braises E00007 — contrôle final du 31 décembre 2026

Godot 4.8 Vulkan Forward+ GTX 1070, Équilibré 1440 × 810 en bureau isolé, intégration `0db2635a`. [Fiche de fabrication](../atelier/001/e00007.md) ; GLB exact `30ea1cbbf00a775695b1ac641ddf354dc94de60a3a07349e55042cb8bf85b99e`. Entrée et sortie E, parcours complet sur trois niveaux, carte et retour de la rue. File QA 571 contrôles techniques, 44 vues, provenance vérifiée ; revue artistique indépendante de la mesure. Les trois cartes par niveau ont été capturées en jour et soir, volées respectivement 1/2/1, stations distinctes.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| Géométrie sans écran | 57/57 | `ca9a434f5b4e82a6a3a3b5045361fb62cafa06888e9ca47adb4fc2395b87c591` |
| Accès et marche clavier sans écran | 154/154, 235,83 m | `c9b70b515a20cfa6056bef2606ee49caae68c27e6c189d9d32cf58b413e0cbb5` |
| Rendu jour | 180/180, 235,83 m, 22 vues | `dc02b70286750961cb34e3fe97d7b0b223e086bf0cb7a86f58d349f19119a21e` |
| Rendu soir | 180/180, 235,83 m, 22 vues | `087221815fa518ff9aac3f1be16f45460e3ee33c53c55dc3716b474d597536f4` |
| Régression accès teinturerie E00004 | 148/148, 182,50 m | `89ec9ea6c2070042958c0f2801c6279f5495dcdad87145c358d30e9662e96343` |

Les essais antérieurs restent consignés dans la fiche : 364 croisements rayonnage/volée au premier préflight, puis 6 058 traversées série/structure et 588 interposes dans le diagnostic transformé, tous ramenés à zéro dans les périmètres retenus. Les 27 paires statiques finales ne montrent pas de traversée inexpliquée (740 + 409 contacts pieds/sol dans les faibles épaisseurs de socle, intentionnels). La première revue jour/soir avait refusé le décor du haut trop vide, les braises régulières comme des LED et le plan non filtré. La retouche enrichit le logis et l'escalier, redessine les braises/bois asymétriques, puis la carte par niveau corrigée est vérifiée dans les images. Les présentoirs et l'auge sont lisibles, lit, coffres, étagères garnies et linge donnent une identité au logis, parcours dégagé. Tenture partiellement cachée derrière une étagère sans traversée grossière constatée ; liquide et feu décoratifs stylisés, vitrages opaques et façade héritée. Qualité comparable aux témoins historiques selon la revue indépendante ; aucune validation du joueur, de l'Ultra ou de la VR.

Audit `ok=true`, `issues=[]`, six lots primaires distincts. Les 6 paires inter-maisons E00002/E00003/E00004/E00007 sont disjointes selon les signatures normalisées (recouvrement 0), sans preuve d’absence de similitude visuelle. Manifeste `4e2afdc431046b66067f2ad6416bbb20188b0baa09b5fc930f7cd1b8fbf4bdf3`, revue `4c066213cf92049320df317a5a3387bb9c1effb7cb67826f8f93812aaddcec19`, audit `c4e8fd2807d8ebd947ce30969a72f6abff645f7c4324814a162477163dcbe886`, rapport file `bdf5093433b4f418a02fdc8ea2b97595fb7a914ab338d67c618f5bda83a9dee6`. Preuves locales non publiées. Aucun seuil d'esthétique automatique ni preuve exhaustive d'intersections.

## Maison des cartes célestes E00008 — contrôle final du 31 décembre 2026

Godot 4.8 Vulkan Forward+ GTX 1070, Équilibré 1440 × 810 en bureau isolé, intégration `2848263e`. [Fiche de fabrication](../atelier/interieurs-001-e00008.md) ; GLB exact `d2e3e5da0afc90898a5c888475a3b6fc0bd4aeef3deba094f5f6340b0b0276a3`. Entrée et sortie E, parcours sur trois niveaux, carte et retour de la rue. File QA 671 contrôles, 46 vues réelles, provenance vérifiée, revue artistique indépendante. Les cartes 0/1/2 montrent respectivement 1/2/1 volées et marqueurs distincts aux trois niveaux (0, 3,770, 7,035 m).

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| Géométrie sans écran | 59/59 | `696c0fa41e7e7bbb92af623c01a8c9b91edfe079af6278d4073234ff9a9e10fb` |
| Accès et marche clavier sans écran | 186/186, 334,78 m | `239095f9754d0637924d90fb4965b33b9b6726fb17f2b1e4d52873db5043e720` |
| Rendu jour | 213/213, 334,78 m, 23 vues | `a354a383d37ae0b444c8296b7d00c3a357b3d94b5a187911b59c6fe2aa5297b1` |
| Rendu soir | 213/213, 334,78 m, 23 vues | `7e3f0538d71712f9bf90d2ae2e654476445e98d26df74a53ba4109a90d9835c8` |
| Régression accès fournil E00007 | 154/154, 235,83 m | `59db7031a584bd2bf7125e0c2823a1e8c58fe0341ac941ff6b8bef58cb8a9d47` |

Première revue refusée pour les murs et galerie trop nus, livre pointillé et plan des volées non filtré. La revue géométrique transformée a également relevé 9 536 croisements de rouleaux, atlas et cartes ; après recomposition et enrichissement (cartes et consoles, galerie, chevet, assiettes), les 1 311 paires ciblées ont zéro traversée stricte. La deuxième revue est favorable à l'art et aux cartes, mais révèle 56 traversées du galon du tapis haut avec un pied du garde-corps. Réduction de 4 à 3,60 m et recentrage du tapis ; comparaison des buffers confirme que seul le lot TapisMeridiens change parmi 39 maillages, plan identique. Rejeu des 51 paires ciblées (dédupliquées) : zéro traversée ; audit des 1 311 paires de poses reste à zéro dans le périmètre. Troisième revue complète 23/23 jour et 23/23 soir, tapis dégagé et aucun gros défaut nouveau. Identité de cartographe lisible et qualité comparable aux témoins ; quelques motifs de cartes se répètent et des parois de circulation restent volontairement sobres. Aucune prétention canonique ni évaluation du joueur, de l'Ultra ou de la VR.

Audit `ok=true`, `issues=[]`, 12 lots primaires distincts. Avec E00002/E00003/E00004/E00007 : 43 signatures primaires et 10 paires disjointes, Jaccard maximal 0 selon la méthode normalisée (pas une preuve d'absence de détails communs). Manifeste `32a544b266345bf2de68b6f5a0bbfc563036486a9186ac1f29531d0d7c84e3d8`, revue `9980ec3235d0e55de8fcbdfdfc025e3491eeae95f35cd61725e5329adab1c437`, audit `551db408b8029ef87a6722044d9698dddf957d4bc3dca382fe92ce56c50dab87`, audit inter-maisons `3a42bdb03eddb1ba9d08accd9333a930620961d7388cb354f901f85f1542e24a`, rapport file `9c5eaa94307f2caa5e9f87130ad2e6c1eebfb0c2ebb83cca19faeb31f06a5837`. Preuves locales non publiées.

## Maison de la branche d'olivier E00001 — contrôle final du 31 décembre 2026

Godot 4.8 Vulkan Forward+ GTX 1070, équilibré 1440 × 810 en bureau isolé, intégration `e26ab35f`. [Fiche de fabrication](../atelier/interieurs-001-e00001.md). GLB exact `ca61e43c606843bf2b93efd5b8d5d75eef79338b0e4c830c71e6265105cbe717`, plan canonique `b696dabfc19ab6ba62ab753b07a1dc897738a0ac6eb45ac1aff284511647f10b`. File QA 501 contrôles, 38 vues, provenance vérifiée ; deux niveaux, 1/1 volées sur les cartes, 157,74 m de marche par visite et retour à la rue par E.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 47/47, 0 vues | `7014ea456c62ab61c0bd62615fc78fa652f97a5fc716200c5085a8feb92fb24a` |
| marche | 136/136, 0 vues | `be2fec6ee5a6b742bb966b5a1c8ce5c8f9e03a9c6fb916945d63fdc228a5cfc3` |
| jour | 159/159, 19 vues | `917fac9160b1fa4daef395e674bed8beed13f7e8d2ea86e3ae96f6e8e98b225f` |
| soir | 159/159, 19 vues | `80a3df6c68f410a327a99a231be9d4f468f258f16e099f9e6799585333f5399f` |
| Régression E00008 | 186/186, 334,78 m | `e66687811b3a8b20e474fb6d330d7663342844ac252b541391184ca38d9d8250` |

Le premier parcours échouait à une station ; correction puis parcours intégral. Revue artistique initiale défavorable : vestibule, couture, chambres et foyer trop dépouillés. Ajout de cadres, patères, détails familiaux, tissus, outils de couture, chevets et feu asymétrique ; nouvelle correction des croisements ciblés. Zéro traversée non coplanaire sur les 35 paires ciblées à la revue finale, sans prétention de preuve globale. Revue indépendante des 38 vues favorable ; les deux cartes et les retouches sont lisibles. Identité familiale propre, feu décoratif stylisé. Aucun verdict joueur, Ultra, VR ni attribution canonique.

Manifeste `c5ca59cfcdbb4d3e96d72c7d37744a2c345118e7dc33fccd43c5c9f166f69c42`, revue `86724433c829c6e9e9e7c6e41d9a0324d559acaaa9af0ae96067fee151a2c5a4`, audit `901d3275c7a3b088a2a7446cd2c268673c86dd43aa9fb0fc6aa3f45608f1d548`, rapport file `3710f40293a017fe1610a64a530c7b273e7a5bee9ea6b0e348da822e27707ea4`. Six maisons, 56 signatures de mobilier primaire, 15 paires disjointes (Jaccard 0), audit `19d43115e42214c13d6198ae27ff6f8f96b0b68d175a8d68aba888780bca4830`. Les signatures ne démontrent pas l'absence de tout petit détail commun. Preuves locales non publiées.

## Lot de recette 001 n° 1 — 31 décembre 2026, tentative non validée

Six maisons assemblées sur la seule branche de QA locale `f3874d44`, import commun (descendant de `ed88a606`, six remaps Godot uniquement). Provenance vérifiée du rapport `ef23ac71eb06a28d2e6231dfaea2ab4f87581e01834661a99a6f3026c00e1ba6` ; 4 candidates ont passé les quatre phases (2 443 contrôles sans écart, 178 vues) mais aucune n'a reçu de verdict artistique favorable, 2 autres arrêtées après échec technique. Aucun ajout au registre des maisons validées. Les contrôles et les retouches restent associés à leurs branches individuelles, non à un statut de livraison.

| Adresse | Mesure technique | Verdict / raison de reprise |
|---|---|---|
| E00010 | 540/540, 46 vues, 169,36 m | Art refusé : cadrage du lit obstrué, flanc escalier et logement nus, instruments vus de dos. |
| E00011 | 509/509, 38 vues, 200,92 m | Art refusé : identité forge forte mais logis et escalier insuffisamment habités. |
| E00015 | 632/632, 44 vues, 233,40 m | Art refusé : usages du logis et réserve pauvres, objets répétitifs, flanc escalier. |
| E00018 | 762/762, 50 vues, 369,15 m | Art refusé : chambres peu différenciées, coin lecture et réserves répétitifs, foyer et flanc escalier. |
| E00023 | 49/49 géométrie, marche 126/127, 118,84 m parcourus | Point de route `[0.75, -6.96, 4.190846782]` non atteint ; jour/soir non lancés. |
| E00024 | 66/68 géométrie | Repère Seconde presse et cadrage presse2 : volumes occupés ; marche et images non lancées. |

Le lot est une qualification de l'outillage et des causes d'échec seulement. Les quatre revues indépendantes ont examiné les images jour/soir et les cartes. Les nouveaux octets des retouches exigent de nouveaux contrôles et une nouvelle revue ; pas de réutilisation de leur précédent verdict comme approbation. Preuves locales non publiées.

## Lot de recette 001 n° 2 — 31 décembre 2026

Six maisons assemblées sur la branche locale de QA `2054fa69a3712bbdd7d30772d979f0c3337cb551` (staging `24c1ee45`, six remaps attestés à l'import). Rapport complet, provenance vérifiée : SHA-256 `6b05af23c3ff1e64cf430e578095fad9f2636d459103b0c19d2ba4a6b3ac2592`. 2 829 contrôles exécutés (deux écarts marche), 196 vues réelles. Une revue indépendante favorable n'est pas encore une fusion : chaque maison favorable est réintégrée et testée séparément.

| Adresse | Mesure technique | Revue / action |
|---|---|---|
| E00010 retouché | 540/540, 46 vues, 169,36 m | Art favorable : usage métier et habitation corrigés. |
| E00011 retouché | 614/614, 46 vues, 232,46 m | Art favorable : forge et logis enrichis. |
| E00024 repère corrigé | 582/582, 50 vues, 212,02 m | Art refusé : réception/logis/affinage à densifier ; reprise livrée sur sa branche, nouvelle QA requise. |
| E00015 retouché | 743/743, 54 vues, 242,65 m | Art favorable : trames, séchage, réserve et logement différenciés. |
| E00013 | 58/58 géométrie, marche 93/94, 27,97 m | Point `[-1.58,-7.65]` non atteint ; jour/soir non lancés. |
| E00014 | 66/66 géométrie, marche 131/132, 151,72 m | Point `[5.92,-9.6,6.771660299]` non atteint ; jour/soir non lancés. |

Instantanés partiels par maison favorable (quatre phases intégrales, provenance revérifiée, aucune extrapolation au lot) : E00010 `968359e26e39f904074a8e88939337cda23a6e4ed7d34f1213200c209e5041b0`, E00011 `7468bfe0c84362e777f4292b64d4cb91e8bf773ca26372026c50229d7c274ae0`, E00015 `52b1bff37c76a467c3d2baaaf7c4221c31c700d68ec6b8931d3163d991c72c5f`. Preuves locales non publiées. Les rejets restent hors du registre de validation ; les versions retouchées sont de nouvelles candidates.

## Atelier des Éclisses E00010 — contrôle final du 31 décembre 2026

Godot 4.8 Vulkan Forward+ GTX 1070, équilibré 1440 × 810 en bureau isolé, intégration isolée `d32411d0226e1eda99820bb72534a5ec928468e1`. [Fiche](../atelier/001/e00010.md) ; GLB `1ef41aabfe20b38930e3f69721bd6a7478b030eaecdddbd25ef259f1d7c977a0`, plan canonique `b0d1315ff49a892383cba8820c6d9152b67816710c434a73438974919cc44d95`. Le lot précédent est favorable à l'art après retouches ; cette recette a refait les quatre phases sur la seule maison, 540/540, 46 nouvelles vues, 169,36 m, trois cartes avec 1/2/1 volées et retour à la rue par E.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 60/60, 0 vues | `0fe63dc903553297c3da7e557e5ce3e737aaf422c8ee16bfc0022685b7fda40c` |
| marche | 142/142, 0 vues | `ce667ce73d8b0427b6316ef63143eac60f6bc29f1b9ea5bb0437d2fc64418df0` |
| jour | 169/169, 23 vues | `38f067f5f38fec2bf88848d4663c44122134ac15a151c34f8e486a9e34a7fa02` |
| soir | 169/169, 23 vues | `c65beb65c19bfe4d8fff35569d8b824e74882b7bd44ddef184b7bd1d769014c3` |
| Régression E00008 | 186/186, 334,78 m | `e4beb2d390b96109252127735b6f2bcc19f2be86e19bb7502f83af2a2aad788b` |

Refus initial du flanc d'escalier nu, logement peu habité, vues lit obstruée et instruments de dos. Les retouches ajoutent plans/éclisses, chevet, lavabo, linge et tapis, orientent instruments et lit ; métier luthier non canonique, aucun fichier musical ni gameplay instrumental. Les 3 728 intersections anciennes d'adossement du mobilier au lambris restent documentées, zéro autre sur les 30 paires statiques ciblées, sans prétention d'exhaustivité. Revue indépendante des 46 nouvelles vues favorable, voir empreinte de revue ci-dessous. Aucune validation joueur, Ultra ou VR. 11 signatures primaires distinctes sélectionnées, comparaison inter-maisons sans intersection selon la méthode, pas une preuve d'absence de détails communs.

Différence lot → isolé : arbre Git, moteur, profil, adresse, GLB, cache importé et voisins identiques ; remap brut LF/CRLF différent mais blob Git canonique identique. Le registre global diffère parce que seuls les lieux déjà intégrés et E00010 subsistent. Par prudence, aucun rendu antérieur n'a été compté comme nouveau : géométrie, marche, jour et soir entièrement rejoués, régression E00008 réussie. Comparaison lot/isolé `2b9c0649740855316aa9c2d14cdd1395dd54e987288fdc2199568020fe627f8c`, instantané lot `968359e26e39f904074a8e88939337cda23a6e4ed7d34f1213200c209e5041b0`, rapport isolé `91fc7976aa9b4986b70bc0165d23f3d0c030b6ee244b0da3f7d736026092433a`, plan QA isolé `655e2e0b93b93f68120bfb01700df108b5b484a427f496fb75306d5fc608bd40`, revue indépendante isolée `f45a8f1551bfc2acce1904d5f72ad9357eb36910d483c805617569442c5fb0b4`, revue batch `d0fc9462422aaf5ae1cc9411b5eeac9eefb3d9a367cc4e6f717e22fd2236cadd`. Preuves locales non publiées.

## Forge du foyer rouge E00011 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, GTX 1070 en bureau isolé ; intégration `da2e370ddd179e133c107dfc93812ef91fac4450`. [Fiche](../atelier/001/e00011.md). GLB `329ca7616d396c7987dd1f004d6d8fe0c653dd4f922092f6889095f40f1acfc9`, plan canonique `6e52d386740c6e74bbc725c10e26c316e99ee44d22a6c065248cfd3bc9c29d2b`. Recette isolée : 614/614 contrôles, 46 nouvelles vues, 232.46 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 56/56, 0 vues | `851e2c4aadc5b75bbabf9263214f326a8a98032d6cde60c6d3429514af125697` |
| marche | 168/168, 0 vues | `40886cda731a7c90a22e5c5f2b3e0b9748df95bbfc633e0d9b59c73f6d1c516f` |
| jour | 195/195, 23 vues | `ca6d41bc49de315be776febb7dd13cb70fddbb0873d227cf782294cf75aab2ce` |
| soir | 195/195, 23 vues | `e8230baa3c5bfc20d312723e6f3aac8bae5e7f5edfb173af2d2cc1b464c12e92` |
| Régression E00010 | 142/142 | `fe12c8075863c24f8120b098d74153a30e2e5d07b293dde9053443584d3f4d87` |

Forge du foyer rouge, création non canonique de forge domestique/quincaillerie et logement d'un couple. Le premier lot avait refusé le décor du flanc d'escalier et un logis trop dépouillé. La retouche conserve forge, braises, enclume, soufflet et étagère d'ustensiles ; ajoute panneau de ferrures, table de repas équipée, tapis, buffet vaisselle/linge et chevet, et clarifie le cadrage de l'alcôve. Liaison soufflet/foyer purement scénographique, aucun mécanisme de fabrication ou arme fonctionnelle. Les vues linge et vaisselle montrent le même buffet sous deux angles, pas deux meubles distincts. Contrôle géométrique préliminaire ciblé 16 paires sans traversée ; 12 formes primaires distinctes sélectionnées, comparaison inter-maisons sans recouvrement, non une preuve d'exhaustivité. Le lot02 avait eu 614/614, 46 vues, 232,46 m, revue indépendante favorable. En intégration isolée, le registre de validation contient désormais E00010, l'adresse proche E00015 n'est pas encore intégrée, le fichier remap diffère dans ses octets bruts (Git canonique identique), et les menus du catalogue diffèrent par construction. Moteur/profil inchangés ; tous les contrôles et les deux ambiances sont refaits sur la version isolée avant publication.

Comparaison lot/isolé `132dac1b83b4de710e688bf828899838a0addfa15e78cf959b0b679d937041f3` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `ce69f0aa0e34f8f56b5f3469d0fd49481d3fd3fcbbfdb39237214fa985d7ab25`, plan QA `ea033e066b8ed5630c5aec5499da64eb06e259b710fca9b98ae4431a42e05d1d`, revue indépendante `3168b4925d5f3ae8222daad07bf0823d02f671f889d66370c1da4b5f10cefae0`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Vannerie des saules E00015 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, GTX 1070 en bureau isolé ; intégration `cf7d8d407c992d91849e27e3acf19a3003383ada`. [Fiche](../atelier/001/e00015.md). GLB `c3932ac8604707ad2aece4d35189cb0acdbcb6d4a78385c160aad3316ac1c860`, plan canonique `fe0342e9680318de3d53c5d53fc274ae2432bd5b7fe056135eb7259911df9400`. Recette isolée : 743/743 contrôles, 54 nouvelles vues, 242.65 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 69/69, 0 vues | `8219c91ee85eaff91a31367984a3b7bccb7fdb492a4de5ddcb5545596f00838c` |
| marche | 204/204, 0 vues | `d528d50b3105be02b78a944eb0deecce3ebe0d60e5d1208faa53067af6bcbedd` |
| jour | 235/235, 27 vues | `6dadad4367173ba25c9c8bb9673a808f97b6ed3dbe372a4f37074c2b27c7a0d9` |
| soir | 235/235, 27 vues | `37c0d96fd3bc2f9c41019f96c77a698a7192a4b6a39ac02afd760f959c7b445b` |
| Régression E00011 | 168/168 | `826852b163fc67e4b95727d986fc5562907fb33e550cf27da0018454f16e875a` |

Vannerie des saules, atelier-boutique de vannier et apprenti, voyageurs et marchands comme clientèle imaginée (non canonique). La première revue avait refusé le flanc nu, le lit/coffre isolés et la répétition des brins séchés. Les retouches ajoutent panneau de trames, bac de trempage décoratif, accueil avec tasse et panier, réserve de rouleaux et paniers, chevet, courbes de séchage suspendues différenciées. Les paniers, entrelacs et formes du métier sont conservés. Une table est réemployée comme chevet dans la même maison ; ne pas compter deux formes uniques. Douze signatures primaires distinctes sélectionnées, comparaison inter-maisons sans recouvrement selon la méthode, aucune preuve d'absence totale de petits détails communs. Quarante-huit paires statiques et quinze poses contrôlées sans traversée ciblée après retouches ; géométrie des nattes recontrôlée par revue. Lot02 : 743/743,54 vues,242,65 m, avis indépendant favorable. Nouvelle intégration individuelle sur main récente, avec contrôle de la carte, accès/retour E et des deux ambiances. Aucun gameplay de tressage ou commerce déclaré implémenté.

Comparaison lot/isolé `5be751c83ffa1702e86cf1c4864f5266515a2c812a8992449f5579c171579246` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `32cf4c6e94895298dee3b60ac879d7dd29697dd34ec855fd47f98c0c12b3338e`, plan QA `bcfc22c55143f74e8579cca8bce6cc34c838e85207f56ba09d6783076ad8b61e`, revue indépendante `0cab88cdcbb5000d41d8eb7d49b287cab9c42f49be62c516493436deba631061`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logette des cadres clairs L0000 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `f61485ac4b01343c7ba391357001beb930819470`. [Fiche](../atelier/interieurs-001-l0000.md). GLB `f1c252486169db1e342a4b15ca66d5438e9cc425cb6aa234aa868e0c6b0fa7a8`, plan canonique `cec78931aacf781aff5b822f992854c9e89d90d3d2f7dbf47281865683540ad3`. Recette isolée : 602/602 contrôles, 42 nouvelles vues, 161.28 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 54/54, 0 vues | `4910e223fffd0d09751a41a926246a38e08a54c56c6f7049a3a1fb37e536b636` |
| marche | 166/166, 0 vues | `f70ab5bd9aec3b8aa5585c87dfc4e78060c08add8b98a1ce4ea571a8790bb7a4` |
| jour | 191/191, 21 vues | `8099cc46b84c50ef0f81c6cfa7ba76bc8dc950611084826dfd909191255e5b5e` |
| soir | 191/191, 21 vues | `351aa5465701d845c02106557521440146b6dd5d430545de613f1c0211dda332` |
| Régression E00015 | 204/204 | `5ca8bbc3665e8ea65c4ea61b7a01a433382ae7055e2e4219cdf6d6f63a7bd86b` |

Logette des cadres clairs, premier intérieur réellement rattaché à une adresse L0 : l'étiquette de porte Logette d'atelier, L0000 et l'identifiant 300000 préservent les zéros; aucune modification de l'extérieur. Atelier de cadres et logement modeste de couple d'artisans imaginés, non canoniques. Bois blond, bleu-gris et vert froid; atelier avec trois formes de cadres, moulures, outils et miroirs stylisés sans réflexion dynamique, coin repas poêle/bouilloire, chambre avec lit matelassé, banquette, coffre et console haute. Seuil décentré, niveaux 0/+3,90m et 1/1 volée, carte E séparée, retour à la porte réelle. Douze maillages primaires distincts sans recouvrement sur échantillon de treize maisons, pas d'unicité exhaustive prouvée. Prévol producteur 69 paires interlots strictes et 913 positions/12 repères statiques sans traversée ciblée ; lot03 602/602,42 vues,161,28m, revue indépendante favorable. Nouvel essai isolé sur main récente requis. Aucun gameplay de fabrication/commerce ou réflexion simulée implémenté.

Comparaison lot/isolé `dbafa587425cdeee89e22b5c3027a649e6d71f197339ad24561e14181c77af0e` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `ef97ddf94212d7bf128dc8fc1f3ee6d84270589842ff034010e42d1f95355db2`, plan QA `fe855bd85919c36a8e9d1380861f1fb457205ee7063ec20d0d40cf6acf281356`, revue indépendante `b01c0fc66ecd7531c283b7967bb94ddce74ee53699648c4e4412ce541840982f`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des veines de pierre E00018 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `f970f13a798f7a2988f96192022cc3162581a42f`. [Fiche](../atelier/interieurs-001-e00018.md). GLB `c6874ec0cec8593810716d3d8bc9fc1ff1e07b35929d939ab49f4d9dfc3b9ef2`, plan canonique `a6cbe3c644c6616b737c1b9e8f39424d23049673ad9ac486da999ea68f4f4ea3`. Recette isolée : 795/795 contrôles, 56 nouvelles vues, 369.15 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 77/77, 0 vues | `3183857bfed97b9afeaac2b642fd9451fa9b61c68d3e1f0449efc03002dcaa9c` |
| marche | 218/218, 0 vues | `3ae55b46f5bf20b6e0fcca5c0f3716f182a5ed35f1b7bccf961af24d54758aca` |
| jour | 250/250, 28 vues | `fd3602161f188805824d6d949689c7d897249c2543af103739f088131592518a` |
| soir | 250/250, 28 vues | `32037374d0852265ff0fe578b460bcd7cb893cae64127192dd92f8d9d8599f55` |
| Régression L0000 | 166/166 | `b06959d7b491234f4c61fb8891d243ab1b86c561b22703a43965cc742e1c8bd6` |

Maison des veines de pierre, habitation privée de collectionneur de minéraux, famille et visiteur, invention non canonique. Échantillons de strates sur flanc d'escalier, cartes fictives de gisements, table d'étude octogonale, vitrines rocheuses à anneaux, foyer ardoise et lanternes; chambres différenciées (baldaquin, lit double, banquette de voyage), chevets et coins lecture, réserve de bacs/tiroirs et archives. Palette pierre bleutée, miel, terre d'ombre et laiton; trois niveaux 1/2/1. Les retouches corrigent le flanc nu, répétition des lits et réserve, foyer isolé. Les 15 croisements localisés au flanc de la volée (fixations bois, contact volontaire 34 mm) ont été contrôlés au rendu, aucune autre traversée ciblée après prévol sur 122 paires interlots/86 lots. Deux écritoires proches de forme ne constituent pas deux formes uniques. Lot03 795/795, 56 vues, 369,15 m et avis artistique indépendant favorable. Nouvelle intégration individuelle sur main récente avec reprise graphique obligatoire. Aucun gameplay de minéralogie ou commerce implémenté.

Comparaison lot/isolé `93273c041e5d572179aca67b54974ad69e0d1faad8cc0f7454c330be47c98145` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `c71f5dbe349bea731d97d85a5406aba078b29cdc35c61f841c16b1bb11ddcb2d`, plan QA `66a244f2f00afaccf4e005fb80af8da8aeb9106a8740aec1a53d01e20d1d719c`, revue indépendante `e47153dda4a9e407f6c1ec3707ac2656c4e1e883e6d91e07e62cac0c7cff6716`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Fromagerie du ciel frais E00024 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `8a4c13250574fe487b19af633b3f96753ba0a352`. [Fiche](../atelier/001/e00024.md). GLB `9b588b901cc2554c320362fa8832f1f315ab2ac593be073be7f004f95efd0abc`, plan canonique `c95a673a15729b8013287c108c56f19dd6545024a787f2d721c5fba9a33d7324`. Recette isolée : 582/582 contrôles, 50 nouvelles vues, 212.02 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 68/68, 0 vues | `0d6fbb82217332f4daa91fa0fb11ecfe1ee54f06e94693d86a22f1d315e3b6dd` |
| marche | 152/152, 0 vues | `a75e25c0c60cb6b3a23b4df40c79de73437842b05733bc449349a18eda1abb78` |
| jour | 181/181, 25 vues | `d4f8384ce98f0e9738c0ebdbdd075fa5d59891dd108b70d064e0ea3723a16c89` |
| soir | 181/181, 25 vues | `6b8805894b611796b3cc2630097edd73a5b16b7a17e87570a07bee6c4f352dab` |
| Régression E00018 | 218/218 | `d821dafeb59d61cfa0bafcfcce9f93a3409551a2845cdb8bdd1f085710c91190` |

Fromagerie de quartier, atelier-boutique d'affinage et logement de famille imaginés, non canoniques. Étal de meules et paniers distincts, presses, cuves, étagères d'affinage, réserves et deux lits, chevet, table/repas, coffres domestiques; pierre et bois miel, teintes bleu-gris. Chalet urbain de trois niveaux (cartes et volées 1/2/1), seuil réel E. Première revue rejetait arrivée masquant la boutique et logis/réserves peu habités; retouches d'objets puis cadrage de l'entrée réelle sans changement de GLB/Blend, des positions des pièces et du parcours. Orientation accueil −1,47, regard −0,11, regard vers étal droit. Le diagnostic géométrique fait passer la part du flanc Degres de 43,59% à 2,93%, sans prétendre mesurer l'esthétique; revue réelle jour/soir confirme la boutique lisible. Treize formes distinctes sur quatorze primaires (deux caisses d'affinage identiques dans cette maison), comparaison partielle avec autres maisons sans overlap. Lot04 : 582/582, 50 vues, 212,02m et avis indépendant favorable. Nouvelle intégration isolée et revue requises. Affinage, commerce et cuisine sont décoratifs, aucune mécanique prévue n'est revendiquée.

Comparaison lot/isolé `e7f7367fb7b038924ef7fcea829ea76ca05ed7b37eddc58055b9e0a92786588c` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `244cfca29666304a11cf0fdfe83c78ec5db0635fde470147ad54d198cc10104b`, plan QA `867ed8cb6bf7ee0f2e5f26ae783dc917506ea823ddc0b725cd43368701afc688`, revue indépendante `623271dbe303b2df66a6c2bcfafe70354d98aa97e26c55997f17643bc46e9cd3`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Savonnerie des vergers R1217 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `e505adf4a8a5d009cdf85e34690527e6bd801565`. [Fiche](../atelier/001/r1217.md). GLB `f667116461a2bed0c0c6cfec7704687b4216f6cdd0ff7d78d9fe94fcbf636b07`, plan canonique `3c8dbdf5230d64c926ac9fb9143d6c2bf22c51ca7fb1365f831057aec37226c0`. Recette isolée : 589/589 contrôles, 44 nouvelles vues, 175.28 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 51/51, 0 vues | `7895ca5b404ad621b1448dc99820b4e1a5d287dcd11e6b94e4495fe040b005a0` |
| marche | 162/162, 0 vues | `e182f10f245094d01fac2ce1d5c9ca547f248090ba919288e3d0bf8983e83be5` |
| jour | 188/188, 22 vues | `21f6fe67400012962420177e02620c95420cd6fc4a7d2750f106e05b62ab8fd8` |
| soir | 188/188, 22 vues | `2535ddecbf6329b9151872f5ede222c2c9158075b1893de4815c66c7cb081595` |
| Régression E00024 | 152/152 | `8c27646c3016c5dd7c6dc48e38c08cc87e2ab74f9b2ac5c3ca8b4dd5995f868a` |

Savonnerie du verger et logis d'un couple d'artisans, invention non canonique, première adresse native de type R du programme. Trois formes de savons estampés, rayés, ronds, panier cadeau et paquets ficelés, établi/claies, bassin et motif végétal. Palette olive, vert sauge, lin/terre cuite. Retouche après réserve artistique : rayon cadeau droit désormais distinct du rayon savon gauche, linge et console d'appoint avec lampe/carnet, deux tabourets et tasses au repas commun. Vues paniers/savons distinctes, logis élargi et vues console/repas ajoutées. Façade, porte, approche L0424 (obstacle extérieur réel, pas supprimé), recul/portée, hauteur, plan des pièces, volée et itinéraire préservés. Recul visuel libre mesuré 1,634 m, façade cadrée de près conformément à la contrainte. Treize formes primaires distinctes sans recouvrement exact sur sélection comparée de 21 autres maisons candidates/livrées, non exhaustif. Prévol ancien rayon partiel remplacé par diagnostic capsule .31 : repères fixes au-dessus du seuil, Palier .3205 m, marge; parcours réel du moteur reste la référence. Lot05 589/589,44 vues, 175,28m à pied et nouvelle revue indépendante à lier. Aucun gameplay de savonnerie, commerce ou procédé chimique implémenté.

Comparaison lot/isolé `dea15f860c609f71758176e20bf11007c67cf5f693b0e4672a7932d42d5f68ff` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `7bdf5e02b184ddcff0f33e2ab823b0e43ba1354fc39d060a0c79a75d79f97316`, plan QA `498292555fdb895f98d250b54d8cb342f2600dafe0d842dd61cda589a7aaf156`, revue indépendante `2ece4fc631027443b0aa3a31c1cc4821f3960b1ce5e6a926676736f2b2f20afd`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Ébénisterie des arches E00023 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `9a9c674eb6f4a1a0b133aac9052254293ecb3b53`. [Fiche](../atelier/001/e00023.md). GLB `0d5aa9238aa1471a3a7ea5f662f34952a69f13a7f1f93642c9193ad565b6ff98`, plan canonique `c375c6c5be3c12c41166754c8d5d7fa1ebd5b2354a7a3b8a9272206cbcbee75a`. Recette isolée : 636/636 contrôles, 50 nouvelles vues, 192.68 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 62/62, 0 vues | `12009b0830769b217ee45f3cabec58f85240af97428179d169bb4e0dafa8ddb8` |
| marche | 172/172, 0 vues | `006c0a99ce4e930bd0cd086e9cfbe6b70ef878c282d9e980c95f3e1712469cde` |
| jour | 201/201, 25 vues | `6a5ef91acc0d9e69894abafa3a7ed0b2350684894549ebd9f7d8bf3a1e63b77e` |
| soir | 201/201, 25 vues | `41f364ac4d91f780085dcdfbe9f1a2d008c71778dbba0284ce417c367ffb43bf` |
| Régression R1217 | 162/162 | `0a28a627441f0d449f15f785a4b3211e37910ff740585c38bb31ebdbd13dcc4b` |

Ébénisterie des arches, atelier de vente et logement d'artisan imaginés, non canoniques. Mobilier brun chaud, vert et marqueterie : établi d'assemblage à serre-joints, armoire arquée sculptée, méridienne, table étoilée, finition avec râpes décoratives et chutes, casier à six tiroirs et arcs/placages, pupitre commandes, logement chevet lampe/carnet, coffre de linge, coin pause. Réserve haute et stockage bois brut du rez différenciés; motifs de marqueterie récurrents intentionnels, pas de fausse revendication de formes toutes uniques. La première revue rejetait logis dépouillé, réserve clonée et finition pauvre, retouchés sans changer façade ni route. Lot04 refus natif unique Pause (distance .288 au collider contre rayon .31); correction plan-only du poste et caméra x .13 vers .55, marge rectangulaire .5411m. Nouveau lot05 636/636,50 vues,192,68m, deux plans1/1, E correct, revue indépendante favorable. Capsule diagnostique exacte signale waypoint haut .1525m du poteau triangle 1411, pas une station; le vrai chemin natif contourne et passe 172/172, preuve de divergence statique/natif, non prétexte à supprimer garde. 16 primaires sélectionnés distincts, aucun recouvrement exact sur les 21 autres maisons du panel, comparaison partielle. Rejeu individuel obligatoire; aucune mécanique de marqueterie ou commerce implémentée.

Comparaison lot/isolé `14d5e985277295ec7049adfe3160745631a330f59542348aeace435bbd8302b4` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `7fb8dabebac39e52e1a53be68ecabff39f5ef51d3f880ccb9a846f78700c5efb`, plan QA `52c42fa4e0c0690833f3d1aa811d3dc7c693c5e6e6d17a5d1d1617a88a073e3c`, revue indépendante `e9a7b7214242f3e33d894abc19ceb002b0e010b145db96357180d8a0580bc0b7`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logis de l'herbier E00013 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `680ae0dd06dd1a2782c345dc81d2ee0af55a965c`. [Fiche](../atelier/interieurs-001-e00013.md). GLB `c61b39c60c54041e4658a7bd1c4730d62412d3ad731afe3b8b13ed7f6cdfce9f`, plan canonique `1fc408a6ce3cd968e419da37097d3e4c0256c022dfc05058c0f7a2cfb1404ec2`. Recette isolée : 650/650 contrôles, 44 nouvelles vues, 180.26 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 58/58, 0 vues | `79fbd8ea8ee6020747237b328f437d64572170a2b0d5cf48de6b29feea632c92` |
| marche | 180/180, 0 vues | `74c71d78495792a904621ff946483ab39fe837a51cacbffd3706d825b3423a75` |
| jour | 206/206, 22 vues | `27e82239f772ca2fd519abf6ef82a57b0008d0e49f399302e3b4c07f818be1b2` |
| soir | 206/206, 22 vues | `31e400c2e837f92c9ea71db6c9b1d309d79353ce20cf81a47f012cab738e80c6` |
| Régression E00023 | 172/172 | `2bf5e954822ecc9dbe912e0256cf93102ad504cbcc479a69f196c011237dd106` |

Logis de l’herbier, demeure privée d'un herboriste retraité imaginé, non boutique et non canonique. Palette mousse/terre cuite/bois miel, tiroirs d'herbier et bureau racines, bouquets secs, poêle faïencé, fauteuils, serre intérieure, champignons et chambre patchwork. Végétaux fictifs décoratifs. Premier refus moteur à l'approche diagonale du pied de volée: recul réel de la cloison 0,35m, approche orthogonale sans ellipse, façade et portes conservées. Lot04 technique favorable mais arrivée face flanc massif nu sans rôle lisible; reprise plan-only orientation_accueil +1,473038195781 rad et visée entrée cabinet gauche, GLB/Blend, spawn et objets inchangés. Nouvelle arrivée présente herbier encadré, tiroirs et siège; secondaire confirme activité et logis. Le proxy capsule réelle .31 trouve seulement deux transitions pieds .2593, pas de station à risque. Lot05 650/650,44 vues,180,26m et avis indépendant favorable après retouche; 24 signatures primaires distinctes sur 26 (réemploi interne de pots), zéro recouvrement exact sur panel partiel de 21 autres maisons. La sortie affiche libellé générique Maison de la cité,E00013, identifiant correct, amélioration de texte éventuelle non bloquante. Contrôle complet E, plan autonome et nouvelle revue isolée obligatoire. Aucun gameplay de culture, préparation ou potion implémenté.

Comparaison lot/isolé `95c15def422dc21917cdab7fafd717661299e65a4efad719f076e3c32f93a20c` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `c4d217c9140ca48053d9a0f17469c237ade90226cec4e215859a1b43b6c16d73`, plan QA `0e6ad8093bc52d5012020ff46c2b455f6fcfd3a88a19b3f5eeab5f2bc448f40c`, revue indépendante `9cfdc1c5df11f3c16c151f4c82e2c04073b00b59d65fc5fbbaed9c9c08a97b3c`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Lutherie des harmoniques E00025 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `a4a2350f381ca5b8e37b691c46e72d35217ba384`. [Fiche](../atelier/001/e00025.md). GLB `62a4a056553d317806fdbbb256ea399ea16df0960bf42521becbc9161f77caab`, plan canonique `09f6248cf5a74938172344e220612c67365da98a4732a23fcae466951c74846f`. Recette isolée : 618/618 contrôles, 48 nouvelles vues, 179.76 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 58/58, 0 vues | `79fbd8ea8ee6020747237b328f437d64572170a2b0d5cf48de6b29feea632c92` |
| marche | 168/168, 0 vues | `9fd72fa99a35fca6c83d9c5e01484b289560336de9fc27c9c360aee4989187ee` |
| jour | 196/196, 24 vues | `8bf07173a726de9ae7c9c753df2c0e91bb7dc4e6dae54911ac26dc850d19f6cf` |
| soir | 196/196, 24 vues | `ba9e532de5be27bffff956286970c6fc0a4b1b16de68e603f6041149f89838a6` |
| Régression E00013 | 180/180 | `a1f3184a33c122be85c18d31081badfa312f947be99a34be16922ca280fccfe9` |

Lutherie des harmoniques, atelier-boutique d'un luthier résident imaginé, non canonique. Établi, éclisses et rosaces, luths, harpe arquée, tambours et flûtes décoratifs silencieux, pupitre d'essai, stock de cordes, étuis, panneaux de motifs. Palette vin rouge/bleu sombre et percussions distinctes des grandes violes/cithares/harpes E00010, sans simple recoloration. Le rayon haut répétitif a été remplacé par réserve de gabarits/éclisses, rouleaux et tiroirs, logis équipé chevet à lampe/carnet, coffre de linge, table pause deux tasses et tabouret. Correction préventive de deux segments proches de la garde de volée: passage par extrémité escalier; prévol initial .218 partiel, audit capsule nominal .31 station Palier .3273 dans marge .34, la marche native établit la réussite. 21 signatures primaires sélectionnées distinctes, aucun recouvrement exact sur 21 autres maisons déjà sélectionnées, comparaison partielle. Lot05 618/618,48 vues,179,76m, 1/1 cartes, rôle et logis lisibles en revue indépendante. Nouvelle intégration individuelle, entrée/sortie E, régression et vraie revue jour/soir obligatoires. Aucun jeu musical, piste sonore ou commerce implémenté.

Comparaison lot/isolé `262f4cb6cbfe73e976b9fc659030c15eb5b338b1ea081a40466605f8436a5c6a` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `9473b5a59d185dfa55444821b945142832aae36b8c29b7ed7f714b2ccf8c46e7`, plan QA `f701cabc3017fc245e4d391a70d21441ea5768f15a68c2aabe0444e382a3dab3`, revue indépendante `51f21de057db2df6bc31c9362248e850405d3d6cf8ddc86ab18be4c506f6cbd2`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Chapellerie des trois saisons E00081 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `2e4465067487f95f3204eebf6b518d3f942cb54e`. [Fiche](../atelier/001/e00081.md). GLB `1b8b7f6c7c4528a497494c62d5f948fd57441caf5908a09829e7311b5ded96c3`, plan canonique `28989684b8de8c89c3dd5bbf1b5e3d645d9efb736f8711234bcae5280c4386c5`. Recette isolée : 602/602 contrôles, 46 nouvelles vues, 167.61 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 56/56, 0 vues | `851e2c4aadc5b75bbabf9263214f326a8a98032d6cde60c6d3429514af125697` |
| marche | 164/164, 0 vues | `0906da3fd2b38e5f9f5f6e61f777842f26d32aea65e7a402320e6247423980be` |
| jour | 191/191, 23 vues | `8412626b191f4c6fa9bfe724483e6ce04e97b0d80bc0cb8871e05f03cdf49aff` |
| soir | 191/191, 23 vues | `276034548e6e71802c31533f8f01911205142cc65c11d85038cd319e202d1147` |
| Régression E00025 | 168/168 | `2d5fc112feb0f535b658d1a5249b9303e2cc40144b7d7bea41ed3328e862dcb7` |

Chapellerie des trois saisons, atelier-boutique d’une chapelière résidente inventée, non canonique. Trois familles de coiffes (bord souple/couronne haute, huit pans/visière courte, bonnet à revers), bandeaux, boîtes, vitrine de neuf coiffes, établi de formes bois, miroir mat, siège d’essai, patrons originaux, mobilier propre. À l’étage, atelier de garnitures, réserve de rouleaux de feutre, tiroirs et formes, logis avec chevet, carnet, lampe, coffre de linge et espace repas. Palette noyer/hêtre, terre cuite, lilas, vert de feutre, or et ivoire. Rôle de la chapelière lisible dans les vues et cheminement cliente/atelier/logis, distinct des commerces de teinture. Après rayon moteur 0,31m, correction des chevets/sièges/coffre et détour orthogonal étage ; le prévol de 43 segments est sans intersection rectangle, 15 vues/14 stations libres proxy, deux alertes attendues au raccord pied de rampe. Lot05 602/602 contrôles, 46 vues, 167,61m, revue favorable. Nouveau rejeu individuel, entrée/sortie E, régression et revue graphique jour/soir obligatoires ; pas de commerce fonctionnel ni objet officiel revendiqué.

Comparaison lot/isolé `28792cb0dfcec88e5e198f14495eee1b99a6182816cb14d6df2c72b4c54b5621` : identité technique mesurée false, contexte global à revoir true. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. Rapport isolé `9d5ad51eee106f1bb84e52c777e79d7a291a20df26f4b92b69f49fef6c5a5ee8`, plan QA `e75650f72d5a31f1d717aa63e92a98a20740bb7d2d25ce8b8ea6768e84608214`, revue indépendante `f28a255c84989cf1b47ebf9d859eb7857b4c0a9fe24911aac03f873b9e2b3555`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison de la guilde du méridien E00120 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `47e52d55db3378139c776477cc1f5d225cf8283b`. [Fiche](../atelier/001/e00120.md). GLB `2e99201ed76db78b1569219b63137a137c4aa4f4695c0569541e3b302d99a95e`, plan canonique `9703d3fb613d43af14d0f68745cbd704bb570ddc1c62e6916b1f58cfb6d7f973`. Recette isolée : 651/651 contrôles, 44 nouvelles vues, 229.91 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 53/53, 0 vues | `e01292dc4c018da3df84cc00038ea20c3abd6a0ddae600ff781e4ad0dbeb15cb` |
| marche | 182/182, 0 vues | `c7a13b67eeff67eb558f282cc4c531bac7b6cec762ea6b05ddad4eda6a0a75da` |
| jour | 208/208, 22 vues | `c9f8caff583701898d2540c8628422a2d1ab695ffc11a8b72979e3b7949b9f3e` |
| soir | 208/208, 22 vues | `c77d664e90e19d10a194d1a357d7bb5c3df7cc5fc568ac38fb3ff12d6ae605eb` |
| Régression E00081 | 164/164 | `319bc223250cff27cbedf27d9f01d5179e3840f84d51dd0e4585af41f7397f00` |

Maison de la guilde du méridien : guilde originale fictive, non canonique, coque Cite6 de la Cité du Départ. Deux niveaux, hall central réduit, salle commune et briefing d’itinéraires avec carte-relief fictive, comptoir d’accueil, atelier et réserve d’équipement de voyage décoratif, étage avec couchettes, bibliothèque, coin étude, canapé et stockage. Douze formes primaires propres, bois brun/vert pétrole, étoffes bleues, touches d’ocre/cuivre, lumière miel au sol et plus froide en haut. La recette a été reprise après refus initial du parcours natif : route corrigée en prenant en compte rayon 0,31m, nouvelles pièces de découverte à l’arrivée, maintien des dimensions et de la façade. Prévol corrigé et marche du lot06 : 235 contrôles géométrie/marche cumulés sans écart (aucune galerie graphique revendiquée pour ce lot). Premier contrôle graphique natif effectué sur intégration individuelle, distinct du prévol CPU. Usage de guilde imaginé ; aucune gestion de guilde, PNJ, dialogue ou quête implémentés. La validation porte sur scène jouable, entrée/sortie E, carte séparée et art inspecté ; aucun verdict utilisateur, VR ou Ultra.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `be87590012d0f2b29cb0e895fa649a952f362f5e2135d0e18b79f08c6294ee4c`, plan QA `df8c582c4f134b593601556c53dbfffbd9ffe9f47d463161b004b8373e660663`, revue indépendante `63d5ecea6d7f1e9ec0cb31329f30170d067c72834ee4801f649bcf3e102b62f2`. Reçu de régression prospectif `3133c6bd0c790e06e110450aa8b4371ca28d58e9d3f7d54f17012dcb690a3ad6`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Foyer des chemins de traverse E00109 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `90ee536399fb2d788a15f7a8eed40343a57f96ae`. [Fiche](../atelier/001/e00109.md). GLB `2bd1a6c3db9baa53691b94ea5e4da5bc531b442ac5121dc8a7eb4d79075915b2`, plan canonique `45dcde9cc2a6f8c18c9ef7f9e5f8cc6c9fe978ff056864f38b840eb512f25001`. Recette isolée : 783/783 contrôles, 48 nouvelles vues, 366.08 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 55/55, 0 vues | `e7c4efc4879237552820e51e37d0edb2fba6e9fc5cc371e852475473be9a3741` |
| marche | 224/224, 0 vues | `c431e73b82aba836a9c911f5dec89c9c3fc531d8c30584f286f5bea04c727e45` |
| jour | 252/252, 24 vues | `fab5cb2401d5516a9b4ab2bdf0c81810867f7458971004381de07df95c5f8537` |
| soir | 252/252, 24 vues | `aa8b37f23da3586701f8ec4c2930dca02432a54b7db855aaa052e5c92eb970da` |
| Régression E00120 | 182/182 | `e5f1f8c37249b711176a722f2f1dcb491aca5ee3e48adfdf8fbf1c8b5695b5d2` |

Foyer des chemins de traverse, colocation d’aventuriers fictive et non canonique dans une coque Cite7. Trois niveaux reliés par deux volées opposées, espaces distincts : préparation du départ et rangement bottes/manteaux, repas rond et garde-manger, coin toilette, pupitre d’itinéraires et salon de retour au niveau médian, trois couchettes privées avec coffres personnels au niveau haut. Bleu de voyage, rouille, olive et planchers miel. Treize formes primaires propres, répétitions fonctionnelles internes seulement. Reprise après contrôle natif de route : passages recalés pour rayon 0,31m, accueil éclairci et objets spécifiques visibles à l’entrée, silhouette extérieure inchangée. Géométrie/marche du lot06 : 279 contrôles sans écart (aucun rendu graphique de lot revendiqué). Contrôle graphique et validation individuelle sur la révision actuelle, carte séparée et passages E ; aucune guilde, PNJ, dialogue, inventaire jouable ou quête implémentés. Pas de validation utilisateur, VR ou Ultra.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `3dc4a22dd527262ee96127cad87767d3a8d6591c642062d25476ec0fe8f99644`, plan QA `246454b067738ca93c169f4c5f6b0460c592abddf17e8c9f130b9be7e0c0d8b6`, revue indépendante `452653518f62ffab99bb8e65a2435e3139b762d6ca9db9a7cc64ebfa32a2ff57`. Reçu de régression prospectif `56a553b197adfaad313c4bd9ead1a9efd56c7b306eaa50983f429244a1dc23eb`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logis des trois cheminées E00014 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `d9c4de5b2babec7d1b8c6afc6f466933f5fde116`. [Fiche](../atelier/interieurs-001-e00014.md). GLB `4e818a151359c43c5f61e42e9467d207207411c0a7539c56edc4a9981c912d58`, plan canonique `dc11c1f485dc2f40a0f4c1e3d2cf38f9b74739600da01b5c6990811f1e53b73b`. Recette isolée : 780/780 contrôles, 52 nouvelles vues, 413.99 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 72/72, 0 vues | `34878f98610071712729db400cd9d3d6fc80991ff9cc80eaa0c8d90a6788f182` |
| marche | 216/216, 0 vues | `e69e5bad68bf55cfe37e47d1972118718a91c28d28debc8eb491c1ddce21e513` |
| jour | 246/246, 26 vues | `a6860c6084fc293354c0d6233c7dbb71409b495ab14d81c4d39e57a8d5e2b6c1` |
| soir | 246/246, 26 vues | `b23206c0fff19f0a61ad7f4e377da5c6d544d2ef42b78470761be4647346936c` |
| Régression E00109 | 224/224 | `d94bcceca2ee27a6f51da486db5959121759042d10e561502bd4bb5ca92d33e0` |

Logis communautaire des trois cheminées, scène originale non canonique de cohabitation familiale et de voyageurs, sans commerce ni auberge officielle. Trois niveaux : cuisine collective et foyer de conversation au rez-de-chaussée, chambres individuelles et linge aux niveaux supérieurs, deux escaliers distincts. Mobilier propre : table à gradins, fourneau à trois bouches, lit à joues gravées, banc d’angle, garde-manger suspendu, jeux de table et coffres à motifs ; palette chaux, pin miel, olive et bleu-gris. La fabrication a corrigé les profils de casserole/bol, les passages près du lit Est et portes, patères et fenêtres, sans toucher la coque. Prévol lot06 288 contrôles géométrie/marche cumulés sans erreur, aucun rendu artistique lot revendiqué. La recette initiale isolée vérifie ensuite les niveaux, accessibilité et sortie E, carte séparée, vues et régression ; aucune activité de PNJ, jeu de rôle ou validation utilisateur revendiquée. Le candidat avait démarré avant la nouvelle consigne de finition du 31 décembre 13 h 04 et suit le cadre d’origine.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `d96d7668e9c3df8e00beacbc5fcc020c3920e9962561482d61a8bdfb010daba9`, plan QA `4fd1cab2cc5f9a7a8290773f1fe4f434ad3bd0d2f4e153d982c03c1b9b0e0ab6`, revue indépendante `3ba133715a3ed650268b68a9c58fa029bec7f6c299b4ce589d441e288682235d`. Reçu de régression prospectif `46867ca468f319b95316478e6758bbeda2d68a8ee7afbaca44535ec0d15a060f`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Les trois terres d’aromates E00728 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `18594552f00c7071c73556e86c93da476e9d4c3d`. [Fiche](../atelier/001/e00728.md). GLB `1e6f226d551b2e040a4ef827eb427ef29d7892f6f61174900605b1a0e8dedbbe`, plan canonique `06fa6553e3c66eef7b22dac3317054e39ea83b3bbea82feb0b85700fa210b0a4`. Recette isolée : 543/543 contrôles, 60 nouvelles vues, 136.80 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 91/91, 0 vues | `6bb9b8da8180a28369e426bdc077c39fc2b236c739d771e0bbf372556af4b8ec` |
| marche | 128/128, 0 vues | `d2720faf6745c8031a5194368cd17c2681605d213affa8c75a51f460d6ff7b79` |
| jour | 162/162, 30 vues | `f65d002fab942f884d2ab37900ea6bca1c9ec84d960f8d7cf7385e34f6319ce8` |
| soir | 162/162, 30 vues | `a270ed9f45f877b4177687a0da8c70556c66994c55d302263f71a48b8db579c4` |
| Régression E00014 | 216/216 | `7e45d7c9fd095f84b4e78a9be8cfe413637614fcfb71f4a0aa0898be8e6213ac` |

Les trois terres d’aromates : commerce fictif non canonique, coque Rue7/Epices, deux niveaux, carte et accès E propres. Comptoir de mélange, trois familles de pots avec cordons et étiquettes, tiroirs, mortiers creusés, sacs à plis, panneaux d’échantillons, logis de deux occupants avec literie drapée et ourlets, réserve. Terre cuite, pétrole, noyer, lin et pierre. Source propre ; prévol A/B CPU 5/5 et 3/3 préférences indépendantes, 22 poses jouables à hauteur d’œil ; GPU natif et verdict artistique indépendant nécessaires. Niveau de finition renforcé prospectif ; aucune certification AAA, validation utilisateur, Ultra ou VR.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `81e66f8609745b7120fa16bc84f0bfb4be91fb7192bfb7115b9cdbab7b9b78ee`, plan QA `a7eba9e0239e8df1b031966ab1f050c74e8c27077a4d979a542e1ed2e37cdb68`, revue indépendante `e2f9527f40ec6af8c9ae9a69e5c5cda094cf81295189ad1648b5bc3ed9310aac`. Reçu de régression prospectif `9e57be8a78c11afbfc383b912a45a2543d33122067d5fb8eac5e0b73b7a9d9ea`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Dinanderie des reflets rouges E00433 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `3476b2023daebb9ae290d60d7b0a151b14f8a62b`. [Fiche](../atelier/001/e00433.md). GLB `efcc604f73d8153e4124b24f1a8ae3ceb0ebbb395985b6f396e5f9fd694e941d`, plan canonique `9447cb366329b705089eb63280ae5465ecc59dd48e690bab2eaf6679bf9db941`. Recette isolée : 962/962 contrôles, 76 nouvelles vues, 327.08 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 98/98, 0 vues | `6721a1ce015f8e8293d5764aa1dc50f37a56444c95dfd42179c181f2330b72a2` |
| marche | 260/260, 0 vues | `4d3febc979b303a065e80c0c8b01050ec906dfe031c2bf9614e1abcc0e3310fa` |
| jour | 302/302, 38 vues | `29ea9c3055008d165c89c8ff52eb098b2ac30d2d3a90e1750099c45707acbd05` |
| soir | 302/302, 38 vues | `7c0eca77c138980576c5ddd5074a71e4619064a18981bfc2aabcb37ac32619d4` |
| Régression E00728 | 128/128 | `273796581e195a4819242f2d219bd8868857af5b0a33d4a5258fa12c5ad88d45` |

Dinanderie des reflets rouges, vraie façade Rue6 Cuivre de la Cité du Départ, atelier et logis d’un couple de dinandiers imaginé, non canonique. Trois niveaux : présentation/commande et banc de martelage, étage repoussé/polissage et stock, logis privé. Standard de finition renforcé prospectif. Cruche creuse à bec, lèvre roulée, anse galbée et patine progressive, lampe ajourée, outils assemblés, rivets, coupons, vaisselier privé, couverture maillée et linge retombant plissé. V1 refusée en revue native pour contacts et textiles, V2 corrige les 17 objets flottants substantiels, 29 supports locaux à écart nul (52 instances), trois pots distincts et panneau métier fixé ; route inchangée. Prévol final 34 maillages / 93 703 faces, 76 segments et 51 points sans alerte, quatre contacts pied de rampe, 29 vues prévol. Comparatifs CPU et mesures ne prouvent pas le rendu natif ; revue native indépendante obligatoire. Aucun lieu officiel, PNJ, commerce fonctionnel ni validation utilisateur/VR/Ultra revendiqués, ni certification AAA.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `df11a96def4916508d8e451ceb67091f193f8093c545b472461467976fcdea89`, plan QA `ebba7d82aeb947381088de0d3f7e00ab1825d2ceaf5f571810267c7d12c30a03`, revue indépendante `9f269ac2070aee925d990e799a679a501997826cf07d67937cf7e705083a63fa`. Reçu de régression prospectif `a38cbc10ffda69da8c833e4119f52522d82b336bf75b6db518d0def103a26ce0`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Cartographie des chemins d'encre E00026 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `a2160fd9e6be6a562e9a64e6f2ecd04add79e5e5`. [Fiche](../atelier/001/e00026.md). GLB `3a8c2e357e3048795f6c99067873f06a90109e378873dd530dca2b1fe12446b6`, plan canonique `d3da48061a527f0ec5cbdd9f00a49eba5c558c6408c067295d5bb1d6ab7328f7`. Recette isolée : 582/582 contrôles, 50 nouvelles vues, 248.03 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 68/68, 0 vues | `0d6fbb82217332f4daa91fa0fb11ecfe1ee54f06e94693d86a22f1d315e3b6dd` |
| marche | 152/152, 0 vues | `0a9e8a6cc5bac9213ae8555a0d5b9d1e922b3d83fb710692a1354bcedeaa452b` |
| jour | 181/181, 25 vues | `6d9e91333defe5f1de3eb79f4b6c53eff9f218c43f67bee8ef47823866a6b089` |
| soir | 181/181, 25 vues | `b4c824adbe114e4e5a30de21f9999e6ec586dd548666fc1e521629fc8d158bbe` |
| Régression E00433 | 260/260 | `d868918e7e2bed3016d372538e2c7a6495863c7148fa7d4aca1cf8a43a354797` |

Cartographie des chemins d’encre, cartographe fictif non canonique, coque Cite7 et trois niveaux. Cartes imaginaires en polygones de couleur et reliefs miniatures, chevalets, casiers à tubes, tables de relevé inclinées, compas et boussole décoratifs, rose de pierre, rouleaux, logis en laine et bois ambré. Palette pétrole, sable, encre, vert forêt, or mat et chaux. Maillages du métier propres et séries natives au sein de la maison, module commun mobilier_variantes pour la fabrication sans copier les compositions. Aucune carte officielle ni simulation de cartographie, aucun lieu reconnu remplacé. Lot06 géométrie/marche : 220 contrôles sans écart, aucun rendu artistique lot revendiqué. Recette initiale isolée complète et avis indépendant sur accès E, carte séparée, deux volées, appuis, lumière, compositions/jour/soir et régression ; aucune validation utilisateur, Ultra ou VR. Candidat commencé avant consigne 13 h 04, cadre historique de validation.
Après la revue initiale non favorable pour cadrages et occupation, la version art03 ancienne norme réoriente les deux tables de relevé vers le joueur, ouvre l’alcôve, montre la carte de face à l’arrivée et varie le relief2. Ajouts ciblés encre, notes, lecture et tapis pour rendre le palier/table crédibles. 51 poses/146 paires sans traversée, 16 stations et 35 segments contrôlés, quatre contacts de rampe attendus. Revue CPU et nouveau contrôle natif requis ; aucun relèvement rétroactif du standard artistique.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `da7be36b4be633880a7e381e5771a9b4230d2be8d0e80675c4a351a91195187f`, plan QA `31044502e68601ebdbcaca5b129b2b99e218994155dccbad92af99e2086f56e1`, revue indépendante `1c3228acc72504c0996340bf780afedcd82d683c6d7598d638556215ecd7a0dc`. Reçu de régression prospectif `b7333fd3b6af2f9bc2b232397a43d69066ed1f68aeff5d405ed76d1ca4af869f`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## La table aux cordes d'érable E00651 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `bbc118af1a7bb8ffe6372fbc95e6e4e096245b8f`. [Fiche](../atelier/001/e00651.md). GLB `004357e03eb88a7f848144fd9fbe3b9c75b04651a4a19f88cc3f74b06780ea8a`, plan canonique `0053f29789fd6e36c27e3e2fc8e65e1fb47a284cecfa97ce0c01b93ceec685ab`. Recette isolée : 851/851 contrôles, 72 nouvelles vues, 175.88 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 87/87, 0 vues | `7c77a13e1b2d362217ce5bd0f6e1f0a569ca1e803dad11c9fe88493213f8e539` |
| marche | 228/228, 0 vues | `7ef4f3c1352a22641f226f577a03301d39ca8e6ce308c7fc263763b732ee15da` |
| jour | 268/268, 36 vues | `2fd36ee2151018795691367daf5752ab0f1881fe9369c55e982e8eda02b605bb` |
| soir | 268/268, 36 vues | `cd223ab5dc6a53d304ec96c17faa27decacf4d7aec22a9f9cdc6a1c396a4f16f` |
| Régression E00026 | 152/152 | `34ddac09ebb5526dca55e01172c292aa84641b11b748b6301394f507a9eb744c` |

La table aux cordes d’érable, lutherie originale et logement privé dans une coque Cite8, deux niveaux. À l’arrivée instrument terminé sur table garnie, autre instrument sur support vertical, arrière-atelier avec établi, gabarits de cintrage, rabot, outils, copeaux et étui ; logis haut avec lit drapé, bureau règle/compas, repas dans une céramique creuse. Neuf familles distinctes. Premier pilote finition renforcée de cette lane : profils galbés, ouïe véritable, chevalets, filets/chevilles/frettes/cordes muettes et UV métriques, tenons/ferrures affleurantes, coussins et tissus drapés, patine localisée. Les versions intermédiaires ont été relues et corrigées (table massive, coussin bloc, étagère/support, interférence textile-planche, ferrure enfouie, céramique pleine). Les primitives paramétriques permettent la diversité sans réutiliser les meubles finaux ; 9 tests et profils UV/normales/couches vérifiés, 23 vues de plan dont macros. Production cloud Blender 4.3.2, réexport exact ; 15 prévisualisations CPU finales ne prétendent pas reproduire le shader Godot ni certifier une qualité AAA. Cette recette native individuelle doit examiner les détails et l’occupation réelle de jour/soir, l’accès E, la carte séparée et la régression, sans mélanger les preuves de versions. Aucun son, mélodie, marque ou lieu canonique reproduit ; aucun gameplay de musique ou commerce revendiqué.
Retouche V2 après refus géométrique natif de la V1 : les vues de détail sont replacées depuis les stations de marche, à hauteur des yeux 1,67 m, sans dérogation. GLB, source Blender et trajet inchangés. Nouveau prévol 23/23, reproduction exacte du plan et diagnostic indépendant pieds/capsule. Les vues de la version précédente ne valident pas la V2.

Retouche V5 après refus artistique natif de la V2 : lutherie, structure et trajet conservés, chevet/coffre distinct, chaise bureau et repas au lieu de tabourets copiés, couvre-lit épaissi et plissé avec étoffe pliée, repas plus vivant et pain galbé, documents/outils/ébauches au bureau, étagère pots/bol/bouteille et gabarits différents, échantillons au flanc escalier. Les 13 stations, 62 points de parcours et 23 vues V2 sont inchangés ; nouvelles macros depuis stations déjà existantes. 28/28 pieds prévol, 65 460 triangles primaires en 13 familles, réexport exact et 16 vues CPU jour +5 soir relues. La revue de la V5 native ne se déduit pas de ces prévols.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `486224a8e87715ae4ac745e496903ebd959b4498ae07e40561c042cac26fb77a`, plan QA `1d2ca1f8045facea60cc0d82b082cb09633117bea01151638722d146778f968c`, revue indépendante `917d49c8d73afdd4478a54d02f04b20d4dd7a47e132b1a8e081d6464a8ca2ad4`. Reçu de régression prospectif `9e12cad216b554527e4af14b9e5c0c1dc559031fac1c16691418b256fe2d9edf`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Atelier des heures retenues E00827 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `3eeb4b883b3c6fdd7eda31f11b16703105a7c438`. [Fiche](../atelier/interieurs-001-e00827.md). GLB `631ebb42e33f0eb23b8dc68d4162a1691571b88d0a455205f58e9a182a68cf17`, plan canonique `22e3e505106571f236d6092d76f2105d8dce7733aaa3c352cff1b23d6d760e42`. Recette isolée : 617/617 contrôles, 60 nouvelles vues, 160.74 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 81/81, 0 vues | `7fb9fd64538191282f1e26cbc94e2def62d92304e81574aed9190a94cbbd762e` |
| marche | 156/156, 0 vues | `edea6eba4e12de03e35ccb11250dfa9d5ad3fca3e92f242bca3a8b7103386d49` |
| jour | 190/190, 30 vues | `d663c61414c9f355a15639b90ae9a4f39ee6f687c06a64319f3c67de9660e0d1` |
| soir | 190/190, 30 vues | `7eb8a3fc98e7d5aa7713844739aa4e12f8181de8d559d0036e9bfe9ef8b7fb48` |
| Régression E00651 | 228/228 | `e90288dae53c50b118046e6aa4f1bb89cfb0ec2b20b7061a5f2ec61131c39720` |

Atelier des heures retenues, horlogerie domestique originale et logis familial sur deux niveaux. Pendules comtoises ouvertes, cadrans minces et repères romains, aiguilles effilées, rouages ajourés sur platines et axes visibles, outils de trois silhouettes, petites pendules portables et rangement. Retouche artistique V2 : couverture dégagée du matelas et ourlet, nouveaux oreillers, repères et moulures, table habitée, correction du premier rendu trop jouet. 25 maillages, 106904 triangles stockés, 123458 occurrences, 35 lots et 61 paires sans traversée, 20 yeux prévol. Plan et route inchangés, pas de simulation horlogère. Prévol CPU puis revue native renforcée jour/soir, aucune certification AAA ni résultat utilisateur/VR/Ultra.

V3 après refus artistique natif : cadrans des deux grandes horloges abaissés de 14 cm avec caissons adaptés, jeu réel sous traverse 49,35/84,80 mm ; test 144 rayons de face et obliques sur anneaux, 36 obstructions V2 contre zéro V3. Deux macros frontales supplémentaires, anciennes poses/route intactes. Couverture retombant hors potelets, aucun conflit bois/textile au-dessus du matelas, objets de vie, rangement et repas enrichis. 35 lots/61 paires strictes sans traversée et 22 yeux de prévol. A/B CPU 8 vues avec cadrans entièrement lisibles, revue native obligatoire. Aucun mécanisme horloger réel.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `72ea1b97374264e7a710bbab8ad6eee944f324d18f3befdbcfaceeb6e53cb999`, plan QA `fa72556f8b1679b860d92b82298e94adb20241887168451382079618c13842d1`, revue indépendante `3e2e6cf61ed1de704b991ff01997716eb9948c297fa1f0ed1813df7fd45fdec6`. Reçu de régression prospectif `196fd1a18e964acf0c4b086b40a6fd1a664cc7399fb5c05a630fee4448adc597`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Fournil des trois croûtes E00197 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `c43b7a97546d41cd294fc15a4519ee3b7e7b9cbd`. [Fiche](../atelier/interieurs-001-e00197.md). GLB `c6c27338e1126d25ad5841b4c7659409a1adddb0bfd73c2ab82e493fac52f6ce`, plan canonique `4f4bba9a09188e2483c887696255775b05598776f2459ca697ba2d51d2e47344`. Recette isolée : 852/852 contrôles, 74 nouvelles vues, 401.31 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 104/104, 0 vues | `91a9e08ef2d6899b45b4e7a2f571fe15f8bf15de7b80e43f5e0ee6355de8b3df` |
| marche | 222/222, 0 vues | `20b8bfd38a546c77d69f72af04d2b245a8171b26d78ba2166a02dc34709dfbcf` |
| jour | 263/263, 37 vues | `02b4c4fac2338d3da4ebc254cb178d5123234b137fc556450b9162005bf0253a` |
| soir | 263/263, 37 vues | `d48d80b4f5625e59663672c4278696e62257605da30b53a121fc50013d73a1ed` |
| Régression E00827 | 156/156 | `c41f6511a15a6870ae27228b1d96f720e5d4058ce3cecd16d8f9cc9d811dddca` |

Boulangerie de quartier originale (Rue1, modèle Pain), non canonique, trois niveaux avec devanture conservée : comptoir, pains, paniers, four à vraie bouche et voussoirs, pétrin/farine, balance et réserve, foyer privé des boulangers. Finition renforcée à partir des exigences du 31/12 13 h 04. Trois formes de pain à croûte et grignes, relief et patine colorée, sacs volumétriques plissés et coutures, vrai bol creux avec cuillère, comptoir assemblé, quincaillerie et paniers tressés, literie à plis/coussins. V2 refusé par l’auteur après 13 vues CPU ; V3 corrige croûtes, farine, sacs, four, bol, literie et améliore l’arrivée avec buffet, 13 poses avant/après exactes, amélioration des formes confirmée indépendamment ; petit triangle sombre de suie et jour entre panneaux de châssis à examiner en jeu. Prévol final 0 anomalie UV0/normales/aires/couches, 293 paires zéro/87 lots, 90 enveloppes, capsule seuls pieds de rampes. 174006 triangles stockés, 387958 visuels théoriques, GLB17.537MB ; instanciation des sacs économise 42032 triangles et4.57MB par rapport à intermédiaire, sans modification de silhouette. Rendu CPU non équivalent au matériau Godot, macros et ambiance à juger nativement de jour/soir, aucune certification AAA ni PNJ/commerce fonctionnel revendiquée.
Retouche V3.1 des neuf macros à hauteur des yeux 1,67 m, mêmes cibles et FOV, aucun changement de géométrie, source ou parcours. Prévol exact et revue CPU indépendante ; test natif requis, y compris le bord du four et les assemblages. Aucune certification AAA.

Retouche V3.2 après refus artistique natif : bruit géométrique des croûtes réduit sous Nyquist au maillage actuel, atténuation aux pôles, grignes et couleur progressives ; fond du four par gradient géométrique, charbon/bûches et braises irréguliers plutôt que triangles et disques uniformes. Farine aplatie, bol détaillé, couvertures avec retombées et pièces de vie distinctes, rangement de linge avec emprise conservée et deux sacs retirés. Parcours/vues inchangés. 287 paires strictes sans traversée, 32 pains avec appuis mesurés, 25 yeux testés, plan et artefacts réexportés ; 12 vues CPU dont 6 comparaisons exactes, revue native obligatoire et toujours aucune certification AAA.
V3.3 après deuxième revue artistique : trois chevets et objets personnels distincts, literie avec volume, retombées et spirales de linge roulé, rangement sec dédié aux bocaux et caisses au lieu de sacs répétés, vaisselle creuse et usages du foyer. 28/33 meshes anciens inchangés par accessors, dont tous les héros du four et les pains, 32/32 appuis inchangés 2,5–5,5 mm ; 5 lots modifiés et deux nouveaux, 258 paires sans traversée, 87 enveloppes, routes et stations inchangées, 28 yeux et quatre pieds de volées. 25,35 Mo, 251 044 triangles uniques. Prévol CPU indépendant sept mêmes poses montre amélioration ciblée, trois macros chevet supplémentaires ; niveau encore stylisé, pas de certification AAA. Le verdict natif de cette version reste obligatoire.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `533104854c9f00d67d855a29205de32296f7e2c591c212594d1a3d793d0d8bf3`, plan QA `4a7756c37a3c6b3f871dd5624264210b1df9a0c47604d4d46d5176e6355917f9`, revue indépendante `172ccc278208514853f8645dd5f42c8eef074939339a2946e82040d52d7b2629`. Reçu de régression prospectif `cb465f83ae7c0578a20b162eddec21dc1a84862d582cc09c649d0d6991901ed6`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logis des sonorités de bois E00027 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `4ef16de350bb56979c79353b8929508a098233cb`. [Fiche](../atelier/interieurs-001-e00027.md). GLB `29cb9e29ea61d1599737ab50c7830454b5a4545ad615fbff428b86f870427a94`, plan canonique `b9d1ad380ea9b79fa44229e55b698f149661845a3f13f20d9cb496303e60c3cb`. Recette isolée : 791/791 contrôles, 52 nouvelles vues, 359.36 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 71/71, 0 vues | `a97afb11aa1964c0807bb2a8773a7cd119a4b60c56644c6efed05e228db67ff7` |
| marche | 220/220, 0 vues | `48147308c099559bd716a9ea17cb8fb066b626d7cdb81aa0077b4ab8551ee751` |
| jour | 250/250, 26 vues | `08d7c1c8b2c065978453c18fb80b9ed837789e314b3631973306a67ebda3693e` |
| soir | 250/250, 26 vues | `21df29afcc037bf4424360800fa98990cbcc2c23a77990efe618824315c9436d` |
| Régression E00197 | 222/222 | `aae8410c49951029f4428669cb078c3558e65ae8cedb3a07b725648e33677ec1` |

Logis des sonorités de bois, habitation d'un luthier amateur, trois niveaux, salon d'étude, collection personnelle et établi de réparation, partitions fictives sans notation ni mélodie, lieu ordinaire non canonique. Candidat commencé avant relèvement du niveau de finition à 13 h 04. 44 objets, 134 856 triangles GLB, 2 363 sondes portes et 396 volées, 1 954 points et 16 stations ; 104 lots et 232 paires sans croisement strict après corrections. Dernière retouche du parcours par capsule réelle rayon .31 : quatre transitions pieds attendues, aucune station sous .34 m. GLB/source inchangés, pas de verdict natif présumé. Contrôle complet E, profils jour/soir et revue indépendante requis.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `f9096215f8b9f6d351fcb02782bc85313b68f1fe0fc1960520d220a0f06c842c`, plan QA `1841cf24efc12fb4145770a247ef21dfcbcd091f78782badb241cb96a476809b`, revue indépendante `6ee7d0c10994928ca73f6078f72e9a959913c11c54a0f93a0ffcab3b3f0ffc69`. Reçu de régression prospectif `0ee167f79b0cc7a033253b3eb4fe75036463a18ff7f935a6d0417adde9ef0203`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des deux veillées E00198 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `1e162226e4f6593500720bbbd86188fff441a614`. [Fiche](../atelier/interieurs-001-e00198.md). GLB `fa0de382f386bb55376bd4887ed91b3cbc2ed6325ab8f1b3bdda98983db5a613`, plan canonique `3712bd966b18856a7671c279ef3ef4ed24c71a04d4ada2f167da8874bf3b9b99`. Recette isolée : 675/675 contrôles, 64 nouvelles vues, 189.90 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 87/87, 0 vues | `7c77a13e1b2d362217ce5bd0f6e1f0a569ca1e803dad11c9fe88493213f8e539` |
| marche | 172/172, 0 vues | `7ace5eb8fc096f740478186bd1fc32fb1141fa0a025d94af9f1bf42bbfe13156` |
| jour | 208/208, 32 vues | `69a3e3364f41581fb152968574b58e2b3b4266aed27e8bd19677a5891357e884` |
| soir | 208/208, 32 vues | `6f386b1a512c6d7136b53418a4ee9de79dc1a21e5770d66b4913c11b729d14b9` |
| Régression E00027 | 220/220 | `0e99f2996485bf5e5b291037d3cdca17edfde88a33cc8f884e569a818b395cb6` |

Maison des deux veillées : foyer d'un couple, cuisine à chaud avec chaudron suspendu, table pour deux usages, patère manteau/linge, chambre double, écritoire et objets personnels. V6 ciblée sur bureau : pieds raccourcis .656m, emboîtement .036m sous plateau, 38 paires coplanaires du plan cible à zéro, deux octogones sombres disparus au même cadrage CPU, 27/28 maillages inchangés, plan et parcours identiques. 59 paires zéro traversée stricte, 24 yeux dégagés, deux contacts pied rampe attendus. 15 vues CPU et A/B ciblé indépendant ; autres plans coplanaires à vérifier visuellement, aucune validation native présumée. Finition renforcée, lieu non canonique.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `7e2b275bbb088493fac761b9715a42555d345b31f6f8c924fcfb0122d769cf10`, plan QA `3549ed1b1c6267b69fcce9b708a74b64c55514175cc50194918f26a539d5a8b9`, revue indépendante `daa165d9fc6242856746974109a49dfa1d8c664225c38c0f1a7b75b1dc60290a`. Reçu de régression prospectif `1966c64877b5573d6f135f8b65e931065709ac8fe7eabf229157276e5e64bcb1`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## La maison aux tesselles vertes E00919 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `f7eefd1c749dc1442846323fd6cbea08cd9323c9`. [Fiche](../atelier/001/e00919.md). GLB `ac14c33384b6c54574457fb9516f3df55809634504a0a234e0f926ed964c057d`, plan canonique `2429c7936a76208a3d4d7434bfe84406c5e53ac6501ac6a66b1263c5f694e58c`. Recette isolée : 785/785 contrôles, 74 nouvelles vues, 232.25 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 91/91, 0 vues | `6bb9b8da8180a28369e426bdc077c39fc2b236c739d771e0bbf372556af4b8ec` |
| marche | 204/204, 0 vues | `5bff45e9bd3ebd524f93b856587c49691f8c33c6816eb9946d492f0e3db8f551` |
| jour | 245/245, 37 vues | `9f224ec7f50c277467cd37ac9c0b5f3ce30e4b660ae41c5e0d419fe3f6e1994e` |
| soir | 245/245, 37 vues | `def6224abdda5d5191964e6fe02035d80c9da9b484d63a0fa6794b4ea610b321` |
| Régression E00198 | 172/172 | `aa11615917e1d7a23af2f793188f426fc57f3f6f1c3e9214241c252d88069cf4` |

Maison aux tesselles vertes, mosaïste et demeure familiale fictifs dans Cite2, deux niveaux. Médaillon en cours, rosace finie, casier et panneau échantillons, outils de taille et de tri, banc client, deux chambres et coin enfant à motif distinct. Tesselles jointives et reliefs réels, outil de tessellation générique, assemblages et détails de métier. Version V4 corrigée orientation chevalet et casier, 13 vues CPU jour +4 soir, 27 yeux sans alerte, 40143 triangles primaires /12 formes distinctes. Prévol ne prouve pas moteur ni beauté ; recette native jour/soir et revue artistique indépendante renforcée obligatoires. Aucun lieu canonique, gameplay ni certification AAA.

Retouche V7 ciblée après refus artistiques du foyer : deux coffres réellement distincts et individuels, nouveau service repas quatre usages, ornements et tapis, objets céramique/linge. 24 anciens maillages avec accessors exacts (héros, lits, bureau enfant), mêmes routes/stations et vues historiques avec deux macros supplémentaires. Cadre monobloc du coffre enfant supprime les 14 paires coplanaires ciblées (aire .000650895 m² à zéro). 29/29 pieds, 15/40 poses, 13 familles, route analytique120,52m ; 23 vues CPU relues, aucun verdict natif présumé.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `72dfec96e66e1dd38eceff52279519fdc11d7b6c9e6c60bd2bce1a1a4925aaf6`, plan QA `7f947ca7d2cec088415add5d68986e42ce06d3ddd28e250f786d391b68e82f2e`, revue indépendante `a831486e995a1d3877b9e1b83980cdffd63a79586b662ec271a4f4bc635d4b4d`. Reçu de régression prospectif `d55bbf8bf6df69305c888bd5d3ed81d26e2e03f8fd3d9212f5023a74d2904e96`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Atelier des maquettes de bâtisseurs R0000 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `39199264ec4541b8d8ac57d1dfd762b5de6a98e0`. [Fiche](../atelier/001/r0000.md). GLB `2a46cc0ed6357c0c3b6fbadd9ef59164ce125cfa1a4a7bce6d39615473f42b3b`, plan canonique `3898ef2a52486bd7f578097656f87fd274593088bfa415ddbf98bb2200c4e601`. Recette isolée : 808/808 contrôles, 68 nouvelles vues, 267.71 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 90/90, 0 vues | `ea20021aaf9d2c067e4b7535af73fabebf291903116ddbb148f078ea4a69e868` |
| marche | 214/214, 0 vues | `2e363d7d8176ebf703930f0abd502d6d952268a68dda4e12c0b0dec1fb79f11f` |
| jour | 252/252, 34 vues | `5408543a3bd4b6bfe6f7a8ca8462f796ad8ec9c0a75d9b1d2df9d97b572e6a31` |
| soir | 252/252, 34 vues | `4043cb4494e6489422d316a1b16253bee33d2aa1fcec0f2f5b03ba3dfe17ec52` |
| Régression E00919 | 204/204 | `67a1a8042031d3898688f9825d6387537f674b67b0ecd09e3de3cbe9e9315e45` |

R0000, Atelier des maquettes de bâtisseurs, invention non canonique dans une demeure sur deux niveaux ; trois héros maison à colombages, pont courbe et charpente ouverte distincts. V1 : contrôle natif 808/808, 267,71 m, 68 images, refus artistique ciblé (rapport `36d9c0afea3ea6651e0e225b21e1124da872385283408780b2de5945c6cdde49`, figures techniques liées à V1 seulement). V2 : table haute `Travaux` devient chantier de maquette avec charpente témoin intacte, traverses/pannes à tenons, chevilles, carnet, maillet, équerre et étau décoratif ; bureau `Lecture` devient privé (carnet ouvert/fermé, abat-jour monté, souvenir de charpente). Bols/gobelets creux à rebords et anses, pains et cuillères, linge plié et roulé, sac personnel, chevet, couverture à plis et couture lissée. 26/30 anciens maillages payload byte-identiques, notamment héros et Appuis ; quatre maillages de logis modifiés et deux séries hautes séparées. Plan ne change que séries et deux cadrages travaux/lecture (route, stations, murs, niveaux et lumières intacts).

Candidat distant `64da647d0939107ed80ebfb522d240e4d4850c2e`, fiche `docs/atelier/001/r0000.md`, GLB `2a46cc0ed6357c0c3b6fbadd9ef59164ce125cfa1a4a7bce6d39615473f42b3b`, plan `2d93d4b44b352e7ad3c8df54a92a341741b618eb4e2271ce3322f72d1eb9129d`, Blend `5163a18a94b96960a6d7836478ecb0de66df279c290a11a48acb81a8469816ee`. Source/meshes 32/61651 faces, 13,43 MB, 204 sondes, 57 segments/46 points sans rectangle, deux alertes proxy Appuis au pied de la rampe inchangées ; 20 poses 57 statiques +1 dynamique et 5 paires racines zéro traversée stricte, 18 compteurs dimensionnels sans alerte, 26×77 =2002 impacts min.981 m, 41 contacts source, 6 proxies CPU relus. Garde-fous et limites dans fiche. Aucun verdict technique ou artistique natif de V2 pré-affirmé ; contrôle isolé exact jour/soir et revue indépendante renforcée obligatoires avant intégration.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `1f28ea92e1a007fd5760d58101eb7e42cec6c0db3fc27e9985f543531166344d`, plan QA `2fa5adca262aae2df722fbd967ad40948f633c9891061f5b2d9dd71348ff8461`, revue indépendante `d224c2cd8d3a7ddadd4b8b418ddb82967087f673425af8cab530d7cc6f2a0a24`. Reçu de régression prospectif `89cf2374cdf866e269663bc3d0537f88c237f46bd32ae8c864f8cc10f1ef6ad8`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des coffrets de mémoire E00167 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `8b04070f96a7ba895f6ba28834a74e925bcdcb47`. [Fiche](../atelier/interieurs-001-e00167.md). GLB `57ac4a521333e934e0555683a99c26060c2d2c89bbf049ec274631617ae139a9`, plan canonique `72cf29fcd41cca8c9ca7eaa37852d60b05539d70e179d47b1d8d4c55970eaa26`. Recette isolée : 825/825 contrôles, 72 nouvelles vues, 294.86 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 103/103, 0 vues | `bbbeaf76408faa2d8c3b8330170fb691c562a405b12af380709b51c703de4973` |
| marche | 214/214, 0 vues | `977b55ab7a779d19784b468529ceabab6d8bb0bb04216f255848cbccd76bd00e` |
| jour | 254/254, 36 vues | `1c07a5ff9bdfc749cdb3cf77de6de165491c8ffa34190fd9576269f24e6aea3a` |
| soir | 254/254, 36 vues | `bdd11e84eaca482b9da012cdbbc1996741eb895790a0de1cc9566c180e6d1dda` |
| Régression R0000 | 214/214 | `90fb3e8c2973702c6325d24b503dfc1cbea5dbbb513950e5e8c2dbd0002a30b6` |

# E00167 — Maison des coffrets de mémoire, candidat corrective V3

## Identité et décision ancienne
Cite6, entrée 100167. Atelier de marqueterie et coffrets au rez, domicile familial à l’étage, fiction originale non canonique. V2.1 audit initial-e167-v2, commit QA a8ff34f3a1c2cf0a6020c7abeb210dbfe8b701d7, 781/781 contrôles, 64 vues, 294.86m, pièce distincte accessible E ; refus artistique indépendant ciblé sur logis (avis exact SHA2027421ff5acb486140f6b6abaea969480dbb427ed3f115bc45fdeca1c2e817d). Héros coffrets/intarsia/presse/placages et couchages corrigés retenus. Motif refus: réserve haute meuble nu, même bureau et objet facetté, chambres sans identité personnelle; table gobelets/cruche pleins et couverts pauvres. Interface onglet adresse tronquée à traiter centralement, pas ce candidat.

## Artefacts V3 exacts
- Branche auteur `dot/interieurs001-residentiel-36` candidat distant `5ce2254740e010dcfef55564f26fb2f0b5954169`, registre `4b7682011bc42e5eb19c65fdc10cc72d35442da5`.
- GLB `jeu/art/interieurs_001/e00167.glb`, SHA256 `57ac4a521333e934e0555683a99c26060c2d2c89bbf049ec274631617ae139a9`.
- Plan `jeu/monde/interieurs_001_additions/e00167.json`, SHA256 `3384cc049437f8a2e00064c292c843cf28dfd63a386b0cbca23f53e0b9b23051`.
- Blend `sources/plateau/E00167.blend`, SHA256 `aadfaee23f975cf19a80d13ae716fc52b641f7a1ee605a0f1700f3e3434546aa`.
- Recette `outils/plateau/interieur_e00167.py`, [fiche candidate exacte](https://github.com/goldaj/aincrad/blob/5ce2254740e010dcfef55564f26fb2f0b5954169/docs/atelier/interieurs-001-e00167.md).

## Retouches V3 vérifiables
Deux bureaux réellement différenciés : adulte courrier cacheté, encrier creux, plume et feuille ; enfant ardoise soutenue, dessin géométrique inventé, quatre pièces de construction en bois de marqueterie, rangement ouvert. Dessus des buffets privés : parent coffret ouvert personnel avec médaillon/ruban, lettre et petit paysage inventé; enfant jouet roulant lapin sculpté et coffret de pièces colorées; réserve haute linge plié, coffret personnel et pichet creux. Deux chevets différents hors chemin parent/enfant avec livre/candelle/tasse et puzzle bois/figurine/linge. Trois portions repas différenciées, assiettes à rebord et vraie cavité, gobelets creux à paroi intérieure et anse, cruche creuse, pain et cuillères à cuilleron concave. Aucun modèle de tiers. Quatre macros supplémentaires yeux 1.67m: detail-secret-parent, detail-reserve-haute, detail-chevet-parents, detail-chevet-enfant. Toutes les anciennes vues identiques.

Comparateur exact des accessors V2.1→V3 : 26 maillages identiques dont tous héros atelier et toutes corrections lit, 3 modifiés (Appuis ajout 2 chevets hors route, TableFamilleSouvenirs, SecretaireSouvenirs), 2 nouveaux (SouvenirsPrivesHabites, ChevetsHabitesMemoires); seule série Octo0 supprimée car seul usage privé haut remplacé. Tous placements d'instances au rez exacts, toutes routes/repères/lumieres/volee/orientation/anciennes vues identiques. Diff plan murs,series,vues seulement.

## Précontrôles auteur, pas un verdict natif
31 maillages,124614 triangles stockés,149442 après instances hors culling,12543316 octets; 442+237 sondes portes/volées,61 enveloppes,1618 positions AABB zéro,16 stations,28 yeux (24 anciennes+4 macros). Capsule .31/1.79 deux contacts attendus pieds volées .2847, aucun autre. 58 objets,157 paires strictes inter-lots zéro, tapis/gardes zéro. Lits 992 contacts textile/bois voulus sous et au sommet matelas, zéro plus haut (maillage bit-identique V2.1). Profil sans triangle dégénéré/petit, normales invalides, UV0 triangle nul. Blend portable. Coplanaire quatre lots retouchés: table 34 faces opposées surface/socle, coffrets privés80 faces opposées essieux roues, chevets43 faces opposées sous supports et petite jonction ferrure, secrétaire25 dessous socles étagère et cachet. Aucun nouveau secteur exposé à aire importante dans diag; pas de verdict native.

## Revue avant finalisation
Prévol CPU A/B demandé sur pin exact par l'inventaire : détail-repas, repas, parents, enfant, lettre, secrétaire, détail-lettre, réserve-haute et 4 macros nouvelles. Prévol exact: 8 poses strictement identiques V2.1/V3 et quatre nouvelles macros revues. Favorable pour usage domestique : tasses réellement creuses, table moins symétrique, parent bougie/livre/tasse, enfant ardoise et petits blocs, lettre/enveloppe/plume, réserve coffret ouvert et linge. Point de vigilance: nouveaux chevets occultent partiellement les lits dans les anciennes vues parents/enfant (poses inchangées; ajout d'objet au premier plan), petits accessoires enfant assez simples. Pas de nouveau défaut évident sur ce proxy. Dossier cloud e00167-v3/ab-pair-{0..3}.jpg et new-macros.jpg. Jugement native requis. Contrôle native jour/soir, marche et accès E aller-retour, carte distincte, revue macro et globale obligatoires avant intégration. Ne compléter le verdict, les métriques et la fusion qu'après résultats exacts. Aucun PASS native préaffirmé.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `adebc89cb3197623302cba43780db0b91513739dbf4fdf0af49fe193aa63bf5d`, plan QA `edc9e88920d3238cc06823a45095820ce3e37e457be231279c845596d4da886c`, revue indépendante `b50180ba9b988ad442c4920aa3bbd31b2532c2988219c8f70e8c8dfde21e67ad`. Reçu de régression prospectif `f31e562c6270061f393ef3ae6a713219638a3c0ff73f1a397cc577ca7073c8dc`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des anciens compagnons E00177 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `b28f9bc42bc3bd974255a453b0bf1c8459055db4`. [Fiche](../atelier/interieurs-001-e00177.md). GLB `4a3ef0879be1e418074eb33837bbf01665745c66a254058d0b0dc09c0169d0e3`, plan canonique `e8d2ce2caf516f0748b48dc4a371b2c90db172ab86ca5fe22ff10d6dbae1ea10`. Recette isolée : 858/858 contrôles, 76 nouvelles vues, 386.13 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 108/108, 0 vues | `1d832edffce98681418c17d9d8e42dfacc77c174e2ff851c6f2a6d3688b81b3c` |
| marche | 222/222, 0 vues | `1f306225d62e36d74d54f6788f34e77f1108dd260d2c214f0b14cf13cafb3fef` |
| jour | 264/264, 38 vues | `c6323417a8e3690111621ce35b6a64f63a7305e093c07442f5e8c5c09a74a7f2` |
| soir | 264/264, 38 vues | `fe5680266d97ad3a7020c974205b218a85a66e6f4eb7343ee5c1dad882c79bc6` |
| Régression E00167 | 214/214 | `6be211d82b28ec9647e066517686031d029d6231b07715d3bfc0fdd6add403dd` |

# E00177 — Maison des anciens compagnons, candidat V3.3

## Identité et ancien verdict
Cite11 entrée100177, foyer d'anciens aventuriers aidant les voyageurs, coiffes et souvenirs originaux non canoniques, aucune nouvelle mécanique. V2 initial-e177-v2 QA f485cb67d1a8fa558d25f9c2bc0a2a036ec64d0f : 803/803 contrôles,66 images,386.13m, plans 0/3.678/6.864m et E constatés. Refus artistique ciblé (avis SHA4798e9b5956f9501c7045224388a75440d0fd85ffea98f8feefe04c2fecce6d4) : coutures veste z constant, ceinture traversée, logis/showroom sans souvenirs, gobelets pleins. Capes/bottes/besaces/carte/atelier et couches déjà corrigées à garder. Incident UI onglet est commun, pas ce candidat.

## Artefacts V3.3 exacts
- Branche auteur `dot/interieurs001-residentiel-37`, candidat distant `98f7093f72a87d660886726881377cc6a35614b5`, registre `1920ba53b6e6eeb667c744e278c76170e6279c55`.
- GLB `jeu/art/interieurs_001/e00177.glb` SHA256 `4a3ef0879be1e418074eb33837bbf01665745c66a254058d0b0dc09c0169d0e3`.
- Plan `jeu/monde/interieurs_001_additions/e00177.json` SHA256 `709e9f875f3d49bf3ca2bd56eb37b1799a3f4809141f7d82405eb8821671bea1`.
- Source `sources/plateau/E00177.blend` SHA256 `1e413187752b63af9159112faf7137d3f48dc79be7176f14c84f6111e3b6090f`.
- Recette `outils/plateau/interieur_e00177.py`, [fiche candidate exacte](https://github.com/goldaj/aincrad/blob/98f7093f72a87d660886726881377cc6a35614b5/docs/atelier/interieurs-001-e00177.md).

## Retouches exactes et précontrôles auteur
Coutures projetées sur anneaux elliptiques historiques, corps triangulé explicitement conservant silhouette/normales/UV/couleurs. Ligne centrale et quilting interrompus à bande ceinture .974–1.082; boucle rehaussée sur ceinture interpolée, joint coplanaire 16→0. Diagnostic 640 triangles peau exacts GLB, 47 centre ligne offsets5mm +180 entre noeuds 4.035–5.114mm; 120 quilting offsets2.8mm +448 entre noeuds1.852–2.971mm, aucun centre dans bande; cinq boutons12mm sur couture. Porte sur centres de ligne pas précision du tube, revue native oblique exigée.
Logis 7 dessus existants différenciés : parents coffre ouvert/jetons/lettre et feuille pressée, compagnon journal route et jeton peint, repos haut linge/eau/oiseau sculpté, galerie linge/pichet creux, souvenirs haut coffret ouvert, miniature pont de sentier, rouleau et pierre. 3 nouveaux chevets distincts hors route, gobelets creux à rebord et anse, boussole fictive hors carte. Héros exacts 28/32 meshes, seuls Appuis (3 chevets), Coffres (anciens accessoires privés), SerieTenueCompagnon1, TableEntraide modifiés, deux lots nouveaux. Carte 1010 triangles exacts tous attributs et ordre; toutes instances, route/stations/éclairage/orientation et anciennes vues identiques. Diff plan murs,vues uniquement. 5 macro nouvelles detail-veste-oblique,detail-chevet-parents,detail-chevet-compagnon,detail-chevet-repos,detail-souvenirs.
34 maillages,231234 triangles stockés,352932 théoriques après instances hors culling,23285152 octets (V2 18311684). 884+486 sondes porte/volées,83 enveloppes,2068 positions AABB zéro,17 stations,29 yeux à 1.67m. Capsule .31/1.79 quatre transitions de pied attendues .29/.2944m, identiques V2; aucun autre. 80 objets,248 paires strictes inter-lots zéro, tapis/gardes zéro. CouchesCompagnonsRepos_0 1630 contacts voulus sous et au sommet matelas, zéro au-dessus sur H/U, mesh bit-identique V2. Profil 34 primitives sans triangles nuls/petits, normales nulles/nonunités, triangles UV0 nuls; Blend portable. Coplanaire objets 230→26 dont 20 joints opposés et six micro-joints ; chevet14 opposés, table38 opposés. Les contrôles ne certifient pas l'esthétique.

## Revue avant finalisation
A/B CPU exact demandé 9 vues anciennes (detail-veste,veste,parents,compagnon,repos-haut,galerie,souvenirs,entraide,detail-carte) et 5 nouvelles macros. Revue indépendante du prévol CPU exact V3.3 : 9/9 tuples de caméras strictement identiques en A/B et cinq nouvelles macros. Coutures de veste plus cohérentes et alignées sur le torse, bord de ceinture propre et boucle lisible, silhouette confirmée en oblique. Trois chevets différenciés (lanterne/rouleau, livre/objets, tasse/livre), carte préservée avec boussole et tasse creuse à anse, coffre de souvenirs ouvert et miniature de pont : récit domestique plus lisible. Vigilance : grandes zones galerie/logis encore assez nues, possiblement nécessaires à la circulation ; jugement natif requis. Aucun croisement évident sur les vues proxy, aucune certification shader ni AAA. Planches A/B exactes cloud : ab-pair-{0..4}.jpg, new-macro-{0,1}.jpg. Contrôle native jour/soir, marche et accès E, revue macro et globale obligatoires; aucun verdict artistique anticipé. Ne compléter le verdict, métriques native et fusion qu'après résultats exacts.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `eea06775ed9c361aefe951bb0ad807f2f3fc28f517513afc6a1256a691c5262e`, plan QA `5e2fe1f1be1351910729858cd47f5d3c2c562ab0dedb75680bc377f79b215989`, revue indépendante `6af32e4c9309e1566ef60bd88a69cdd71e3f48974e776dc58dc85f82a39aff42`. Reçu de régression prospectif `03cf13b5952906ed9b48eaf363702b17b8a6e137c28f92be6f3a54263621d8b3`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Douceurs du Long Chemin E01668 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `118630a4bd410938e3f8be79086f12d37f3c6d15`. [Fiche](../atelier/001/e01668.md). GLB `4785d1705dd506883759a8c2fbfdd8bf02325a6d299617b7b39652bc8fef25e6`, plan canonique `81b9309dceb928cfcb45df293ffaa40e3f903ec748590182e45067ab9ccd0618`. Recette isolée : 714/714 contrôles, 68 nouvelles vues, 235.23 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 104/104, 0 vues | `91a9e08ef2d6899b45b4e7a2f571fe15f8bf15de7b80e43f5e0ee6355de8b3df` |
| marche | 178/178, 0 vues | `7a1e472492b4f71e53b90fa3f1ce97cd7379d098bf42a352e2fe09f0fa03a6bf` |
| jour | 216/216, 34 vues | `5aa6575d3a8fe9e180a9aca39465c8daa729beaae9561c5188ac6eeeda1f5568` |
| soir | 216/216, 34 vues | `ebe62200c916c48390ca4cc809ad2a48e33f346d5329bb00072d664332448020` |
| Régression E00177 | 222/222 | `7241e5743bc215be79fc9c6ab784f33145f13d8213001027ad2a6ffa71ac98f1` |

Douceurs du Long Chemin, atelier de confiserie/pâtisseries originales pour les voyageurs et logis patron/apprenti. Candidat v10 `b139f2d8e4cacc85c5a9294ddfb0ea173abdbdb5` branche `dot/interieurs001-metiers-32`, registre `98cef313841bf6e683ca8ce599fa4d0dad011a45`. Suite au contrôle natif v8 714/714, 68 images et refus artistique ciblé, conservation exacte des héros, lits, architecture, éclairage, parcours, pieds de vues. Ajouts registre cousu ouvert, bourse nouée, carnet fermé et tablier plié/poches/liens pour deux occupants différents ; pâte découpée étoile en cours et emporte-pièce au poste haut, repas domestique en coupelle fruits secs plutôt que biscuit vedette, cadrage palier1 maintenant vers les deux postes métier et escalier. Cinq nouveaux meshes, seul existant NappeDouces changé, aucun supprimé. V9 contact numérique du registre et bourse corrigé de +2mm ; V10 GLB identique V9. Prévol exact : 133 poses/391 statiques/69 dynamiques zéro non expliqué ; fenêtres/tapis 141 poses zéro non expliqué hors 33 contacts pieds/tapis ; suspensions 20 poses zéro non expliqué hors 482 capuchons d'ancrage ; cinq paires interlots tapis/structure zéro. 96/96 appuis semelle/centre proches, max3mm, nouveaux 0–2mm ; 25 stations capsule libres et 39 segments 1975 samples, 4 contacts rampe attendus. 25 caméras mêmes pieds y=sol+1.67m, min premier plan .7004m ; normales 36 familles/54756 triangles zéro dot négatif, 64 lots et 67999 faces, 14 075 528 octets GLB, 140936 triangles uniques et 232126 occurrences rendables hors Appuis. Revue indépendante CPU v8/v10 5/5 préfère correction ; cibles et FOV volontairement retouchés, pas preuve isolant la géométrie ni verdict natif. Aucune validation native v10 ni certification AAA présumée, aucune identité canonique ou gameplay ajouté.

GLB SHA256 `4785d1705dd506883759a8c2fbfdd8bf02325a6d299617b7b39652bc8fef25e6`, plan `669bd16b92a148d42e28722513298f110752a2179b5c6e3257491fcd08dc5f58`, Blend `a9c26f312c8e8d76e1643a3e55f8ddb4a9683d1b56c6db093cfe5e0cba027d9c`, source `f2e1add01eda5e5e3e31a0e83652bc8efa382bb9c6002a0ea4a64d9b89352b50`, fiche `f43b54bbb04aff87aed3f6ec50f1a74fb9a91659d3031659067b80515fbe86a5`. Cinq fichiers canon Git vérifiés octet pour octet contre staging local. Preuve visuelle brute et contrats exacts conservés dans `Eclaire-Aincrad-douceurs-stage`. Native Godot C/E jour/soir puis revue indépendante de tout album indispensables.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `41c9d0125ace38be5e4813b070a8b03e080caf2b0ba923a3af4a6789b7469f18`, plan QA `b2db9012e28bff6913680884902feba9b770531f5a90686dcabec375c1f82b27`, revue indépendante `d1043c3d09323b578a7d2ac5ef2aaeb9ed5f8dfb722ec98760557137c29e7dc8`. Reçu de régression prospectif `b68e847e955d60eed903d6f1eb715d5d9681ba2bfe75c7996e0e83970a6d63c2`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## La logette aux brins de saule L0224 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `c0a3f71eeb9e2e731187b997b011d6d1d84f5b60`. [Fiche](../atelier/001/l0224.md). GLB `99e769378b448a3c3a6776ea2d770ddbef27cf34710f3732a725911b7b55514f`, plan canonique `f5ddf8b0cca08beb59c64034323fa5d9a05c6226ba5190aca03d54c624f42090`. Recette isolée : 685/685 contrôles, 60 nouvelles vues, 180.77 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 71/71, 0 vues | `a97afb11aa1964c0807bb2a8773a7cd119a4b60c56644c6efed05e228db67ff7` |
| marche | 182/182, 0 vues | `490fd7a782ff6b64677f04c6badb9cb979c92193c90e2e8ad9b0ebbf36471758` |
| jour | 216/216, 30 vues | `7a6487f5d0812645ba4be4ab424af4dc0d12bdbb1196e4b259e45bc71cea919a` |
| soir | 216/216, 30 vues | `b6e3f383035b717f0946e019fe4f22c11c7a65897f1c6fcc1782963cf68edf02` |
| Régression E01668 | 178/178 | `0ebb4774946aa1e2e978e2091a431fd28017b15be698db6af25da1efb091ed1d` |

Atelier de vannerie et foyer sur deux niveaux : paniers, ouvrage inachevé, claie, brins, nattes, sièges tressés, table familiale et lit à tête tressée. V7 corrige les coins du siège et l'orientation du coffre. Géométrie véritable à brins distincts, 11 familles, 236 670 triangles, 33,8 Mo, 22/22 centres et pieds contrôlés, 12 poses statiques/31 dynamiques, zéro alerte profil, deux exceptions pied-bas et deux transitions hauteur non certifiées. 15 vues CPU jour + quatre soir relues, transformées concordantes à moins d'un micromètre, compression sans perte évaluée sans déploiement. Revue Godot jour/soir indépendante nécessaire ; finition renforcée, pas de certification AAA ni gameplay commercial.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `99ae429d1ca25392ddafb9ef4a41a02fa97a9c804adf96cb4f5ce983df12e719`, plan QA `38d8757e8b1945393d26a46c729ce86a0bd31647bfd0f19f0120464fdbfb42f5`, revue indépendante `97b7d84ebb745177bec74112f6ed8e754b99637d51ef9cce18f6118b156fd1e7`. Reçu de régression prospectif `07b713c605314d8027638246b422083aac6df350c7ea54d57d5998c33ef28dfb`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Atelier des Flotteurs de l'Aube R0004 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `956c98c86094d0d01cdae7d30df7209cab1ed286`. [Fiche](../atelier/001/r0004.md). GLB `f795fc0c02f2edda0f7618b73abf3809ed644c3b1cd729367bb04e9d4846fa91`, plan canonique `513d58a2c7197997ed419f796cba7c88e1b968c4b9cc5dd6f6f1372937581f6d`. Recette isolée : 585/585 contrôles, 60 nouvelles vues, 155.19 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 97/97, 0 vues | `a64174a25bdc9ff75b6558f08ac8c8e48d5a68f860dd92abb0efd8b3a27e020b` |
| marche | 140/140, 0 vues | `3bb48c05333c413ebf75edfba4f8e124251a0a2a124d36f8369c19c3371d30f8` |
| jour | 174/174, 30 vues | `0ee456e73504608e0bff91424c0dc650d9cbaf0c792679e3689280700c0cc66d` |
| soir | 174/174, 30 vues | `1e44721d1ea2daf1e4633c64c3a4a5a83b613920aca50b434ab6ef4c38d86496` |
| Régression L0224 | 182/182 | `1bf0f8e65527204fec062a9b0301109f87733cc8f391ff568762993cf209b320` |

Atelier de cannes et flotteurs de rive, foyer et accessoires originaux, deux niveaux. Cinq comparaisons CPU aveugles favorisent la version finale, corrections ciblées de contacts intra-maillage (fiche 77mm→1, oreillers9→1, pains−9→1), 119/119 contacts, 13 suspensions zéro traversée inexpliquée, 155 poses/363 statiques/154 dynamiques zéro non expliqué, 160 étendu idem, 28 repères/22 macros zéro, 76 079 triangles de 28 familles sans défaut de normales. Dédoublonnage des séries sans perte d'objets, rendu natif jour/soir et avis indépendant requis ; aucun gameplay de pêche ni lieu canonique.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `c9c435e76332f9791ec89e0f901bf6be2350adbcbff6d404b5829f504952eddd`, plan QA `a578163c638d6b536155f72a992f32b4a07d8f6cc1f62c357f35d9ad05db61ce`, revue indépendante `513ad432d8769452764ece11c001a4621c7b38ec32c581ca6a1a6b49e1256d7c`. Reçu de régression prospectif `7f6243954ec28117d587f1e75027d2b39a29c2142f3c7b8ef5c1a19de696a4fb`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Cabinet des loupes de cuivre L0005 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `faf91ed78e7e37e9280cb6b4d5d15014416c8a03`. [Fiche](../atelier/001/l0005.md). GLB `b1f2ca4129e75370938c7f4a9d87f09bf5d3a2048e2166e5edf8cce539b01cdf`, plan canonique `bdcaa3b945137a19fc689dbdf04e663f5600d3d02231db394750d4f434d297da`. Recette isolée : 879/879 contrôles, 70 nouvelles vues, 240.37 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 87/87, 0 vues | `7c77a13e1b2d362217ce5bd0f6e1f0a569ca1e803dad11c9fe88493213f8e539` |
| marche | 238/238, 0 vues | `02577d9a331213745e5aeb6c2222d405cd32cbffc8fe7f5870cea1b81bb29a4d` |
| jour | 277/277, 35 vues | `84718ab396f2257095dad595535b172b471abf21c86c0c27cc00e1318d5749b9` |
| soir | 277/277, 35 vues | `9094ad4389e7297ed86a26f30627d45b205debeda3e4d04238c8f10a4bfc3699` |
| Régression R0004 | 140/140 | `469955dbd3cb4ed87f88f9fac61d00d5bcd0dc83ffbd590c03cf13728c6902ef` |

L0005, boutique/atelier d'optique et logements maître/apprenti, invention non canonique dans Logette5 sur trois niveaux. Candidat d'assistance V2 `1f6daad50ca7c2aa6ddb84c5af143052d2d47e44`, repris en fast-forward vérifié sur branche propriétaire `dot/interieurs001-artisan-35-l0005`, registre candidat `87383dc73df6dc4aae3137ae376170f14b47a45a`. Fiche `docs/atelier/001/l0005.md` SHA-256 `1d5c446afe5bd6ef714feb9af4bc81303ad10e7b33c92bfd0a4ff5207a3a6c2d`, recette `a44c498eceadec3120a6805d8f19527bc02a5b7025664352adaeeed91fe9a7a9`.

V1 `5c300d9a378cb097bd454f1e0007632d0d97a0b3` : 879/879, 70 images, 240,37 m, refus artistique ciblé (avis SHA `7836bc9bf01afc6f53c4bd4a1a066baf53d917bb7ec715f20cca28a4b53a884a`). V2 assistance maison_residentielle : deux vraies cavités gobelets (5 rayons centre +/-1cm ; fond .639 et .979, V1 disque supérieur .78/1.13), coffres/chevets individuels (maître lettre, étui, journal, linge à spirale ; apprenti monture vide, croquis et tasse), repas partagé portions/pain/cuillères. Jonction mur-plafond supérieure vide 58mm -> recouvrement local voulu 5mm (11 rayons miss→11 hit). Arrivée tournée vers table de loupe, yaw 1.426739448 rad. Tous héros, deux lits, fenêtres, trajets, stations, escaliers, seuil, lumières et vues d'auteur inchangés. Le verre reste opaque stylisé historique, aucune promesse refraction.

GLB `b1f2ca4129e75370938c7f4a9d87f09bf5d3a2048e2166e5edf8cce539b01cdf`, plan `c9c8c64763bcb3a71ff3d48550049953843b6514a9dfb140d18d29222f3b1dee`, Blend `c25db83c7116605cf07d5fd3314e9a66361d288510f7c0a8022d036d46707a7b`, 38 meshes 114560 faces 24,076 MB ; 30/38 payloads exacts. Contrôle Blender 336 sondes, profils et source propres, quatre transitions pied volées déjà présentes (V1 technique), aucun nouveau défaut route détecté. 55 objets 74 paires : 571 traversées dans mêmes 8 paires d'appliques ancrées historiques, strictement identiques avant/après, aucune nouvelle paire ou traversée ; périmètre volontairement large. 4 paires tapis, suspensions, volées zéro. A/B indépendante inventaire 16 CPU exactes (7 caméras identiques, arrivée différente autorisée), 116.799s /117.609s : distinction usages confirmée, tasse ouverte, repas, ligne lumière disparue, rôle lisible. Archive A/B SHA `a2e0f741a8896e6f5e5c58d2b5c8d768a488a95fde041b3da7679bdca155d908` (Library, disponible auprès de l'agent inventaire). Données géométriques indépendantes corroborées. Aucun verdict technique/artistique natif V2 pré-affirmé ; rejouer jour/soir et revue rapprochée avant publication.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `6588cc43a32672a5e080b31b2d70e72204f40bd137546af9b0bf62f0562b4311`, plan QA `a7dab5dd2714f2061b6501f2065a66fa25702b5ad2641ba466940df880e098be`, revue indépendante `d9fa0624267970aea61112a92179a69d1e0edf2934a21b91e0ae7e97a1f4caf0`. Reçu de régression prospectif `b2e2f729b4a8001066b42678f41a93e273355f858314c4951d8e339fd310a792`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Atelier des marionnettes de récit R0003 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `c1a95ae14cf6717b7394ebb008fdc5db88b81ff5`. [Fiche](../atelier/001/r0003.md). GLB `cad9475c95858b48f46a6ba320f994e8597bb554dd59fb3c21a598db9d3fb9d1`, plan canonique `7b0330b397967b178786e698996dcdd537120701a1c14e6afc1caef2a9e531f1`. Recette isolée : 860/860 contrôles, 70 nouvelles vues, 333.69 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 92/92, 0 vues | `ec5bae88d909ed5037c0e55ea4e4cededa2ff297ac28f2f42d1f7622af61e856` |
| marche | 230/230, 0 vues | `4a89b18ba009164821257fad2fe7f664dc0e7e58b5b8dff867162250a703b4b2` |
| jour | 269/269, 35 vues | `9ffdb6516b943233a56ec82e20b4166381597f85f7638604b72b013f6bf9ea8c` |
| soir | 269/269, 35 vues | `386379b9f93816fc211d4ffcf83c7bcc32f415438343960bbfadf39d52654bbe` |
| Régression L0005 | 238/238 | `9b7998770b67fad7e45d1d2e8887eaec66cb1d145d9fa607b988c8cedc02d3af` |

R0003, Atelier des marionnettes de récit, invention non canonique étage 001 deux niveaux : réception, théâtre privé, personnages/renard/oiseau originaux, coulisses/atelier, logis conteur. V1 `90e1691e68a711e1f5b5bc199c03af6903e99e5a` : native 850/850, 68 images, 333,69m, refus artistique secondaire SHA `3cb75cae8e03b1d4207f95918a8b8d32751d00697cd9ccd3ed966de3e1882eda`. V2 : gobelet de lecture creux, script ouvert relié/pages courbes, dessin abstrait, encrier et plume ; cage de lampe/carnet souvenir, linge roulé et boîte sur coffre ; montage haut d'une croix de manipulation démontée, fil relié à bobine, joints et petit outil, affiche scénario montagne/lune. 26/30 payloads anciens byte-identiques (héroïques théâtre, rideaux, personnages/fil, bancs, lit/drapés, architecture). Les nouveaux meubles sont ciblés : Appuis_0 +13cm coffre, SerieChevetConteur, SerieCoffreConteur, SerieSalonConteur modifiés, SerieAfficheScenario et SerieEtabliPreparation nouvelles séparées des exemplaires historiques du rez. Parcours, stations, murs, lumière, seuil, anciennes vues conservés ; nouvelle vue macro montage_detail produite par recette, même position que finition, 47/77 focus établi.

Candidat distant `b40ecdc1daa55746491ef2972d2cf3410a09050d` (`dot/interieurs001-artisan-34-r0003`), registry candidat `52edaeb1777965530c2bd492b28386da9ad26137`. Fiche `docs/atelier/001/r0003.md` SHA `04aedc66994233fb0f4b01948e90ea89c3f1a15d3794762f65329cbba7e345c5`, source `93c690e6fd4a5e88388dfc46ecd873c2aed61b8d0bbd11469555ff134b9a329e`, GLB `cad9475c95858b48f46a6ba320f994e8597bb554dd59fb3c21a598db9d3fb9d1`, plan `cb511c2669e6b04745d411c60a1f0f75c4de254999fc34e3e713f50352882e52`, Blend `8e972eb98e5b02ef8531f511e2873f15c7376c08753959c9d8d78d7df6150459`. 32 meshes,133241 faces,27.96MB. 231 sondes,64 segments/45 points sans rectangle, 2 alertes au pied de la volée (~.071m), historiques et à vérifier à nouveau nativement ; 18 poses/55 paires+5 racines zéro traversée stricte. 17 dimensions comparées sans alerte, lint et aiguilles zéro. 26 anciennes vues ×77 rayons, macro montage 77/77, min1.042m, centre1.856m. 14 poses calculées max5.72e-8m et dégagement haut155mm. Cavité exact 5 rayons centre +/-1cm V1 1.0700m→V2 .9470–.9493m, rapport SHA `8c5168559ec4dc465a6e89c576dab2207bebe280c419fd7a50a0cee53671a672`. 7 proxies CPU relus, chapeau d'applique et pièces latéralement assemblées alertent diagnostic vertical, pas preuve de flottement ; la qualité des silhouettes et appuis est à juger nativement. Aucun verdict technique/artistique V2 anticipé, contrôle natif jour/soir, marche et macros requis.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `c8653904f6ba7121a39f735724dd9a798e62fb8c9fb036ace5e6605ccb9b0c32`, plan QA `f3abfa9f6a498d89c035b9e55d9a7df8f41657443728c0e694efee9a63ef21b5`, revue indépendante `f7a2205b4075aa043b15fdce5c12eafcb3c1d66c5714f6402799c485a09c2176`. Reçu de régression prospectif `43133ad5e1dac08e8087a627db40d3f74a290d700d69805af26f69b900cb5b71`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logette des visages et miniatures L0006 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `0a2a82b4b143711f0a32e7f89cf85f742cb40276`. [Fiche](../atelier/001/l0006.md). GLB `86581939151e728456b8ba69f99dd1a52c1d2a64fd3ba65bb36ee966418e8911`, plan canonique `e63929da1437a86d28150996615af43b4d99ed4d724d60d84a2f60b49951eb43`. Recette isolée : 583/583 contrôles, 52 nouvelles vues, 185.53 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 79/79, 0 vues | `87513427a63f0d8f5b7b095c68bbc54951d72ec5894e217c9a371529264655ec` |
| marche | 148/148, 0 vues | `dd3d24cd25bf48af16679e1800556f2d876384fdd7e3de34fc09bb372b969163` |
| jour | 178/178, 26 vues | `db0e10963a17c1b243cfbde5466bd3047dd6fff097511a6b4548b055b81cec6d` |
| soir | 178/178, 26 vues | `edfff0958ced565dc80b44d2c82c4d0d02817ae7b24d106a9143847da1ad0b16` |
| Régression R0003 | 230/230 | `eec87e9bde37ab425765eb1e8166890db60a38711b00ed8e5dc05e309a1d8044` |

Logette des visages et miniatures, reprise V8 après refus artistique ciblé V6 (583/583,52/52,185.53m). Hero portrait, paysage, pigments, miniatures, séchoir et repas conservés, accès/carte/architecture/route et vues identiques. Deux lits différents : familial noyer indigo rayures et tête pleine, apprenti caisse à tiroirs, barreaux et textile roux, oreillers galbés couture ; chevet carnet d'étude personnel et tablier plié remplace bol pigments ; commode lettre scellée et coffret remplace troisième palette. Portrait mural bleu crénelé en native V6, série distincte densifiée face (110×124 vs44×57 et 27594 vs5330 triangles), sans changer héros ou autres panneaux. V7 défaut visuel quilt traversait matelas : V8 y≥.716 sur emprise du matelas haut .700, retombées seulement dehors, 2 lits CPU V8 sans trou. Parité accessors V6→V8 : seulement 2 meshes lits changés, 3 ajoutés, 1 retiré (bol haut), tous autres inchangés. Plan seule clé series, route/appuis/repères/vues identiques. 37 poses/132 statiques/2 dynamiques zéro, extension 66 poses/26 statiques/4 dynamiques zéro, 11 suspensions/50 statiques/354 capuchons attendus zéro inexpliqué. 12/12 supports ≤2.001mm, 24 stations/31 segments/1335 échantillons, 4 contacts rampe attendus, 17 macros sans warning, min caméra .9747m, 26 familles/141818 triangles normales zéro dot négatif, 5 profils modifiés aires/UV/normal zéro. 70 lots 134880 faces, GLB 27 002 440 octets, 270618 triangles uniques, 294078 occurrences rendables hors Appuis. CPU comparaison aveugle 5/5 préfère V8, incluant zoom portrait diagnostic même pied/target hors plan, pas verdict natif ni certification AAA. Nouveau contrôle Godot intégral jour/soir et revue indépendante obligatoires.

SHA V8 GLB86581939151e728456b8ba69f99dd1a52c1d2a64fd3ba65bb36ee966418e8911, plan d3735e1791cd07da56cc63ea42772dabc1a518824e4c2a099fa5c19e244e1b9f, Blend6937733f8886e970c41d97c07b0e141cc1246121c3f9cd1f403cf49afb2461d8, source149eaa466853e169ae17267eb0821ca68cb53b177784c476088b186fe58d15b9, fiche8972a668e8dc2dba834f8791c02e62115901237664ae1091ba992493ce16ea6c. Candidat précédent c546c71414028185f39730aeeedc41cdb628d781, candidat V8 poussé 62d4d3dd301815f9eb88b5ae1b3a5c4684330ba6, ref distante dot/interieurs001-metiers-35 vérifiée, registre 387126e9d53450602f67679e28cb4e2176e23039; cinq fichiers Git exacts contre staging, aucune fusion main ni validation native anticipée.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `9d95d6f40468c01503a648409e9a8d10e373c4e376a7f935b83b6bc6ac5816f3`, plan QA `a38fd5c87adaecaaf8dc5e94bea30232c8578f62ed6b7186841bd53a9bcd27e2`, revue indépendante `dd45ebc07c4a5a514b8d4c22ce06c51ac98e9d689e0eb520db6d643fe12a5de6`. Reçu de régression prospectif `c7de4a0f8b315f0dc4ea829a7e4b139ab627cb6ad26d1e8bef38c6ab8812b12e`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des collectionneurs des sentiers E00191 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `239c7debeacdddbd9f38e33912c716409000e950`. [Fiche](../atelier/001/e00191.md). GLB `1d130932b04ffadd2e453f5c907696b653fc1ba878a1054b617a7fade2a0f715`, plan canonique `77ff98a5294751d8b7814bc32fd4261c72818b3148349c98a8c40946d82d2eec`. Recette isolée : 667/667 contrôles, 54 nouvelles vues, 163.99 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 65/65, 0 vues | `317aae0822979449a1f2a1a6650e4265b2a7eed17a782f6c3455e4d3f7ca56ea` |
| marche | 180/180, 0 vues | `9b3f4c850e899de834ec318f036045f0d4a63141ad65e89dacdf4410e4d792ec` |
| jour | 211/211, 27 vues | `43720bb99c0fe6f979ffdecfcd15a1e7c195b3a378c6f3571b11a437e4617127` |
| soir | 211/211, 27 vues | `ba23f211d42ea25f72cddbf1151e9210102b4e88482f768c0acc3c20c9442d47` |
| Régression L0006 | 148/148 | `0415d57a20dcd562e3845291663fd3519f52e9987e36353554b1477489348610` |

E00191, Maison des collectionneurs des sentiers, invention non canonique étage 001 (Cite10 deux niveaux), famille naturalistes sans commerce : table cristaux, ammonite, coquille, carnet d'expédition, empreinte végétale, rangement/sacs et logis haut. Pré-revue CPU indépendante du V1 `47fb2f8b76406c64cb125536b9aa5f8ed4be82e4` SHA `ee3a606f94d22bd3a4b1002cea379646324f36bf3e1ab3508c76cbffcf253f54` favorable aux héros et usages, inconfort ciblé seulement sur deux carnets trop simples et repas vide, pas refus natif. V2 retouche préventive : carnet fermé cuir à tranche/pages/fermoir pour table, carnet indigo avec feuille gravée, marque de lecture pour chevet ; portions distinctes dans bols creux sous lèvre et cuillère. 24/26 payloads byte-identiques ; table et chevet seuls modifiés, plan bit-identique, tous héros, collection, trajet, Appuis, architecture, éclairages, lits, vues inchangés.

Candidat distant `a204b62660f7553fcc713dca5bc071530c8a4702` (`dot/interieurs001-artisan-36-e00191`), registre candidat `9b879bd78d6ff656902b412298a25735cbe11d6f`. Fiche `docs/atelier/001/e00191.md` SHA `ac4f5b62ae9c40c53c911ef92bd5852fee8ee5a145d08448fa87329dd908bddd`, source `990efbaa18b1023d017e57ae6e15b6ac7ecd7516d7fe690578692c20cb495742`, GLB `1d130932b04ffadd2e453f5c907696b653fc1ba878a1054b617a7fade2a0f715`, plan `bf5e3b311d6cd1db8b3dc69bb8e4deff86c0064ab144b929cac4f2bda48fdba4`, Blend `597ee63fcca12d435cadf35f5fb2fb151ef72429df25ab83d981bce1ef7fb4dc`. 26 meshes64778faces13.441MB,174 sondes, deux alertes pied .0649 historiques Appuis exact,32 strict11poses +3 racines zéro, 10 dimensions0, lint/aiguilles0, diagnostic deux cadrages 77/77 min.707/1.316m, deux pieds carnets exacts .945/.755m. Diagnostic vertical repère les supports internes des bols et assemblages historiques, pas preuve de flottement, quatre A/B CPU mêmes caméras montrent pages/fermoir, feuille, portions et cuillère, aucun nouveau défaut manifeste. Pas de QA native accomplie ; première recette réelle E, collisions/marche et cartes, matières et revue art jour/soir requise avant publication.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `cb2ced2b97c65f774a37903c891b3909db05ff065527c073d16babffe65e5f83`, plan QA `1c6d7326cfaf187938ab723cdfe0785e6059b8674cd0e778c80a7f329e4bc7ae`, revue indépendante `61c8091f4afe96bbfe625c426d10369d0b3d6c32a88ecaf751e862b3cf71a19b`. Reçu de régression prospectif `6deec71b6da5c1a309a52e32d96116be1d881b16988fb9f5f85882895bfbff13`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Foyer des relèves E00189 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `1a381c551edd467c89c9f3a66ef1308aca9e8a9e`. [Fiche](../atelier/interieurs-001-e00189.md). GLB `dab6971b562c09b6103e19d904bd0b327f6477d584b6699c627d8af662cf53c7`, plan canonique `63dbd86f34204517f44a6b370ba93ab82de3f9f097bd44182ee2aa5fd8114b21`. Recette isolée : 724/724 contrôles, 68 nouvelles vues, 236.40 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 96/96, 0 vues | `ab2b1202d1ee88f42c36a3a83e16476c6831e88c16843ce1ef41c573871913da` |
| marche | 184/184, 0 vues | `0f22ca566531f18190c55a05719cd2aa90841ef3088c25bcee629d774a535bc8` |
| jour | 222/222, 34 vues | `b43804f2880525969b668ae37444ccbd474d12809a9b752843280a816ba5f346` |
| soir | 222/222, 34 vues | `81cd9f19ed07e9b377a07d561d1b92442f2cbe45512cb18a47579c48c03adf95` |
| Régression E00191 | 180/180 | `047a312315d56ef8de8132a49dc90922f26608006d1b2f87856b96235afa53b5` |

# E00189 - Foyer des relèves, candidat V7

## Identité et preuve antérieure
Cite0 porte 100189, foyer de guilde de trois guides original non canonique. Tableau des relèves, sacs, journal/cloche et boussole, repas partagé et trois couchages distincts. Aucune mécanique de guilde livrée. V6 candidat d568e1a781a349903f99d7c1acf60cfab120c2cf, GLB c273153efa9f9e71970b066e08371a038a071e1958d50dc1a4f2c1090b1d9ec6. Pré-revue 14 vues CPU indépendante : rôle arrivant à l'aveugle perçu comme préparation d'orientation (panneau vert tripartite, symboles, objets suspendus, rouleaux et étagère), non explicitement foyer/relais sur seule entrée. Exploration et macros rendent rôle cohérent. Deuxième revue indépendante 8 vues SHA9e4fc35300394fd9dcb6172f5382ada5184298bdc1babbd4899bd897f4accd9 : meubles, sacs, repas, couchages et héros favorables. Macro detail-tours cadrant crochet vide, plaque et billet tronqués ; detail-malle simple lin rectangulaire et trois paquets est trop identiques. Lustre textile potentiellement proxy ; aucun verdict shader ni AAA, pas de refus natif démontré.

## Artefacts V7 exacts
- Auteur branche dot/interieurs001-residentiel-39, candidat 891c5962f667f22cee798052473e05d9847c01e1, registre 8508d5eefbb43e3169e9a76a7e0537584a87b21c.
- GLB jeu/art/interieurs_001/e00189.glb SHA256 dab6971b562c09b6103e19d904bd0b327f6477d584b6699c627d8af662cf53c7.
- Plan jeu/monde/interieurs_001_additions/e00189.json SHA256 49b23bfa1bd333df21e3893eb411e4a28936178bb87531fb24da9fdfedc5ee90.
- Blend sources/plateau/E00189.blend SHA256 019d7b23cd7f0a27ea2dce966b262692167493b3b6ae1f86037e41237a6048de.
- Recette outils/plateau/interieur_e00189.py ; [fiche exacte](https://github.com/goldaj/aincrad/blob/891c5962f667f22cee798052473e05d9847c01e1/docs/atelier/interieurs-001-e00189.md).

## Retouches et précontrôles auteur
Malle ouest : vrai tissu plié à trois couches, retour et ourlets, médaille souvenir gravée. Est : rouleau spiralé et pliage distincts, sachet souple noué. Tous héro, lits, repas, appuis, route, stations, objets/series, lumière exacts. 25/26 meshes identiques (accessors et indices), seul MallesIndividuellesReleves_0 changé ; ses 1248 triangles du casier départ rez exacts. Plan diff une seule vue detail-tours, oeil (-4.65,1.67,-3.84), cible (-6.04,2.13,-3.84), FOV48°. Frustum du volume de plaque soleil + jeton occupé 2/8 coins V6 → 8/8 V7, NDC extents x ±.330 y[-.531,.611], aucune preuve d'occlusion sur ce test. Aucune modification du shader ou des autres poses.
26 meshes, 63157 faces,129359 triangles stockés,137771 théoriques hors culling,13068124 octets GLB (+8.15% vs V6) ; LOD couche textile inférieure 12×12, supérieure 20×18 vs essai 134191 tris/13560992 octets. 204+237 sondes portes/volées,45 enveloppes,1289 points AABB zéro,15 stations,26 yeux ; capsule .31/1.79 deux contacts attendus pieds volée .2793 identiques, aucun autre. 42 objets,78 interlots stricts zéro, tapis/gardes zéro. Lits bit-exacts aux 310 contacts textile-bois en dessous/au sommet du matelas, zéro au-dessus du seuil H+.7575 V6. Profil 26 meshes sans triangles nuls/petits, normales nulles/nonunités, UV0 nuls. Blend portable. Coplanaire seul lot modifié 0→52 diagnostics, joints opposés et support médaille, 26 de même orientation microjoints tissu aire nonunion6.69e-5 m² ; pas d'artefact démontré, macro native à vérifier.

## Revue avant finalisation
A/B CPU indépendant demandé pour detail-malle/detail-lit-est/detail-lit-ouest aux poses exactes, et detail-tours recadré. A/B indépendant 8 rendus CPU exacts : V7 malle ouest tissu couches/ourlets et médaille ronde visibles ; est rouleau spiralé, linge plié et sachet noué distincts. Lits et silhouettes privées conservés. Detail-tours nouveau montre soleil entier, jeton occupé et compas voisin, plutôt que crochet vide et plaques coupées. Parité indépendante 25/26 meshes, 1248 triangles du casier rez exacts, plaque seule 0/8→8/8 coins et plaque+jeton 2/8→8/8. Pas de rainure noire/z-fighting évident sur ces macros proxy neutre, résolution/shader insuffisants pour réfuter les microjoints. Visuel favorable, revue native obligatoire. Archive compacte des planches A/B et diagnostics exacts SHA b3aaf090f65ec7b10b9b67aa93176edaf1700a44321d722e718d5040a14c748b. Contrôle native jour/soir, marche et accès E, revue macro et globale obligatoires; aucun verdict artistique anticipé. Ne compléter le verdict, métriques natives et fusion qu'après résultats exacts.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `537d05d3fceeeb889cc03925f5dbf8304fd00c2de50e9560c7cf7ecb8d0a1b85`, plan QA `5f023c4629d20c6905b78d16b8b93b039bf3dcc10d2aab08e555c023baa13422`, revue indépendante `a9c0e61790fe78b92d767792ad606a34c946c6fe2c2b08d68aa607c3453e09e9`. Reçu de régression prospectif `496f211e8f8d364702cd80ccc4150e2b2ff733bca5683a7232fb30f8539aff71`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Le foyer des rondes de nuit E00069 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `d73521849a0114ca48f3aa43d64af7fba21bb619`. [Fiche](../atelier/001/e00069.md). GLB `69e5ac8623bfb7b0286c5a3a59e8b495a01471b003542e6fb0097d86a1591107`, plan canonique `f09ab26f28f88c55cbc478efc0e22521f9c55d66e82c8e9577ec2bf4436c4703`. Recette isolée : 776/776 contrôles, 76 nouvelles vues, 172.80 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 92/92, 0 vues | `ec5bae88d909ed5037c0e55ea4e4cededa2ff297ac28f2f42d1f7622af61e856` |
| marche | 200/200, 0 vues | `0ab321108fe35c3a5cb33681d21e44a0b8d011c0754ee02c80246d7a95e7b873` |
| jour | 242/242, 38 vues | `44daebb0ef391de3d4a910299845f82e45d95563c39c26dfaabeac12ef3af5cd` |
| soir | 242/242, 38 vues | `0026fbd38a16a0de9ecd94aabd05f353d803a81457f402e9c775efcf327e21df` |
| Régression E00189 | 184/184 | `42f26e06d0bc6ec98e463d87fbfb5d338ba8884518c207e51663fad7824d7203` |

# E00069 V8 — le foyer des rondes de nuit

Candidat original non canonique : foyer d'un allumeur de lanternes, deux
niveaux Cite0. Vestiaire manteau, bottes, lanterne, carnet, repas et repos diurne.
V7 technique passée mais refus artistique ciblé sur vestiaire : cintre flottant,
patte lanterne non ancrée et manteau sans dos. Les corrections V7 d'armoire
et supports rideau sont conservées.

V8 propriétaire exact ae659fa84aeffa6558fddb6f63f9573baf3b0817, parent direct
V7 3c6e82cac951c04e31162f3adf2e30a3e5f9f67e, branche
dot/interieurs001-rondes-de-nuit-e00069, registre candidat
b9f89b069738057b3c0332f787786164abd51bb3. Quatre fichiers changés seulement.

GLB69e5ac8623bfb7b0286c5a3a59e8b495a01471b003542e6fb0097d86a1591107 ;
plan e87d88cf3d83adfa1b49e058a7f042983238e2e2070e87b306d8cdf2cf5d8a62
(strictement identique V7) ; recette
69e0083784dd83687cc981089c134d3b8354d3a260adff3c3605ace3422cad25 ;
Blend b783aa3357995eb24a86e4ebfffbf4283d5f4c07676cc2a4cbba089b7927b1f2 ;
fiche 2fc4b87964226cdf5defce1ae1b0624c731dc31972abd4d720d1984e67a6171b.

Dos plissé raccordé aux bords et épaules des deux devants, ouverture frontale
et col préservés. Crochet de cintre engagé dans traverse et cintre, bras
de lanterne engagé dans montant avec flasque, liaison du crochet à poignée.
27/28 maillages exacts (incl. Appuis), nœuds et matériaux exacts ; 14 808/14 808
triangles orientés et attributs antérieurs conservés dans le vestiaire, +2 936.
Composante textile soudée 3 980 triangles. 7 paires d'engagements volontaires,
70/70 rayons internes ; 18/18 rayons dans fente rencontrent le dos. Réexport
Blender4.3.2 exact. Aiguilles zéro, triangle dégénéré zéro. Coplanaire 12
same-facing à x=.825 (0,00098405m² non-union) caps tige/flasque enfouis
dans montant (20 mm), contacts de couture opposés intentionnels.

A/B CPU 3 vues communes 6 PNG exacts ; relecture indépendante favorable,
cintre et patte visibles ancrés, dos visible, no new convincing issue.
Pas de validation native ni certification AAA. ZIP preuves/source
libfile_78562c3fb8f081919393ebb3b65fabfc SHA256
60281c1da05e63e562b9123f35fba40a06860cc8d95d4abd671aac7d56b45933 ;
staging Eclaire-Aincrad-E69-v8-transfer/unpack.

Validation native complète de la V8 exacte nécessaire (collisions, E,
carte/niveaux, marche, jour/soir, macro et avis indépendant), puis fusion
main seulement si favorable. Aucun changement de plan et aucun autre chantier.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `434ad483beee8e649df3f952097aaa6cf6cd8f474395cb43f0418b119c22bf0e`, plan QA `7a325786564dd71c16d5191a30885431b18885834d71b75be6562e3b458ec04c`, revue indépendante `ecb2add6c4f2117e505319c1863655255dfc139b35f0367ae643bd455d456b01`. Reçu de régression prospectif `47c78d44d6e9ea35e8d2724370d75f540f1054b54486502c750d34fb1c1b62b2`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison du premier soir E00188 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `175e888c43c6bb50fbd893ef5a45f6559e4818ba`. [Fiche](../atelier/interieurs-001-e00188.md). GLB `c82478e8d9b66950657f543ce0a8b550a79b37afb0d015a231e9dc64810fbb8d`, plan canonique `286a43d1e9ad125a9c2f10a4d4534ac7578a131805c029533b0f74479f283333`. Recette isolée : 850/850 contrôles, 72 nouvelles vues, 292.25 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 104/104, 0 vues | `91a9e08ef2d6899b45b4e7a2f571fe15f8bf15de7b80e43f5e0ee6355de8b3df` |
| marche | 222/222, 0 vues | `6ba3bb152bf5059aedf4b00cdf0677d02e06670340ffccb5bb2456cc6a200a7a` |
| jour | 262/262, 36 vues | `bb091dad8590075686a6301030f27762e9f390eb67017de69b5dfe8d2d8baedc` |
| soir | 262/262, 36 vues | `85edd96670bece5ed027e33c1248c48144b5eec57e84043e650df3fb41a8fe83` |
| Régression E00069 | 200/200 | `f581686fcb25f048decf6c092bba1621b58d8faea5afb19240c5e65a2de931fb` |

# E00188 — Maison du premier soir, candidat V4

## Identité et portée
Adresse Cite8, entrée 100188, coque vérifiée 17.074488822 × 11.378758609 m, deux niveaux. Foyer d'occupants qui emménagent : caisses ouvertes, poteries, rouleau de tapis à moitié étalé, étagère en montage, repas provisoire et chambres à deux états (lit monté et matelas provisoire avec montants encore séparés). Invention originale non canonique, sans nouvelle mécanique de quête.

## Artefacts épinglés
- Branche auteur `dot/interieurs001-residentiel-40`, commit candidat distant `1800c906ecaa08d95d3fc2efcc16dc1ec202b623`, registre candidate `728843ded99678490ab6d9751e9662774b655158`.
- GLB `jeu/art/interieurs_001/e00188.glb`, SHA256 `c82478e8d9b66950657f543ce0a8b550a79b37afb0d015a231e9dc64810fbb8d`.
- Plan `jeu/monde/interieurs_001_additions/e00188.json`, SHA256 `61b98373127655dd55ba823296f46b96e996b371d52ddb70a16561824ff97810`.
- Source `sources/plateau/E00188.blend`, SHA256 `65a342eba81ef9abd035a61d6f1823a18d04001ba3a513d006e7f76741e70c22`.
- Recette `outils/plateau/interieur_e00188.py`; fiche candidate `docs/atelier/interieurs-001-e00188.md`. [Fiche exacte](https://github.com/goldaj/aincrad/blob/1800c906ecaa08d95d3fc2efcc16dc1ec202b623/docs/atelier/interieurs-001-e00188.md).

## Précontrôles auteur (pas validation native)
27 maillages, 181536 triangles stockés, 189502 triangles théoriques après instances hors culling, 18364536 octets. 25 fenêtres, 23 marches, 204+237 sondes portes/volée, 45 enveloppes, 1603 positions AABB, 17 repères et 28 positions caméra à 1.67m dont 11 macros. Capsule .31/1.79 : aucun défaut autre que deux contacts aux pieds de volée (.2824m, cas à confirmer en marche native). 43 objets,94 paires strictes inter-lots zéro. 194 contacts textile/bois sous ou au sommet du matelas, zéro au-dessus du seuil H+.7575m. Profil aucune dégénérescence, normal non unit, UV0 triangle nul. Blend portable. Composition ne signale aucun mur >3m nu, quatre diagnostics sur circulation volontaire.

Contrôle coplanarités V3→V4 sur dix lots : caisse36→0, étagère49→9 (dessous appuis), assises12→0, commode4→0, lit22→10 (faces opposées support matelas posé sur tapis). Autres alertes documentées sur jonctions physiques et sous-face. Rouleaux et coffre détaillés, formes et matière générées, pas de modèle externe. Diminution du poids maillage 196320→181536 tris V1→V4. Pas de certification esthétique automatique.

## Revue avant finalisation
Prévol CPU indépendant demandé sur pin exact : arrivée à l'aveugle avant titre et deux indices, détail caisses, tapis, sac, montage, repas, souvenirs, linge, lit, matelas, montants, coffre, galerie. Résultat CPU exact: 13 vues relues. À l'aveugle avant titre: conditionnement/déménagement/préparation de caisses ou dépôt de voyage. Indices: caisses ouvertes au premier plan avec poignées/étiquettes et objets empaquetés; planches/cadre vertical et coffre/rangement arrière. Interprétation première installation domestique non immédiate en seule arrivée, exploration clarifie matelas au sol/montants, meuble en montage, vaisselle/linge et repas. Sac facetté et linge plié simple dans proxy, aucun noir/clip apparent. Aucun verdict esthétique ou shaders natif. Contrôle native jour/soir, marche et accès E aller-retour, carte distincte, revue macro et globale obligatoires avant intégration. Ne compléter le verdict, les métriques et la fusion qu'après résultats exacts. Aucun PASS native préaffirmé.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `75d97274b31f90e4b406c87e230b52ce344e59ba3623d24900a41fcb23cc5479`, plan QA `fddfab68fbfd974099b34714e604ccab0ed4f806f77c1e9cd3881f63219e1f46`, revue indépendante `159592b39d398cd06a2c2c8a1ae991504bee093b874e92431955b6ca2ba7c504`. Reçu de régression prospectif `d9284df078a36058d8e425574f59e3ba342cdf5ed3deec26dc66026fbabfa88f`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Relais des messagers E00237 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `7b98f547026381e20c52f1ed75a371af43f9c246`. [Fiche](../atelier/001/e00237.md). GLB `65882bf8b06021f6bac9e8e2125ce8a7ae0c4bc83990776024eb5fdec9000358`, plan canonique `f672348a20a83a85231fb6a379b6dd1dcb9327d847073e6822d3777159348955`. Recette isolée : 865/865 contrôles, 74 nouvelles vues, 300.74 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 93/93, 0 vues | `a74eed72505bea8bc47f5cb976ca3d36a10da461ac13c275f639b7582dec0180` |
| marche | 230/230, 0 vues | `44e71dff4f7157d0c4b6f5d044942a6fbe490491001c5f756d93c5cd33059a0b` |
| jour | 271/271, 37 vues | `b4ff04ccf22988a0f8a1290227c4386c6c3af00461aeba9f17af20aca7d6d51d` |
| soir | 271/271, 37 vues | `748761d1d383a830c6905d9d7e0d0916943bcab7794625f269960b08d1a70c34` |
| Régression E00188 | 222/222 | `8ac56b77eeea318aec2bcda6f165816d7da7c905e300fa9d1968590108144ed2` |

# E00237 — Prévol auteur V5 (avant recette native)

- Candidat distant 09f2065409092fba4a4602abd320688d8eeaa156, dot/interieurs001-artisan-39-e00237, registre candidate 93d9af15e7ce1cdbe3d54086d901595d25f7becb ; réservation antérieure f7fc8aefa62af7891886ea8591750a2ebbd3be61.
- ID100237 Cite2 relais fictif courrier et colombier décoratif non canonique, logement gardien à l'étage cloisonné. Orientation accueil vers pupitre réel. Aucune modification façade, moteur, lieu iconique ni gameplay.
- GLB 78bfc06e1d691134d790e8ece7edaad42253125acd40eb73544d978593cd4d02 ; plan 8bc7abce1856d313731309b4a6bf567a6dc2a81f9adf091c3cb15a057b9f2072 ; Blend b345f8f768416f386cf011a16a2467549acd13e68582710d818d66a9213757bf. Recette outils/plateau/interieur_e00237.py ; fiche docs/atelier/001/e00237.md ; cinq fichiers seuls.
- 33 maillages / 88 068 faces / 18 573 976 octets GLB, surfaces/export et source Blend vérifiés. Courrier réellement plié/cacheté, colis à lien, balance statique à coupelles suspendues et assise, niches et trois oiseaux stylisés à peau continue arrondie, plume alaire/queue, doigts, yeux noirs. Rôle privé : lit/drapé, repas, coffre/linge, chevet, carnet. Variation de matières et mobilier original, pas d'assets externes.
- A/B V1 4 lettres chevauchantes → séparées sur deux plans puis papier 24→9mm/cachet 18→7mm. Quatre nouveaux ensembles utiles (pesée, vestiaire, réserve graines, bureau gardien), proxy far fraction .46/.35 → .32/.21. V2 balance flottait du fait repère imbriqué colis : erreur verticale 1m → corrigée via origine parent avant export, max correction finale 27.74mm, marge haute min115.56mm sur 34 poses, 72 contacts.
- V3 panneau carte 18 traversées strictes → cadre autoportant avec collider et route. V4 oiseaux premier loft pointu et marches visibles → V5 calottes par enveloppe douce et ailes affinées ; macros revues. 30/33 payloads V4/V5 identiques, seuls Appuis (bounds conservatifs), Colombier, TableSoins modifiés.
- 216 sondes volée, 62 segments/46 points sans conflit rectangle ; deux alertes Appuis au même pied de volée aller-retour .0778m à éprouver en natif. Baies zéro, 15/15 AABB exacts avec marges, 45 paires strictes sur 15 poses + cinq paires racine zéro. 29 vues x77 rayons, tous impacts, min .9522m, aucun proche selon seuil ; lint/aiguilles zéro. Ces contraintes ne garantissent pas la marche réelle ni la beauté.
- Preuves CPU hors Git dans Eclaire-Aincrad-artisan39-e00237-staging ; empreintes dans fiche. V5 carte, trois macros oiseaux et colombier général relues. V4 arrivée, pli, balance, logis, repas, carnet sont témoins des 30 payloads inchangés. Shaders/matière/éclairage Godot non certifiés par proxy CPU. Vérification indépendante CPU demandée, native en attente.
- Attendre verdict réel E, carte des étages, marche, appuis, sortie, rendus jour/soir et macros avant main ; aucune certification AAA anticipée.

## V6 retouche ciblée (candidat exact après contre-revue)

V5 pin `09f2065409092fba4a4602abd320688d8eeaa156` : native 865/865, 74 images, 300.74m, régression E00189 184/184. Refus artistique ciblé (rapport `7379a185331934efa24e60843a5a51d0d8fa6c81668df26927bd3ec270554010`) : fente claire couverture-murs, damier de lit trop plat, logement trop professionnel, quatre bols vides et pains répétitifs. V6 conserve héros pigeons/soins, carte, balance, workflow, sièges et tous maillages non concernés. 28/33 anciens payloads byte-identiques ; Pans et quatre meshes privés (lit, chevet, coffre, repas) modifiés, nouveau maillage statique patère avec écharpe de repos. Appuis et plan byte-identiques, donc toutes routes, seuil, salles, stations, caméras, lumières et collision volumes historiques conservés. Pans top Y7.595301628 et plafond sous-face7.663301468 : vide68mm. Cap chaux même alignement sur quatre murs et cloison, seulement visuel, recouvrement local5mm. 55 rayons horizontaux à Y7.62930143 V5 0/55→V6 55/55 SHA `7412a11f0afb6de4c38dfc75e9b53998df5c524b39ceeaf8274b3f9379d79c08`. Couverture tissée ferme dessus min .749, dessous .729 au matelas .730 et drapé hors limites. ROI grille49x49 topographie exact 2347/2401 (97.751%)→2401/2401 (100%), min Y.749827; rapport `77fa48b79274f35467477863972c4df93fe43fb5ed330ba536d3167549d22cc5`, enveloppe fermée 3716 triangles/5574 arêtes, zéro nonmanifold et winding SHA `3da81e33f4844e34148b3974fa7c204cd1294320e4c4f83cb59cfc9914a8293c`. Journal privé relié, corbeille à linge et rouleau jolis, patère (écart conservateur du trajet .516m SHA `d772cf28a86e378addb21f598cb4706522437728c524c694b5dcbe8a6ea96e12`), deux soupes, fruits secs, fromage, pain/tranches, cuillères, linge de table. 8/8 rayons vers fonds vrais bols de fruits/fromages : léger contact (intérieur du bol supérieur au minimum du morceau .26–5.16mm), rapport `51cfcc9f1c7008a3a828ff64bef83c5f4bd7f95d0ecbb5fab43a47d44ddcfa0a`. 4 A/B auteur mêmes caméras logis/repas CPU favorables sur composition et relief, aucune brillance native certifiée.

GLB exact `65882bf8b06021f6bac9e8e2125ce8a7ae0c4bc83990776024eb5fdec9000358`, plan brut inchangé `8bc7abce1856d313731309b4a6bf567a6dc2a81f9adf091c3cb15a057b9f2072`, Blend `fa189c592f03e72a2a628099309879ff71e8947d6ce8234ba30601c00ee6ae13`, source `bbc65dc85350886beb74344e0358cf160661b889e089fc30745251bc20c78422`. 34 meshes99842 faces20.946MB, 216 sondes, 62 trajets/46pts historiques exacts et deux alertes proxy pied .0778m historiques, 15/15 AABB, 45 strict/15 poses +5 racines zéro, lint/aiguilles/source propres. Recette native jour/soir intégrale à rejouer. Revue indépendante favorable ; recette native toujours nécessaire.

Pin owner V6 b6174b30929a9d0aed5ff2560902113e8ae3122c ; registry candidate cb435931913f16eeafa8468943a2fb9378c33272 ; fiche SHA 6ac2dbab0379ac4506e25e08601cbf2d9acaa2502fa4dd47808f6cea892be77b. Contre-revue CPU indépendante favorable dix images / 5 caméras communes : 55/55 joint, textile 2232→2401/2401 avec grille différente, relief 23.45 mm ; bande claire continue plutôt que fente bleue, repas et objets privés distincts ; héros inchangés. Archive preuve SHA 4ad0a24d9152bf88d083fb0c072c830bf535c5db0177e73c1581f8285c3528a9. Aucun verdict natif ni fusion anticipés.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `250ffac09a75e10abda38ddb964bee2b944e5322287ca119804f597c00d49fe8`, plan QA `6991e813f4d93cc63eb7e6685b096fbd92e7be3829b1cf3426e4c5e469fe830a`, revue indépendante `7ac4d2fcd87d6892f16b51c1a101d94302ac96a44920612df8a5cd539d28bb0a`. Reçu de régression prospectif `1704edb4e132a9771c88be217a765754d8e326bf2f8670e4dffa9407bc799001`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des champignons de cueillette E00245 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `7e49c56f4ca5de4b0f6c593a880851598634e5e1`. [Fiche](../atelier/001/e00245.md). GLB `bb19c6a2af556a449f74bd7b8f6dbfd52f060da86d0f6d94a5530dd28f202c2d`, plan canonique `019c4cda37b938cfd544513a972e8e138790ec1a95f78fb90c8f11a1ff675113`. Recette isolée : 659/659 contrôles, 58 nouvelles vues, 174.09 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 71/71, 0 vues | `a97afb11aa1964c0807bb2a8773a7cd119a4b60c56644c6efed05e228db67ff7` |
| marche | 174/174, 0 vues | `6b47b574453a78ba94302991cf7ee1476bb6c233911194d83d5b2741f44fb70b` |
| jour | 207/207, 29 vues | `16fd5a28c43e248079697c3fc513f8cd9a0ace559aa1cb674822a72f6ba01fd8` |
| soir | 207/207, 29 vues | `4708738e5aefc318f21e01337e7e197a987476c2792988a34f2d9808bf88b0f3` |
| Régression E00237 | 230/230 | `ac4e95e58867efcbbe80715cb66aa553728ba0a482c5e325a68730ae657571de` |

# E00245 — Prévol auteur V4 (avant recette native)

- Candidat distant ac2f4655379511e46cfb2c7974f3c9f9aedab84b, dot/interieurs001-artisan-40-e00245 ; registre candidate 40498a29d41555a8d87698000064e74e993709ae ; réservation ec8d419519c74c85fdb9794b6668a5f7c6900efd.
- ID100245 Cite8, atelier de cueillette et champignons fictifs sculptés, logis deux niveaux traversés par volée inversée ; aucune identification/culture/consommation réelle, aucune gameplay ni modification façade/moteur/lieu iconique.
- GLB 255db20ecbec78f1f15f5d7aa5f036ec4c73cdbfce67a7ac87dc244e145067ad ; plan 9f305351f1a82e65982db0aafb3b4603bf01e624b2662ce93b443adfe0bc2daa ; Blend 11645864fa6e7f5c3aa70e15e8a5599aeac3ff597a71959fc61b12895ad767b9. Recette outils/plateau/interieur_e00245.py ; fiche docs/atelier/001/e00245.md ; cinq fichiers seuls.
- 27 maillages /116 450 faces /24 448 032 octets (V1 137 082 /28 763 820, réduction environ15 % malgré détails). 38 champignons entiers + 1 chapeau retourné de démonstration ; 12 héros détaillés et 27 secondaires. Trois silhouettes, peaux en deux couches, véritable relief radiale lamelles, profil tiges et stries, substrat millimétrique sombre aux normales lissées. Chapeau retourné réellement dans berceau physique à trois appuis calculés. Prototype radial_cap fermé tests3/3, 16 angles LOD 4890→1020 triangles par assemblage normal (-79,14 %), min IoU .98002/.96794/.98305 ; aucune équivalence des détails/matières déduite des silhouettes. Paniers à tressage véritable et modèles secondaires plus légers.
- 177 sondes volée ; 42 segments/32 points sans conflit rectangle ; deux alertes Appuis au même pied de volée aller-retour .0707m à éprouver en natif. Baies zéro, 9/9 AABB vrais sommets (table yaw-.12 non cardinal) appariés, 25 strictes/9 poses+4 racine zéro ; 21 vues x77 rayons, tous impacts, min .7486m, aucun proche selon seuil. Lint/aiguilles zéro et source Blend portable vérifiée. 61 contacts, correction verticale max16mm, min plafond46.85mm/6 contraintes. Alerts verticales composants à juger visuellement ; aucun certificat esthétique automatique.
- V4 tri/lamelles relus, V3 arrivée et trois macros héros forment témoins payloads géométrie inchangée (V4 seul Tri modifié), V2 logis et repas inchangés (24/27 avant V4 incluant Appuis). Empreintes en fiche, preuves CPU hors Git dans Eclaire-Aincrad-artisan40-e00245-staging. Shaders/matière/éclairage Godot non certifiés par proxy CPU. Vérification indépendante CPU proposée, native en attente.
- Attendre verdict réel E, carte des étages, marche, appuis, sortie, rendus jour/soir et macros avant main ; aucune certification AAA anticipée.

## Retouche préventive V5, avant première recette native

V4 `ac2f4655379511e46cfb2c7974f3c9f9aedab84b` : revue prévol indépendante détecte matelas traversant couverture (bandes blanc diagonales), exact ROI topographie X[-.63,.63], Z[-.25,.43], Y[.731,.92] 49×49 =2122/2401 (88.38%), sommet matelas .730 et ancien minima couverture .725. V5 corrige uniquement `SerieLitCueilleur_0`: enveloppe fermée textile, sommet analytique ≥.749m sur matelas, dessous en contact volontaire .729m, lignes aux bordures ±.93/1.08, drapé hors limites, chant8mm, couture7mm historique, silhouettes et coussins préservés. Enveloppe 4476 triangles/6714 arêtes après soudure 1e-5, zéro nonmanifold et winding. 26/27 payloads GLB byte-identiques dont héros champignons et Appuis, plan routes/caméra etc strictement le même. Topographie V5 exact 2401/2401, minimum.749735, p05.751582, médiane.760890 max.772405, rapport SHA `6e277193d781512ab64dcfcdbcc3c6b3f38a35243dd06517edab6f3595656b11`. Indépendante A/B même logis FOV vertical, deux vues, bandes disparues, sheet SHA `faf40be4e76e64318e187f7f129ebaed4eaf8de42bfa257aa149057b5b9cc975`. Auteur quatre A/B same caméra logis+macro locale (hors plan), confirme disparition et absence nouveau défaut manifeste. Shader natif et autres vues restent à vérifier.

Révision à retenir (remplace pin/GLB/Blend V4 seulement) `18ceb081d818015baa0d0f8dcde23b7b74ab49ed`, registre candidat `06d4d81af3f8dc003ea8fceeccc928b24bb850d4`, GLB `56f825fc4b25cc69ef2ce63a96a54f789029e3d364f3f6a3917b90ea48b47879`, plan raw inchangé `9f305351f1a82e65982db0aafb3b4603bf01e624b2662ce93b443adfe0bc2daa`, Blend `f87d54d9cf52f2217cba38bec885a9abb86cd0c8cc9c4465c97fa2a04c5daa49`, recette `20792014b56f41a2b7de7cb738424fede5643a179b1519fa7b8dc905ba67ae7b`, fiche `docs/atelier/001/e00245.md` SHA `dc23fc623f5f76cc17588fd13b5d93188bbd7227e5bbbbfb633d7e8e2152917d`. 27 meshes117760 faces24.715MB, 177 sondes,9/9 AABB,25 strict9poses +4 racines zéro, lint/aiguilles/source propres, plan et Appuis exact 42 trajets/32pts et deux alertes proxy pied .0707m historiques. Héros et LOD du V4 strictement préservés par identité meshes. Aucun verdict technique/artistique natif anticipé, première recette complète obligatoire jour/soir, marche et macros.

V6 reprise de assistance directe confirmée. V5 QA native 9c1e4334d33990692a26ee7c2103ab6f0b4655cb, 659/659, 58 vues, 174.09m marche, régression E00189 184/184. Refus artistique ciblé SHA dac953fef1d990489af6700da385ebd62795e798abc0cf10cde6a44ef75678ea : fente claire de jonction, aucun rejet technique, textile V5 réussi. V6 owner exact 39de0d872338da41046dd617e2d84e60d7d03177 (descendant direct V5), registry candidate 46f8affadd82620b378af00494414775e2e07e06. GLB bb19c6a2af556a449f74bd7b8f6dbfd52f060da86d0f6d94a5530dd28f202c2d ; plan brut 9f305351f1a82e65982db0aafb3b4603bf01e624b2662ce93b443adfe0bc2daa exact ; Blend 906c33eb3fa5a6fe4ec9bcf1df6c0eac4e48df430771a0c44731f0a86e63d92d ; recette 8ac73627e33e80f36dc813d5a4f3bc0148f322038edcf2bf8b72d95d4f3b5c38 ; fiche 4c70d3267db38bc160308f2f977c735a6e2e6528aa3d2203e9e1c25ebe8c453d. Mur top6.877096176 / plafond6.9450965, 68mm, 36 rayons manque vers 36/36 impacts, quatre caps retrait2mm pour éviter coplanarité, recouvrements 2mm mur et 5mm plafond, 48 triangles ajoutés. 24/27 mesh exacts, seulement Pans, coffre privé, repas. Héros/bed/quilt/Appuis/toiture/plan tous exacts. Linge à vrais plis et ourlets, rouleau dans panier, oiseau souvenir, bouillon et morceaux, pains coupés. 27 meshes122932 faces, 25760860 octets,177 sondes,547 intersections appliques historiques exactes, 916 Pans/Solives hors ROI exactes, contacts dans ROI160→692 voulus, aucun nouveau coplanaire same-facing. Revue indépendante CPU favorable 12 images, six tuples caméra communs, 45/45 transforms, 480×270 8spp seed42. Bande pâle continue remplace fente bleue, reste visible sous solives. Preuve archive SHA9f695dfc74a6340aa431c881bb23b1ec3ab797c82efba8b4094f42dfa4c4d3cf. Pas de preuve matière, marche, qualité AAA ou éclairage natif par proxy. Recette native jour/soir intégrale obligatoire.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `8ccabbfdbdb3bb33568ccd846981762a849a32f6ef878aaae26c6eb2ff22c184`, plan QA `2048a245854cd68d8728ce74e45105885da0d98be9787fe4a8ba34898b03f619`, revue indépendante `f66d8239151f6d3c3abea548cde16e9ecd3d8f08aa241c9be83d1c804f906fae`. Reçu de régression prospectif `b0dae1b8fd91e801f356f5c31abb89a66a63d9fc832ad6baeca5532f4034629d`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des pas sûrs E00190 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `e01449e87ceec74941bc0321118beacca5fd0b86`. [Fiche](../atelier/interieurs-001-e00190.md). GLB `8e2a60838e2855c8996429b023ed8302557f473afd3a4e6f7759907483365f90`, plan canonique `61c98804d5801429abbfbc01a54e4889e5a27bd0bc23e12f0a8c2d2e797084c8`. Recette isolée : 891/891 contrôles, 76 nouvelles vues, 313.61 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 111/111, 0 vues | `54f7a80ff16f39a42152650f579612ee3d18939109754d8e3358a3384d0b5d8d` |
| marche | 232/232, 0 vues | `799d28e36302e0efb21cde3bb6e794269b1bd0d00a98f7dbd3318a428cc7aab0` |
| jour | 274/274, 38 vues | `c9e9adb4608c66ed1e1dc03194464999523f1e6c5ec38ebe27d89dae1bff6591` |
| soir | 274/274, 38 vues | `8e57db2f89fa85f05d733bf1ecee5f2e26f2b46ff431ece6bf4205635ea4aa2e` |
| Régression E00245 | 174/174 | `917469a0b58215ad88710f9b68153cf1c394f3f77d5a9bf8d7be8e811774a337` |

# E00190 — Maison des pas sûrs, candidat V4
Cite2 non iconique, entrée100190. Foyer d'aventuriers en exercice non combatif, statique; zone équilibre et condition physique fictive, eau/linge/banc et repas, chambres. Aucun mode d'emploi, arme, combat ou jeu d'exercice implémenté. Invention non canonique.

## Artefacts V4 exacts
- Branche auteur `dot/interieurs001-residentiel-41` pin `72ccff10d8b5dd8da68346559bcb6516deb2dd9a`, registre `f5dd14958cf28b28f4ddc0bcb45731b7e7657d62`.
- GLB `jeu/art/interieurs_001/e00190.glb` SHA256 `ca49214390d6da7b1593a4097681ce92c1a2d3f33b22be2eff332068bb149fbd`.
- Plan `jeu/monde/interieurs_001_additions/e00190.json` SHA256 `16887ca8766138b1c62ba668885adfb5a883833f6d1035aa85b7111543b3d399`.
- Source `sources/plateau/E00190.blend` SHA256 `8833e507758a091ca18f46a59f79a3e72c8d0b6d4b63037dc237ac38b1de6725`.
- Recette `outils/plateau/interieur_e00190.py` et [fiche candidate exacte](https://github.com/goldaj/aincrad/blob/72ccff10d8b5dd8da68346559bcb6516deb2dd9a/docs/atelier/interieurs-001-e00190.md).

## Précontrôles auteur, pas un verdict natif
28 maillages,163017 triangles stockés,171491 après instances hors culling,16467548 octets,25 fenêtres,25 marches. 204+264 sondes portes/volée,47 enveloppes,1726 positions AABB zéro,18 repères,30 yeux à 1.67m dont 12 macros; capsule vraie .31/1.79, deux contacts attendus pieds volée .2846m, aucun autre. 44 objets,95 paires strictes inter-lots zéro et tapis/gardes zéro. LitsPasSursDistincts_0 : 475 contacts textile21-bois2 sous et au sommet du matelas H+.7575m, zéro plus haut. PorteLingePasSurs_0 : zéro traversée textile21/bois2, contour de drapé sous supports sans pénétration. Profil des 28 primitives sans dégénérescence, triangles nuls/petits, normales nulles/nonunités, triangles UV0 nuls. Blend portable. Composition ne signale aucun mur >3m nu et quatre diagnostics circulation/trémie intentionnelles, répartition de meubles cohérente hors zone libre de déplacement.

Coplanarités V2→V4 rail/longerons du lit 126→0, reste contact d'appuis sol/poignées emboîtées ou faces opposées support/plateau, détaillé dans fiche. Poutre basse à emboîtements et verrous décoratifs, plots de silhouettes et couleurs variées, matelas-tapis tissés avec liserés, supports de poids fantaisie de tailles variées, coutures et liens de sacs lestés (normales lissées V4), serviettes autour du portant, eau creuse et bol/anse à géométrie complète, banc de départ et repos, repas deux places, couchages et chevets différents avec journal et médaille souvenir personnelle. Matériaux et ombres jeu restent à vérifier.

## Revue CPU et rôle à l'arrivée
Sur première vue exacte avant lecture de titre/protocole, relecteur a décrit salle d'entraînement équilibre/condition physique ou préparation aventuriers. Deux indices visuels : longue poutre basse sur tapis rectangulaire au centre; petits plots/structures bas à droite + objets ronds rangés étagère. Panneaux muraux silhouettes/étapes confirment exercice. Le rôle d'entraînement est lisible plutôt qu'atelier. Limite méthodologique signalée : noms des vues macros demandées donnaient déjà des indices, donc aveugle au titre/protocole, pas totalement naïf. Macro CPU exact : 13 vues relues (212s), rôle entraînement/équilibre lisible, poutre, plots, poids, sacs arrondis, serviettes/bassin creux et logis deux lits/objets personnels. Vigilances : poids à poignée blanche striée et plots/mats bleu-gris peuvent évoquer salle de sport contemporaine; juger cohérence médiévale-fantasy SAO en native. Sacs arrondis avec couture visible mais fermeture/attache peu lisible dans vue. Galerie avec grande zone vide nécessaire circulation mais visuellement un peu froide. Tasses/bols ouverts, pas traversée évidente. Aucun rejet technique ni certification AAA par proxy. Dossier cloud e00190-macros/macro-sheet-{0..3}.jpg.

Contrôle natif exact jour/soir, marche et accès E aller-retour, carte distincte, macros/globales et décision artiste obligatoires avant intégration. Aucun PASS native préaffirmé.

## Candidat V5 actuel (assistance V2 finale, remplace V4)
Propriétaire branche dot/interieurs001-residentiel-41 fast-forward exact de 72ccff10d8b5dd8da68346559bcb6516deb2dd9a vers 993c92f797b3a5f1580e83c028ebc7d79872b2fc ; registre candidate CAS dd00afa207cabb9007fa7b14ab4b8bb8f84d3f50. Quatre fichiers changés, plan brut inchangé. GLB SHA256 8e2a60838e2855c8996429b023ed8302557f473afd3a4e6f7759907483365f90 ; plan 16887ca8766138b1c62ba668885adfb5a883833f6d1035aa85b7111543b3d399 ; Blend 299bec6811d5a559f9668ea1abf9ca2bdb524cb8ef8dbb3c19030d8842b30afc ; source 680416d0b9fadd0f73d44ce2d00551e0fd4cbbc322eb2c6a1f7bed5b11cb7bc5. [Fiche exacte V5](https://github.com/goldaj/aincrad/blob/993c92f797b3a5f1580e83c028ebc7d79872b2fc/docs/atelier/interieurs-001-e00190.md).
Élimination ciblée des deux indices modernes (poids cylindriques polis, stries claires et plots pastel) : plots en planches épaisses jointives, rainures, veinage et chevilles réelles ; poids décor pierre/fer forgé, poignées bois et ligatures chanvre asymétriques. 26/28 meshes exacts dont Appuis, plan inchangé strictement, seuls PlotsExercicePasSurs_0 et RatelierPoidsPasSurs_0 changent. Six contacts tête-poids/plateau y.995m sans écart, six pieds y0, 24 joints projetés min recouvrement20.35mm, 12 paires pertinentes zéro traversée, profil modifié sans alertes. Triangle count V4 163017→152403; GLB15 402 200 octets. CPU A/B indépendant favorable V2 finale, vieux aspect industriel nettement réduit ; grande masse droite reste sombre en proxy, contrôle macro jour/soir natif impératif. Rôle non combatif et toutes autres mesures natives à confirmer, aucun verdict ni fusion préaffirmés.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `c1fcf5bcc31c3cfd17449c7e9ccd6060e09f1384dc118d3a11454efecc3ee398`, plan QA `3a3a6c3f62293a7682d4c5acffda70c3f59a1429e382aa73ff8b5b37fbcbbbfd`, revue indépendante `6b9f2d8d62158a15c7f67f963a790a718b0267087c2103a53ed39fe8dd60c17f`. Reçu de régression prospectif `805a38ab8835465559b322a51b60848588f4da3343971d163f9269a6cb4aa4e4`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des gardiens des fontaines E00194 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `aecc268d8f619798892f7b19a92960276ef9c3a4`. [Fiche](../atelier/001/e00194.md). GLB `88238e3fecee8fea43141308a9edb3b296db2a86f4018ee7da425fdaf764d9af`, plan canonique `70e4b482fcc4a21f49d58b5324e73dfe3146236d370f767fa3b3ee13141469c1`. Recette isolée : 1242/1242 contrôles, 90 nouvelles vues, 517.62 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 124/124, 0 vues | `89a73c0799f9995e26919f62f3da3c61d1722696d901567c50c5f9f7d23f5cc2` |
| marche | 340/340, 0 vues | `9c6f05c472bf71113d69729d48240e66360a606378191a255a1823e290127457` |
| jour | 389/389, 45 vues | `aa11a1254addaa6b40511a770db37b1d5e78aeea6f18125d9e93e64776087630` |
| soir | 389/389, 45 vues | `a643fec98c1717bf691497ecfac25b6cd9f8aa17b8d9a1988d106248abbb7f59` |
| Régression E00190 | 232/232 | `021237191cf21a776095c235ccbb0701c251219c6b6d0716d13dde62c714c37e` |

E00194, Maison des gardiens des fontaines : invention non canonique, service de quartier fictif et logement partagé sur trois niveaux de Cite7. Bassin d'essai à margelle modulaire, surface d'eau statique, vasque creuse, reliefs et rosace, bancs d'attente ; jarres à vraie bouche creuse et anses lissées, seaux et outils suspendus, trois profils de maçonnerie en V/auge/épaulement, atelier haut de stockage et relevés, logis de veilleur/couple/relève, deux silhouettes de lit, chevets, plis/coutures, buffet, repas et objets personnels. Rien modifié en extérieur, aucune mécanique hydraulique fonctionnelle ni source externe. Finition renforcée après première revue CPU (densité du bassin, appuis et reliefs, formes d'anses/profils, usage repas, cadrage des couchages). A/B jarre66→2358 faces, LOD secondaire trois silhouettes minIoU .9932–.9939, -35 à -38 % des triangles, 16 angles. Pas de certification AAA.

Candidat distant `988b64468a62dbe31e2046746a5493c384facc71`, `outils/plateau/interieur_e00194.py`, `jeu/art/interieurs_001/e00194.glb` SHA `52d3199f2e376f82abe5deb0238d53d60fa1c9cae826dbec49c1bb08f22b7901`, `jeu/monde/interieurs_001_additions/e00194.json` SHA `d7e154727d78b99ce3256efb0cbda00d452e25e911e17f9bc023d08866ec2741`, `sources/plateau/E00194.blend` SHA `8e63209e3e036dbcd604a5861778488dedddf126d167c747d3797d233db1b9eb`, fiche `docs/atelier/001/e00194.md`. Prévol auteur exact : 48 maillages/124525 faces/25,99 MB, 336 sondes volées, 109 segments (~270,1m théoriques), 69 points sans conflit rectangle ; quatre alertes Appuis proxy aux pieds de volées seules (.0711/.0767m) ; 29 dimensions sans alerte, 32 poses/107 paires, 7 paires racines zéro traversée stricte, source/surfaces/lint/aiguilles verts ; 36 vues ×77 =2771/2772 impacts, distance min .913m, 39 appuis source, rayon cible fontaine2→0, rayonnages jarres zéro. Six proxies auteur examinés après retouches ; autre agent inventaire a examiné cinq macros exactes registre/moulures/outils/couple/chevet, rôles lisibles et aucun clip évident, matière et profondeur à juger sous shader natif. Prévol CPU seulement, ni beauté ni verdict moteur/artistique natif pré-affirmés ; isolé exact jour/soir, marche et E, revue artistique indépendante renforcée obligatoires avant intégration.

V2 strictement préventive, native V1 non effectuée : owner exact e4a3ed97d7ca918d7325081bafb9ca3f5e004968, registry candidate 8930f255a3a1dcac919e1ff8f20bbfd8f5f62ad6. GLB b6f07cdf1c734c84dac9842bc5014b981776a2d7e9240396e6b034c614461cb5 ; plan d7e154727d78b99ce3256efb0cbda00d452e25e911e17f9bc023d08866ec2741 byte-identique ; Blend e33ee36019585c85d868604f7a06c22f9e26c8bc267f51132c774d6610bfc193 ; recette 70f4e76eb5b68eb3da85ec3afb77d70d02f24e6eb6731e96c9e9d987a29f73bc ; fiche 9eb30d213e854d36317dd39bf9c7565af243aa0a23af98e50efbabf2bbf0501b. Pans top 10.2198944 / Solives underside10.2778940, vide58mm ; cap 4 bandes 5mm overlap, +24 faces, 47/48 payloads inchangés, Appuis exact, 48 meshes124549 faces25994616 octets. Centre V1 4/44→V2 44/44, contrôles88/88, total132/132. Indépendant SHA9c7bffba05fad160e7139fdcaf1df97cf57b36ad2bc7affd1b65272b4f9f687f. 32 poses107 paires, 6 root zéro, aiguilles zéro, source propre. A/B CPU favorable sans changement manifeste de composition, mais ombrage proxy ne démontre pas extinction de fuite lumineuse. Recette native jour/soir intégrale obligatoire ; aucun verdict anticipé.

V3 assistance : V2 recette native 1242/1242 technique mais refus artistique ciblé à cause de fines stries de matelas à côté du cordon doré sur lit couple, rapport indépendant SHA9392017700eee43bd963292156458e873df72a2916a22b26b9365e4cc7036707. V2 109/15665 points couverture sous matelas de plus .5mm, min -3.711mm ; lits simples zéro erreurs, conservés. V3 clamp selon vrai matelas à chanfrein45°, jeu ciblé6mm, 15665/15665 sans pénétration, min+6.356mm ; grilles latérales 45414 échantillons, min+5.879mm, zéro sous2mm ; indépendamment 1184 points par côté zéro sous +2mm (min +6.342/+6.185mm). Auteur rapport SHA07811fe428c09656129b3b6d5c09de3420c040eb65b50e3f6070f7a099dd0d4c, poses32/107 zéro SHA8d683fcffbf77c7be769ed7bd63f68531a8987124699d8e5a83c797863766234. 47/48 payloads exacts, seul SerieLitCouple couverture3120 triangles et dernier cordon368 triangles, AABB inchangé, plan/Appuis/Pans/hero tous exacts. Source V3 GLB88238e3fecee8fea43141308a9edb3b296db2a86f4018ee7da425fdaf764d9af plan d7e154727d78b99ce3256efb0cbda00d452e25e911e17f9bc023d08866ec2741 Blend9d44a86593f4c0207f5f5c8117c0fa7f100024c468217cbf5d7716ceeb61639c recette d22e1552c5feb603fdc1fac28255b135dd2b14f5a48363e0ccbd8bac98ae8ce5 fiche 8102a52e49d468cfce50579ed77fd91eeaf5d945c505302a99fff39c4dc99498. Owner FF exact e9b543f3f82febd2baed534407feff29563e3108, registry candidate a1fdd94351a6a3440b05cf2de1d121af0c94dbe0. Contre-revue indépendante 4 images A/B iso-caméra favorable : trait pâle absent, cordon/motifs préservés, pas de nouveau problème visible. Le test ne remplace pas contrôle natif. Recette intégrale requise.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `efbfac78ea54d97456b594de7116509524bc9a1a59e3afad0801066168d1da1b`, plan QA `bc055054f6542a95c9e7bf44383a7d772244427bcfbd9f9e019087a662abde59`, revue indépendante `363d9c7caf290797774f84fa174b0f2a325def18e7f375122c0fd86e28bb917d`. Reçu de régression prospectif `a222bc276e5f90517bc71b4fa358000d9d27adda3684715846df21abf6f06584`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des histoires du soir E00203 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `db52bd27242ded07abee244f39753abd856bf456`. [Fiche](../atelier/interieurs-001-e00203.md). GLB `6ff980bddc9760969c754edf056ae0b306373a60c8054c84550e064b9267615e`, plan canonique `ce50051f756b7ce1fb89a0ca9fdc14ed7ed8d5563626356bebfc72c1f94d414f`. Recette isolée : 764/764 contrôles, 70 nouvelles vues, 210.65 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 98/98, 0 vues | `6721a1ce015f8e8293d5764aa1dc50f37a56444c95dfd42179c181f2330b72a2` |
| marche | 196/196, 0 vues | `c74c57a30c2b2a237ca4714473e0a5310f62a37549fc07668ac30ae74ce0d5ed` |
| jour | 235/235, 35 vues | `12857576040c7e154ab48854123e87dde14acf573250fae102b36c47d3991612` |
| soir | 235/235, 35 vues | `4884d6fbd9d5187417945b66d0e40a9bf802104ea3e35dc03d10e87d086c88fe` |
| Régression E00194 | 340/340 | `ffc2fa750c03c2f55fd8ca77f6311dfc64ab961a25de67817b31fcbe4f648893` |

### E00203 — Maison des histoires du soir — candidat V10
Pin auteur exact `44eb19d0901647097f0758bf56529f3749855a57` (`dot/interieurs001-residentiel-42`), GLB `6ff980bddc9760969c754edf056ae0b306373a60c8054c84550e064b9267615e`, plan `f94b70d1448836bda32f6ea745bbe294047cbbfc0f9322ac7b91ed5fb21e3762`, source Blender `74b92edacc75f278f2aa50cca9b81d4b48b9ce632f377e34eabe70e1c7396a7d`, recette `4ef5cb5799369c985bc8e1468ea9ee5040c509fd4afe001464a62019cce9807e`. Fiche `docs/atelier/interieurs-001-e00203.md`. 5 fichiers seuls, non fusionné par auteur.
Logis non iconique original, Cite6 à 2 niveaux, porte 100203, seuil (2233.970169067,1288.768359985), normale (.501359714,-.865238948), largeur × profondeur coque 15.4752×10.4519m. H4.3674/U3.3695. Familie conte/rituel soirée ; scène avec trois découpes animales originales en bois sur tiges, écran textile, petits rideaux, audience banc, coffre cartes ; repas et chambre parents livre/lampe vs enfant jouet petit oiseau/livre. Aucun canon, animation, quête ou simulation d'ombre revendiquée.
Prévol indépendant arrivée V4 à l'aveugle : « petit lieu de spectacle/conte de marionnettes ou théâtre d'ombres », indices rideaux/silhouettes et banc face scène. 8 macros revue favorable métier/usage privé, soleil ombre déportée explicable par tige traversant toile et engagée 11mm dans disque ; V4/V10 quatre macros lits comparaison nette favorable au drapé V10, réserve satin CPU ne préjuge pas shader natif. 12 vues V4, 6 V9, 2 V10 réelles CPU neutre auteur, report exact SHA `5d4280eb011872ceb3a007d5e7269e3199638847b161c6f949fa1361996c636a` / `c511cbcdddc252b6bd7ebd9cb42bceff5d2f42e1823220d130515ff0f3512de7` / `5b2d3a742a0024350d9a85f184060c13b73a9a209d59cc5aa2d5d104c4a0518f`. Inventaire cloud demandé en complément, non nécessairement arrivé à ce stade.
Prévol géométrique : 26 lots, 140260 tris, 237 sondes volées, 46 bornes 0 hors coque, 27 yeux 1.67 sans warning (appuis capsule .31/1.79), 47 waypoints, 1161 AABB positions 0 intersection; 2 témoins .2818 au pied exact volée aller-retour à vérifier moteur. 55 interlots stricts, 104 contacts volontaires cadres contre Pans (8 ROI ×13), 0 inexpliqué. 55 mesures cap suspension 5mm embed et 56 rayons slab/roof de couverture du joint initial 25mm horizontal (bords prolongés de 60mm, 35mm recouvrement paroi) après avoir tenu compte biseau. V6→V8 22/26 mesh accessor exacts, seulement Appuis/Sols/Solives/Suspensions changés; plan pieces seul modifié, voies/vues/lumières/stations/series intactes. V8→V9 seulement deux lits, V9→V10 triangles des lits positions exactes multiensemble, normales continues; autres 24/26 meshes exacts. Lits coplanaire 0 et textile/bois aucun croisement au-dessus matelas. V10 profil zéro triangle nul, normale non unitaire/nulle, UV0 dégénérée. Stage `D:\Codex\tmp\Eclaire-Aincrad-e00203-build` preuves hors Git. Aucun GPU ni native auteur. Recette native jour/soir indépendante et chemin entrée-sortie E impératif avant décision main : vérifier contours/tiges/disque/rings, cap/joint plafond, literie et objets distinctifs sans showroom ; 2 niveaux carte, pas de réexport.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `8730e6d833a9e1f4721a892dcbfc35518948d3e7bace5f0d2807742d5919896c`, plan QA `040c315a6cdb72189c9bb19a9c0dbe6f959f4701debd9648192f3c4afb20d42a`, revue indépendante `e5a42be245b9a7b52e0d08f530908d0c8afb564f6203f53cbb2d4f5159ee2008`. Reçu de régression prospectif `7660254980c664a6bcfbd76d5f103d052ec86c66fb5d78eb513875ab2411c086`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Atelier des masques de fête E00236 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `601045fc17991755866b983d3196f661b44112b4`. [Fiche](../atelier/001/e00236.md). GLB `33972368f1223be0fdc16306478d631f9e4bf5b895381bada6e11d9710108a7c`, plan canonique `41b5bfda74f51a89b46cf7a41f0fee9d93a8098aab044e64d118169e2e8837f3`. Recette isolée : 661/661 contrôles, 54 nouvelles vues, 192.12 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 65/65, 0 vues | `317aae0822979449a1f2a1a6650e4265b2a7eed17a782f6c3455e4d3f7ca56ea` |
| marche | 178/178, 0 vues | `3d228f2cc8af78e393c8d733eab3df42bc462c3e8194c39390c17e52aeca4ec7` |
| jour | 209/209, 27 vues | `eeb861f4b463ccd0084e750afb56c7efa3a0722434cb35a533f2350b421a3530` |
| soir | 209/209, 27 vues | `36499100e0ac54bc12bddbdffdfafce36f1de9aaa03fefb7e0985dbe7c923a61` |
| Régression E00203 | 196/196 | `d0ba7229b0e21cf9a7afda1e54321ed2b1a196539ad205bc66f6af96170cf246` |

# E00236 — Prévol auteur V5 (avant recette native)

- Candidat distant : 625b29c93c4e19c51e3c075adfa617bf9ffb6c78, dot/interieurs001-artisan-38-e00236 ; registre candidate 29c708fec302f42d1d52155478a5c7819aa0c621.
- ID 100236, Cite8, atelier des masques de fête fictif non canonique, habitation familiale à l'étage ; pas de modification façade/lieu iconique/moteur.
- GLB : d35ae50ad70669f87fa75f2ca678f8d27e4189d862dc3b1db8846db13cd69829 ; plan : 7968a6151239e3c125865c676396712fb3858AC7044F08499B670AD008E7BE75 ; Blend : d542135a0278b5e944ef8220d73e0727c8098dc3ceacb42f5f04970005f74598.
- Recette outils/plateau/interieur_e00236.py ; fiche docs/atelier/001/e00236.md ; 5 fichiers seuls dans commit.
- 28 maillages / 70 534 faces / 14 825 064 octets. Trois masques distincts astre, hibou, feuille à coque fermée avec deux ouvertures réelles, reliefs et attaches. V3 support abaissé ; V4 appui central ; V5 élimine 15/1323 premiers impacts des rayons menton sur appui trop en avant (0/1323) sans déplacer meuble ni changer la route. 60/60 rayons traversent les yeux et 6/6 témoins positifs de joue pleine. LOD secondaires -30,18 %, -37,65 %, -25,28 %, IoU minimale .99159/.99099/.98855 sur 16 angles. Pas de certification esthétique par les tests.
- 174 sondes volée ; 46 segments/30 points sans conflit rectangle ; 2 alertes Appuis au même pied de volée aller-retour .0702m à vérifier en natif. Baies zéro, neuf meubles appariés zéro débord, un panneau mural décoratif non apparié. 28 paires strictes/10 poses et 4 paires racine zéro ; 19 vues x 77 rayons, tous impacts, min .8079m, aucun proche selon seuil. Lint/aiguilles zéro, source Blend vérifiée. 35 contacts posés, jeu haut min118mm ; avertissements verticaux de joints/reliefs à interpréter visuellement. Registre détaillé en fiche.
- V5 proxy A/B et hibou revus, V4 arrivée, table, astre, feuille, masques (supports ensuite retouchés localement), logis/repas inchangés. Preuves locales sous Eclaire-Aincrad-artisan38-e00236-staging, empreintes dans fiche. Les captures CPU ne sont pas les shaders/lumières Godot et ne constituent pas une recette artistique native. Vérification indépendante CPU demandée.
- Attendre verdict réel E, carte des étages, marche, appuis, sortie, rendus jour/soir et macros avant main.


V6 strictement préventive (native V5 non réalisée). Candidat owner exact 0beed7e3d5f8e12799251eca960a10622b58c4bf, registry f0187fefd70a415768d3616e33564e462509f782. GLB d9d86e7e17fc9eacbbfbea1ef53a564c286a742bf5d3eac1addd62ce2c146831 ; plan 7968a6151239e3c125865c676396712fb3858ac7044f08499b670ad008e7be75 strictement identique ; Blend d0a728e173343fff57a858eb2dfe6ec496e2642a8f33a8f757b7b181fbf10d38 ; recette 15715cb130a6077b485490a5a2be3ce62aaf59e2146857c546332534945dc78c ; fiche 35219cbd3e1238f82aa0ffce3d9a9e863a027223832ceedba39649cd61a4f848. Pans top6.782551765 plafond6.850551605, vide68 mm, quatre bandes cap chaux .19m et recouvrement local5mm. 27/28 payloads inchangés, Pans seul +24 faces, 28 meshes70558 faces14829960 octets. Aucun changement de héros, lampes, façade, autres matériaux, toit, Appuis, plan/vues/routes. Blender4.5.17 exact, 174 sondes, 10 poses28 paires et 4 root zéro. V5 centre10/132, contrôles264/264 ; V6 396/396, zéro manque, SHA f5c4fe6483e3f1748bc4faec33f0cb1e4975dd3ae33b477db8e6f8843150c98e ; indépendant c50e160a2b8d4d40efb2a5572953c14a2adfb4d8e06a2107b20db8544b3adb46. A/B quatre images mêmes caméras 640×420 CPU : fente sombre bleutée V5 devient mince bande de chaux claire continue, plafonds/bois/fenêtres/objets inchangés. Revue indépendante favorable ciblée. Archive preuve SHA f4a307c7907dd6afd407514aa8a1fac59a0761371d6d74da973aa1fd1a31f14a. Pas de garantie étanchéité continue ni de verdict visuel natif ; première recette native complète requise.

Seconde contre-revue indépendante visuelle Inventaire : empreintes quatre PNG et archive contrôlées, aucun autre effet manifeste, bande claire continue et résultats 396/396 corroborés ; aucune nouvelle image rendue, pas de verdict natif. Archive SHA déjà renseignée.

V7c assistance directe depuis0beed7e3, V6 native QA09c1febf88007d944665561fd9eaf9302a4dcd39 : 661/661,54 images,192.12m ; refus art mobilier domestique trop répété, revue SHA f521d5dd0143f2516d593a33de53db7945f35e9fc4218649a73bb9ee896c33fb. Héros/architecture/cap/lit/plan/routes inchangés. Carnet indigo à dos cousu, nécessaire couture et linge, folio ouvert pages courbes et dessin, lampe huile céramique, plateau plat souvenirs bois (ancien bol rejeté pénétration11–15mm), portions distinctes, pain entier/tranches, cuillères creuses. V7c note face signet corrigée. Exact owner e9f671a3f8ee556771af079dea5f76b8be69b475, registry c2492f41f9a5ac8f2d26ab84d62bab5bf22c6b99. GLB33972368f1223be0fdc16306478d631f9e4bf5b895381bada6e11d9710108a7c plan7968a6151239e3c125865c676396712fb3858ac7044f08499b670ad008e7be75 exact, Blend20cb7013ed0d71905c4511dbccd90c7ed1eed8685ac282c04ce9bcf12a4cf786, sourcec338009e0686d8b0eaf2f6c426d3c9e6a726a1ddf722ca12e98953f47becd380, fiche 59cae5266b751ddef34e525d3c4b1562c8371f59637cdad2ceef484be5b64dc5. 28 meshes161148 triangles16089544 octets ; 24/28 payloads exacts, quatre meshes privés seulement, 10 poses28 paires0 crossing, quatre roots0, profil UV0/normales/aires vert, 40 témoins supports ciblés tous impacts, aucune séparation positive min (contacts locaux intentionnels). Rapports c892814aaa456cecc841adb0f1d9a2555dcae241af97d10e9d77a409aa423431, 0e3910e6f88adc08649ca249d6f9c66aa8c8e8df5d72eb97fa27b8657f16920d, 669202acded2fec28ab85a0da1e1f43ecde0719160f9837fead4b1e5022eb74c, b03fd2e30eede13580ccb1713281b9d1f461975a58c53b7fe497b9a4793f5c2b. 8/8 PNG CPU indépendants favorables sur quatre poses communes, aucun nouveau défaut convaincant, native jour/soir intégrale obligatoire.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `d660030cacba76a12f9220061632d151d050087f19236d5e187b01c8d1db2f31`, plan QA `ccfefe5c39ac417a972e1c4f0dc03419d09fc16f82c1ecf8382ab3d10f7be183`, revue indépendante `a09d63d069ff023388b12a52e934db2297872b02386149da4e9932dfc6802eae`. Reçu de régression prospectif `8b1e9097991d70c8370b125769de581460a05412a2ad37b3d2ef6ec4a9b07bbd`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des faïences peintes E00031 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `7fe8256147c4df19b4f930e1eebc22309de3e5f9`. [Fiche](../atelier/interieurs-001-e00031.md). GLB `9672e856d50e8e05d54c035ba74bfc5f9367ac57d82bb2466d594e3008e7b56a`, plan canonique `30403b7c9c8b2587f5ef76e444350e8d552f7925565f142f80264606099e4c10`. Recette isolée : 668/668 contrôles, 44 nouvelles vues, 272.66 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 58/58, 0 vues | `79fbd8ea8ee6020747237b328f437d64572170a2b0d5cf48de6b29feea632c92` |
| marche | 186/186, 0 vues | `8ce69c5d181ae4c4b8ca8e7785942ffdfd1e3486f0506496a779cff1406df7b8` |
| jour | 212/212, 22 vues | `e8838fa537519ce956bd25c41f81aba4654878333c5ae3abfb5dfb172a6ccfb2` |
| soir | 212/212, 22 vues | `93ab88d98a300a1ce75367faea2635d37a3b03af35bb6bf081195294b43d9513` |
| Régression E00236 | 178/178 | `38cf0184e2f3281f56f00108db768f66d334727d91931dbd007b89ff8a837e45` |

### E00031 — Maison des faïences peintes — reprise historique V2
Pin V2 auteur `67c40e42a2f1ae8009fefbee077ff0ac6d9dd3e9`, descendant direct de l'original V1 `36d81c4e049a0bc20466b10cff65c2eb37f1b48a` sur `dot/interieurs001-residentiel-08`. Propriétaire réconcilié via registre f30e418a34662ec668d96547760ef4600bc1b52c. Fiche `docs/atelier/interieurs-001-e00031.md` SHA fce1a3eed4a07a1e480fa3a0509192002d3ce33e23984ff65750bbefa77a1c35. GLB9672e856d50e8e05d54c035ba74bfc5f9367ac57d82bb2466d594e3008e7b56a, plan brut9d90a9b735dd3997bd7a3c4b2489cba8827d1489ba5d97e1f4c0637ee86d413a, Blendbe56408760480d4fbd937356f5b51e069391a9fac783d6ec5de0c96c9bfe1e7a, recette80db392fbae94445b12c02d1f61c0aa3c1a766fb3bd946645f734219529b0bde. 5 fichiers seuls ; aucun merge main par auteur.
Adresse Cite8 ordinaire 2 niveaux ID100031, coque23.9986×10.8844, H3.7707/U3.0626, seuil(3275.963651733,1212.794371948), dehors(-.309846826,.950786487). Ancienne peintre de faïences domestique, motifs inventés cobalt/terre cuite, atelier peinture, vaisselier, repas et pièces privées. Standard antérieur à la finition renforcée, aucun nouveau mobilier ni refonte. Arrivée par défaut 0 rad face flanc escalier, V2 1.4409787148408733 rad cible table/vaisselier ouest, vue entrée alignée. 37/43 accessors et indices strictement identiques, matériel/nodes/scene inchangés. Six lots structuraux seulement (Appuis/Pans/Boiseries/Sols/Solives/Suspensions). Plan 4 champs : murs/pieces/orientation_accueil/vues (entrée seule), stations/route/series/lumieres strictement exactes. Reproduction no-op historique via mêmes deps d8819796, Blender4.5.17, Toolkit817e076 : GLB et JSON byte exact V1.
22/25 mesures cap haut avec +19mm air -> 25/25 embed 5mm (un socle central), 0/26 anciens rayons joint horizontal dalle/toit -> 26/26, deux cloisons 48/48 rayons bande ancien gap de20mm manquants -> 48/48 hit, 24/24 témoins sous bande restés hit. Correction de 60mm des surfaces en arrière du biseau, cloisons +25mm hauteur, caps haut remontés/centrale socle. Audit structure supplémentaire hors ROI : 54→54, 160→160, 941→909, 590→588 (aucun gain de compte hors zone, pas verdict automatique). 91 objets,259 paires,215 contacts volontaires historiques inchangés, aucun autre. 43 lots127906 triangles,0 triangle nul/normal nul ou non-unitaires, 1241 sondes portes,228 volée,1489 AABB points 0,94 enveloppes 0 hors coque,14 yeux support 0 warning, lint 0. Capsule station peinture .315m >.31 mais proche (.005m), .325 passages, 2 témoins .2868m au pied aller/retour de volée historique : native impérative pour statiques et marche.
A/B CPU 5 vues (10 PNG), 4 tuples exacts et entrée volontairement différente. Avis indépendants outillage/potions favorables pour cadre historique : palette pinceaux et vitrine lisibles, flanc préservé, aucune dégradation visible en poses communes. Pas de nouveau redesign, chambres anciennes facettées et drap segmenté non rétro-bloquants. Vérifier native vrai matériau/lumière, attaches de lampes, joints hauts, contact vasque/étagère/linge, passage E réel/carte2 niveaux. Rapport CPU V1 SHA5874c7c3e7bdff0c3935c87e56d86c6b16b43f26f993e75c98da981e2baaa2c0, V2 SHA28d4d1c63d45cd053e801c5014cac15119448bbdd107e5ed400260b7ebf86d8b. Stage `D:\Codex\tmp\Eclaire-Aincrad-e00031-reprise`, A/B `ab-0.jpg` à `ab-2.jpg`, probes exacts locaux. Aucun verdict technique/artistique natif préaffirmé.

V2 distant vérifié et CAS candidate registry 90a845e86ed5cc563cc5382a96a3585cf68c84aa. Replay indépendant scratch interlots 34.12s, 259/215 égalité rapport hors temps, SHA167eab8ecab7b25d08bc95e69e3b726d48f1bd55e6ec0a2c96b07eeba61b4ee3 ; 10/10 PNG vérifiées par hash. Aucun main avant native.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `06a09f78a9e4f429a96af781cf21de676249477d227fc6450e213a5846bd577c`, plan QA `ec9c835bf660c67a571847367308c7ef54b316d1af0d012d986e0aacf01610ad`, revue indépendante `3aece1eb5ab54ff021fc994ed03a218d2a9371539c4987ec7a0c48b53fd6503c`. Reçu de régression prospectif `836c2493152380c6a67d3e2d7a2845bdee0bc34d5d1461fe9f7c47bc91a369b2`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Atelier des ailes de toile E00246 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `e433d9749f02b02bbff9c2faece5549e80b233d1`. [Fiche](../atelier/001/e00246.md). GLB `0fa6411a318632509a815267b2f7ab97378644cf94604b9aa287d2079f4c6d6a`, plan canonique `5ad8a5596e98c45d69613d7a7f89f4ca4c6224da99048591153bcbea6d1802ac`. Recette isolée : 676/676 contrôles, 56 nouvelles vues, 186.44 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 66/66, 0 vues | `1b39b034bb14ff6aa41fea517d7f7322ef186821cbe61ec1841e257a8f80d11f` |
| marche | 182/182, 0 vues | `1cf8f5683370f93b64fa711943bde6c98b11ebd97809f0b394e668dec453dba3` |
| jour | 214/214, 28 vues | `0285566babb4aaac0a798714e8a8bc855929cb0fc47430597775e5c83240045e` |
| soir | 214/214, 28 vues | `fabdff45249fa19b756a36430fc2a3baad9af8c8a75131eb80aa31bca0b083e9` |
| Régression E00031 | 186/186 | `77afd803dcd6bc7c7f90c9aeec205c47713a5891c934b50918dda0bc82581852` |

# E00246 — atelier des ailes de toile — candidat V9, native EN ATTENTE

Owner CAS vérifié : branche dot/interieurs001-artisan-41-e00246, pin e5862a42a5a5a7edacf273cc40d7c379658096b5, parent exact V7 70ebca52adad9f08c0237618c1096a7e7aebf0a1, tree 2a4338494ef0ecd767e407ba1f4dd221d8af0fb0, registre candidat b5dd5a1e92f4b12456d4941b5d6fdb7c090fc9d9. Quatre chemins seulement, aucun main.

- GLB 0fa6411a318632509a815267b2f7ab97378644cf94604b9aa287d2079f4c6d6a
- Plan brut inchangé 93358429be5460d80ccd5857caca2e06dfac23213c2bb3c35483d5f677fce4da
- Blend 9895e6498d6fed07d681809e6fe8a9de00ed0e581e2763080ec428e69b7d54a7
- Recette 63616854e1be48bb464fddb8e3b7506fccb938e4dcda9e72045144473f17a98e
- Fiche docs/atelier/001/e00246.md 739f2daa1440212a607f57eceb144258b3c74948c8a657f1099fda0a718eeafe

V7 native QA 1441690fd4bb69c2c2f52773c28564da6c270521 : 676/676, 56 captures jour/soir, 186.44m, régression E236 178/178 et192.12m. Revue indépendante refus artistique ciblé SHA6c43335dcf0661f7be56b706142230c57d617ad98db3d8a7802cf3a033c5328b : anneaux facettés des oreillers, drapé raide. Tout le reste favorable, notamment arrivée et héros, métier lisible. V9 corrige uniquement ce lot.

Coussins rectangulaires arrondis asymétriques en deux peaux fermées, normales lissées et couture au joint périphérique ; quilt en 48×46, double peau12mm, drapé ondulé, coutures et palette bleu/vert/or. V8 écartée pour sous-face haute +21mm ; V9 sous-face minimum+1mm quasi contact, aucune négative, visible +13mm minimum, aucune paire sous2mm ou négative (4508 paires). Oreillers compression locale−1mm au matelas (contact voulu, pas pénétration visible). Topographie 2401/2401 et relief45.655mm vs29.147mm ancien. Analytique par paire, non preuve union/physique. 26/27 payloads exacts dont Appuis, seules données bed changées, plan byte-identique ; 10/10 AABB conservés. Profil bed31 038 triangles zéro triangle nul/petit, vecteurs normaux nul/nonunit, triangle UV0 nul. Blender4.5.17 2f5ec98689b8, export 27 meshes/91058 faces/19236292octets, source ouverte48/27, aucune dépendance liée, textures relatives vérifiées.

A/B auteur et revue indépendante favorables, 4 PNG mêmes poses logis et logis_general, 720x450, FOV vertical, CPU Cycles16spp, même lumière. Oreillers doux et cousus, drapé ondulé et relief crédible, motif conservé, aucun nouvel défaut visible dans ces poses, **pas** verdict native ni certification AAA. Dossier exact D:Codex	mpEclaire-Aincrad-artisan41-e00246-v9, ancien V7 PNG D:Codex	mpEclaire-Aincrad-artisan41-e00246-v8. Rapports/hashes détaillés dans fiche. Rejouer QA native complète jour/soir, 5 gates et revue graphique indépendante avant merge/main.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `9508829d4fe4b6a6765e0b4508e0388bdcd902832e5cebe89942ba137f8e5be1`, plan QA `16f9d2d2e0c902299f03225973ef8b9e5c44e7fcd8b56bc088e9289c6026e9f0`, revue indépendante `c9a012ba6d7041d1d7e6f14c14b7e31cd68e1f09b3bf5f31cd70e9856a275b98`. Reçu de régression prospectif `2b865903a958dd836be9d452000065751001bcbe568dd77259a95f9965587b26`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Joaillerie du trèfle d'argent E00028 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `b705bcfbd51c1c03ebf66af3f934b71771436917`. [Fiche](../atelier/001/e00028.md). GLB `7599577271165e3c5b097bb3713baf1eb768001cd63d80b90270508788c52ffa`, plan canonique `19e9dc675ab6e570b2029533475a5dbda4ed2ef2df9e877a7d8bde3607bc9929`. Recette isolée : 564/564 contrôles, 46 nouvelles vues, 144.09 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 54/54, 0 vues | `4910e223fffd0d09751a41a926246a38e08a54c56c6f7049a3a1fb37e536b636` |
| marche | 152/152, 0 vues | `8995e67dec89fd488710c650fefcc513b4b4e2abf6962cf8a9d09af7d555fd28` |
| jour | 179/179, 23 vues | `fbced5d8c47924ec144187c0ebcad8670591e7ff43cc4e5be8d42d57fdbf23ca` |
| soir | 179/179, 23 vues | `ec04b59fa55f340b840a1e1acc7eb5ebcf5ca49f778cd152baba3272e02aa19c` |
| Régression E00246 | 182/182 | `48c0ada12b31dfa5a5c9a1b077440bf8ae8e0dc73c8910a1158d5689470ac2ee` |

# E00028 — Joaillerie du trèfle d'argent — candidat historique V5b

**Préparation en lecture seule, sans claim/écriture Git ou registre, sans fusion ni nouveau verdict natif.** Ancien standard historique, pas la grille AAA prospective. Réexécuter la recette native complète et revue indépendante.

## Chaîne minimale exacte

Référence distante dot/interieurs001-artisan-07-e00028 vérifiée au tip c452993190f885cbd290b8dc286bf09976a443f5. Registre historique known_candidate non assigné à 6920e16ee9e047210a01f57b55ce982c2e28f514 (pas tip actuel), voir preuve e28-historical-audit/proof.json SHA 3c36f12babd671728d0dd0a569308a390e510a262cd85a6ca77eb4ee2db590c8. Reconciliation/claim par coordinateur seulement.

Depuis base ddc478c0d4fb409b392c7598abfa3a6f52fedf3b, 8 commits mono-parent successifs, tous exclusivement 5 chemins de E00028 :
1. f7497fff1ffcf346630cfce9a99710a4e64c6f69 — création joaillerie (4 chemins).
2. 52c3a65d1e492ff1a796fe2005c6476f77aa6168 — intersections (4 chemins).
3. 70abf46b41ba792760f9303c13652fb89d981a7c — fiche (1 chemin).
4. ab976e6c72c79b8f7a1ae66fc810ec1b68b89315 — réserve/logis (5 chemins).
5. 38a4c64420742644a58008b8eee05d3ec273a9bf — capsule/vue (3 chemins).
6. 6920e16ee9e047210a01f57b55ce982c2e28f514 — aiguilles des gemmes (4 chemins, ancien pin de registre).
7. 95410d4815f2b211e3c50de63f9cc0a9b7e2d44f — contacts bijoux (4 chemins, plan inchangé).
8. c452993190f885cbd290b8dc286bf09976a443f5 — erratum total des alertes 57→62 (fiche seule).

Vérification rev-list, parents et diff-tree un à un : aucun chemin partagé. Diff final 5 fichiers (1907 insertions textuelles, 2 binaires), diff --check propre. Aucun commit intermédiaire d'un autre lieu. Le coordinateur peut intégrer la chaîne exacte dans cet ordre sur son intégration, après procédure de réconciliation.

## Identité et artefacts

Maison originale non canonique, ID100028 Cite2 ; seuil (2576.669957886,1210.278143616), dehors(-.349226313,.937038410), sol2.326920033m, coque11.250488538×9.622068886, rez4.453786558 + étage3.436188587, porte1.528011063×3.029591352. Joaillière résidente fictive, réception et vente, colliers/écrins et pierres originales, îlot trèfle, établi lapidaire, casier tri à 12 tiroirs, logement haut distinct. Palette bois sombre, métal clair, gemmes et tissus verts/prune. 15 vues, 13 stations, 37 points parcours. Aucune façade ni autre lieu changés.

- jeu/art/interieurs_001/e00028.glb SHA 7599577271165e3c5b097bb3713baf1eb768001cd63d80b90270508788c52ffa, 8 613 456 octets.
- jeu/monde/interieurs_001_additions/e00028.json SHA ac2fa10656d4a5c6687f1a8770404d9c8ce95917d1626eb36d85bc8467f2912f, plan canonique 19e9dc675ab6e570b2029533475a5dbda4ed2ef2df9e877a7d8bde3607bc9929, 20 395 octets. Octets identiques depuis 38a4c644.
- sources/plateau/E00028.blend SHA 5a649f203c0d67f64dde06bafbbc763ee3f5e97d13e1ecff8916527649f5a4ff, 1 407 937 octets.
- outils/plateau/interieur_e00028.py SHA 428d7295fbbf090f1358febd8483eea1424a954ed67d234870488633e2425046, 24 926 octets.
- docs/atelier/001/e00028.md SHA fb110840e944c699752bc08ead00ef55fee0ef756aa5c2feef08d5c43cb101bb, 8 944 octets.
- Stage exact vérifié D:Codex	mpEclaire-Aincrad-artisan07-e00028-staging. Source export Blender4.5.17 2f5ec98689b8, 30 maillages/42 457 faces. Artefacts Git et stage SHA concordants.

## Historique et prévol, sans verdict artistique

Premier refus visuel : aiguilles démesurées à cause du sommet gemme .84m au lieu de h*.84. Correction dimensionnelle avec 60/60 cas de régression (5 rayons/hauteurs, 4 palettes, 3 coupes) ; détecteur heuristique V5b zéro aiguilles SHA fa80c1b7b72fad8a166975b574a539f48cd4808c0bf3f60757db93c7fff00882. Deuxième native ancienne V4 564/564, refus artistique car 28 pierres flottantes réserve et autres bijoux en jeu. V5b ajuste exclusivement contact vertical bijoux avec 81 alignements (écart max35mm, résidu source <1µm), plan et architecture inchangés. Rejeu comparaison GLB : 7 maillages modifiés en POSITION/NORMAL seuls (cabinet écrins, îlot trèfle, vitrine gemmes, commode échantillons, établi lapidaire, casier lapidaire, coffre finition), 23 autres exacts, indices et autres attributs inchangés.

**Nouveau contrôle lecture seule de l'asset exporté exact** : points bas de 38 vraies gemmes identifiées par composants soudés aux niveaux documentés, intersection barycentrique de leur projection XZ avec triangles de tous les autres composants, plus haute surface au-dessous. V4 10 pierres vente à +10mm, 12 réserve à +35mm, 16 réserve à +22.5mm ; V5b 38/38 points effectivement sur un triangle support, jeu maximum1.192e-7m (0.000119mm), minimum0. Rapport E00028-exact-point-contacts.json SHA e630e5e56185e3664d66654b2bb95ff59f416051c2d084e82b03a8c37b9bc22b, produit par E00028-contact-check.py à partir des deux GLB exact. Point contact n'implique pas stabilité physique, ni qualité, ne couvre pas tous les bijoux. Aucun nouveau défaut concret dans ce contrôle ciblé.

Rapports support-gaps avant/après SHA 125b45da95cf43747aba0f04112eb4f68abe29c116bb1b13a97d4cb7a50ed682 / 8d7f4a4b606fd16859a50ab27844ac7591231988abc57db345d47f67e299ab02, 89→62 alertes : cabinet 17→11, casier13→13, coffre9→6, commode16→11, établi11→7, îlot10→5, vitrine13→9. Alerte géométrique heuristique de composants composites, cadre/assemblage ; n'affirme ni flottement ni absence de défaut. Correction et reprise native nécessaires, pas de réfection arbitraire. Poses 36 paires /13 instances zéro traversée stricte (SHA 5dba8a106c00ae259388ead2771a5e7546d377b2e012412837d9f77686b7eb92). Contrôles historiques 174 sondes volée, parcours 37 segments selon plan, 28 repères libres, deux alertes proxy pied rampe, aucune gêne rectangle ; réexécuter moteur. Ancien standard artistique : supports visibles, silhouette, lisibilité du métier et espace vécu, cohérence jour/soir, circulation réelle, carte séparée et touche E aller-retour, façade intouchée. Revue indépendante toutes captures sur nouvelle exacte requise, aucune validation V5b annoncée ici.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `50908d1ed2a4ec2a7dc4c91ce7791723e21f8dda39b88810ce551ba1df8b9070`, plan QA `8c4e637c9ad7854f9216475dba23a35096f7b50c8d48bc90645aacc89f1ef19f`, revue indépendante `13431ce61be9fe2e645390853eb4a7949f0ee435c7b9d9dcc67711d06d1c749f`. Reçu de régression prospectif `15d08f90c0dc66050286d4d9555a1a12a299cc3fe1df8d6d89818d116899c79c`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Le brossier des passages E00663 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `abeb4e7ed2ebb6e8530ac6eeca88cf9021caaf96`. [Fiche](../atelier/001/e00663.md). GLB `2b21eca6ff07a3fc88e1fc02bc77b321ec7bac4246a7e5b438cf09200f5b6762`, plan canonique `c4b0b8ebe5fba6db2569261d3520589f9fa034da3990afd7f4d4a4452f38304c`. Recette isolée : 820/820 contrôles, 76 nouvelles vues, 211.68 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 106/106, 0 vues | `ddecdff4b7f30dc24dd90fb30f758c1cdf6561424b368482090d010bd5fde31b` |
| marche | 210/210, 0 vues | `550f02014bc33c43f83c47c6cebbd3729ae11aaaf878925e6b9d11818abdc9c8` |
| jour | 252/252, 38 vues | `65e445a6624c093472aef45ecbb7fa7146fed7cdcfa78cc44cec48577a0c8aa4` |
| soir | 252/252, 38 vues | `95c0bb4fa9bc47489df17764270d3452eeea62b47e23fb5fd1931bb8bb2b869c` |
| Régression E00028 | 152/152 | `c5e525d9b5aa636bb259a99be50c2876ecd347fa73dd35a7a70147410f17541a` |

# E00663 V11 — retouche ciblée des trois textiles

- Branche `dot/interieurs001-brossier-e00663`, pin `4688f63c86deaff0d92b7cab72a3181e13576fe6` distant vérifié, parent direct `6663aba370c81d0c7531e7627e97292b61f0187d`. Registry candidate `d12ca0c3f04f54adc3ee3e9e1f841b893b1ae342`, owner architecture-interieurs.
- GLB `2b21eca6ff07a3fc88e1fc02bc77b321ec7bac4246a7e5b438cf09200f5b6762` (12 215 444 B), plan LF `def590b726a2b05375867ec12bef538a1302077fb263155ec23a5b6d51a35226` strictement inchangé, Blend `d901c542cc434e5adbf3460cebd224208d8e0339c44761ff4f7f923ba3a9a03d`, recette `d985e12bc8bc042c24ce9d066fb624c1d9fb54deebfd2d539d367345d0876f0f`, fiche `82446bcf4d067eca2c72f60d2209a4277a16ab9b7849257eab20e74a70e7438a`. Quatre modifications seulement, pas de plan/route/moteur.
- V9 native report `eec56117e35f64cea322a1c6274cf9adeba7178194acd6f8a1bdb7b6f0516e1b`, 820/820, 76 vues, 211.68m, refus artistique ciblé couverture/plaque et 2 coussins durs. V11 drapé fermé 14mm, ourlet ondulé et retombées côtés/pied, rouge rectangulaire galbé asymétrique et vert rondeur adaptée tabouret. Palette, oreiller, châssis, Appuis, plan et identité métier intacts ; aucun changement UI. 23/26 meshes exactes, matériaux/nœuds identiques, 1730 triangles anciens lit (oreiller/châssis), 228 chaise châssis,356 tabouret châssis conservés avec tous attributs binaires et winding. Seuls ROI anciens tissus supprimés. Parité `e021678ebcbda88ebe9fb5b05245006f65b1bcdf7218681931bb69b0a36e480f`.
- Prévol complet V11 sans flags, 30/30 pieds/centres, 12 primaires distincts, réexport Blender4.3.2 SHA identique, 9 lots sélectionnés 0 paires coplanaires same-facing, spike0. 26 lots,123332 triangles,0 dégénérescences, normales0 nulles/nonunitaires, UV0 zéro/UV2 mixte et non entière0 pour les trois lots modifiés. Seams396/396, mounts35/35, quilt ROI4225/4225, relief intérieur21.85mm. Contact textile report `f838db9fe0b2aa896dd5de0040bef2564ac3d54c1f38e249e78f64856d75e597`: 3 volumes fermés avec zéro arête de bord/non-manifold/non opposée quantifiée 1e-5, couvre-lit intérieur961/961 dont 88 contacts±2mm, -0.49..+26.14mm écart, 0 pénétration>4mm, retombées au-delà x±.68/z1.02 avec 283/289,283/289,278/289 hits, y minimum .528/.534/.540m contre matelas .69. Coussins chaise121/121 écart -2..+3.1mm, tabouret121/121 recouvrement2mm, 0 pénétration>4mm. Support advisory 8 signaux du châssis bois identiques V9, sièges0. Échantillonnage et signatures ne certifient pas la physique ni l'art.
- A/B CPU indépendant favorable inventaire_001: 20/20 SHA PNG et tuples exacts, 10 paires 6 jour +4 soir. Vraie retombée/ourlet, motif et oreiller préservés, coussins adaptés aux formes bois, aucun nouveau défaut visible. Pair report SHA `aa4873b666cfad53bdece6e75afe1ef17f30e981c7917b5d00f53bd8dfffacc0`, sheets jour `c8a12fa48fe37de313757c57a29b720e91c0e8ce1fdf8dca2e11ef58f3b94349` soir `665f09f67b7f142f7055a323288e691ab2b2100568edf8747e04ccb9fa512509`. Contact + parité relus, preuves auteur; revue indépendante CPU ne vaut pas avis natif.
- Transfert `libfile_976b71b4b0b88191bc1b9a313d2a47d1` SHA `f0b432c399dbe7ee551ff65d1a18a0b67b57ade2dc2b5cc241904d6dc2a85a50`, 92/92 preuves + fichiers exacts, staging `D:\Codex\tmp\Eclaire-Aincrad-E663-v11-transfer`.

**À réaliser avant fusion :** QA native exacte V11, E et marche/collisions, deux plans, captures jours/soir et macros. Revue indépendante renforcée du tombé couverture, couture, coussins et rendu shader. Aucune fusion automatique, aucune QA native V11 annoncée.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `c2cc5114d6a0d880f3b4637b47c91eca94bc7da7d6e8fdf07e78355663f58f6e`, plan QA `9d7a50a8fdcc9537cdb5b9e64326b4b43e7330f71409acbce5daaa488ac22d41`, revue indépendante `9da380f4dd23603768b6bbfaedb000f87eed0747d95bb491712ab35fe351f9f0`. Reçu de régression prospectif `18a3a3d91404e886befa06505a77cfa29790394c9df69464c879092879bdf404`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logis des filets bleus E00021 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `1431b3f8b336e9631619232ddace45511913d16b`. [Fiche](../atelier/interieurs-001-e00021.md). GLB `49507c91a1dd417028e1fab728e7180df4552a3c03ea3be8cc18fc97b80e7f9a`, plan canonique `982ebd4de88478be347c178156e6c0541e6a7e767170d758213e8c37025107fa`. Recette isolée : 626/626 contrôles, 40 nouvelles vues, 252.12 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 50/50, 0 vues | `8daf3f17216aa9c884877cff110f1ed8a7e66dbcf2fc138f07f1137f00c73c09` |
| marche | 176/176, 0 vues | `d646e26c5cc55c27d3ac227368ee61141187f5900a8e7c333744c6edfb3d1de8` |
| jour | 200/200, 20 vues | `2da3f5da776ddfd502b57f14aa6a93b0e0353b1f8dc4e307a9f0754b1b3ef708` |
| soir | 200/200, 20 vues | `bfbea3a9419b15af368ed56831c2d804afbb9991f0ba0657a893c972c618cb7b` |
| Régression E00663 | 210/210 | `cb148a4d3523818c68b422cdc55a84cff4d18cb80c2df04d5e869598f2b2a834` |

### E00021 — Logis des filets bleus — reprise historique V2
Pin V2 auteur `c6abff159d95e88364c728faf4d68cd08bcc304c`, descendant direct de l'original V1 `7e108738b9cc00abe2efbea1652482cfd8fb8f10` sur `dot/interieurs001-residentiel-06`, ref distante vérifiée. Claim coordonnateur d1ce9f14cd687c4e9fdd3c0db74d74808f70f3dc, CAS candidate a792862e7f6e21fc21c6c2df67f847351d21f261. Fiche `docs/atelier/interieurs-001-e00021.md` SHA553e94eefb7854e5cf069ed2903845df2a1ca4449869f6d17a4d28b399c02812. GLB49507c91a1dd417028e1fab728e7180df4552a3c03ea3be8cc18fc97b80e7f9a, plan brutacc41a11119532f45b719ff15b0d9877a625aed2e6958eed0aa8b65ac6bfb1aa, Blendfe3da005472eb43259d102a4663cfb5058d482ae0c214d2b19ae12aa533f9282, recette76237c954d317e6981571b85e3f06f17493f2e2e6f31fb463184b1e4ea55d46c. 5 fichiers seuls, aucun merge main par auteur.
Adresse Cite2 ordinaire 2 niveaux ID100021, coque 21.835378111×9.745655174m, H4.517413885 et U3.485278388, seuil(3173.782192230,1203.533512573), dehors(-.327877517,.944720241), porte2.965622268×3.072872457. Logis ancien pêcheur/cuisinier familial, pas commerce ni canon, filets/établi/rames/stock/repas/lits. Standard antique antérieur à la consigne de finition renforcée, aucun retrofit de meubles ou héros. Orientation −1.374952115374697 rad et 12 vues authored strictes, atelier visible par huis. No-op recette même deps 86b7f9c4270f076189b76af9acfd301ff741ba55, Toolkit817e076 et Blender4.5.17 : GLB et JSON V1 reproduits octet pour octet.
V2 : 23/32 maillages exacts (accessors, indices, matériaux), neuf structure/mounts seulement. Plan seuls murs/pieces changés, orientation, vues, route, stations, lumières et series strictes. Caps haut air39mm 22/25 samples ->25/25 embed5mm ; 26/26 bords ancien retraite25mm vide -> surface ; deux cloisons rez44mm et deux haut20mm, 96/96 rayons bande ancien gap miss ->hit, 48/48 témoins bas conservés. Bords prolongés60mm derrière biseau ; haut cloisons +25mm / rez+49mm. Filets rail air75.5/95.5mm -> quatre petites consoles bois, 12/12 rayons engagement8mm mur, 4×40 contacts rail, 7408/7408 anciens tris preserved +112. Patère gap17.689 -> 5/5 engagement6.311mm et 578/598 anciens tris, dos uniquement ; frises gaps2.5/7.5/7.5/12.5 ->20/20 embed5mm et 5600/6160 anciennes tris, dos seul. 45 objets51 paires 401 contacts de fixation mur 66+13+322 tous dans ROI explicites, 0 inexpliqué. Structural hors ROI compte873→873 (49/222/0/602). Pot/rack/lits héros strictement exacts ; rack flute central cord contact et chaudron quasi-contact anse/pot .949mm documentés sans réfection ni conclusion flottement visible.
32 lots161894 tris, 0 triangle nul/normal nul ou non-unitaires/UV0 nulle, 1445 sondes portes,225 volée,1392 AABB points 0,48 bornes 0 hors coque, lint 0, source portable. 12 yeux authored et quatre custom support 0 warning, capsule .31/1.79 deux contacts .27765768m au premier pied volée aller-retour historique à vérifier, pas de dérogation. CPU A/B 10/10 paires exactement même pose (4 custom supports, 6 authored), indépendant favorable qualité historique : supports améliorés, silhouettes/mailles et usage préservés, plafond fermé et lampes cohérentes, aucun nouveau blocage visuel CPU. Rapports V1 authored48bd509a5a1e1eae1fa897a0e3107b1f55249c0c7d8c631bad7eea6d94a365ee, V1 custom35687964994fc48d75690e4cc510e696ba4d789e889bbc6872141a1e75b2a7ab, V2 fea4c926e5b96f2961cb1f4b33282dacb0ba23a9039ede668104398776ae3c24. Stage `D:\Codex\tmp\Eclaire-Aincrad-e00021-reprise`, A/B `ab-0.jpg`..`ab-4.jpg`; probes exact ROI wall SHA7b31413dfc5e5d9643e64661a40e3571d83ba6f16c3c39ec249784ebcc3c7894 structure947c8eea00f8c26110911c12b2536a50a3ceb7250d8759a81e2a1355efe97b44. Native impérative pour E réel, deux niveaux, marche, appuis, jour/soir, attache des rails/patère/frises et caps, matériaux historique. Aucun verdict technique ou artistique natif préaffirmé.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `7f3b26a78b40091da16283ffc2ef4e7ce20b3a2e254669eaa520eda62afadac4`, plan QA `4839d7905cf5c4f113c97b3d4865cc672afb176c79ffc6a0a283896863f413e5`, revue indépendante `e6d025a2e044e8be0264f96df492a09dca536206e3c4fa052cdd0f51fdc25b59`. Reçu de régression prospectif `13913b1cfb69f6aa5903ef92143722fca841ffb5db98637fb6540a92304b4e5e`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison de la rosace de fil E00020 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `7a95e69270eec293401a63cc18f758d3069bd2d6`. [Fiche](../atelier/001/e00020.md). GLB `4465a2a2961c1e6e95b4714e90e519d21e95eb075bbc39e7542da0adfa7bad38`, plan canonique `ec984e6bb644d3440a45b9c40fbcbf569792587ca72885c11b3d0cfc533b8406`. Recette isolée : 558/558 contrôles, 48 nouvelles vues, 193.14 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 64/64, 0 vues | `5305d946a43e1298478826bda74a79ec88394a73f00ff789460c7c52ca268033` |
| marche | 146/146, 0 vues | `8030052dc1736f12e55309f0f66c52dbf2ccf6a4298035ac50e12a6293b4c66e` |
| jour | 174/174, 24 vues | `81c51b4d636bc151211d4128191449bdadc9ae6a2b97bba3a537d34ceda4fedd` |
| soir | 174/174, 24 vues | `4642ff11dddb52365d502c6e99a904b00827168be809fafee5b10f28929ea3e7` |
| Régression E00021 | 176/176 | `31808b3d1bdded25e37ce4e566d6d870ea792773825410d3003bec8768a9be3b` |

# E00020 - reprise historique V3 / candidat avant QA native

- Maison de la rosace de fil, porte 100020, boutique de broderie, atelier et logis sur trois niveaux, invention non canonique. Exact pin candidat `dcec4dcf5d93eb0b5ea2901cee4162c9c362973f`, parent historique `565bcbee2de708839fc4f6ea8e6666b81fde605b`, branche `dot/interieurs001-metiers-04`, registry CAS `94277de91278fd77988f6e875acfc856a868abb1` owner atelier-potions. Cinq fichiers seuls.
- SHA GLB `4465a2a2961c1e6e95b4714e90e519d21e95eb075bbc39e7542da0adfa7bad38`, plan LF `a1f0f1d8ce2b4245406879e74c4fc10a40e1bd6dc6594e71b906d70710b6465f`, Blend `422820aa21ecdcd21770f2d662a0a820b723ec6219f61e7901fb849a0b9a143d`, recette `71e6f5437698a1b4b208ceb6cd771471c4ddb8380d083c727e4bb3397c27b917`, fiche `8d6821ce925d18b6eceaed6635392258102b8e87e6e86f6cb6322bf04517a4c4`. Valeurs verifiees des blobs Git et ref distante.
- No-op de la recette historique au pin exact : GLB7f929fb0... plan CRLF59e8b8c7... reproduits byte-identiques ; canon Git LF5b4d1575... . V3 29/34 meshes exacts, 32/34 exacts V2-V3, materiaux et scenes/noeuds exacts. 34 lots 98116 faces 227614 triangles stockes et 22160136 octets. Identite metier intacte (MannequinsDeRosace, FilsEtEchantillons, CadresABroder, RosacesEtTissus, mobilier), ni retrofit AAA ni modification de route/portail/identite de carte.
- Corrections : quatre caps haut 20/20 rayons +49mm air -> -5mm engagement, bande laterale de plancher/ciel 0/24 ->24/24 hits ; orient yaw -1.30 sans deplacement ; ancien panneau traversant fenetre deplace en pan plein (neuf echantillons support 0mm), lampe dans rayonnage deplacee x-4->-2.1, maintien intensite et cinq echantillons de support engages. 910 anciens croisements de 102 paires AABB -> 0 de 95 paires, 32 objets/poses. Pas d'augmentation hors ROI structure de joint/engagement, cinq meshes modifies sans degenerescence aire/normale/UV0. Capsule analytique 15 stations+15 yeux sans alerte, quatre rapprochements historiques de raccord volée .2702/.2760m inchanges, moteur obligatoire.
- Revue CPU independante Outillage favorable sur huit A/B, 6 vues plan+2 macros diagnostiques : arrivee metier au lieu du flanc, panneau propre, lampe distincte, stock et objets preserves. 16 PNG originaux SHA de manifeste `697f4561e2cfb797231f2e73a5f88a25186c2bf3dfc229eef5f3e8fba23c1287`. Dossier preuves `D:\Codex\tmp\Eclaire-Aincrad-e00020-reprise` (rapports, no-op, v3-review, v1-review, source et plan). 1 macro noire diagnostic volontairement exclue. Aucune recette native V3 ni jugement AAA ; entree E, sortie E, parcours entier, cartes 3 niveaux, captures jour/soir et revue native historique obligatoires avant fusion.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `822846af6a1a78c93e54fcef3f1d6f761886163da4a46c2a2bf27e9733d3520e`, plan QA `a9378882b085895168e91e59434c901a4032b006ade399ed26952a0adc090d63`, revue indépendante `69873e6f683cad83c6ef42a93060405c48900f042ed4a2d2e8be25ed13013832`. Reçu de régression prospectif `27864ed1dd7b99f88b8057d93dfe0b875f9278f0a286315af637202036e65129`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logette des sièges retrouvés L0004 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `112529c2da56f39f65a5c0c3ee45fed960bd3fb4`. [Fiche](../atelier/001/l0004.md). GLB `a98a415d9b545dac81951e2bf70c280b8d4e71daa936868bc61c90b428c3a280`, plan canonique `42224410ee1df10f18de449089a8c17bdcd5484e80401cd0660459f0638034d7`. Recette isolée : 475/475 contrôles, 48 nouvelles vues, 99.28 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 71/71, 0 vues | `a97afb11aa1964c0807bb2a8773a7cd119a4b60c56644c6efed05e228db67ff7` |
| marche | 116/116, 0 vues | `8fad885456c7e0bb38c29949647744ec7f95c0d4c0a36e8a2e495611aab11795` |
| jour | 144/144, 24 vues | `c761716ce193e1a01535c221ea2c89faedfe9e89ea9cd80fdab0dd89f9528a45` |
| soir | 144/144, 24 vues | `611b66579d80b0d4fb8f441d3caa22460b4b72065b4ac43a76d6cff9f643adf8` |
| Régression E00020 | 146/146 | `58a196e6eeb63cd317d6bdaeeee1595f4fbfa547e22a5e268f4efade9b3eddae` |

# L0004 — résumé de finalisation / candidat avant QA native

- Pin candidat GitHub `92b2a93cec79d22a0ffa80389b6991ef336c06c1`, branche `dot/interieurs001-metiers-34`; registre candidate `03909bc32be1f32bc081a94d61a32518243fa60a` (owner atelier-potions). Porte 300004 Logette5, « Logette des sièges retrouvés », invention non canonique, carte indépendante, atelier de rempaillage et logis familial. Cinq fichiers seuls.
- SHA GLB `a98a415d9b545dac81951e2bf70c280b8d4e71daa936868bc61c90b428c3a280`, plan canonique `6058c69d123d0a25b9c1fba14b67c1ba83525b732534f7262fbb65ba85e5e064`, Blend `9de3468fcae39ead36d3dd704a44887d39781c64d1fff24690fcc4bf33b9fe64`, source `33ab4bc285fd359ce8833ad445a790c8d7918c77760748591569429249367d96`, fiche exacte `bc6b190dfad4978b9d38a191faa4d4d90d3161079e4d51e0543675a0673ad248`. Vérifiés par `git show`, textes UTF-8 LF. Fiche `docs/atelier/001/l0004.md`.
- Prévol CPU/triangle, non verdict : 45 poses principales, 106 AABB statiques / 15 dynamiques, zéro traversée non expliquée; extension fenêtres/tapis 64 poses, 30 statiques /15 dynamiques, zéro non expliquée; 2623 contacts pieds/tapis strictement ROI (10 paires, 0.4–20.5 mm de hauteur). Tapis/structure 6 paires zéro. 9 luminaires, 32 statiques, zéro non expliquée, 290 capuchons d'ancrage localisés. 20 cibles appuis, toutes 1–2.001 mm et near_contact_observed. 20 repères capsule .34 m sans surface trop proche, 16 caméras y=sol+1.67 sans warning (deux témoins rampe attendus aux indices 2/13 du chemin, transitions non couvertes). Caméra min0.916m, aucun rayon <.6. Normales sur 68 852 triangles de 24 familles propres zéro négatif, six profils UV/normal zéro défaut des métriques déclarées. Ne vaut pas validation native.
- Review indépendante aveugle V4 contre témoin V3 : tressage, fauteuil, assises, tissus 4/4 préférence finition; lit indécidable car tête de lit devant. V5 = GLB V4 byte-identique, les deux lits tournés 180°, les deux AABB murailles epsilon 2.22e−16m, route identique; mêmes contrôles de traversées et recadrage ciblé indépendant lit1 A final, lit entier lisible. V5 plan/témoin byte-identiques. CPU n'est pas Godot; revue native complète obligatoire. Fiche détails et preuves images hashées. V5 pièces primaires propres `SerieSiegeRetrouve1_0` (chaise tressée), `SerieSiegeRetrouve2_0` (fauteuil garni), `SerieCadreAssiseSieges1_0` (cadre en cours), `SerieBobinesSieges0_0`. 60 lots, 73739 faces, GLB 15 052 384 octets ; 152492 triangles uniques /197394 occurrences rendables hors Appuis avant culling.
- Dossier preuves local `D:\Codex\tmp\Eclaire-Aincrad-rempaillage-stage` : `poses-05-report.json`, `windows-tapis-05-report.json`, `lamps-05-report.json`, `camera-05-report.json`, `support-04-report.json`, `capsule-04-report.json`, `viewfeet-04-report.json`, `normal-04-report.json`, `profile-04.json`, `blind-l0004-day.png`, `blind-l0004-lit05.png`, `visual-final04`, `visual-final05`, témoins correspondants. Source éditable + plan + GLB exact branch; rien à fusionner avant native QA, E aller/retour, carte, parcours et captures jour/soir intégrales.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `921661dc8511c2ecf386a8e3e96770d7b590f9f2bb74e64252f0f6c2606dd7d5`, plan QA `7b0de0df955315300fcdb058d67397ae724240ada8da17f75a6b7e0e295e209e`, revue indépendante `73d9b3e8d00982aca2bd685c73facba5783d83c2d5334b5d4c82e7f4c0fb1904`. Reçu de régression prospectif `f3116f3a2d9948840d88a9bd72d032052612dff39aa4406fb4ed45c4675e9609`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Les fleurs du seuil E05109 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `540e9d2543b1723d137d9f95a77b4fa954f984c0`. [Fiche](../atelier/001/e05109.md). GLB `cb7a97672cd13a2a6e501220f8cb12ed1fc3dbd89a2ab9bb1044a7902965b754`, plan canonique `0591ea476d5bcccae4bb3fe3aa8c206fa2985d2c3feedf85a3860fa822a5edf4`. Recette isolée : 705/705 contrôles, 66 nouvelles vues, 226.52 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 79/79, 0 vues | `87513427a63f0d8f5b7b095c68bbc54951d72ec5894e217c9a371529264655ec` |
| marche | 184/184, 0 vues | `bc70f225e673c79f96194f9a8c8ff272245daf9af4c0e840bd1208a547b95c0a` |
| jour | 221/221, 33 vues | `6d70c63e4f41c39fb1057694702082f91791e57cb4a254aaecca9880cdb65021` |
| soir | 221/221, 33 vues | `ea72704cc35051a9393430b1d83ac85dc6c420b23f2c4a03226d706747438e4c` |
| Régression L0004 | 116/116 | `7d03d03b1902ac463388ff582a4067d4cdd77241c06b2a229e18a954e0963353` |

# E05109 V6 - appui textile prospectif

Atelier floral non canonique, candidat V6 sur `dot/interieurs001-florale-e05109`, pin distant `57477dbba866cbd70c8092d40f455d174f5b517c`, parent direct `81ca5236699edfdc16f975b749dc5eca0406da2e`. Registry candidate `e95e7ab0739766da6e8baa40c514739bfa96557d` owner architecture-interieurs. Retouche preventive artisan assistance, adoption owner apres revue independante et verification.

GLB `cb7a97672cd13a2a6e501220f8cb12ed1fc3dbd89a2ab9bb1044a7902965b754` (58 763 404 B; meme taille que V5), plan LF `08b8b75ee20cdef4d2e60589624060f09aa7a228e36db3de4ef5198cf85254cb` byte-identique, Blend `c6cf5eaa6350ee642824f4a4ce1e910b8bec745333da0ab10d72e30b7dc03fb4`, source `152979895f8ca23b4fad50bcbe864c4afd1f3609f6962ef4f6cb032e60ddb6f2`, fiche `c7c2c46d66fc0fcd29a4e1c1ee0b7807181e747e05ac5574c6e05a6a3a23df3f`. Exact 4 M uniquement. No-op Blender4.3.2 baseline GLB et plan identiques. Owner relecture des accessors/index brut confirme 26/27 lots exacts, seule SerieLit5109_0 change; materiaux/noeuds exacts, source deux offsets Y -26.8mm, commentaire seul. Couette et etole ensemble, oreiller et silhouettes preserves, Appuis, plan, route, metier intact. Aucune retouche toiture; quatre bandes et temoins vertical 396/396 V5.

1278 paires projetees peau inferieure a aire positive entre matelas composant7 et couette8, min27.793→.993mm sans negatif; dessus min16.993mm 1248 paires, 57 paires sous2mm. Oreiller min0, etole compression faible deja presente min-1.60mm et max+4.78mm, aucune nouvelle penetration. Rapports auteur clearance `76632109556b893091c47ecd3c00b2d40083a7c896bea0c31507033efa43d443`, parity `c77fdad371895f972e184d1eff8c12781556619fd9903a5584ca2f520a70148b`, finish `5837d3f3e70f62bbc0d0b70de2a2960259b4c868040e73bc2754e1c84d53385e`: 5396 triangles lit zero degeneres/petites/UV0 degeneres/couches UV2 non entieres ou mixtes, zero normales nulles/nonunitaires. Projections paire non-union et ROIs selects, pas de certification physique. 46/46 poses visuelles, max erreur1.07385e-6m.

Inventaire A/B independant favorable: 4 PNG rehashes, detail_lit jour/soir memes tuples et reglages 640x360, Cycles CPU4.3.2, 12spp, seed42, 1 fil. Descente discrete et apparence de support, aucun nouveau trou/bande/intersection convaincant. Jour V5 `f2afa67d6d343e20f3c94e3dc9aae56b74cdbf36bce860d5b9a001f5f59abe7b`, V6 `01a6bbc89ceccff6c8d404d1f974cf593bef0dc73b94e8232fe1134c4301d03a`; soir V5 `6676acbc1ef60560c97a33ead5dab5907cd116126a3a4145437e06fa0017203a`, V6 `8e07da77cd6d042860fb354516d99adff3c31809a623b0a675050a682cd031ad`.

Transfert `libfile_11b9f0dc47988191bac99fa42e47c654` SHA `c7edaefd208788c76d4b176d68769efccdab3e92d7f54f1c918e8a64eaa7113c`, manifest `5ea0692ecdb21a4f6f03572a0fdf363eafc4182f7dab5f198775da539ff98eb0`, 18/18 fichiers exacts + manifest, staging `D:\Codex\tmp\Eclaire-Aincrad-E5109-v6-transfer`. GitHub advisory warning GLB56.04MiB (same size V5), no reduction.

**Candidat, pas validation native** : banc natif complet E, plan, marche, captures jour/soir et macros, avis artistique independant. Aucun jugement AAA ou fusion automatique.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `1c4ea79c0e4615510f7b78a83f64b0726f783947b3d36df37e38b28d8c934710`, plan QA `af9c6e9652cd44d5bf5a43347afe63a84bc1903877ef1ebcb5bd0ee8f41904e0`, revue indépendante `c4142a89d2d8f5d8581f300cffd94f556d7231d98ac886a7c3aed3d4669e9f45`. Reçu de régression prospectif `9b53e3a920ec9075b91fe7fde0606f1d2b09cef740d4c6f8b750f825e5d4a6b2`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## L’atelier des plateaux et des casse-têtes E05219 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `8780423f3b8019ea2876e5deead0cbebb52893e0`. [Fiche](../atelier/001/e05219.md). GLB `d61483450cfac754a8731c4b6ace165346bcb55ff391c5015fab5da0512b17ac`, plan canonique `8cc106343733d1b94df3d703d16d754cd927e9ce6baed897bc7553e8d80d5c4a`. Recette isolée : 993/993 contrôles, 80 nouvelles vues, 404.04 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 95/95, 0 vues | `1f91f22206c05638954b7a980a85fa294c293da4fbd64ee53cb7c89c9dff1c0e` |
| marche | 270/270, 0 vues | `b3fa05be08b7d4da0747720d7f3276cd0f4de9a8be456eeda19fb7c5747540f4` |
| jour | 314/314, 40 vues | `0ec1889a2e7c9fb28f51c39174d1909f10272f65427db9af771340b878d5f66a` |
| soir | 314/314, 40 vues | `6f6ef52fa54eb77b14072ae23751039ba905e3d2737b8b576ca17895099f79f8` |
| Régression E05109 | 184/184 | `c3bd0e52aa8e54412a00114f8d0cb00adefab884c4629d911bff1293b05ac18f` |

# E05219 V9 - retouches preventives de contacts et textiles

Atelier non canonique de plateaux de jeu et pions sculptes, deux fonctions, trois niveaux. Branche `dot/interieurs001-plateaux-e05219`, pin distant `0946449da3981c554b948a7ca5e5ec56dc9a1150`, parent direct `f627264accc5c50dcf9b313244ae0694bf7eb0a3`. Registre candidate: 51bb0b60903067505a5a0356069b74e11b2848b9 owner architecture-interieurs. Correction assistance atelier_potions, adoption owner apres revue independante et verification.

GLB `d61483450cfac754a8731c4b6ace165346bcb55ff391c5015fab5da0512b17ac` 14 053 840 B, plan LF `3001f9337e012a32706a2601f85a224c617d960db05dd8c5a47293ca0758f012` byte-identique, Blend `0256abdc08d992bd66da5df8811d742a402e98b234b4b97aae1457cf0e99086a`, source `2502614691111b1923c95c0562c456d10a024007f3b45e875698155794c621a6`, fiche `2d9396f654238be3562767b811fac5ffef27aa72444f97a090a8b27edd10b8c3`. Quatre chemins M uniquement, zero plan/route/moteur. No-op Blender 4.3.2 V5 exact; reexport V9 exact. Owner relecture raw accessors/index independante 29/33 exacts incl Appuis, seuls Banc/Lit/Chevet/Repas changes, materiaux/noeuds exacts. Source limitee aux supports fixes, gabarit historique du banc garde et refuse drift >1e-8, trois portions distinctes. Ni heros ni etage ni facade modifies.

Correction textile V9: couette V5 32.119..63.951mm et plaid banc20.96..60.86mm de jour (2401/1681 samples), V9 sous-faces -1mm dans support a chaque sample central, sommets min+13.171/+11mm. Couvre-lit 4225 samples sans sommet sous-matelas; banc41x141 5699 impacts ancien V7 388 sommets sous planche/min-21.9mm, V9 zero/min+11mm. V9 retrouve vagues perdues V8 par epaisseur variable. Pieds repas gap +31.183mm -> tenon engage23.162mm, chevet +5/+15mm -> -5mm, pieds banc+10mm -> -4mm. Trois portions distinctes (bouillie/potage/legumes) ajustees fond bol min +26.881 -> -.432mm chacune, 877/1313 echantillons quasi-contact, 11 garnitures contacts locaux 2.1..4.6mm. 19 paires transformees de lots visibles zero traversee stricte V5/V9; 1188/1188 impacts rives boiseries, 396/396 interieurs, 55/55 lampes engagees; aucun changement structurel. Mesures auteur et ROI limites, pas de physique universelle ni de verdict visuel natif.

Rapports auteur rehashes owner: support V5`21c891ab346aa6dfe8a1a3c633b6c4d82f152a0e0d508f68334bbb07670953e0`, V9`dd800857aa3443fece424165ba04b96da604b76c66fba70ae88435243e6fca84`, edge banc`e2b44968090630002c2eae254f8fd84a101c663d04a64d42f2451d9540b6ceca`, inter-lots`b210731c9496dec45b35ae49edd911699a2306dec1ed9e0aeaba2e62ac99f799`, parite`73615f147d4e70143544ca67b5580c779948902a74f8e65b22173739466ddbbf`, finish`31f30bb915c0c8a15a2a9469185b1f4da215e9ff9f167008b6935b83bcb5597b`, rives`1df3ad307a670c302aac9e6c4aaf9ea00069e5e89c62f9ff2d5d5823c4f81cf3`. Quatre lots retouches zero aires nulles/petites, normales nulles/nonunitaires, UV0 nulles. Prerequis V5 prevol 31/31 stations, 15 familles, 18 statiques/56 dynamiques (historique, plan/appuis inchanges; V9 natif obligatoire).

Contre-revue CPU independante aveugle favorable: V8 choix repas et joint (hero sans preference, aucune regression) mais V5 preferable pour vagues; V9 retrouve vagues, B/B preference face V8. V8 joint/repas exacts dans V9 parite, pas de pretendue visualisation V9 chaque angle. Planches `b4c93866bef4e918b268aca4ca3fe0b32407bb0c89ea67d644f7063359e9420c`, `371322392ef8feeafc3889924c9927eeb9195a39837decca5a2eb224e5876d44`, `7fa716e7ae8e54c202195349aa248c1f86392296cef8e93d28cade089da48dc6`. Recu V9`006dd571c8c2c63feb4bd234909c6faac43476f54ef93f6e778c4ec40eb32037`.

Transfert `libfile_04ff9dd24f608191b0e28917191b02ea` SHA `55b781bbb719441c75440f8d59a543291cec0f191b0a0c55849619763796054f`, 60 fichiers CRC exacts, 5 SHA candidat et 11 preuves rehashes; local `D:\Codex\tmp\Eclaire-Aincrad-E5219-v9-transfer`. **Candidat non valide natif** : banc complet E/retour, trois niveaux, parcours/collisions, captures jour/soir et macros, avis artistique independant. Aucune certification AAA ni fusion automatique.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `e23fb223d1d2204a34f4325c5461c78fcd81dfd3357148be512adb59ad271389`, plan QA `f412168380da215f0b1b0dc16b743a20444f4a64032c62e7cfff22137bb376cd`, revue indépendante `180446a13cdc0d16cf16f17dcac10f1a50ab3a8d542720fbe192e78eb33e8901`. Reçu de régression prospectif `e2ca41fc1efa49bf1ae833f132d0e6fb533272f8f43ee6ee057f9b422bd1b60e`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Mosaïsterie des ondes E00032 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `6d0095c6e02e4b87fc8512f25e2c515a99d02590`. [Fiche](../atelier/001/e00032.md). GLB `0be073f83047ac5e2074ea40d8f5388d0d46af567ac3af3f5e1536e8ca944e9b`, plan canonique `4f60cc82b728c929a6e187aabdca9fb6e8e5289a8a3974df020c19741034ea5b`. Recette isolée : 646/646 contrôles, 54 nouvelles vues, 209.90 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 68/68, 0 vues | `0d6fbb82217332f4daa91fa0fb11ecfe1ee54f06e94693d86a22f1d315e3b6dd` |
| marche | 172/172, 0 vues | `62274826dcc98e2700024efb479f3a1f18258c9dad2e91875eb0f85bca328060` |
| jour | 203/203, 27 vues | `bf0aded45ee9b1754db0e7c579983e36fb129d6531f68fa82322424c18f752b5` |
| soir | 203/203, 27 vues | `3e4202e3aa9e0eadcf8f1d06b729de9d998e8ab8d30af60ea54bd334fb15de74` |
| Régression E05219 | 270/270 | `445b6e4efaee9736257ffa4ddce4b6b9e3d67fc3fb0a03abf74605ab792fb49d` |

# E00032 V4 — candidat historique, finalisation à venir
- Branche distante `dot/interieurs001-artisan-09-e00032` exacte `ecbf27d0702b17d0b9e28a5e0893331a9126d11b`, parent `1927ef0a9ea5d553909eb00fc6b9f204e30b494f`. FF seul, cinq fichiers exacts. Registry candidate vérifié `7f6a94e15cd3c3b0f7cc3043bf1d0561c7ead80d`, owner atelier-potions, historique claim conservé, parent registry a2c2daa0555c6110f3fc52761f1c11479d1e3819.
- Porte E00032 ID100032, Cite8, Mosaïsterie des ondes (invention), anciens standards préservés. GLB **10 631 840 octets**, 34 maillages, 50 159 faces Blender, 107 748 triangles uniques, motifs et métier inchangés. Fiche existante `docs/atelier/001/e00032.md` complète.
- Reconstitution historique et reproduction V4 par Blender 4.5.17 1 thread GLB/plan octets exacts. 27/34 accessors/mode/indices/material exacts ; sept changements Appuis/Pans/Boiseries/Suspensions/SerieCoffreLingeOndes/SerieTableTasse/SerieTabouretTesselles. Nœuds, scènes, matériaux exacts. 43 waypoints, 16 stations, 19 cadrages inchangés. Plan uniquement murs, un point lumière et une pose applique. Aucun mouvement de façade.
- Probes physiques : 15/15 suspensions hautes −5 mm vs +97 ; 25/25 bas inchangés. 528/528 périmètre quatre hauteurs/tous bords (264 intérieur du joint, 228 manques anciens). Appuis +43 mm haut uniquement, 360 triangles remplacés. Interlots 189→12 (52 paires testées, résidu ancrage plaque Pans seulement), V2 fenêtre refusée en prévol, V4 applique au trumeau x−3.9/y−.35 avec lumière. Aucun nouveau témoin capsule réelle .31 ×1.79, les 2 témoins .324 et cinq segments rampe historiques inchangés.
- Pieds table min .057 mm vs22.5, 42/49 points appariés par pied; tabourets nus ≈0 vs25mm, tapis −6.5 identique; coffre ≈0 vs5mm, linge −1 vs +4/+11mm. Tasse turquoise véritable cavité (fond.865, rebord1.003 m), centre tasse/assiette appui −1mm; 32+24 intersections aux deux jonctions de poignée. Six profils surfaces visuelles 13 680 tris, zéro défaut aire, normales/UV par seuils déclarés. Portée diagnostique, pas garantie native ni artistique.
- Revue CPU comparative Outillage indépendante **9/9 favorable** (repas, montee, descente, logis, entree, pavement, assemblage, chevet, reserve), mêmes caméras, tasse ouverte, applique dégagée, héros et logis conservés; pas de nouvelle dégradation grossière. Renderer Blender Cycles 560×315/8 samples, 1 CPU, approximation lumière, aucune QA Godot/GPU. Rejouer E entrée/sortie, carte dédiée et déplacement réel, profils jour/soir complets, avis indépendant natif avant publication sur main.

SHA exacts:
- `v4\jeu\art\interieurs_001\e00032.glb` : `0be073f83047ac5e2074ea40d8f5388d0d46af567ac3af3f5e1536e8ca944e9b`
- `v4\jeu\monde\interieurs_001_additions\e00032.json` : `37d2e69c96f0b6461bbfed1ff8df005218e229460abc7be3ade4e264978c33e4`
- `v4\sources\plateau\E00032.blend` : `ff225a09ae207c41ef7f1189529a52444ecc4de07c2b657e2603df0b49fdc827`
- `src\outils\plateau\interieur_e00032.py` : `182df9687c3b33b4d8478c36e5284cf7c0d3cd94528032a27540f28005a293b7`
- `src\docs\atelier\001\e00032.md` : `a514ca9cb29c99379ae6aac01a6b63af8c98ff91bdb8430daa297bd504bed7e0`
- `probe-v4.json` : `82dc8f59d36f6dd41586ef7a23e412e8d6d66640f4984a84b9d566e67099874f`
- `cup-v4.json` : `e0721cb14758f95f817750c0801688506b1757b8c8e173ad877b2de3d9acf200`
- `parity-v1-v4.json` : `c1bf4dbfbdbba3e75f204c2e045836262ff6b84bb7f7d105e6dbe0350b94af14`
- `v4\qa-residential-full-interlots.json` : `4abfb34ed379cda772aac39ae940ade019c767e6d08c3b59245da5e8e7c93762`
- `v4\qa-capsule-vues-review.json` : `abea191f4214176f6bc83caa93ca5efd179c6a3886cb3f52cf0fa0799a542bc5`
- `finish-v4.json` : `1b1a954982044dc16828fb24b4ee35c3a876e8d55f0d14d7e4b63a5dcf748f91`
- `visual-hashes-v4.json` : `daf0440d11989db9941e2ce405c24d121ef9b06eba15710f584751650b06bf1a`

Dossier preuves local privé : `D:\Codex\tmp\Eclaire-Aincrad-e00032-reprise`. Original historique `D:\Codex\tmp\Eclaire-Aincrad-e00032-preflight-historical` ; préserver baseline et échecs V2. Aucun merge main ou GPU réalisé.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `32f6e83e68f0bc92438cd19b78ab27b717cf308179729e82d3ccee2c7c82c55d`, plan QA `db647da0df1c0410fe5187e2224031c065b63489d3b8d8ab173870614336eeea`, revue indépendante `790e154569f4071fdd7bb89baa6527c54d2bd8b7294240846afc9c3b8b553519`. Reçu de régression prospectif `ee45a9e3745cc703e699ed8656e9cc5c84da2974293f8b9ad38ba3372756442f`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logis du gardien des heures E00037 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `89783b9c1fa207be554a1970a7572e7e3443f0e1`. [Fiche](../atelier/interieurs-001-e00037.md). GLB `ddebefc30fb5a1356a92f8487fcea00b72b51bbafb0594b72e00c04e43bfe0f6`, plan canonique `ed55ec085c1e70715879a79a865e51e4f43e767698e5879995bba7e93b9ff1d5`. Recette isolée : 713/713 contrôles, 48 nouvelles vues, 218.67 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 63/63, 0 vues | `e6826951de02804cbe118ee67e74cc016e2c0a00826ed8658f4c9bc4e919412f` |
| marche | 198/198, 0 vues | `7523c8cfa7efebe10ea5a4c33b3d4bd49479ae174ebe2880a3bd0ce8b1f5d7b5` |
| jour | 226/226, 24 vues | `e2edf800129cf0c88a14a0914c2cf05f18c6fb87fec5b7207c2fb22014a47572` |
| soir | 226/226, 24 vues | `bbc78093e05b9a2ecb4612d41ede1de2c2e98cce151d998d09182f6af133990c` |
| Régression E00032 | 172/172 | `288e1b10db7d3e2289d63cfa5f8423d6f34ff24e5a35d46cb39ef705c3eb3c32` |

# E00037 — Logis du gardien des heures, reprise historique V2

Pin candidat `ad96e1219b9ef449c147dbe5c22db8a6e4ca8255` descendant direct `04d6b846ad2b2e19e562b7023a4a41b8425e9e4d` (branche dot/interieurs001-residentiel-09). Prévol et revue CPU favorables ; la recette native complète reste nécessaire. Fiche `docs/atelier/interieurs-001-e00037.md`. Création ancienne non canonique, ne pas appliquer rétroactivement la grille AAA prospective.

Artifacts exacts :
- `docs/atelier/interieurs-001-e00037.md` : `00185f4abd1f1e421fbe2d821cb0b1e4470b0cb5d4a5df51aa4a28b223933c3c`
- `jeu/art/interieurs_001/e00037.glb` : `ddebefc30fb5a1356a92f8487fcea00b72b51bbafb0594b72e00c04e43bfe0f6`
- `jeu/monde/interieurs_001_additions/e00037.json` : `71c2bbe6f2dd0fab44f3e83b20c6d7ea001da96a08b57ac03b018c7c47ce2206`
- `outils/plateau/interieur_e00037.py` : `32cffe59417cef96c0460f5b85b38399e031724ed5e30d6a851e1f20b44eaeec`
- `sources/plateau/E00037.blend` : `0fb3a5ad356fac752cdf3cff889c61708bac7a5c0521973015ab79bd73fb6330`

Plan canonique `ed55ec085c1e70715879a79a865e51e4f43e767698e5879995bba7e93b9ff1d5`. Cinq paths M seulement, aucun fichier commun.

- No-op reproduit GLB et JSON historiques exacts (Blender4.5.17 1 fil ; deps85b30a5a, toolkit817e076). 22/27 payload exact, changements Appuis/Sols/Solives et deux lots de fixations. 8660/8660 anciens triangles cadrans et 320/320 plaques exacts, +60 chacun. Plan seulement pieces (planchers), routes/stations/caméras/lumières/séries et yaw entrée -1.24784385 conservés.
- 52/52 rayons périphérie (sols des trois niveaux/toit) couverts versus zéro auparavant, 35/35 lamp caps en contact (3 corrections), 25/25 pendules et 25/25 plaques ancrées. Max défaut ancien 119 mm lampe, 116.778 mm cadran, 110.499 mm plaque. 191 strict crossings = 44 cadrans/paroi +147 plaques/volée, 0 hors ROIs des supports. Structure hors ROI historique 198+110 lampes conservé, 0 ailleurs.
- 92596 triangles, zéro aire/normale/UV0/mixed layer problématique, 58 bounds0,1247 AABB0,330 sondes volées. 29/29 eyes/feet 0 via diagnostic; 5/5 macros additionnelles pieds propres. 4 anciennes transitions pied-de-volée .2692/.2777 au proxy .31/1.79, marche réelle requise, pas exonération. 35/78 same-facing old warnings cadrans/solives inchangées.
- A/B CPU 8 poses identiques,16 PNG SHA vérifiées, 480×270 8spp, 368.05s, 2 paires à l'aveugle V2 préférence pour fixations lampes +6 équivalentes. Relecture indépendante architecture favorable après révélation; angles, couleurs, travail, chambre conservés. Source et éclairage historique inchangés.
- Rapports : montages `1734fc0fa9d4b15566f9804700485922077bdb3e077efec1defba55b8ca0ac76`, ROI montage `fd2aded4bd93d8fb8669053e9978a5046915508bcd7130571a8851d838fe7f31`, ROI structure `85652272c32a174886304bb620a0616327465a53d3d0ed277e2e84f230c07e4a`, capsule `d4c21e4d5cf53673bbfeeb9d2ea8fc2720a4f37e028c69c5f0a22a76d4fb7513`, parité `7113e42c3fbab43455f233089ff2a53b5d6b1ebee1e7789a9f7c494ef93008bd`, revue aveugle `0fe49a725323c4887271e547180f5a6bef1d70cf13d6301c6827f3a56daa5151`. Dossier stage `D:/Codex/tmp/Eclaire-Aincrad-e00037-reprise` (rapports et PNG non retouchés).

Recette native jour/soir, marche/appuis réels et contrôle artistique indépendants indispensables avant validation définitive. Vérifier particulièrement les quatre transitions au pied des volées, montage des suspensions, cadrans/plaques, plafond dans les jeux d'éclairage et absence d'anomalie visible des anciens coplanaires.

Candidat publié sur branche propriétaire et registre exact `cca9fde3c3528d91649495f358cd639150863109` (CAS append-only, seule entrée E37 modifiée). Main non modifié par le producteur ; aucune validation native revendiquée.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `4e351114ca171764826a16e1f10a86b40981d1e0952d878d1e5f861891636e9a`, plan QA `bb5f446a5ed3aad8818355cc26cc95ef65160a2421498ebaaf17494211fa5323`, revue indépendante `97912ab5b510b17327dfff8896f751f4e8263ae440d9ee38075fcd392fb9d60f`. Reçu de régression prospectif `447896a5802e0e28404ea9e4f1b44b637c0653bfea15966b162042a66acfcd86`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Jouetterie du théâtre de poche E00029 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `b6e8f1fa674250ee9468e1bf9fd32393bcbdc927`. [Fiche](../atelier/001/e00029.md). GLB `eb6556988ee1804b8253936feea02a58ed8012fcbf30857010b5915a2b4bb0de`, plan canonique `8a70057e4f2399028d82d5849d23f016f59bc0e2d911d510269777d1f8d4b0b1`. Recette isolée : 693/693 contrôles, 48 nouvelles vues, 231.75 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 61/61, 0 vues | `606d99a51f7ad7cea77ff9f396a447110febbce490323f035c9b2752680b1155` |
| marche | 192/192, 0 vues | `c731dde64a24d7247980a68d982584feddb8145b07210edc5ff055fa6adb8c4a` |
| jour | 220/220, 24 vues | `ec81dd29cc7de073a48c537e359f5ff05037555a621497db741de806f8a4c0b4` |
| soir | 220/220, 24 vues | `b90cfb6c85a3ea839dcd1093738779d6a68c2055266dc943f9340f45bed4da57` |
| Régression E00037 | 198/198 | `36f06650f4299557ffeca23333b7a2a6eb443bff501bd0a118537f23b860dad6` |

# E00029 — Jouetterie du théâtre de poche — candidat historique V3b

**V3b publie sur branche proprietaire dediee, pas fusionne main.** V2 technique 693/693 mais refus artistique indépendant sur deux raccords. Ancienne grille historique, pas de retrofit AAA. V3b a deux preuves indépendantes favorables (mesures et A/B label aveugle) ; natif complet jour/soir reste indispensable.

## Chaîne minimale exacte

Base ddc478c0d4fb409b392c7598abfa3a6f52fedf3b, cinq commits mono-parent successifs ne touchant que cinq chemins de cette adresse :
1. f9e1df74318c272f92f3d518864e22b5a1683296 — création.
2. ec94915c858af23f9fcb41dc5699a5ad542ab42e — fiche.
3. 2fbbad968ce44f31b0203ae38140efad473e03d3 — capsule, historique revendiqué strictement.
4. f5af4533944d6e477ed024ceb19ea8cf5021e321 — V2 appuis/joint et quatre lots, tree75a53052b34cd63eca400a44ef1c4f79d7238709.
5. fa324f4f231c3fff4aa6acc00d0df4a6276fda82 — V3b publie, tree09363c4d120bf14539a3392759e9db474c38eac6, parent exact V2, diffcheck propre et quatre chemins uniquement hors plan. La branche propriétaire est dot/interieurs001-artisan-08-e00029 (V3b distant verifie), propriétaire atelier-artisan.

## Identité et artefacts

Lieu original non canonique ID100029 Cite0. Seuil (2645.443891449,1202.334098511), dehors(.294707526,-.955587502), sol2.324399948m, coque22.611911377×8.509792985m, rez3.959400682 + étage3.215914370m, porte3.071088925×2.835381737m, 2 niveaux. Castelet sculpté et marottes, cheval à bascule, figurines animales et poupées en bois polychrome, atelier peinture/séchage et logis haut. Aucun changement de façade, route ou lieu iconique. 16 vues/16 stations et 56 points parcours. Yaw d'arrivée d'origine0, jouets cubes visibles en premier plan, scène habitée dans ancien style facetté.

- jeu/art/interieurs_001/e00029.glb SHA eb6556988ee1804b8253936feea02a58ed8012fcbf30857010b5915a2b4bb0de, 9753792 octets.
- jeu/monde/interieurs_001_additions/e00029.json SHA 7411f9cad9b77761c81c2686ac2d527bc009214e631745c69f8ac4d8b48cbf07, plan canonique 8a70057e4f2399028d82d5849d23f016f59bc0e2d911d510269777d1f8d4b0b1, 22072 octets, plan octet-identique aux V1/V2, blob62618fc6418b8f8052ed28058512a9f8c2f31de4.
- sources/plateau/E00029.blend SHA 46d0c06d5ef398d2755314c4cf8ad52f6f417f045a090beb7261c994a86642a9,1618012 octets.
- outils/plateau/interieur_e00029.py SHA e7776c0b00e096a89d36deb36d6e4cce368d281d5c4d68c8bb6946d9dd4c5ad3,24460 octets.
- docs/atelier/001/e00029.md SHA 3299afa54a0aa951dc25524d7a371a5200e4778ebd80955e66beb2e385710743, preuve comparative, limites et refus natif V2.
- Stage D:\Codex\tmp\Eclaire-Aincrad-e00029-reprise\v3b, Blender 4.5.17 LTS 2f5ec98689b8, même dépendances base ddc478c0 et archive SHA313925dd87fc87cbce628f9d77cee71bf9782ef78ca2c38c546e2d7507cc0acc. Source ouverte 53 objets/29 meshes, 5 images relatives résolues, aucune bibliothèque externe, SHA df6f7014ffc93defc8217cd289cc7de30092483e4a3f849b201f52d351fab01e.

## Correction du refus natif V2 et preuves V3b

Natif V2 693/693 (61 géométrie +192 marche +220 jour +220 soir), 48 PNG et 231,75 m, rapport3cef19cae38297616216947940f01961129c29fbac1dc4a82c8b946ef1e270bf, refus indépendant537de3cb17dfec97d3efd35a090ad7821832cf06e551dde92119cf565de992e1. Régression E5219 270/270,404.04m. Motifs physiques : quatre montants du cheval hors corps; quatre toits sur cubes à 61,5mm du support. V3b : jonction montants-corps et patins intentionnelle, 16/16 capuchons hauts à l'intérieur du corps min 61,1325mm, 18/22 sous-composantes cheval préservées, nouveaux contacts corps32/32/28/32 et patins66/60/60/66. Toits Y−61,5mm, 48 triangles déplacés et XZ exact, 636 triangles de table préservés, jeu projeté zéro. Point de départ V2 GLB af61db8eaf46a178cf52127d5bc61e8a8bc87fbc439b5a609e27b39df0296cdb. V3 intermédiaire local rejeté, jamais publié. 27/29 lots glTF exacts, seuls SerieChevalBascule_0 et SerieTableJeux_0 changent avec matériaux inchangés. Toutes corrections V2 (36 appuis, roues/patins, joint plafond), Appuis, plan et parcours restent exacts. 15 poses/41 paires, 0 traversée structurelle détectée, finition 2 lots sans anomalie d'aire/normale/UV selon seuils. Données privées précisées dans fiche (parité3572ea…, mesures c0eccc…,330977…,ba788a…). Rejeu numérique indépendant favorable. Les rayons/projections sont bornés et ne démontrent ni stabilité physique ni rendu natif.

A/B CPU 4 paires 480×300, 8spp, même poses et éclairage dont macro basse; revue indépendante aveugle des labels mais connaissant le sujet des corrections et preuves numériques. Observations verrouillées 1B,2B,3A,4A, après révélation toutes V3b, aucune nouvelle anomalie visible. Archive SHA6890cc01c05a714799c0d2cc536eeb63de28daf3deeae7fe98c293ba2f3ae3a4, clé verrouillée SHA613b912a5d198c9b507a3c148f2004c15f4b7d19073cdda488166d75e9e66464. Identité historique préservée; revoir intégralement E, trajet, deux cartes, sortie, jour/soir et régression native avant publication. Aucun verdict esthétique absolu ou automatisé.

Recu publication : branche proprietaire distante fa324f4f231c3fff4aa6acc00d0df4a6276fda82, registre CAS 7ddb7a416ad3a0a5550d1ed13d782a0bf4e1bfd6 parent dff61414e8f4a73ea710b4257c8b9907c7edc86a, owner atelier-artisan, statut candidate, seul E29 change. main et dot/interieurs001 restent 7d3121440686a8814844200308b8b7f9d3d0edde. Aucune fusion.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `ecb511d3fe55f6ac6cde1b72ed50074f3e1096e1f4846aa97d55242dd028c6d6`, plan QA `b5956971314a0f2fb4f6e62cf0f36f83bde6621a66645fc5c5187c24aa7ec148`, revue indépendante `74988198c0b833f74e73785694f31ab95c347856405c483f1b33d13fe9ececd2`. Reçu de régression prospectif `315047a402627d0ec79c465e99317b1dc6c9db3fb3570221ba214b938eda5957`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Papeterie du feuillet blond E00036 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `df817bc007644076ecf4ac258f94864cec24a101`. [Fiche](../atelier/001/e00036.md). GLB `1c3dc775761b06aad0b742f0328a6b5ed052fe84b50d027899d91d95d4c98938`, plan canonique `760839028a7ab8a9dd620b95798c56294fee2f81ec951aa4506186a280cbcaf4`. Recette isolée : 552/552 contrôles, 46 nouvelles vues, 231.13 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 60/60, 0 vues | `0fe63dc903553297c3da7e557e5ce3e737aaf422c8ee16bfc0022685b7fda40c` |
| marche | 146/146, 0 vues | `cdd5411f2b9970fb8cd269902999fcb74364aef733fbbbc355c5999d282246f3` |
| jour | 173/173, 23 vues | `bbc10bcd32f30741bdd079d4bc659fc01970d1a3bebc469d6935c48c3a9dd252` |
| soir | 173/173, 23 vues | `975c013e91d20df9f23e48e8c858223db44ad4880c7c134b2dfe8204a26efd27` |
| Régression E00029 | 192/192 | `1278a5cc50758127348a0a0f422fb13603cbcac6a725b0dccc786c387be95406` |

# E00036 V3 - correctif minimal entree, candidat publie, QA native a rejouer

- Exact remote dot/interieurs001-metiers-07 pin `2d8237b038a4f8af090d3f171ff7409bc06ca9c2`, tree `8445f72d87a719184c466fec3e49368b88d76687`, parent V2 `7c2471687a45c327306f7aca2435b030b8181a15`; normal FF only, three scoped paths (source, plan, fiche). Registry candidate `9b3ee9f8f58a13f280dd72105531bc9a915a18de`, parent `db9116a1b129244eb64394641ecd11317cd4d5c9`, only E36 append, history and all other entries exact. main/dot `e4f6b420ed9b2776d183fd6e4de5884f5bde5e5a` unchanged.
- Native prior V2 exact QA HEAD `586e33e96863448aca57ecfcdda4256353305e21`, geometry60/60 then marche145/146 (sole `entree sans rebond (0.0,0.000427,-1.709961)` failure), no visual verdict. Logs stdout0d933ca0eddc83029d16797587d6b270966c9b6db020aafa329382c2c928022d stderr1f37bc9065c3003089708c61ff1b417c18975892eedd0ed09b35159d61b02643.
- Actual `jeu/plateau/interieurs_001.gd`: outward view dot axis must be <0.12 at entry. `orientation_accueil=-1.7`, pitch=-0.12 -> +0.12791793; yaw now -1.55 -> -0.02064528, margin0.14064528. Yaw delta +0.15rad, native spawn stays facing roughly the same direction with slight inward component. No source model geometry change, no pose/station/route/light/other plan change. Blender4.5.17 1 thread source replay exactly reproduces old GLB and new canonical plan. No GPU or native claim here; rerun native E/keyboard and full day/soir evaluation mandatory.
- GLB exact unchanged `1c3dc775761b06aad0b742f0328a6b5ed052fe84b50d027899d91d95d4c98938`, Blend exact unchanged `160a08cdf7b4fb002535484925db24e8c236cde32280838be17aa8ba85dda7fb`, new plan `d4c061171df3aa87ef21a022278a618edd1fb4d318887686c1427bc0f84dae5c`, source `b87ed19c49ac313a3ac623a23dab86ba56119c8f31f80aafa20c1bac1d34ddb8`, fiche `976b95d80f6ce11afd863d46b1c76308395ebabab7eea154100d3f284d1b3976`. Yaw-proof SHA `d0d9dc0288825585e5cb34dca98b248cc2e77396b224127390d297e838df1c63`, local v3-yaw. Source replay `v3-yaw-replay-final2.log`. Verified receipt `registry-candidate-v3-yaw-verified.json`. All under D:\Codex\tmp\Eclaire-Aincrad-e00036-reprise.

## Historical V2 resume (conserved below; superseded on native arrival yaw only)
# E00036 V2 — candidat historique publié, QA native en attente
- Commit distant exact `7c2471687a45c327306f7aca2435b030b8181a15`, parent historique `7364082b893a2f8bce0d4d69799d972f0b539b9b`, cinq fichiers seuls. Branche distante vérifiée `dot/interieurs001-metiers-07`, FF seul. Claim historique strict coordonné owner atelier-potions au registre `ee23a0c3d7e27ad55ddbbf9e585285999f824468`. Candidate CAS vérifié `4b4d9f425ba66cde8a7af7de9ddcc3245291dc1d` parent `bbcffd55ffef1068de3e43fc537a10a3e02b2946`, owner atelier-potions, historique préservé.
- Porte E00036 ID100036, Cite, Papeterie du feuillet blond (invention), anciens standards préservés. GLB 8 246 112 octets, 47 lots/39 419 faces, 84 512 triangles uniques. Fiche existante `docs/atelier/001/e00036.md`, recette et source Blender éditable. Reconstruction historique GLB identique, plan identique LF (seule fin de ligne CRLF du no-op normalisée). Reproduction V2 GLB/plan octets exacts Blender4.5.17 1 thread.
- 43/47 accessors/mode/indices/material exacts ; seuls presse, deux lits, lanterne haute. Nœuds, scène, matériaux, murs, Appuis_0 et structure entière exacts. Plan uniquement séries (liasses/panneaux/une lampe) et un point lumineux (x6.1→6.3). 34 waypoints, 14 stations, 14 vues, yaw −1.7 et regard −.12 inchangés. Aucun changement de façade; moteur natif obligatoire.
- Haut : longueur lien +24mm, 25/25 appuis −5mm vs21/25 +19mm ; cinquième lampe x déplacée .20 vers plafond plein, même lumière déplacée. 9 lampes basses/intermédiaires et 45/45 points engagés identiques. Périmètres structure 1584/1584 mêmes. Presse feuille fond +7.5→−.5mm, séparations +1→−.5, feuille/plaque +23.5→−1, vis/plaque +10→−2, 49/49 (vis37). Cinq liasses +10→−1mm, 37–49 points. 2 lits 17.595mm jour cadre/matelas comblé par sommier bois 22mm, 4 rails→sommiers −2.405mm, sommiers→matelas −2mm (49/49 chacun), couvertures intactes. Cinq panneaux 25/25 +3.978–20mm → −.997–1.022mm. Aucun agrandissement d'emprise.
- Interlots 62 objects 156 paires, 1082 contacts stricts, tous ROI explicites (601 anciens ancrages lampes basses, 164 hauts, 61 panneaux sur parement, 256 liasses au niveau exact plateau). Aucun croisement non classé, ni fenêtre/marche/garde. Capsule .31×1.79, marge .34 : 0 stations proches, quatre témoins raccord rampe identiques; profile quatre familles 4792 triangles zéro aire/normal/UV défaut selon seuils outil. Diagnostics de géométrie uniquement, pas certif globale.
- Revue CPU comparative indépendante Outillage **7/7 favorable ciblé ancienne norme** (presse, tri, alcôve, lecture, lit, palier2, arrivée), mêmes caméras, presse et liasses mieux posées, sommier discret, rôle conservé, aucun nouveau clip grossier. Blender Cycles 560×315/8 samples, 1 CPU, approximation lumière, ne remplace pas Godot. Rejouer E aller/retour, carte dédiée et déplacement réel, profils jour/soir complets, avis indépendant natif avant publication main.

SHA exacts:
- `v2\jeu\art\interieurs_001\e00036.glb` : `1c3dc775761b06aad0b742f0328a6b5ed052fe84b50d027899d91d95d4c98938`
- `v2\jeu\monde\interieurs_001_additions\e00036.json` : `34c67a111faf57f5a641289cb46e6f61c6167823dc69d92f80b28948e4b544bb`
- `v2\sources\plateau\PapetierE00036.blend` : `160a08cdf7b4fb002535484925db24e8c236cde32280838be17aa8ba85dda7fb`
- `src\outils\plateau\interieur_e00036.py` : `9c35d82ef72f8410f456c98c80681a928fc8835f8846d4740014d80ad34a7030`
- `src\docs\atelier\001\e00036.md` : `4246ef657ef1c12c0066add85a9ba3368f1ce4f452fd581b7e100d777caff8b8`
- `probe-v2.json` : `54c59316849ceb0a37c72b0d358751f83fced453807dc9fdcfeae49865a9e6a3`
- `panel-v2.json` : `e3994ecefd373d05bd05604dd200b70d1c2f7bfb2fbf54b9bc50fbe9e1acb892`
- `support-v2.json` : `303d8344511dd3e3b1c98e0c27e7d9e9f8ac24eed73d86333a36ced1d6387fd9`
- `contact-roi-v2.json` : `07a0301dfe0d0d47f671f56f52bfca40421c9da867cfd3cb740aa5d005f26653`
- `parity-v1-v2.json` : `e20961d4d9016254f87a990757a062c7a332279b551aed5dd27e3c7d801ba13b`
- `v2\qa-residential-full-interlots.json` : `265b847f8587d3e4c2a7e76d09a394ea95ec32fb49a09ee8889d0a23f405b125`
- `v2\qa-capsule-vues-review.json` : `936290b19447487a4f945d9dd41b4c9981bcab557256d05a78392bb5321d7983`
- `finish-v2.json` : `46accb8c53bec76d1ed4a0dbf5dc9bc148c86c09aee81894ed9bb0385e1e9915`
- `visual-hashes-v2.json` : `e5c72fef05e3b5e36305a419bc91326b4e466d21b6ee90115b7cf648bfebddba`

Dossier preuves local privé : `D:\Codex\tmp\Eclaire-Aincrad-e00036-reprise`. Original historique `D:\Codex\tmp\Eclaire-Aincrad-e00036-preflight-historical` ; baseline et claim receipt préservés. Aucun main/GPU.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `e36473cefc513dc6bd1e3eae0f8a567e4a5a351cea05b7c372bb044db7c5ec5e`, plan QA `ae2fb7cf03d480147fa46aef119889dcb18c300e7fdb94c7bc9d86320a0659a0`, revue indépendante `c741656d120341de0c201bb7e7864dca7cbd4ee084e2fd09a70b0707ffe669dd`. Reçu de régression prospectif `d0d7ec2bff6b9ba637e29851b9d74bf38683a5c5eeef63ee25f1433a897c3e98`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## L’atelier des empreintes de cire E05124 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `6819ef9395e6068fdf6ca1f8fbd08f66ad633d3a`. [Fiche](../atelier/001/e05124.md). GLB `76ab8305a5c203370fe6ba9e76afc9178ac0179942b6bb39e497ee14628cfa21`, plan canonique `a99930821ac97e6b84b82bf288f3a6197b5fd3170f70bbd6836f4a7b1ce059a5`. Recette isolée : 685/685 contrôles, 66 nouvelles vues, 248.77 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 77/77, 0 vues | `3183857bfed97b9afeaac2b642fd9451fa9b61c68d3e1f0449efc03002dcaa9c` |
| marche | 178/178, 0 vues | `200d2aae14485e09918ad56e270728286e0d04ab2c52a86b930e6efff2862abe` |
| jour | 215/215, 33 vues | `3d8fc53d8ccc6cbc609951548c336359c851c8b2ecbafd585419d645d2482530` |
| soir | 215/215, 33 vues | `2a7d4fb1f8f5017829e8f91b0a07acc24db9eb78f85b052b11a5bbc53e240f45` |
| Régression E00036 | 146/146 | `c18a3b81b50b7c9dcd0b0a35b88ae388a6ab016eb7397cd1afd08ec965d7f926` |

# E05124 V9 - finition locale du banc prive

**Candidat distant, QA native V9 non effectuee.** Exact V8 parent 8d0a2cfff767987b5062f31547741f9f0a3f984c, branche dot/interieurs001-empreintes-e05124, V9 distant fd09ddcd01ab368db0f5f7bc384764ae71957f54 arbre6ed29a3db09639d95b249d08020d9f7fef6c729f. 3 M seulement fiche/recette/plan. Moteur generique publie main/dot `991904d7d37b5bc19c3a2d42cb975b329d8ad21a`; FF autorise et verifie de la branche candidate, CAS registre `17f8123029d59fcac2daf1bdef791045818ad62b` parent `9b3ee9f8f58a13f280dd72105531bc9a915a18de`, seule entree e05124 modifiee, owner architecture-interieurs candidate, main/dot inchanges. Recu publication SHA `e051211de62d40eb5eb59674a4994311fbf843cc2e6d8f4813948c3897ff617a`. Pas de QA native V9.

La V8 a corrige les liaisons physiques ciblees; son macro banc prive conserve des scintillements blancs. Huit bras natifs independants A/B/C/D jour/soir : 1296 controles, 128 captures, 248.77m par processus, angles macro fixes et +/-7 degres. ROI seuil fixe stock79/67, A0 78/52, B/C/D0/0. C2 seule suppression de la pente de scan bois couche2 instance exacte : visuellement propre, reflet de rail conserve, grain/albedo/rugosite/speculaire inchanges. B1 supprimait aussi un reflet legitime, D3 laisse trace pale malgre score0. Controls non-cibles delta<=7 par canal hors banc visible. Sensibilite aux normales du scan/specularite, pas cause unique certifiee ni resultat native V9.

Le plan V9 est canonique identique sauf ajout `finitions_series:[{"serie":"SerieBancPrive5124_0","instance":0,"bois_pente":0.0}]`, pose unique [-8.1,4.074978987,-3.8,-1.5707963267948966]. GLB UV2 raw exact : 580 triangles couche2, 152 couche9, 680 couche21, zero mixte. Recette AST identique apres retrait de l'unique affectation metadata finale. Aucune modification du plan de parcours, d'Appuis, de geometrie, de visage/couleur, de lumiere ni de shader dans ce commit candidat. Le moteur generique externe doit valider et consommer le contrat optionnel, sans override partage ni modification du comportement par defaut des autres plans.

Rejeu CPU Blender4.3.2 1 fil source f5696ed7/toolkit817e0766 : 28 objets, 74637 faces, 850 sondes portes, 186 sondes volees. GLB V8 produit a l'octet et plan V9 genere a l'octet. Blender V8 conserve a l'octet (registre banques/poses/masques, pas plan); son propre reexport avec plan V9 externe produit le GLB V8 exact, plan externe non modifie. Blender regenerable mais le fichier .blend d'une nouvelle fabrication est differemment hash, non adopte. Aucune geometrie nouvelle; relecture shader/validation de schema et regression moteur a mener par outillage, revue native finale obligatoire.

| Livrable | SHA256 |
|---|---|
| GLB inchange | 76ab8305a5c203370fe6ba9e76afc9178ac0179942b6bb39e497ee14628cfa21 |
| Blend inchange | ed7aac73b448a772fac2f9027af04e1ccb9eecd747f0b013f5c1597ad3467c0b |
| Plan V9 | a536ba60b7b1e19128e17e3dbc5a92282ff70363eddec14c2a590613b1f3f953 |
| Recette V9 | 82fc4429a0ffde998e585086b03128e6d0dda9aad27a7275647824a4573145e7 |
| Fiche | 6563a4783be0a435dc04b6d70c3dda7a4387538ee2124bb7b2ee0a46e950553a |

Preuves originales diagnostic natif D:\Codex\tmp\Eclaire-E5124-material-probe-evidence\RESULTS-DESIGN.md SHA4e0138c72c2f453700f70e405f76fe6738faef153cf672984e4a2323dd01d255; comparateur f3c70c634387b067ac73be6d281353c0ac9026e4e5c16d222016084cd652cecc. Candidate preparation locale D:\Codex\tmp\Eclaire-Aincrad-E5124-v9-prep, receipt local9e96a0a44c35d1e1bf494291435f250dfedfd01e6e59532f77b5c6e38143d576, source metadata cc1827becc99deb2bf3f3371e0d288a3b7e1ad7c6553bb7346bb8caee90bd112, replay/reexport283c3dc26e97b4309491cdda0670a6e348cad671d2dd84248c28f430d496c81f. QA reentree/route/plan/graphique profil jour et soir, source shader compile et controls stock, revue artistique independante et regression requises. Attention: ne pas fusionner E5124 metadata sur moteur ne consommant pas ce champ.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `32a1983b1dfd7e2a06bb2b416b08f9b38007c4b0bc6641bcfcb150cd95df0404`, plan QA `960039ef14bcd237fd25e65805d8fd56cd8270b0eacfde0c344f832e85dc4bfd`, revue indépendante `b6c91748e422615f25302cd6b26a626c5e68d1f684c4e3dd79e1ef9f180c37e0`. Reçu de régression prospectif `cfbc54bb063f36ac084e7a705a2acbf0a5d1a9418124e8fc2c92e15c3f88640c`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Confiserie des nuages E00033 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `4a05cd8d8982e9ccd9f065d283847f2bc4251af0`. [Fiche](../atelier/001/e00033.md). GLB `0db35b9de0bbb5a6eb32a1c26f402275ad490122fcf42391eda2e262aa19548d`, plan canonique `2da3f3e5e25f01b6b7aa7af8ac3fe2e89a3efc7e063af297c74532c393a919b2`. Recette isolée : 704/704 contrôles, 50 nouvelles vues, 239.15 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 64/64, 0 vues | `5305d946a43e1298478826bda74a79ec88394a73f00ff789460c7c52ca268033` |
| marche | 194/194, 0 vues | `483deafd1aa69adc9519cbb572b45916926563966b9367a038fb69ef840dcdf3` |
| jour | 223/223, 25 vues | `505fa4a72b5a6af340ceef2df971955086295c9085a3122779600e85f4551fd8` |
| soir | 223/223, 25 vues | `de40cbf02e106ed775af7d14114b5143813357b98b001bd732fc72bb99e7e2f6` |
| Régression E05124 | 178/178 | `195d96dca5afe40e73091b33413a45f780ece6ffb87132a45c2cd29aa3a6a17a` |

# E00033 - Confiserie des nuages - candidat historique V4

**Candidat publié sur sa branche dédiée, aucun verdict natif ni fusion `main`.** Ancien standard historique, pas la grille AAA prospective. Prévol ciblé des défauts physiques mesurés. Recette native jour/soir intégrale, accès E, circulation, carte et revue finale indépendante restent obligatoires.

## Chaîne minimale exacte

Base ddc478c0d4fb409b392c7598abfa3a6f52fedf3b, trois commits mono-parent historiques, tous exclusivement les 5 chemins de cette adresse :
1. 8e3c593349133ef4b71dbc5f986f70782645676c - création.
2. 505689a5aa2c4418e37d1bece2b9b76672574c8a - fiche.
3. 68a631650e118650940edd99e39ef3659b771338 - capsule, ancien pin distant exact dot/interieurs001-artisan-10-e00033. Claim coordonnateur strict registre f47e013bcb1626d602d3cb874b2510235cb84832, propriétaire atelier-artisan, proposition SHA722d8ff96f17320008a744a6b33d3983ab63d1fd289b6647dab9e9808495efdc.
4. c528503fa3f42fd40f93dbbbf5ecd5154691de3a - V4 descendant direct, quatre chemins seulement, plan inchangé, tree fab57a79e270772572a45d45a707a63bbff1b6be. Registre candidat e92924d07597ba0c002c262fc42ed7830d4a9215.

## Identité et artefacts

Lieu original non canonique ID100033 Cite10. Seuil (2772.398881836,1204.664051819), dehors(.351188075,-.936304937), sol2.319999933m, coque21.659733106×9.048275664m, rez4.624214188+étage3.567677034m, 2 niveaux, porte2.941766636×3.145521038m. 17 vues/16 stations, 56 points parcours. Style historique pastel rose poudre vert sauge crème miel, confiserie/tisanerie, boîtes cadeaux, bassines, séchoir et logis haut. Aucun remodelage, SFX, autre adresse ou façade.

- jeu/art/interieurs_001/e00033.glb SHA 0db35b9de0bbb5a6eb32a1c26f402275ad490122fcf42391eda2e262aa19548d, 12993996 octets.
- jeu/monde/interieurs_001_additions/e00033.json SHA 82b77d66a277887afc96080fc7a0cf33b7f6c8f50e3f605fca378e0599ee9b77, canon 2da3f3e5e25f01b6b7aa7af8ac3fe2e89a3efc7e063af297c74532c393a919b2, 22774 octets. Octets exacts V1→V4.
- sources/plateau/E00033.blend SHA 4e9abf4a17c76e4c2f66effe9aaca3edad21e33be218e5ee10e79164cdee787f, 2181929 octets.
- outils/plateau/interieur_e00033.py SHA 9549aa4241f49114d26e95c9efd6f62746ac9e1bbf91801d5ec7f71b2dc9368a, 25571 octets.
- docs/atelier/001/e00033.md SHA 0a9204afc944e264d18278b01da07fd7dd0ba51b5442b744d41529f6bd2db111. Historique complet V2/V3/V4, dix-huit hashes PNG et avis indépendants.
- Stage D:\Codex\tmp\Eclaire-Aincrad-e00033-reprise\v4. No-op V1 reproduction byte-identique GLB (89b82c912e52f19ae3d3748ba1cf858094876f24e59e194a92d165bf72f8f2a0) et plan, Blender 4.5.17 LTS 2f5ec98689b8, base ddc478c0, dependencies archive SHA313925dd87fc87cbce628f9d77cee71bf9782ef78ca2c38c546e2d7507cc0acc. V4 30 maillages/62809 faces, 21/30 payloads exacts dont Appuis, lit, panneaux, bancs, tapis, structure hors Pans; 9 lots modifiés uniquement. Parité 2c5101c579b58b40388e8a85cdab78bf4656b2259d92d6e26b3418e0780ea518.

## Historique et prévol, sans verdict natif

Audit lecture seule initial E00033-readonly-preflight.md SHAbae8e52cb5e9a7fb628fb3b541c4ae04f648dfc0a9df08d271c2a4f2f8509138. 63 composants avec jeux de 5.5–55mm (1344 points), V2 correction ensembles entiers de pots/bassines/boîtes/tasses/assiettes, planches de travail, plateaux de séchage avec contenus, alignement exact supports. V3 complément 12 bonbons distincts avec jeux 10.5–34mm (128 points) sur grands plats/remplissage bocaux/conditionnement, translations entières. V4 dernière correction 74 tranches minces (1184 points), 60 séchoir à15mm, 7+7 grands plats à33mm. Rebord des 2 autres tranches de chaque grand plat et 24 petites vitrines vérifié séparément (jeux union 1.18–2.93mm et recouvrement ancien 6.51mm), volontairement non modifiés afin de ne pas provoquer de nouvelle pénétration. V4 global 149 composants locaux, 195 contacts posés avec instances, 2656 vrais sommets projetés sur triangles exacts supports. Abs max1.192e−7m, preuve indépendante numérique favorable. Aucune prétention de stabilité physique ou couverture entière. 63 points rapport d4a01d3b68381893f8d9176647bfb9b14d13654098a7e0a8098f3fbab55ed221, 12 rapport dba8ec35a7d15d0e959ff255376676b6f949acce5394a12e6083310ffee4b41a, 74 rapport 8e8fa68db6693ade7a149f2ee03cec1761c3a0c453b6206d31425f4c7244c48d. Les alignements conservent style et silhouette, pas de changement arbitraire.

Fente plafond 38mm (Pans8.001891136→Solives dessous8.039891243), ancien16/132 frappés au milieu, témoins264/264. Couronnement Pans48mm avec 5mm chevauchement local, 132/132 milieu, témoins264/264, total396/396 V4 SHA63ef34e624679c2c84681ec3fd2fafb16871dafd90b61eb36fb2fd617e3f2e72, architecture et Appuis préservés. Echantillonnage, pas étanchéité continue.

Capsule .31m, 34 repères statiques/arrivée min .375m, aucun sous rayon; 54 segments horizontaux (2 alertes proxy réciproques pied volée, .0746m, plan inchangé et à vérifier natif). 17 instances retenues, 47 paires statiques, zéro traversée non coplanaire, zéro dynamique SHA13ce1c14afb4d9d4f3629abc2b4f77a829a1c96855539d9a3675162fd25e4e54. Profil9 lots zéro triangle nul/petit, normale nulle/non unitaire, UV0 dégénérée SHA4c47ff84fee3d48de231d49bebbC41814e2c910e3f9dabb7a0dc7dfa68b4f736. Source réouverte 55 objets,30 maillages,6 textures relatives, aucune bibliothèque liée SHA7d95f32426e8b669660992be816e54415605c3023c08571a4081db6217c5284e.

Rejeux de traversées locales (pas verdict visuel) V2→V3, bonbons en jarres10→0 (0 nouveaux), conditionnement0→0, îlot217→96 (194 anciennes réponses supprimées, 73 nouvelles entre sous-parties de bonbons voisins déjà chevauchants, aucun disque/support/structure). SHA27f5e6ee9541e97071f6eaecb01bed50c2f65afdd8a10b91f54a557fa3c961ae. V3→V4 séchoir0→0, table122→0, îlot122→236 (nouveaux couples stricts seulement tranches/disque, jeu négatif absolu 1.1921e−7m, précision de l'export, aucune nouvelle paire entre autres objets). SHA f0cb98d1fd8f2465848cc7b2541524b261cab8ae5b77dde3066c0fe81997e8ad. Aucun de ces compteurs n'est verdict d'art.

Contre-épreuve CPU 9 paires V1/V4, 480×300, FOV vertical, 8spp 1 fil, mêmes caméras/lumières proxy (huit vues plan + macro jonction), 18 SHA dans fiche. Auteur : contacts plus convaincants, joint réduit/fermé sans perte de boiseries, formes/palette préservées, aucun nouveau défaut grossier convaincant sur cadrages. Revue indépendante inventaire favorable : 18/18 images CPU appariées exactes vérifiées SHA, appuis nettement meilleurs, forme/palette et usage préservés, plafond et lampes intacts, aucun nouveau défaut grossier convaincant sur ces poses. Les contrôles CPU ne déterminent pas shader réel, circulation native, esthétique AAA. Aucun refus natif E33 antérieur annoncé. Stop recherche rétroactive sauf anomalie concrète critique. Recette et revue native encore requises.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `da0346101d345fbb1cdb4d5bb10ef5bdb651e5741c36ef6bb9b0ef1921f8d107`, plan QA `f0267a6c785ba5350963e5cc70ae871be0e24b0cdec3554da39d60a02094b741`, revue indépendante `5b0c2d92a802c83ef4681327ad456af6eb157e71821af7feb42b0cf29318fecc`. Reçu de régression prospectif `a7b0aac98639d8610f367069084181b6e9ab2b69f173b48cee7e5e3d571bed56`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Savonnerie du pain de rose E00041 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `e22c51c58ae37fac8bcb7967acfdb25d9179e5f4`. [Fiche](../atelier/001/e00041.md). GLB `11353321a1403251b247a7e0e205531400759a11ea0e9b01852c6ad509518f97`, plan canonique `73741f0c9d40f82559997ac59138494991ea756a3556a526e8bc78370b3fd64c`. Recette isolée : 435/435 contrôles, 40 nouvelles vues, 137.06 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 51/51, 0 vues | `7895ca5b404ad621b1448dc99820b4e1a5d287dcd11e6b94e4495fe040b005a0` |
| marche | 112/112, 0 vues | `770c427a781b764ed6c3bdb705cf54633463ecfde323db1320268f9fe7596269` |
| jour | 136/136, 20 vues | `394c0976d4c5129de2c80b6c530e517b5fd6279a728c4435d240d8349f2f6568` |
| soir | 136/136, 20 vues | `90b202a0a50486f677ce536135bbb157c46ff4f7ad46553e9bf9fcfa1405454a` |
| Régression E00033 | 194/194 | `5bae4ed89e84f666ddb3aaaf40ed87d5522dd9e73c6459f0d0b7cfcaa4d31804` |

# E00041 V2 — candidat historique, finalisation à venir
- Branche distante `dot/interieurs001-metiers-08` exacte `41d1f1ff0ca9cd4cd86de7bc649ed6171c9beaaf`, parent `2847190b25651402afc9ad37fd1f40bbd4d5cb58`. FF seul, cinq fichiers exacts. Registry candidate vérifié `ddc515df6fd1c32329c86c625d60fa38caf2da3a` owner atelier-potions, historique claim conservé, parent registry `90edf07391ab91e68c07256dc18b8396879c58fb`.
- Porte E00041 ID100041, Savonnerie du pain de rose (invention), anciens standards préservés. GLB 7 334 088 octets, 47 lots/34 416 faces, 75 032 triangles uniques, motifs et métier préservés. Fiche existante `docs/atelier/001/e00041.md`, recette et source Blender éditable. Reconstruction historique GLB identique, plan identique LF (seule fin de ligne CRLF du no-op normalisée). Reproduction V2 GLB/plan octets exacts Blender4.5.17 1 thread.
- 42/47 accessors/mode/indices/material exacts ; seuls moule, coupe, deux lits, lanterne haute. Nœuds, scène, matériaux, murs, Appuis_0 et structure entière exacts. Plan uniquement séries (paquets/savons/panneaux/deux lampes) et deux points lumineux (z−11.4→−11.2). 20 waypoints, 12 stations, 12 vues, yaw .9 et regard −.12 inchangés. Aucun changement de façade; moteur natif obligatoire.
- Haut : longueur lien +14mm, 35/35 appuis −5mm vs27/35 +9mm ; deux dernières lampes z déplacées .20 vers plafond plein, lumières associées. 8 lampes basses et 40/40 points engagés identiques. Périmètres structure 1056/1056 mêmes. Moule pieds +35→quasi0, 4 cadres +15/7 cloisons +17/14 pains +10→−1mm tous49. Coupe pieds +40–45→min0 (max5 joint sol), plateau+4 pains +2.5→−1, six fils décoratifs +52.5→−.9999mm. 7 paquets/pains table+4→−1mm, 33–49pts. 2 lits 17.595mm jour cadre/matelas comblé par sommier bois 22mm, 4 rails→sommiers −2.405mm, sommiers→matelas −2mm (49/49 chacun), couvertures intactes. 12 panneaux/tabliers 60/60 +20–35.834mm→−.996–1.025mm. Aucun agrandissement d'emprise.
- Interlots 67 objets 157 paires, 800 contacts stricts, tous ROI explicites (298 anciens ancrages lampes basses,224 hauts plan unique y6.90598,144 panneaux sur parement,134 colis/pains au niveau exact plateau). Aucun croisement non classé, ni fenêtre/marche/garde. Capsule .31×1.79, marge .34 : 0 stations proches, 2 témoins raccord rampe identiques; profile cinq familles 5248 triangles zéro aire/normal/UV défaut selon seuils outil. Diagnostics de géométrie uniquement, pas certif globale.
- Revue CPU comparative indépendante Artisan **7/7 favorable ciblé ancienne norme**, contrôle des quatorze SHA et parité 42/47 meshes, vue même caméra; presse/moule et colis mieux posés, fils jusqu'au plateau, lits préservés, réserve éclairage meilleur, rôle conservé, aucun nouveau clip grossier. Blender Cycles 560×315/8 samples, 1 CPU, approximation lumière, ne remplace pas Godot. Rejouer E aller/retour, carte dédiée et déplacement réel, profils jour/soir complets, avis indépendant natif avant publication main.

SHA exacts:
- `v2\jeu\art\interieurs_001\e00041.glb` : `11353321a1403251b247a7e0e205531400759a11ea0e9b01852c6ad509518f97`
- `v2\jeu\monde\interieurs_001_additions\e00041.json` : `d24f8f57a9506d5938ce5060d005df30d45bdb40f008f0574bd5b8bc35abd900`
- `v2\sources\plateau\SavonnierE00041.blend` : `1f4a7c0d8b57f474d4a0105a78f076f77f4dcbd0ea0728ad98eceb4d01601c1f`
- `src\outils\plateau\interieur_e00041.py` : `5e8aa2b44efc10c2ccfd726486ccec4744c21db2b2309dd29662228a396b8529`
- `src\docs\atelier\001\e00041.md` : `8484898c185938c74edd0b4969b84da6292730638c83e4035994053dd2676b79`
- `probe-v2.json` : `9db6a24195577a2fcaa2e830183a6efc63679cecc71db956efeee0680346b6d7`
- `panel-v2.json` : `2bd46f49e3d0bb8169e6a54c12301bf4a6d12ed0b1a32420cd0b22f9a7e5ac02`
- `support-v2.json` : `22b6a705313ae82cf85cd01a78bc9989973f0aa3a87d4794d7a6eb0d6f185eb8`
- `boards-wire-v2.json` : `fe1e1d7388b46e1c670a3a239e9520bc4877dfcfcd34df17aff8321db49bbedd`
- `contact-roi-v2.json` : `1084a1fb9892f05c35b1df650aa2fe3a3d27f8a2c6f5be4df6c39a1d4c7ff2eb`
- `parity-v1-v2.json` : `7efa2de540803d4bff5b46ebc86b105dca4e664e88eac217d740df41acf90f56`
- `v2\qa-residential-full-interlots.json` : `30b2002489dc159ed986274d22bf56d0a9ad40a5da923a014dc0921ab60b492c`
- `v2\qa-capsule-vues-review.json` : `83c12b9ef0089bf3a80168cf140da0f0de1b30d7a55e823d0714bbc43be2ad6b`
- `finish-v2.json` : `1ecb611238978a799607420beceafbed78a8622466637ac3b0e983e5502d6349`
- `visual-hashes-v2.json` : `30fbd303a3805a1610c36ee0fddf9d1fe9fcfab9b06bd7a29d13209fd705cd47`

Dossier preuves local privé : `D:\Codex\tmp\Eclaire-Aincrad-e00041-reprise`. Original historique `D:\Codex\tmp\Eclaire-Aincrad-e00041-preflight-historical` ; baseline et claim receipt préservés. Aucun main/GPU.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `066630cff0a6c5bec32427c26a6fb50622c370f31800a29645a6d622e7fda30e`, plan QA `07c771736c3fde8585f0d7c59b380be79f2eced4acb6f5302ffec645930645af`, revue indépendante `f40e615c3d20248f4ff24f6ed08bdb5f14d776a488be2702d0c4e2c226fb1aff`. Reçu de régression prospectif `dad300f1ee1e8e6ffdbac5d2ef25894c38723fb8301cae9f1707f3f95e2357d8`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logis du rucher de cire E00042 — contrôle final du 31 décembre 2026

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `76d49cf6c5c0261e0718c4efac6e847356317121`. [Fiche](../atelier/interieurs-001-e00042.md). GLB `a5aa0d4eb028e61528e6d06d2bfa3ef9ce67329c458c6f0928638cd7fc4f5898`, plan canonique `81cb75fac7e7353737357ce0a6802cf807df3ec7bf86f0a5a1107d4112887078`. Recette isolée : 911/911 contrôles, 56 nouvelles vues, 401.35 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 79/79, 0 vues | `87513427a63f0d8f5b7b095c68bbc54951d72ec5894e217c9a371529264655ec` |
| marche | 256/256, 0 vues | `1c374282390c0e45e7398500c65e3f2b7d0e7c02263726f215132ee13f1eda6f` |
| jour | 288/288, 28 vues | `ff76ea816bb5aef7db4f74f5b43c4b35610ffda0c7b9f20b243010ad7a59c4e7` |
| soir | 288/288, 28 vues | `37ae73cb20cdd7941865f9be0fe09d8765a8daaa3229e2b507fabdfc584ee719` |
| Régression E00041 | 112/112 | `c0afa4932365146029900542d0e64a9f6804d0890c61bda1897b780284f63e76` |

Le logis du rucher de cire conserve ses trois niveaux, deux chambres et les espaces de repas, de préparation, de stockage et de vente de la cire et du miel. Les 28 vues de jour et 28 du soir ont été relues : mobilier différencié, bancs, ruches, étagères et cuve restent lisibles. La correction V5 des rideaux est visible à la montée ; la géométrie exacte Blender 4.5.17 établit zéro intersection avec les appuis et 30,098 mm de marge. Les trois plans et les commandes E apparaissent correctement. Aucun jugement de finition AAA ; contrôle selon le périmètre historique du candidat déjà commencé avant le relèvement du standard.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `c4d13cc7e06f48529705078aa43bd68c0a85cce77154457a124616403313ecd9`, plan QA `b82606408a4f160f99b253463b0a1029ad25b74675a151f5db50a2210867696d`, revue indépendante `55c44188c03b0ce81a6b009a7aea5c2925c455d6d28eca40baf3c7a9e559cef5`. Reçu de régression prospectif `2d010ab5d5a9a6987b882401926f2691090680b694fe8727831a4216465f457a`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Atelier des oiseaux de cuivre E00044 — contrôle final du 1 janvier 2027

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `757d1058981a7848d051a4427e1e229685e6c5a9`. [Fiche](../atelier/001/e00044.md). GLB `0a30c2fcc236bcd2e065bb86d7cfbb21f2940a0dc38bf3e0a43234d780cae9ab`, plan canonique `af6fd0405708bc0952b6444f9334f382d3e49771a34ddfc88d30186682fd4acd`. Recette isolée : 483/483 contrôles, 46 nouvelles vues, 168.90 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 63/63, 0 vues | `e6826951de02804cbe118ee67e74cc016e2c0a00826ed8658f4c9bc4e919412f` |
| marche | 122/122, 0 vues | `8bb77481f3a5311936cbb8b30fac678aa08f78335ea010c31759e774cfb3f9fd` |
| jour | 149/149, 23 vues | `8ffe02e795a84b4f9426c67647143ac5fd6e6e32d7734aaff911dbbf2e336c1e` |
| soir | 149/149, 23 vues | `fa08f2b029363a5e34d94c53e2f1a5f010e09168d3455e5259b8d1e4b34471a6` |
| Régression E00042 | 256/256 | `bdb17947139a5d6f1f63dd8b38d3a437112fa57f51e95617bffd7ec27f44c27f` |

Atelier des oiseaux de cuivre : automates, engrenages et maquettes. Les cinq rideaux ont été dégagés des appuis (+30,098 mm, 1 484 croisements stricts éliminés) ; la barre et les pans de la baie centrale F1C dégagent la solive (+10,541 mm, 576 croisements de l'assemblage vers zéro). Les attaches historiques restent en place, pas de prétention à l'absence globale de croisements. Les deux niveaux, les décors, le plan et les interfaces existants sont préservés. Avis artistique indépendant favorable à cette norme historique, régression E42 réussie.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `529b9a046d167ea771de44629197d9be6c2c4ef20c7e77adff1d7b6151ccd74b`, plan QA `ead2a2b8bad6ade3edee2b65c3141e0596203d06426cac6b948dbedf3ba677b6`, revue indépendante `8db3f568d29e11c7a4fda344109130a2e3fa163c640a31428955a2a0c0c48c69`. Reçu de régression prospectif `8b20a525a83142b6ff78567cda69ed7323ac4da4230af27e5961e6e3244184dd`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Tonnellerie des sources E00046 — contrôle final du 1 janvier 2027

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `83130df4a92ba074a6e6522c27da4cdf2b9e8189`. [Fiche](../atelier/001/e00046.md). GLB `8f2c7a0a2cd88db9d9ea49d458aaa815333e7be5a623a362fa08db65eb0f269e`, plan canonique `e81bdf7d2ad08925cb799c534f6a607498dcf830af32b2e115e976ffd6a65fec`. Recette isolée : 620/620 contrôles, 46 nouvelles vues, 187.04 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 56/56, 0 vues | `851e2c4aadc5b75bbabf9263214f326a8a98032d6cde60c6d3429514af125697` |
| marche | 170/170, 0 vues | `901991479786de5cb7bfcf2e05bbb012dfe9247377fd0d93e6c15c1709126afe` |
| jour | 197/197, 23 vues | `c1dd9efede5c1334ab37c1c44f3ed3d6d9cce5d6d6c8f38bb76c9d06ff761404` |
| soir | 197/197, 23 vues | `02677668432ac8f8c0a270e50e2dbd5aa3c9c9b71c88e13b5b3bdb70a0ac776f` |
| Régression E00044 | 122/122 | `da9ca532f94b065a8435ac2f07c75d9542c4d8b3591d528ca3308226e45ba135` |

Tonnellerie des sources : les trois anneaux et trois outils de l'etabli ont ete rearranges sans suppression (427 croisements stricts indesirables cibles elimines), plan et mobilier conserve. Avis artistique independant favorable au standard historique; regression E44 verifiee. Aucune affirmation de zero intersection globale.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `50e8a37ce02ec77a7d9f555d00c92a365eff832ce41a7cdc8cc1730f492710dd`, plan QA `4049d3af372bd66501356a3f294ded624777e734721f709c9977730df3949578`, revue indépendante `94f6b95303fdb1efc7313f9d070357b766a87cdda345a1e287cb2a4d9bd40834`. Reçu de régression prospectif `b4198beef877eb7e6741f2873f7a17bf9e00d852f8953550a6d170784c66c268`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Logis des joncs souples E00047 — contrôle final du 1 janvier 2027

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `cd99833756241382754d9528020606bdcde4fc5a`. [Fiche](../atelier/interieurs-001-e00047.md). GLB `7618ae0f721ea0e1d9814567b66ba6bcbe32d11d8897399e2ba13c9786ba816f`, plan canonique `360b5de462e8866cc7b151892f611b33dcb5e74e435ed36c47d8ba82a8781bb3`. Recette isolée : 971/971 contrôles, 62 nouvelles vues, 498.36 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 91/91, 0 vues | `6bb9b8da8180a28369e426bdc077c39fc2b236c739d771e0bbf372556af4b8ec` |
| marche | 270/270, 0 vues | `3edbedf53f7abfafd2259b30f4fc0b4db0b62a733d963a8250cff0129af23768` |
| jour | 305/305, 31 vues | `8b755607ba6fdecfb4b652946b965fd94849e77e0dbca26773df8bcbf7f680ea` |
| soir | 305/305, 31 vues | `98e15ec216a3374a15108c09b7c2e0d073200f4c677afc8e7863dc2204666190` |
| Régression E00046 | 170/170 | `557137bae93ed2bdd4f64dc96a98333f474c900d5d1b7febdadf09879beb8fc4` |

Logis des joncs souples : contrôle ciblé des rideaux, des attaches et du pot de joncs, artisanat de vannerie et trois niveaux conservés. Revue indépendante favorable au standard historique, 62 vues jour/soir et régression E46. Aucune affirmation d'absence exhaustive d'intersections ni de qualité AAA.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `f582d9d6d9a97cfe8f2a268593bf9852ce7776c9ffefdcf75c56964fffd981d5`, plan QA `0bce07a6e83bec8c6dc0b5eb95ad5706debcb7f643b9991498be4bef25f23b1a`, revue indépendante `36ee69f1989ac61111a515ceb9e4b2349113be0a54b175ce9cfae553370cf25a`. Reçu de régression prospectif `e96c1bf92005c309970211998fc221ad6fdfd522aadc47380e7df1f6125882e9`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Bains des pierres douces E00070 — contrôle final du 1 janvier 2027

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `146be6e77469fa7fe6e971875073b3a98f50e0f3`. [Fiche](../atelier/001/e00070.md). GLB `63aaeb92609317825297ec64c62c8a01012f8c608814574bd79ec89d080fb687`, plan canonique `2713f3c263471ea8783c3dfa39b7d8f39724702de916a9dbc6a8fcbb03af2e17`. Recette isolée : 447/447 contrôles, 44 nouvelles vues, 108.38 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 59/59, 0 vues | `696c0fa41e7e7bbb92af623c01a8c9b91edfe079af6278d4073234ff9a9e10fb` |
| marche | 112/112, 0 vues | `c7e2196e02470f5186eabcf77730835fdcb27a5402db92149d86ae802399b0d1` |
| jour | 138/138, 22 vues | `b4d50f8fc77d62b48a8fe17ff089058ea72dbd376e22c3f1ffb0d1c857461956` |
| soir | 138/138, 22 vues | `6a5c2513d319a94953bfcc877cb2cb1204f86f5e43e176e87988fea7351f9034` |
| Régression E00047 | 270/270 | `ac8072cd90b891453f0f1fc1d8a4197959c47b4036f19eedf867c27dc8380a6c` |

Bains des pierres douces : cinq pans et suspension F1C repris pour dégager les appuis et la poutre, sans modifier le plan. Revue indépendante favorable au standard historique ; 44 vues jour/soir, régression E47. Aucune affirmation d'absence exhaustive d'intersections ni de qualité AAA.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `77b7b814aff16e40566b20c2261628418905167d5fc6752bedc1fb6bf0fd8a07`, plan QA `c74c3d984151a01ef67f066ce15462771ffec93e092b7f7692f2f7a698232bd8`, revue indépendante `bbd82a7c4d74ef3b015076aab030d410869810cf359b5b3f4cb90f301819281f`. Reçu de régression prospectif `7d163fee7be4038bc772169b9409ff2c2bcf23f275815af4dfb21da7afce5809`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Maison des premiers savoirs E00074 — contrôle final du 1 janvier 2027

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `a01d478485d006325f9b869dc94d42f457a1276e`. [Fiche](../atelier/001/e00074.md). GLB `9d5e0d576724b48a537b7c02eda90a0b6f1472064e4b2a960b6b73d06710a826`, plan canonique `992f182f4a0f59b41d60fdbdb29a8cfc664248aaa8dc83c566b3b4ee064b4b03`. Recette isolée : 447/447 contrôles, 44 nouvelles vues, 114.86 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 59/59, 0 vues | `696c0fa41e7e7bbb92af623c01a8c9b91edfe079af6278d4073234ff9a9e10fb` |
| marche | 112/112, 0 vues | `e7495d7aeebfba4f58d92697ee0df64813fefea3b44c1ffa12983fc6f028cac8` |
| jour | 138/138, 22 vues | `0432d30b8c53db129785219eee26231481bd2efa07ec760245fd6ed0e3f4bc07` |
| soir | 138/138, 22 vues | `d9f35a97298f8ee40fa472eca62346d24934b6a3edc6fb1160eff75db3ca4b27` |
| Régression E00070 | 112/112 | `6c4e071ee62fe2c2b74918e3f4d6446f169a223c680335f7597afa2cbecd53b9` |

Maison des premiers savoirs : cinq pans et suspension F1C corrigés pour dégager les appuis et la poutre, plan inchangé. Revue indépendante favorable au standard historique, 44 vues jour/soir et régression E70. Aucune affirmation d'absence exhaustive d'intersections ni de qualité AAA.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `19570af74b6080d15a5063d1d6d16b66079e0cb9bedb67932966208ec80d0ad1`, plan QA `55f06d1fab6b3829b63f9310988c9e90230a9cec054d0f98030664a91c71a917`, revue indépendante `6b11f803351717d091b82e7e123f6aa0f68a97befe5bb264b335de28a6eae4ea`. Reçu de régression prospectif `ae7a31e3d93405fc56ce308fe67caf5b8daa0de619da58900e2363f2197bb999`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Laverie des mouettes E00063 — contrôle final du 1 janvier 2027

Godot `4.8.stable.official.6b1d9928d`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `2b04762e73a6da935e1ee53e810ff551e04b9bf6`. [Fiche](../atelier/001/e00063.md). GLB `f30ab1b336005bbfa474d493fca95306455fe282c55f26eab915555807d5c541`, plan canonique `04bf642d6b5cd94722eaa89280090e7fa37f5635c3f62c22d8d5fb759a9fdea3`. Recette isolée : 654/654 contrôles, 54 nouvelles vues, 204.68 m à pied. Entrée et sortie E et carte propre.

| Banc | Résultat | SHA-256 journal de sortie |
|---|---|---|
| geometrie | 70/70, 0 vues | `2a3bede79b66cd15cce7c50b9a9d9ba6ee3282c99fccf99f25cd4c578f9d9957` |
| marche | 174/174, 0 vues | `07b03372ef5eb63605bbc92347e3277cc85eb8d15c3768aeb91b9ef4562b83b8` |
| jour | 205/205, 27 vues | `b4a72aa20de8a5874f795890d10d6168fc706b23e7bcfb891047b13b94b9dc4a` |
| soir | 205/205, 27 vues | `e48263022c858ce67022761d5a96e715230a0bde027554ea5727d0e49fa4d9ee` |
| Régression E00074 | 112/112 | `b071fd1c1d735ee7b90fb75f1486e1fd292433d6bc7898765701aa1d9556737a` |

Laverie des mouettes : les cinq noms de vues désormais portables et les trois corrections ciblées (barre de séchage, deux paniers imbriqués sous les tables, cordons des trois piles) sont contrôlés. Plan, adresse, collision et circulation conservés. Revue indépendante favorable au standard historique, 54 nouvelles vues jour/soir, régression E74. Aucun élargissement de la méthode ni de prétention AAA.

Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. Rapport isolé `03ab7e1b4d560ebe41b51cea803c665e6d495e078e95c1f8961c84254082808e`, plan QA `8d88bf8755c7c65b3abc641e8980d8c308c8dadc5188117f4912314ea575f3f2`, revue indépendante `d3e97c286f5ae3def391fecaba016d5274ebe9da50870b6156a9d0cb745dc8df`. Reçu de régression prospectif `e0cf54375c5a016bea9121bbf44435e0538aad9249e6eec8711b5ec0feb4e9fc`. Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées.

## Raccords du plan au terrain · 1er janvier 2027

Les deux cartes de part et d’autre d’une liaison peuvent employer des nords différents. Comparer les coordonnées directement faisait échouer à tort le 006 ↔ 007 et le 007 ↔ 008 dans les deux sens. La vérification emploie la rotation portée par l’entrée du plateau supérieur. Les bâtisseurs conservent leurs coordonnées locales. Au 058, la V2 est l’édition active.

Depuis la racine, `python -B -m unittest discover -s outils/tests -p test_raccords_plan.py` contrôle les 99 jonctions, les repères et les derniers paliers de chaque série disponible sur les plans. Les quatre tests passent, dont les refus d’un décalage de 2,5 cm, d’une transformation déformante et d’une mauvaise édition. Les 97 raccords directs et deux changements d’orientation concordent à moins d’un millimètre. Ces essais de plan laissent à contrôler le contact au sol, la hauteur libre et le passage dans le jeu.

## Plans de proximité du 006 au 008 · 1er janvier 2027

Sur la cible `4794b34f2`, `coordination/cartes-locales` corrige les emprises (`07857bddf`), partage la lecture des secteurs avec le jeu, indexe les rues et restitue le relief, les rives et les couches souterraines. Dernière retouche du terrain en `6e41a6f5a`. [Protocole reproductible](../../outils/README.md#lire-le-plan-de-rue-et-la-mini-carte).

- **Géométrie** — 2 545 emprises du 006 au 008 à trois échelles et 14 236 segments de voies et d’annexes, joints compris. Les 1 169 projections de contrôle incluent un ancien chemin du 001 et le lacet de Galey dans les deux sens. Aucun écart.
- **Rendu isolé** — 103 stations en trois formats, 510 lectures, au maximum 15 secteurs simultanés par vue et aucune relecture pendant 824 rappels à cadrage fixe. La sortie du plan local rend les secteurs et ferme le flux. Sur le PC d’essai, premier affichage médian de 12,8 ms, maximum de 157,7 ms. Les rappels pour les trois contrôles réunis ont pris en moyenne 3,0 ms jusqu’au dernier signal de dessin.
- **Choix mesuré** — Sur 22 destinations, la projection CPU (`691bc010b`) et celle par indice de sommet (`2552144e9`) ont donné les mêmes 22 fichiers PNG, octet pour octet. Sur ce passage, le premier affichage des trois vues ensemble est passé de 54,0 à 42,3 ms en moyenne. La côte du 007, repère 820, est passée de 232 à 182 ms. Un passage par version ne sépare pas les effets des caches. Ces valeurs ne mesurent ni le débit en marche ni celui du casque.
- **En jeu** — 81 contrôles sur Stachion, 70 sur Lexio, 70 sur Friben. Le menu, les onglets et la mini-carte ont aussi été revus à Rovia et Karluin avec 38 et 35 contrôles. Après correction des teintes des grèves, des dunes et des marais, les retours ciblés sur le 006 et le 007 ajoutent 48 et 48 contrôles. Aucun échec. Les reprises portent parfois sur le même trajet.

Les clichés relus incluent Aralo, Goskai, le pont de Pramio, les rives du sud, Suruva et le relais. Les grands volumes propres à certains quartiers, en particulier le casino de Lexio et les serres orientales de Friben, dépassent encore les symboles déclarés au plan. Reste à compléter leurs contours. Essais sur Godot 4.8 avec Vulkan, sans export Windows ni essai sur casque.

## Cartes et grands ouvrages du 005 au 008 · 1er janvier 2027

Suite de `coordination/cartes-locales` sur `c7b2d2e73`. Le 005 rejoint les [plans de proximité](passages.md#plans-de-proximité-des-plateaux-à-secteurs) avec ses coupes. Le dernier ajustement de Goskai est `c4458064c`.

| Disque | Lots fixes | Formes | Anneaux intérieurs |
|---|---:|---:|---:|
| Karluin | 53 | 753 | 34 |
| Stachion | 93 | 752 | 299 |
| Lexio | 145 | 816 | 15 |
| Friben | 100 | 953 | 171 |

Les quatre fichiers font 1 191 511 octets dans Git. Reproduction complète hors cache, six tests de projection et huit tests des nappes réussis. Les deux calculs d’aire concordent pour les 3 274 formes et les 46 548 triangles de la carte. Les 519 anneaux sont des découpes de la projection et ne correspondent pas tous à des cours praticables.

- **179 destinations** sur le banc graphique, en trois formats. 757 ouvertures de secteurs, 17 au maximum en même temps sur une vue, aucune relecture à cadrage fixe en 1 432 rappels. Premier affichage médian 17,2 ms, maximum 161,2 ms. Rappel moyen des trois vues ensemble 4,7 ms. Les résultats incluent la première lecture du plan sur ce PC. Les 179 lieux diffèrent du premier échantillon de 103.
- **444 contrôles en jeu** en comptant les reprises, sans échec. Rovia 38, Karluin 115, Stachion 81, Lexio 81, Friben 70. Après retrait des faux traits de voûte sur le plan de Goskai, 59 contrôles supplémentaires au seuil, dans la cité, à la grande caverne et aux vasques.
- **Revue** sur des vues dont le pavillon, les entrées et les coupes basses de Karluin, le Grand dédale, Galey, Goskai, la grève de Volupta, le casino, les serres orientales et les deux géodes. Le rectangle du Grand dédale exige vingt cases dont trois hors du disque. Les numéros 17 à 21 se distinguent à présent. La méthode traite la projection des appuis fixes. Elle ne distingue pas tous les niveaux superposés d’un bâtiment hors coupe. Aucune mesure sur casque.

## Galeries et repos du 001 · 1er janvier 2027

Reprise de la réserve du 001 dans `ed94c31c0`, essayée avec les cartes de `bedfbe729` dans `fc66ae74b`. [Méthode et cadrages](passages.md#de-la-voûte-de-tuf-aux-heures-du-vestibule). Les sources éditables et les banques ont été reconstruites avec Blender 4.5.17. Les quinze niveaux déjà exportés dans la dernière étude sont identiques octet pour octet. La production complète fournit aussi les niveaux 11, 14 et 17. Les 44 maillages d’appui et de relief des 22 lieux ou niveaux comparés sont conservés. Le niveau 20, les parures et les motifs communs restent identiques. Les trois plans et les dix-neuf niveaux du registre d’ascension ont été relus. Les dix-huit pavés, dix-huit suspensions, trente-trois banquettes et trois pupitres laissent au moins 2,612 m libres au centre des repos.

| Godot 4.8 sur PC, bureau isolé | Résultat |
|---|---|
| `--passages` | 91 contrôles, cinq départs, 2 694,38 m |
| `--ascension` | 162 contrôles, 16 198,22 m sur les vingt niveaux dans les deux sens et 2 792,03 m à Urbus |
| Détours du [contrôle de gabarit](../../outils/plateau/gabarits_001.py) | 293 tronçons pour la grotte, 277 pour Medai et 142 pour la tour. Les quinze allers-retours complémentaires retrouvent 42, 38 et 10 appuis dans cet ordre. Écart maximal de 7,05 cm en arrondissant au-dessus. |
| Grande salle avec `--sol` | 110 appuis sur cinq allers-retours. Écart maximal de 10,31 cm en arrondissant au-dessus. |

Aucun écart sur les 253 contrôles, aucun choc, appui perdu ou rattrapage sur les 46 trajets principaux. Les 200 appuis complémentaires sont vérifiés séparément avec une tolérance de 14,9 cm. Aucun diagnostic à l’import ou dans les journaux d’erreur de ces essais.

**Revue de direction sur écran.** En profil 2 à 1 440 × 810, 78 captures relues dont 77 angles conservés. Les deux faces du pont de tuf rejoignent la roche. La sortie reste très claire, mais les marches et la galerie de retour se détachent sous le pont. À Medai, les deux regards plongeants retrouvent le canal entre les arcades et la roue. Une pierre cachait les palmes sur une première vue rapprochée. En reculant vers le centre du palier, on distingue feuilles, racines et fragments de la vasque. À l’est du vestibule, la double ligne tourne devant la pile et mène à la première marche. La descente garde la sortie en vue. Aux [dix-huit repos](passages.md#les-ouvrages-des-dix-huit-repos), les deux sens distinguent les thèmes par leur plafond, leur pavement et leur meuble. Six vues de près permettent en plus de revoir les passepoils, les coussins et les accoudoirs. Les points de vue de travail ne remplacent ni un parcours au casque ni l’avis du joueur.

Le relevé des troncs proches a été confronté à sept stations de surface. Dans un rayon de 22 m, il renvoie quinze candidats à `lierre` et deux à `bassin_rive`. Les cinq autres jeux de coordonnées ne donnent aucun candidat. Le plus proche à `lierre` est un hêtre à 2,967 m. Les alignements des maisons ordinaires restent hors de ce lot.

## Le cadran des passes au 004 · 1er janvier 2027

Sur `coordination/reprise-004`, la [tour et les rives du bassin](passages.md#le-cadran-des-passes) s’ajoutent à `56ee49cb3`. Les 89 départs, 196 groupes d’emprises et sept fiches de coupes antérieurs sont conservés. Les quatre GLB et la source Blender correspondent à l’état du jeu `84ccdc9c7`. Les 90 repères se répartissent sur 16 onglets.

**Géométrie.** Le test des surfaces a localisé 16 triangles superposés dans un potelet de la balustrade. Après raccord, les sept maillages totalisent 248 417 triangles conformes. Trois essais de l’escalier et neuf des toits et plans passent. Les 57 tronçons, loge comprise, donnent 1 000 333 triangles examinés par le contrôle de gabarit. Les 17 coupes du puits portent les extrémités des 16 volées du trajet joué. La vérification des cartes accepte la fin de ligne CRLF de la copie Windows pour le dernier saut de ligne du JSON compact. Tout autre octet différent reste signalé.

**Écran, Godot 4.8, bureau isolé.** La première sonde d’atelier lisait un plan sans l’avoir ouvert. Elle vérifie maintenant la mini-carte visible après son recentrage. L’essai qui s’est arrêté à la compilation de cette sonde a été écarté et entièrement rejoué après typage. Les 105 lectures des paliers pendant la marche passent. Les jardinières masquaient le canal sur la première vue du balcon. Le nouveau cadrage au même point montre la place et les toits. En tournant la tête, les arcades, les fleurs et l’armille restent visibles. Les cadrans qui se répétaient aux angles ont laissé place à une alternance de paysages et de roses des vents. La comparaison de la silhouette avec l’étude peinte conserve une réserve sur la densité des façades éloignées, particulièrement visible depuis le toit.

| Série rejouée | Contrôles sans écart |
|---|---:|
| Trajet 81 avec carte, montée et retour, 345,02 m | 225 |
| Départs 590, 537, 544, 507, 512, 538, 545, 559, 572, vol et retour | 131 |
| Voies des calfats 78 à 80 dans les deux sens | 112 |
| Passage par la porte du 003 | 10 |
| 24 angles de marche sur la voie 81 | 167 |
| Place et canaux depuis 590, 537, 544 et 507, plans et revers | 90 |

Au total 735 contrôles. Sur les quatre voies parcourues dans les deux sens, 906,99 m cumulés sans choc, reprise ou perte d’appui. Les reprises photographiques de la même voie sont exclues de la distance. Pas vertical maximal de 2,82 cm en arrondissant au-dessus. Aucune mesure de confort au casque.

Pour reproduire, fabriquer avec `python -B outils/plateau/produire_004.py lieux cadran --blender $blender --godot $godot`. Exécuter `test_jour_carre.py`, `test_rovia_toits.py` et `rovia_gabarits.py cadran` dans `outils/plateau`. Au [contrôle isolé](../../outils/README.md#essais-windows-en-arrière-plan), passer `--rovia --carte --trajets --voies=81 --vues=590`, puis `--rovia --album --carte --vol --revers --vues=590,537,544,507`. Pour retrouver les 24 angles, ajouter à `--rovia --trajets --album --voies=81` les arguments suivants, dans le même ordre.

```text
--angle=81,0,-88,15,0 --angle=81,2,-90,3,0 --angle=81,4,-86,13,0 --angle=81,7,0,9,0
--angle=81,17,-88,2,0 --angle=81,27,-95,7,0 --angle=81,38,172,10,0 --angle=81,40,-92,13,0
--angle=81,51,-42,6,0 --angle=81,55,22,-24,0 --angle=81,55,-4,-57,0 --angle=81,50,0,-19,1
--angle=81,47,-98,-15,1 --angle=81,29,92,-8,1 --angle=81,8,175,-17,1 --angle=81,5,92,-20,1
--angle=81,3,179,6,0 --angle=81,9,-90,3,0 --angle=81,19,0,9,0 --angle=81,31,0,8,0
--angle=81,43,0,9,0 --angle=81,52,45,-8,0 --angle=81,53,128,-28,1 --angle=81,26,-32,15,1
```

## Les jardins flottants du 004 · 1er janvier 2027

Sur `coordination/reprise-004`, après `68a4c802d`, la [route d’Usco](passages.md#le-lac-en-croissant-et-usco) relie le restaurant, la maison des semences, la treille et la mise à l’eau. La scène [Usco](../../sources/plateau/Usco.blend) se refait par `produire_004.py lieux usco` avec Blender et le cache de projection. Vérifier les emprises par `rovia_emprises.py --verifier` et les passages par `rovia_gabarits.py usco`. Les autres chantiers du registre gardent leurs poses. 202 lots fixes, 8 228 emprises, 31 coupes. Les 92 départs sont répartis sur 16 onglets.

- **Fabrication.** Premier export refusé sur 7 674 triangles répétés. Deux pièces de la ferme créaient la même ligature et les deux cosses recréaient la tige. Après partage des pièces communes, 10 banques, 30 maillages et 1 777 514 triangles sans répétition orientée ni face écrasée. Le contrôle de hauteur libre examine 4 012 040 triangles sur 64 tronçons.
- **Retour du vol.** Au 519, la première face touchée était bien à 6,640 m mais sa normale verticale de 0,484 ne permettait aucune pose. Le départ se déplace de 36 cm vers le nord et de 48 cm vers l’est, soit 60 cm en tout. Le pan long donne 6,827 m et une normale verticale de 0,834. La visée reste sur le même point. Les onze essais de `test_rovia_toits.py` comprennent l’ancien cas refusé et les retours du restaurant et de la graineterie. Le seuil du jeu reste de 0,75.
- **Jeu Windows.** 1 089 contrôles sur les départs du plateau avec carte et vol, 102 sur les sept témoins rapprochés, 100 sur les voies 22 à 25 et 82 à 84, 225 sur le cadran et ses paliers. Avec rendu, 131 contrôles sur six destinations et 144 en chemin. Total de 1 791 contrôles sans écart. Les sept voies du lac parcourues en deux sens couvrent 864,617 m, sans choc, perte d’appui ni reprise, avec un pas vertical maximal de 2,23 cm. Les prises de vues sur six de ces voies reprennent 789,972 m de ce parcours. Les 345,017 m de la voie 81 au cadran restent praticables dans les deux sens.
- **Relecture de 62 images.** Les deux portes cadrent la succession du lac, de la boutique et du jardin. Les tables se contournent, les suspensions dégagent le regard vers les bambous et la falaise dépasse le faîte des maisons. Le poteau proche est visible en tournant à droite au 519. La table du restaurant se voit en entier au 541. Les silhouettes répétées des cabanes restent visibles de l’autre rive. Le rapprochement porte sur l’étude peinte du projet. L’avis du propriétaire, la navigation au casque et les performances en qualité maximale restent ouverts.

Arguments du banc de rendu pour les 23 vues en chemin, à réunir dans un même appel.

```text
--rovia --album --trajets --voies=22,24,25,82,83,84 --vues=519
--angle=24,2,20,6,0 --angle=25,2,0,9,0 --angle=22,30,87,9,0 --angle=22,14,-10,5,0
--angle=82,0,-12,6,0 --angle=82,2,-17,2,0 --angle=82,3,7,-4,0 --angle=82,4,91,-4,0
--angle=82,5,-104,-13,0 --angle=82,6,56,2,0 --angle=82,8,-2,4,0 --angle=82,10,-10,5,0
--angle=82,13,28,2,0 --angle=82,15,88,-12,0 --angle=82,17,3,6,0 --angle=82,20,-154,3,0
--angle=83,4,-78,-6,0 --angle=83,8,133,2,0 --angle=84,3,0,-9,0 --angle=84,5,170,8,1
--angle=82,12,-169,6,1 --angle=82,9,180,4,1 --angle=82,3,162,9,1
```

## Les rues de Shiyaya au 005 · 1er janvier 2027

Sur `coordination/reprise-005`, depuis `2db970125`, le [village](passages.md#shiyaya-autour-du-puits) garde les 76 premières stations et les axes des maisons de la V1. Le regard du 613 se relève vers le puits. Le 677 et le 678 ouvrent deux vues de près. Les 78 repères sont atteignables par les 15 onglets du plan.

- **Fabriquer.** Exécuter `karluin_lieux.py`, puis [karluin_blender.py](../../outils/plateau/karluin_blender.py) avec `-- . shiyaya simples puits` depuis la racine. Actualiser `emprises_secteurs.py karluin` et le relire avec `--verifier`. Trois sources Blender et douze banques vérifiées. 124 maillages, 567 300 triangles conformes. 48 recettes, 144 banques, 40 612 poses sur le 005. Le plan conserve 914 formes dans 54 lots.
- **Écarter les répétitions.** Avant correction, 26 paires d’entrées du même modèle à moins de 72 m et une paire à 9,48 m. Après [répartition par voisinage](../../outils/plateau/variantes_plan.py) et reprise des frontons et des perrons, 86,75 m au minimum entre deux portes identiques. Mesure horizontale au centre du vantail, après rotation et application de l’échelle. Le contrôle des [cinq essais](../../outils/plateau/test_variantes_plan.py) rapproche aussi chaque devanture de sa parure et de sa lampe dans le registre exporté.
- **Marcher.** `karluin_shiyaya_plan.py` sonde 7 073 671 triangles sur 984 tronçons, `karluin_bains_plan.py` 164 630 sur 36 tronçons. Avec `--karluin --vues=613 --trajets --rues --voies=romarin,sauge,treilles,tisanes,source,cote_des_pres,poternes,paturages,bains,palmes,chaises,pignon,rue_44,rue_45,rue_46,rue_47,rue_48,rue_49`, 18 trajets dans les deux sens, 8 325,534 m sans choc, reprise ou perte d’appui. Le plus grand pas vertical est de 3,82 cm. Rejouer aussi `--karluin --vues=613,614,676,677,678 --carte --revers`, puis avec `--album`.
- **Relire.** Les cinq essais en jeu donnent 59, 57, 90, 84 et 22 contrôles réussis, soit 312 sans écart. Parmi les 65 images revues, 31 couvrent les départs et les plans, 24 la marche autour des maisons, quatre le survol et six les mêmes repères au couchant. Les portes voisines se distinguent par les couleurs, la position du perron et le profil de l’auvent. La lucarne reste lisible près des séchoirs. Depuis la hauteur du puits, la grille se traverse et les branches libèrent la vue sur les allées. L’extérieur du cercle reste dégagé et le dessin concentrique des rues se remarque en altitude. Revue d’atelier sur PC, sans essai physique du casque ni avis du propriétaire.

Pour rejouer les cadrages [du jour](../../outils/plateau/angles_005/shiyaya.txt) et [du soir](../../outils/plateau/angles_005/shiyaya_soir.txt), fournir le chemin de Godot sans console et deux dossiers de sortie neufs. Depuis PowerShell, après l’import et sous le [contrôle isolé](../../outils/README.md#essais-windows-en-arrière-plan), les lignes du fichier sont les arguments du jeu.

```powershell
$jour = Get-Content -LiteralPath outils/plateau/angles_005/shiyaya.txt
$soir = Get-Content -LiteralPath outils/plateau/angles_005/shiyaya_soir.txt
python -B outils/horunka/controle_isole.py $godot $dossierJour --projet jeu -- @jour
python -B outils/horunka/controle_isole.py $godot $dossierSoir --projet jeu -- @soir
```

## Le belvédère du méridien au 005 · 1er janvier 2027

Sur `coordination/reprise-005` depuis `071782a8a`, le [méridien](passages.md#le-méridien-rompu-au-005) porte les repères du plateau à 80 dans 15 onglets. La première proposition réutilisait la clé de la longue-vue de l’auberge. Le contrôle des noms a rejeté le doublon. Les 78 anciennes stations et leurs poses sont identiques, les deux appareils ont des clés distinctes.

1. Refaire `karluin_lieux.py` puis `karluin_blender.py` avec `-- . meridien asters bords`, et `karluin_voies.py`. Recalculer `emprises_secteurs.py karluin`, le relire avec `--verifier` et exécuter `controle_quartiers_005.py`. On obtient 56 lots fixes et 947 formes, 51 recettes, 152 banques et 42 414 poses. Les deux annexes contiennent 500 et 1 302 poses réparties chacune sur 29 cellules.
2. Le premier export avait six montants répétés aux jonctions des volées et des repos. Les rampes alignées se partagent désormais un seul montant. Sur les huit banques livrées ici, `surfaces.py --depuis 071782a8a` confirme 88 maillages et 383 023 triangles. `karluin_meridien_plan.py` vérifie 168 tronçons et 326 275 triangles, `karluin_voies.py --verifier --gabarit` vérifie les deux annexes au fichier près et examine 1 477 922 triangles sur 593 tronçons.
3. En jeu, `--karluin --vues=601 --trajets --voies=meridien,astres,oculaire,retour_sud,armille` donne dix parcours, 507,052 m et un pas vertical maximal de 4,53 cm. La voie 0 parcourue dans les deux sens avant la finition du sentier latéral donne 22 474,86 m. Zéro choc, perte d’appui ou reprise. Les 13 contrôles du raccord 004 ↔ 005 et 87 contrôles de repères et retours réussissent sur la composition avec les cercles. La modification commune des quartiers a aussi été éprouvée sur les repères du 004, du 006, du 007 et du 008, avec respectivement 80, 51, 43 et 59 contrôles réussis.
4. Le [sélecteur de cellules](../../jeu/plateau/cellules_terrain.gd) retient les voisinages de la caméra et du corps et les cellules déjà chargées. Le tableau complet reste accessible pour la décompression. En grande portée, le parcours intégral est conservé. Les [256 comparaisons](../../outils/tests/test_cellules_terrain.gd) face au parcours intégral concordent aux bords des cellules, en vol et à pied. La séparation des [instances](https://docs.godotengine.org/en/stable/tutorials/3d/using_multi_mesh_instance.html) et des [portées de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) vise à conserver les pierres quand leurs ornements sont hors de portée. Cet essai établit la concordance des ensembles, sans chiffrer un gain de fréquence d’affichage.

**Revue sur écran.** Les [positions de jour](../../outils/plateau/angles_005/meridien.txt) et [du couchant](../../outils/plateau/angles_005/meridien_soir.txt) se lancent comme celles de Shiyaya. La première descente débouchait sur une pente nue. Le passage sous les anneaux offre maintenant un retour de face vers l’observatoire. La silhouette de la lunette et les bagues restent lisibles depuis la passerelle. Les premières feuilles contre le fût court se découpaient en noir. L’essai des deux teintes seules a échoué. Le passage de la lumière au revers des feuilles du 005 rétablit le vert au 628. Vérifier également `--karluin --album --echantillons --vues=601 --coupes=0,61,23,902 --lointain` pour les 15 vues vers la ville. Les grands dégagements au-delà des rangées de pierres manquent encore de détails en vue aérienne. Les essais PC ne couvrent ni le casque physique ni le jugement du propriétaire.

### Appuis et ferronnerie du 005 · 1er janvier 2027

Sur la branche `coordination/reprise-005`, la première lecture des 152 banques de Karluin au commit `c0c1adfe2` signalait 24 banques avec des faces orientées identiques et une avec un triangle écrasé. Chaque diagnostic s’arrête au premier maillage en défaut de sa banque. La deuxième passe a notamment découvert un cintre et une rosace répétés sur chaque face des huisseries du café.

| Recettes Blender du 005, dans l’ordre des essais | Correction et contrôle sur PC |
|---|---|
| `fonte donjon citerne` · `b180394a9` | Un poteau par jointure de garde-corps. La poutre du creuset traverse le plafond d’une seule pièce. Dix repères et neuf détours, de la herse à la vasque. |
| `cafe rebord auberge chambre galeries remontee gradins porteur` · `fe5ae3b6b` | Un bandeau par poutre, des gonds communs aux deux faces de la porte, une tringle entre deux montants. Vérification du café, des quais, de l’auberge et du puits de remontée. |
| `bascule mine filons` · `f88d6cb79` | La rive du tablier est continue et les deux réas partagent les mêmes traverses. Sur le cadran du verrier, le losange en émail est assemblé à onglet. Le carré, le pentagone et l’hexagone restent distincts. Vue de retour au 652 et vérification du lac et des voies minières. |
| `dedale rempart cristal` · `d7e747840` | Les deux branches de la lanterne se rejoignent sous une pointe. Sur les paliers, le montant de la volée reçoit aussi la lisse plus basse. Refaire le rempart, les 526 marches et l’accès au 006. |

**Rejouer.** Après chaque reconstruction, lancer `controle_quartiers_005.py`, puis `emprises_secteurs.py karluin --verifier` depuis [l’atelier](../../outils/README.md). Les 51 recettes, 42 414 poses et les 947 formes de 56 lots sont conservées. Treize anciennes recettes déclarent désormais la liste de leurs exports. Les dix-sept fichiers Blender modifiés sont relisibles par le vérificateur de sources. Après le quatrième lot, `python -B outils/plateau/surfaces.py --depuis c0c1adfe2 --appuis-identiques` compare 25 banques et 98 maillages dont 35 d’appui. Les 48 876 triangles d’appui sont identiques, ainsi que leurs sommets et leurs matériaux. Le gain net est de 19 846 triangles sur le décor, y compris les reprises de formes. Avec `071782a8a` comme témoin négatif, la comparaison refuse les huit nouvelles banques du méridien. Toute la série `jeu/art/karluin/*.glb` relue explicitement donne **152 banques, 1 177 maillages et 11 425 360 triangles conformes**.

**En jeu.** Quinze essais isolés et 1 173 contrôles sans écart, avec la carte et les vues en sens inverse. Les 31 voies en aller-retour et les quatre traversées de la tour donnent 66 parcours sur 12 714,93 m, sans choc, perte d’appui ou repositionnement. Le second passage de la tour pour les images est exclu de la distance. Pour la tour, combiner `--karluin --cristal` avec `--carte`, puis `--epreuves`. La contre-revue du 619 montre les branches des garde-corps sur le ciel. La sortie vers le pavillon du 006 est restituée. Les abords du puits 609 et le parvis du dédale 617 restent dégarnis. Cette vérification de géométrie sur écran ne vaut ni validation artistique du plateau ni essai au casque.

### Raccords du 006 au 008 · 1er janvier 2027

Sur `coordination/appuis-006-008` depuis `cd9d82a38`, le [contrôle de surfaces](../../outils/README.md) a signalé 19 banques parmi les 624 de Stachion, Lexio, Friben, des Aiguilles et des Nacres. La reprise porte sur huit sources Blender.

- **007, `358b4e5a7`.** Au lac de Pramio, les deux bordés du canot partagent les mêmes amarres. Les cordes de chaque tronçon du ponton partagent leurs ligatures. Les 1 282 triangles de contact sont identiques. Le contrôle de Pramio relève 70 551 appuis et 178 gabarits. Rejouer la voie 2 et les vues 821 à 823. La vue du moulin montre la roue et les attaches du ponton. Elle ne cadre pas le canot en entier.
- **006, `a0e27cdb0`.** Les deux branches des racines de Galey gardent une seule fermeture au collet. Les feuilles pliées ont une nervure commune. Les deux dernières volées du Damier partagent un seul fond vertical. Le losange des abris est monté à onglet. La rive du plan de la source est recalculée, avec les mêmes limites et 25 formes. Rejouer les voies 8, 9 et 11 et les vues 708, 714, 717 et 728. Les quatre contrôles des abords, du détour, de Galey et du Damier aboutissent. Les générateurs du 005 et du 006 partagent maintenant les montants et le losange. La reconstruction témoin des recettes `filons` et `citerne` donne les quatre mêmes GLB du 005, à l’octet près.
- **008, `70047fb71`.** La bande de sol intérieure et la grande couronne des paliers 2 à 7 et 11 de Friben partagent une rive à 9,213 m. Les montants des planches, de la galerie et du beffroi de Suruva sont communs aux travées qui les rejoignent. Le contrôle de la ville relève 139 806 appuis et 111 devantures. Les contrôles des Orients et de Suruva passent. Rejouer les voies 0 et 7, les vues 902, 903, 913, 925 et 926 et leurs revers.

**Résultat combiné.** Avec `python -B outils/plateau/surfaces.py --depuis cd9d82a38 --appuis-sans-doublons` au terme du lot, 20 maillages de contact conservent leurs 20 629 faces distinctes. Les 19 banques reconstruites comptent 87 maillages et 663 176 triangles. La lecture explicite des 624 banques donne 3 678 maillages et 13 310 146 triangles conformes. Les onze tests du lecteur et les six des emprises passent. Neuf essais PC isolés, 471 contrôles sans écart. Six voies dans les deux sens, 34 559,29 m sans choc, perte d’appui ou repositionnement. Le relevé inclut les cartes locales. La place autour du portail de Friben et plusieurs arrières de rues restent dégagés. La vérification ne porte ni sur la totalité des vues ni sur le casque.

### Assemblages du 004 · 1er janvier 2027

Sur `ee2293279`, le contrôle des 252 banques de Rovia signalait 30 banques à reprendre. Les corrections de `8552074f2` et `45d3f1630` portent sur les générateurs. Elles conservent les motifs des verrières, les voiles et les nacres en partageant les joints, les pointes ou les pièces répétées. Le pieu de jonction des pontons garde les deux hauteurs de contact. Le tirage des suivants reste inchangé. Dans le calcul des dallages, seules les faces dont deux sommets se confondent à la précision de l’export sont écartées.

Les 17 sources Blender ont été relues. Les 30 banques reconstruites passent de 3 218 236 à 3 182 598 triangles, soit 35 638 de moins. Pour reproduire le contrôle, lancer `python -B outils/plateau/surfaces.py --depuis ee2293279` sur ce lot, puis le même lecteur avec les chemins des 252 GLB du dossier `jeu/art/rovia`. Le résultat complet donne 789 maillages et 14 091 724 triangles conformes. `rovia_emprises.py --verifier` confirme les 8 228 emprises et 31 coupes. Les 28 tests de surfaces, d’emprises de secteurs et de toits passent.

La comparaison des 29 maillages d’appui entre les deux versions a été répétée depuis les objets Git. Sur le tronçon `3035bcb56` à `45d3f1630`, `--appuis-sans-doublons` suffit. Sur l’ensemble, on exclut des anciennes faces les 18 triangles à sommet répété avant de comparer les faces orientées avec `_copies_seules`. Les 42 copies exactes des fonds de pieux sont les seuls autres retraits. Les **103 951 faces distinctes de surface non nulle** conservent position, sens et matériau.

Les cinq essais PC isolés totalisent **1 188 contrôles sans écart**. Le contrôle `--rovia --carte` a porté sur 22 destinations. Avec `--rovia --trajets --vues=564 --voies=28,29,35,36,37,40,47,48,52,55,56,57,65,66,67,68,71,74,75,77,78`, 21 voies parcourues dans les deux sens donnent 4 071,724 m sans choc, perte d’appui ni reprise, avec un pas vertical maximal de 6,44 cm après arrondi supérieur. Les deux contrôles `--porte` du 004 et du 005 confirment les liaisons voisines.

Relecture à l’écran avec `--rovia --album --carte --vues=564,532,533,575,578,587,571,526,561,577,585,573`. Le dessin du patron reste lisible sur la table sous la rose de verre. Les auvents des viviers, les branches autour de l’oratoire et les lignes du carrelet restent continus aux angles observés. Les plans et mini-cartes ont été relus par sondage. Ces essais ne couvrent ni tous les angles ni le casque.

### Linteaux de la tour du sud · 1er janvier 2027

L’examen des banques de la tour en complément de celles de Rovia a isolé **16 niveaux et une banque d’ornements**. Les deux branches de chaque V romain dessinaient la même barrette au pied. Dans `ascension_blender.chiffre`, la seconde branche ne pose désormais que sa traverse haute. Les X gardent leurs quatre extrémités. Sur la rose des vents, chaque moitié de pointe est un triangle. Son quatrième sommet se trouvait au milieu du côté opposé. Cette reprise porte sur la géométrie des décors existants du 004. Les exports des autres tours sont inchangés.

Reproduction avec `python -B outils/plateau/produire_004.py granit --blender $blender` et `python -B outils/plateau/surfaces.py --depuis 98a533523 --appuis-identiques` sur `7acfbaea0`. La comparaison des faces de chaque paroi ne relève que 23 barrettes en double. Les 24 demi-pointes d’émail conservent leur surface à moins de 10⁻⁹ m² près. De 590 920 à 590 620 triangles dans les 21 banques. Les 108 208 triangles des 32 maillages d’appui comparés sont identiques, tout comme le plan de la tour après normalisation des fins de ligne.

Les contrôles ont porté sur les huit dossiers `rovia`, `granit`, `karluin`, `stachion`, `lexio`, `aiguilles`, `friben` et `nacres` de `jeu/art`. Après contrôle des fichiers par rapport à leurs objets Git et reprise des 17 banques, **1 049 banques, 5 774 maillages et 39 417 850 triangles** passent le lecteur de surfaces. Cette vérification porte sur les maillages exportés. Elle ne juge ni la densité des décors ni la superposition de deux objets placés séparément.

Sur PC, `--rovia --granit --salles` avec la liste des vingt niveaux vérifie les arrivées et les détours des niveaux 10 et 18. Le parcours `--rovia --granit --niveaux=18 --continu` couvre les trois derniers niveaux aller et retour. Six tronçons et 1 770,243 m sans choc, perte d’appui ni reprise. Avec `--rovia --granit --album --niveaux=1,6,16,20`, les 28 vues et plans relus montrent les accès, les escaliers, le passage sous les arcs et la nef bleue. Le linteau XX reste lisible. Les angles d’arrivée ne cadrent pas de près tous les V. Le décompte des barrettes provient de la comparaison des faces. **140 contrôles en jeu sans écart** sur les trois essais.
