# Verre local opt-in — prototype R&D, non intégré

## Hypothèse et contrat

Une décoration optique locale (par ex. une lentille ou une lanterne) peut avoir
une seule primitive mêlant VITRE=6 et des matériaux opaques codés dans UV2.x.
Ce projet isolé ne change ni le shader actuel ni les fenêtres ni les recettes
existantes. La couche 6 est attestée par `outils/horunka/maillage.py` du dépôt
et le shader `jeu/plateau/interieurs_001.gdshader` (blob
`e6ae981b4859bea3fb297c0dcb663bd853258b4a`, lecture de la révision témoin
`9c3ffe8a8cca35ab9cbdca16475c86dd469fdf21` communiquée par le reviewer).
Le numéro est toujours explicite. L'outil ne déduit pas la nature du verre.

Exemple de déclaration du **producteur** pour une nouvelle série locale :

```json
{"series":{"SerieOpticalFixture_0":[[0,0,0,0]]},"verre_local":[{"schema":"local-glass-split/1","scope":"local-decoration","mesh_name":"SerieOpticalFixture_0","layer":6}]}
```

La référence doit exister exactement dans le plan de séries et dans le GLB,
être unique et explicitement classée décoration. La liste de noms
architecturaux (Croisee, Fenetre, Window, Huis, Appuis) est un garde-fou
supplémentaire, pas une classification automatique suffisante. Le futur
adaptateur doit vérifier l'origine de la série et ne jamais proposer un
opt-in pour les murs, fenêtres ni colliders. Pas de règle globale par couche.
Ancien plan sans champ : les octets GLB sont retournés intacts ; helper natif
retourne le même objet Resource, sans mutation ni ajout de matériaux.

## Deux stratégies mesurées

1. `glass_partition.gd` : helper ArrayMesh expérimental, indexés rigides ;
   duplique les tableaux attributaires sans compacter, sépare les triples
   d'indices de chaque surface, préserve leurs valeurs et ordre. Réversibilité
   par tableau d'assignation. Contrôle bit-identique des tableaux lus après
   création ; refus si changement, LOD/blend/skin ou couche non entière/mixte.
   55 contrôles headless réussis sur fixtures, normales non axiales comprises.
   **Refus du vrai témoin E69** : import compressé UV2 non entier ; import sans
   compression UV2 entier mais réencodage ArrayMesh change au moins un tableau.
   Ne pas utiliser cette stratégie en production en l'état.
2. `split_glb.py` : **préférée**, partition source en stricte float32 entière ;
   aucune tolérance approximative. Tout triangle à code mixte, absent, non fini
   ou near-integer refusé. Ne modifie que les primitives ciblées et ajoute
   bufferViews/accessors d'indices. Préfixe BIN original identique, anciennes
   vues/accessors, nœuds, positions et tous autres attributs intacts. Matériaux
   A identiques aux originaux. Les indices source se reconstruisent à l'ordre
   exact depuis l'assignation. Pas de remplacement ni écrasement du fichier.
   11 tests Python, plusieurs sous-cas adversariaux dont 5.999999 et 6.000001.

Sur E00069 V6 (lecture seule, non canonique), GLB source SHA256
`04ff36f487b88d876f2850aa3fdab1c17d41323f087cb716f29e40c66bc8d669`, mesh
`SerieVestiaire69_0` (la lanterne seule est VITRE dans ce lot), codes exacts
2/6/9/21/42 : 14 424 triangles opaques + 384 verre, 14 808 total. Sortie
expérimentale SHA256 `7d8320bdabe82b70e5037b07834207d9700bbfd5ff5390859e20f7699fd94832`.
Original 9 550 320 octets ; sortie 9 639 640 (+89 320, 0,935%). BIN initial
9 518 220 octets préservés (SHA256 `3a60e73e5a2b385bcd77bac789b5970961cbc423a4e2f69c4f557e480b43e19d`).

Godot 4.8 headless : import normal compactant les vertices (30 300 → 29 436 +
864), UV2.x compressé (2 → 1,998900890 ; 6 → 5,999266148 ; etc.). Le
multiensemble de triangles orientés avec tous les attributs natifs **échoue**
à la parité exacte : 14 808 éléments non appariés de chaque côté. Ne pas
arrondir ces codes : ils viennent d'une quantification dépendante du lot.
En revanche, avec `GLTFDocument.IMPORT_FLAG_FORCE_DISABLE_MESH_COMPRESSION`
(flag64, testé en banc uniquement), multiensemble exact 14 808/14 808 :
POSITION/NORMAL/TANGENT/COLOR/UV0/UV2, orientation cyclique préservée,
transformation du nœud identique, 2 surfaces au lieu d'une. Ni la réindexation
native ni les valeurs comprimées anciennes ne sont présentées comme égales.

Buffers sérialisés natifs du **seul lot** mesuré :
- défaut : vertex 363 600, attributs 363 600, indices 88 848 octets = 816 048,
  mêmes tailles dans A split mais valeurs différentes, refus ;
- non compressé : vertex 606 000, attributs 606 000, indices 88 848 = 1 300 848,
  mêmes tailles dans A split et tous triangles exacts ; surcoût vs compact
  484 800 octets (+59,4%), hors overhead matériels/objets, **pas RSS**.
