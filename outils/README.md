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

## Essais Windows en arrière-plan

[La série de visites du 002](plateau/visites_002.py) enchaîne 27 essais sur la même livraison Windows, un à la fois, sans rendu ni son. Elle conserve localement les empreintes des fichiers `Aincrad.exe` et `Aincrad.pck`, le bilan de chaque visite et les rapports du jeu. Un essai ne réussit qu’avec un arrêt normal, un bilan unique non vide, aucun écart et aucune erreur détectée. Le vérificateur croise aussi ce bilan avec l’unique `resultat.json` de la session, ses échecs, son nombre de contrôles et une mesure propre au parcours demandé. Si le jeu change, revoir `TEMOINS` dans le même lot. Dans `bilan.json`, `complet` indique la fin de la série avec les mêmes empreintes. Exiger `ok` à la racine pour la réussite de la sélection, puis comparer `prevus` aux 27 visites pour la couverture totale. `reussies` compte les visites réussies. Le total de contrôles exécutés inclut ceux des visites en échec. Lancer `python -B outils/plateau/visites_002.py $jeu "$essai\ensemble"` après avoir défini les deux variables ci-dessous. Ajouter `--seulement transferts galerie balcon` pour cibler ces trois parcours dans un autre dossier neuf. Les albums, les essais de cadence et la simulation stéréo restent séparés.

[Le lanceur de contrôle](horunka/controle_isole.py) utilise Python 3.11 avec `pywin32` et un dossier neuf par essai, hors du jeu et du dépôt. Le premier argument est `Aincrad.exe`, ou l’éditeur Godot sans le suffixe console si on passe aussi `--projet jeu`. Le lanceur ajoute `--controle`. Pour suivre le chargement et l’arrêt dans `sortie.log`, placer `--verbeux` avant `--` ([options du moteur](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html)). Il laisse le clavier, la souris, le volume, les fenêtres et les préférences du joueur sur leur bureau habituel.

```powershell
$jeu = "D:\Codex\outputs\Aincrad\002-reliefs\les-deux-plateaux\Aincrad\Aincrad.exe"
$essai = Join-Path "D:\Codex\tmp" ("urbus-" + [guid]::NewGuid())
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
