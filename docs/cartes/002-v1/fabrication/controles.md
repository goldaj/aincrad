# Étage 2 · Contrôles de la carte

Question posée avant le premier dessin du 28 décembre 2026. Le changement de plateau laisse-t-il les mêmes positions dans le lecteur local, le fichier autonome et l’export de quartier de l’atelier ?

## Critères retenus avant la mesure

- Prendre comme témoin le colimaçon du niveau 20 de la [carte 001-v2](../../001-v2/donnees/interieurs.json), révision `5a7583b`. Il finit en (−83, −4 353) m. La projection horizontale du seuil doit coïncider exactement. Cette décision entre plans ne donne aucune autorité documentaire aux coordonnées de la tour.
- Relire les cotes mentionnées dans les fiches et les confronter à la géométrie dessinée. Mesurer les distances annoncées à vol d’oiseau et les distinguer des chemins. Un renvoi manquant ou une inversion est un échec.
- Comparer des carrés de part et d’autre du centre et au bord de la dalle. Aucune différence admise sur les identifiants, les centres, les cotes au centimètre, les objets, les hauteurs aux nœuds ou les données absentes. Le relief de référence est la grille métrique de cette édition.
- Vérifier les chaînes de passage, les seuils de la tour, les croisements des voies avec les bâtiments et les troncs, la désactivation des origines et l’absence de requête réseau à l’ouverture. Aucun chemin déclaré continu ne doit avoir de saut. Distinguer une marche, un ouvrage et le sol qu’il recouvre.
- Après génération, comparer la copie extraite du ZIP et le fichier autonome octet par octet. Tester les fonctions principales dans Chromium sans fenêtre, fenêtres large et étroite. Inspecter le disque et des vues de quartier.

Le contrôle porte sur le dessin et sur les fichiers. Il ne valide ni une hypothèse littéraire, ni l’esthétique, ni une physique de déplacement future.

## Résultats du 28 décembre 2026

Les deux lecteurs donnent les mêmes coordonnées que l’atelier sur tous les cadres essayés. Le point d’entrée conserve l’aplomb de la fin de la première tour. Les trois contrôles indépendants les plus utiles sont la relecture des mesures sur les tracés, la confrontation de deux implémentations de l’extraction et le second tirage sans cache.

| Objet du contrôle | Résultat et portée |
| --- | --- |
| Seuil | X = −83 m, Y = −4 353 m dans les deux éditions. À mi-hauteur de la falaise d’accès, la porte est à +32 m dans le nouveau repère. Aucune épaisseur de dalle n’est déduite des deux Z. |
| Appuis | 129 fiches, 38 passages, 35 cotes, 2 contributions, 26 notices et 17 planches accessibles. Les 101 entrées du panneau des sources sont la somme de quatre catégories. Les identifiants réservés aux documents écartés ne sont pas réattribués. |
| Continuité | Les 22 itinéraires relient les 51 tronçons utilisés. Tolérance de 3 cm sur les extrémités SVG en plan et de 4 cm dans l’espace sur les profils exportés. Les deux valeurs de l’échelle se trouvent à la même distance et à 41 m de hauteur l’une de l’autre. Le pont, les marches, la grotte et la galerie ont des contrôles propres. |
| Passage du courant | Deux bouches au contact du terrain. Dans le profil de référence, à partir de 8 m des deux bouches, il reste au moins 3 m entre le tracé du passage et le sol extérieur. Cette cote inclut la hauteur libre de la galerie. |
| Voies | Échantillonnage tous les 32 cm au maximum sur les axes aplatis, soit 188 006 sondes. Aucun empiètement détecté par [voies.cjs](voies.cjs) sur les 43 pistes et 22 rues. La liste comprend 769 emprises et le semis séparé de 584 128 arbres. Le test figure les troncs par un rayon de 35 cm. Il excepte les accès et ouvrages traversés volontairement, tels les portails, la tour, le tablier et les escaliers. Les couronnes peuvent surplomber le sentier. |
| Altitude | Le gris 16 bits, le R16 et la lecture JavaScript ont les mêmes valeurs. Sur 986 049 nœuds, 772 857 altitudes vont de −7,62 à +74,03 m. Les 213 192 autres nœuds restent absents. |
| Quartiers | Pour chacune des deux éditions de lecture, [navigation.cjs](navigation.cjs) fournit à [comparer.py](comparer.py) les 34 mêmes carrés. 1 125 occurrences d’emprises et 32 375 hauteurs ou absences comparées avec l’outil Python. **Aucun écart.** Les cadres se recouvrent, une emprise peut apparaître plusieurs fois. |
| Intérieurs | Les 25 plans s’ouvrent. Les 20 niveaux superposables de la tour atteignent 100 m. La ligne des paliers au dernier seuil mesure 6 981,8 m en projection cumulée. 1 133 salles et 1 981 branches dans la distribution dessinée. Aucun décalage d’adresse aux paliers consécutifs. |
| Fichiers | 232 images intégrées au lecteur autonome. 67 477 389 octets de HTML. L’unique entrée du ZIP de 50 489 982 octets est identique au HTML comparé octet par octet. Après extraction dans un autre dossier, l’ouverture hors connexion conserve le zoom, le dépliage de la fiche et la recherche en japonais. |

