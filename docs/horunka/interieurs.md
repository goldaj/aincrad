# Horunka · Les dix portes du village

**[Télécharger la version 0.4.1 pour Windows x64](https://github.com/goldaj/aincrad/releases/download/v0.4.1-horunka/Aincrad-v0.4.1-Windows-x64.zip)** · [Empreinte SHA-256](https://github.com/goldaj/aincrad/releases/download/v0.4.1-horunka/Aincrad-v0.4.1-Windows-x64.zip.sha256) · [Notes de version](https://github.com/goldaj/aincrad/releases/tag/v0.4.1-horunka) · [Essais Windows](#revue-de-direction-sur-pc)

Depuis la grande place de la Cité du Départ, ouvrez **M → Maisons**. Pour partir des environs, choisissez **M → Horunka → Les dix maisons**. La carte vous dépose dans la rue devant la façade. Avancez pour ouvrir la porte. Dans les six maisons à deux niveaux, vous trouverez l’escalier au fond à gauche. Redescendez et revenez au seuil pour ressortir. **R** ramène à la Cité du Départ.

Lancez `Aincrad.exe`, puis choisissez **M → Maisons → Auberge** pour arriver devant l’auberge depuis la grande place. **Tab** commande la mini-carte et **V** en change l’échelle. À l’échelle des alentours, le double cercle repère le bâtiment. La flèche reste à la position du joueur.

[Le plan Maisons, ses dix destinations et la provenance du repère sélectionné](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/maisons.png)

## Visite des dix bâtiments

Le premier soir, l’[extrait consulté de SAO 8](../sources/sao-8.md) permet de compter dix bâtiments visibles. Le projet en a retenu dix pour le village. Le [relevé du premier plateau](../../etages/001.md) et les [repères de la carte](../cartes/001-v2/donnees/reperes.csv) distinguent le rôle des lieux, leurs positions et les choix libres de décor. Les références en traduction gardent un statut provisoire. Les distributions intérieures, le mobilier et la plupart des métiers sont proposés pour la promenade. Les objets restent décoratifs.

| Maisons | À regarder pendant la visite | Ce qui motive le choix |
|---|---|---|
| 01 · Restaurant | La batterie de cuivre surplombe le comptoir. Montez au salon et regardez la place à travers le pignon en saillie. | **L047** situe le restaurant au centre dans la traduction de *The Seventh Day*. Le salon et les tables rondes sont une proposition. |
| 02 · Auberge | Sous le lustre, la vaisselle est dressée face à la marmite. Les clés des chambres sont sous l’escalier. | **L019, L047** pour le motif de l’auberge, distinct du restaurant. |
| 03 · Boutique d’objets | À gauche, le guide ouvert montre un petit itinéraire. À droite, les fioles et le poêle émaillé. | **L034, L019** pour la boutique et les guides. Le dessin du feuillet est original. |
| 04 · Maison de l’est | Suivez les fils du métier à tisser. À l’étage, retrouvez les broderies près de la fenêtre. | Maison et tissage imaginés. |
| 05 · Boutique d’armes | Comparez les gardes des lames, les blasons et les casques. L’enclume donne sur l’atelier extérieur. | **L019** signale ce commerce dans *The First Day*. |
| 06 · Petite étable | Les stalles donnent sur une allée bordée de bottes de foin. Au fond, les harnais reposent sur leurs patères. | **L045, L047** pour l’étable et le foin sec mentionné en traduction. Les loges restent vides. |
| 07 · Logement du sud-est | Près des plantes, montez voir le lit à rideaux et l’herbier. Le feuillet ouvert reprend une des fleurs du paravent. | **L047** situe un logement au sud-est. Son activité horticole est imaginée. |
| 08 · Maison de l’ouest | Sur le tour à pied, la terre est encore striée. Les coupelles contiennent les couleurs des pots terminés. | Atelier de poterie imaginé. |
| 09 · Maison du sud | De la meule au four voûté, on passe devant les sacs de farine et le plan de travail. La chambre domine les champs. | Fournil imaginé sur le chemin des cultures. |
| 10 · Maison du verger | Suivez les pommes des cagettes à la presse à vis, puis le jus jusqu’au baquet. | Pressoir imaginé en bordure des pommiers. |

| [Cuisine et salle du restaurant](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/restaurant.png) | [Râteliers de l’armurerie](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/armurerie.png) |
|---|---|
| **01** · Le service du soir | **05** · L’armurerie |
| [L’allée de l’étable](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/etable.png) | [L’herbier ouvert sur le bureau](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/herbier.png) |
| **06** · Entre les stalles | **07** · Un spécimen de l’herbier |
| [Tour du potier](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/poterie.png) | [Le pain et les tartes du fournil](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/fournil.png) |
| **08** · L’atelier de poterie | **09** · La fournée |
| [La presse et les pommes](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/verger.png) | [Le guide ouvert de la boutique](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/guide.png) |
| **10** · Le pressoir | **03** · Le feuillet illustré |

Le plan provient de l’exécutable Windows. Les détails proviennent du banc de rendu du même projet en Équilibré à 1 440 × 810. Le restaurant est vu le soir. Les autres pièces sont vues de jour. Le [générateur des intérieurs](../../outils/plateau/maisons_village.py) est commun à ces vues et à la promenade.

## Pilote antérieur de trois portes

**[Version 0.4.0 pour Windows](https://github.com/goldaj/aincrad/releases/tag/v0.4.0-interieurs)** · [Promenade extérieure 0.3.5](../plateau/README.md)

Les numéros de cette première visite sont ceux du plan **Horunka**. Ils restent accessibles sur ce plan dans la 0.4.1. Le plan rapproché **Maisons** a sa propre numérotation.

[Les numéros 04, 10 et 11 sur le plan d’Horunka](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/plan.png)

Les trois fiches qui suivent décrivent le pilote et les appuis conservés pour ces lieux.

### 04 · Auberge

Le croissant sur la galerie et les deux battants à rosace situent la porte. La table sous le lustre donne sur le foyer et la marmite. Les clés sont suspendues au lambris sous l’escalier. À l’étage, la baie du salon donne sur le village. La chambre à l’ouest comporte un écritoire et la chambre à l’est deux lits.

[Le foyer, le lustre et la table de l’auberge](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/auberge.png)

**Source du motif.** L’[extrait anglais de SAO 8, The First Day](../sources/sao-8.md) atteste une auberge parmi les dix bâtiments visibles le premier soir. L019 et L047 sont les appuis du repère `auberge-h` dans le [registre de la carte](../cartes/001-v2/donnees/reperes.csv). L’adresse, l’enseigne, la salle et le nombre de chambres relèvent du projet. Le restaurant conserve son emplacement distinct.

### 10 · Boutique d’objets

Passez sous le store rayé. À gauche, un exemplaire ouvert et des piles de guides entourent un plumier. À droite, le comptoir de flacons se détache devant un poêle émaillé. La réserve et un second écritoire occupent l’étage.

[Guides ouverts et reliés, sur le présentoir de gauche](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/guides.png)

**Source du motif.** Le [texte japonais d’Aria, G1 §347–349 et S §348–350](../sources/aria.md), relevé dans le dossier du projet, relie la distribution de guides aux boutiques d’Horunka et de Medai. La [fiche de l’étage](../../etages/001.md) distingue ce passage du témoignage anglais de SAO 8. Le repère `objets-h` conserve L034 et L019. Le lien entre les boutiques n’établit aucun itinéraire direct. Le lieu de présentation, la reliure et les marques graphiques sont proposés ici. Le livre fait partie du décor.

### 11 · Maison de l’est

Repérez le balcon et les jardinières. Le métier à tisser fait face au banc. Les bobines suivent l’appui de la fenêtre. La table de repas est de l’autre côté du tapis. Le grenier comprend le couchage, le linge et un bureau.

[Métier à tisser et fils en fin de journée](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/interieurs/metier.png)

**Création du projet.** La maison `maison-est` reprend le [plan du quartier](../cartes/001-v2/fabrication/quartiers/horunka.json). Le métier et la chambre sont des aménagements imaginés. Les [ruelles et les pâturages décrits dans les extraits traduits](../../etages/001.md) renseignent le cadre du village. Ils n’identifient ni cette adresse ni son occupant.

## Reconnaissance et carte

**Décision du 28 décembre 2026.** La [grille de reconnaissance](../plateau/revue.md#contrôle-de-reconnaissance-des-lieux-emblématiques) s’applique lors d’une intervention qui touche un point d’intérêt ou sa vue d’approche. La recherche générale des planches reste au [registre important](../atelier/feuille-de-route-001.md#lieux-emblématiques-et-points-dintérêt).

- **Corpus examiné.** Les fiches du premier étage, les relevés de SAO 8 et d’Aria, le dossier visuel et les sources d’Horunka n’ont pas fourni de planche identifiée des dix intérieurs dans le premier SAO. Le [nuancier de l’animé](../visuel/nuancier.md) sert à l’ambiance. Aucune concordance visuelle avec une planche précise n’est revendiquée. Réexaminer chaque lieu si une vue de l’animé ou une illustration du light novel est identifiée, en conservant le support, le contexte et les divergences.
- **Arrivée.** Comparer le porche de l’auberge, le store de la boutique et le balcon de la maison depuis la rue, puis regarder dehors à travers les mêmes ouvertures. Les portes suivent les pivots de la façade. Les 28 plants placés dans l’axe du porche ont été répartis dans les deux parterres latéraux, avec le même ancrage au sol. Les plantations des autres jardins sont conservées.
- **Repérage en 0.4.0.** L’auberge réutilise la destination 3, la boutique et la maison ajoutent les indices 82 et 83 en fin de table. Ce sont des indices internes à partir de zéro. Les numéros affichés sont propres à l’onglet Horunka. Les 82 destinations antérieures et les tracés restent en place. Le survol distingue la provenance du motif et le plan intérieur imaginé. Les onze pastilles ont des zones de sélection séparées.
- **Extension en 0.4.1.** Le restaurant réutilise la destination 2. Les indices 84 à 89 ajoutent l’armurerie, l’étable, le logement et les maisons de l’ouest, du sud et du verger. Sur les dix entrées, six motifs ont un appui officiel et quatre maisons relèvent du projet. Les trois portes du pilote et le restaurant restent aussi sur le plan général d’Horunka. Le plan rapproché relie chaque pastille au toit et au pied du perron. L’échelle passe de 50 m à 20 m. À l’échelle la plus proche, la mini-carte situe les dix bâtiments par leur centre.
- **Vues d’approche examinées.** La pomme et la terrasse du restaurant, les armes croisées, le pignon à foin, la glycine du logement, le pignon turquoise à l’ouest, le balcon au sud et l’échelle près du verger permettent de retrouver les portes depuis les rues. Ce sont les choix du modèle de village. Les [sources existantes](../cartes/001-v2/donnees/reperes.csv) ne permettent pas d’en faire des détails officiels.

Le plan du pilote vient de l’exécutable Windows. Les trois détails du pilote proviennent du banc de rendu du même projet, à hauteur d’œil en Équilibré, de jour pour la table et les guides, le soir pour le tissage. Les images montrent la proposition jouable du projet.

## Implantation et fabrication

Le [repère local](fabrication.md#coordonnées-et-références) d’Horunka et les [profils de façade](../../jeu/monde/quartier.json) fixent les cotes. La base du mur est à 2,10 m. Le sol intérieur rejoint le haut du perron à 2,55 m. Les altitudes suivantes sont celles du jeu.

| Identifiant durable | Centre X, Z en m | Angle du plan en rad | Porte en m | Plancher haut en m | Escalier |
|---|---|---:|---:|---:|---|
| `auberge-h` | −41, −25 | −0,45 | 2,30 | 5,876 | 20 marches, recul 5,64 m |
| `objets-h` | 22, −10 | −0,23 | 2,30 | 5,264 | 16 marches, recul 4,512 m |
| `maison-est` | 41, −31 | 0,20 | 1,65 | 5,213 | 16 marches, recul 4,512 m |
| `restaurant` | −1, −13 | −0,04 | 2,30 | 5,621 | 18 marches, recul 5,076 m |
| `armes-h` | −24, 4 | 1,53 | 2,30 | — | Plain-pied |
| `etable` | 55, −9 | 0,03 | 2,30 | — | Plain-pied |
| `logement` | 33, 29 | −0,14 | 1,65 | 5,264 | 16 marches, recul 4,512 m |
| `maison-ouest` | −44, 8 | 0,22 | 1,65 | — | Plain-pied |
| `maison-sud` | −23, 34 | 0,14 | 1,65 | 5,162 | 16 marches, recul 4,512 m |
| `maison-verger` | 16, −33 | −0,06 | 1,65 | — | Plain-pied |

Le tableau reprend l’angle du quartier. Pour travailler face à la porte, le modèle et les contacts tournent ensemble d’un demi-tour lorsque le signe de façade est négatif. Cela concerne l’armurerie, le logement et la maison du sud. Les deux petites guérites de la porte du bois font partie de la clôture du village.

Pour une future sauvegarde, associer `001`, `Horunka`, l’identifiant du bâtiment et le niveau local à une position relative au seuil. Le niveau d’une maison ne change pas le numéro du plateau. Les façades, ouvertures et plans intérieurs partagent déjà le même repère. La sauvegarde des objets et les échanges commerciaux restent à concevoir.

Le [générateur](../../outils/plateau/logis_blender.py) réutilise les [maisons](../../outils/horunka/maisons.py), les [baies](../../outils/horunka/ornements.py) et les [portes](../../outils/horunka/portails.py) du village. Le [mobilier commun](../../outils/plateau/mobilier_logis.py) et les [métiers du village](../../outils/plateau/maisons_village.py) associent les meubles à leur encombrement. Les vantaux emportent ferrures et poignées. Les baies ont une profondeur de mur, du verre translucide et des petits-bois. Les fenêtres et portes-fenêtres laissent voir dehors. Les balcons restent fermés.

Le [chargement local](../../jeu/rendu/logis.gd) prépare le modèle à 51 m, ouvre la coque à moins de 25 m, rétablit celle du village au-delà de 32 m et rend le modèle après 65 m. Les distances sont prises depuis le centre du bâtiment, en retenant le plus proche du regard et du marcheur. Les masques d’occlusion et les volumes pleins sont suspendus pendant la visite. La marche utilise des plans inclinés sous les marches visibles. Le bois reprend le son des pas sur planches. Le vent, les feuilles et le bassin s’atténuent à l’intérieur.

**Références techniques consultées.** Le [guide Godot sur les volumes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) a guidé le choix des boîtes simples pour les murs, les plans inclinés et les meubles. Les guides [lumières et ombres](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) et [éclairage précalculé](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) ont servi à distinguer les apports fixes de ceux qui suivent le foyer et les portes. Les petites sources dynamiques portent sur une couche locale des pièces. Les flammes reprennent le matériau animé de la forge.

Pour les métiers de la 0.4.1, le [tutoriel Blender sur la révolution d’un profil](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html) a servi à construire les vases, de la base au rebord intérieur. Le [guide Godot sur les matériaux 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) distingue rugosité, métal et réflexion. La marmite reçoit une surface mate et un cerclage de cuivre. Les sources se logent dans le verre des lanternes, au-dessus du culot, et leur contribution spéculaire est réduite dans les pièces.

### Reproduire les intérieurs

Utiliser l’[atelier 3D du projet](../../PROJECT_TOOLKIT.md#scènes-3d), Blender 4.5.17 et Godot 4.8. Depuis la racine, les commandes suivantes reconstruisent les plans de voyage et les dix modèles. Travailler dans une copie destinée à la fabrication. Les anciennes maisons pleines restent utilisées à distance.

```powershell
python -B outils/plateau/chemins.py
& $blender -b --factory-startup -t 2 -noaudio --disable-autoexec --python-exit-code 1 --python outils/plateau/logis_blender.py
& $godot --headless --path jeu --import
& $godot --headless --path jeu --fixed-fps 60 --audio-driver Dummy --xr-mode off -- --controle --logis
```

La [scène Blender éditable](../../sources/plateau/LogisHorunka.blend) et [les formes du jeu](../../jeu/monde/logis.json) sont les deux sorties liées. Une retouche en mode Édition peut être [réexportée](../plateau/fabrication.md#réexporter-une-retouche-blender) avec `LogisHorunka`. Si l’emprise change, reprendre aussi les contacts. La répartition des fleurs est enregistrée dans `pieces.bin` par [le générateur des jardins](../../outils/horunka/jardins.py) lors de la [fabrication du village](fabrication.md). La génération isolée des logis conserve ces plantations.

## Revue de direction sur PC

### 0.4.1 · Village complet · 28 décembre 2026

**Décision de livraison.** Les dix entrées, les six escaliers et les quatre plain-pieds sont ouverts pour la visite sur PC. La validation personnelle du propriétaire porte jusqu’ici sur le pilote à trois bâtiments. La visite des dix maisons par le propriétaire reste distincte de cette revue technique et visuelle.

| Contrôle sur la distribution Windows x64 | Résultat et portée |
|---|---|
| `--controle --logis --album-logis` | 198 vérifications réussies, dont 84 enregistrements d’image. Vulkan Forward+, 1 440 × 810 en Équilibré. Pas de simulation réglé à 20 images/s pour les prises de vue. Aucune mesure de fluidité déduite. |
| [Visite à pied](../../jeu/rendu/visite_logis.gd) | 470,84 m cumulés sur les dix allers-retours entre la rue et les pièces. Aucun choc ni appui perdu. Écart vertical maximal observé de 2,82 cm entre pas de physique. Dépose depuis le vol sur le plancher haut à l’est, rétablissement des façades et retour à la Cité contrôlés. |
| `--headless` puis `--controle --court` | 190 vérifications réussies. Départ sur la place, commandes, carte, 90 destinations sur 12 onglets, retour de vol et réglages. |
| Sources éditables | Les dix GLB réexportés depuis la scène enregistrée sont identiques octet pour octet. Les chemins des 23 scènes Blender ont été contrôlés. |
| Distribution | Archive de 688 793 210 octets. Chacun des 15 fichiers a été relu dans l’archive et comparé à l’original. |

**Corrections pendant la visite.** Un coffre réduisait l’accès à l’escalier de la maison de l’est. Il a été retiré. Les six nouvelles arrivées ont été décalées d’environ 62 cm vers la rue pour laisser la porte se refermer au retour. Deux tentures et les suspensions du logement et de l’étable ont été replacées. Les vues rapprochées de jour et du soir ont servi à revoir les boiseries, le linge, la vaisselle, les reflets et l’éclairage. Les trajets parcourent un itinéraire par maison. La visite libre de chaque recoin, l’écoute, le casque physique et les performances d’Ultra ou Max restent à apprécier sur le matériel prévu.

```text
SHA-256  67e39aacc460ab866269045171d4489960c19e0837a03aac69fefac0d15a0800
```

### 0.4.0 · Pilote de trois bâtiments

**0.4.0 · Windows x64 · 28 décembre 2026.** L’[essai de marche](../../jeu/rendu/visite_logis.gd) sélectionne les destinations dans le menu, puis utilise les commandes du marcheur. La capsule parcourt le rez-de-chaussée, monte, fait demi-tour et ressort par le perron. L’itinéraire de l’auberge entre aussi dans une chambre. Une dépose depuis le vol a été contrôlée sur le plancher haut de la maison.

| Contrôle de la distribution | Résultat et portée |
|---|---|
| `--controle --logis --album-logis` | 68 vérifications réussies, dont 29 enregistrements d’image. Vulkan Forward+, 1 440 × 810, Équilibré. Simulation réglée à 20 images par seconde pour la capture. Ce réglage ne mesure pas la fluidité. |
| `--headless` puis `--controle --court` | 179 vérifications réussies, dont le départ dans la Cité, la carte, les destinations, le retour de vol et les réglages. |
| Éditeur et sources | 39 vérifications du parcours sans rendu. Les trois GLB réexportés depuis le fichier Blender enregistré sont identiques octet pour octet. Les 23 scènes contrôlées passent la vérification des chemins locaux. |
| Distribution | 15 fichiers, 662 622 819 octets. L’archive a été relue et comparée aux fichiers livrés. |

**Reprise des défauts.** Le foyer et les étagères gênaient l’approche de la volée. Le panneau fermant le dessous de l’escalier touchait la capsule en haut. Leurs positions ont été corrigées. Le franchissement des marches extérieures provoquait des pertes d’appui en descente. Le plan continu sous les trois dalles les a supprimées. Sur les parcours de l’exécutable, 83,37 m à l’auberge, 53,73 m à la boutique et 53,73 m à la maison ont été parcourus sans choc ni perte d’appui. Le plus grand déplacement vertical observé entre deux instants physiques reste inférieur à 2,9 cm.

**Décision.** Les façades, vues des fenêtres, repères et parcours examinés permettent de livrer les trois visites sur PC. Les sept autres bâtiments du village restent fermés. Une construction étroite ou monumentale doit encore éprouver la méthode avant généralisation. Les tests utilisent une sortie audio muette. L’écoute, le casque physique et les performances d’Ultra ou Max sur le matériel prévu restent ouverts. Le propriétaire a testé les trois bâtiments et apprécie la visite. Il signale des détails graphiques perfectibles dans certaines pièces, sans préciser lesquels, et demande d’ouvrir les sept autres bâtiments.

```text
SHA-256  7ab8e77542d8cb0b7decf21e710d7c9eda89571e8702a6e9ccbafabc40853dd5
```
