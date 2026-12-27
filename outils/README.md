# Atelier d’Aincrad

Utiliser Python 3.10 ou plus récent depuis la racine du dépôt. Les commandes de travail n’installent rien. Seul le contrôle croisé du lecteur appelle aussi Node 24. Les exemples ci-dessous utilisent PowerShell. Le répertoire de travail peut être hors du dépôt.

```powershell
$travail = 'D:\Codex\tmp\aincrad-atelier'
python -B outils/aincrad.py inventaire horunka
python -B outils/aincrad.py tuiles --lieu horunka --cote 250 --marge 25
python -B outils/aincrad.py extraire --lieu horunka --cote 250 --sortie "$travail\horunka.json"
python -B outils/aincrad.py extraire --objet E22379 --cote 100 --sortie "$travail\restaurant.json"
python -B outils/aincrad.py extraire --xy 0 -5000 --cote 500 --sortie "$travail\bord.json"
```

Le dossier [001-v2](../docs/cartes/001-v2/README.md) est utilisé par défaut. Pour changer d’édition, placer `--carte chemin/edition` **avant** le nom de commande. Le descripteur [atelier.json](../docs/cartes/001-v2/atelier.json) donne la convention de stockage, les paramètres de la mosaïque et les séries de niveaux. Les dimensions du plateau viennent de `donnees/traces.json`. Les numéros E sont des adresses de ligne propres à une édition. Conserver l’édition et le commit avec chaque relevé.

## Retoucher un secteur

`tuiles` affiche une commande sans l’exécuter. L’exemple renvoie `52 d808 d809 d848 d849`. Les numéros commençant par d désignent les tuiles fines existantes. La marge en mètres doit couvrir les ombres, couronnes et effets de bord du dessin. Pour un déplacement, inclure l’ancien emplacement et le nouveau. Les retouches qui changent tout le paysage demandent une reconstruction complète. Suivre la [notice de fabrication](../docs/cartes/001-v2/fabrication/README.md) pour les sources éditables, les autres tirages et les tests.

## Extraire un carré

`extraire` produit le même format `aincrad.zone/1` que le bouton **Exporter la zone** du mode de relevé de la carte. Les trois origines sont visibles. Un export manuel peut avoir moins de repères si une couche est masquée. Les emprises sont sélectionnées par leur centre, bord compris, et gardent leurs dimensions entières. Certaines débordent donc du cadre. La grille de terrain déborde elle aussi jusqu’aux premiers nœuds entiers environnants. `null` signifie absence de sol. Les arbres du fond, les plans intérieurs, les voies et les ornements restent dans leurs registres séparés.

Les unités sont les mètres. X augmente vers l’est, Y vers le sud et Z vers le haut. La rotation en plan augmente dans le sens horaire depuis l’est. La position et le volume d’une maison restent des propositions, même quand les romans attestent sa présence. [Sens des repères et des codes de sources](../docs/cartes/001-v2/donnees/README.md).

## Contrôler une modification

```powershell
python -B -m unittest discover -s outils/tests -v
python -B outils/audit/zones.py --sortie "$travail\comparaison"
```

La seconde commande exécute le lecteur de l’édition locale, sur une copie de confiance. Elle écrit deux tableaux des emprises et un bilan JSON. Le code de retour est non nul en cas d’écart. [Protocole AC-001-001](../recherche/AC-001-001/protocole.md) pour l’étude sur version gelée.

## Assembler une vue éclatée

```powershell
python -B outils/aincrad.py eclate --serie tour --sortie "$travail\tour.html"
```

Le descripteur de la carte fixe la liste ordonnée des clés d’intérieur et le diamètre. [Le générateur](atelier/eclate.py) vérifie que les entrées sont à jour dans la carte, que les axes coïncident et que chaque escalier rejoint le plan suivant. La page obtenue contient les tracés, mesures et renvois nécessaires, le dessin et la navigation. Pour reconstruire la [planche publiée](../docs/atelier/README.md), utiliser `docs/atelier/001/tour.html` en sortie.

Les modèles HTML, CSS et JavaScript sont dans [vues](vues/). Les visuels publiés se testent avec `node outils/tests/vues.cjs` après l’[installation de la carte](../docs/cartes/001-v2/fabrication/README.md#préparer-lenvironnement). L’option `--vues` régénère leurs aperçus. Les tests utilisent un Chromium séparé hors connexion. Ils vérifient les vingt téléchargements SVG, les commandes, la rotation, les zooms, les appuis et six formats d’écran. L’usage tactile sur téléphone physique reste à essayer.
