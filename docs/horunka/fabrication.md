# Horunka · Du plan aux objets éditables

La source de départ est la [carte du premier plateau](../cartes/001-v2/README.md), commit `1b794fa`. Le [profil de quartier](../cartes/001-v2/fabrication/quartiers/horunka.json) fournit les cotes. La [maquette](../atelier/001/horunka.json) sert de contrôle. L'implantation retenue à l'échelle 1:1 est une décision de conception. Les limites de la connaissance documentaire restent celles du registre.

Pour reconstruire les placements Blender, vérifier les ressources, produire des mesures comparables ou préparer le ZIP, configurer la [version 3D d’Agent Toolkit](../../PROJECT_TOOLKIT.md#scènes-3d). Le jeu et les contrôles de l’exécutable sont autonomes.

## Coordonnées et références

Une unité Blender ou Godot vaut un mètre. Dans Godot, X pointe vers l’est, Y vers le haut et Z vers le sud. Ajouter −2 834 à X et 218 à Z pour retrouver l’abscisse et l’ordonnée du plan. Y est l’altitude du plateau. Les façades prennent appui à 2,10 m. Dans Blender les mêmes points sont (X, −Z, Y) et la rotation autour de la verticale est l'opposé de l’angle horaire du plan.

Pour retrouver le contexte de chaque repère, voir le [registre des lieux](../cartes/001-v2/donnees/reperes.csv) et les relevés cités dans le [cadre de contrôle](../atelier/001/horunka.json). Pour Horunka, les entrées L003, L019, L034, L045, L047 et L048 documentent les motifs retenus et F004 conserve un apport de lecteur. L’ordre de lecture est fixé dans [AGENTS.md](../../AGENTS.md). Une référence de style de l’animé ne déplace aucun lieu. La prairie de l'épisode 1 vers 03 min 19 s inspire la palette, la brume claire et les reliefs suspendus. Voir le [nuancier](../visuel/nuancier.md).

| Élément | Donnée reprise | Choix techniques et d’ambiance |
|---|---|---|
| Village | Dix emprises de toiture, angles, hauteurs et nature des lieux | Élévations déjà interprétées dans le profil. Ossatures, vitrages, blasons, pots et mobilier originaux |
| Fourche, sorties et verger | Cinq chemins, trois raccords du cadre, prolongement des quatre itinéraires et 25 pommiers | Bords du pavage, accès courts, ombres de contact, espèces et répartition des fruits |
| Place et sortie nord | Cercle de 2,8 m de rayon, deux appuis espacés de 9 m | Bassin, becs, gradins de pierre et guérites sont des aménagements proposés |
| Abords | Hauteurs de l'atlas, 79 arbres du cadre, points forestiers, quatre champs et deux enclos | Éclaircie déterministe à grande distance, rochers, fourrés, rangs et dimensions des brins |

## Reproduire les sources

Exécuter depuis la racine avec Python 3.11 et NumPy puis Blender 4.5 LTS. Les scripts sont destinés à un processus neuf en arrière-plan. La régénération remplace les sorties listées ci-dessous. Sauvegarder à part un fichier Blender édité à la main.

```powershell
python -B outils/horunka/preparer.py
blender -b -t 2 -noaudio --factory-startup --python-exit-code 1 --python outils/horunka/blender.py
```

1. [preparer.py](../../outils/horunka/preparer.py) vérifie les dix empreintes contre l’étude publiée. Il réutilise le lecteur de plateau et les courbes des [voies](../../outils/atelier/voies.py). Les largeurs sont multipliées par 1,16 comme sur le plan. Le pas est de 10 m. Une zone carrée de 3 840 m de côté couvre le lointain. Le rayon de marche du pilote 0.2.0 était de 300 m. La [jonction au plateau](../plateau/terrain.md#raccord-dhorunka) garde les hauteurs locales jusqu’à 343 m, puis les fond dans le nouveau relief jusqu’à 456 m. Les plantations du village sont filtrées après tirage pour dégager le couvert régional. Le centre conserve les seuils de l’atlas. Le relief de la promenade ajoute des talus et des ondulations à l’extérieur du centre, avec des raccords atténués autour des enclos. Ces cotes de projet restent dans le jeu.
2. [blender.py](../../outils/horunka/blender.py) assemble [maisons](../../outils/horunka/maisons.py), [pignons, baies et treillage](../../outils/horunka/ornements.py), [terrasse et forge](../../outils/horunka/echoppes.py), [mobilier et enclos](../../outils/horunka/place.py), [végétaux](../../outils/horunka/vegetation.py). [Horunka.blend](../../sources/horunka/Horunka.blend) contient les planches de prévisualisation empaquetées et les matériaux d'édition. Utiliser l'aperçu des matériaux pour les lire. La collection Pépinière réunit les prototypes centrés à l’origine. La masquer pour inspecter les bâtiments. Le semis du paysage est effectué dans le moteur.
3. L’export répartit les objets entre [bâti](../../jeu/art/hameau.glb), [accessoires](../../jeu/art/accessoires.glb), [modèles et abords](../../jeu/art/modeles.glb), [herbier](../../jeu/art/herbier.glb) et [horizons](../../jeu/art/horizons.glb). Les cinq fichiers conservent leurs objets dans le même repère. Le [paramétrage des scènes importées](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html) garde la génération des tangentes pour le relief. Les faces sont regroupées en deux familles opaques ou découpées. `Tissu` conserve les coordonnées répétées, `Surface` l’indice de matériau et la prise au vent, ou le code de vitrine pour le verre, `Patine` la teinte linéaire. Les matériaux définitifs sont appliqués par le jeu. [obstacles.json](../../jeu/monde/obstacles.json) décrit les boîtes orientées et cylindres en coordonnées du jeu.

Depuis la 0.3.0, l’[enregistrement des scènes Blender](../plateau/fabrication.md#enregistrement-des-scènes-blender) est commun au village et au plateau. Le contrôle des chemins couvre aussi la scène d’Horunka.

### Fichiers numériques de jeu

Le répertoire [monde](../../jeu/monde/) est généré. Les octets de `relief.bin` représentent 385 × 385 altitudes flottantes 32 bits petit-boutistes, ligne du nord vers le sud. `sol.bin` est une grille RGBA8 de 2 048 × 2 048 valeurs compressée avec zlib sur les 768 m centraux. Les canaux codent les chemins, les pavés, les ombres de contact et les cultures. `horunka-001.bin` réunit les [secteurs de végétation et leurs collisions](secteurs.md) pour le plateau actif. La [table des espèces](../../jeu/rendu/herbier.gd) et les numéros utilisés par [le générateur](../../outils/horunka/couvert.py) vont de pair. `passage.bin` conserve le milieu et les ornières d’une voie sur les 384 m centraux, deux canaux RG8 compressés avec zlib sur la même résolution.

## Guides étudiés pour ce lot

- [Maison médiévale modulaire](https://gamesartist.co.uk/whispy-medieval-house/) et [maison avec écurie](https://gamesartist.co.uk/house-with-stables/) pour les modules, les pans de toit et les transitions au sol. [Village stylisé](https://80.lv/articles/001agt-stylized-viking-village-modeling-workflow-materials-lighting) pour les accessoires et les signes distinctifs.
- [Maillages Blender](https://github.com/blender/blender/blob/main/doc/python_api/examples/bpy.types.Mesh.0.py), [couleurs de sommets](https://www.katsbits.com/codex/blending-multiple-textures/), [glTF dans Blender](https://docs.blender.org/manual/sl/4.5/addons/import_export/scene_gltf2.html) et [passage à Godot](https://docs.godotengine.org/en/4.8/tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.html) pour les boucles de faces, la patine, le transport des UV et les unités.
- [Végétation d'animation dans Blender](https://trungduyng.substack.com/p/tutorial-blender-anime-foliage-pipeline) et [paysage fantastique](https://80.lv/articles/breakdown-how-to-create-a-peaceful-fantasy-nature-environment) pour les touffes en volume et la variété de silhouette. Les plans de feuilles restent ancrés dans l’espace pour la stéréo.
- [Terrain stylisé](https://godotshaders.com/shader/wandering-clipmap-stylized-terrain/), [géométrie indexée](https://docs.godotengine.org/en/4.8/tutorials/3d/procedural_geometry/arraymesh.html), [instanciation](https://docs.godotengine.org/en/4.8/tutorials/performance/using_multimesh.html) et [niveaux de détail](https://docs.godotengine.org/en/4.8/tutorials/3d/visibility_ranges.html) pour le masque en coordonnées du monde, les indices et la répartition des lots.

## Planches originales

Les huit PNG sont des créations assistées par le générateur d'images intégré, en 1 254 × 1 254 (1 536 × 1 024 pour le ciel), utilisées directement comme matière. Aucune capture de l'animé ni ressource d'un jeu commercial ne figure dans ces planches. Les requêtes de fabrication sont conservées ci-dessous. Les images versionnées font foi pour reproduire le rendu.

### [architecture.png](../../jeu/art/architecture.png)

```text
Use case: game asset. Asset type: one square high quality architectural albedo texture atlas for a real 3D Japanese animation style fantasy village in luminous spring daylight.
Create one 2048 x 2048 perfectly square image of FOUR SQUARE TEXTURES in a strict 2x2 grid. Each material fills exactly one quadrant of the canvas, side to side with sharp invisible joins at the exact half width and half height. Each panel viewed directly perpendicular orthographically. No captions or lines between them. No framing. Each panel internally tileable all the way to its own edges. Same art direction in all four: premium Japanese anime background painting, sharp cut edges with brushy irregular painterly color notes, slightly weathered surfaces. Beautiful, densely drawn, natural, small material detail. Clear local texture, balanced contrast, warm saturated but believable. Neutral uniform ambient daylight across each quadrant, no lighting gradients or cast shadow from trees. No transparent pixels. No objects, people, ornaments, symbols, text.
TOP LEFT quarter: A sheet of tightly overlapping small burnt orange terra-cotta clay roof tiles, 10 staggered horizontal rows of classic rounded scalloped bottom flat shingles, each row 12 tiles across, slightly different peach, coral and warm sienna reds, fine dark contact shadows under each row and broken apricot rim highlights. No moss.
TOP RIGHT quarter: Honey chestnut natural oak wood cut longitudinal, horizontal flowing painterly wood grain with a few small fine dark knots and long tapering lines, timber, NO plank seams or slats, one broad expanse of wood.
BOTTOM LEFT quarter: old thick pale ivory warm cream limestone limewash plaster, gently undulating subtle peach stains, tiny subdued brush daubs and faint short hair cracks over 2x2 metres, even, light, intentionally subtle, no exposed underlying material.
BOTTOM RIGHT quarter: beautiful pale honey limestone masonry, tight warm charcoal-beige recessed mortar with irregular hand cut limestone blocks in 8 staggered rows, softly chipped corners and attractive patches of ivory, beige, and understated grey, a few pale flecks, no plants or moss, suitable for building base and walls.
Strict tiling material swatches only. No perspective. No bevel or separator between the four panels.
```

### [prairie.png](../../jeu/art/prairie.png)

```text
Use case: game asset. Asset type: a single perfectly square albedo texture atlas for a premium Japanese anime-style 3D fantasy countryside.
Draw a crisp, seamless 2x2 square grid of FOUR flat game-ready ground material swatches with four equal square quadrants touching at exactly the center. Every texture viewed from straight overhead orthographic, uniform ambient illumination. Borderless. No text. Each fills its own entire square exactly. Within each panel, pattern repeats on opposite edges. No rendered object, no perspective, no shadows from anything outside the texture. Painterly detailed Japanese animation background brushwork, broken gouache strokes and bold graphic planes. Real variation in hue, harmonious and luminous springtime, lively and fresh but no harsh contrast.
TOP LEFT quarter: dense and soft apple-green short grass meadow over a square 3m wide, subtle dappling of fresh yellow-green highlights and sage cooler shadow green mounds. Free brushstrokes, many small scattered blade clusters, no flowers, no bare soil.
TOP RIGHT quarter: finely packed warm ochre sandy dirt path surface across the entire square, thousands of nuanced buff and apricot brushstrokes, a few flush small grey and cream pebbles, fine dust and patches of lighter smooth clay. No grass. No side borders or road outline.
BOTTOM LEFT quarter: ornate old cream-grey flagstone village paving, fits 4 by 4 metres, 10 to 13 small irregular softly worn angular cobble flagstones across width, slightly chipped edges, tight moss in a few of the joints, warm highlights, cool blue greys, subtle flecks. Flat interlocking paving, never a wall.
BOTTOM RIGHT quarter: a broad vertical sheet of deeply furrowed tree bark, flowing vertically, irregular ridged charcoal browns and soft olive lichen flecks, Japanese fantasy background painting tree trunk detail, no branches.
All four samples edge to edge, no vignette or gradient. Absolutely no icon, separator, label, border, symbol, person or writing.
```

### [feuillage.png](../../jeu/art/feuillage.png)

```text
Use case: game asset. Asset type: a single square high-resolution transparent foliage cutout atlas for a fantasy village painted in the style of a beautiful hand-painted Japanese television animation background. Real transparent background outside ALL foliage, no grid, shadows or outlines. Flat color and crisp brush strokes with readable detailed individual leaves in groups. Four completely separate organic sprites on a 2 by 2 square grid, each inside its own quadrant, equal margins and centered with transparent empty padding all around. All the plants must fit fully within their quadrant, no overlap or cropping.
TOP LEFT: one irregular dense fluffy flattened broadleaf tree foliage cluster. Wide horizontal mass of sunny lime-green and medium fresh green oak leaves and scattered stray leaves, tops glowing yellow and underside deep jade, light gaps between leaves, no trunk, no recognizable branch.
TOP RIGHT: one irregular cluster of smaller groups of deep emerald hand-painted apple tree leaves. A slightly arching, diagonally oriented leafy spray with teal shadows and lively spring green and lemon tips on top. Tiny windows of transparency and wispy individual leaves around the silhouette. No apples, no trunk.
BOTTOM LEFT: a single curved cluster of tall tapered meadow grass blades, fine and medium shapes splaying from the bottom center into a wavy soft spray with a few pale golden wild grass stalks scattered, mossy green base, luminous yellow-green tips. Thin but legible cutout blades.
BOTTOM RIGHT: a clump of Japanese anime meadow wildflowers, small individual white and yellow daisies and a few small blue bell flowers and thin leaves on slender arched green stems growing upward from bottom center. Soft cel-painted shadows. No ground or pot.
Both top clusters wider and deeper than an individual branch, organic silhouettes with varied small brush-stroke leaf tips. The four isolated elements must fit comfortably in their own squares. Transparent PNG. Do not include lines, objects, environment, text, frame or watermark.
```

### [nuages.png](../../jeu/art/nuages.png)

```text
Use case: original game environment art. Asset type: transparent 2 by 2 texture atlas for a shader in a gorgeous hand painted high quality Japanese fantasy animation environment. Landscape image, wide 3:2, transparent background. FOUR COMPLETELY ISOLATED clouds floating by themselves, each in its equal quadrant with fully transparent margin all around. No sky color anywhere outside the clouds, no gradients in the empty areas. Clean grid alignment but no lines, sharp cinematic cutouts on real alpha transparency. Directional summer daylight, luminous pure white sunlit billows, dramatic cool light blue shaded undersides and subtly darker blue-violet and cyan reflected light along the bases. Hand drawn and painted by a background painter, details of giant rolling cumulus cloud with many overlapping cauliflower facets, varied crisp and soft brush edges. Wind-torn highlights on top left edges. Strong image shape design. No hyperrealistic or 3D shading, no outlines. The four clouds are separate and do not touch.
TOP LEFT: one spectacular very tall Cumulus congestus tower that billows up and left from a wider almost flat base, isolated with delicate wisps at the edges, other clouds tucked into the main mass.
TOP RIGHT: one medium wide asymmetric group of clouds blown to the right, with a large sculpted billow on the right, thinner pennant on the left, broken sunside edges.
BOTTOM LEFT: one low spreading elongated bank formed from a succession of small and medium distant clouds with fissures of transparent space at the edges.
BOTTOM RIGHT: distinct streaky horizontal windblown thin cirrus group with a few bright smaller cotton clouds.
No sun, no horizon, no mountains, no land, rain, reflections, text, watermarks or frames. Four independent fully visible textures. Actual transparent background.
```

### [botanique.png](../../jeu/art/botanique.png)

```text
Use case: original game environment art. Asset type: square 2 by 2 texture atlas for detailed plant cutout clusters, transparent background, four different isolated botanical assets for a sunlit Japanese animation fantasy village. Painterly, bright spring garden gouache, confident angular detail, warm creamy light yellow-green illuminated edges on top left, deep cool blue green shadows, tiny golden notes and sparkles of reflected light, beautiful color design, no black ink outlines. Fine natural silhouettes and negative spaces between leaves. Orthographic front views with NO ground, NO soil, NO cast shadows, nothing behind. Leave 4% transparent padding around each specimen, each fits entire quarter, NO overlapping, perfectly aligned equal quadrants. No grid lines or text.
TOP LEFT QUADRANT: a draping mass of climbing ivy on an invisible wall, a dense cushion of crisp star shaped leafy lobes at the top, several loose curling tendrils dangling to different lengths downward, with varied little heart-shaped chartreuse, emerald and deep jade ivy leaves. Make the mass wide at the TOP of the quadrant.
TOP RIGHT QUADRANT: one hanging ornamental vine with lush emerald leaves at the top and elegant long clusters of fragrant lilac blue and pink wisteria blossoms cascading down and tapering off in sprays, intricate texture with many individual tiny purple hanging flowers lit by sunshine.
BOTTOM LEFT QUADRANT: one natural meadow clump growing upward from the same base with 6 tall slender purple and violet lupine flower spikes and long palmately divided leaves, sawtooth grass blades, scattered little buttery yellow flowers at their feet.
BOTTOM RIGHT QUADRANT: one lush woodland fern with many beautiful, distinctly articulated long, arching serrated fronds spreading out from a tight center, lime green at tips, deep forest green in midtones and cool dark teal in the shadows, a few curled young fiddleheads.
No flowers in the IVY or FERN quadrants. Plants only, no container. Truly transparent background all across the image outside the plants.
```

### [vitrines.png](../../jeu/art/vitrines.png)

```text
An original game asset. A square high resolution 2 by 2 texture atlas for interior parallax mapping of four different shop windows of a gorgeous, sunlit hand painted Japanese fantasy anime countryside, early medieval European influences. Perfect square 2 by 2 grid. Four equal squares meeting exactly at center, zero borders between. PAINT ONLY THE INTERIORS as seen straight ahead, no window, no glass, no reflections, no shop facade or frame. Four separate frontal, head-on, flat orthographic elevations of the warm back wall of each tiny room, walls fill full square. No perspective distortion, no ceiling, no floor. Fine confident brushwork and crisp edges with strong graphic silhouettes. Dozens of delicate SMALL props against dark rich umber timber interiors with muted navy cool shadows, interesting warm ochre pools of light, spots of amber light, sunlit dust, painted background with deeply saturated colors. Purpose is to look in from outside so make all four relatively dark with clear highlighted objects. No words, letters, logos, labels, modern elements, people, animals, humanoids or creatures anywhere.
TOP LEFT QUARTER: cozy restaurant kitchen. Three staggered rows of beautifully painted dark timber shelves stacked with loaves of golden bread, little earthenware pots, red apples, ceramic mugs, and a row of copper saucepans hanging on a rack above, small amber light at center-left.
TOP RIGHT QUARTER: blacksmith's vaulted stone and wood workshop, wall with two crossed long bright silver swords over a circular wooden shield, a wooden stand full of long sword hilts, masonry arch with small glowing embers of an orange forge at bottom right. No text.
BOTTOM LEFT QUARTER: medieval herbalist's dark apothecary back cabinet full of carefully arranged small glowing potions in turquoise and sapphire glass bottles in many different round shapes, scrolls, bunches of dried flowers and sage leaves hanging from a beam above.
BOTTOM RIGHT QUARTER: warm inn bedroom. Olive-green striped bedcover, soft cream linen pillows, oak headboard, wooden shelf above with leatherbound books, tiny framed landscape painting, a bright lit orange oil lamp on a bedside table, forest-green folded curtains on the right, dark exposed timber wall. Empty room.
No border. No foreground window. All four room textures are side by side, fitted so each is the exact same size. No captions. No text.
```

### [ramures.png](../../jeu/art/ramures.png)

```text
Original premium game foliage texture. Produce an ultra-fine high fidelity transparent cutout atlas of FOUR individual SMALL living green boughs from sunny deciduous trees for a AAA open world RPG. 1:1 square format; four separate squares in a precise borderless 2x2 grid. All four branch clusters are different and each is isolated with clear completely transparent padding all around. Each twig occupies exactly one quarter of the entire image. No labels. Clear gaps of transparency between independent individual leaves, a slender woody stem visible at the base at lower center of each quarter. Many small leaves on delicate twigs, biologically accurate. No background, no trunk, no ground, no tree, no bark plate, no shadows outside the leaves, no white or black backdrop. Sharp leaf edges, clean texture cutout including negative spaces between leaves. High fidelity photographic botanical realism with rich subtle color like an exquisitely painted Japanese animation background, no thick lines or black outlines. Broad range of leaf angles, including a few curled under. Detailed fine leaf veins and serrated edges. Ambient daylight, soft translucent lime in highlights, deep forest greens in shade. Diffuse albedo texture for a real time shader. Each full spray is roughly 1.1 meter across, organic asymmetrical spreading silhouettes.
TOP LEFT QUARTER: thick horizontal cluster of 110-160 small subtly lobed leaves of a mature oak, leafy fan on spreading twigs, lush vibrant warm yellow green sunlight on the tips and deeper greens within. No acorns.
TOP RIGHT QUARTER: wider, airier, irregular spreading sideways angular bough with 70-90 scattered translucent green small, pointed beech leaves. A few tendrils extend far beyond the densest part, natural gaps. Darker olive to deep jade leaves with pale spring green edges at the ends. Long twig tips.
BOTTOM LEFT QUARTER: arcing cluster of 60-80 individual pointed oval apple tree leaves on thin brown twigs fanning up, some bronze, some olive and medium to deep green, NO fruits, branching out high toward the top right. Broad breeze-blown silhouette.
BOTTOM RIGHT QUARTER: a single spreading delicate and elegant branch of a rural spring fruit tree with a dense scattering of tiny five-petal ivory blossoms among an abundance of small fresh green translucent, faceted leaves. Natural negative spaces. Flowers are TINY white specks with a hint of apricot in centers. No fruit.
Use ACTUAL ALPHA TRANSPARENCY. No cutoff or crossing from one quadrant to another, no overlap, no grid lines, no typography, no margins beyond narrow clear padding between the four cutouts. No shadows outside the shapes.
```

### [campagne.png](../../jeu/art/campagne.png)

```text
Original premium game vegetation texture. Create a 1:1 square texture atlas of FOUR isolated, very high fidelity cutouts of grasses and crops for an AAA open world RPG on a real ALPHA TRANSPARENT background. FOUR COMPLETELY SEPARATE square images on a borderless 2x2 grid. Each of the four plant cutouts is contained in its equal square quadrant and has some clear transparent padding on ALL FOUR sides. Absolutely no visible grid or separation lines, no background. Ultra detailed photographic botanical realism with vibrant, natural color. Isolated matting clean for a 3D shader, no shadows outside the plant silhouette, crisp edges. Front orthographic views, parallel flat ground levels, plant bases are nearly straight and horizontal, each bottom just above the bottom of its quadrant. No soil, no visible floor, no horizon, floating isolated foilage only. Fine negative spaces between leaves. Leaves growing out of their own base, standing plants uncut in their entirety. Balanced diffuse daylight from above, paler luminous tips and darker cool greens near the roots. Foliage and plants only.
TOP LEFT QUADRANT: low thick airy clump of lush European summer meadow grass, long slender curved and twisted blade shapes of different lengths, varied green and golden tips with wispy flowering tops, some of the long narrow blades bending down. Soft organic asymmetrical silhouette, warm olive, deep leafy dark shadows, hint of yellow, very natural.
TOP RIGHT QUADRANT: one delicate grouping of small woodland summer flowers on thin long stems, a few vivid red poppies, some small blue cornflowers and a few tiny white daisies, intertwined with delicate grasses, richly green foliage at their base, air between flowers. Each flower is small, about 5% the width of the full group.
BOTTOM LEFT QUADRANT: a naturally growing dense rectangular stand of about 55 slender stalks of mature ripe golden summer wheat. This patch is a single meter wide. Individual stalks are separate and emerge evenly from a nearly horizontal base of a field across the full width of this quadrant; not a bundle tied in the middle, no soil. The straw stands in soft wind, some seed heads bow slightly. Hundreds of tiny sunlit amber grains, long fine whiskers. Tall upright pale golden wheat ears at different heights, stalks and twisted leaves visible lower down, some small negative spaces between stalks. Warm pale cream tips and golden honey stems. Dense to the base.
BOTTOM RIGHT QUADRANT: one individual ripe wheat stalk upper half, isolated and very detailed. The silhouette contains a single large full golden ear with detailed scales and fine upward awns in the upper HALF standing vertical, sturdy slender stalk extends straight down to the bottom, two fine graceful arching straw leaves on both sides. Symmetric centered subject.
Truly ALPHA TRANSPARENT outside and between all four clusters. Every plant fits within its quadrant, no cross-over. No people, no containers, soil, lettering, logos, borders or shadows.
```

## Matériaux et végétaux partagés

Les [14 jeux de textures](../../sources/horunka/surfaces.json) et les [six groupes de modèles](../../sources/horunka/nature.json) sont des ressources tierces de [Poly Haven sous CC0](https://polyhaven.com/license). Récupération par [l’API du fournisseur](https://polyhaven.com/our-api) avec vérification des empreintes, puis enregistrement des SHA-256 locaux. Les originaux conservés dans le dépôt suffisent à la fabrication hors ligne. Les auteurs ci-dessous ont produit les ressources, sans lien avec les choix de placement ni la géographie de l’œuvre.

- [Rough Wood](https://polyhaven.com/a/rough_wood) par Rob Tuytel
- [Bark Brown 02](https://polyhaven.com/a/bark_brown_02) par Rob Tuytel
- [White Plaster 02](https://polyhaven.com/a/white_plaster_02) par Rob Tuytel
- [Rustic Stone Wall 02](https://polyhaven.com/a/rustic_stone_wall_02) par Amal Kumar
- [Clay Roof Tiles 03](https://polyhaven.com/a/clay_roof_tiles_03) par Amal Kumar
- [Roof Slates 02](https://polyhaven.com/a/roof_slates_02) par Rob Tuytel
- [Thatch Roof Angled](https://polyhaven.com/a/thatch_roof_angled) par Rob Tuytel, Dimitrios Savva
- [Rock Face 03](https://polyhaven.com/a/rock_face_03) par Dario Barresi, Rico Cilliers
- [Mossy Rock](https://polyhaven.com/a/mossy_rock) par Rob Tuytel
- [Cobblestone Floor 05](https://polyhaven.com/a/cobblestone_floor_05) par Rob Tuytel
- [Cobblestone Floor 13](https://polyhaven.com/a/cobblestone_floor_13) par Rob Tuytel
- [Gravel Ground 01](https://polyhaven.com/a/gravel_ground_01) par Rob Tuytel
- [Leafy Grass](https://polyhaven.com/a/leafy_grass) par Charlotte Baglioni
- [Forest Leaves 02](https://polyhaven.com/a/forest_leaves_02) par Rob Tuytel
- [Rock Moss Set 02](https://polyhaven.com/a/rock_moss_set_02) par Kless Gyzen
- [Fern 02](https://polyhaven.com/a/fern_02) par Rob Tuytel, Rico Cilliers
- [Periwinkle Plant](https://polyhaven.com/a/periwinkle_plant) par Amal Kumar
- [Nettle Plant](https://polyhaven.com/a/nettle_plant) par Rob Tuytel, Rico Cilliers
- [Flower Gazania](https://polyhaven.com/a/flower_gazania) par James Ray Cock, Jenelle van Heerden
- [Shrub Sorrel 01](https://polyhaven.com/a/shrub_sorrel_01) par Rico Cilliers

Les [matériaux](../../jeu/rendu/matieres.gd) utilisent des tableaux de textures partagés pour la couleur, les normales OpenGL, l’occlusion avec rugosité et la hauteur. La taille des répétitions et le rendu colorimétrique sont des choix d’ambiance. Pour les modèles extérieurs, la scène glTF conserve les maillages et les cartes d’origine. La rotation de base est reprise, le placement de catalogue est remplacé par le placement local. Des versions réduites sont produites à l’import par Godot. Le [banc de comparaison](comparaison.md) décrit le contrôle des ressources et les prises de vue.

### Dupliquer des pièces travaillées dans le décor

Le générateur [instances.py](../../outils/horunka/instances.py) est utilisé par [les couvertures](../../outils/horunka/toits.py) et [le comptoir](../../outils/horunka/comptoir.py) dans la même exécution de Blender. Pour réemployer une pièce, garder un maillage `Modele_Nom` à l’origine et créer une `Serie` par prototype et par lieu. Les pièces d’une série apparaissent au même seuil de distance. Garder les séries proches de l’objet qui les porte. Le fichier Blender contient les pièces éditables et le support de pose. Les milliers de copies sont placées au chargement du jeu, sans recopier la géométrie dans le GLB.

Chaque placement comprend trois axes mis à l’échelle et une position en repère local, une teinte linéaire et quatre variables de matériau. `Serie.poser` applique la rotation du bâtiment et le passage au repère du terrain. `pieces.bin` contient des lignes de 20 flottants de 32 bits au format [MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html). `pieces.json` donne le prototype, la famille, le lieu, le début en octets et le nombre de copies. [atelier.gd](../../jeu/rendu/atelier.gd) relit les deux fichiers et [enduit.gdshader](../../jeu/rendu/enduit.gdshader) interprète le décalage d’UV pour les tuiles ou la palette et le motif pour les émaux. Ne pas modifier le binaire isolément. L’atelier et le jeu sont synchronisés par la construction normale.

Examiner les vues `tuiles`, `ardoises` et `chaume` en vol, puis `etal`, `emaux`, `balance`, `galerie`, `serrure` et `lanternon`. Le binaire de placement et les surfaces importées forment un ensemble. Un changement de nom de prototype doit se répercuter dans la génération et les contrôles du jeu.

Après l’import Godot, `python -B outils/horunka/ressources.py` ouvre également les cinq exports. Dans la 0.2.0, les cinq GLB contiennent 168 maillages et 1 355 726 triangles de base. Le tampon d’instances rassemble 66 688 pièces placées. Les [9 255 blocs de végétation](secteurs.md) sont indexés séparément. Il contrôle leurs en-têtes, les noms de maillages, les attributs géométriques, les deux canaux de coordonnées, les renvois aux prototypes et la longueur exacte du tampon. Le total de triangles des maillages sources compte chaque modèle une seule fois. Le nombre de primitives à l’écran relève du banc de mesure. Le contrôle automatique des dix accès utilise la capsule de déplacement à plusieurs distances de chaque porte, puis vérifie la fermeture. Le restaurant conserve en plus une montée réelle par le moteur physique.