- import du fichier de test entier (origin/split) : 134,8/84,8 ms par défaut,
  112,9/90,0 ms non compressé, un seul run, pas de conclusion performance.

L'option 64 doit concerner uniquement les nouveaux décors explicitement
opt-in (par ex. export d'une banque distincte par décor, ou import secondaire
local sélectionné après vérification ; extraction et coût mémoire restent à
mesurer). Elle NE DOIT PAS être appliquée aux anciens GLB ni à tout le monde.
Le banc source a importé le fichier entier pour comparaison ; il n'est pas
une proposition d'activation globale. Une intégration future doit lier hash
GLB/plan/partition et indices de surface, vérifier parité après import réel,
valider compatibilité montage/série et absence de material_override global.

## A/B graphique à faire **plus tard**

`make_preview.gd` fabrique deux mini-scènes exactes, mêmes nœuds/positions,
indices, caméra et matériau opaque, vrai arrière-plan vert/violet à z=-0.22
contre surface à z=0. A laisse shader opaque sur les deux surfaces ; B
applique `glass_local.gdshader` en ShaderMaterial uniquement au verre.
Alpha frontal 0,18, bord 0,72, Fresnel puissance 5, tint propre; pas de
réfraction physique ni lecture écran. Source shader local non natif et
matériau simple, pas parité atlas/éclairage du jeu revendiquée.
Le moteur headless a sauvegardé et rechargé les deux scènes, confirmé les
2 surfaces et les nœuds d'arrière-plan. **Aucune image rendue ici**. L'alpha
visuellement visible n'est donc pas établi. Le tri d'objets transparents,
intersections de plusieurs verres et les ombres restent des limites;
`cull_back` ne suffit pas pour garantir un volume réfractif. Aucun prétexte
pour modifier les fenêtres ou valider la maison L0005.

Commandes reproductibles (aucun GPU pour les trois premières) :

```
python -B -m unittest -v test_split_glb.py
godot --headless --path . --script test_glass.gd
godot --headless --path . --script make_preview.gd
# FUTUR contrôle graphique autorisé : même caméra, même viewport, A et B.
# godot --path . preview_A.tscn
# godot --path . preview_B.tscn
```

Comparer A et B sous les mêmes réglages ; vérifier objet derrière réellement
visible uniquement en B et opaque gauche inchangé, puis vérifier un décor
optique cloné séparément, shaders natifs, poses, retour E et QA renforcée.
Aucun changement moteur ou recette propriétaire, aucune fusion main.

## Micro-banque indépendante, ajout expérimental

`extract_local_bank.py` prouve qu'il est possible d'isoler le décor avant de
choisir l'import sans compression : un seul nœud racine rigide, sans texture,
ni extension, ni parent, ni skin. Les ressources et 6 bufferViews utilisées
sont copiées octet pour octet et contrôlées par SHA, les indices d'accessors
sont remappés sans toucher les données, le matériau original est identique.
Les textures, parents, skins et nœuds multiples sont refusés explicitement :
ce n'est pas un extracteur GLB universel. 7 tests supplémentaires (18 Python
au total). Les fenêtres restent hors opt-in. E69 témoin exact uniquement en
copie de test : banque originale isolée 1 544 816 octets (SHA256
`bb2c4cd39eeb38fc551c22cd2d98a4452f67a013b4c6aeab290f1511f1fe7c72`),
banque A partitionnée 1 634 124 octets (SHA256
`eddd6e149042b8f8dced15ac3baa15c75e5cb503e1d2cc76de5ba6b07adefcde`).
La banque A seule peut être importée sans compression, sans changer l'import
du reste du bâtiment. Comparée à la source entière : 14 808/14 808 tuples
orientés et transform exacts sous flag64, défaut toujours refusé. Temps
import du fichier entier/banque isolée (un run headless) : 118,5/11,1 ms sous
flag64, 124,2/12,3 ms défaut. Aucun asset E69 livré dans ce prototype.
L'installation réelle doit remplacer seulement les instances du décor choisi,
assurer que la ressource/source originale de ce décor n'est pas simultanément
affichée ni comptée en mémoire, et conserver les positions du plan. Ce hook,
la liaison shader B post-import par reçu vérifié et la mesure mémoire totale
restent à réaliser sur une branche moteur expérimentale distincte.

Runner court future revue graphique : `capture_ab.gd` crée son propre
SubViewport 640×360, attend 4 frames par mode, écrit images A/B + SHA et
échantillons au même cadrage. Il n'effectue aucune action clavier, aucun son.
L'appel headless/dummy est refusé avec code 3 (test confirmé). **Ne pas lancer
sur le poste pendant un autre QA**, réserver un créneau et un contexte
graphique autorisé, audio Dummy. Exemple à exécuter uniquement alors :
`godot --path . --audio-driver Dummy --script capture_ab.gd -- --out=<nouveau-dossier-absolu>`.
Aucun contrôle automatique ne certifie les pixels ; vérifier les zones
rouges opaques et deux couleurs derrière verre, comparer visuellement les PNG.
