# Produire et contrôler la deuxième édition

[Carte](../README.md) · [Données](../donnees/README.md) · [Décors](../vues/README.md) · [Consignes de peinture](illustrations.md)

Pour une simple lecture, ouvrez `../index.html` dans un navigateur. Les étapes ci-dessous servent à refaire une édition à partir des registres, du dessin et des images du dépôt. Le projet a été vérifié avec Node.js 24 et Python 3.10 ou plus récent. La compilation des registres utilise la bibliothèque standard de Python.

## Préparer l’environnement

Depuis ce dossier, installer les dépendances épinglées par `npm ci`. Le dessin utilise `@napi-rs/canvas` et `sharp`. Le contrôle automatique du lecteur utilise `playwright-core` en mode sans fenêtre. Indiquer un navigateur Chromium existant dans la variable d’environnement `AINCRAD_CHROME` ou utiliser un Chromium compatible installé dans le cache de Playwright. Si nécessaire, `npx playwright-core install chromium` le prépare. Les tests ne démarrent aucune application de bureau et le contexte de navigation reste hors ligne.

## Modifier puis vérifier

| Modification | Entrée éditable | Commande depuis ce dossier |
|---|---|---|
| Fiche, source ou choix retenu | [Repères](reperes.txt), [sélection](choix.py), registres à la racine | `python catalogue.py` |
| Courbes de terrain ou coupes intérieures | [Relief](relief.cjs), [intérieurs](interieurs.cjs) | `npm run preparer` puis `npm run profils` |
| Emplacement, chemins, ville, végétation | [Géographie](geographie.cjs), [Cité](cite.cjs), [sites](sites.cjs), [paysage](paysage.cjs) | `npm run dessiner` puis `npm run preparer` et `npm run profils` |
| Feuilles de plans, fiches, calques | [Plans](../plans.js), [lectures](../lectures.js), [interface](../atlas.js), [carte](../carte.js) | `npm run navigation` |
| Études de volumes | [Profil du village](quartiers/horunka.json), [plans de la tour](interieurs.cjs), [modèles de pages](../../../../outils/vues/) | `npm run atelier` pour les trois, `npm run horunka`, `npm run tour` ou `npm run terrain` pour une seule |
| Version transportable | Dernier état du lecteur, des études et des tuiles | `npm run autonome` puis `npm run recette` |

Les commandes de dessin écrivent les fichiers diffusés. Vérifier les changements locaux avant une régénération. La mosaïque complète est l’étape la plus lente. Pour un essai, `node --expose-gc rendu.cjs 52 d809` ne recalcule que les numéros demandés. Choisissez des indices réels dans [traces.json](../donnees/traces.json). La commande `node --expose-gc rendu.cjs donnees` réécrit seulement l’inventaire des objets, des arbres et des chemins extérieurs. Après une retouche de tuile, `node publier.cjs` réassemble les trois tirages. La version détaillée lit directement les fichiers de ce dossier et des dossiers voisins.

## Refaire une édition complète

```sh
npm ci
npm run dessiner
npm run preparer
npm run atelier
node navigation.cjs --export --vues
npm run autonome
node ../../../../outils/tests/vues.cjs --vues
npm run recette
```

Le lecteur conserve le cadrage métrique de la première carte. Le calcul du fond dépend de [la peinture du relief de la V1](../../001-v1/fabrication/relief.png) et [des zones de lecture initiales](../../001-v1/zones.js). Les études de décor de la deuxième édition sont conservées dans [vues](../vues/README.md). Elles ont été dessinées avec ImageGen. Relancer les commandes n’appelle aucun service de génération. Le dépôt ne contient pas les photogrammes de contrôle ni le texte intégral des livres.

La numérotation des passages L suit [ordre-lectures.txt](ordre-lectures.txt). L’empreinte de chaque repère permet de vérifier que la numérotation reste compatible avec le registre. Si un passage est ajouté ou si son repère change, relier la nouvelle entrée aux fiches avant de modifier cette liste. Le registre complet reste dans `lectures.csv`. La [sélection du lecteur](choix.py) n’expose qu’une géographie. L’index JS des emprises conserve exactement les décimales du CSV.

## Contrôles de livraison

