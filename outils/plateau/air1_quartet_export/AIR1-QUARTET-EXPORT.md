# AIR1 quartet — export Linux autonome, hors production

Godot 4.8 stable officiel Linux (6b1d9928d), quatre sources E3/4/16/404 restaurées exactement depuis AD01 portable outer-xz avant export. Le microhost distribué contient AIR1, plans, variantes préimportées GLB de secours; aucune source .glb brute en runtime, aucun Blender/Python chez joueur, aucun réseau. Les outils de préparation sont disponibles dans les prototypes AIR1/AD01 et STOCKAGE-PANEL-12.md. Aucun remplacement production ni rendu graphique.

## Reproduction

Restaurer le quartet AD01 portable outer-xz, vérifier chacune des quatre empreintes AIR1 (quartet-restore.json), copier recettes restaurées sous art/eXXXXX.air et le manifeste air1-panel.json. Copier plans originaux exacts sous monde/interieurs_001_additions, GLB originaux sous art. Copier le loader recette_compacte_001.gd du prototype AIR1 dans plateau; ajouter main.gd, main.tscn, project.godot et export_presets.cfg de ce témoin. Avec Godot 4.8 stable et templates Linux officiels, `godot --headless --path <fixture> --import`, désactiver compression de mesh dans les .glb.import (`meshes/force_disable_compression=true`) puis réimporter; `godot --headless --path <fixture> --export-release "Linux test" <release>/quartet.x86_64`. Lancer le binaire directement avec profil XDG neuf, puis chaud; vérifier les arguments du runner dans main.gd. Pour corruption: copier le profil de test, altérer contenu du cache .scn sans toucher PCK ni source; lancer fallback et contrôler que le cache altéré reste inchangé. Le pack exporté a les `.scn` natives, remaps, et recettes AIR1 pour reconstruction. Pas de décodage AD01 dans Godot; il appartient au build/installateur, pas à l'ouverture de maison.

## Résultats

12 processus indépendants, 156/156 checks, aucun échec. PCK 19 317 548o (fallback natif complet inclus), exécutable 75 827 976o. Pic RSS enfants cumulé 261.441 Mio, pas mémoire jeu réel/VRAM. Imports 8.17s / 7.96s, export 5.47s. Cache froid construit depuis AIR1, chaud .scn dérivé, corruption bascule sur secours préimporté, sans import GLTF runtime. Chiffrages par adresse en ms internes (hors démarrage) :

|Clé|Froid|Chaud|Fallback|Cache o|
|---|---:|---:|---:|---:|
|e00003|1737.636|130.527|86.702|2592099|
|e00004|2353.217|53.354|46.640|2169578|
|e00016|1711.244|100.193|98.557|3298967|
|e00404|473.745|22.122|23.391|814967|

Reproduction autonome Linux seulement. Windows release non confirmé; ne pas mélanger temps de démarrage et temps interne. Pas preuve de fidélité shader, parcours, sauvegarde de joueur ni GPU A/B. Ce témoin ne valide aucune nouvelle maison. Aucun binaire/pack/GLB copié ici. Les sources éditables restent conservées.
