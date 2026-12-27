# Aincrad · Premier plateau · Deuxième édition

[Atelier de la tour et des volumes](../../atelier/README.md) · [Relevés et tuiles de travail](../../../outils/README.md)

**[Télécharger la carte interactive · ZIP](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/001-v2/Aincrad-01.zip)** · [Carte haute définition](index.html) · [Plan de 10 450 px](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/001-v2/aincrad-001-v2.webp) · [32 vues du décor](vues/README.md)

Sur GitHub, téléchargez l’archive, extrayez **`Aincrad-01.html`** puis ouvrez-le dans un navigateur. Il fonctionne hors connexion. Si vous avez déjà le dépôt, ouvrez plutôt **`index.html`** depuis ce dossier. La mosaïque locale donne davantage de détail au niveau des toits, des plantations et du pavage.

[![Le lecteur au démarrage. La Cité en bas du disque et les trois voies du nord.](lecteur.jpg)](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/001-v2/Aincrad-01.zip)

## Parcourir le plateau

- **Carte**. Cliquez sur un nom pour cadrer le lieu. Cliquez entre deux repères pour interroger la zone sans changer le zoom. Sur téléphone, agrandissez la fiche en tirant sa poignée vers le haut. La recherche reconnaît aussi les noms japonais.
- **Itinéraires**. Ouvrez un des 16 parcours. Le profil suit le chemin sur la surface, sous la falaise et sur le pont de Tolbana. Chaque voie est exportable en JSON.
- **Relief**. La grille de 10 m et les courbes de niveau montrent les dénivelés proposés. La mesure à la règle est une longueur à plat. **Explorer le relief en 3D** permet de vérifier une coupe et d’exporter le terrain nu en mètres.
- **Confiance**. Deux vues évaluent les appuis du placement et du détail. Elles décrivent la documentation du dessin au voisinage d’un repère.
- **Plans**. Les 16 planches explicatives s’agrandissent et s’enregistrent en SVG. Ouvrez directement les coupes d’Horunka, de Medai, de la Cité et des vingt niveaux de la tour. On peut masquer le trajet et regarder les ramifications.
- Dans **Plans**, accédez aussi à [Horunka en 3D et à la tour éclatée](../../atelier/README.md). Les fiches du village ouvrent directement les bâtiments associés. Dans la tour, chaque niveau donne accès à sa position dans la pile. **Retour carte** conserve le cadrage de départ. La maquette GLB et les vingt SVG s’exportent hors connexion.
- **Sources**. Les 122 repères donnent accès aux passages et motifs retenus. Les 32 peintures du bouton **Décors** interprètent ces lieux selon les couleurs et les lumières de la série de 2012.

| Raccourci | Action |
|---|---|
| `/` · `0` | Chercher un lieu · revenir à la vue du disque |
| `+` · `−` · flèches | Zoomer et se déplacer |
| `R` · `F` · `L` | Afficher les noms · ouvrir en pleine largeur · étudier le couchant |
| `M` · retour arrière | Poser une règle à plusieurs segments · retirer le dernier point |
| `B` | Examiner les emprises et exporter un carré de 100, 250 ou 500 m |
| `P` · `S` · `C` | Plans · sources · confiance |
| `Échap` | Quitter le mode actif ou revenir en arrière |

Depuis le disque, `B` prend pour exemple le restaurant d’Horunka. En gros plan, la loupe garde le secteur que vous examinez. Cliquez sur une toiture pour relever sa largeur, sa profondeur, sa rotation et l’altitude du terrain. Les dimensions du dessin sont extrapolées.

| [Horunka et les emprises à l’échelle](emprises.jpg) | [Traversée souterraine d’Horunka](grotte.jpg) |
|---|---|
| ![Contour des bâtiments du village autour du restaurant](emprises.jpg) | ![Passage au travers de la falaise et salle éclairée par le fond](grotte.jpg) |

## Les décisions du plan

**SAO 1 fixe la géographie de départ.** La Cité touche la pointe sud. Son emprise de **15,71 km²** reprend le cinquième du plateau lu en traduction de SAO 1. La position est vérifiée dans le texte japonais. La proportion reste à vérifier dans ce passage. Le lecteur montre une seule ville, avec une seule enceinte. Les autres sources complètent les lacunes compatibles. Les contradictions de support et de traduction sont consignées séparément dans les [dossiers de recherche](../../../etages/001.md).

| Repère | Ce que sa forme indique |
|---|---|
| Rond turquoise | Motif des romans, récits ou images officiels. Le signe † indique un complément identifié. |
| Losange violet | Motif emprunté à une [carte de lecteurs](../lecteurs.md#étage-001). La fiche indique l’auteur et ce qui a été adopté. |
| Triangle ambré | Création du projet, par exemple l’aqueduc interrompu ou le cadran des herbes. |

Un motif officiel peut avoir une **adresse entièrement proposée**. Les coordonnées de tous les repères sont des décisions du projet. Les formes et les couleurs n’attribuent jamais à une œuvre le plan précis d’une rue. Retirez « Fans » pour masquer les motifs de lecteurs indépendants du fond. Retirez « Extrapolé » pour ne garder qu’un schéma des relations et des repères actifs.

| Parcours depuis les portes | Passage | Longueur sur ce dessin |
|---|---|---:|
| Nord-ouest · Horunka | Grotte, dont 488 m sous la roche | 9,90 km |
| Nord · Rata | Marais et canyon | 5,02 km |
| Nord-est · Medai | Ruines, dont 421 m sous le relief | 8,48 km |

Les trois longueurs s’arrêtent au même point de Tolbana. Compter encore 1,18 km à plat jusqu’à la porte de la tour. Les longueurs et la courbure des voies sont celles du projet. Le classement du trajet central comme le plus court vient du récit traduit.

[![La salle finale dans le fût de la tour du premier plateau](tour.jpg)](tour.jpg)

## Fichiers et références

[![Premier plateau au-dessus de la mer de nuages](apercu.jpg)](https://github.com/goldaj/aincrad/raw/refs/heads/main/docs/cartes/001-v2/aincrad-001-v2.webp)

[Mesures et données de travail](donnees/README.md) · [122 repères](donnees/reperes.csv) · [147 observations archivées](donnees/lectures.csv) · [Plans intérieurs](donnees/interieurs.json) · [Itinéraires](donnees/itineraires.json) · [Reconstruire et contrôler la carte](fabrication/README.md)

[Textes et trois voies](../001.md) · [Dossier de la Cité](../../sources/cite-depart.md) · [Analyse de l’épisode 1](../../visuel/01.md) · [Consignes de dessin](fabrication/illustrations.md) · [Archives de la V1](../001-v1/README.md)

Cette édition reprend le repère métrique et le fond de peinture du plateau de la V1. Elle exploite l’état documentaire [8414f43](https://github.com/goldaj/aincrad/commit/8414f43a9806bad2c418fed8fbc448d43e5f83cb) et le [contrôle ultérieur des signaux du premier épisode](../../visuel/01.md#sept-repères-puis-six--contrôle-pour-la-carte-v2). Une carte produite par le projet ne sert jamais de preuve sur l’œuvre.
