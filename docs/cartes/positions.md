# Plans orientés et positions relatives

[Retour aux cartes](README.md) · [Dimensions du texte](echelles.md) · [Positions en CSV](../../donnees/reperes_plans.csv) · [Ordre des sources](../methode.md)

Les numéros renvoient à des repères choisis sur les dessins japonais. Ce sont des **coordonnées de lecture du dessin**, sans valeur foncière. Les plans sont des schémas de synthèse réalisés pour l’atlas. Ils se lisent avec le texte du light novel, prioritaire pour les mesures, les directions et les seuils.

| Plateau | Repères | Ce qui oriente le plan | Source examinée |
|---|---:|---|---|
| [4 · Les défilés](004.md) | 9 | Entrée vers le nord, Yofel au nord-est de la tour du sud | [Progressive 9](https://booklive.jp/product/index/title_id/382778/vol_no/009), carte du 4ᵉ, BJP9 |
| [7 · Deux routes](007.md) | 9 | Chef-lieu à l’est, tour à l’ouest et rivage du lac salé au sud | [Progressive 8](https://booklive.jp/product/index/title_id/382778/vol_no/008), carte du 7ᵉ, BJP8 |
| [8 · Un lac en anneau](008.md) | 10 | Deux traversées nord et sud, tour en haut et Friben en bas. Le sens nord en haut suit la convention de lecture de la série. | [Progressive 10](https://booklive.jp/product/index/title_id/382778/vol_no/010), carte du 8ᵉ, BJP10 |

Les trois planches de la rubrique 各階層データ sont créditées à Tatsuya Kurusu, 来栖達也. Les liens conduisent aux volumes. Le bouton ブラウザ試し読み permet de retrouver les planches dans les aperçus consultés. Leur disponibilité peut changer. Le dessin de l’éditeur reste dans son édition.

## Lire les positions

Le centre du cercle sert d’origine. Un diamètre vaut 100 unités de lecture. L’est et le nord sont positifs. Le bord ouest est donc à −50 sur l’axe est et le bord sud à −50 sur l’axe nord. Chaque case du quadrillage mesure dix unités. Le CSV donne les deux coordonnées arrondies à l’unité en retenant le centre du symbole ou, pour une tour en élévation, son pied apparent.

Pour refaire la lecture, encadrer le cercle extérieur en ignorant les bâtiments qui dépassent, estimer son centre et le diamètre du disque dessiné, puis diviser le décalage d’un repère par le diamètre et multiplier par cent. Retourner le signe vertical si l’on mesure vers le bas de la page. Deux lecteurs peuvent différer de plusieurs unités, surtout pour les ponts masqués et les grands dessins d’édifices. La précision des nombres ne décrit pas celle du terrain.

**L’échelle en mètres reste inconnue.** Les villes et les arbres sont dessinés en élévation et les chemins simplifiés. Le plus grand symbole peut être celui d’un bâtiment plus petit dans le récit. Ne pas aligner automatiquement les trois centres, les escaliers ou les orientations sur une coupe commune. Voir [D98](../divergences.md#d98).

## 4ᵉ étage

[![Disposition des canaux et des neuf repères du quatrième](vues/004.svg)](004.md)

L’eau bleue retrace les liaisons principales. Le passage sombre en tirets dans le sud traverse le relief en souterrain. Les hachures situent les masses rocheuses et les pointillés verts un bois. La **double ouverture à l’arrivée**, décrite par le roman, est conservée malgré le raccord unique apparent sur la planche. Le faible trait au sud de l’îlot marque l’incertitude de la jonction. Le trait vers la ville indique un accès et ne donne pas sa navigabilité. [D100](../divergences.md#d100).

## 7ᵉ étage

[![Disposition des voies de montagne, de la plage et de la forêt du septième](vues/007.svg)](007.md)

Les traits ocre suivent les tronçons visibles. Leurs coudes sont simplifiés. À l’ouest, le lien jusqu’au pied de la tour est volontairement laissé ouvert. La couleur bleue situe l’eau et les trouées humides de la forêt de Harin. La pente, la largeur et le caractère immergé des passages restent à contrôler. Les hachures et le semis vert situent les principaux reliefs et bois, sans en fixer la limite.

## 8ᵉ étage

[![Les deux ponts, la double couronne et les dix repères du huitième](vues/008.svg)](008.md)

Le contour du domaine est régularisé pour lire l’anneau d’eau. Les deux franchissements se détachent au nord et au sud. La ligne ocre n’est pas prolongée à travers le château. Le repère 8 désigne le sanctuaire de la clé, la localisation de l’entrée de sa grotte reste à vérifier. Le contrôle détaillé porte sur [la silhouette de Friben et le pré](../sources/progressive-9-10.md).

## Ce que ces vues laissent vide

Un fond clair marque un secteur sans représentation détaillée. Il ne prouve ni l’existence d’une prairie ni celle d’un sol plat praticable. Les relations ont priorité sur les polygones. Les cartes de lecteurs et les versions de jeux se comparent à ces vues dans des entrées séparées. Toute extrapolation ultérieure devra rester identifiable comme telle.
