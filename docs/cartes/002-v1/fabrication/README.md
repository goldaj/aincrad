# Produire et contrôler la carte du deuxième plateau

[Lecteur](../README.md) · [Conventions](../donnees/README.md) · [Peintures](illustrations.md) · [Contrôles](controles.md) · [Outils communs](../../../../outils/README.md)

La lecture de [index.html](../index.html) ne demande ni serveur ni installation. Les instructions ci-dessous concernent la modification des fichiers de l’édition.

## Préparer l’environnement

Depuis ce dossier, utiliser Node.js 24 et Python 3.10 ou plus récent. Les versions utilisées pour le tirage sont consignées dans [le contrôle](controles.md). Les commandes d’exemple sont en PowerShell.

```powershell
$env:npm_config_cache = 'D:\Codex\caches\npm'
$env:PLAYWRIGHT_BROWSERS_PATH = 'D:\Codex\caches\ms-playwright'
$env:AINCRAD_CACHE = 'D:\Codex\tmp\aincrad-002\cache'
$env:PYTHONUTF8 = '1'
npm ci
```

Le test de navigation emploie la bibliothèque `playwright-core` dans un navigateur sans fenêtre. Donner le chemin d’un exécutable Chromium local dans `AINCRAD_CHROME` ou utiliser le cache de Playwright. Si nécessaire, `npx playwright-core install chromium` prépare ce dernier. Les contrôles se déroulent hors ligne. Le répertoire `AINCRAD_CACHE` est facultatif. Il conserve le champ de teintes et de hauteurs, recalculé quand ses entrées changent. Ne pas le publier.

## Refaire une partie de la carte

| Travail | Fichiers à modifier | À lancer depuis ce dossier |
| --- | --- | --- |
| Appui, note locale, repère | Registres à la racine, [reperes.txt](reperes.txt), [choix.py](choix.py) | `npm run preparer`. Mettre aussi à jour les vues qui contiennent ces notices. |
| Plan en coupe ou étage de la tour | [interieurs.cjs](interieurs.cjs) et [coupes.js](../coupes.js) | `npm run preparer`, puis `npm run profils` si une ligne change et `npm run tour` pour la tour. |
| Planche de détails | [plans.js](../plans.js) | Ouvrir `../index.html#plan:fenetre` ou la planche concernée. Contrôler le SVG et ses renvois. |
| Parcours, couleur, liste de vues | [lectures.js](../lectures.js) | `npm run profils` si le métrage change. Vérifier la concordance des [décors](../vues/README.md). |
| Maisons, ruelles, objets fixes | [bourgs.cjs](bourgs.cjs) et [sites.cjs](sites.cjs) | `node --expose-gc rendu.cjs donnees`, puis `node voies.cjs` et `npm run preparer`. Recadrer et redessiner les tuiles affectées. |
| Déplacement d’un axe ou changement du terrain | [geographie.cjs](geographie.cjs), [relief.cjs](relief.cjs), [teintes.cjs](teintes.cjs), [paysage.cjs](paysage.cjs) | Contrôler d’abord un secteur puis refaire l’ensemble. La pente influe sur les ombres et sur le semis. |
| Motif de lecture désactivable | [apports.js](../apports.js) | `node --expose-gc rendu.cjs donnees`, `npm run preparer` et `node --expose-gc publier.cjs`. Si le masque d’arbres ou la liste des tuiles change, redessiner aussi les secteurs touchés. |

Exemple de reprise depuis **la racine du dépôt** pour le centre d’Urbus.

```powershell
$carte = 'docs/cartes/002-v1'
python -B outils/aincrad.py --carte $carte inventaire urbus
python -B outils/aincrad.py --carte $carte tuiles --lieu urbus --cote 250 --marge 25
python -B outils/aincrad.py --carte $carte extraire --lieu urbus --cote 250 --sortie 'D:\Codex\tmp\urbus-250.json'
```

Dans le dossier `fabrication`, le second appel conduit à `node --expose-gc rendu.cjs 13 14 d175 d176 d215 d216`. Vérifier les ombres et la continuité avec les tuiles voisines. Un déplacement doit couvrir l’ancienne et la nouvelle adresse. Après les tuiles, réassembler le tirage par `node --expose-gc publier.cjs`. En cas de retrait d’une tuile de détail, comparer son numéro à la nouvelle liste du registre avant d’archiver l’ancien tirage hors du dossier de diffusion.