### Vérification du changement de diamètre

Le premier essai reprenait 10 km. Le [choix publié pendant le dessin](../../superficies.md#les-100-étages) impose 9 920 m. Pour contrôler le recadrage, on a comparé chaque nœud conservé (i, j) à (i + 4, j + 4) de la première grille au même pas de 10 m. **Toutes les hauteurs communes sont inchangées au centimètre.** Les 769 emprises, les pistes, les rues et les profils restent identiques. La tranche suit le nouveau bord. La liste fine passe de 117 à 118 tuiles. Le semis perd au total 16 419 centres après recalcul de la lisière. L’ancien essai ne sert pas de référence sur l’œuvre.

### Reproduction

Un second dessin du disque de 9 920 m a été lancé dans un répertoire vide avec le même code, la peinture de départ, le ciel et les mêmes dépendances. Les caches de terrain et les destinations étaient distincts. Les empreintes SHA-256 coïncident pour **227 fichiers sur 227**. Cela couvre les 100 tuiles de fond, 118 tuiles fines, trois tirages, trois représentations du relief, les emprises, les tracés et le semis. Ce test reprend la peinture existante. Il ne régénère pas les illustrations par modèle.

La reconstruction des repères, lectures, plans intérieurs, du catalogue et des deux vues de l’atelier après intégration du corpus en `f631f0d` a produit les six mêmes fichiers. Les 20 essais de l’atelier commun ont réussi. La [première carte](../../001-v2/README.md) conserve ses deux anciens points d’entrée de fabrication et passe son propre vérificateur après le transfert des pinceaux et des feuilles.

- HTML autonome · SHA-256 `cac3de3ddcab01f57006775a82e6c8208ac08e60fc7654de75553647cc236b5a`
- ZIP · SHA-256 `2df95872812f5c997163286f43d65cee86ae454fdeafad81306267a7fa1b9f06`

### Lecture et limites

Windows, Node.js 24.22.3, Python 3.11.1, Sharp 0.35.6, @napi-rs/canvas 1.2.1, playwright-core 1.66.1, Chromium 161.0.8219.4 sans fenêtre. Les [commandes de fabrication](README.md) utilisent les versions du verrou npm. La navigation s’effectue réseau coupé, avec contrôle des erreurs et des adresses demandées. Les liens externes documentaires, volontairement ouverts par le lecteur, sortent de cet essai.

Les essais utilisent des cadres de 1 512 × 946, 393 × 852 et 844 × 390 pixels CSS. Ils couvrent les filtres, la recherche, la règle, les plans, les itinéraires, le curseur du profil, les exportations et les retours à la fiche. Les vingt plans SVG de la tour ont été téléchargés et analysés dans chaque lecteur. Le CSV de coupe sur 250 m à Marome atteint bien la dernière abscisse. Le GLB téléchargé depuis la carte détaillée coïncide avec l’export direct de la grille. Les deux vues indépendantes de l’atelier renvoient à la bonne édition. La capture du relief emploie la vue initiale amplifiée dix fois.

Un essai tactile simulé sur la copie extraite du ZIP, à deux pixels physiques par pixel CSS, a agrandi le disque de ×1 à ×3,4 avec deux doigts, puis ouvert et refermé la fiche par la poignée. La recherche de **ウルバス** a centré Urbus à ×22. Un téléphone physique, les autres moteurs de navigateur, les collisions en marche, la tenue du relief en jeu et le confort en casque restent en dehors de ce contrôle de carte.


### Raccord 001 ↔ 002 : préparation du futur essai d'orientation

Contre-lecture documentaire des exports au 28 décembre 2026 ; aucun passage physique ni caméra testés. Dans [les intérieurs du 001](../../001-v2/donnees/interieurs.json), les deux derniers points de `interiors["tour-20"].spine` sont (−83, −4 340, 89,2) et (−83, −4 353, 89,2) : tangente finale **nord**. Dans [les itinéraires du 002](../donnees/itineraires.json), les deux premiers points de `troncons.lacets.points` sont (−83, −4 353, 32) et (−78,05, −4 353, 29,525) : premier déplacement **est**, en descente. Le [choix de construction](../donnees/README.md#de-la-falaise-à-urbus) indique une arrivée tournée vers le **sud** et un premier virage à gauche. Les deux positions XY au seuil coïncident ; les Z sont locaux à chaque plateau. Les trois orientations sont des conventions géométriques distinctes, pas une incohérence d'origine littéraire.

**Recette future, non exécutée :** lors de la mise en œuvre du raccord 3D, fixer explicitement les poses de sortie et d'arrivée dans leurs repères locaux (orientation de passage, orientation du joueur et tangente du parcours). Déterminer si la vue relative est préservée ou si l'arrivée impose l'orientation de conception ; ne pas recopier automatiquement le vecteur terminal de la tour. Contrôler à l'aller, au retour et après reprise de sauvegarde : plateau, emplacement et orientation restaurés, première direction praticable lisible, absence de retournement inattendu. Sur PC d'abord, puis confort VR séparément sur matériel approprié. Tant que la traversée 001 ↔ 002 n'existe pas, aucun résultat de marche interplateau n'est revendiqué.