- `npm test` vérifie les renvois, l’aire de la ville, les décimales des emprises, le cercle du terrain, l’identité des trois déclinaisons de la grille, les salles, les branches, les paliers, les itinéraires enregistrés et les dimensions des images.
- `node vegetation-test.cjs` ajoute une trouée d’essai en mémoire et s’assure que les arbres hors de son voisinage n’ont pas bougé. La graine du tirage dépend de la cellule locale.
- `node navigation.cjs --export` ouvre la carte détaillée dans Chromium isolé, exerce les boutons et les téléchargements et écrit les profils réellement utilisés par le navigateur. `--vues` ajoute les quatre illustrations de la notice. Sans ces options le contrôle ne réécrit aucun fichier publié.
- `node navigation.cjs --autonome` contrôle les deux versions hors connexion, y compris les écrans étroits. Le test détaillé échantillonne les cheminements extérieurs tous les 75 cm au plus en tenant compte de la largeur. Les trois portes de sortie et le tablier sur lequel on marche sont des passages permis. Les arbres demandent un futur relevé des troncs. Les bifurcations et la hauteur des seuils ont des vérifications séparées.
- `npm run atelier` reconstitue les trois études de [l’atelier](../../../atelier/README.md) et le GLB d’Horunka depuis le relevé de 250 m. Le fichier autonome intègre ces trois pages et le GLB d’Horunka. Le terrain est assemblé à la demande dans le navigateur à partir de la grille et du tirage. Régénérer les études avant de l’assembler. [Détail des commandes](../../../../outils/README.md).
- `npm run essai-atelier` lance les tests Python et les essais hors ligne des vues. Ils sont inclus dans `npm run recette`. Pour valider le rendu 3D, le Chromium de test doit pouvoir utiliser WebGL 2, y compris par rendu logiciel. Le test vérifie aussi le mode sans WebGL 2.
- `python archive.py` place uniquement le lecteur HTML dans une archive ZIP. `python archive.py --verifier` relit son contenu et le compare octet par octet au fichier testé. La version ZIP permet une récupération directe depuis GitHub, qui affiche parfois la source d’un HTML brut.
- `node autonome.cjs chemin-de-sortie.html dossier-de-cache` garde facultativement des copies réduites de tuiles hors du dépôt. Ce cache est identifié par le contenu et les paramètres d’encodage. La copie portable emploie les mêmes fiches, coordonnées et profils. Les tuiles de 2 090 px passent à 836 px pour le paysage et à 1 092 px pour les gros plans.

Les assertions mesurent la cohérence interne de cette édition. La fiabilité d’un fait relève de sa source. Un chemin continu en plan reste à valider avec les volumes en trois dimensions.

## Quartier partagé entre le dessin et la maquette

Le [profil d’Horunka](quartiers/horunka.json) porte les dix rectangles de toiture, les chemins locaux, les quatre parcelles, les enclos et plusieurs détails. Les positions sont relatives au centre du village, avec x est et y sud en mètres. Le cinquième nombre du tableau `plan` est l’angle en radians horaires. [Les pinceaux](pinceaux.cjs) et les [sites](sites.cjs) reprennent les mêmes emprises que la modélisation. Le CSV du lecteur les exprime en coordonnées de plateau et en degrés au centième.

La forme de toiture et le côté de la cheminée sont fixés pour chaque bâtiment. L’ancien tirage pseudo-aléatoire reste consommé pour préserver les motifs voisins. `facade` désigne le côté de la porte sur l’axe local y. `egout` et `faite` donnent les hauteurs proposées en mètres au-dessus du terrain. Les variantes d’élévation ne changent aucune mesure de l’œuvre.

Après retouche de ce quartier, extraire le cadre de 250 m et régénérer son étude de volumes. Pour le dessin, utiliser les commandes de [l’atelier](../../../../outils/README.md) et contrôler les feuilles touchées. La position des trois sorties au-delà de la zone bâtie reste dans [la géographie générale](geographie.cjs).

Le champ facultatif `retrait` recule les façades sous les rives du toit. Pour le logement du sud-est, le projet prévoit 1,48 m au lieu des 0,68 m employés sur les autres volumes. Cette disposition libère le bord de la rue au pied du perron.

Relancer depuis la racine `python -B -m unittest discover -s outils/tests -p "test_voies.py"`. Le [contrôle des voies](../../../../outils/atelier/voies.py) teste les cinq tracés locaux et les prolongements de trois pistes de la carte. Il considère la largeur peinte hors ombre, soit 1,16 fois la largeur nominale. L’axe de chaque polyligne est sondé tous les 10 cm au plus. On vérifie les rectangles de toiture, les perrons, les auvents, les poteaux de façade, le pied des deux montants de la porte et les troncs proposés. La marge de 5 cm correspond au demi-pas du contrôle, sur la polyligne choisie. Ce test local en plan ne simule ni les déplacements d’un joueur, ni les collisions dans le volume. Les anciens conflits de la venelle et du perron font partie des tests négatifs.
