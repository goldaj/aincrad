# Rejouer les mêmes prises de vue

[Guide du jeu](README.md) · [Fabrication](fabrication.md) · [Contrôles du jeu exporté](essais.md) · [Décisions visuelles](rendu.md)

Le [banc de comparaison](../../outils/horunka/comparer.gd) construit le décor Godot à partir des ressources du projet. Il applique les profils PC du jeu sans lire les réglages du joueur. Les mêmes poses servent aux images puis aux mesures. Le parcours du joueur, les menus, la sauvegarde, le son et la réalité virtuelle se vérifient séparément avec `--controle` sur l’exécutable.

Pour reconstruire les placements Blender, vérifier les ressources, produire des mesures comparables ou préparer le ZIP, configurer la [version 3D d’Agent Toolkit](../../PROJECT_TOOLKIT.md#scènes-3d). Le jeu et les contrôles de l’exécutable sont autonomes.

## Depuis la racine du dépôt

Installer l’éditeur Godot 4.8 et renseigner le chemin de son exécutable. Python 3.11 suffit au contrôle des ressources. Les textures et les maillages sont déjà versionnés. Un premier import reconstruit uniquement le cache Godot. Employer un nouveau nom de dossier à chaque série pour préserver les témoins.

```powershell
$godot = 'godot'
$dossier = 'D:\Codex\tmp\horunka-essai-01'
$script = (Resolve-Path outils/horunka/comparer.gd).Path
& $godot --headless --path jeu --xr-mode off --import
python -B outils/horunka/ressources.py
$base = @('--path','jeu','--rendering-method','forward_plus','--xr-mode','off','--audio-driver','Dummy','--disable-vsync','--resolution','1920x1080','--script',$script,'--')
$serie = @('--vues=place,bois,ble,vol','--profils=2,4','--fov=68')
& $godot @base @serie "--sortie=$dossier\images"
& $godot @base @serie "--sortie=$dossier\temps" --images=120
```

Le moteur doit pouvoir dessiner sur le GPU pour les deux dernières commandes. Les vues se rendent dans une fenêtre sans prise de contrôle du pointeur. Le pilote audio factice laisse la sortie audio disponible. La charge graphique peut rester importante. Attendre la fin de chaque essai avant de comparer au suivant. Le script s’arrête avec un code non nul si le dossier existe, si une vue manque ou si l’enregistrement échoue.

## Relire le résultat

- **Photographies**. Avec `--images=0`, valeur par défaut, laisser passer 12 images, ou 40 en Ultra pour laisser converger les rebonds de lumière, puis écrire un PNG par vue. `2-place.png` et `4-place.png` partagent le même point de vue. Les nuages, les herbes, l’eau et le temps de préparation des shaders peuvent modifier les pixels entre deux exécutions.
- **Temps de rendu**. Pour chaque vue, attendre 24 images ou 40 en Ultra, puis effectuer le déplacement latéral prescrit pendant 10 à 3 600 images. La synchronisation verticale et le plafond du profil sont coupés pendant ce relevé. L’écriture du fichier et le coût de la prise de vue sont exclus. Un passage froid aide à repérer les compilations. Refaire une passe sur le cache constitué pour juger la fluidité stable.
- **Sortie**. Chaque `mesures.jsonl` contient un objet par pose et profil. Le champ `stabilisation` indique le nombre d’images écartées avant la prise de vue ou la mesure. Vérifier la taille de fenêtre réellement obtenue, l’échelle de rendu et les options, le GPU et la version du moteur. Les intervalles P50 et P95 incluent l’exécution de la scène. Les mesures CPU et GPU du viewport, en millisecondes, peuvent se recouvrir. Les appels, primitives et mébioctets de mémoire vidéo sont des compteurs du moteur pris après le préchauffage. Les primitives comprennent les passes auxiliaires.
- **Interprétation**. Garder la même résolution, le même angle, les mêmes poses, le même pilote et la même charge de fond. À 60 images/s le budget est de 16,67 ms par image. Signaler les lieux qui dépassent ce budget, les changements de niveau de détail et les problèmes visuels restants. Une moyenne ne suffit pas à valider un casque.

Le [catalogue](../../outils/horunka/vues.json) utilise `[x, hauteur, z, cible_x, cible_hauteur, cible_z]`. Les deux hauteurs sont relatives au terrain échantillonné séparément à chaque extrémité. Toutes les valeurs sont en mètres. Utiliser `--vues=tout` ou une liste de noms séparés par des virgules. Le réglage `--serie=chemin_absolu.json` accepte un autre catalogue, y compris privé. `--fov` va de 55 à 110 degrés. Sa valeur par défaut est celle d’une installation neuve, 68° depuis la 0.2. Conserver explicitement 77° pour reprendre les anciens essais. Les profils 0 à 4 suivent le menu du jeu.

La commande de contrôle des [sources extérieures](../../outils/horunka/ressources.py) relit les fichiers et leurs empreintes SHA-256 hors ligne, vérifie les avis de licence et les fichiers d’import. Le même contrôle est lancé par `livrer.py` pour écrire `Licences/PolyHaven.txt`. Le contrôle de provenance s’effectue lors de la sélection des ressources [Poly Haven sous CC0](https://polyhaven.com/license). Les notices de modèle indiquent les artistes, l’URL, les fichiers et les empreintes des données reçues. La documentation technique consultée couvre les [options en ligne de commande](https://docs.godotengine.org/en/4.8/tutorials/editor/command_line_tutorial.html) et les [compteurs du rendu](https://docs.godotengine.org/en/4.8/classes/class_renderingserver.html).

## Coût du profil de départ · itération du 27 décembre 2026

Comparer le décor du commit `3a3d210` à sa révision de visibilité, de filtrage et d’ombres, avant les retouches de campagne. Profil 2 PC, Godot 4.8, Vulkan Forward+, GTX 1070, angle 68°, 1 920 × 1 080 natif, MSAA 2×, horizon 750 m. Les 75 images mesurées sur chaque vue suivent 24 images de stabilisation. La fenêtre de 3 840 × 1 973 utilise le mode automatique, une échelle de 55 % et FSR 1, avec 90 images mesurées. Les tirets marquent les poses sans mesure à cette taille.

| Vue | Avant, i/s | Après, i/s | Avant P95, ms | Après P95, ms | Grande fenêtre, i/s | Grande fenêtre P95, ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Place | 56,8 | 73,7 | 19,50 | 15,03 | 59,9 | 18,53 |
| Bois | 44,8 | 83,8 | 24,05 | 13,45 | 65,2 | 16,47 |
| Blés | 59,8 | 65,7 | 18,49 | 16,62 | 52,2 | 21,21 |
| Porche | 73,1 | 103,6 | 15,27 | 11,26 | 77,8 | 14,50 |
| Draps | 43,2 | 93,2 | 24,79 | 12,01 | 72,2 | 15,28 |
| Vol | 53,9 | 100,7 | 20,34 | 11,35 | — | — |
| Sphère | 63,4 | 74,5 | 17,59 | 14,58 | — | — |
| Arche | 64,0 | 78,9 | 17,25 | 14,13 | — | — |

Dans le survol, le simple resserrement des volumes visibles atteint déjà 90,3 i/s. Les appels derrière l’auberge passent de 1 312 à 529 avec l’ensemble des réglages. Le blé, le sous-bois et la proximité des murs sollicitent des calculs différents. Les passes brèves sont sensibles à la température et à l’activité des autres applications. La mesure en grande fenêtre dépasse souvent le budget de 16,67 ms. Conserver l’option d’alléger la végétation et vérifier la fluidité sur une vraie marche. Voir les [paramètres retenus](rendu.md#ce-que-calcule-le-profil-de-départ).

### Détail des épis

Après la modélisation des glumes, la même vue `ble` coûte 17,29 ms GPU, 55,6 i/s avec les ombres des tiges proches. À profil 2, conserver l’ombrage des volumes environnants et réserver la projection par épi aux profils d’ombres 3 et 4 ramène la mesure à 15,67 ms GPU pour 61,6 i/s et un P95 de 17,83 ms sur 90 images. Au ras des épis, le P95 atteint encore 21,55 ms. Le profil Ultra conserve les tiges à forte densité et leurs ombres. En regardant vers les maisons à travers les épis, son compteur dépasse 12 millions de primitives en incluant les passes d’ombre.

### Contre-épreuve après la RC1 · feuillage et mousse

Le [jeu de poses](../../outils/horunka/vues.json) ajoute une canopée au sud (`canopee`), un chêne en altitude (`limbe`), les massifs de la place (`lupins`), le dessous de la treille (`glycine_basse`), l’arbuste du champ (`fourre`), la peau du gros rocher (`lichen`), le départ des racines (`souche`) et l’arche en altitude (`ramure_ilot`). Pour reproduire le grossissement des captures de la visite, passer `--fov=55`. Le banc règle la lumière du profil. Les [essais libres](essais.md) permettent d’observer également le soir. Une capture de test reproduit la pose et le champ du regard. L’animation de la végétation continue pendant le changement de point.

Sur la GTX 1070 à 1 920 × 1 080 en Équilibré, champ vertical de 68°, après stabilisation et sans écriture de captures, la première version en volume donne 45,2 images/s sur la place. La simplification automatique des maillages seule donne 46,4 images/s. Une expérience consistant à masquer les massifs place le maximum de ce gain à environ 9 images/s sur la même vue. Le second maillage des tiges, leurs plages ajustées et l’allègement du calcul de matière à distance donnent 56,7 images/s. Sur la vue `bois`, limiter les rameaux qui participent à l’ombre donne 48,7 images/s contre 45,3 en gardant toute l’ombre. Le niveau maximal garde tous ces rameaux. Ces mesures brèves orientent le travail sur les deux vues. Elles précèdent le découpage en secteurs et ne garantissent pas la cadence d’une promenade.

Le contrôle de la géométrie exportée a isolé les triangles dont l’attribut `TEXCOORD_1.x` vaut 46 (feuille) ou 47 (pétale) dans `herbier.glb`. Sur les 216 712 triangles de ces surfaces, en regroupant les sommets de coordonnées identiques au sein de chaque maillage, chaque arête est présente deux fois, en sens opposé. Cette vérification exclut un simple panneau rectangulaire ouvert dans ces modèles. Elle ne suffit pas à valider un niveau de détail importé ou une transition animée. Comparer aussi `foret_ouest`, `sentier_nord`, `lisiere_est`, `sous_bois` et `au_pied`.
