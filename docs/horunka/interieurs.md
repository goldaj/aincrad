# Horunka · Trois portes ouvertes

**[Télécharger le pilote 0.4.0 pour Windows x64](https://github.com/goldaj/aincrad/releases/download/v0.4.0-interieurs/Aincrad-v0.4.0-Windows-x64.zip)** · [Somme SHA-256](https://github.com/goldaj/aincrad/releases/download/v0.4.0-interieurs/Aincrad-v0.4.0-Windows-x64.zip.sha256) · [Promenade extérieure 0.3.5](../plateau/README.md) · [Revue de direction](#revue-de-direction-sur-pc)

Depuis la grande place, appuyez sur **M** puis choisissez **Horunka**. Les trois numéros à double cercle mènent dans la rue devant une porte. Approchez à pied pour l’ouvrir. Le départ de l’escalier se trouve à gauche, au fond de la pièce. Les battants s’ouvrent aussi pour ressortir. **R** ramène à la Cité du Départ.

Le lanceur facultatif `Aincrad-Horunka.cmd` commence directement devant l’auberge. Il vaut pour cette ouverture du jeu. L’exécutable habituel `Aincrad.exe` garde la grande place. **Tab** commande la mini-carte et **V** en change l’échelle. À l’échelle des alentours, le double cercle repère le bâtiment. La flèche reste à la position du joueur.

[![Les numéros 04, 10 et 11 sur le plan d’Horunka](interieurs/plan.png)](interieurs/plan.png)

## Trois visites et leurs appuis

### 04 · Auberge

Le croissant sur la galerie et les deux battants à rosace situent la porte. La table sous le lustre donne sur le foyer et la marmite. Les clés sont suspendues au lambris sous l’escalier. À l’étage, la baie du salon donne sur le village. La chambre à l’ouest comporte un écritoire et la chambre à l’est deux lits.

[![Le foyer, le lustre et la table de l’auberge](interieurs/auberge.png)](interieurs/auberge.png)

**Source du motif.** L’[extrait anglais de SAO 8, The First Day](../sources/sao-8.md) atteste une auberge parmi les dix bâtiments visibles le premier soir. L019 et L047 sont les appuis du repère `auberge-h` dans le [registre de la carte](../cartes/001-v2/donnees/reperes.csv). L’adresse, l’enseigne, la salle et le nombre de chambres relèvent du projet. Le restaurant conserve son emplacement distinct.

### 10 · Boutique d’objets

Passez sous le store rayé. À gauche, un exemplaire ouvert et des piles de guides entourent un plumier. À droite, le comptoir de flacons se détache devant un poêle émaillé. La réserve et un second écritoire occupent l’étage.

[![Guides ouverts et reliés, sur le présentoir de gauche](interieurs/guides.png)](interieurs/guides.png)

**Source du motif.** Le [texte japonais d’Aria, G1 §347–349 et S §348–350](../sources/aria.md), relevé dans le dossier du projet, relie la distribution de guides aux boutiques d’Horunka et de Medai. La [fiche de l’étage](../../etages/001.md) distingue ce passage du témoignage anglais de SAO 8. Le repère `objets-h` conserve L034 et L019. Le lien entre les boutiques n’établit aucun itinéraire direct. Le lieu de présentation, la reliure et les marques graphiques sont proposés ici. Le livre fait partie du décor.

### 11 · Maison de l’est

Repérez le balcon et les jardinières. Le métier à tisser fait face au banc. Les bobines suivent l’appui de la fenêtre. La table de repas est de l’autre côté du tapis. Le grenier comprend le couchage, le linge et un bureau.

[![Métier à tisser et fils en fin de journée](interieurs/metier.png)](interieurs/metier.png)

**Création du projet.** La maison `maison-est` reprend le [plan du quartier](../cartes/001-v2/fabrication/quartiers/horunka.json). Le métier et la chambre sont des aménagements imaginés. Les [ruelles et les pâturages décrits dans les extraits traduits](../../etages/001.md) renseignent le cadre du village. Ils n’identifient ni cette adresse ni son occupant.

## Reconnaissance et carte

**Décision du 28 décembre 2026.** La [grille de reconnaissance](../plateau/revue.md#contrôle-de-reconnaissance-des-lieux-emblématiques) s’applique lors d’une intervention qui touche un point d’intérêt ou sa vue d’approche. La recherche générale des planches reste au [registre important](../atelier/feuille-de-route-001.md#lieux-emblématiques-et-points-dintérêt).

- **Corpus examiné.** Les fiches du premier étage, les relevés de SAO 8 et d’Aria, le dossier visuel et les sources d’Horunka n’ont pas fourni de planche identifiée de ces trois intérieurs. Le [nuancier de l’animé](../visuel/nuancier.md) sert à l’ambiance. Aucune concordance visuelle avec une planche précise n’est revendiquée. Réexaminer chaque lieu si une vue de l’animé ou une illustration du light novel est identifiée, en conservant le support, le contexte et les divergences.
- **Arrivée.** Comparer le porche de l’auberge, le store de la boutique et le balcon de la maison depuis la rue, puis regarder dehors à travers les mêmes ouvertures. Les portes suivent les pivots de la façade. Les 28 plants placés dans l’axe du porche ont été répartis dans les deux parterres latéraux, avec le même ancrage au sol. Les plantations des autres jardins sont conservées.
- **Repérage.** L’auberge réutilise la destination 3, la boutique et la maison ajoutent les indices 82 et 83 en fin de table. Ce sont des indices internes à partir de zéro. Les numéros affichés sont propres à l’onglet Horunka. Les 82 destinations antérieures et les tracés restent en place. Le survol distingue la provenance du motif et le plan intérieur imaginé. Les onze pastilles ont des zones de sélection séparées.

Le plan ci-dessus vient de l’exécutable Windows. Les trois détails proviennent du banc de rendu du même projet, à hauteur d’œil en Équilibré, de jour pour la table et les guides, le soir pour le tissage. Les images montrent la proposition jouable du projet.

## Implantation et fabrication

Le [repère local](fabrication.md#coordonnées-et-références) d’Horunka et les [profils de façade](../../jeu/monde/quartier.json) fixent les cotes. La base du mur est à 2,10 m. Le sol intérieur rejoint le haut du perron à 2,55 m. Les altitudes suivantes sont celles du jeu.

| Identifiant durable | Centre X, Z en m | Angle du plan en rad | Porte en m | Plancher haut en m | Escalier |
|---|---|---:|---:|---:|---|
| `auberge-h` | −41, −25 | −0,45 | 2,30 | 5,876 | 20 marches, recul 5,64 m |
| `objets-h` | 22, −10 | −0,23 | 2,30 | 5,264 | 16 marches, recul 4,512 m |
| `maison-est` | 41, −31 | 0,20 | 1,65 | 5,213 | 16 marches, recul 4,512 m |

Pour une future sauvegarde, associer `001`, `Horunka`, l’identifiant du bâtiment et le niveau local à une position relative au seuil. Le niveau d’une maison ne change pas le numéro du plateau. Les façades, ouvertures et plans intérieurs partagent déjà le même repère. La sauvegarde des objets et les échanges commerciaux restent à concevoir.

Le [générateur](../../outils/plateau/logis_blender.py) réutilise les [maisons](../../outils/horunka/maisons.py), les [baies](../../outils/horunka/ornements.py) et les [portes](../../outils/horunka/portails.py) du village. Le [mobilier](../../outils/plateau/mobilier_logis.py) associe chaque meuble à son encombrement. Les vantaux emportent ferrures et poignées. Les baies ont une profondeur de mur, du verre translucide et des petits-bois. Les fenêtres et portes-fenêtres laissent voir dehors. Les balcons restent fermés.

Le [chargement local](../../jeu/rendu/logis.gd) prépare le modèle à 51 m, ouvre la coque à moins de 25 m, rétablit celle du village au-delà de 32 m et rend le modèle après 65 m. Les distances sont prises depuis le centre du bâtiment, en retenant le plus proche du regard et du marcheur. Les masques d’occlusion et les volumes pleins sont suspendus pendant la visite. La marche utilise des plans inclinés sous les marches visibles. Le bois reprend le son des pas sur planches. Le vent, les feuilles et le bassin s’atténuent à l’intérieur.

**Références techniques consultées.** Le [guide Godot sur les volumes de collision](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) a guidé le choix des boîtes simples pour les murs, les plans inclinés et les meubles. Les guides [lumières et ombres](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) et [éclairage précalculé](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) ont servi à distinguer les apports fixes de ceux qui suivent le foyer et les portes. Les petites sources dynamiques portent sur une couche locale des pièces. Les flammes reprennent le matériau animé de la forge.

### Reproduire le pilote

Utiliser l’[atelier 3D du projet](../../PROJECT_TOOLKIT.md#scènes-3d), Blender 4.5.17 et Godot 4.8. Depuis la racine, les commandes suivantes reconstruisent les plans de voyage et les trois modèles. Travailler dans une copie destinée à la fabrication. Les anciennes maisons pleines restent utilisées à distance.

```powershell
python -B outils/plateau/chemins.py
& $blender -b --factory-startup -t 2 -noaudio --disable-autoexec --python-exit-code 1 --python outils/plateau/logis_blender.py
& $godot --headless --path jeu --import
& $godot --headless --path jeu --fixed-fps 60 --audio-driver Dummy --xr-mode off -- --controle --logis
```

La [scène Blender éditable](../../sources/plateau/LogisHorunka.blend) et [les formes du jeu](../../jeu/monde/logis.json) sont les deux sorties liées. Une retouche en mode Édition peut être [réexportée](../plateau/fabrication.md#réexporter-une-retouche-blender) avec `LogisHorunka`. Si l’emprise change, reprendre aussi les contacts. La répartition des fleurs est enregistrée dans `pieces.bin` par [le générateur des jardins](../../outils/horunka/jardins.py) lors de la [fabrication du village](fabrication.md). La génération isolée des logis conserve ces plantations.

## Revue de direction sur PC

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
