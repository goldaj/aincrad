# Atelier des cartes et volumes

[Atlas du premier plateau](../cartes/001-v2/README.md) · [Commandes de l’atelier](../../outils/README.md) · [Contrôle du transfert](../../recherche/AC-001-001/rapport.md)

Dans le [lecteur à télécharger](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/001-v2/Aincrad-01.zip), ouvrez **Plans** puis **Relief du plateau en 3D**, **Horunka en 3D** ou **Tour éclatée**. Le ZIP contient un seul fichier HTML à extraire. Ces trois études, leurs sources et les téléchargements fonctionnent hors ligne. **Retour carte** retrouve la fiche et le cadrage de départ. Sur un niveau intérieur, le bouton d’éclaté ouvre ce niveau.

## Relief du plateau

[**Ouvrir la vue locale**](001/terrain.html) · [Aperçu](001/terrain.jpg)

[![Terrain du premier plateau, coupe sud-nord et points de repère](001/terrain.jpg)](001/terrain.html)

Ouvrir **Relief** dans la carte, puis **Explorer le relief en 3D**. Choisir un repère ou cliquer sur le sol. La coupe suit la surface. Elle permet notamment de voir le ressaut de Dalhari entre la plaine et Tolbana. Les positions et altitudes sont celles du projet. Les points turquoise, violets et ambrés renvoient respectivement aux œuvres, aux apports de fans et aux créations du projet.

La vue amplifie les hauteurs dix fois au départ. Le bouton **1:1** restitue les proportions du plan. **Terrain entier** exporte en mètres la surface texturée du disque, toujours à l’échelle. Le CSV suit la coupe de A vers B au pas maximal de 5 m. La texture montre des bâtiments, des arbres et des ponts. Le modèle de terrain contient uniquement le sol. Pour examiner les toitures en volume, ouvrir Horunka.

## Horunka en 3D

[**Ouvrir la maquette dans la copie locale**](001/horunka.html) · [Télécharger le GLB](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/atelier/001/horunka.glb) · [Relevé de départ](001/horunka.json) · [Profil du quartier](../cartes/001-v2/fabrication/quartiers/horunka.json)

[![Les dix bâtiments entre la forêt, la porte du nord, le verger, les champs et les pâturages](001/horunka.jpg)](001/horunka.html)

Cliquez sur un toit ou sur le plan de droite pour cadrer une façade. Essayez le restaurant aux auvents rayés, puis la boutique d’armes. Les flèches passent d’un bâtiment à l’autre. Faites glisser la scène pour tourner, maintenez **Maj** pour déplacer le point de vue et utilisez la molette ou deux doigts pour zoomer. **Dessus** remet le nord en haut. **Tout voir** montre la découpe complète de 250 × 250 m.

Le bouton **Sources et mesures** sépare le motif littéraire de son dessin. Le récit *Le Premier Jour* sert au décompte des dix bâtiments. L’emplacement précis, les volumes, les ouvertures et les matières sont des choix du projet. Les 79 arbres de la maquette correspondent aux couronnes repérées individuellement dans le carré. La forêt d’arrière-plan relève d’une couche distincte.

La visionneuse utilise WebGL 2. Le plan, les fiches et le fichier GLB restent accessibles sans accélération 3D. Le fichier est en mètres, X vers l’est, Y vers le haut et Z vers le sud. Son origine horizontale se trouve à (−2 834, 218) sur la carte. La valeur de Y garde l’altitude du plateau. Les hauteurs des toits affichées sur les fiches sont mesurées depuis le sol du bâtiment.

C’est une maquette extérieure pour juger des proportions et de la circulation. Les façades ne s’ouvrent pas. Les huit axes passent le [contrôle en plan](../cartes/001-v2/fabrication/README.md#quartier-partagé-entre-le-dessin-et-la-maquette). Les intérieurs, la marche d’un joueur, les collisions physiques, l’ambiance sonore, le rendu définitif et le confort au casque restent à travailler.

## Tour du labyrinthe

[**Ouvrir la vue éclatée dans la copie locale**](001/tour.html) · [Aperçu en pleine taille](001/tour.jpg) · [Plans de départ](../cartes/001-v2/donnees/interieurs.json)

[![L’étage inférieur extrait de la pile, son plan orienté au nord et les deux extrémités du parcours](001/tour.jpg)](001/tour.html)

Dans une copie du dépôt, ouvrir `001/tour.html` dans un navigateur. Le fichier fonctionne hors ligne. Sélectionner un numéro à gauche, utiliser les flèches haut et bas, ou cliquer sur un disque. Faire glisser la tour pour orienter la vue. Le bouton **Assemblé** restitue les proportions du volume. Les plans restent orientés au nord.

- Les vingt niveaux appartiennent à la tour du **premier plateau**. La tour fait environ 300 m de diamètre et 100 m de haut. Les mesures d’appui et les passages utilisés sont accessibles dans **Sources et choix**. Le [registre des cotes](../cartes/cotes.md#étage-001) indique leur niveau de vérification.
- Le projet réserve 4,6 m pour chacun des dix-neuf niveaux inférieurs, dalles comprises, puis 12,6 m pour le dernier. Les dix-neuf liaisons sont alignées en plan. Au sommet, le passage par l’estrade et le départ du colimaçon sont distincts.
- Les cartes d’entrée et de sortie sous le plan permettent de cadrer un seuil. Le bouton **Trajet** permet de retirer le fil du parcours. Le téléchargement SVG conserve le niveau entier, sa légende, son échelle et les références retenues, quel que soit le zoom. Les coordonnées du plan restent en mètres dans les données sources.

La géométrie des passages, escaliers et salles constitue une proposition de travail. Cette planche ne mesure ni l’épaisseur structurelle des voûtes, ni la hauteur de passage sous les marches, ni la praticabilité en VR.
