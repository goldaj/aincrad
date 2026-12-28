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

Le contrôle de la géométrie exportée a isolé les triangles dont l’attribut `TEXCOORD_1.x` vaut 46 (feuille) ou 47 (pétale) dans `herbier.glb` et `modeles.glb`. Sur les 215 632 et 6 340 triangles de ces surfaces respectivement, en regroupant les sommets de coordonnées identiques au sein de chaque maillage, chaque arête est présente deux fois, en sens opposé. Cette vérification exclut un simple panneau rectangulaire ouvert dans ces modèles. Elle ne suffit pas à valider un niveau de détail importé ou une transition animée. Comparer aussi `foret_ouest`, `sentier_nord`, `lisiere_est`, `sous_bois` et `au_pied`.

## Marche à hauteur d’œil

Le test principal parcourt la place, le passage sous la glycine, le sous-bois et l’approche du chêne oriental. Exécuter dans le dossier du jeu Windows.

```powershell
.\Horunka.exe --xr-mode off --disable-vsync --resolution 1920x1080 --audio-driver Dummy -- --controle --marche --court
```

Le [scénario](../../jeu/controle.gd) marche quatre fois quatre secondes avec la commande avant. Le personnage utilise la capsule, les pentes et la gravité du jeu, sans animation de caméra enregistrée. Départ après chargement local, œil à 1,67 m sur le plat, vitesse stabilisée à 3,32 m/s, plafond de 60 images/s. Les premières 350 ms de chaque marche servent à accélérer. Les photos de fin d’étape et le test F9 sont hors mesure. Retirer `--court` et ajouter `--secteurs` pour inclure aussi les [épreuves de charge](secteurs.md). Lire `mesures.marche` et `mesures.f9` dans `resultat.json`.

La physique fonctionne à 90 Hz. [L’interpolation de Godot](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/physics_interpolation_introduction.html) et le [suivi manuel d’une caméra](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/advanced_physics_interpolation.html) ont guidé [l’affichage de la vue](../../jeu/marche.gd). Le corps conserve sa position simulée. La translation à l’écran suit la fraction de pas écoulée. La souris reste immédiate et la pose OpenXR suit le casque. Réinitialiser la position précédente à chaque arrivée instantanée.

L’écart mesuré en mm est la différence absolue entre l’avancée horizontale projetée sur le trajet et l’avancée attendue à vitesse constante pour la durée simulée, fraction du pas incluse. Le calcul porte aussi sur le corps brut pour comparaison. La pente contribue à l’écart. Sur ces quatre lignes, le test avec rendu exige moins de 3 mm au 95ᵉ percentile, aucune collision intempestive, le contact au sol et le secteur sous les pieds. Il ne valide ni le confort en casque ni les irrégularités du temps d’affichage.

| Trajet | Avant interpolation, œil P95 | Après, œil P95 | Après, temps d’image P95 |
|---|---:|---:|---:|
| Place | 18,50 mm | 0,052 mm | 17,73 ms |
| Treille | 23,06 mm | 0,036 mm | 20,58 ms |
| Sous-bois | 26,97 mm | 0,966 mm | 20,40 ms |
| Racines | 18,67 mm | 0,354 mm | 18,21 ms |

Relevé de développement sous Vulkan, GTX 1070, Équilibré à 1 920 × 1 080, le 27 décembre 2026, avant la dernière reprise de la glycine. Sur 52,11 m, aucun secteur absent au pied de la caméra, rattrapage, choc ou perte de contact relevé. Les vues `chene_est` et `chene_retour` regardent les deux côtés du même arbre. Compléter avec `charme_ouest`, `hetre_bois`, `erable`, `pommier`, `racines_village`, `sous_glycine`, `tronc_bois`, `massif_roseraie`, `pied_enclume`, `mauves` et `mousse`.

### Capturer pendant la promenade