Pour un essai à l’échelle de l’objet, `node --expose-gc rendu.cjs essai` place des vues de contrôle dans le cache si la variable est définie. Les vues de production restent inchangées. `node teintes.cjs "D:\Codex\tmp\guide-002.png"` régénère le guide de coloration brut et les trois grilles de hauteur. Ce guide n’est pas le dessin publié.

## Refaire l’édition complète

```powershell
npm run reconstruire
```

Cette commande refait les tuiles, les tirages, les registres, les profils, les deux études de volume, le lecteur compact et son ZIP. Elle se termine par la recette. Pour isoler une étape, suivre cet ordre.

1. `npm run dessiner` produit le terrain, les 769 emprises, le registre des houppiers et les voies, puis les 100 tuiles générales et les 118 gros plans. Il réunit les tirages de diffusion. La grille de détail contient 40 colonnes. Les fichiers d’une même colonne n’ont pas tous une vue fine. Le fond général reste disponible partout.
2. `npm run preparer` reconstruit les 25 plans, les CSV et le catalogue du lecteur. [ordre-lectures.txt](ordre-lectures.txt) ancre les numéros L sur le champ `repere`, indépendamment de l’ordre des lignes du registre. Un nouveau passage ou un changement de ce champ exige une vérification des renvois. Conserver les numéros déjà cités. Le contrôle de superficie lit la ligne 002 de [superficies.csv](../../../../donnees/superficies.csv).
3. `npm run profils` mesure les tracés SVG tels que les suit le navigateur. Les tronçons partagés ne sont écrits qu’une fois. L’export conserve séparément les deux cotes d’une montée verticale.
4. `npm run atelier` prépare [la tour](../../../atelier/002/tour.html) et [le relief](../../../atelier/002/terrain.html) à partir de [atelier.json](../atelier.json). En parallèle, la carte plane reste une entrée utilisable sans WebGL.
5. `npm run autonome` intègre les vues, le code et les images, puis crée une archive à une entrée. Pour réutiliser seulement les miniatures déjà calculées, employer `node autonome.cjs ../Aincrad-02.html "$env:AINCRAD_CACHE\compact"` puis `python -B archive.py`. La clé de chaque miniature dépend des octets de la tuile, de la taille, de la qualité et de la version de Sharp.
6. `npm run recette` contrôle les renvois et les raccords, les fichiers de terrain, les voies et les deux lecteurs dans Chromium. `npm run vues` actualise les captures de présentation de la version détaillée. Regarder les captures avant de les publier.

Les deux éditions du lecteur ont le même repère. Les tuiles détaillées originales de 2 090 px couvrent 1 045 m ou 261,25 m, soit 2 ou 8 px/m. Le fichier unique réduit les deux familles à 938 et 1 240 px. Les mesures reposent sur les données vectorielles et la grille. La réduction des images ne change aucune distance.

## Méthodes et outils partagés

La [leçon sur les terrains de Red Blob Games](https://www.redblobgames.com/maps/terrain-from-noise/) a guidé la combinaison de variations à plusieurs échelles. Les hautes tables ont leurs propres contours, pentes et gradins. Les vallons, l’ovale, les seuils et les talus suivent ensuite les relations entre lieux. La [leçon MDN sur Canvas](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas) a servi pour préparer les motifs une fois, les répartir spatialement et n’afficher que les tuiles du cadre actif.

Les deux premiers plateaux partagent les [pinceaux](../../../../outils/cartographie/pinceaux.cjs) et les [motifs végétaux](../../../../outils/cartographie/feuilles.cjs). Chaque édition fournit son propre module de dessin installé localement. Le [générateur de galeries](../../../../outils/cartographie/labyrinthe.cjs) accepte la maille, les paliers, le centre et la graine du niveau. L’[écriture des grilles](../../../../outils/cartographie/grille.cjs) garde le même format au changement de diamètre. Les choix propres au 2ᵉ, en particulier les 86 formes de base des reliefs en table et les trous ouverts dans les couronnes, restent dans ce dossier.

La composition associe la [matière peinte](tables.png) aux ombres calculées à 2,50 m, puis ajoute à l’échelle métrique les voies, les bosquets et les lieux. Les 10 km du guide de peinture, les 10 450 m du cadre avec marges et les **9 920 m du disque** ont chacun un rôle distinct. Les heures de déplacement des récits, les échelles d’affichage et les pixels du guide ne fixent aucune altitude.
