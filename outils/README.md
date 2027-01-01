# Atelier d’Aincrad

Pour les **cartes 2D des plateaux documentés**, voir [le lecteur et les tirages](../docs/cartes/README.md#choisir-un-plateau), [la fabrication des cartes et du livre](cartographie/plateaux/README.md) et [les contrôles](cartographie/plateaux/controles.md). Les dossiers `003-v1` et suivants emploient le même relevé de quartier que les deux premiers plateaux. Le 004 et le 006 ont aussi leurs séries de plans de tour.

Pour reconstruire les placements Blender, vérifier les ressources, produire des mesures comparables ou préparer le ZIP, configurer la [version 3D d’Agent Toolkit](../PROJECT_TOOLKIT.md#scènes-3d). Le jeu et les contrôles de l’exécutable sont autonomes.

Pour la **promenade du premier plateau**, le [guide de fabrication](../docs/plateau/fabrication.md) donne les commandes de [contrôle](plateau/controle.py), l’ordre de régénération et l’export des scènes Blender. Les [essais du plateau](../docs/plateau/essais.md) distinguent marche, survol, relevés, vérifications à pas fixe et mesures de fluidité. Le [bilan de couverture](../docs/plateau/fabrication.md#vérifier-les-accès-sans-oublier-les-raccords) prépare les lots de marche, de relevé et de vol et signale les parcours manquants. Le test `--controle --boulevards` mesure le mouvement du corps sur les [dix tabliers larges](../docs/plateau/essais.md#revoir-les-tabliers-des-boulevards) à chaque pas de physique. Voir aussi les outils du [bâti](../docs/plateau/bati.md#reproduction) et du [couvert végétal](../docs/plateau/flore.md#reproduire-et-vérifier).

Pour **Horunka en jeu**, voir [le guide de construction et d’essai](../docs/horunka/essais.md). Les outils de [fabrication du décor](../docs/horunka/fabrication.md) passent par Blender puis Godot. Le [conditionnement Windows](horunka/livrer.py) vérifie séparément les octets de chaque fichier et du ZIP. Python 3.11 est nécessaire pour ce dernier.

Utiliser Python 3.10 ou plus récent depuis la racine du dépôt. Les commandes de travail n’installent rien. Le contrôle croisé et les tests de l’interface utilisent aussi Node 24. Les exemples ci-dessous utilisent PowerShell. Le répertoire de travail peut être hors du dépôt.

```powershell
$travail = 'D:\Codex\tmp\aincrad-atelier'
python -B outils/aincrad.py inventaire horunka
python -B outils/aincrad.py tuiles --lieu horunka --cote 250 --marge 25
python -B outils/aincrad.py extraire --lieu horunka --cote 250 --sortie "$travail\horunka.json"
python -B outils/aincrad.py extraire --objet E22379 --cote 100 --sortie "$travail\restaurant.json"
python -B outils/aincrad.py extraire --xy 0 -5000 --cote 500 --sortie "$travail\bord.json"
```

Le dossier [001-v2](../docs/cartes/001-v2/README.md) est utilisé par défaut. Pour changer d’édition, placer `--carte chemin/edition` **avant** le nom de commande. Le descripteur [atelier.json](../docs/cartes/001-v2/atelier.json) donne la convention de stockage, les paramètres de la mosaïque et les séries de niveaux. Les dimensions du plateau viennent de `donnees/traces.json`. Les numéros E sont des adresses de ligne propres à une édition. Conserver l’édition et le commit avec chaque relevé.

Pour le [deuxième plateau](../docs/cartes/002-v1/README.md), les mêmes commandes permettent de cadrer une rue, d’extraire le sol ou d’afficher les paliers de la tour.

```powershell
$carte = 'docs/cartes/002-v1'
python -B outils/aincrad.py --carte $carte inventaire urbus
python -B outils/aincrad.py --carte $carte tuiles --lieu urbus --cote 250 --marge 25
python -B outils/aincrad.py --carte $carte extraire --lieu urbus --cote 250 --sortie "$travail\urbus.json"
```

Le [descripteur 002-v1](../docs/cartes/002-v1/atelier.json) précise les types d’emprises circulaires, la hauteur locale des raccords et le diamètre du fût. Les [pinceaux, motifs, grilles et générateur de galeries](cartographie/) sont indépendants des noms de lieux. Le [guide de fabrication](../docs/cartes/002-v1/fabrication/README.md) indique ce qui reste propre à chaque édition.

## Cadrer un lieu emblématique

Le [contrôle des références](audit/references.py) travaille en lecture seule sur le fonds privé local. Avec Python 3.10 ou plus récent et Git, fixer `$fonds` à sa racine. Remplacer la révision par celle de la dernière lecture complète ou omettre `--depuis` pour le premier passage.

```powershell
python -B outils/audit/references.py $fonds --etage 001 --depuis b3e671e
python -B outils/plateau/cadrage.py corniche_55 --fov 55 --decentrement .91 --point -848 61.9 1685.78 --point -842.685 1.63 1689.07
python -B outils/plateau/cadrage.py corniche_55 --fov 55 --decentrement .91 --plan .66941953 .40035592 61.9
python -B outils/plateau/cadrage.py panier --fov 48.275 --decentrement 1 --plan-x .362 .154 2877.514 --point 2877.514 2.056 3536.397
python -B outils/plateau/cadrage.py rue_marche --fov 56 --decentrement 1 --plan-z .60625 .07778 3525.012
python -B outils/plateau/cadrage.py rosaces --fov 51.6308 --glb jeu/art/bati-cypres.glb --modele Cypres_0 --origine 3832 -.89 3802 --couches 2 --impact .2525 .766 --impact .749 .763
python -B outils/plateau/passage_libre.py jeu/art/bati-cypres.glb Cypres_ --etape 0 25.757 --etape 23.224 25.757 --etape 23.224 -1.376 --hauteur .16 2.30 --marge .71
```

- **Fonds.** Contrôler l’intégrité de tous les secteurs et vérifier les liens directs du secteur demandé dans ses fiches d’étage et de source. Les changements depuis une révision concernent tout le fonds pour retrouver aussi les déplacements de fichier. Un écart produit une erreur. Relire les vues et vérifier les légendes sur place. L’existence d’un lien ne certifie pas l’association à l’étage. Le contrôle n’écrit ni image ni galerie.
- **Caméra.** Le [calcul](plateau/cadrage.py) lit une ligne des [positions absolues](plateau/cotes.json) ou d’une série donnée par `--serie`. Les six valeurs en mètres décrivent l’œil puis sa cible. Conserver le Y absolu pour le banc Godot avec `--altitudes=absolues`. Caler le champ vertical avec `--fov` et le rapport largeur sur hauteur avec `--format`. Valeurs initiales de 68° et 16/9. Une cible verticale ou un plan parallèle au rayon est indéterminé. Pour une vue d’architecture, reprendre `--decentrement` (fraction signée de l’inclinaison, 0 pour la perspective ordinaire et 1 pour redresser les verticales) et `--roulis` (degrés) dans les réglages de la pose.
- **Façade et contrechamp.** Avec `--plan-x U V X` ou `--plan-z U V Z`, le rayon coupe un mur vertical à une abscisse ou une profondeur choisie. U et V sont les fractions de la largeur et de la hauteur depuis la gauche et le haut. `--plan U V Y` garde le sol ou le plateau d’une table. Déterminer le plan en mètres à partir de la construction, puis reprojeter l’ancrage avec `--point`. S’il n’y a pas de mesure de profondeur, plusieurs solutions restent possibles. Depuis l’autre rue, vérifier le pied du poteau, son attache et les objets au premier plan. La toile du marché s’avance au bout d’une console tandis que les montants portent plus en arrière, sur les comptoirs.
- **Lecture.** Avec `--point`, le coin haut gauche vaut (0, 0), le bas droit (1, 1). Des valeurs hors cadre restent utiles. La projection ne tient pas compte des obstacles. Avec `--plan`, les deux premières coordonnées repèrent une position dans l’image, la dernière fixe l’altitude choisie. Plusieurs plans peuvent expliquer la même silhouette. Comparer les cotes au sol et depuis le contrechamp. Renseigner la fiche du lieu et le [contrôle de reconnaissance](../docs/plateau/revue.md#contrôle-de-reconnaissance-des-lieux-emblématiques).
- **Précision.** Sur la corniche, arrondir les coordonnées à quatre décimales décale l’intersection au sol de 34 cm, car le rayon est presque horizontal. Le calcul affiche huit décimales pour que les deux commandes ci-dessus retrouvent la même position au millimètre affiché. Cette précision numérique ne donne aucune cote supplémentaire sur l’œuvre.
- **Prise fixe.** [viser.gd](plateau/viser.gd) lit une série de huit ou neuf nombres par clé. Donner les six coordonnées, le champ vertical, le décentrement puis, au besoin, le roulis en degrés. `--controle-seul` vérifie les axes sans produire d’image. Pour la surface, la [même attente de chargement](plateau/attente_visite.gd) précède les prises fixes et celles de la visite jouable. Cette attente concerne les prises de contrôle uniquement.
- **Retrouver une surface.** `--impact U V` indique sur le maillage désigné les triangles traversés par le rayon, leur matière UV2.x, leur profondeur et la position locale. Donner `--origine X Y Z` pour un lot translaté et `--angle` pour sa rotation en degrés autour de Y, de X vers Z. Conserver l’échelle de la banque. Limiter le nombre de couches par rayon avec `--couches`. Les feuillages ajourés peuvent laisser voir les couches suivantes. Les autres modèles, le masque du matériau, le terrain et les effets optiques restent à contrôler sur la capture. L’option utilise NumPy. Le [cas des portes de l’église](../docs/plateau/bati.md#les-trois-roses-et-les-deux-tables) illustre la lecture avant et après correction.
- **Contrôler la vue en marchant.** [passage_libre.py](plateau/passage_libre.py) teste les triangles du groupe indiqué aux trois distances dans les coordonnées locales du GLB. Fournir dans l’ordre les `--etape X Z` du trajet, la `--marge` de chaque côté et les deux cotes Y de la fenêtre libre. Chaque tronçon déborde de la marge à ses extrémités. Diviser les parcours en pente en portions de hauteur homogène. Sur une banque de végétation, les feuilles ajourées comptent comme des surfaces pleines. Le code de sortie vaut 1 s’il y a intersection. Le contrôle par l’avatar reste nécessaire pour le sol, les appuis et les autres objets.

### Confronter les deux images sur le poste de travail

Le [lecteur local](plateau/rapprocher.py) rapproche chaque fichier du fonds de la capture originale en jeu, à proportion constante. Les deux cadres partagent un zoom et le point visé par la souris. **Grille commune** affiche dix subdivisions de chaque côté et un réticule synchronisé. Vérifier les marges si les proportions des deux images diffèrent. Comparer les alignements, revoir les silhouettes à taille normale et finir sur les détails agrandis. Les flèches horizontales changent de paire. Les fichiers restent à leur emplacement. La page obtenue contient des chemins locaux vers les originaux et reste privée, comme le fichier de séance et les captures de contrôle.

Créer hors des dépôts un fichier UTF-8 `seance.json` et un dossier `Vues` qui contient les captures. Un paquet de comparaison minimal s’écrit ainsi.

```json
[
  {
    "source": "AJ01-0359000",
    "capture": "Vues/Corniche-55.png",
    "titre": "La corniche des aiguilles",
    "vue": "Équilibré · 55° · couchant · à pied",
    "note": "La rive et le bois sont plus proches de l’eau. La mesure part du sentier de la corniche."
  }
]
```

```powershell
python -B outils/plateau/rapprocher.py $fonds "$seance\seance.json" "$seance\Comparaison.html"
```

Le lecteur vérifie l’empreinte du fichier source dans le catalogue et refuse une capture prise dans le répertoire des références. Les chemins relatifs des captures partent de la séance. Consigner le champ vertical, la lumière, le profil et le mode de déplacement. Vérifier également l’approche et le contrechamp. Une comparaison directe reste nécessaire après les contrôles géométriques.

Pour les cartes du projet qui portent quatre études peintes, le même lecteur accepte `--etude`. La gauche correspond au quart choisi de la planche de travail. Cette planche n’est pas une illustration de l’œuvre. Le cadre de droite contient la capture entière au même format 16/9. Aucun recadrage des fichiers sur disque. Le mode privé ci-dessus conserve ses propres vérifications du manifeste.

```powershell
python -B outils/plateau/rapprocher.py docs/cartes/004-v1/ambiances.webp "$seance\quatre.json" "$seance\Cadrages.html" --etude
```

La séance est une liste JSON. Chaque entrée donne `titre`, `quart` parmi NO, NE, SO et SE, `repere` entier unique, `image` vers un PNG local, `vue` avec la position et la lumière, `note` sur les correspondances et écarts, `lecture` et `lien` HTTPS pour le dossier de référence. Copier les images à conserver dans le dossier de la séance avant de retirer les essais. La page et ses captures restent hors du dépôt.

### Retrouver ces angles dans le jeu

[Le parcours du premier plateau](plateau/regards.json) ordonne les vues en huit chapitres. Chaque station nomme sa pose de [surface](plateau/cotes.json) ou du passage, ou s’appuie sur la pose déjà enregistrée dans sa pièce. Elle précise ses images de référence, un repère V2 et la façon de l’approcher. Un même angle peut servir à deux références, comme aux gradins. Le lecteur accepte `--visite outils/plateau/regards.json`. Ajouter alors à chaque paire du fichier de séance le champ `"station": "corniche_55"` avec l’identifiant correspondant. Pour une vue de contrôle prise depuis un autre endroit, comme `"station": "iris_55"`, ajouter aussi `"complement_de": "lame_55"` avec l’identifiant de la vue principale de la même source. Le bouton **Autres angles** rend ces paires supplémentaires visibles.

[Préparer les cadrages](plateau/preparer_regards.py) sans argument vérifie les poses et leur rattachement. Avec un répertoire neuf hors du dépôt, l’outil copie le projet sans ses caches, ajoute le [script de visite](plateau/visiter.gd) et compile les axes. L’option `--points` écrit séparément une fiche de raccord à la carte. Pour les survols, le repère au sol reste l’accès à pied. Lire la [revue du 001](../docs/plateau/revue.md#visite-des-lieux-emblématiques-du-001) pour les limites de ces rapprochements.

Pour un contrôle court, `--stations` produit le fichier qu’utilise `controle_regards.gd` sans recopier le projet. `--serie` fournit les axes aux viseurs de l’atelier, par heure, par horizon ou par passage avec `--passage 42 20`. L’exemple de la [grande salle du 001](../docs/plateau/passages.md#portes-entrelacs-et-chapelle-basse--1er-janvier-2027) montre aussi comment essayer une [banque isolée](plateau/epreuve_banques.py), vérifier sa reconstruction et contrôler les points d’appui. Ces commandes restent hors de l’interface du jeu.

Pour les [salles intérieures](../docs/plateau/essais.md#neuf-cadrages-sous-le-palais--1er-janvier-2027), la pose vient du plan de la salle. Exemple des neuf vues du souterrain, avec un dossier neuf sur D et la variable `$godot` réglée sur le moteur de l’atelier. Sur le poste partagé, conserver la réservation commune avant le lancement de Godot.

```powershell
$releve = Join-Path "D:/Codex/tmp" ("angles-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $releve | Out-Null
python -B outils/plateau/preparer_regards.py --passage 1002 0 --serie "$releve/douves.json" --points "$releve/points.json" --stations "$releve/stations.json"
$controle = (Resolve-Path outils/plateau/controle_regards.gd).Path
$circuit = ((Get-Content "$releve/douves.json" -Raw | ConvertFrom-Json).PSObject.Properties.Name) -join ","
& $godot --headless --path jeu --audio-driver Dummy --xr-mode off --fixed-fps 30 --script $controle -- --jouer --regards --regard=douves_escalier "--stations=$releve/stations.json" "--circuit=$circuit"
```

Le fichier `douves.json` s’emploie également dans [le contrôle des pièces](plateau/controle_interieurs_001.gd) avec `--lieu=douves` et `--serie=…`. Les coordonnées sont locales à la salle et le dernier nombre indique si le cadrage est en hauteur.

Exemple PowerShell avec Godot 4.8, dans une session de test aux préférences isolées. Affecter à `$godot` l’exécutable console, à `$seance` un répertoire de travail privé hors dépôt et à `$fonds` la racine du fonds existant. Partir de la racine du projet. Les dossiers de la copie et de l’export et le fichier de raccord doivent être libres.

```powershell
$copie = Join-Path $seance 'Atelier'
$jeu = Join-Path $copie 'jeu'
$windows = Join-Path $seance 'Windows'
$controle = (Resolve-Path outils/plateau/controle_regards.gd).Path
python -B outils/plateau/preparer_regards.py $copie --points "$seance\Points-001.json"
& $godot --headless --path $jeu --audio-driver Dummy --xr-mode off --import
& $godot --headless --path $jeu --audio-driver Dummy --xr-mode off --fixed-fps 60 --script $controle -- --jouer --regards
New-Item -ItemType Directory -Path $windows
& $godot --headless --path $jeu --export-release Windows "$windows\Aincrad.exe"
& ./outils/plateau/raccourcis_regards.ps1 -ProjetVisite $copie -Windows $windows
python -B outils/plateau/rapprocher.py $fonds "$seance\seance.json" "$seance\Comparaison.html" --visite outils/plateau/regards.json
```

Vérifier le succès de chaque étape. Le [contrôle](plateau/controle_regards.gd) vérifie la visée, les appuis, les numéros de salle et la restitution des commandes et préférences. Pour les prises, employer un afficheur graphique isolé, sans `--headless`, au format 16/9. Ajouter après le séparateur `--` les arguments `--circuit=rue_marche,rosaces,lame_55`, `--stabilisation=33` et `"--photos=$seance\Prises"`. Chaque PNG est préfixé par le profil effectivement lu. Les [raccourcis Windows](plateau/raccourcis_regards.ps1) visent l’emplacement local de l’exécutable et se créent après l’export. Un lancement direct avec `-- --jouer --regards --regard=rosaces` mène aux cyprès. Le démarrage ordinaire reste sur la place. Conserver la visite, les images de contrôle et la page de comparaison à part de toute livraison publique.

### Contrôler une matière

[Nuances](plateau/nuances.py) lit directement les originaux avec NumPy et Pillow. Repérer un rectangle dans les deux cadres en se servant de la grille du lecteur. Sur une grille commune de 960 × 540, donner les coins supérieur gauche et inférieur droit. Ajouter un deuxième rectangle à la suite du premier si la zone homologue a bougé dans le jeu. Pour une autre proportion, préciser `--cadre largeur hauteur`. Ignorer les marges du lecteur et les éléments étrangers au décor.

```powershell
python -B outils/plateau/nuances.py $reference $capture --zone bronze 69 185 158 246 --zone feuillage 451 138 509 196
```

Lire d’abord la référence puis le jeu. Chaque groupe donne les trois médianes RVB et l’écart type de la somme pondérée des canaux sRGB sur 255. Un métal trop uniforme ou une baie trop sombre se voient vite. Contrôler aussi les pixels les plus clairs, le dessin des reflets, la profondeur des embrasures et l’allure en mouvement. Une différence de cadrage peut faire entrer un bout de ciel ou de mur dans la mesure. Aucun score de reconnaissance ne découle de ces chiffres.

## Ouvrir un intérieur du 001

L’[atelier des intérieurs](plateau/interieurs_001_blender.py) travaille en mètres. Chaque recette nommée fournit le seuil extérieur, sa normale de sortie, la coque physique, les maillages visibles, les plans et les sources de lumière. La collection `Appuis` reste masquée dans la scène Blender. Le jeu ne lit que le répertoire des adresses à l’extérieur. Les [porches](plateau/seuils_001_blender.py) restent dans de petites banques séparées. La pièce est chargée au franchissement, puis libérée au retour. Pour ajouter un intérieur, l’inscrire dans `RECETTES`, réserver un numéro unique de 1001 à 1099 et tester les deux côtés du mur sur le plateau.

Pour des [salles reliées à un bâtiment existant](plateau/interieur_eglise.py), garder un seul lieu pour les entrées d’une même coque. `issue` fait correspondre le seuil sur la rue, sa normale, la porte dans la salle et le dégagement du joueur. `traverse` relie deux faces d’un mur quand les deux côtés existent sur le plateau. `superpose` distingue les pièces hautes sur le plan. Vérifier le retour par chaque issue et écrire le parcours dans le banc d’accès. Les cotes d’un meuble restent relatives au repère de son propre maillage. Pour décorer une table avec un second lot, appliquer le même repère aux deux.

Sur une galerie répétée, `serie` ne construit que la première forme. Réserver un nom par forme, y compris si seul le décor change. Chaque position garde son angle autour de la verticale en radians. Les occurrences partagent le maillage dans Blender et Godot. Laisser les collisions dans le repère du lieu. [Mobilier](plateau/mobilier_interieur.py), [ornements du jardin](plateau/jardins_logis.py) et [matières des logis](../jeu/plateau/logis_001.gdshaderinc) se réutilisent indépendamment. Le banc local accepte `--sans-halo` pour isoler un point lumineux et `--sans-lanterne` pour juger l’éclairage fixe.

Pour les commerces, [Adresse](plateau/quartiers_logis.py) lit la pose de la façade du 001 et ses travées dans le bâti. Confirmer le côté de la rue et les travées occupées par une enseigne. [Installer le meuble et son appui](plateau/hotellerie.py) prend la position de la base, un angle puis les dimensions largeur, hauteur, profondeur. [Les plantes en pot](plateau/plantes_logis.py) et [l’orfèvrerie](plateau/orfevrerie_logis.py) s’utilisent indépendamment de la maison. Pour un bâtiment riche en séries, poser `d.plan["mobilier"] = cle + "_series"` avant de livrer. Une seule source Blender enregistre l’ensemble. Le deuxième GLB contient exclusivement les modèles de séries. Le jeu et le contrôle vérifient que tous sont présents avant de construire la salle et les libèrent ensemble à la sortie.

Pour les boutiques à galerie, [définir le jour et la trémie](plateau/boutiques.py) entre les travées puis placer les garde-corps. La lumière des [deux murs percés](../jeu/plateau/vitrines_001.gdshaderinc) suit le masque des jours ouverts par niveau. Contrôler une travée fermée, une baie vitrée et la même vue au crépuscule. La [forge](plateau/outils_atelier.py), les [modèles de sellerie](plateau/sellerie.py) et les [objets de brocante](plateau/brocante.py) se réutilisent séparément. Les [matières standard de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) ont servi à distinguer métal, rugosité et émission. Le [guide des MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) aide à décider du découpage. Ici chaque série partage son maillage et les meubles restent occultables individuellement.

Pour une pièce en rotation, prendre [les rouages](plateau/rouages.py) comme exemple. Construire le modèle autour de son axe local et donner à `d.mouvement` la même pose qu’à `d.serie`, suivie du réglage `(tours_par_heure, amplitude, phase, axe)` puis de la fonction de dessin. Les tours signés sont entiers pour que le cycle de 3 600 s reste continu. Une amplitude nulle donne une rotation, une amplitude positive un balancement. Les angles sont en radians, l’axe vaut `"z"` ou `"y"`. Un modèle animé possède un réglage par pose. Dans Blender, l’état initial et les paramètres sont conservés avec chaque exemplaire. Dans Godot, la boîte englobante inclut toute la rotation. Les collisions restent sur la partie immobile. Le banc compte les mécanismes en rendu et vérifie leurs volumes. Cette méthode applique le [tutoriel de shader 3D](https://docs.godotengine.org/en/stable/tutorials/shaders/your_first_shader/your_first_3d_shader.html), les [axes locaux](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) et les [paramètres par instance](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/shading_language.html#per-instance-uniforms).

Depuis une fenêtre, comparer l’extérieur au même cap juste devant la façade. [Les arbres et la voirie](../jeu/plateau/arbres_logis.gd) utilisent les plantations, les matrices et les masques du 001. En jeu, les modèles viennent du plateau déjà chargé. Le contrôle isolé retrouve les mêmes sources. Les [groupes d’instances de Godot](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) servent aux arbres d’une même espèce et d’une même portée. Les meubles restent occultables pièce par pièce. Les [portées des lumières](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) aident à séparer fenêtres, suspensions et foyer. Examiner aussi une vue de jour et une au crépuscule sans lanterne.

### Les huit maisons de métier

Les huit adresses utilisent la [même lecture des trois axes](plateau/quartiers_logis.py). Les longueurs des colonnes donnent les facteurs en X, Y, Z. Appliquer ceux-ci à la maison, aux ouvertures et aux niveaux. La [pose du seuil](plateau/seuils_001_blender.py) puis les [ouvrages](plateau/rue_artisans.py) gardent une base orthonormée. Une pose en miroir ou déformée en biais demande une correction du bâti. Le contrôle arrête la génération dans ce cas. Le jeu projette la lumière de la rue avec ces trois facteurs et un masque distinct pour chaque rang de fenêtres. Cette adaptation s’appuie sur les exercices Godot [Matrices and transforms](https://docs.godotengine.org/en/stable/tutorials/math/matrices_and_transforms.html) et [Using 3D transforms](https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html).

Pour ajouter un commerce du même type, définir son [adresse et son emprise](plateau/maisons_metiers.py). Renseigner un départ, une arrivée, un axe Z et une largeur pour chaque volée. Le jour d’une galerie est un rectangle en mètres avec les quatre limites X puis Z. Pour un autre type de rue, adapter le profil à la façade concernée avant de choisir les volumes à l’intérieur. Chaque maison a sa propre recette. Le [drapier](plateau/interieur_drapier.py) montre les étoffes et le [libraire](plateau/interieur_libraire.py) le montage de travées en arc. La [révolution du profil](plateau/ceramiques.py) vient de l’exercice du verre [Spin de Blender](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html), consulté par extraits. Placer l’axe, dessiner le retour de la lèvre, fermer le tour sans doubler la couture et contrôler le fond de la pièce. Les mêmes profils servent aux cuivres et aux flacons.

Les [déplacements](plateau/verifier_acces_001.gd) et les cadrages se donnent dans le repère du seuil. Une position de marche facultativement complétée par une hauteur de plancher est distincte de l’œil d’une vue. Dans les commandes ci-dessous, les clés Blender sont séparées par un espace, celles de Godot par une virgule. Pour ne reprendre que les métiers, employer `horloger boulanger drapier potier libraire primeur cuivres epices` côté Blender. La reconstruction des seuils reste groupée.

Depuis une copie Git propre au chantier, dans PowerShell, indiquer les chemins de Blender et de Godot de l’atelier. L’absence de nom de lieu reconstruit toutes les pièces. Pour une retouche, ne passer que les clés concernées.

```powershell
& $blender --background --factory-startup --threads 1 --python-exit-code 1 --python outils/plateau/interieurs_001_blender.py -- . palais douves eglise ferme grange ecurie auberge armurerie occasion horloger boulanger drapier potier libraire primeur cuivres epices enseignes infusions pavillon carillon huilerie papeterie beffroi lueurs reliure
& $blender --background --factory-startup --threads 1 --python-exit-code 1 --python outils/plateau/seuils_001_blender.py -- .
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --import
$prises = (Resolve-Path outils/plateau/controle_interieurs_001.gd).Path
$acces = (Resolve-Path outils/plateau/verifier_acces_001.gd).Path
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --script $prises -- --lieu=palais,douves,eglise,ferme,grange,ecurie,auberge,armurerie,occasion,horloger,boulanger,drapier,potier,libraire,primeur,cuivres,epices,enseignes,infusions,pavillon,carillon,huilerie,papeterie,beffroi,lueurs,reliure --profils=2
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 --script $acces -- --jouer --lieu=palais,douves,eglise,ferme,grange,ecurie,auberge,armurerie,occasion,horloger,boulanger,drapier,potier,libraire,primeur,cuivres,epices,enseignes,infusions,pavillon,carillon,huilerie,papeterie,beffroi,lueurs,reliure --cadre=tout
```

[Contrôle local](plateau/controle_interieurs_001.gd) et [accès dans le jeu](plateau/verifier_acces_001.gd) partagent les mêmes mesures. Le premier vérifie le contact au sol, le dégagement de la tête et le passage de la capsule du joueur sur chaque volée à intervalles de 14,5 cm au plus. Le second active les boutons de la carte, E, la mini-carte, la lanterne et le vol, puis fait marcher la capsule dans les deux sens et contrôle la libération de la pièce. L’option `--court` du second omet la marche. Examiner aussi la sortie d’erreur. Le code de sortie de l’éditeur seul ne suffit pas pour l’import. Pour les images, appliquer les [règles d’essai en arrière-plan](#essais-windows-en-arrière-plan), choisir un bureau non interactif, retirer `--headless` et ajouter `--sortie=D:/Codex/tmp/…` après `--`. `--vues=bornes,chambre` restreint le premier banc, `--cadre=bornes,chambre` le second. Garder les prises temporaires hors Git.

Si seuls les repères et les vues changent, l’option `--reperes` après le chemin de sortie de Blender resynchronise le plan, par exemple `-- . --reperes ferme grange`. Elle refuse un écart sur les autres champs du plan structurel. Une modification visuelle, même sans effet sur les appuis, demande toujours de régénérer les maillages.

**Régler une perspective.** Le [calage de caméra](plateau/caler_regard.py) ajuste localement position, lacet, inclinaison, focale et roulis aux points 3D repérés sur une planche fournie. `python outils/plateau/caler_regard.py reperes.json --detail` lit un objet par vue. Les clés `cadre`, `camera`, `bornes` et `points` sont précisées dans l’aide. Une paire de bornes identiques verrouille une valeur. Au moins un relevé de plus que d’inconnues facilite le contrôle. Commencer par les lignes de fuite, puis les angles du seuil, les bases des piles ou les bords d’une table. Garder le résultat métrique dans la recette après examen à gauche du plan d’origine et à droite du rendu en jeu. La moyenne quadratique pondérée en pixels mesure l’accord des repères choisis. Elle ne juge pas les matières et ne démontre ni les dimensions d’origine ni l’accès réel à la vue.

La forme `[x,y,z,lacet,site,champ,roulis,décentrement]` décrit une prise décentrée de rue. Préciser aussi la huitième paire de bornes entre 0 et 1. La forme à sept paramètres reste utilisable pour les prises d’intérieur. Pour chaque point, saisir les trois positions mondiales puis les deux coordonnées du dessin, en pixels depuis le haut gauche. Une seule des deux coordonnées d’image peut rester inconnue. Le sixième nombre facultatif est le poids. Un zéro met de côté un témoin indépendant du réglage. `robustesse` en pixels limite l’influence d’une mesure isolée pendant le calcul. Le bilan conserve les écarts pondérés d’origine.

Trois commandes contrôlent des choses différentes.

```powershell
python outils/plateau/caler_regard.py outils/plateau/alignements.json --detail --verifier
python outils/plateau/caler_regard.py outils/plateau/alignements.json --axes outils/plateau --verifier
python outils/plateau/preparer_regards.py
```

La première recalcule une position. La deuxième lit le champ, le décentrement et les coordonnées déjà retenues sans les réajuster. Les deux vérifient `tolerance` sur l’erreur quadratique pondérée par coordonnée et `limite_temoins` sur la plus grande distance non pondérée d’un témoin à sa cible. Pour une nouvelle vue, noter dans [le relevé](plateau/alignements.json) la taille originale du cadre, la source, les points et leurs noms dans le même ordre. Actualiser les coordonnées 3D quand la géométrie change. Une nouvelle cible nécessite un nouveau relevé du dessin. La troisième commande vérifie le lien avec les repères de carte. Revoir enfin la scène en jeu aux angles accessibles. Les fichiers d’atelier ne créent aucun mode de jeu supplémentaire.

**Techniques reprises.** Le [maillage indexé de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/arraymesh.html) éclaire la séparation des normales et des coordonnées de texture. Les [matériaux 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) motivent le choix de surfaces opaques pour les baies et les lettres. La [matière spatiale](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) porte les veines et les reflets en coordonnées locales. L’[environnement](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html) adoucit le changement de lumière dans la porte blanche. Les guides du [chargement en arrière-plan](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) et des [formes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) servent à séparer les porches du volume intérieur et la surface visible de la rampe continue.

### Reprendre un passage sous une maison

Les [deux maisons sur arcade](../docs/plateau/passages.md#deux-maisons-sur-arcade) emploient les portes des maillages existants. Partager `travees` pour ouvrir les mêmes baies des deux côtés du mur. Placer l’origine locale au sol devant la première porte. Pour la seconde, donner l’ancre, la normale locale vers la rue, le seuil extérieur et son axe. `orientation_accueil` est une rotation locale facultative en radians, mesurée depuis le sens de l’entrée. Elle n’affecte ni la direction du retour ni la recherche du seuil.

```powershell
& $blender --background --factory-startup --threads 1 --python-exit-code 1 --python outils/plateau/bati_blender.py -- --banque bazar --banque ville
python -B outils/audit/banques.py jeu/art/bati-ville.glb --depuis d3b5461b --attendus Echoppe0_0 Echoppe1_0 Etal0_0 Etal0_1 Etal1_0 Etal1_1 Etal1_2 Etal2_0 Etal2_1 Etal2_2 Etal3_0 Etal3_1 Etal3_2
```

[banques.py](audit/banques.py) relit des GLB statiques plats à couleurs de sommet. Le nom de l’objet fait la correspondance. Les indices, les attributs, la transformation locale et le matériau comptent, l’ordre des objets et les adresses des tampons peuvent changer. Omettre `--attendus` pour inventorier les différences, le passer seul pour exiger l’identité. Actualiser la révision et les noms permis pour chaque lot. Les poses extérieures enregistrées ailleurs, les shaders et l’apparence en jeu nécessitent leurs propres contrôles.

Puis reprendre les deux intérieurs avec `enseignes infusions`, importer et lancer les deux contrôles ci-dessus avec `--lieu=enseignes,infusions`. Dans Blender, [tremies.py](plateau/tremies.py) vérifie avant export la coupe réelle de chaque volée une fois les exemplaires placés. D’après [cet exemple de lancer de rayons dans la scène évaluée](https://blender.stackexchange.com/questions/230420/how-can-i-calculate-the-distance-from-the-3d-cursor-to-a-3d-object/230426), sonder les mailles dans le repère Blender (X, −Z, Y). Le gabarit visuel s’étend de 27 à 190,9 cm au-dessus de la pente, au centre et à 21,8 cm de part et d’autre. Les sondes verticales sont espacées de 13,1 cm au plus, complétées par trois obliques par ligne. Le débattement des éléments mobiles, les abords chargés séparément et la forme de collision du joueur restent à vérifier en jeu.

Pour [le pavillon du lac](../docs/plateau/passages.md#observatoire-des-eaux), régénérer les pièces avec la clé `pavillon`, les seuils puis les imports. Employer le relief décompressé de [la V2](../jeu/monde/plateau_sol.bin) et les [tabliers](../jeu/monde/ouvrages.json) de la même révision. Contrôler aussi les abords en jeu avec la commande suivante.

```powershell
$poses = (Resolve-Path outils/plateau/points_de_vue.gd).Path
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 --script $poses -- --pavillon --vues=galerie_lac,pavillon_visite,bassin_rive
```

`--pavillon` parcourt dix-sept axes droits, trois diagonales et l’approche du monte-charge. Chaque trajet se fait dans les deux sens avec la capsule du jeu. L’outil contrôle la présence du porche et sa restitution après retour sur la place. Vérifier la salle séparément avec `--lieu=pavillon`. Pour les deux regards aériens de la ville à plusieurs kilomètres, indiquer la portée en même temps que le profil du rendu.

Avec des abords étendus (`panorama`), le [contrôle des intérieurs](plateau/controle_interieurs_001.gd) décompte les occurrences sans affichage. Pour contrôler chaque transformation des `MultiMesh` et les écarts de position, lancer aussi le contrôle **avec rendu**. Les totaux séparent les matrices qui restent à vérifier. Le ciel de la salle isolée reste procédural. Contrôler le ciel de la rue avec le [jeu complet](plateau/verifier_acces_001.gd), en mode graphique. La prise utilise Équilibré et accepte `--soir=1 --sans-lanterne`. Employer un profil de travail hors des préférences du joueur.

### Raccorder plusieurs portes sur une même façade

Pour les clés `beffroi lueurs reliure`, [le relevé](plateau/releve_baies.py) rejoue le constructeur de rue en enregistrant chaque appel à `baie` par `relever_baie`. Choisir un seuil unique. Distinguer les longueurs des trois axes et les directions unitaires comme dans le [tutoriel Godot sur les transformations](https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html). Orienter les autres baies depuis ce seuil. [La doublure intérieure](plateau/parements_logis.py) découpe les murs et contrôle qu’une baie ne soit ni perdue ni affectée à deux parois. Refaire le relevé si un mur oblique rend l’association ambiguë. [Les maisons du tilleul](plateau/logis_tilleul.py) donnent trois exemples, dont une porte d’angle sur un porche en retrait. La façade fournit déjà les portes, inutile de superposer de nouveaux porches.

Pour les [gradins du 001](../docs/plateau/bati.md#le-petit-théâtre-des-coulisses--31-décembre-2026), garder les élévations et contours communs à `bati_plan.py` et `coulisses_plan.py`. Les décentrages des bancs se répercutent dans `hemicycle.gdshader`. Refaire la banque `theatre`, l’index `bati.py` et `ombres_rues.py theatre`. Contrôler les axes et les deux niveaux superposés de la loge comme dans les [essais du théâtre](../docs/plateau/essais.md#le-petit-théâtre-des-coulisses--31-décembre-2026). Pour des rues modifiées, `bati_controle.py --plan` vérifie les extrémités de la carte et mesure les marges sur les chemins effectivement inscrits dans le jeu. Régénérer d’abord `chemins.json`. Les liaisons de contrôle ne paraissent pas dans l’interface.

Quand une ouverture donne sur un ensemble animé, vérifier son mouvement depuis la pièce et le dehors. La [vue de la vallée](plateau/vue_vallee.py) associe les ailes à leurs tours indépendamment de la présence d’un mécanisme dans la maison. Un changement de position des ailes demande de reconstruire les maisons concernées. Pour retoucher uniquement les stations et cadrages, `--reperes` suffit.

Enregistrer les ouvertures de pièce à pièce dans `d.passe_libre` comme dans [charpente_logis](plateau/charpente_logis.py). [Le contrôle des passages](plateau/tremies.py) s’exécute après la pose des exemplaires. Il cherche une saillie dans l’ouverture jusqu’à 2,07 m de haut, par rayons verticaux et transversaux. Les fenêtres, les battants de rue et la marge des chambranles restent hors de ce sondage. Contrôler aussi les deux faces en marchant.

### Ouvrir une tour de meunier

Les clés `carillon huilerie papeterie` reconstruisent les trois [moulins de Tolbana](../docs/plateau/passages.md#moulins-de-tolbana). Le [colimaçon](plateau/colimacon.py) produit les marches, les ouvertures et les segments du plan à partir des mêmes rayons. Renseigner les hauteurs **avant** mise à l’échelle. Limiter les niveaux de l’atlas de contact à huit. Le contrôle automatique réalise les quatre montées, le tour de chaque galerie dans les deux sens et les descentes. `--cadre=tout` contrôle également le point de vue et l’arrêt par vent nul. Le script de pièce ajoute la clé du lieu devant le nom du cadre lorsqu’il traite plusieurs bâtiments dans la même passe.

Pour l’[entraînement](../jeu/plateau/interieurs_001.gd), la phase de référence est celle des voiles du modèle de rue avec son déphasage de pose. Les tours par tour d’ailes concernent les axes, galets et pilons. Conserver un nombre entier de cycles par tour complet pour franchir zéro sans saut. Les cadrans restent en tours par heure. Vérifier la garde au toit et aux souches sur **tous** les sommets des voiles à chacun des trois niveaux de détail. Vérifier en rendu les trois jeux de voiles vus depuis les fenêtres. Reprendre `vers_place` et `passerelle` depuis la coursive, puis contrôler le pied du talus au revers de chaque moulin.

Pour une correction limitée aux matrices de rue, `-- . --voisinage pavillon` réécrit seulement `abords.lots` du lieu demandé. Le script compare le reste du plan structurel hors atlas de contact, refuse un autre changement et ne régénère aucun maillage. Cette option ne convient pas à une nouvelle géométrie, à un changement de sol, d’implantation du seuil, de contact ou d’orientation des ailes.

En cas de correction de la prise au vent, comparer aussi les valeurs du second canal de coordonnées. L’exemple ci-dessous doit retrouver **uniquement** le changement du couple (46, 0) en (46, 14) dans le fichier glTF, après inversion du second axe à l’export. La géométrie et les appuis restent comparés. Employer la révision Git de référence du lot à vérifier.

```powershell
python -B outils/audit/banques.py jeu/art/seuils_001/auberge.glb --depuis 15d22d97 --attendus Rue_auberge_0 --changer-uv2 46 0 46 14
```

### Construire autour d’une cour existante

1. Lire les poses du bâti à pleine précision par [fenetres_logis.py](plateau/fenetres_logis.py). Identifier le modèle par sa clé et son voisinage. Une ambiguïté doit faire corriger l’adresse. `repere` projette le point du seuil et `dehors` fournit la normale de sortie. Le [tutoriel sur les transformations de Godot](https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html) a servi pour l’inverse qui ramène les voisins dans la pièce.
2. Assembler [baies, cloisons, planchers, paliers et escaliers](plateau/charpente_logis.py). `Baie` place le centre de la croisée, `huis` pose la base d’une porte. `place` inscrit l’emprise du meuble et donne son repère de modélisation. Pour une mezzanine, régler `retour=None` et protéger son bord par une balustrade. [Les combles](plateau/comble_logis.py) permettent de relever l’entrait. Dans le [mobilier](plateau/objets_logis.py) et la [sellerie](plateau/sellerie_logis.py), choisir ce que le lieu doit réellement contenir.
3. Réserver le préfixe `Perspective` aux parties opaques visibles au-delà des ouvertures et `EauLogis` au bain. L’[habillage du bain](plateau/bain_logis.py) sépare cuve, robinet, arrivée, surface et évacuation. Les tutoriels [lecture de l’écran](https://docs.godotengine.org/en/stable/tutorials/shaders/screen-reading_shaders.html) et [profondeur en espace vue](https://docs.godotengine.org/en/stable/tutorials/shaders/advanced_postprocessing.html) ont servi à limiter la réfraction au fond visible. Vérifier la lèvre devant l’eau sur un profil PC avec rendu.
4. Appeler `cour` une fois pour chaque vue habitable et déclarer les modèles obligatoires. [La ferme](plateau/cour_ferme.py) partage le relief sans multiplier les corps physiques. On peut déclarer jusqu’à huit zones de pénombre au sol, en coordonnées du plateau et demi-étendues. Contrôler une fenêtre de face puis de biais, les pieds des meubles et les raccords du dallage. Le gabarit complet est essayé à chaque repère au sol et devant chaque prise de vue à hauteur des yeux. Sur une rampe, la tangence est corrigée selon la normale de la surface.
5. Les [contacts au sol](plateau/contact_logis.py) sont calculés dans Blender à partir des murs et des appuis des meubles. Principe repris des [éclairages précalculés](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html), avec une grille scalaire par niveau habité. Les tranches sont empilées puis compressées dans le plan. Le jeu reconstruit une seule [texture R8](https://docs.godotengine.org/en/stable/classes/class_imagetexture.html) de 14 échantillons par mètre dans la limite de 512 par axe et de quatre sols. Il reste à examiner l’assombrissement en lumière rasante et à vérifier le dégagement des circulations dans les deux sens.

## Retoucher un secteur

`tuiles` affiche une commande sans l’exécuter. L’exemple renvoie `52 d808 d809 d848 d849`. Les numéros commençant par d désignent les tuiles fines existantes. La marge en mètres doit couvrir les ombres, couronnes et effets de bord du dessin. Pour un déplacement, inclure l’ancien emplacement et le nouveau. Les retouches qui changent tout le paysage demandent une reconstruction complète. Suivre la [notice de fabrication](../docs/cartes/001-v2/fabrication/README.md) pour les sources éditables, les autres tirages et les tests.

## Extraire un carré

`extraire` produit le même format `aincrad.zone/1` que le bouton **Exporter la zone** du mode de relevé de la carte. Les trois origines sont visibles. Un export manuel peut avoir moins de repères si une couche est masquée. Les emprises sont sélectionnées par leur centre, bord compris, et gardent leurs dimensions entières. Certaines débordent donc du cadre. La grille de terrain déborde elle aussi jusqu’aux premiers nœuds entiers environnants. `null` signifie absence de sol. Les arbres du fond, les plans intérieurs, les voies et les ornements restent dans leurs registres séparés.

Les unités sont les mètres. X augmente vers l’est, Y vers le sud et Z vers le haut. La rotation en plan augmente dans le sens horaire depuis l’est. La position et le volume d’une maison restent des propositions, même quand les romans attestent sa présence. [Sens des repères et des codes de sources](../docs/cartes/001-v2/donnees/README.md).

## Construire une maquette

```powershell
python -B outils/aincrad.py maquette --zone "$travail\horunka.json" --profil horunka --sortie "$travail\horunka.glb" --vue "$travail\horunka.html"
python -B outils/aincrad.py maquette --zone "$travail\bord.json" --sortie "$travail\bord.glb" --vue "$travail\bord.html"
```

Le premier exemple reconstitue [Horunka](../docs/atelier/README.md#horunka-en-3d). Pour l’alimenter depuis la carte, ouvrir la fiche **Horunka**, appuyer sur **B**, choisir **250 m**, puis exporter le carré en laissant les trois origines visibles. La fiche du restaurant centre le carré sur une autre adresse. Le profil de village demande le centre d’Horunka. Le second exemple donne un terrain sans profil, découpé au bord du plateau. Les emprises restent de simples surfaces posées à 8,2 cm du sol pour les rendre lisibles.

- Le [générateur](atelier/maquette.py) relit les objets, l’édition, le cadre, le terrain et les repères du relevé. Une géométrie périmée interrompt la construction. Le GLB utilise l’écriture numérique de l’atelier après cette comparaison. Son attribut `zone_sha256` identifie la zone normalisée. Les repères masqués restent exclus.
- Chaque [profil de quartier](../docs/cartes/001-v2/fabrication/quartiers/) décrit des choix propres au dessin. Pour chaque bâtiment, le type, le centre, les dimensions et l’angle doivent identifier une seule ligne du registre. Le profil fournit les choix d’élévation. Tester les débords d’architecture avec les [voies](atelier/voies.py).
- Le fichier `.glb` est un glTF 2.0 binaire. Les coordonnées sont en mètres. Pour un point `(X,Y,Z)` du volume après transformation du nœud, la carte donne `(centre.x + X, centre.y + Z, Y)`. La rotation horaire en plan correspond à une rotation autour de l’axe −Y. Les teintes sont dans `COLOR_0`. Le bloc `scenes[0].extras` de format `aincrad.volume/1` fournit le cadre, les sources et les contrôles. `nodes[i].extras.emprise` rattache le volume à son identifiant de dessin quand il existe.
- Le HTML facultatif lit directement le GLB qu’il contient. L’adresse `#E22379` ouvre le restaurant de cette édition. La reprise d’un GLB arbitraire, la navigation physique et les essais de casque sortent du périmètre de la visionneuse.

## Contrôler une modification

```powershell
python -B -m unittest discover -s outils/tests -v
python -B outils/audit/zones.py --sortie "$travail\comparaison"
python -B outils/audit/maquettes.py
```

La seconde commande exécute le lecteur de l’édition locale, sur une copie de confiance. Elle écrit deux tableaux des emprises et un bilan JSON. Le code de retour est non nul en cas d’écart. [Protocole AC-001-001](../recherche/AC-001-001/protocole.md) pour l’étude sur version gelée.

La troisième commande exerce les exports sans profil sur les trois tailles des 122 repères et sur 48 portions du pourtour. Elle vérifie les limites, le sens des faces et la présence de chaque emprise, puis sérialise chaque scène en mémoire. Les 414 essais ont produit 1 439 061 triangles et 22 917 occurrences d’emprises, recouvrements compris. Ce contrôle ne juge ni l’architecture ni la fidélité aux œuvres.

### Champ des pistes du 002

Après le terrain, `python -B outils/plateau/urbus_carte.py` produit le plan et les pistes. Avec `--verifier`, il compare le fond au pixel près puis l’index et le contenu décompressé de chaque tuile. [Pavage](plateau/pavage_002.py) rassemble les carrés de 32 m et contrôle leurs bords, coins compris, sur le champ complet. Un seul carré blanc dessert les cases sans chemin ni voisin visible. La table d’adresses de deux octets par carré est lue sans interpolation. Le filtrage linéaire intervient sur la texture des distances avec un pixel de la vraie voisine de chaque côté. Le [chapitre 12 de GPU Gems 2](https://developer.nvidia.com/gpugems/gpugems2/part-ii-shading-lighting-and-shadows/chapter-12-tile-based-texture-mapping) donne le principe de l’adressage indirect. Le recouvrement, la table et le contrôle automatique relèvent du projet. Les fonctions [texelFetch et textureLod](https://docs.godotengine.org/en/latest/tutorials/shaders/shader_reference/shader_functions.html) séparent l’adresse exacte et la lecture filtrée au niveau zéro.

### Préparer un paquet de scènes plus compact

[Le conditionnement](horunka/compacter.py) travaille après l’export Windows, sur une copie distincte du paquet Godot 4.8 non chiffré. Il conserve le format natif [des blocs RSCC](https://github.com/godotengine/godot/blob/4.8-stable/core/io/file_access_compressed.cpp) et [du répertoire PCK](https://github.com/godotengine/godot/blob/4.8-stable/core/io/pck_packer.cpp). Il regroupe les données Zstandard des scènes par blocs de 2 Mio au niveau 17. Le moteur les lit directement. Aucune conversion de texture, perte de précision ou installation supplémentaire chez le joueur.

L’atelier utilise `zstandard==0.26.0` pour Python, avec Zstandard 1.6.0 lors des essais. Le dossier final est neuf. Garder la source intacte et copier le même exécutable auprès du paquet réduit. Les commandes suivantes supposent trois chemins fixés par le constructeur sur D.

```powershell
python -B outils/horunka/test_compacter.py
python -B outils/horunka/compacter.py "$source\Aincrad.pck" "$essai\Aincrad.pck" --cache "$cache"
if ($LASTEXITCODE) { throw 'Relecture du paquet' }
Copy-Item -LiteralPath "$source\Aincrad.exe" -Destination "$essai\Aincrad.exe"
python -B outils/horunka/compacter.py "$source\Aincrad.pck" "$essai\Aincrad.pck" --verifier
```

Le premier passage vérifie le format et les sommes inscrites par Godot, rouvre les deux paquets, compare toutes les scènes modifiées après décompression et exige les mêmes octets pour le reste. Le second contrôle est reproductible sans réécriture. La clé du cache dépend du contenu et de la recette. Chaque reprise compare les données décompressées. Les [tests du conditionnement](horunka/test_compacter.py) couvrent entre autres le multiple exact d’une longueur de bloc, la reprise avec un cache abîmé, le refus d’écraser un export et le rejet d’une source altérée. Jouer les contrôles du binaire réduit dans le bureau isolé avant toute préparation des ZIP avec `livrer.py --existant`. Contrôler ensuite le volume des archives et les [limites de la publication](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

Sur l’export de travail des viviers, 500 scènes sur 1 607 ressources ont diminué. Les octets restitués étaient identiques, de 2 420 215 064 à 1 882 735 152 octets sur disque. Un second passage a repris les 500 scènes. Sur ce seul état des quatre plateaux, 176 contrôles de carte, de vol et de retour au sol et 51 contrôles graphiques avec les carrelets sont passés. La consommation mémoire, le temps de chargement en jeu et la taille après l’intégration des étages suivants restent à mesurer sur le paquet concerné.

## Conserver la dernière distribution Windows

Depuis le 30 décembre 2026, la version de référence locale est la **0.7.0**. Conserver son jeu extrait, l’installateur et le portable dans leurs ZIP avec les deux empreintes. Laisser en place cette version pendant les essais de la suivante. Après validation du nouvel export et contrôle de la publication, indiquer son numéro à [nettoyer_exports.ps1](horunka/nettoyer_exports.ps1). Depuis la racine du dépôt, ces commandes illustrent le cas de la 0.7.0.

```powershell
.\outils\horunka\nettoyer_exports.ps1 -Version 0.7.0
.\outils\horunka\nettoyer_exports.ps1 -Version 0.7.0 -Appliquer
```

La première commande affiche les versions locales concernées et la taille récupérable. La seconde vérifie les empreintes des deux archives à conserver avant le premier retrait. Seuls les répertoires numérotés antérieurs dans `D:\Codex\outputs\Aincrad` sont concernés. Un dossier inconnu dans l’une de ces versions, un fichier imprévu, un lien, une autre version plus récente ou une empreinte incorrecte interrompt le retrait. Le propriétaire du chantier traite ses dossiers de fabrication séparément.

- Pendant la réalisation, produire captures, preuves et comparaisons sous D, hors de Git. Après validation, retirer les exemplaires de travail, copies d’installation, variantes et scripts ponctuels. Les captures déjà consultées des plateaux 001 à 003 sont accessibles aux emplacements historiques liés depuis les fiches. Ne plus intégrer les nouvelles captures dans le dépôt.
- Conserver les sources modifiables qui permettent de refaire le résultat, les outils réutilisés, les licences, la documentation des mesures et les originaux uniques. Garder intactes les captures personnelles et la copie active de chaque autre agent.
- Pour lire à nouveau une référence utilisée, appeler `image_privee(fonds, identifiant, revision)` dans [references.py](audit/references.py). La fonction lit le catalogue et l’image au même commit, puis contrôle la taille et l’empreinte SHA-256 avant de transmettre les octets. Avec `fonds=None`, indiquer les 40 caractères du commit et utiliser une session GitHub CLI autorisée. Avec une copie Git privée, le fichier peut rester hors de l’arborescence extraite. Pour un lecteur externe, `python -B outils/audit/references.py --lire AJ12-0840000 --revision b758d43a89165a704f05bdb4920448dd1d818f7a` produit le même flux binaire à consommer directement. Garder les références et les comparaisons privées.

## Contrôler les triangles des exports

Avant l’import, lancer `python -B outils/plateau/surfaces.py --depuis origin/main` depuis une copie de travail du chantier. Le [contrôle](plateau/surfaces.py) prend les GLB ajoutés ou modifiés sous `jeu/art`, même ceux qui ne sont pas encore inscrits dans Git. Dans une copie partielle ou pour une reprise locale, on peut désigner les seules banques à relire, par exemple `python -B outils/plateau/surfaces.py jeu/art/rovia/tour_des_heures.glb`. Une liste de plusieurs fichiers donne un diagnostic par banque en défaut.

Pour un retour de vol dans un lieu à étages, tester la cote **et** la pente sur la première face rencontrée. Avec les [sondes verticales](plateau/appuis_visibles.py), employer `dessus(fichier, surface, Aplomb(x, y, z), normale_min=.75)` pour le seuil de `Passages.appui`, en visant le maillage d’appui exporté. Sans seuil, la lecture de cote est inchangée. La composante Y est signée dans le repère du GLB. Une pente refusée devant le plancher doit échouer, même si ce plancher est horizontal. [Le restaurant d’Usco](plateau/test_rovia_toits.py) en donne les deux cas. Tester ensuite la capsule et le retour effectif dans Godot.

Lors d’une retouche de décor qui doit conserver les appuis, ajouter `--appuis-identiques` à `--depuis <commit>`. Le lecteur interroge Git en un seul processus, sans deuxième copie de travail. Il compare les noms, sommets, triangles ordonnés et codes de matériau UV2.x des maillages `Appuis`, `Contacts` et `Relief` par préfixe. Lire les effectifs pour connaître la couverture. L’essai strict exige des banques statiques à plat, déjà présentes au même chemin. Une banque ajoutée, retirée ou déplacée demande la vérification normale puis un contrôle dédié. Les poses des quartiers, les autres noms de collision, les scripts et les imports restent à contrôler séparément. Voir [le bilan du 005](../docs/plateau/essais.md#appuis-et-ferronnerie-du-005--1er-janvier-2027).

Pour une suppression de faces de contact en double, choisir `--appuis-sans-doublons` avec `--depuis <commit>`. Le test compare les ensembles de triangles orientés, codes de matériau inclus à chaque coin. Il accepte la renumérotation des sommets et les permutations circulaires. Chaque face historique doit subsister une fois exactement. Une face inversée, un sommet décalé ou une suppression de surface distincte font échouer le contrôle. Ce mode et `--appuis-identiques` sont exclusifs. Garder la comparaison stricte lorsque seule la décoration change.

Les GLB de l’atelier emploient un matériau par maillage et des tampons non entrelacés. L’essai signale le premier triangle écrasé ou le centre d’une face répétée dans le repère du maillage avant transformation. Le numéro de triangle commence à zéro. Deux faces opposées peuvent se toucher. Une couture d’UV ne justifie pas deux fois la même face orientée. Les limites de ce test, dont les surfaces distinctes qui ne se recouvrent qu’en partie, justifient de garder le contrôle du gabarit et les vues en jeu. Pour éprouver le contrôle lui-même, lancer `python -B outils/tests/test_surfaces.py`.

La [comparaison des cartes](plateau/contours_plan.py) est commune à Rovia et aux plans à secteurs. La seule différence de sérialisation admise pour ces JSON compacts est le retour chariot que Git peut insérer devant le saut de ligne final.

## Construire les paysages du 004

[Le registre du 004](plateau/ateliers_004.py) relie chaque recette à une scène éditable. [L’atelier](plateau/produire_004.py) reconnaît les dépendances Python des recettes. Après une modification de pilotis, inspecter la liste proposée puis lancer les travaux dans la copie du chantier. Utiliser Python 3.11 avec NumPy, SciPy, Pillow et Shapely 2.1 ou ultérieur, Blender 4.5 LTS et Godot 4.8. Les temporaires suivent TMP et TEMP sur le volume du projet.

```powershell
python -B outils/plateau/produire_004.py
python -B outils/plateau/produire_004.py --simuler --depuis outils/plateau/rovia_pilotis.py
python -B outils/plateau/produire_004.py --blender $blender --godot $godot --depuis outils/plateau/rovia_pilotis.py
python -B outils/plateau/produire_004.py gondoles lieux --blender $blender --godot $godot
```

Pour itérer sur une scène, on peut réemployer les [contours inchangés](plateau/contours_plan.py). Donner un dossier temporaire **propre à ce chantier**, hors du dépôt.

```powershell
python -B outils/plateau/produire_004.py gondoles --cache "$essai\contours" --blender $blender --godot $godot
python -B outils/plateau/contours_plan.py
python -B outils/plateau/rovia_emprises.py --verifier
```

Le premier passage lit les appuis, calcule puis conserve un fichier par lot. Les suivants relisent les triangles, la méthode de projection et les versions de calcul. Une modification entraîne une nouvelle projection du lot. Les seuils de maisons, les bandes d'eau et l'assemblage du plan sont toujours recalculés. La deuxième commande vérifie la reprise sur un exemple éphémère. La troisième reconstruit **sans cache** et compare chaque octet au plan du jeu. Avant la remise, la lancer même si le contrôle rapide d'assemblage passe. Sur les 121 lots du chantier `f321d8ae`, les 7 197 emprises étaient identiques en calcul complet (65,3 s), en création du cache (47,1 s) et à la reprise (4,8 s). Mesures ponctuelles sur le poste de développement en charge, hors Blender, Godot et tests en jeu.

Sans sélection, `produire_004.py` [vérifie](plateau/verifier_quartiers.py) les registres, poses, maillages, paliers et secteurs. `lieux` déplace les départs et chemins d’essai indépendamment du terrain. `terrain` rebâtit aussi les rives, le fond de carte et les recettes des volumes. `granit` reconstruit les vingt niveaux de la tour. `--tous` combine ces opérations et **remplace les sources Blender concernées**. Pour conserver une sculpture manuelle, réexporter directement sa source puis contrôler les appuis et les limites de lot.

```powershell
& $blender --background --factory-startup --threads 2 --python-exit-code 1 --python outils/plateau/ensembles_blender.py -- sources/plateau/Gondoles.blend .
```

L’ordre des travaux est séquentiel. Les écritures partagent le registre des quartiers. Après construction d’un décor, [les emprises de la carte locale](plateau/rovia_emprises.py) sont recalculées sur les contacts exportés. La recette `emprises` seule suffit après une retouche directe de maillage. Contrôler leur correspondance avec `python -B outils/plateau/rovia_emprises.py --verifier`. Le calcul des dépendances porte sur les imports locaux, y compris les fonctions empruntées à une autre recette. Pour un changement du dessin des voies, de fichiers de données ou de ressources référencées par leur nom dans une chaîne de caractères, choisir les lots à la main. Le fond de carte et les deux semis se comparent aussi en lecture seule avec `--verifier` sur [rovia_plan](plateau/rovia_plan.py), [rovia_berges](plateau/rovia_berges.py) et [rovia_carte](plateau/rovia_carte.py). Contrôler ensuite les trajets voisins dans les deux sens et revoir la matière, les cadrages et les abords en jeu.

### Relire les paysages entre deux destinations

Sur le 004, les coupes d’un même appel partagent le chargement du plateau.
Indiquer le numéro de voie, l’intervalle en mètres puis, si nécessaire, le
début, la fin exclue, le décalage horizontal puis l’inclinaison du regard
en degrés. Pour lever la tête vers les cerfs-volants à 29° sur la piste,
ajouter `--coupes=17,9,518,563,0,29`. Le premier départ est
à mi-intervalle par défaut. `--inverse` retourne le regard. Pour contrôler
ce que le cadrage d’une destination laisse derrière et sur les côtés,
utiliser `--revers` avec `--album`. Ranger ces essais hors du dépôt.

```powershell
python -B outils/horunka/controle_isole.py $jeu "$essai\rives" --delai 7200 -- --rovia --album --echantillons --coupes=6,500 --coupes=4,300,150,1800,35
python -B outils/horunka/controle_isole.py $jeu "$essai\quais" --delai 7200 -- --rovia --album --carte --revers --vues=536,537,544
python -B outils/horunka/controle_isole.py $jeu "$essai\contact" --delai 7200 -- --rovia --trajets --voies=0,4,6,12
```

La caméra se pose sur le contact réellement chargé. Les images servent
à relever les répétitions, les éléments flottants, les transitions brutales
et les endroits vides. Les reprises se font dans le relief ou dans les
sources des volumes. Les tests de parcours restent nécessaires pour
franchir les raccords dans les deux sens.

Un détour peut passer sous un toit ou revenir au même point du plan à un autre niveau. Le [profil de marche](../jeu/rendu/profil_de_marche.gd) interpole l’altitude en fonction de la distance **horizontale** sur les segments de la carte. Chaque étage choisit le rayon de visée, la hauteur à sonder et les conditions du décor. Le profil accepte les tracés de surface sans cotes et exige, pour les détours du 004, une hauteur par point. S’il en manque, employer `--trajets --angle`. À l’aller et au retour, une visée plus longue vers l’avant que vers l’arrière suit les virages.

Le [test court](plateau/test_profil_de_marche.gd) fonctionne sans charger le monde. Pour associer les vues des repères aux coupes dans la même ouverture de jeu, ajouter `--reperes` et les numéros voulus. Cette commande regarde le hêtre depuis l’approche et depuis le tronc. Voir [le cas du talus et des racines](../docs/plateau/passages.md#la-colonnade-des-ours) pour les exécutables et les sources éditables.

```powershell
& $godot --headless --audio-driver Dummy --path jeu --script ../outils/plateau/test_profil_de_marche.gd
python -B outils/horunka/controle_isole.py $editeur "$essai\hetre" --projet jeu --delai 7200 -- --rovia --album --echantillons --reperes --vues=514,583,584 --coupes=74,7,5,39,0
```

Sur les lieux à plusieurs niveaux, `cotes_marche` donne les altitudes à retrouver sur les points du chemin en mètres, dans les deux sens. La sonde de départ évite de placer la capsule sur le toit. Le contrôle `--angle=chemin,point,cap,inclinaison,sens` se déclenche pendant la marche, à l’appui du joueur. Les indices du chemin et du point commencent à zéro. Le cap part du nord vers l’est, en degrés. Une inclinaison positive relève les yeux. Le sens facultatif vaut 0 à l’aller, 1 au retour. Répéter l’argument pour plusieurs prises. Toute prise demandée mais manquée invalide l’essai. À la fenêtre orientale du séjour, `--balcon` répète la prise de l’autre côté de la vitre en vol, aux mêmes hauteur et direction.

```powershell
python -B outils/horunka/controle_isole.py $jeu "$essai\galerie" --delai 7200 -- --rovia --album --trajets --voies=48,50,51 --angle=48,2,0,19 --angle=50,6,180,-8 --angle=51,5,0,-13
python -B outils/horunka/controle_isole.py $jeu "$essai\chateau" --delai 7200 -- --rovia --album --vues=573,574 --carte --balcon --vol
```

[Les coupes intérieures](plateau/niveaux_plan.py) sont calculées avec les emprises. Chaque escalier reprend ses extrémités dans le même tableau que le test à pied. Lire la carte locale et la miniature aux paliers et en descendant. Une pièce dessinée sur le mauvais niveau, une porte invisible, une table gommée par un anneau intérieur ou un obstacle absent du plan demandent un nouvel examen du volume et de sa coupe. Le contrôle de matière de la [fabrique](plateau/fabrique_blender.py) détecte aussi les attributs de feuillage sur un tissu du 004. Les broderies doivent rester immobiles sur les pages, les coussins et les tapis.

## Essais Windows en arrière-plan

Sur le poste de fabrication, préfixer la commande de contrôle habituelle par `python -B outils/plateau/creneau_essai.py --`. Garder le lancement isolé des captures et le pilote audio silencieux. Le [client de poste](plateau/creneau_essai.py) prend une des deux places avant le verrou GPU, vérifie que moins de deux processus Godot sont déjà ouverts et que 4 096 Mio sont disponibles. La mesure de mémoire est ponctuelle. L’option `--etat` permet de la consulter. Le code 75 signale une attente expirée avant démarrage. La commande doit rester au premier plan du lanceur jusqu’à la fin du contrôle. La fermeture du lanceur libère la place. Ces réglages d’atelier ne modifient aucun profil du joueur.


Le [lanceur régional](plateau/visites_002.py) peut tester le 004 sur
l’exécutable Windows. Les témoins de chaque commande vérifient que le
jeu a bien emprunté le trajet demandé. Une étape incomplète ou la
substitution d’un résultat d’un autre essai fait échouer la série.

```powershell
python -B outils/plateau/visites_002.py $jeu "$essai\quatre" --plateau 004
python -B outils/plateau/visites_002.py $jeu "$essai\tours" --seulement continu_004
```

- `barque` franchit la porte dans les deux sens. `canaux` exige l’appui,
  le regard et le plan de **chaque** départ inscrit. `escales` ajoute
  le vol et le retour au sol, la halte et les changements de couche.
  Dans les [viviers](../docs/plateau/passages.md#les-viviers-des-collines),
  ajouter au contrôle isolé `--rovia --album --vues=577 --carrelets` pour
  photographier les trois positions du filet. La course de chacun des trois
  treuils doit garder le câble de la bonne longueur et le moyeu sur son axe.
- `conduits` joue toutes les voies, puis chaque détour, dans les deux sens.
  Le contrôle suit les nouveaux tracés du jeu sans modifier la série.
  `refuges` passe dans les deux salles. `granit` monte et redescend les
  vingt niveaux. `continu_004` enchaîne les quatre tours sans voyage rapide.
- Garder le terrain, la carte et les ressources fixes pendant un contrôle
  sur les sources. Les données sont relues à chaque retour d’une tour.
  Sur un export le lanceur compare les empreintes des fichiers avant et
  après la série. Il conserve son rapport hors du dépôt.

**Passer d’un étage à l’autre.** Sur l’[export 0.7.0](../docs/plateau/essais.md#version-windows-070), utiliser `--seulement continu` avec le [lanceur de visites](plateau/visites_002.py). Le joueur part du seuil de la première tour, traverse les trois tours et les deux plateaux supérieurs puis revient au 001 sans autre voyage rapide. Chaque sens de chaque plateau, le retour aux racines, la porte fermée du 004 et le retour au 001 ont leurs propres témoins. `--plateau 003` exécute indépendamment les onze parcours de la forêt, des intérieurs, des rues, des voies et de la tour. Le choix par défaut conserve la série du 002.

[La série de visites du 002](plateau/visites_002.py) enchaîne 27 essais sur la même livraison Windows, un à la fois, sans rendu ni son. Elle conserve localement les empreintes des fichiers `Aincrad.exe` et `Aincrad.pck`, le bilan de chaque visite et les rapports du jeu. Un essai ne réussit qu’avec un arrêt normal, un bilan unique non vide, aucun écart et aucune erreur détectée. Le vérificateur croise aussi ce bilan avec l’unique `resultat.json` de la session, ses échecs, son nombre de contrôles et une mesure propre au parcours demandé. Si le jeu change, revoir `TEMOINS` dans le même lot. Dans `bilan.json`, `complet` indique la fin de la série avec les mêmes empreintes. Exiger `ok` à la racine pour la réussite de la sélection, puis comparer `prevus` aux 27 visites pour la couverture totale. `reussies` compte les visites réussies. Le total de contrôles exécutés inclut ceux des visites en échec. Lancer `python -B outils/plateau/visites_002.py $jeu "$essai\ensemble"` après avoir défini les deux variables ci-dessous. Ajouter `--seulement transferts galerie balcon` pour cibler ces trois parcours dans un autre dossier neuf. Les albums, les essais de cadence et la simulation stéréo restent séparés.

[Le lanceur de contrôle](horunka/controle_isole.py) utilise Python 3.11 avec `pywin32` et un dossier neuf par essai, hors du jeu et du dépôt. Le premier argument est `Aincrad.exe`, ou l’éditeur Godot sans le suffixe console si on passe aussi `--projet jeu`. Le lanceur ajoute `--controle`. Pour suivre le chargement et l’arrêt dans `sortie.log`, placer `--verbeux` avant `--` ([options du moteur](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html)). Il laisse le clavier, la souris, le volume, les fenêtres et les préférences du joueur sur leur bureau habituel.

```powershell
$jeu = "D:\Codex\outputs\Aincrad\0.7.0\Aincrad\Aincrad.exe"
$essai = Join-Path "D:\Codex\tmp" ("urbus-" + [guid]::NewGuid())
python -B outils/plateau/visites_002.py $jeu "$essai\continu" --seulement continu
python -B outils/plateau/visites_002.py $jeu "$essai\zumfut" --plateau 003
python -B outils/horunka/controle_isole.py $jeu "$essai\images" -- --zumfut --album --vues=401,407,434
python -B outils/horunka/controle_isole.py $jeu "$essai\marche" -- --abords
python -B outils/horunka/controle_isole.py $jeu "$essai\arrivee" -- --abords --album --arrivee
python -B outils/plateau/couture_002.py --racine . --sud
python -B outils/plateau/contacts_002.py --racine . --verifier
python -B outils/horunka/controle_isole.py $jeu "$essai\secteurs" -- --abords --secteurs
python -B outils/horunka/controle_isole.py $jeu "$essai\cuvette" -- --abords --cuvette
python -B outils/horunka/controle_isole.py $jeu "$essai\mesa" -- --abords --cuvette --album
python -B outils/horunka/controle_isole.py $jeu "$essai\parvis" -- --abords --parvis
python -B outils/horunka/controle_isole.py $jeu "$essai\portail" -- --abords --parvis --album
python -B outils/horunka/controle_isole.py $jeu "$essai\parvis_mobile" -- --abords --parvis --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\ponton" -- --abords --mare
python -B outils/horunka/controle_isole.py $jeu "$essai\roseaux" -- --abords --mare --album
python -B outils/horunka/controle_isole.py $jeu "$essai\roseaux_mobile" -- --abords --mare --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\oued" -- --abords --oued
python -B outils/horunka/controle_isole.py $jeu "$essai\oued_album" -- --abords --oued --album
python -B outils/horunka/controle_isole.py $jeu "$essai\oued_mobile" -- --abords --oued --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\confins" -- --abords --confins
python -B outils/horunka/controle_isole.py $jeu "$essai\confins_album" -- --abords --confins --album
python -B outils/horunka/controle_isole.py $jeu "$essai\confins_mobile" -- --abords --confins --album --leger
python -B outils/plateau/couture_002.py --racine . --sud --disque
python -B outils/horunka/controle_isole.py $jeu "$essai\balcon" -- --abords --balcon
python -B outils/horunka/controle_isole.py $jeu "$essai\balcon_album" -- --abords --balcon --album
python -B outils/horunka/controle_isole.py $jeu "$essai\balcon_mobile" -- --abords --balcon --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\transferts" -- --abords --transferts
python -B outils/horunka/controle_isole.py $jeu "$essai\jardin" -- --abords --jardin
python -B outils/horunka/controle_isole.py $jeu "$essai\jardin_album" -- --abords --jardin --album
python -B outils/horunka/controle_isole.py $jeu "$essai\jardin_mobile" -- --abords --jardin --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\faluns" -- --abords --faluns
python -B outils/horunka/controle_isole.py $jeu "$essai\faluns_album" -- --abords --faluns --album
python -B outils/horunka/controle_isole.py $jeu "$essai\faluns_mobile" -- --abords --faluns --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\terrasses" -- --abords --terrasses
python -B outils/horunka/controle_isole.py $jeu "$essai\verger" -- --abords --terrasses --album
python -B outils/horunka/controle_isole.py $jeu "$essai\verger_mobile" -- --abords --terrasses --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\craie" -- --abords --craie
python -B outils/horunka/controle_isole.py $jeu "$essai\filets" -- --abords --craie --album
python -B outils/horunka/controle_isole.py $jeu "$essai\filets_mobile" -- --abords --craie --album --leger
python -B outils/plateau/urbus_carte.py --chemins --verifier
python -B outils/horunka/controle_isole.py $jeu "$essai\labyrinthe" --delai 1200 -- --ascension --labyrinthe
python -B outils/horunka/controle_isole.py $jeu "$essai\branches" -- --ascension --labyrinthe --annexes
python -B outils/horunka/controle_isole.py $jeu "$essai\travees" -- --ascension --labyrinthe --album
python -B outils/horunka/controle_isole.py $jeu "$essai\arene" -- --ascension --labyrinthe --album --sommet --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\spirale" -- --ascension --labyrinthe --depuis=20
python -B outils/horunka/controle_isole.py $jeu "$essai\cadence_taran" -- --abords --taran --cadence --mesure=2
python -B outils/plateau/taran_carte.py
python -B outils/horunka/controle_isole.py $jeu "$essai\taran" -- --abords --taran
python -B outils/horunka/controle_isole.py $jeu "$essai\chambre" -- --abords --taran --album
python -B outils/horunka/controle_isole.py $jeu "$essai\taran_mobile" -- --abords --taran --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\sentier" -- --abords --foret
python -B outils/horunka/controle_isole.py $jeu "$essai\foret" -- --abords --foret --album
python -B outils/horunka/controle_isole.py $jeu "$essai\foret_mobile" -- --abords --foret --album --leger
python -B outils/horunka/controle_isole.py $jeu "$essai\fourche" -- --abords --fourche
python -B outils/horunka/controle_isole.py $jeu "$essai\ravin" -- --abords --fourche --album
python -B outils/horunka/controle_isole.py $jeu "$essai\marome" -- --abords --marome
python -B outils/horunka/controle_isole.py $jeu "$essai\filon" -- --abords --marome --album
python -B outils/horunka/controle_isole.py $jeu "$essai\boucles" -- --abords --boucles
python -B outils/horunka/controle_isole.py $jeu "$essai\jonction" -- --abords --boucles --album
python -B outils/horunka/controle_isole.py $jeu "$essai\levant" -- --abords --levant
python -B outils/horunka/controle_isole.py $jeu "$essai\rose" -- --abords --levant --album
python -B outils/horunka/controle_isole.py $jeu "$essai\pont" -- --abords --pont
python -B outils/horunka/controle_isole.py $jeu "$essai\galerie" -- --abords --galerie
python -B outils/horunka/controle_isole.py $jeu "$essai\maison" -- --abords --galerie --album
python -B outils/horunka/controle_isole.py $jeu "$essai\nef" -- --abords --nef --album
python -B outils/horunka/controle_isole.py $jeu "$essai\faille" -- --abords --album --pont
python -B outils/horunka/controle_isole.py $jeu "$essai\savane" -- --abords --savane
python -B outils/horunka/controle_isole.py $jeu "$essai\vallon" -- --abords --album --savane
python -B outils/horunka/controle_isole.py $jeu "$essai\lots" -- --urbus --charge
python -B outils/horunka/controle_isole.py $jeu "$essai\toits" -- --urbus --toits
python -B outils/horunka/controle_isole.py $jeu "$essai\prairie" -- --abords --album --prairie
python -B outils/horunka/controle_isole.py $jeu "$essai\relief" -- --abords --album --details
python -B outils/horunka/controle_isole.py $jeu "$essai\liaison" --delai 1200 -- --ascension
python -B outils/horunka/controle_isole.py $jeu "$essai\stereo" -- --stereo --profil=quest
```

Le choix du bureau suit [`lpDesktop` dans les paramètres de lancement Windows](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/ns-processthreadsapi-startupinfow). Le bureau d’essai reste invisible. Si sa création échoue, l’essai s’arrête. Le mode sans écran suffit à la marche. Les albums, le contrôle `--court`, la stéréo simulée et les mesures de rendu utilisent le GPU, même hors du bureau courant. Pour `--stereo`, le lanceur conserve `--xr-mode default` et les shaders à deux vues. Le projet garde l’initialisation automatique d’OpenXR désactivée. Les profils `cv1` et `quest` utilisent chacun la résolution de l’[essai de référence](../docs/horunka/essais.md). Le son reste sur la sortie factice. Les images des albums sont espacées, les chronométrages se font sans ce délai. Lancer les rendus un par un et relever toute charge concurrente.

Le journal `sortie.log` donne le dossier du `resultat.json` et des prises de vue. Contrôler aussi `erreurs.log` et le code de sortie. Au terme du délai (600 secondes par défaut), seul le processus créé pour cet essai est arrêté. Le lanceur renvoie alors 124. Un bilan réussi suivi d’un dépassement de délai reste un incident de fermeture.

Pour préparer les prochains secteurs de la [feuille de route 002](../docs/atelier/feuille-de-route-002.md), lancer `python -B outils/plateau/couverture_002.py --racine .`. Le [contrôle](plateau/couverture_002.py) confronte les axes du jeu à la carte, puis mesure la partie de chaque itinéraire comprise dans le contour. `--detail` explique les coupes, `--secteur fichier.json` ajoute un contour local à la projection. Une inclusion en plan ne suffit pas à valider un lieu.

Pour retoucher les [abords d’Urbus](../docs/plateau/passages.md#chargement-et-fabrication-de-la-liaison), employer le [générateur de la scène](plateau/urbus_blender.py). Puis `python -B outils/plateau/urbus_carte.py` produit le fond du plan à partir des reliefs et poses de la scène. Avec `--verifier`, il confronte aussi les tracés, axes des ponts et repères du jeu aux données de l’édition 002 V1.

### Lire le plan de rue et la mini-carte

Dans les [passages du 006](../docs/plateau/passages.md), le plan de rue, les deux petites échelles et la vue du disque partagent les mêmes axes. Pour tout plateau de [l’atlas du jeu](../jeu/plateau/atlas.gd), vérifier les chemins, les quatre coins des constructions et le retour à la vue du disque. Depuis la racine du dépôt en PowerShell, utiliser le chemin du moteur console dans `$Moteur`, celui du moteur graphique dans `$Graphique` et deux dossiers distincts hors dépôt. Créer le dossier vide `$Images` et laisser le lanceur créer `$Essai`.

```powershell
python -B outils/plateau/creneau_essai.py -- $Moteur --headless --audio-driver Dummy --path jeu --script "$PWD/outils/plateau/controle_traces.gd"
python -B outils/plateau/creneau_essai.py -- python -B outils/horunka/controle_isole.py $Graphique $Essai --projet "$PWD/jeu" --graphique --script "$PWD/outils/plateau/controle_cartes_locales.gd" -- $Images
```

[Le contrôle des tracés](plateau/controle_traces.gd) reconstitue aussi les joints des portions en mètres. [Le contrôle graphique](plateau/controle_cartes_locales.gd) affiche ensemble le plan, la rue et le quartier. Vérifier les images à la taille native. Remplacer le dernier argument par `-` pour ne rien conserver ou ajouter les numéros après ce dernier argument pour limiter le passage, par exemple `712 722 730 820 821 913 929`. Les huit rappels par destination vérifient que le cadrage fixe ne relit pas de secteur. Le chronométrage du premier dessin inclut une attente de rendu, celui des rappels s’arrête au signal de dessin du dernier contrôle. Ces deux mesures sont propres au banc. En complément, utiliser les commandes du jeu avec `--stachion --carte --album --vues=712,722` pour vérifier la marche, le vrai changement de couche et les cadres du menu. Les trois formats côte à côte simulent la couche du repère sélectionné.

Pour les ouvrages fixes du 005 au 008, installer NumPy et Shapely 2.1 ou ultérieur avec GEOS 3.10 ou ultérieur dans l’environnement de cartographie. Les versions utilisées pour la première recette étaient NumPy 2.4.6 et Shapely 2.2.0. Depuis la racine, en remplaçant au besoin la liste par un seul nom de plateau et en gardant `$Cache` sur D hors du dépôt, utiliser les commandes suivantes.

```powershell
python -B outils/plateau/emprises_secteurs.py karluin stachion lexio friben --cache $Cache
python -B outils/plateau/emprises_secteurs.py karluin stachion lexio friben --verifier
python -B outils/tests/test_emprises_secteurs.py
```

[Le générateur](plateau/emprises_secteurs.py) lit les lots fixes et les nœuds `Appuis` des GLB exportés. Chaque plateau produit son fichier `jeu/monde/emprises_<lieu>.json`. La première commande recalcule les maillages nouveaux ou modifiés. Le cache dépend aussi de la méthode et des versions de calcul. La deuxième recalcule tout sans cache et compare les octets. Seul un CR immédiatement avant l’unique LF final est toléré pour un fichier extrait par Git sous Windows. [Les tests](tests/test_emprises_secteurs.py) comparent les aires du contour et du remplissage en entiers, après retrait des ouvertures. Pour un étage supplémentaire, affecter ses galeries et écarter les plafonds dans le générateur puis contrôler les entrées, les escaliers et les bords sur le banc graphique. La carte ne remplace ni les gabarits ni la marche.

### Vérifier les portes du 006 au 008

Dans la copie de contrôle importée, ajouter à `--controle` les arguments d’une ligne à la fois. Exécuter la marche sans écran. Réserver les options d’album au bureau isolé. Le jeu du propriétaire ne propose aucun de ces parcours.

| Arguments de l’essai | Attendu |
|---|---|
| `--lexio --liaison` puis `--friben --liaison` | Franchir chaque porte, puis restituer le palier d’origine. |
| `--friben --carte --vol` | Parcourir les pages avec les deux chevrons, lire les titres et les 30 destinations, changer d’échelle et vérifier les atterrissages. |
| `--friben --trajets --voies=0,8` puis `1,2,3,4`, `5,6,7` et `9,10` | Rejouer les onze voies dans les deux sens. La dernière traverse le nouveau camp. |
| `--friben --tour` | Monter et redescendre les vingt niveaux des Nacres. |
| `--court --friben --album --carte --vues=901,913,921,927,928,929,930` | Capturer le plan global, les plans locaux, les mini-cartes et les regards du jeu. |
| `--court --friben --album --revers --couchant --vues=913,917` | Examiner les houppiers et les attaches sur trois côtés supplémentaires au couchant. |

Pour le plateau suivant, réutiliser [le banc des plateaux](../jeu/rendu/visite_plateaux.gd) et spécialiser la porte, les détours et les atterrissages superposés comme dans [le contrôle de Friben](../jeu/rendu/visite_friben.gd). Conserver le test de l’accès par les boutons. Un appel direct au menu ne vérifie pas qu’un onglet masqué puisse être atteint. Mesurer les appuis supérieurs sur les triangles physiques. Un sol atteint par la verticale peut manquer de place pour la capsule.

## Assembler une vue éclatée

```powershell
python -B outils/aincrad.py eclate --serie tour --sortie "$travail\tour.html"
```

Le descripteur de la carte fixe la liste ordonnée des clés d’intérieur et le diamètre. [Le générateur](atelier/eclate.py) vérifie que les entrées sont à jour dans la carte, que les axes coïncident et que chaque escalier rejoint le plan suivant. La page obtenue contient les tracés, mesures et renvois nécessaires, le dessin et la navigation. Pour reconstruire la [planche publiée](../docs/atelier/README.md), utiliser `docs/atelier/001/tour.html` en sortie.

Les modèles HTML, CSS et JavaScript sont dans [vues](vues/). Les visuels publiés se testent avec `node outils/tests/vues.cjs` après l’[installation de la carte](../docs/cartes/001-v2/fabrication/README.md#préparer-lenvironnement). L’option `--vues` régénère leurs aperçus. Les tests utilisent un Chromium séparé hors connexion. Ils vérifient les vingt téléchargements SVG, la sélection 3D, le téléchargement GLB, les commandes, la rotation, les zooms, les appuis et six formats d’écran. Ils vérifient aussi le fonctionnement dégradé sans WebGL 2, l’export JSON depuis la fiche d’Horunka et les allers-retours entre chaque édition et les deux études. L’usage tactile sur téléphone physique reste à essayer.

## Réutiliser le terrain du plateau

Après une modification du relief ou du tirage de la carte, `npm run terrain` depuis le dossier de fabrication reconstruit [la vue 3D](../docs/atelier/README.md#relief-du-plateau). Relancer ensuite `npm run autonome`. Le pas de la grille vient de l’édition. Le [maillage](terrain/geometrie.js) garde le centre du plateau pour origine. Placer Horunka en (−2 834, 0, 218) dans le repère du terrain. Le terrain fournit le sol extérieur. Le quartier comprend aussi son propre sol et un socle de présentation à écarter lors de l’assemblage.

Pour récupérer le même GLB sans navigateur ni nouvelle préparation des images, depuis la racine du dépôt avec Node 24, utiliser `node outils/terrain.cjs --depuis docs/atelier/001/terrain.html --sortie "$travail\terrain.glb"`. La vue simplifie la grille pendant une rotation et retrouve le pas natif au repos. Le GLB utilise toujours le pas natif.

### Comparer un décor jouable

Les [cadrages et mesures de rendu d’Horunka](../docs/horunka/comparaison.md) reprennent les profils du jeu. Lancer `python -B outils/horunka/ressources.py` pour vérifier les empreintes des ressources extérieures. Utiliser la [procédure de fabrication](../docs/horunka/fabrication.md) après toute modification des sources Blender ou des données de quartier. Avant publication, contrôler les [chemins des scènes Blender](../docs/plateau/fabrication.md#enregistrement-des-scènes-blender) avec `python -B outils/horunka/source_blender.py`.


### Varier les formes visibles depuis une rue

[variantes_plan.repartition](plateau/variantes_plan.py) reçoit des centres distincts (X, Z), un catalogue de tuples de même longueur et un rayon de voisinage en mètres. Chaque tuple décrit une variante par ses traits visibles, du plus important au plus discret. Le choix privilégie les modèles absents des alentours, départage les silhouettes apparentées puis tient compte de la fréquence. Si le catalogue est épuisé dans le voisinage, la variante identique la plus éloignée est retenue. L’ordre des coordonnées d’entrée ne change aucune attribution.

Fixer les axes et composer les maisons avant de répartir les modèles. Pour [Shiyaya](plateau/karluin_shiyaya_plan.py), les traits sont le décalage, le type d’auvent, le motif d’enseigne et la famille de teinte. Le rayon est un objectif. Contrôler la distance obtenue aux vrais seuils, en tenant compte de la largeur et de la rotation, puis regarder les abords. Rejouer `python -B outils/plateau/test_variantes_plan.py`.

### Intérieurs ordinaires : export indépendant

Pour une maison ordinaire du 001, utiliser [le lanceur additif](plateau/EXPORT_INTERIEUR_ADDITIF.md), son contrat `CLE`/`SCENE` et le [registre d'adresses](../docs/atelier/interieurs-ordinaires-001.md). Préférer une source Blender et un fragment distincts, puis générer l'index depuis les fragments avec `python -B outils/plateau/index_interieurs_additions.py` et vérifier avec `--check`. La recette seule ne justifie jamais la validation ; rejouer les contrôles du jeu et inspecter les vues avant fusion.