[Les règles de concurrence du moteur](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html), [la gestion d’un fil de travail](https://docs.godotengine.org/en/stable/tutorials/performance/using_multiple_threads.html) et [l’écriture d’une Image](https://docs.godotengine.org/en/stable/classes/class_image.html) séparent l’extraction de la compression dans [le jeu](../../jeu/horunka.gd). La copie du tampon et le relevé de la pose restent sur le fil principal. Un seul PNG est encodé et écrit à la fois, puis le jeu journalise le résultat. Une nouvelle pression pendant l’écriture est ignorée. La fermeture attend la fin de l’écriture déjà lancée.

Le contrôle déclenche deux F9 consécutifs pendant un déplacement distinct, vérifie un seul PNG, sa relecture à la résolution de la fenêtre et la progression du joueur. Sur le même essai, la copie a coûté 25,04 ms et la fin d’écriture a été constatée au bout de 677 ms. Le personnage a continué sur 2,38 m pendant la séquence de test. La copie peut encore coûter une image ou davantage, surtout à haute résolution.

## Comparer deux PC depuis la distribution

Les trois lanceurs de la [promenade 0.3.4](../plateau/README.md) appellent les mêmes quatre trajets à Horunka avec le rendu Forward+ du jeu. L’ouverture normale du jeu commence sur la place de la Cité du Départ. La version témoin 0.2.0 comporte deux lanceurs, sous les noms `Horunka-Mesure-Equilibre.cmd` et `Horunka-Mesure-Ultra.cmd`. L’exécutable inclut le parcours. La comparaison ne demande ni Blender ni Godot ni accès à GitHub.

1. Décompresser la même version sur les deux postes. Lancer `Aincrad-Mesure-Equilibre.cmd` une première fois pour la préparation du pilote puis conserver deux ou trois passages comparables. Laisser la fenêtre au premier plan. La touche **Échap** arrête le test.
2. Sur le PC destiné à l’Ultra, lancer `Aincrad-Mesure-Ultra.cmd`. Le profil de la visite reste enregistré séparément. Pour juger la qualité graphique, ouvrir ensuite `Aincrad.exe` et visiter les mêmes lieux à la résolution de l’écran.
3. `Aincrad-Mesure-Max.cmd` reprend les quatre marches sur la machine prévue pour ce profil expérimental. [Lire les deux distances](../atelier/portees-de-rendu.md#lire-les-mesures-avec-les-deux-distances) dans le rapport. Prévoir une charge mémoire très élevée dès l’ouverture.
4. Le [rapport local](https://docs.godotengine.org/en/stable/classes/class_os.html#class-os-method-shell-open) `promenade.txt` s’ouvre en fin de parcours lancé par raccourci. Il reste avec `resultat.json` dans le sous-dossier de session sous `%APPDATA%\Aincrad\Horunka\controle`. Les résultats incluent la version, les modèles de processeur et de carte graphique, le rendu, l’échelle de la scène, le champ de vision, l’anticrénelage et les conditions du test. Aucun envoi réseau.

Les [arguments du moteur](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) demandent une fenêtre de 1 920 × 1 080, sans synchronisation verticale ni plafond de cadence. Le chemin de rendu de la promenade reste celui du profil choisi. Équilibré à 100 % et Ultra à 120 % rendent respectivement 1 920 × 1 080 et 2 304 × 1 296 si la fenêtre demandée est disponible. Tester la même configuration sur deux machines avant d’interpréter l’écart entre profils. Cette fenêtre sert au banc, elle ne limite pas la résolution de jeu.

Pour lancer par exemple un passage en Équilibré sans ouvrir de document à la fin, utiliser la ligne suivante depuis le dossier décompressé.

```powershell
.\Aincrad.exe --rendering-method forward_plus --xr-mode off --disable-vsync --windowed --resolution 1920x1080 --audio-driver Dummy -- --controle --mesure=2
```

Le paramètre `--mesure` accepte un profil de 0 à 5 dans la promenade du plateau, avec Max en 5. Le témoin 0.2.0 s’arrête à 4. Le test démarre avec des options indépendantes et ne prend aucune photo. Chaque étape attend les secteurs, laisse passer 24 images, puis mesure après l’accélération de la marche. Le [temps d’image](https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html) est mesuré entre deux rendus, les temps GPU sont ceux du viewport et le [compteur vidéo](https://docs.godotengine.org/en/stable/classes/class_performance.html#class-performance-constant-render-video-mem-used) est lu en fin d’étape. Les P95 et P99 sur quelques secondes sont des indices de saccades, sensibles aux applications en parallèle. Distinguer une première ouverture, un chargement de secteur et une promenade stabilisée. La GTX 1070 disponible sert à éprouver les profils inférieurs jusqu’à Équilibré. Elle ne sert pas à fixer la qualité Ultra.

### Mesures de l’exécutable 0.2.0

Deux passages le 27 décembre 2026 sur un i5-6600K et une GTX 1070. Profil Équilibré, rendu Forward+ Vulkan à 1 920 × 1 080, 100 %, MSAA 2×, horizon de 750 m et angle vertical de 68°. Le processus a tourné avec une priorité réduite, sur deux cœurs et un bureau privé avec audio factice. La deuxième exécution emploie un répertoire de données de jeu vierge. Le cache du pilote et celui du système restent communs.

| Tronçon | Cadence en i/s | P95 par image | P99 par image | Cadence au premier lancement dans un dossier vierge |
|---|---:|---:|---:|---:|
| Place | 66,3 | 17,15 ms | 17,76 ms | 66,5 i/s |
| Glycine | 60,9 | 20,34 ms | 21,07 ms | 60,2 i/s |
| Sous-bois | 55,9 | 18,85 ms | 19,21 ms | 55,8 i/s |
| Racines | 77,2 | 13,78 ms | 13,90 ms | 76,6 i/s |

Les deux parcours se sont terminés avec 19 contrôles réussis, sans choc et sans secteur manquant sous les pieds. Les temps dépassent ponctuellement les 16,67 ms correspondant à 60 images/s. Le résultat ne prédit ni la cadence en plein écran sur une dalle de résolution supérieure ni celle de l’Ultra sur un autre PC. Le profil Ultra reste à mesurer sur le matériel prévu.

### Changement de modèle et visibilité

- Le [relais des petits végétaux](../../jeu/rendu/vent.gdshaderinc) garde une silhouette à pleine taille pendant le changement. Deux transitions simultanées réduisaient la plante à mi-hauteur. Contrôler `fourre_approche`, `fourre_relais` puis `fourre_proche` en s’avançant au bord des blés. La vérification a porté sur 13 arrêts de 8,30 à 1,80 m à l’horizontale du même pied.
- Les [brins proches](../../jeu/rendu/prairie.gd) couvrent les carrés pouvant contribuer à l’image depuis une position quelconque du mètre carré de la caméra. Leurs positions et orientations absolues restent identiques. En Équilibré, 837 carrés candidats au lieu de 1 620 avant élimination par la caméra. En Ultra, 5 869 au lieu de 7 956. Aucun changement de densité ni de rayon. Le contrôle `herbe_continue` examine les cinq enveloppes sur les lots construits.
- Les [rameaux des cimes](../../jeu/rendu/frondaison.gd) ont chacun une sphère qui contient les deux niveaux de détail. Les [plans du champ de vision](https://docs.godotengine.org/en/stable/classes/class_camera3d.html#class-camera3d-method-get-frustum) servent à [écarter une sphère entièrement hors champ](https://learnopengl.com/Guest-Articles/2021/Scene/Frustum-Culling), avec une marge de 47,8 cm pour la translation, 35,8 cm pour le vent et une marge proportionnelle à la distance pour 5,73° de rotation. Un changement de champ ou de taille de fenêtre force un nouveau calcul. Les ombres des cimes restent indépendantes de ce filtrage. En VR, l’ensemble à proximité de la tête est conservé dans toutes les directions.
- Épreuve sur la GTX 1070, Équilibré, point de vue `bois` à 1 920 × 1 080. Sur trois séries alternées de 38 images, 166 rameaux détaillés présentés au moteur sur 534, 54,1 puis 53,5 i/s avec filtrage, 50,0 i/s sans. Le gain varie selon l’orientation. Sur la place, les 70 rameaux du test restaient dans le volume utile.
- Comparaison de la sortie RVB en conditions quasi fixes, vent coupé et temps du moteur fortement ralenti, avant, après, puis retour au témoin. Six cadrages de 1 440 × 810 identiques au pixel près. Sur vingt variantes de 1 280 × 720, demi-tours, regards vers les cimes, champs de 55°, 68° et 94°, déplacements latéraux de 46,7 cm, l’écart maximal est d’une unité sur 255 par canal, comme entre témoins. Sur dix comparaisons du découpage de l’herbe à 1 344 × 756, l’écart maximal est de deux unités, également observé entre témoins. Ces tests portent sur le profil 2 et les vues examinées.
- Les essais de [coût GPU](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html) ont isolé les ombres et [l’occlusion ambiante](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html#screen-space-ambient-occlusion-ssao). Le réglage moyen du moteur utilise déjà la demi-résolution. Passer au réglage minimal a rapporté moins d’une milliseconde sur les deux vues étudiées. Conserver le réglage visuel d’Équilibré.
