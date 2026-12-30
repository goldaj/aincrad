# Atelier des cartes et volumes

[Atlas du premier plateau](../cartes/001-v2/README.md) · [Commandes de l’atelier](../../outils/README.md) · [Contrôle du transfert](../../recherche/AC-001-001/rapport.md)

Dans le [lecteur à télécharger](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/001-v2/Aincrad-01.zip), ouvrez **Plans** puis **Relief du plateau en 3D**, **Horunka en 3D** ou **Tour éclatée**. Le ZIP contient un seul fichier HTML à extraire. Ces trois études, leurs sources et les téléchargements fonctionnent hors ligne. **Retour carte** retrouve la fiche et le cadrage de départ. Sur un niveau intérieur, le bouton d’éclaté ouvre ce niveau.

## Deuxième plateau

L’[atlas 002-v1](../cartes/002-v1/README.md) comprend le [relief](002/terrain.html) et l’[éclaté de la tour aux deux cornes](002/tour.html). Le [lecteur autonome](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/002-v1/Aincrad-02.zip) les embarque tous les deux. Les 20 niveaux de cette tour sont distincts de ceux du 1ᵉʳ. La grille de 993 × 993 nœuds conserve le pas de 10 m sur un diamètre de 9 920 m. Voir les [emprises, accès et limites](../cartes/002-v1/donnees/README.md).

| [Relief du deuxième plateau](002/terrain.jpg) | [Éclaté du labyrinthe](002/tour.jpg) |
| --- | --- |
| [![Prairies, falaises, ravin et jardin vus du sud](002/terrain.jpg)](002/terrain.jpg) | [![Les vingt niveaux et le trajet de l’arène aux portes](002/tour.jpg)](002/tour.jpg) |

La vue de gauche amplifie les hauteurs dix fois. Le bouton **1:1** restitue la pente de travail. À droite, sélectionnez un niveau pour en lire la cote et enregistrer le plan en SVG. Les liens **Plan dans l’atlas** ramènent à la carte détaillée dans la copie locale.

Les exemples d’Horunka et les vues qui suivent concernent le premier plateau.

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

## D’une zone à la suivante

Dès le 004, [Horunka donne le minimum de finition](../../AGENTS.md#qualité-des-plateaux-du-004-au-100). Avant de multiplier les secteurs, réaliser une traversée ordinaire et une découverte singulière du thème de l’étage. Les [comparer en mouvement](../plateau/revue.md#visiter-un-plateau-avant-sa-remise), compléter les endroits vides et conserver les retouches propres à chaque lieu lors des régénérations.

[**Feuille de route du 002**](feuille-de-route-002.md) · [**Feuille de route du premier plateau et point de reprise**](feuille-de-route-001.md) · [Stratégies comparées et protocole d’essai](apres-horunka.md) · [Fiche de secteur](feuille-de-route-001.md#fiche-de-reprise)

La démarche suivante vaut pour chaque quartier du premier plateau et pour les autres étages après contrôle de leurs propres données. La [promenade 0.3.5](../plateau/README.md) relie les extérieurs du premier plateau à partir du témoin d’Horunka. Les [états par secteur](../plateau/revue.md) distinguent la silhouette, les accès éprouvés et les lieux détaillés. L’outil d’extraction du plateau 001 dépend encore de son édition. Avant d’ouvrir un autre étage, vérifier sa fiche, la disponibilité du registre, la transformation et le relief. Ne pas dupliquer les hauteurs, la flore ou le rayon du premier plateau.

| Étape | Point de départ | Vérification pour passer à la suite |
|---|---|---|
| 1. Choisir le lieu | [Journal et priorités](../../AGENTS.md), fiche de l’étage, registre des repères et contradictions | Distinguer une source, une contribution de lecteur et un choix de décor. Conserver les divergences au dossier. Retenir un seul tracé dans le jeu. |
| 2. Délimiter et raccorder | [Relevé de Horunka](001/horunka.json) au format `aincrad.zone/1` et [commandes d’extraction](../../outils/README.md) | Conserver édition, identifiant, centre et pas. Tester au moins deux repères non alignés avec l’origine et une coupe sur la limite voisine. Mettre les arbres et objets de bord dans une seule zone propriétaire. |
| 3. Éprouver le volume | [Profil de quartier](../cartes/001-v2/fabrication/quartiers/horunka.json), `aincrad.quartier/1`, [guide des volumes](../../.agents/skills/aincrad-volumes/SKILL.md) | Retrouver chaque emprise une seule fois. Contrôler terrain, talus, éclaircie, portes et largeurs avant de détailler. Conserver le repère inverse vers le plan. |
| 4. Construire | [Blender pour Horunka](../horunka/fabrication.md), [fabrication des extérieurs](../plateau/fabrication.md), [lecteur Godot](../../jeu/paysage.gd) et [guide de rendu](../../.agents/skills/aincrad-rendu/SKILL.md) | Choisir les modules réutilisables, puis définir les silhouettes propres au lieu. Conserver les semences de variation. Tester les contacts, l’échelle de texture, le passage à hauteur d’œil et le changement de distance. |
| 5. Comparer | [Contrat de géométrie](../../outils/horunka/contrat.json), [poses](../../outils/horunka/vues.json), [outillage partagé](../../PROJECT_TOOLKIT.md#scènes-3d) | Photographier une entrée, un détail à portée de main, un raccord, un contre-jour et une vue d’ensemble. Mesurer à part le déplacement au réglage par défaut et au maximum. Contrôler les deux yeux puis le casque lorsqu’il est disponible. |
| 6. Rejouer | [Témoin](../horunka/essais.md), [essais du plateau](../plateau/essais.md) et [couverture des voies](../plateau/fabrication.md#vérifier-les-accès-sans-oublier-les-raccords) | Archiver la révision, le ZIP, son empreinte, les résultats et les limites observées. Mettre les lieux en relation dans le journal, même si les deux scènes sont encore séparées. |

**Exemple de raccord.** Une position locale Godot `(x, y, z)` d’Horunka donne `(−2834 + x, 218 + z, y)` dans le repère du plan en mètres. Soustraire le centre du quartier voisin aux deux premières coordonnées puis replacer l’altitude sur l’axe vertical du moteur. Comparer la hauteur des deux sols sur la même diagonale de triangulation et le sens des pentes en traversant la limite. Vérifier les angles en degrés horaires du relevé et en radians horaires du profil. Les hauteurs des cadrages du banc sont mesurées depuis le sol sous chaque point.

**Où placer le travail.** Les scènes, propositions, matériaux et recettes spécifiques à ce monde restent dans Aincrad. Mutualiser ici les composants qui servent à plusieurs régions. Le code transposable à un autre projet rejoint Agent Toolkit avec un cas neutre. Conserver les profils de chaque consommateur sur place. Aucun découpage en cent scènes vides n’est nécessaire.

**Charge de la zone.** Le [premier essai par secteurs](../horunka/secteurs.md) porte sur les plantations et leurs niveaux de détail. Préparer un index par zone de l’étage actif. Tester d’abord la traversée dans les deux sens et la restitution de la zone quittée. Conserver des ressources communes pour les modèles partagés. À chaque extension, mesurer aussi les surfaces, la physique et les bâtiments qui restent chargés à Horunka. Ne pas dupliquer ces coûts à l’échelle de l’étage.
