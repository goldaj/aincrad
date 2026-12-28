# Horunka · Charger le décor au fil de la promenade

[Jeu](README.md) · [Fabrication](fabrication.md) · [Essais Windows et VR](essais.md) · [Raccorder la prochaine zone](../atelier/README.md#dune-zone-à-la-suivante)

Cette étude porte sur le témoin **0.2.0**. Pour le découpage du disque, les contacts de la version 0.3.0 et le retour en vol, voir [Secteurs et contacts](../plateau/terrain.md#secteurs-et-contacts) et les [mesures de marche](../plateau/essais.md).

La visite est **solo**. Le jeu ouvre le fichier d’Horunka sur le plateau 001. Les 99 autres étages n’ont aucun décor jouable dans cette version. Le nombre de blocs indiqué ici inclut les niveaux de détail d’un même endroit. Ce nombre ne mesure ni la taille du monde ni sa couverture documentaire.

## Ce qui reste chargé

- Sol, relief, textures communes, prototypes, dix bâtiments, objets du village, quatre îlots et fond de paysage forment le socle de cet essai. Les 3 825 cylindres de collision des arbres et rochers proches restent disponibles dans un rayon de 335 m pour les 300 m de marche. Les collisions des ouvrages se gèrent à part.
- Les plantations ont un [index local](../../jeu/monde/quartier.json) et un [fichier à accès direct](../../jeu/monde/horunka-001.bin). Le moteur lit la table et les cylindres à l’ouverture. Il lit ensuite les blocs demandés selon la distance et l’altitude. Il garde une couronne tout autour de la caméra pour les demi-tours, notamment en casque. Les arbres du point de retour sont protégés en vol libre. La carte M peut relire les silhouettes utiles sans replacer les modèles.
- Les [groupes d’instances de Godot](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) ont chacun une boîte de visibilité. Les groupes hors du champ peuvent sortir du rendu tout en restant disponibles. Sur PC Forward+, les [volumes d’occlusion](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html) des dix maisons masquent aussi certains objets. Les [plages de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) font le relais entre les modèles. Le déchargement des blocs éloignés est indépendant.

## Découpage retenu

| Contenu | Côté d’une maille | Blocs | Portée de base en Équilibré à 750 m |
|---|---:|---:|---:|
| Arbres proches | 40 m | 3 499 | 67 m |
| Arbres intermédiaires | 40 m | 3 499 | 218 m |
| Silhouettes des arbres | 80 m | 1 142 | 821 m |
| Roches et gros éléments | 32 m | 357 | 118 m |
| Talus et sous-bois | 32 m | 363 | 66 m |
| Herbes et fleurs des champs | 32 m | 332 | 74 m |
| Céréales | 32 m | 9 | 178 m |
| Potagers | 8 m | 54 | 178 m |

[Le gestionnaire](../../jeu/rendu/couvert.gd) ajoute une marge d’entrée, puis une marge de sortie plus large. Une caméra à la lisière d’une cellule ne provoque donc pas de chargement à chaque pas. En vol, la trajectoire à 232 ms est estimée jusqu’à 94 m en avant. Un déplacement instantané supérieur à 68 m donne la priorité aux quelques cellules touchant les 3 m autour de l’arrivée. Le reste arrive progressivement. À chaque franchissement d’une maille élémentaire de 8 m, une vérification protège d’abord le sol qu’on voit sous ses pieds. Si un bloc manque, le gestionnaire reprend la réponse déjà prête ou lit le seul bloc local encore nécessaire. Les compteurs `rattrapages` et `pic_rattrapage_us` isolent le coût de ce dernier recours. Un retour suivi d’un départ dans l’autre sens peut rendre obsolètes des lectures déjà lancées. Elles sont alors abandonnées avant l’installation.

[L’accès en arrière-plan](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) porte ici sur des portions du fichier. [Le lecteur](../../jeu/rendu/secteurs.gd) possède son propre [FileAccess](https://docs.godotengine.org/en/stable/classes/class_fileaccess.html). Une tâche [WorkerThreadPool](https://docs.godotengine.org/en/stable/classes/class_workerthreadpool.html) lit et décompresse jusqu’à 24 blocs par lot, avec une limite de 384 Kio. Les [règles d’accès à la scène](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html) conduisent à réserver les nœuds, le rendu et la physique au fil principal. La tâche est rejointe à la fermeture. Objectif par image de 1,2 ms sur écran et 0,85 ms en casque pour le gestionnaire, avec jusqu’à 1,2 ms de plus en déplacement très rapide. Un lot déjà commencé, le calcul des éléments à charger ou une arrivée instantanée peuvent dépasser ce temps.

### Relire ou reconstruire

Le [générateur](../../outils/horunka/couvert.py) produit 10 877 935 octets dont 10 579 283 de blocs. Format petit-boutiste `HC01`. L’en-tête `<4s7I` donne la signature, l’étage, le nombre de blocs, puis les effectifs de cylindres, de troncs solides, d’arbres, d’éléments de talus et de touffes. Viennent les lignes `<3i3I` de l’index (bande, X, Z, position absolue, taille stockée, taille déployée) et les cylindres `<5f` (X, Y, Z, rayon, hauteur). Les blocs plus petits que leur taille déployée utilisent zlib, [décompression DEFLATE dans Godot](https://docs.godotengine.org/en/stable/classes/class_packedbytearray.html). Chaque lot de même essence commence par `<II` (identifiant et effectif), puis douze flottants 32 bits par transformation. L’encodage commun vient d’[Agent Toolkit](../../PROJECT_TOOLKIT.md#scènes-3d).

Relancer `python -B outils/horunka/preparer.py` puis `python -B outils/horunka/ressources.py` dans [l’environnement de fabrication](fabrication.md). Le contrôle des 9 255 blocs et la reproduction à l’octet près sur deux générations couvrent aussi les 3 808 groupes de feuilles tombées et de fougères en pied d’arbre, soit 30 501 éléments de talus au total. Lors de la conversion depuis `8be319d`, les positions X, Y, Z triées à précision 32 bits étaient identiques pour les trois représentations de chacun des 18 361 arbres, les 26 693 éléments de talus et les 248 972 touffes et cultures. La séparation ultérieure de huit paires de troncs, tracée dans `pieds_ajustes`, a modifié localement les abords. La version actuelle compte 248 929 touffes et cultures.

## Vérification en mouvement

La [marche à hauteur d’œil](comparaison.md#marche-à-hauteur-dœil) est le test prioritaire. Le trajet en vol accéléré éprouve le chargement dans un cas extrême.

Depuis le dossier de l’export dans PowerShell, exécuter `.\Horunka.exe --xr-mode off --disable-vsync --max-fps 30 --resolution 1600x900 --audio-driver Dummy -- --controle --secteurs`. Le [scénario](../../jeu/controle.gd) traverse deux fois les bois en vol rapide, quitte le domaine, revient au marcheur et change l’horizon de 120 à 1 800 m. Lire `mesures.flux` dans le résultat et les champs `secteurs` dans les journaux. `manques` compte les blocs existants absents sous la caméra dans les bandes sondées. Un manque ou une erreur de lecture invalide le parcours. Surveiller aussi `delai_max_us`, `pic_us`, `perimes`, `depassements` et le retour de la file à zéro.

Relevés du 27 décembre 2026 dans le moteur, GTX 1070, Windows, profil Équilibré, sur les 9 253 blocs de la première version du découpage, avant ajout de la litière. Les octets ci-dessous comptent uniquement les matrices de ces plantations. Ils excluent les structures du moteur, les autres géométries, les textures et les copies éventuelles du pilote.

| État | Blocs actifs | Groupes | Instances | Octets des matrices |
|---|---:|---:|---:|---:|
| Avant découpage, tout le couvert | — | 20 519 | 333 847 | 16 024 656 |
| Après découpage, accueil | 735 | 1 708 | 89 986 | 4 319 328 |
| Loin du village, aux deux passages | 53 | 372 | 16 454 | 789 792 |
| Retour au marcheur, aux deux passages | 728 | 1 705 | 86 746 | 4 163 808 |
| Horizon réduit à 120 m | 334 | 1 311 | 72 486 | 3 479 328 |
| Horizon porté à 1 800 m | 1 476 | 2 453 | 90 847 | 4 360 656 |

Au démarrage, 91,7 % de groupes en moins et 73,0 % d’octets en moins pour les matrices. Sur le trajet à 30 images/s, 442 contrôles de présence réussis et trois réponses périmées écartées. Le coût du gestionnaire sur le fil principal reste sous 2,56 ms pour 95 % des images du vol accéléré. Une répétition accélérée sans affichage a manqué 8 points avant la protection du pied de la caméra. Après correction, cinq séries consécutives sans affichage et un nouvel essai Vulkan ont réussi les 442 points chacune. Six boucles supplémentaires sans affichage ont retrouvé 372 groupes au large et 1 705 à chaque retour. Ces mesures n’excluent pas une apparition progressive des détails en périphérie ou une pointe sur une autre machine.

En vues fixes à 1 920 × 1 080, champ vertical de 68°, 76 images mesurées par vue, limite désactivée, [banc de comparaison](comparaison.md) séparé du test de circulation, la place atteint 65,7 images/s, le bois 54,7 et les blés 62,0. Le 95ᵉ percentile des temps d’image est de 15,98 ms, 19,15 ms et 16,75 ms respectivement. La charge en 4K ou en casque est différente.

## Vérification de la distribution 0.2.0

Sur l’exécutable Windows à 1 920 × 1 080, le parcours rapide a vérifié la présence des secteurs sur 444 échantillons, sans manque. La gestion sur le fil principal a pris au plus 2,503 ms dans 95 % des images du vol. Un résultat devenu inutile a été écarté. Les deux sorties lointaines ont retrouvé 53 blocs, 372 lots et 789 792 octets de matrices, puis les deux retours 728 blocs, 1 705 lots et 4 165 536 octets pour 86 782 instances. En marchant, ce travail a pris au plus 0,018 ms dans 95 % des images sur chacun des quatre tronçons du [contrôle](essais.md). Ces temps ne comprennent pas le rendu graphique.

## Quand une autre zone sera prête

Raccorder deux zones voisines, donner à chaque objet de bord un seul propriétaire, puis mesurer l’aller et le retour. Étendre alors le même principe au relief, aux bâtiments et aux collisions mobiles autour du joueur. Conserver un index local par zone et ne charger que le plateau visité et la transition utile. Vérifier la libération de l’ancien index. La mesure d’Horunka ne démontre pas à elle seule le comportement d’un plateau entier.
