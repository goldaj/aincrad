# Données de dessin du premier plateau

[Notice de la carte](../README.md) · [Dossier des textes](../../../sources/README.md) · [Registre des écarts](../../../divergences.md) · [Mesures](../../cotes.md#étage-001)

Les points, angles, surfaces, altitudes proposées et dimensions de dessin sont des choix du projet. Les seules cotes issues des passages identifiés portent un identifiant C. Une description du lieu peut être précise sans que son adresse le soit. La géographie de SAO 1 est prioritaire. La Cité touche la pointe sud et occupe 15,71 km² dans le dessin. Son emplacement est confirmé en japonais, sa superficie repose sur l’ordre de grandeur traduit d’un cinquième, en attente de vérification du passage original.

## Lire les fichiers

- [122 repères](reperes.csv) avec ce que montrent les œuvres, les apports de lecteurs, les choix du dessin et les renvois aux sources. « Œuvre officielle » indique l’origine du motif. Le statut du passage, y compris les variantes, est dans la table suivante. Le rayon sert à sélectionner le voisinage sur la carte.
- [147 observations](lectures.csv) dans l’ordre de l’édition II. L001 à L147 sont les clefs de liaison de cette édition. Consulter séparément le périmètre, l’usage et le niveau de vérification. La ligne L054 concerne le Nouvel Aincrad d’ALO et reste hors implantation.
- [Noms japonais](../../../../donnees/lieux.csv), [sources](../../../../donnees/sources.csv), [mesures C](../../../../donnees/cotes.csv), [propositions F](../../../../donnees/propositions_fans.csv) et [couleurs de l’animé](../../../../donnees/ambiances.csv) restent dans les registres de l’atlas.
- [Voies et implantation](traces.json) avec les polylignes de contrôle, le tracé SVG adouci `d`, les points d’arrêt, les rues, la rivière, les tabliers, la liste des options et les numéros des tuiles fines. Le type `trajet` indique un parcours appuyé sur un récit. Le chemin exact est proposé. Les segments de type `projet` ferment des lacunes. Les pistes `fans` sont désactivables. Les quartiers relèvent du type `ville`. L’ouverture de la grotte, les ruines, les escaliers et les étages d’un bâtiment ne se traitent pas comme des rues.
- [Objets de dessin](implantations.csv) pour les éléments relevés au passage des pinceaux. Chaque ligne est un centre et une emprise ou une couronne, sans hauteur ni collision. Le nombre de dessins de toiture ne compte pas les habitations. Une église, par exemple, comprend un volume de repérage, une nef et des ailes. D’autres motifs, comme la pierre ou les auvents, sont dessinés directement dans les scripts.
- [Végétation de fond](foret.csv.gz) au format CSV compressé avec gzip. Le rayon est celui d’une couronne de dessin, pas le rayon d’un tronc physique. Des couronnes et des ombres peuvent se chevaucher.
- [Compilation locale](atlas.js) chargée directement par le lecteur. Les 122 fiches renvoient à 84 appuis, 85 références, cinq contributions de lecteurs, 12 palettes, 12 entrées de noms et 20 mesures retenues. Le lecteur prend ses décisions dans [choix.py](../fabrication/choix.py). Les 69 dossiers d’écarts, 147 observations, 221 références consultées ou citées, 12 propositions de fans et 27 cotes restent dans les archives. Chaque numéro L garde son sens dans les deux ensembles. Les images et les textes des œuvres ne sont pas redistribués.

## Mesurer un emplacement

L’origine (0, 0) est au centre du disque, x croît vers l’est, y vers le sud. Les distances sont en mètres. L’angle de rotation des objets augmente dans le sens horaire. La feuille de 10 450 m de côté ajoute une marge de 225 m au disque de rayon 5 000 m.

Pour une mosaïque à N colonnes et une tuile de numéro i, prendre comme origine nord-ouest le point `((i % N) × 10450/N − 5225, floor(i/N) × 10450/N − 5225)`. N vaut 10 pour les 100 tuiles de 1 045 m et 40 pour les 109 gros plans de 261,25 m. Le canevas de chaque tuile mesure 2 090 pixels de côté. Le pas est donc de 50 cm ou de 12,5 cm. À ces échelles, la précision du dessin et celle des sources restent distinctes.

## Notes locales

Les deux notes sont des appréciations de conception par pas de cinq points. **Implantation** mesure l’appui concernant la position relative du motif, de la simple adresse arbitraire au point cardinal explicite. **Détail** mesure la part du dessin défendue par une description ou une image précise. Un emplacement proposé sur le seul dessin peut donc être très détaillé sans dépasser 5 ou 10 % d’appui. Les cases en dehors des secteurs décrits prennent 15 et 5. Ces chiffres ne sont ni des probabilités mesurées ni des proportions de mètres carrés.

Les notes générales de la [fiche 001](../../../../etages/001.md) évaluent le dossier documentaire et la capacité à extrapoler. Elles n’interviennent pas dans la génération des objets. La V2 relève notamment l’implantation de Rēzeru de 20 à 70 et le détail de 10 à 30 en raison des indications du livret traduit. Les positions des maisons restent libres. L’église de l’est 7 passe de la zone large de la V1 à un repère de parc et un repère de bâtiment. L’ancienne traversée de rivière n’est plus imposée.

## Hauteurs interprétées

La [grille PNG 16 bits](hauteurs.png) et la [grille brute R16 compressée](hauteurs.r16.gz) contiennent les mêmes 1 001 × 1 001 échantillons, en ligne du nord vers le sud et de l’ouest vers l’est. La première case est en (−5 000, −5 000), le pas vaut 10 m et le centre est en (0, 0). Décompresser le R16 avec gzip et lire des entiers non signés de 16 bits, octet faible d’abord. Dans les deux fichiers, 0 signifie « hors du disque ». Pour toute autre valeur n, la hauteur en mètres vaut `(n − 6400) / 100`. Pour le PNG, désactiver la correction de gamma. Les centimètres sont une unité de stockage.

Le zéro du projet est la prairie de l’ouest. Du point de vue du roman, la sous-face de la dalle supérieure se voit à 100 m au-dessus de cette prairie. Les collines, le rebord et la pente des accès sont dessinés pour le projet. Tolbana occupe une terrasse à 13,40 m, les deux rives portant le tablier du pont. Le terrain nu descend sous celui-ci. Le fût repose à 0 m. Les altitudes des grands plans d’eau sont celles de la surface. Les fonds des lacs, le lit précis des rivières, les petits ouvrages, les étages des bâtiments et les collisions ne sont pas décrits par cette grille.

Le [script de fabrication](../fabrication/relief.cjs) produit les deux grilles et [leur version locale pour le lecteur](hauteurs.js). La lecture au clic interpole les quatre sommets valides de la maille. Au bord du disque, elle normalise les poids en excluant les sommets de valeur nulle.
