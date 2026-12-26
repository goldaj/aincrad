# Fabrication de la planche 001

[Carte et justification des choix](../README.md) · [Grille locale](../zones.js)

Le fond peint [relief.png](relief.png) est la sortie originale de l’outil intégré **Imagegen**. Le [gabarit SVG](trame.svg), dessiné pour cette planche puis rendu en PNG carré de 1 024 pixels, a guidé la composition. Les polygones du gabarit servent de couleurs de travail. Le terrain n’intègre aucun extrait d’image de l’animé, de carte de lecteur ou de jeu. Le dessin final conserve les nuages et la couronne irrégulière du fond, avec le nord en haut.

## Refaire le rendu cartographique

La consultation du [plan](../index.html) ne nécessite aucune installation. Pour une nouvelle édition, copier ce répertoire de fabrication dans un dossier de travail vide hors du dépôt. Les commandes suivantes s’exécutent dans cette copie, avec Node.js 24 et npm. L’atelier y crée des fichiers de calcul, dont une matrice RGBA d’environ 377 Mo. Les noms de travail sont réutilisés d’un rendu au suivant.

```sh
npm ci
npm run dessiner
```

- `cite2.cjs` dessine les quartiers dans un repère métrique de travail. Il exclut des relevés les centres masqués par les grandes voies et les principaux équipements. Il produit `city2.raw` et `cite.csv`.
- `fin.cjs` lit le relief, classe les couleurs, place les arbres à partir d’une graine fixe et dessine le sol par tuiles. Il répartit les houppiers qui débordent sur les tuiles adjacentes. `finitions.cjs` ajoute les chemins, les passages, les bourgs et la tour. La ville possède sa propre couche.
- `pyramide.cjs` assemble les réductions. `v1/cache` contient les intermédiaires de cette étape. Les images livrables sont dans `v1` et `v1/tuiles`.
- `export.cjs` produit les fichiers de `v1/donnees` et vérifie notamment l’aire du secteur urbain. Les coordonnées proches, les chevauchements de toitures et les couronnes d’arbres sécantes restent possibles.
- Les quatre fichiers de consultation `index.html`, `atlas.css`, `atlas.js` et `zones.js` sont indépendants du rendu. Les copier à côté des nouvelles images et mettre à jour les repères si les positions changent. La grille de confiance est une appréciation humaine du dessin.

Le référentiel est celui de la [notice](../README.md). La version conservée du fond permet de travailler sans relancer la génération. Une nouvelle génération libre à partir de la consigne donnerait une autre géographie. La sortie du fond fait 1 254 × 1 254 pixels malgré la taille visée dans la consigne. Les motifs de surface, les arbres et les constructions sont redessinés par le moteur cartographique. La couronne, les nuages et une part du modelé à grande échelle conservent la finesse du fond.

## Consigne exacte du fond peint

```text
Use case: stylized-concept. A single beautiful extremely high detail painted aerial fantasy atlas, a landscape background plate for Aincrad's bottom floor, original illustration. Square 2880 x 2880, highest available resolution. This step paints only the natural terrain, sky and outer rim. City, hamlets and tower will be placed on top separately. No buildings or settlements anywhere, no text, no marks.
Image 1 is my rough geometric layout guide only. Preserve its exact framing and geography. Replace EVERY flat fill, geometric outline and angular placeholder with intricately and naturally hand-painted terrain. Strict vertical orthographic top down view STRAIGHT DOWN, a perfect CIRCLE exactly centred inside square, diameter 91% of canvas, slim equal margin on all four sides. No horizon, no tilt. The land is one vast 10 km circular floor of a fantasy floating castle in the sky, with a thin finely constructed ancient dark silvery steel and stone rounded outer rim with some buttresses, lots of open space between them. OUTSIDE the circle only is azure empty sky over a lower layer of fantastically beautiful fluffy white sunlit piled cumulus and soft blue shadows, no sea. Keep entire disk unobscured. Absolutely no clouds on the land.
Style: rich scenic background painting for a gorgeous 2012 Japanese fantasy anime, fine crisp jewel-like detail, lush, luminous, joyful, atmospheric distance yet clear small scale, soft painterly edges in a deep range of blues, glowing yellow-greens and emerald and teal. Warm afternoon sun from upper LEFT, pale yellow rim light, long cool patches of blue-violet and pine shadows. No harsh ink outlines. No parchment, no UI, no 3D render. Micro detail everywhere, thousands of individually suggested tree crowns, tiny outcrops and meadow patterns at kilometer scale. Make it feel like a real place and subtly magical.
Interpret the colors on the drawing. Far north at top, rolling rocky limestone hills with forest on their flanks frame a narrow V shaped green valley and dark woods at twelve o'clock. No snow. Brown on guide is a winding broken limestone escarpment crossing the land east to west with several narrow green traversable passes, ruined fragments of mossy stone walls very small next to the pass at the east. Deep green in west is a magnificent vast dense ancient leafy forest with occasional clearings, twisting brook and emerald shadow. At right ALL the blue shapes inside are glistening natural freshwater turquoise lakes with deep cerulean centers and pale green shallows, tiny reflective flecks, scattered islets, scalloped forested shores, a little waterfall between two of them. The central open green area is broad sunlit undulating grassland with copses, ridges and scattered boulders. Pale lines are tiny winding unpaved trails, very thin and natural, broken in the trees. Maintain the small isolated lake near the lower LEFT rim at 7:25 below the open western wildflower meadow. Leave the whole bottom / south THIRD sunlit open rolling green meadows with tiny scattered sparse trees, no mountains there, no water there except that one little lake on the left. Do NOT draw the city. Ensure the circle is perfectly round, centered and fully in view. No icons, no writing, no compass, no people, no animals, no characters, no frame.
```
