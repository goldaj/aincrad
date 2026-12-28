# Refaire les extérieurs du premier plateau

[Promenade](README.md) · [Implantations et coupes](terrain.md) · [Bâti](bati.md) · [Flore](flore.md) · [Fabrication d’Horunka](../horunka/fabrication.md)

Pour la grotte, les ruines et le niveau témoin de la tour, voir les [plans, les sources Blender et les commandes de la 0.5.0](passages.md#fabrication-et-lumière).

## Choisir le point de départ

Pour visiter le plateau depuis les sources, importer `jeu/project.godot` avec Godot 4.8 standard, puis lancer la scène principale. Les maillages, placements, sols, polices, textures et sons sont inclus. Un export Windows demande les modèles d’export de même version. La visite utilise le répertoire utilisateur d’Horunka. Les [contrôles](essais.md) écrivent dans un répertoire séparé.

Pour refaire le décor, travailler sur une copie de la révision choisie. Les six scènes `Ouvrages.blend`, `Dalhari.blend`, `Tables.blend`, `Parcs.blend`, `Balcons.blend` et `Rocailles.blend` se trouvent sous [sources/plateau](../../sources/plateau) à côté des bibliothèques du bâti et de la flore. Garder les dossiers frères `jeu` et `sources` pour les textures relatives de prévisualisation. Conserver toute retouche éditée à la main dans sa propre source avant de régénérer un lot.

La fabrication emploie Python 3.11.1, NumPy 2.4.6 et Pillow 12.3.0, Blender 4.5.17 LTS avec son Python embarqué, et le module de contrôle de [la révision 3D d’Agent Toolkit](../../PROJECT_TOOLKIT.md#scènes-3d). Exemples PowerShell depuis la racine. Définir `$godot` et `$blender` avec les chemins des deux exécutables. Le dossier de vérification doit être neuf.

```powershell
$travail = Join-Path "D:\Codex\tmp" ("plateau-" + [guid]::NewGuid().ToString("N"))
python -B -X utf8 outils/horunka/ressources.py
python -B -X utf8 outils/plateau/controle.py --refaire $travail
```

Le [contrôle](../../outils/plateau/controle.py) copie seulement la recette, les entrées de l’atlas, les grilles et les modèles d’îlots d’origine dans cet espace. Il recompile les quinze fichiers de terrain, de voirie, de profils de ponts et d’implantations. Il compare le contenu décomprimé des grilles et le texte avec fins de ligne normalisées. Les essais suivants vérifient les limites du disque, la stabilité des appuis, les sommets communs, le fond des lacs allégés, les parcours publics et les deux séries de poses. Pour les six scènes, ils comparent les noms des nœuds attendus dans chaque GLB avec les registres du jeu. Agent Toolkit vérifie les triangles, les canaux et l’import. La commande sans `--refaire` vérifie directement les ressources de la copie.

## Changer une entrée dans une copie de travail

1. **Partir du plan retenu.** [Lectures et implantations V2](../cartes/001-v2/README.md), puis [zone et témoins d’Horunka](../horunka/secteurs.md). La V2 est une donnée de conception. Pour changer le relief du village ou sa population, consulter la fabrication d’Horunka et les exclusions du [premier bois](flore.md).
2. **Recalculer dans l’ordre.** La hauteur détermine les tabliers. Les chaussées réservent les emprises de marche dans les strates. Les chutes reprennent les cotes des bassins. Les accès urbains dépendent des poses du bâti et des voies sur sol sec.
3. **Réexporter les familles touchées.** Pour une retouche de forme à ancrage constant, préférer la réexportation Blender ci-dessous. Si les profils ou les centres changent, réviser le couple modèle proche et silhouette et ses appuis. [Architecture](bati.md) et [plantations](flore.md) ont leurs propres recettes. Construire les exclusions de bâti et de rocher avant le peuplement, puis conserver les réserves de tous les tabliers.
4. **Réimporter, contrôler et parcourir.** Essayer les deux sens, un détour, les rives et le rebord. Pour isoler une régression, conserver la première sortie et ses empreintes, rejouer dans un autre dossier à profil et cadrages constants. Un contrôle de géométrie ne donne aucune mesure du confort.

Les commandes ci-dessous remplacent les sorties correspondantes dans la copie de travail. S’arrêter à la première erreur.

```powershell
foreach ($nom in "terrain","ouvrages","chemins","dalhari","terrasses","parvis","parcs","usure","nuees","hauts","rocailles") {
    python -B -X utf8 "outils/plateau/$nom.py"
    if ($LASTEXITCODE) { throw "Échec de $nom" }
}
foreach ($lot in "ouvrages","dalhari","terrasses","parcs","balcons","rocailles") {
    & $blender -b -t 2 -noaudio --factory-startup --disable-autoexec --python-exit-code 1 `
        --python "outils/plateau/$($lot)_blender.py"
    if ($LASTEXITCODE) { throw "Échec de $lot" }
}
python -B -X utf8 outils/plateau/bati.py
python -B -X utf8 outils/plateau/flore.py
python -B -X utf8 outils/plateau/ombres_futaie.py
python -B -X utf8 outils/plateau/ombres_futaie.py --verifier
& $godot --headless --path jeu --audio-driver Dummy --xr-mode off --import
python -B -X utf8 outils/plateau/controle.py
```

Le générateur du bâti et celui de la flore conservent leurs scènes d’origine si on ne lance que les deux commandes Python. Pour modifier les modèles correspondants, suivre les procédures de leurs fiches, y compris les validations de géométrie et les tests Godot. Les scripts Blender des ponts, strates, terrasses, parcs, balcons et rocailles prennent après `--` une racine de **sortie** facultative. Ils lisent les profils de la copie courante.

### Réexporter une retouche Blender

[Le module commun](../../outils/plateau/ensembles_blender.py) enregistre sur la scène le registre `Aincrad_ensembles_1`. Il associe les noms, pivots, orientations de pose et groupes. Travailler en mode Édition sur le maillage nommé. Conserver l’origine, la rotation du pont, les deux couches UV `Tissu` et `Surface` et l’attribut de coin `Patine`. Les silhouettes, généralement masquées, comprennent les contacts simplifiés `Loin_`, `Pas_` et `Sol_`. Les ponts ont aussi leur profil physique paramétrique. Le script consulte la scène sur disque, rouvre les collections de contrôle, remet les objets à l’origine du lot en mémoire et réexporte sans réécrire la source. Une opération sur un maillage étranger au registre reste hors de l’export.

```powershell
$sortie = Join-Path $travail "relecture"
foreach ($source in "Ouvrages","Dalhari","Tables","Parcs","Balcons","Rocailles","LogisHorunka") {
    & $blender -b -t 2 -noaudio --factory-startup --disable-autoexec --python-exit-code 1 `
        --python outils/plateau/ensembles_blender.py -- "sources/plateau/$source.blend" $sortie
    if ($LASTEXITCODE) { throw "Échec de $source" }
}
```

Comparer les GLB de `$sortie/jeu/art` aux dossiers `ouvrages`, `dalhari`, `tables`, `parcs`, `balcons` et `rocailles` de `jeu/art` avant toute intégration. Une retouche du petit modèle peut modifier la collision. Après modification, vérifier aussi les cadrages de proximité et les parcours du voisin.

## Origine des sons

[ambiances.py](../../outils/plateau/ambiances.py) prépare huit sons originaux à partir de six prises d’effets créées pour le projet avec Sound. Les WAV montés, PCM 16 bits à 48 kHz, sont les fichiers de référence de la [distribution](../../jeu/audio). Les prises de travail et leurs états de génération restent dans l’atelier privé. Le montage est reproductible avec ces prises. Les fichiers finaux suffisent à la reconstruction du jeu public. Il n’y a ni musique, ni voix, ni extrait de la série.

| Prise | Montage | Usage |
|---|---|---|
| Eau en chute | Réduction des pointes par bande de fréquence, boucle mono, fondu de 1,24 s | Trois points de chute avec atténuation spatiale |
| Rive calme | Boucle mono, fondu de 1,98 s | Une source se déplace suivant la rive proche, y compris le long des pontons |
| Feuillage | Ambiance stéréo, fondu de 2,61 s | Variation progressive sous le couvert |
| Planches sous le pied | Trois attaques de 448 ms avec fondu de sortie | Alternance des pas sur les tabliers en bois |
| Mécanisme de bois | Boucle mono de 12,928375 s à vitesse normale, fondu de 0,571625 s | Trois moulins de Tolbana, vitesse et démarrage selon la direction des ailes |
| Cloche de bronze | Un coup de 7,445 s, dont la dernière seconde en fondu | Pignon du grand moulin. Un seul coup à l’heure ronde si le vent souffle |

Les pas sur terre, herbe et pierre, le vent et le bassin reprennent la [fabrication du village](../horunka/fabrication.md). La portée et le niveau des sons se règlent dans [ambiance.gd](../../jeu/ambiance.gd). Le contrôle de scène utilise un pilote audio muet. L’écoute des montages et le contrôle de leurs déclenchements sont deux vérifications séparées.

## Apports techniques consultés

Ce tableau indique ce qui a servi avant de fabriquer chaque famille. Les références techniques ne décident ni de l’implantation ni de l’apparence des lieux. Les [sources du plateau](../../etages/001.md), les [vues de l’épisode 1](../visuel/01.md) et les [arbitrages de volume](terrain.md) rendent compte de ces choix. Les autres ateliers consignent leurs propres lectures, notamment pour le bâti, la matière du sol, les espèces et l’interface de rendu.

| Famille | Lecture et adaptation |
|---|---|
| Relief, physique et secteurs | Tutoriel [ArrayMesh](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/arraymesh.html) pour les indices, référence [HeightMapShape3D](https://docs.godotengine.org/en/stable/classes/class_heightmapshape3d.html) pour l’origine, les deux triangles et la grille. [MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) pour le groupement spatial. [Chargement en arrière-plan](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) pour interroger l’état d’un lot avant d’en lire les maillages. |
| Eau | [Eau stylisée de Harry Alisavakis](https://halisavakis.com/my-take-on-shaders-stylized-water-shader/) pour le croisement des vagues, le mélange des tons et l’écume de rive. La grille de profondeur du jeu remplace ici la lecture du tampon de l’écran. |
| Ponts, filets et coques | [Arche dans Blender](https://cgian.com/blender-arch/) pour la répartition des coupes et la continuité d’une voûte. Les claveaux sont construits séparément autour du profil du tablier. Consultation limitée aux descriptions et, lorsqu’ils sont présents, aux repères de chapitre des guides [pont](https://www.youtube.com/watch?v=lZRLQDamEmM), [barque](https://www.youtube.com/watch?v=jkXo3fHL67Q) et [filet](https://www.youtube.com/watch?v=Y875WH3aEvg). Ils ont guidé le choix du nombre d’arches, la symétrie des profils de coque et le croisement des fils. Les courbes ont été dessinées pour chaque objet. |
| Carte et déplacements | [Dessin de contrôles 2D](https://docs.godotengine.org/en/stable/tutorials/2d/custom_drawing_in_2d.html) pour invalider le dessin lors d’un changement. [Coordonnées de la souris](https://docs.godotengine.org/en/stable/tutorials/inputs/mouse_and_input_coordinates.html) pour conserver la position sous le pointeur quand on zoome. |
| Relais des arbres des Balcons | Le chapitre sur les transitions de [Catlike Coding](https://catlikecoding.com/unity/tutorials/custom-srp/lod-and-reflections/) présente le partage de l’image entre deux modèles à l’aide d’une trame. Ici, chaque arbre garde un seul centre de calcul et répartit les fragments entre ses trois maillages. Les [plages de visibilité de Godot](https://docs.godotengine.org/en/4.8/tutorials/3d/visibility_ranges.html) couvrent en plus la distance entre ce centre et celui du lot. |
| Dalle et rebord | [SurfaceTool](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/surfacetool.html) pour les normales et le sens des faces. [Ciel dans Godot](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/sky_shader.html) pour le rôle de la direction du regard. Une surface distincte permet de voir le bord au passage de la caméra. |
| Dalhari et ruines | [Rochers de Polymason](https://polymason.com/guides/how-to-make-low-poly-rocks) et [coupes de pierres](https://www.creativeshrimp.com/blender-quick-tip-n5-bisect-stones.html) pour casser les plans, enfoncer la base et différencier les facettes. Les descriptions des vidéos sur la [grotte](https://www.youtube.com/watch?v=8Ntj45zG6v4) et la [variation des volumes](https://www.youtube.com/watch?v=ygjMX5mSi1Y) ont servi de pistes pour une pondération près des ouvertures et deux silhouettes par groupe. |
| Jardins et chutes | Étude des deux articles de Harry Alisavakis sur le [rideau d’eau](https://halisavakis.com/my-take-on-shaders-unlit-waterfall-part-1/) et les [particules](https://halisavakis.com/my-take-on-shaders-unlit-waterfall-part-2/). Bruit étiré, accélération suivant la hauteur et écume dont la couleur dépend de l’âge. [Rotation autour d’un axe](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html) lue par extraits indexés pour refermer les profils. [Autre traitement des cascades](https://www.youtube.com/watch?v=PLCGL3RW548) par la seule notice, séparation des trois effets. |
| Miroirs des margelles | [Waves de Catlike Coding](https://catlikecoding.com/unity/tutorials/flow/waves/) et [GPU Gems, chapitre 1](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models). Superposer deux rides avec leurs pentes, puis détailler les reflets d’après le rayon réel de la margelle. Les disques d’eau utilisent le matériau 25 avec une seconde coordonnée UV valant 15. Déplacement vertical cumulé limité à 6,5 mm. |
| Fronts de chute | [Décor rocheux sur 80 Level](https://80.lv/articles/breakdown-how-to-create-a-peaceful-fantasy-nature-environment) pour le travail des grandes masses avant les cassures. [Verdant Realms](https://gamesartist.co.uk/verdant-realms/) pour la transition entre talus, pierre exposée et débris. La [présentation des orgues dans Blender](https://www.youtube.com/watch?v=8P5yPHxFLAg) a été consultée par sa notice seule. Les maillages sont écrits ici avec des couronnes irrégulières. Sur ces roches, UV2.y vaut 16 pour le tuf et 17 pour la lave. |
| Végétation des chutes | Le [tutoriel sur les pins](https://www.gamepasta.com/posts/how-to-model-a-low-poly-stylised-pine-tree-in-blender/) montre le rétrécissement du tronc par sections. La [présentation des fougères procédurales](https://digitalproduction.com/2025/06/23/procedural-ferns-in-blender/) indique les paramètres de variation des folioles. Ici, les pousses se redressent par étages sur un tronc courbé, les pennes se recourbent sur la pierre. Aucun fichier de plante externe utilisé. |
| Bords du chenal | La [construction d’une rivière sur 80 Level](https://80.lv/articles/006sdf-simulating-braided-river-in-houdini) distingue la trajectoire donnée par la courbe, la déformation du lit et les dépôts de rive. [River 2k19](https://simonschreibt.de/gat/river/) lie la teinte humide et le liseré d’écume à la rencontre de l’eau et du sol. Le relief de la promenade emploie la distance signée à la rive et des déformations bornées entre les nœuds de la carte. |
| Feuilles de la paroi et des terrasses | Le [tutoriel écrit d’Olde Tinkerer Studio](https://oldetinkererstudio.com/how-to-make-a-stylized-leaf-blender-3-3/) construit une épaisseur, un pli central et une tige guidée par une courbe. [La fonction commune de l’atelier](../../outils/plateau/ensembles_blender.py) relie les deux nervures à un même contour. Sur les feuilles animées, l’attache et chaque point de bord reçoivent les mêmes coordonnées de part et d’autre du pli. |
| Ambiances | [Flux audio Godot](https://docs.godotengine.org/en/stable/tutorials/audio/audio_streams.html) et [sources 3D](https://docs.godotengine.org/en/stable/classes/class_audiostreamplayer3d.html) pour l’atténuation, l’unité de distance et la lecture en boucle. [Principe du fondu croisé](https://ffmpeg.org/ffmpeg-filters.html#acrossfade) appliqué aux échantillons avec NumPy. |
| Nuées du rebord | [The Book of Shaders sur les cellules](https://thebookofshaders.com/12/) et [les octaves de bruit](https://thebookofshaders.com/13/). Graines périodiques dans un bloc 3D, avec quatre tailles de relief. [Nuages volumétriques de Maxime Heckel](https://blog.maximeheckel.com/posts/real-time-cloudscapes-with-volumetric-raymarching/). Intégrer le long de la vue et évaluer l’éclairage en avançant vers le soleil. [ImageTexture3D](https://docs.godotengine.org/en/stable/classes/class_imagetexture3d.html) assemble les tranches. Le [matériau de ciel de Godot](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/sky_shader.html) distingue les passes, la visée et la position de l’observateur. |
| Pistes | [Tutoriel de Ronja sur les champs de distance signés](https://www.ronja-tutorials.com/post/034-2d-sdf-basics/). Le signe distingue les bas-côtés. L’interpolation de la distance avant de dessiner l’ornière conserve les motifs fins entre deux échantillons espacés de 5 m. |
| Parois | [Projection de textures sur un relief par Catlike Coding](https://catlikecoding.com/unity/tutorials/advanced-rendering/triplanar-mapping/). Deux projections verticales et leurs normales prennent le relais du sol dans les pentes fortes. |
| Accès urbains | [Premier matériau 3D](https://docs.godotengine.org/en/stable/tutorials/shaders/your_first_shader/your_first_3d_shader.html), [polygones de Pillow](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html) et [formats d’image](https://docs.godotengine.org/en/stable/classes/class_image.html). Les seuils de la carte et du terrain partagent un canal R8 à coordonnées métriques. |
| Reprise Blender | Extraits indexés du manuel sur les [propriétés personnalisées](https://docs.blender.org/manual/en/latest/files/custom_properties.html) et les [transformations](https://docs.blender.org/manual/en/latest/scene_layout/object/editing/apply.html). Registre sur la scène plutôt que sur chaque sommet. Les valeurs de pose du pont restent visibles et vérifiables jusqu’au passage en coordonnées locales. |
| Sous-face et bandeau | [Génération d’une grotte de Mathias Tossens](https://www.artstation.com/mathiastossens/blog/r0wY/cave-generation-with-houdini-engine), extrait indexé sur le contrôle de l’assise des retombées. Pieds des pointes engagés dans la masse. [Anticrénelage d’une grille](https://godotshaders.com/shader/the-best-darn-grid-shader-yet-for-godot/) pour doser la visibilité des joints sous le pixel. |
| Jardins | [Profil de pétale recourbé](https://blenderartists.org/t/single-curved-petal/1494021), piste de modélisation lue par extrait, et [réseau de pétales](https://vimeo.com/21168289) par sa notice pour la corolle de métal de la vasque. [Épaisseur des surfaces](https://docs.blender.org/manual/en/4.3/modeling/modifiers/generate/solidify.html) par extraits indexés, appliquée à la reprise de la tonnelle. Une seule peau visible des deux côtés et un ourlet évitent le recouvrement de deux faces au même endroit. |
| Pavillons des trois jardins | Lecture de la méthode d’[Antonin Pardon sur les baies](https://80.lv/articles/breakdown-how-to-create-a-peaceful-fantasy-nature-environment) pour séparer appuis et arcs et les reprendre depuis une vue au sol. Lecture des sections consacrées aux [plantes grimpantes de Dylan Garner](https://80.lv/articles/designing-a-gloomy-road-drowning-in-ivy-using-maya-substance-ue4) pour la progression du cep à la feuille et les points d’attache du vent. La treille et les fruits sont modélisés en volume. |
| Mosaïques | Tutoriels [Shapes](https://thebookofshaders.com/07/) et [coordonnées polaires](https://shaderbattle.com/concepts/polar-coordinates), lus sur la distance au centre et la répétition périodique. Les pointes et les pétales s’alignent sur les axes de la construction. Les joints trop fins s’atténuent selon la taille du pixel. |
| Talus et dallage de Rēzeru | [Building Rocky Ground with Substance, Tom Jacobs](https://80.lv/articles/building-rocky-ground-with-substance), entretien lu, sections sur les formes et leur répartition. Grouper les éclats de gravité différente, séparer la pente d’ensemble du bloc et les lacunes du bord. Transposition en volumes dans [Rocailles](../../outils/plateau/rocailles_blender.py) et en [motif de joints](../../jeu/plateau/sol_local.gdshaderinc) sans ressource importée du tutoriel. |
| Escalier de Rēzeru | Notice et chapitres du [tutoriel sur les marches](https://www.youtube.com/watch?v=qjItp1sibiQ), extrait sur le [biseau](https://blenderartists.org/t/how-to-make-stairs-in-blender-using-bevel/1533968), puis extraits indexés sur [CharacterBody3D](https://docs.godotengine.org/en/latest/classes/class_characterbody3d.html) et [montée et descente](https://github.com/SamInTheShell/godot-characterbody3d-and-stairs). Mesurer la portée de l’accrochage au sol et essayer l’approche du nez par le côté. Les dalles visibles et les raccords du volume physique ont des profils distincts. |
| Eau et motifs de rive | Notices sur la [fleur](https://www.youtube.com/watch?v=cVmYGkDfHck) et sur la [feuille et la corolle](https://www.youtube.com/watch?v=qwy7LfiFCbE) avec repères de chapitres à 10:44 et 22:43. Feuille fendue avec bord irrégulier et rangs de pétales décalés. Réexamen de l’article de Harry Alisavakis et de la notice du [guide d’eau stylisée](https://www.youtube.com/watch?v=J4g2LKheXyk) pour l’écume, les bas-fonds et le sol mouillé. |
| Garde-corps | Descriptions de [fer forgé](https://www.youtube.com/watch?v=_1OLudY5qQY) et de [rampe](https://www.youtube.com/watch?v=XrLuL7ia1TM). Les volutes suivent des courbes et les attaches gardent une section distincte des rails. |
| Promenades | [Geometry2D](https://docs.godotengine.org/en/stable/classes/class_geometry2d.html) pour la projection sur un segment, tutoriel sur le [dessin 2D](https://docs.godotengine.org/en/stable/tutorials/2d/custom_drawing_in_2d.html) pour le rafraîchissement du cap et notice sur la [direction du repère](https://www.youtube.com/watch?v=EKVYfF8oG0s) pour son orientation relative au regard. La projection avance avec la position physique du marcheur. |
| Talus et silhouettes | [Étude de routes en pente par OpenSAGE](https://opensage.github.io/blog/roads-how-boring-part-10-considering-the-terrain/) pour comparer plusieurs hauteurs en travers de la chaussée et [filtre gaussien de Pillow](https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html#PIL.ImageFilter.GaussianBlur) pour le raccord vers les côtés. [Plages de visibilité Godot](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) pour les marges et le coût de la transparence. On garde le rendu opaque des murs et on le fond dans la teinte atmosphérique du terrain. |
| Seuil haut de la grotte | [Symétries radiales](https://cgepic.com/en/options-to-make-radial-symmetry/) pour les 16 rayons de la rose, construits sommet par sommet et orientés par l’axe vers Tolbana. Notice et repère de chapitre à 0:48 du [tutoriel sur la pierre usée](https://www.youtube.com/watch?v=lT1UBQwtZ1g) pour les joints et les arêtes ébréchées. [Cascade par bruit](https://jettelly.com/blog/making-a-waterfall-shader-from-noise-in-godot) pour allonger les filets sur les seules faces verticales et y faire glisser des éclats sans déplacer les fissures. |
| Erreurs de rendu | Documentation du [journal Godot](https://docs.godotengine.org/en/stable/classes/class_logger.html) et de [son branchement](https://docs.godotengine.org/en/stable/classes/class_os.html#class-os-method-add-logger). Pendant les contrôles, deux compteurs sous verrou reçoivent les erreurs de shader et de script. La partie ordinaire n’installe aucun de ces compteurs. |
| Fontaines des squares | [Tutoriel de Manjil Thapa](https://blog.yarsalabs.com/low-poly-water-fountain-using-blender-and-unity/), sections sur les deux maillages et le sens des UV. La vasque et les filets sont séparés. Les UV des jets progressent dans le sens du courant. Le même calcul balistique dessert les cinq bassins et le jardin des Sources. |
| Préaux et ferronneries | [Cintre par sections](https://cgian.com/blender-arch/), description et chapitres à 0:56 et 1:17, et [extraction des lignes de toiture](https://blender.stackexchange.com/questions/158353/how-can-i-model-pagoda-roof-rafters-arangement-in-blender), réponse lue sur la conversion des arêtes. Un même profil place les nervures et les points d’appui de la charpente, jusque sous les croupes. |
| Couronne extérieure | [Tutoriel de Ronja sur les dérivées partielles](https://www.ronja-tutorials.com/post/046-fwidth/), extraits sur la variation par pixel. Les motifs de la frise passent dans un repère tangent continu. Les traits trop éloignés perdent en intensité au lieu de clignoter. |
| Voûte | [Chapitre 2 de GPU Gems 2](https://developer.nvidia.com/gpugems/gpugems2/part-i-geometric-complexity/chapter-2-terrain-rendering-using-gpu-based-geometry), principe de transition et de fenêtre mobile. La grille de la voûte avance par pas entiers. Ses bords s’étirent jusqu’au fond une fois le relief estompé. |
| Armatures des jardins | [Géométrie des courbes de Blender](https://docs.blender.org/manual/en/4.5/modeling/curves/properties/geometry.html), extraits sur le profil et le rayon des sections. [Lianes et feuilles](https://www.youtube.com/watch?v=vImNrpf1M-w), notice du chapitre à 08:04. La courbe donne le port de la tige. Chaque limbe est construit dans le repère du brin et orienté à part. Les deux tailles partagent les mêmes attaches. |
| Cadrage des départs | [Composition et perspectives](https://book.leveldesignbook.com/process/blockout/massing/composition) et notices de [repères dans un paysage](https://www.youtube.com/watch?v=q8uerexb4ck) et de [lecture par l’éclairage](https://www.youtube.com/watch?v=eL8PFNupTHk). Maintenir une échappée vers le chemin ou le monument dans le champ de la marche. Comparer les retours avec les nouveaux points d’arrivée. |
| Profils suspendus | [Interpolation dans Godot](https://docs.godotengine.org/en/stable/tutorials/math/interpolation.html). Le profil cubique des nervures est calculé dans [le script Blender](../../outils/plateau/armatures_blender.py) en conservant ses extrémités, quelle que soit la subdivision. |
| Herbages en vol | [Chapitre 7 de GPU Gems](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-7-rendering-countless-blades-waving-grass). Grouper le mouvement des brins et conserver les nuances par bandes quand les touffes deviennent trop petites à l’écran. Reprendre le signal du vent et les teintes des pétales dans la couverture du sol. |
| Devantures | [Joost van Dongen, *Interior Mapping*, section 4.2](https://www.proun-game.com/Oogst3D/CODING/InteriorMapping/InteriorMapping.pdf), passage lu sur le choix d'une case par pièce, et [démonstration Godot](https://www.youtube.com/watch?v=9Jy3cXwR7Ws), notice consultée. Le choix reste fixe quand on passe devant la vitre. La parallaxe reprend celle des vitrines d’Horunka. |

| Crête et reflet de la prairie | [Red Blob Games sur la forme du terrain](https://www.redblobgames.com/maps/terrain-from-noise/), pondération douce selon la distance pour conserver les détails du terrain antérieur. [GPU Gems, chapitre 1 sur les vagues et les reflets](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models), séparer les rides de la surface et doser le reflet à incidence rasante. Les deux exemples servent à la technique. Les dimensions et les couleurs dépendent du projet. |
| Flèche des promenades | Exemple [Pure Pursuit Controller](https://www.mathworks.com/help/nav/ug/pure-pursuit-controller.html), section sur la portée du point visé. Comparer les raccourcis dans les virages et les oscillations de retour sur le tracé. La flèche reste une aide facultative. Le pilotage par le cap est réservé au contrôle. |

### Devantures des bourgs et de la Cité

Le [générateur des façades](../../outils/plateau/bati_formes.py) marque dans la seconde coordonnée UV l’usage de la baie et sa variation de travée. Le [matériau](../../jeu/plateau/baies.gdshaderinc) combine cette marque à la pose de la maison. Les fenêtres d’un étage ont ainsi des rideaux ou du mobilier apparentés. Les vitrines gardent un choix lié au commerce. Une armurerie, une auberge, une boutique et un magasin d’occasion ne tirent pas leurs étalages au hasard dans la totalité de la planche. Les petites ouvertures opaques et les quatre vues d’Horunka conservent leurs usages.

La [planche originale](../../jeu/art/devantures.png) vient d’une création avec ImageGen pour cette version. Direction donnée en anglais pour un carré de neuf fonds peints, de face, sans cadres, personnages, inscriptions ni décor extérieur. En haut, poteries au bleu de cobalt, carte et sphère de laiton, rouleaux et étoffes. Au milieu, garde-manger, fleurs dans des urnes et livres à la lampe. En bas, fauteuil garni, armoire et foyer. Ce sont des suggestions de mobilier du projet. Aucune pièce supplémentaire n’est visitable. Reprendre le PNG versionné pour reproduire exactement la texture, puis réimporter dans Godot avec les niveaux de filtrage du fichier d’import. Une génération à partir de la seule description donnerait une autre peinture.

Empreinte SHA-256 du PNG publié  `551d76ec237fa5b0774586f0e6d748dbf44f83a2ec820be09d73901a29cd8539`.


### Quatre balcons autour d’Horunka

[hauts.py](../../outils/plateau/hauts.py) rejoint le semis d’origine de `balcons.json` et les trois modèles `Modele_Balcon` du [GLB des horizons](../../jeu/art/horizons.glb). Le générateur utilise les positions du tirage 5 098 et la graine 86 041 plus l’indice de chaque île. Les quatre transformations sont contrôlées à l’ouverture du jeu. Avant de déplacer ou de redimensionner une île, mettre à jour ces transformations et les départs du marcheur. Conserver la correspondance entre quadrants et sommets. La recette de l’ancien relief reste dans [le modèle d’Horunka](../../outils/horunka/balcons.py).

Le [script Blender des balcons](../../outils/plateau/balcons_blender.py) prend les assises dans `hauts.json`. Il fabrique les rampes, les portails, la ferronnerie et les supports de la face inférieure. `Balcons.blend` contient huit objets en deux groupes. Les quatre modèles de proximité ont chacun leur GLB et les quatre silhouettes en partagent un. Les cinq GLB réexportés après réouverture sous Blender 4.5.17 LTS sont identiques à l’octet à ceux du premier export. Les 365 216 triangles comptent les deux versions de chaque ouvrage, sans les volumes d’origine du village.

Guides techniques lus pour cette reprise, indépendants des sources géographiques de l’œuvre.

- Le [modelé d’un îlot par André Felipe](https://80.lv/articles/crafting-a-stylized-floating-island-with-waterfall-001agt) a servi à décomposer le profil, de la grande pointe aux cassures de rive, avant les détails visibles depuis le sol. La [construction d’arcs par Antonin Pardon](https://80.lv/articles/breakdown-how-to-create-a-peaceful-fantasy-nature-environment) a guidé le traitement individuel des claveaux, la vérification des ombres et la lecture du profil en jeu.
- La [leçon sur les coordonnées barycentriques](https://www.scratchapixel.com/lessons/3d-basic-rendering/ray-tracing-rendering-a-triangle/barycentric-coordinates.html) sert au calcul du contact dans chaque triangle. La [notice Godot sur les volumes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) a guidé le choix des coques statiques, complétées par des obstacles pleins dans les fûts et les piliers pour la dépose verticale.
- Le [guide Godot des MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) signale que le moteur décide de la visibilité de tout le lot. Les graminées sont donc réparties par carreaux, avec les mêmes matrices qu’en plaine et un autre calcul de l’altitude dans [le matériau des brins](../../jeu/plateau/hauts_brins.gdshader).


### Cour de l’est 5 et ferronnerie des bancs

Le [découpage d’un vieux puits](https://www.blendernation.com/2012/02/02/tutorial-an-old-well/) d’Alex Telford, consulté par l’extrait de présentation, sépare parement, montants, tambour, corde et récipient. Les [panneaux du coffre](https://oldetinkererstudio.com/how-to-model-rig-and-animate-a-wooden-chest-blender-3-4/) d’Olde Tinkerer Studio ont servi pour le cadre, les lames et les biseaux des caisses. Le [montage de l’arc](https://blender.stackexchange.com/questions/21698/how-would-i-create-an-arch/21700), lu sur la réponse indexée, part d’un pivot et d’une section à tourner. Le [manuel Blender 4.5](https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/bevel.html) distingue la distance de retrait de la largeur obtenue. Aucune géométrie ni texture des tutoriels n’est importée.

La [cour](../../outils/plateau/arriere_blender.py) réutilise la même section biseautée dans le plan des arcs et en plan pour les joints de la margelle. L’émail d’indice 16 dans la seconde coordonnée UV2 distingue le petit miroir de celui des grandes margelles, repéré par 15. Le bassin conserve la même amplitude de clapot. L’origine du modèle est au centre du puits. La [préparation](../../outils/plateau/parcs.py) soustrait la cote du centre pour obtenir les hauteurs relatives des caisses et des deux passages. Le cinquième fichier `arriere.glb` est demandé à proximité de la cour. En vol, les boîtes pleines empêchent de se poser entre les faces d’une caisse fermée ou d’un pilier. La silhouette garde les ouvertures de part en part.

Pour les dossiers de banc, la première fibre de section ronde se repliait sur elle-même à l’angle droit de certains losanges. Les quatre coudes partagent maintenant la normale du plan du dossier. Les 1 232 triangles aplatis des lots `Hetres`, `Aulnes` et `Trembles` ont disparu. Le [contrôle](../../outils/plateau/controle.py) vérifie la surface de chaque triangle des six familles, puis le sens et la fermeture des feuilles jusque sur les murs du terrain vague.


### Jardinières, mosaïques et reflets

Les [étapes de construction du pot](https://openlearn-eg26.github.io/blender/lessons/edit-mode.html) montrent comment resserrer un contour, remonter la lèvre, puis creuser la terre. Les [jardinières](../../outils/plateau/placette_blender.py) reprennent cette méthode avec huit angles et douze changements de section au-dessus du talon. Les tiges sont de section réduite avec un point de flexion intermédiaire, suivant la distinction de la tige et de la fleur dans l’[extrait indexé de Packt](https://www.packtpub.com/en-us/product/low-poly-3d-modeling-in-blender-9781803245478/chapter/chapter-8-low-poly-environment-modeling-11/section/making-low-poly-flowers-ch11lvl1sec56). Les 75 groupes mêlent les anneaux de cinq ou huit pétales. Les deux tailles de modèle gardent le pied et la dominante de chaque groupe. Les feuilles repérées par `UV2.y = 14` reçoivent 22,7 % du balancement des lianes. La lèvre et la terre se lisent de profil.

Les [figures polaires du chapitre 7](https://thebookofshaders.com/07/) ont servi à dessiner les huit feuilles de la rosace et le ruban ondulé. La largeur d’un trait à l’écran suit le [tutoriel de Ronja sur les dérivées](https://www.ronja-tutorials.com/post/046-fwidth/). Dans le [matériau](../../jeu/plateau/sol_local.gdshaderinc), les gradients de la position au sol viennent du fragment commun, avant le branchement local. Les assises de la grande margelle emploient des rangées de 56 pierres. La pluie, la patine et les joints apparents sont continus dans les incrustations.

La première surface du puits dessinait des ondes concentriques permanentes, visibles jusque dans la petite vasque de Medai. Au contact des pierres, les rides s’atténuent sur 1,54 m vers le centre. Deux directions obliques décalées par un courant plus lent cassent la répétition des éclats en grille. Ce réglage du [reflet](../../jeu/rendu/enduit.gdshader) conserve le mouvement de 6,5 mm et la même nappe physique. L’éclat reprend la teinte chaude du ciel du soir, sans calcul de miroir du quartier.

Pour refaire la halte, régénérer `parvis.py` et `parcs.py`, la scène `Parcs.blend` et son sixième lot `bacs.glb`, puis la flore et ses masques selon la recette ci-dessus. La jardinière ne remplace aucune pièce du banc, qui reste dans le lot du [mobilier](bati.md). Le [lecteur des surfaces](../../outils/plateau/surfaces.py) repère les triangles exactement superposés de même orientation, même si les coordonnées UV séparent les indices d’un même coin. Il accepte les deux faces de contact opposées d’objets distincts.


### Le poids des rameaux dans les bois suspendus

En survol, les quatre îlots d’Horunka gardent leurs propres proportions. La petite tour des Brumes compte 275 arbres sur un îlot de rayon utile 59 m. Le [rameau de chêne](../../outils/horunka/botanique.py) porte six pousses avec leurs ramifications alternées. Il garde ses 32 700 triangles de près, ses 3 780 triangles ensuite et les mêmes articulations. Les feuilles restent des volumes. Les deux peaux et la tranche conservent leurs normales distinctes.

La [leçon sur l’indexation de meshoptimizer](https://github.com/zeux/meshoptimizer#indexing) explique pourquoi une dérive de précision des normales peut multiplier les sommets après export. Le [traitement de l’herbier](../../outils/horunka/ramures.py) applique ce principe aux huit rameaux `Modele_BotaBrin` de ce projet. Aucun moteur de simplification ni code de la bibliothèque n’est incorporé. La [révision retenue du Toolkit](../../PROJECT_TOOLKIT.md#scènes-3d) lit la structure du GLB. Les dimensions des canaux et la vérification des limbes concernent l’export Blender de l’herbier uniquement.

Les trois positions, les deux paires de coordonnées UV et les quatre valeurs de couleur doivent coïncider exactement pour réunir deux sommets. Les normales unitaires doivent être à 0,00024 au plus en distance euclidienne, soit environ 0,014°. Le contrôle se fait par rapport à la première normale gardée. Les modèles du fruitier, du hêtre et des feuilles cordiformes partageaient deux listes d’indices. Lors d’un essai sur copie, renuméroter ces listes en place a déplacé des coins du second puis du troisième modèle. Ce fichier a été écarté. Chaque modèle reçoit maintenant ses propres indices si nécessaire. Les positions, coordonnées, couleurs et directions sont relues à chaque coin dans l’ordre des triangles des 27 maillages, y compris les 19 autres plantes. L’exporteur ne déplace le résultat vers sa destination qu’après cette comparaison.

Les rameaux passent de 205 344 à 118 568 sommets de fichier. Le total indiqué par le moteur peut différer après recalcul des tangentes et construction des représentations lointaines. Pour reprendre uniquement ce lot depuis la scène éditable, donner un nom de sortie neuf. Le fichier Blender, les plantations et les autres modèles du village restent intacts.

```powershell
$plante = Join-Path "D:\Codex\tmp" ("herbier-" + [guid]::NewGuid().ToString("N") + ".glb")
blender -b -t 2 -noaudio --factory-startup --disable-autoexec sources/horunka/Horunka.blend `
    --python-exit-code 1 --python outils/horunka/blender.py -- --herbier $plante
Get-FileHash $plante,jeu/art/herbier.glb
```

### Culées et corbeilles de la Cité · 28 décembre 2026

À la sortie des ponts bombés, un bloc horizontal en travers de la berge dépassait le tablier. Le [cisaillement dans Blender](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/transform/shear.html) déplace un sommet en fonction de sa distance au pivot. Dans [les ouvrages](../../outils/plateau/ouvrages_blender.py), chaque tronçon a pour pivot son milieu et reçoit le décalage vertical `pente × distance en x`. Les coupes des tronçons voisins restent verticales. Les massifs d’appui font au plus 8 m d’un seul tenant. Les solives suivent le même procédé. Seules les rives du plancher continu reçoivent le chanfrein, ce qui supprime le creux d’extrémité. La trace d’une pierre fendue à Rēzeru épouse désormais l’inclinaison de la dalle.

Les seize [corbeilles du pont des Jardins](../../outils/plateau/vasques_blender.py) sont fixées à l’extérieur des garde-corps. La [leçon de quellenform sur les feuilles verticillées](https://blender.stackexchange.com/questions/264427/whorled-leaves-on-a-beveled-curve) utilise la tangente de la courbe au point d’insertion et la progression sur la tige pour orienter et réduire les dernières feuilles. Cinq rameaux par vase alternent ici entre les retombées courtes au-dessus de la lèvre et deux tiges plus longues. Leurs attaches sont immobiles. Réutiliser les limbes à deux faces jointes et les corolles de la placette a permis de réserver la nouvelle géométrie à la faïence, à la console et au port des plantes. Les silhouettes conservent les bouquets, les retombées, le bras porteur et les lanternes des boulevards.

Le canal `UV2.y` des faces de grès du pavage vaut `18 + variante / 16`. Le plan du pont, en mètres, passe dans les premières coordonnées de texture, sans décalage aléatoire entre deux travées. Le [dessin polaire](https://thebookofshaders.com/07/) a guidé le tracé des lobes. L’[anticrénelage expliqué par Ronja](https://www.ronja-tutorials.com/post/046-fwidth/) donne la largeur du raccord par la variation sur un pixel. On utilise les dérivées des coordonnées du pavement, déjà nécessaires à la texture des pierres. Plus la vue devient rasante, plus les filets se fondent dans les joints. La couche 9 est la même que celle des pavés de la rue.

### Profondeur des deux seuils au levant

Les deux portails ouverts sur un fond uniforme se confondaient depuis les chemins. Par l’arrière, le bloc sombre dépassait de la maçonnerie. Dans [les vestiges](../../outils/plateau/vestiges_blender.py), l’arc du bas garde sa clef et une partie du mur s’est déversée sur le côté du fût rompu. La volée haute reçoit le jour à travers la brèche des deux premiers arcs. Au fond, trois tambours barrent l’éboulis. Le mur de retour, les contreforts et le fronton assurent une continuité en vol. De petites fleurs claires et des feuilles blondes s’accrochent aux joints en bas. Les rosettes bleu vert et les corolles violettes signalent la terre haute. Les deux médaillons et le liseré de bronze oxydé mettent les seuils en relation.

La [construction du temple de Jonas Axelsson](https://80.lv/articles/001agt-004adk-creating-a-lost-temple-in-ue4) a guidé le réemploi des blocs, la variation des lits et le traitement des faces exposées par rapport à la verticale du monde. Pour la [composition gothique de Rustam Zhukov](https://80.lv/articles/making-of-a-modular-gothic-environment-with-procedural-systems-trim-sheets-custom-shaders), on reprend l’ordre de travail, du volume et de sa silhouette aux frises de métal. Les voussoirs et les pilastres portent les reflets. L’ordre, le nombre de furcations des feuillages et les ébréchures ont des tirages distincts de ceux qui fixent le profil des murs. Les références techniques ont été étudiées pour la méthode. Toutes ces formes sont produites ici.

### Garder les feuilles qui peuvent encore entrer dans le cadre

Le [cours sur la sélection par les plans de la caméra](https://learnopengl.com/Guest-Articles/2021/Scene/Frustum-Culling) projette une boîte sur la normale du plan. Dans [les frondaisons](../../jeu/rendu/frondaison.gd), la boîte réunit les deux versions de la branche. Une sphère de rayon local 1,51 m, vérifiée sur les huit maillages avant et après import, resserre la limite dans les angles. Pour la matrice d’instance B, la projection de la sphère sur une normale n vaut `1,51 × ‖Bᵀn‖`. La plus forte somme des valeurs absolues d’une ligne de BᵀB borne le carré de la dilatation dans toutes les directions. Ce test rapide reste valable lorsque deux échelles non uniformes entraînent un cisaillement. Le pied et les feuilles doivent tous sortir par le même plan pour écarter un rameau.

Sur écran, la vérification reprend après un déplacement de 17,6 cm ou si la valeur absolue du produit scalaire des quaternions descend à 0,99995. Entre deux contrôles, on ajoute à la marge le déplacement et 0,0202 fois la distance au bout de branche le plus éloigné. Cette valeur arrondit vers le haut la corde `2 × √(1 − 0,99995²)`. Le plan du fond reste au moteur. La tête en VR conserve le voisinage complet pour les deux yeux. Au plein détail demandé manuellement ou par Max, les modèles partagés par arbre restent déployés et le moteur garde la sélection des lots.

La [prise au vent](../../jeu/rendu/feuille.gdshaderinc) est proportionnelle à la longueur du brin avant saturation. À 150 %, la rafale détaillée et sa composante transversale restent sous 0,145 fois cette longueur avec une borne de 28,2 cm. À distance, pour le produit des trois projections axiales, on utilise la somme de leurs longueurs maximales, soit 0,222 fois la longueur du brin et au plus 43,3 cm. Les deux valeurs sont majorées. Le contrôle porte sur les six plans, les deux marges et des exemplaires cisaillés dans [test_portees.gd](../../outils/horunka/test_portees.gd).

Le [guide Godot sur le coût graphique](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html) attire l’attention sur le nombre de très petits triangles. Les deux [programmes de couronne](../../jeu/rendu/couronne.gdshader) gardent les opérations de matière et de vent, en signalant à la compilation les branches inutiles aux cimes. Le mode [de transformation manuelle](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) a également été essayé, puis écarté. La sélection resserre l’enveloppe des exemplaires qui restent en vue. Une préférence de 1,125 pour le détail des lots mobiles retarde le relais automatique du moteur sur leurs hêtres lointains. Les distances, ombres, profils, effets de matière et effectifs plantés sont conservés.


### Le surplomb occidental et le pied des plantes

Reprendre la [composition de grotte de Nikolas Volchenko](https://80.lv/articles/stylized-cave-sculpting-rocks-and-setting-up-a-master-material-in-ue4) dans cet ordre. D’abord profiler de grandes cassures dissymétriques dans la masse. Relire le contour sombre à contre-jour. Terminer par les ressauts secondaires, les stries humides et les éclats. Le [module des abris](../../outils/plateau/abris_blender.py) travaille avec quatre anneaux irréguliers. Le centre se décale en profondeur dans un sens différent à chaque sortie. Une corniche basse laisse pendre les racines entre les fougères. Sur la sortie haute, à l’exposition plus froide, quelques corolles pâles se resserrent au pied de la roche. Les essais successifs ont réduit les traces blanches sous la voûte, puis dégagé la crête des pierres où les fleurs formaient un alignement.

Pour fixer ces éléments, le [tutoriel sur les rayons de visibilité](https://blender.stackexchange.com/questions/77607/how-to-get-the-3d-coordinates-of-the-visible-vertices-in-a-rendered-image-in-ble/87773) et la [référence Blender de BVHTree](https://docs.blender.org/api/current/mathutils.bvhtree.html?highlight=ray) ont servi à tester le premier contact avec une surface déjà construite. Dans [`surface_pierre`](../../outils/plateau/ensembles_blender.py), les coordonnées Blender du lot sont remises dans les axes du jeu par `(x, z, −y)`. On extrait les triangles de la roche et de la maçonnerie avant les plantations. La racine entre de quelques millimètres dans la première face rencontrée. On sonde depuis le dessous pour les concrétions, depuis les côtés pour les fissures et depuis le dessus pour les plantes. L’absence de contact peut supprimer une tige.

Les deux parois ont leur propre tirage. Chaque seuil reçoit 241 graviers de deux calibres. Au sol, le chemin s’assombrit au passage d’une bande d’humidité, le grain devient plus visible et la rugosité baisse. Le code de matière 18 du second canal UV indique le dépôt de calcite uniquement sur les faces rocheuses. Il s’agit du même intervalle numérique que les dalles d’approche sur le grès et les pavés des boulevards dans leur propre matériau. L’association se lit toujours avec la famille de pierre et le programme qui la dessine.

Après modification des cotes dans [`vestiges.py`](../../outils/plateau/vestiges.py), refaire le terrain avant l’index de Dalhari et la scène `Dalhari.blend`. Pour une retouche des fleurs, la scène et sa réouverture suffisent si les cotes, enveloppes, empreintes et ombres restent inchangées. Les vérifications de l’assise, des triangles et le parcours `--seuils` s’appliquent aux deux cas.


### Les sons de la terrasse

La [lecture L036](../cartes/001-v2/donnees/lectures.csv) s’appuie sur la [section 4 d’*Aria* en japonais](../sources/dengeki.md#exp4). Elle relie le vent, le grand moulin central et une sonnerie horaire. Deux fontaines autour de la terrasse, trois mécanismes de bois et le timbre de la cloche sont des choix de la maquette. La cloche reste muette sans vent. Le jeu prend l’heure locale du PC et conserve la lumière choisie par le joueur.

La [synchronisation sonore dans Godot](https://docs.godotengine.org/en/stable/tutorials/audio/sync_with_audio.html) rappelle le décalage entre une commande de lecture et le début du son. Ici la phase des ailes, calculée dans [le bâti](../../jeu/plateau/bati.gd), donne la position de départ dans la boucle à l’approche du moulin. Un tour à 0,486 rad/s dure 12,928 s. Le pas de lecture suit ensuite la force du vent. La rotation et le moteur audio ont leurs propres horloges. Ce calage approximatif évite de relancer la boucle à chaque image. La [référence sur le temps](https://docs.godotengine.org/en/stable/classes/class_time.html) a servi à réserver l’horloge civile à la seule détection du changement d’heure. Le test exige un passage des trois dernières aux trois premières secondes de l’heure. Une arrivée tardive ne produit aucun rappel.

Les [réglages 3D de Godot](https://docs.godotengine.org/en/stable/classes/class_audiostreamplayer3d.html) permettent de différencier le rayon proche de la portée de coupure. Les jets d’eau reprennent le bassin du village, avec deux vitesses de lecture et des positions tirées du [plan des ouvrages](../../outils/plateau/bati.py). La portée des meules vaut 64 m. Celle de la sonnerie atteint 244 m. En quittant ce voisinage le jeu libère les six lectures locales. Les montages ont été écoutés isolément, y compris au joint de la boucle, avant les contrôles de déclenchement dans la scène.


### Dessous de l’arche, éboulis et bout des jetées

La [leçon de Godot sur les volumes physiques](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) et les limites des [formes concaves](https://docs.godotengine.org/en/stable/classes/class_concavepolygonshape3d.html) ont guidé le choix d’un assemblage plein pour l’arche. On reprend les dix-neuf divisions du cintre de Blender. Les sommets de deux tranches successives donnent les huit points de chaque volume convexe. Deux corps de culées et quatre renforts latéraux ferment les côtés. Le rayon lancé depuis le lit de la faille rencontre le bas de l’arc. Celui du marcheur en surface s’arrête sur la chaussée.

Pour le [sol rocheux de Tom Jacobs](https://80.lv/articles/building-rocky-ground-with-substance), retenir la différence de taille et de direction entre la masse et les esquilles dispersées à son pied. Dans [`faille`](../../outils/plateau/rocailles.py) un tirage indépendant à la graine locale augmentée de 71 conserve l’implantation des 1 110 pierres des rues. Le programme de sol différencie les faces raides, le sable et le lit sous le cintre. Sur les berges des chutes, les tiges et les fleurs suivent les replis des rochers. Le contact se cherche avec la même sonde que devant les [abris](#le-surplomb-occidental-et-le-pied-des-plantes).

Une retouche du profil des pontons se répercute sur la position des aussières, des pieux et des lames, puis sur l’appui physique. Pour reprendre l’ensemble, régénérer `ouvrages.json`, `rocailles.json` et les empreintes des parvis. Réexporter `Ouvrages.blend` et `Rocailles.blend`, ainsi que `Tables.blend` si les chutes ont changé. Vérifier les GLB réouverts et rejouer les parcours [des portes et des jetées](essais.md#la-faille-les-portes-et-les-deux-jetées).

### Ombre de la corniche

Le [tutoriel sur ArrayMesh](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/arraymesh.html) a servi à relier les anneaux par des triangles indexés. Un tronçon conserve treize niveaux et 120 subdivisions angulaires, soit 1 573 sommets et 2 880 triangles. Les 112 pans partagent [ce maillage](../../jeu/plateau/dalle.gd). Six consoles marquent chaque pan. Le bas de la corniche descend jusqu’à 93,05 m. Les échancrures de son contour atteignent 3,74 m en plan.

Pour éviter le clignotement du laiton et des joints lors d’un virage, la [méthode de Ronja sur `fwidth`](https://www.ronja-tutorials.com/post/046-fwidth/) relie la largeur de la transition au pas d’un pixel projeté. Le [matériau](../../jeu/plateau/corniche.gdshader) et le plafond emploient la [même brume](../../jeu/plateau/brume_voute.gdshaderinc). Relire la silhouette sur `reze_arche` puis `corniche_profil` et `corniche_tangente`. La vue libre peut traverser le plafond et voir les faces internes. Les essais privilégient les points de vue depuis le sol et le volume dégagé devant le bord.


### Traces et végétation des deux débarcadères

La [construction d’une île avec deux jetées](https://80.lv/articles/making-a-stylized-post-office-island-in-ue4) suggère de faire entrer le sable jusque sous les planches et de planter sur les plages de matière déjà visibles. La [composition d’un couvert naturel](https://80.lv/articles/breakdown-how-to-create-a-peaceful-fantasy-nature-environment) associe des hauteurs d’herbes différentes, des plantes à feuilles et une couleur plus proche du terrain vers le pied. Les deux leçons ont servi à dessiner les petites rives. Aucune ressource des exemples n’a été importée.

La cabane de pêche donne sur une sente légèrement incurvée aux galets couleur miel. Les bouquets jaunes se resserrent d’un seul côté. Une bande plus large rejoint entre les remises le ponton du port, flanqué de fleurs bleues et de graviers gris. Les ouvertures laissées entre ces groupes gardent la vue sur les barques depuis le chemin. Les essences, ces deux raccourcis et les matériaux sont des ajouts du projet.

[`greves_blender.py`](../../outils/plateau/greves_blender.py) travaille dans le repère du ponton avec les graines 30 621 et 51 987. Le module [`terrain.py`](../../outils/plateau/terrain.py) donne directement les hauteurs et la diagonale de chaque maille dans Blender. Les bibliothèques de dessin sont nécessaires seulement à la production des masques. Chaque rosette possède cinq à onze feuilles en relief. La pointe claire bouge avec le vent tandis que l’attache reste au pied. Les corolles jaunes ont cinq pétales, celles du port en ont sept. Les [traces](../../jeu/plateau/empreintes.gdshaderinc) délimitent à la fois l’usure du sol et l’espace laissé libre par les graminées. La transition des pas se règle dans [`plateau.gd`](../../jeu/plateau/plateau.gd). Après retouche des pentes à cet endroit, refaire `Ouvrages.blend` et [vérifier le contact des plantes](essais.md#la-terre-au-bout-des-planches).


### Les berges de Rata

Trois leçons consultées avant le travail sur les mares ont guidé le dessin. La [composition d’un couvert au bord de l’eau](https://80.lv/articles/stylized-nature-vegetation-animation-shaders) invite à grouper les espèces et à varier les étages de plantation. [Nimue](https://80.lv/articles/how-to-build-stylized-water-shader-design-implementation-for-nimue) montre l’intérêt d’atténuer les reflets et de réutiliser les champs de bruit entre les rides. La [construction d’une eau stylisée](https://ameye.dev/notes/stylized-water-shader/) distingue la distance de l’observateur de la hauteur d’eau. Ici la seconde est connue avant l’affichage par les deux grilles communes au sol et aux nappes.

Pour chaque franchissement, douze bouquets irréguliers se répartissent sur les deux berges. [Le générateur](../../outils/plateau/greves_blender.py) travaille dans l’axe du pont. La graine des Joncs vaut 27 901 et celle des Brumes 48 923. Pour chaque touffe, treize subdivisions donnent un emplacement à moins de 3 mm sur la coupe horizontale. Le pied descend de 11 mm sous le triangle du terrain. Les limbes ont une nervure, une tranche et un revers. La hauteur au-dessus de la souche, ajoutée à 32 dans UV2.y des tiges et des épis, permet à [la matière](../../jeu/rendu/enduit.gdshader) de faire plier ensemble la tige et ses ramifications. Le pont, ses cordages et ses appuis gardent leur réglage. Après toute retouche du relief ou des tabliers, refaire `Ouvrages.blend` et relancer [le contrôle](../../outils/plateau/controle.py).

La [grève](../../jeu/plateau/greve.gdshaderinc) est commune à la terre et à la nappe. Dans le périmètre des mares défini à partir de la V2, les [lentilles](../../jeu/plateau/rives.gdshader) sont des motifs portés par l’eau. Les petites feuilles laissent place à la couleur moyenne du groupe dès qu’elles deviennent trop petites pour un pixel. Leur emplacement se calcule dans le repère du monde, commun aux deux yeux. Elles n’ajoutent aucun objet de collision. Les grandes feuilles et les fleurs de nénuphar restent des volumes séparés.


### De la route haute à l’éperon

Pour le [détour de Dalhari](terrain.md#un-détour-au-bord-de-dalhari), les chapitres [composition](https://book.leveldesignbook.com/process/blockout/massing/composition) et [orientation](https://book.leveldesignbook.com/process/blockout/wayfinding) du *Level Design Book* ont guidé deux essais. Le premier cadrage à travers les sapins ne laissait lire que la route. Le second s’appuie sur un indice à l’embranchement, sur les pierres qui le rappellent dans les deux courbes et sur une vue plus large au débouché du bois. Les [grandes cassures de Nikolas Volchenko](https://80.lv/articles/stylized-cave-sculpting-rocks-and-setting-up-a-master-material-in-ue4) ont guidé les pans et arêtes avant le travail du grain. Les [groupes de pierres de Marie Lazar](https://80.lv/articles/creating-a-stylized-chaparral-environment-in-ue4) ont servi à relier les blocs à la terre par de petits éclats. Ces quatre articles ont été consultés pour la méthode. Toute la géométrie est produite dans le dépôt.

1. Relever les positions des troncs déjà présents. Réduire les écarts de direction du marcheur en recherchant un passage libre vers le sud. Conserver les 26 points ajustés dans [eperon.py](../../outils/plateau/eperon.py). Deux subdivisions de Chaikin à extrémités fixes produisent 104 sommets. Le [compilateur des trajets](../../outils/plateau/chemins.py) en insère deux autres pour limiter le pas à 4,90 m.
2. Remonter le sol avec une transition de pente continue. Les demi-axes du raccord valent 33,20 m d’est en ouest, 45 m côté bois et 23,25 m côté plaine. La pente méridionale retrouve les cotes antérieures avant le front de pierre. Le [masque des accès](../../outils/plateau/parvis.py) dispose d’un quatrième encart de 384 m. La terre battue y reçoit une bande large de 3,50 m et quatre élargissements. Le jeu et les plantes partagent l’adresse de cette bande.
3. Placer les lames maîtresses et les débris dans [rocailles.py](../../outils/plateau/rocailles.py), graine 83 369 pour le dessin des groupes. L’ordre de production conserve les graines de Rēzeru. L’[atelier Blender](../../outils/plateau/rocailles_blender.py) taille les 21 aiguilles à partir de dix arêtes et huit sections. La section se resserre dans la fente. Le lit se retrouve d’une pierre à l’autre par le [matériau](../../jeu/plateau/dalhari.gdshader), dans les coordonnées du monde. Le canal `UV2.y = 21` sur les surfaces de roche distingue le schiste à filets ocre des autres pierres.
4. Relire `sources/plateau/Rocailles.blend` et exporter ses trois banques. Le lot `Eperon` compte 434 pièces. Les 21 aiguilles et les 53 autres blocs de plus de 9 cm donnent 74 appuis. Les 360 éclats bas se confondent avec l’appui du terrain. Les aiguilles conservent leurs sections sur la silhouette. Leurs assises continuent à agir quand la banque proche sort de la portée de l’œil.


### Le front gris depuis la corniche

Les premières masses paraissaient presque jointives depuis la fin de la sente, surtout de profil. Pour ouvrir l’axe sur la plaine, faire varier le pendage et creuser le sommet, tout en conservant la ligne de la lèvre, les exclusions du semis et les accès de la V2. La version `levre` sépare les 482 bancs de la couronne des 405 pierres grises des autres groupes. Les 1 907 autres enregistrements du relief conservent leurs données. Le [relevé du départ](terrain.md#un-détour-au-bord-de-dalhari) précise le statut de la paroi. Le profil de chaque cassure et les genévriers sont dessinés pour le jeu.

- Les sections consacrées aux rochers et aux mousses dans [Vegetation Production in Environment Design](https://80.lv/articles/vegetation-production-in-environment-design) de Joshua Williams distinguent la silhouette, un grain indépendant de la taille et la limite de la mousse. Dans le [matériau](../../jeu/plateau/dalhari.gdshader), le grain et les veines traversent les joints. Le lichen gagne le haut des pans et laisse apparaître les parties sèches. Le code `UV2.y = 22` isole ces bancs.
- Pour les arbres sculptés par le vent, les articles de [David Holland](https://80.lv/articles/meadows-creating-stylized-nature-in-ue4) et d’[Arjun Perayil](https://80.lv/articles/building-a-stylized-mountain-cabin-with-modular-assets-and-custom-shaders) ont servi à étudier les masses des houppiers et l’orientation de leurs normales. La forme haute garde une fourche de bois sec à contre-vent. Les petites formes s’étalent au-dessus des fissures. Les éventails portent une normale relevée dans le matériau et un poids de mouvement entre 24 et 24,05 en `UV2.y`. La valeur 25 réserve l’écorce à ces six sujets. Les essais utilisent les outils de Blender et les maillages originaux du projet. Aucune ressource de ces articles n’entre dans les scènes.

Reproduire avec `dalhari.py` puis `dalhari_blender.py`. Dans [levre_blender.py](../../outils/plateau/levre_blender.py), conserver `PLAINE`, les sept profils liés aux graines de la corniche, et `GENEVRIERS`, les six points ajustés dans le repère du jeu. Laisser Blender achever toutes les roches du groupe avant de lancer les rayons qui fixent les troncs et leurs racines. `surface_pierre` peut préparer un maillage de travail temporaire et lire sa triangulation. La différence se voit sur les grandes faces dont les quatre coins ne sont pas dans un même plan. Réouvrir ensuite `Dalhari.blend` et comparer les 13 fichiers au premier export.

## Vérifier les accès sans oublier les raccords

Le [registre de marche](../../jeu/monde/chemins.json) réunit les 30 axes de base, 32 passages d’ouvrage, 22 accès de jardin, 47 parcours de quartier et 20 tracés complémentaires. Les groupes `tout`, `ouvrages`, `jardins` et `rues` de la commande de contrôle ne désignent que les quatre premiers ensembles. Des extraits de rue et quelques trajets de liaison ont aussi un nom propre. Au premier comptage sur la liste des essais de l’export final, le programme d’essai couvrait 144 identifiants en marche, 141 en sondage et 139 en vol. Le complément vise à couvrir chacun des 151 noms dans les trois essais.

Le [bilan de couverture](../../outils/plateau/couverture.py) prépare les lots à partir du registre courant. Il se lance depuis la racine avec Python 3.11, sans module extérieur. Chaque ligne commençant par `--controle` se passe à l’exécutable après le séparateur `--`. Cette suite peut durer plusieurs heures. Par exemple, pour rejouer uniquement les deux accès nommés ci-dessous, adapter le chemin du jeu.

```powershell
python -B -X utf8 outils/plateau/couverture.py

$jeu = "D:\Exemple\Aincrad\Aincrad.exe"
$arguments = @(
    '--headless', '--xr-mode', 'off', '--fixed-fps', '30',
    '--audio-driver', 'Dummy', '--', '--controle',
    '--traversee=raccord,detour', '--releve=raccord,detour', '--survol=raccord,detour'
)
& $jeu @arguments | Out-Host
if ($LASTEXITCODE -ne 0) { throw "Échec de la visite" }
```

Rassembler les chemins des seuls `resultat.json` de la série choisie sous `%APPDATA%\Aincrad\Horunka\controle`. Conserver les rapports sur la machine. Par exemple, avec deux lots déjà terminés, remplacer les deux chemins ci-dessous. Le script signale ce qui manque et propose les commandes complémentaires.

```powershell
python -B -X utf8 outils/plateau/couverture.py "D:\Exemple\lot1\resultat.json" "D:\Exemple\lot2\resultat.json"
```

Sans bilan, l’outil affiche les commandes et se termine normalement. Avec des bilans, le code de sortie vaut 0 pour les trois séries complètes, 1 si des essais manquent et 2 si un rapport est illisible, hors périmètre ou en échec. Les répétitions ne complètent qu’une fois la même case. Les deux sens d’une marche doivent appartenir à la même boucle. Un relevé sans marche ne complète pas cette boucle. L’essai distinct `--premier-raccord` revient par une autre sente. Garder son rapport à part.

Le [tutoriel argparse de Python](https://docs.python.org/fr/3.11/howto/argparse.html) et le [paramètre nargs](https://docs.python.org/fr/3.11/library/argparse.html#nargs) ont servi à distinguer le plan de départ de la lecture de plusieurs rapports en une invocation. L’outil recoupe les indicateurs du jeu, le nombre de points, les longueurs en plan et les extrémités. Il ne date pas un exécutable. Conserver une copie identifiée de sa distribution et du registre correspondant. Un résultat sur une autre version, même avec les mêmes noms, ne prouve rien sur le décor courant.

## Enregistrement des scènes Blender

Les quatre points de sortie du village, du bâti, des plantations et des ensembles passent par [`enregistrer_source`](../../outils/horunka/source_blender.py). L’atelier travaille en arrière-plan avec Blender 4.5.17 LTS. Les objets éditables restent groupés par lieu. Le village et les bibliothèques du bâti contiennent leurs planches de prévisualisation. Les six ensembles gardent des liens relatifs vers `jeu/art`. Conserver cette arborescence pour rouvrir les sources avec les textures.

Les notices de [FileSelectParams](https://docs.blender.org/api/3.6/bpy.types.FileSelectParams.html), [Image](https://docs.blender.org/api/3.2/bpy.types.Image.html) et [ImagePackedFile](https://docs.blender.org/api/blender_python_api_current/bpy.types.ImagePackedFile.html) distinguent le répertoire du navigateur, le chemin du tampon de travail et celui de chaque copie intégrée. Les premières notices portent sur des versions antérieures. Le comportement a été contrôlé sous 4.5.17. On remplit les champs avant d’y mettre le chemin relatif du projet, car il peut rester des caractères après une chaîne raccourcie. Pour la reprise d’une scène existante, conserver aussi les planches de prévisualisation sans utilisateur actif selon le [guide des blocs de données](https://docs.blender.org/manual/en/4.5/files/data_blocks.html).

Depuis la racine, avec `zstd` dans le chemin de recherche pour les scènes compressées, lancer le contrôle avant publication.

```powershell
python -B outils/horunka/source_blender.py
```

Ce contrôle parcourt le contenu décompressé en recherchant quelques motifs de chemins locaux. Il signale les scènes, sans recopier les chemins. Il ne couvre ni toutes les formes de données privées ni le contenu de tous les formats de Blender. Pour la livraison, le témoin volontairement antérieur au traitement a signalé 22 fichiers sur 22. Après traitement, aucune correspondance sur les 1 250,46 Mio décompressés. Les scènes rouvertes ont conservé les objets, les transformations, les collections, les matériaux et les empreintes des planches intégrées. Les 59 GLB de l’extension et les cinq du village réexportés dans un dossier vide ont les mêmes SHA-256 que les fichiers du jeu.

**Reconstruction indépendante, 28 décembre 2026.** Les scripts du village, des dix bibliothèques de bâti, des cinq lots botaniques et des six ensembles reconstruisent les 22 scènes dans une autre arborescence. Ils produisent les mêmes 64 GLB, les mêmes placements de pièces et les mêmes obstacles. Relecture faite sur les objets, géométries, matériaux et registres de placement, puis après un nouveau cycle de sauvegarde et d’ouverture. Les sources livrées comptent 52 références à des planches, dont 16 intégrées. Les 52 chemins relatifs aboutissent dans `jeu/art`. Chaque copie embarquée a la même empreinte que la planche qu’elle désigne. L’identité binaire concerne les modèles du jeu, le fichier d’édition pouvant mémoriser l’état de l’espace de travail.

### Conserver les index à l’identique sous Windows

Les générateurs du [bâti](../../outils/plateau/bati.py) et de la [flore](../../outils/plateau/flore.py) écrivent les fins de ligne LF explicitement. Le contrôle `bati_controle.py --rejouer` compare l’index et les poses octet par octet. Avec la conversion automatique de Git sur Windows, la relecture d’une ligne témoin par `git cat-file --filters` ajoutait un retour chariot. Les [attributs de ces deux fichiers](../../.gitattributes) imposent LF et le même essai rend les octets d’origine. Les scènes Blender sont marquées comme binaires. Leurs copies de sauvegarde numérotées restent locales.

### Carte sans pause

Les deux vues de la carte emploient le [même fond](../../jeu/interface/fond_carte.gd), les mêmes hauteurs, le même réseau et le même plan de la V2. Dans la [mini-carte](../../jeu/interface/minicarte.gd), X va vers la droite et Z vers le bas. Le centre suit le joueur ou la caméra en vol. Sur la vue d’ensemble, il se fixe sur l’axe du plateau. Les trois fenêtres couvrent 310, 1 752 et 10 920 m en largeur. Le cadre, les graduations de 50 m, 250 m et 2 km, le cap et le nom des destinations sont dessinés par le projet. Un nom gênant la lecture de la flèche cède sa place. L’échelle des alentours montre la tour au centre de la place, même quand la flèche recouvre le point de voyage.

Les [dessins personnalisés dans Godot](https://docs.godotengine.org/en/stable/tutorials/2d/custom_drawing_in_2d.html) ont servi à séparer les voies en mètres du cadre et des indications en pixels. Les segments changent de position avec la carte. Leur dessin est recalculé après changement d’échelle ou d’itinéraire. Le [filtre de souris des contrôles](https://docs.godotengine.org/en/stable/classes/class_control.html) laisse la main à la caméra. Le [traitement des entrées](https://docs.godotengine.org/en/stable/tutorials/inputs/inputevent.html) permet de réserver les commandes de jeu au déplacement et de garder celles des onglets dans les menus.

Reproduire les [vérifications dans l’export Windows](essais.md#version-windows-034) avec `--controle --marche --secteurs --plans`. Les vues de la mini-carte sont enregistrées dans le dossier du contrôle, à part des captures de la promenade.

## Reprises de la promenade 0.3.5

La [fiche de revue](revue.md#finitions-après-livraison) relie les changements aux lieux. Utiliser Blender 4.5, Python avec les dépendances du plateau et le [lien vers Agent Toolkit](../../PROJECT_TOOLKIT.md). Travailler dans une copie si les scènes éditables ont reçu des retouches manuelles. Les instructions ci-dessous régénèrent les scènes à partir des recettes.

```text
python -B outils/plateau/terrain.py
python -B outils/plateau/ouvrages.py
python -B outils/plateau/rocailles.py
blender -b --factory-startup -t 2 -noaudio --disable-autoexec --python-exit-code 1 --python outils/plateau/ouvrages_blender.py
blender -b --factory-startup -t 2 -noaudio --disable-autoexec --python-exit-code 1 --python outils/plateau/rocailles_blender.py
blender -b --factory-startup -t 2 -noaudio --disable-autoexec --python-exit-code 1 --python outils/plateau/dalhari_blender.py
blender -b --factory-startup -t 2 -noaudio --disable-autoexec --python-exit-code 1 --python outils/plateau/terrasses_blender.py
blender -b --factory-startup -t 2 -noaudio --disable-autoexec --python-exit-code 1 --python outils/plateau/bati_blender.py -- --banque monuments --banque verrieres --banque ville --banque confins
python -B outils/plateau/bati.py
python -B outils/plateau/flore.py
python -B outils/plateau/ombres_futaie.py
python -B outils/plateau/bati_controle.py
python -B outils/plateau/bati_geometrie.py
python -B outils/plateau/controle.py
python -B outils/plateau/flore_controle.py --toits
python -B outils/plateau/ombres_futaie.py --verifier
python -B outils/horunka/ressources.py
```

Le réglage du cadran et la bordure du district est sont dans les matériaux. La géométrie des 28 ouvrages a été recalculée séparément, les douze GLB résultants sont identiques à ceux conservés. Les dessins des jetées, les lits de terrain hors de Rēzeru et les réservations des voies restent ceux de la livraison précédente. Voir les [contrôles Windows](essais.md#version-windows-035) et les [méthodes consultées](../horunka/rendu.md#du-témoin-aux-dix-huit-reprises-du-plateau--28-décembre-2026).
