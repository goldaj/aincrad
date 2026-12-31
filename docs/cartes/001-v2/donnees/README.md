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

**Tolbana, références de décor** — La contre-lecture de nuit à 08:01–03 confirme une fontaine sur pelouse, un grand arbre, les façades et la circulation dallée périphérique, avec alternance de grands joints et pavés plus petits ; pas de nature de la lumière déduite. [AJ02 08:03 · fontaine et jardin nocturnes](https://github.com/goldaj/aincrad-visual-references/blob/7fe6a2ac3e45c2185f8bc8ed51ff42acd4360ceb/etages/001/anime/AJ02-0483000-tolbana-fontaine-place-nuit.jpg). À 08:27–33, deux massifs rectangulaires bas encadrent une assise face à une rue pavée, avec des lanternes murales de part et d'autre. [AJ02 08:27 · retrait planté et rue aux lanternes](https://github.com/goldaj/aincrad-visual-references/blob/7fe6a2ac3e45c2185f8bc8ed51ff42acd4360ceb/etages/001/anime/AJ02-0507000-tolbana-rue-retrait-plante.jpg). La scène ne montre pas une liaison continue entre la fontaine et le retrait, ni cap, largeur ou distance. Ce ne sont pas des cotes du dessin ; conserver les choix et la géométrie V2.

Le [script de fabrication](../fabrication/relief.cjs) produit les deux grilles et [leur version locale pour le lecteur](hauteurs.js). La lecture au clic interpole les quatre sommets valides de la maille. Au bord du disque, elle normalise les poids en excluant les sommets de valeur nulle.

## Galeries et tour

**Référence de décor, version manga** — [Progressive 2 JP, chapitre 006, p. 5–30 (Sony)](https://ebookstore.sony.jp/title/10111687/id/LT000024314000386747/) : supports à bases et têtes élargies, lignes horizontales, maçonnerie à grands joints courbes et sol clair ; [lecture détaillée](../../../sources/mangas.md#progressive-manga-1-et-2--aperçus-japonais-sony). Pas de plan, cote ou couleur déduite, et pas de modification des niveaux du dessin.


Les [23 plans en coordonnées locales](interieurs.json) contiennent la grotte d’Horunka, les ruines de Medai, le passage sous la Cité et les vingt niveaux **du même fût**, à l’intérieur du premier plateau. Le colimaçon termine la montée à la dalle du deuxième. Le système métrique est le même qu’à l’extérieur.

| Champ | Lecture |
|---|---|
| `spine` | Suite de points (x, y, z) sur le parcours principal. La longueur `distance` est sa projection horizontale en mètres. |
| `annexes` | Lignes (x, y) de couloirs desservies par le réseau. Leur fond et leur plafond restent à modéliser. |
| `pieces` | Centre (x, y), largeur, profondeur et type de salle. Une enveloppe de dessin peut entourer un sol irrégulier. |
| `stairs` | Indices des deux extrémités d’une volée sur le parcours, depuis zéro, puis nombre de marches proposées. |
| `stations` | Arrêts commentés. Le code `o` désigne un motif attesté et `x` une création. L’adresse de chaque arrêt est libre. |
| `h`, `height` | Dans la tour, altitude du palier et hauteur du niveau avec sa dalle. `prev` et `next` désignent les niveaux raccordés. |
| `sources`, `dims` | Numéros des passages L et identifiants des mesures C à l’appui du plan. `appui` et `dessin` précisent ce qui relève de l’œuvre et de la composition. |

Les deux extrémités de la grotte et des ruines ainsi que les marches de la Cité coïncident avec la surface interpolée à moins de 3 cm dans le modèle numérique. C’est un contrôle des fichiers du projet. Les livres ne donnent pas cette précision. Les mouvements verticaux dans les cages d’escalier entre niveaux sont représentés par des paliers sur le même axe.

La grotte fait 488 m au sol et sa chambre mesure environ 20 × 35 m. Les ruines s’étendent sur 421 m de trajet. Les marches de la Cité conduisent sur 674 m jusqu’au socle du cube. La montée dans la tour emprunte 19 niveaux de 4,6 m et un dernier volume de 12,6 m. Les parcours horizontaux dans le fût totalisent 7,85 km, hors colimaçons. Les longueurs des parcours, la distribution et les altitudes sont entièrement proposées.

## Chemins mesurés

Les [16 parcours](itineraires.json) assemblent 26 tronçons. La section `circuits` en donne l’ordre, la longueur horizontale et les repères proches. Le champ `troncons` fournit le tracé SVG exact `d` et des échantillons de profil. Chaque point contient, dans l’ordre, la distance à plat depuis le départ du tronçon, x vers l’est, y vers le sud et z vers le haut. Les quatre valeurs sont en mètres. Repartir de zéro à chaque tronçon. Pour une distance cumulée, additionner les longueurs des sections déjà franchies.

Les échantillons se suivent à 5 m au plus. Les coudes du parcours souterrain sont aussi conservés. Une altitude provient du terrain interpolé, sauf dans les galeries où elle suit la ligne du sol et sur le tablier du pont de Tolbana à 13,40 m. Les autres petits ouvrages suivent encore le terrain. Le chemin en plan reste prioritaire pour recalculer une interpolation plus fine. La précision des nombres dépend aussi du moteur de tracé SVG du navigateur.

Le fichier `traces.json` décrit le fond extérieur peint. Le lecteur rajoute les trois coupes `roche`, `colonnes` et `citerne`, et isole les derniers mètres communs des voies occidentale et orientale dans `fin-est`. Utiliser `itineraires.json` pour suivre le circuit complet. La promenade du jardin clos a pour appui une fiction audio. Trois autres trajets reprennent des propositions de lecteurs. Les fiches de lieux permettent toujours de distinguer le motif et la solution dessinée.

| Voie | Départ et arrivée | Distance à plat |
|---|---|---:|
| Horunka | Porte nord-ouest → Tolbana | 9 897 m |
| Rata | Grande porte du nord → Tolbana | 5 025 m |
| Medai | Porte nord-est → Tolbana | 8 481 m |
| Bois de la tour | Tolbana → base du fût | 1 175 m (projet ; [AJ02 10:33 · sentier lumineux](https://github.com/goldaj/aincrad-visual-references/blob/a05bacf542fb370ace86035f0b378dfe426bcbbc/etages/001/anime/AJ02-0633000-bois-sentier-lumineux.jpg), aucune mesure tirée de l'image) |
| Place et districts | Pied sud de l’horloge → terrain de l’est 5 | 2 160 m |
| Sous la Cité | Pied nord-ouest de l’horloge → salle du cube | 1 581 m |
| Pont suspendu | Centre de Tolbana → cour de la ferme | 235 m |

Les contrôles portent sur le réseau parcouru et sur ses rapports avec les emprises enregistrées. Les dimensions des rues de fond, les collisions de volumes, les passages au pied des arbres, les ponts sur les petits cours d’eau et la pente réelle des marches restent à étudier avant un parcours en 3D.

## Extraire un secteur

Dans le lecteur, appuyer sur **B**, viser une toiture ou un point de terrain, choisir 100, 250 ou 500 m, puis « Exporter la zone ». Le JSON `aincrad.zone/1` reste dans le repère du disque. Le centre du cadre sélectionne les objets par la position de leur centre. La grille de terrain déborde parfois de quelques mètres pour encadrer les bords non alignés. Une valeur `null` correspond à un nœud hors du plateau.

Les références E00001 à E22760 correspondent aux lignes de [l’inventaire des emprises](implantations.csv) **sans l’en-tête**, dans cette édition. Elles servent à retrouver un objet dessiné. Les identifiants de lieux sont plus stables pour suivre un motif d’une révision à la suivante. Ne pas traiter une enveloppe de repérage et ses ailes comme des bâtiments habités distincts. Les 450 046 couronnes de la forêt de fond restent dans leur propre fichier.

Le relief, les repères, les emprises et les profils ne décrivent ni les matériaux de rendu ni le maillage final. Les peintures de conception, les [couleurs de la série](../../../../donnees/ambiances.csv) et les [indications de décor](../vues/README.md) donnent les repères visuels.
