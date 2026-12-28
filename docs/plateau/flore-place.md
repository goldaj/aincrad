# Les parterres de la Cité du Départ

[Couvert du plateau](flore.md) · [Jardinières et banquettes](bati.md#jardinières-et-banquettes) · [Vérifications sur PC](essais.md#version-windows-034)

## Couronnes de la place du Départ · 28 décembre 2026

### Ce que les textes permettent de représenter

La [lecture L006](../cartes/001-v2/donnees/lectures.csv#L7) de SAO 1 chapitre 3, relevée en japonais pour l’atlas, décrit l’ampleur de la place de pierre, ses arbres et ses façades. [L016](../cartes/001-v2/donnees/lectures.csv#L17) mentionne l’alternance de cercles fleuris et de bancs blancs autour de l’horloge dans *Rosée matinale*. Ce second relevé repose encore sur la traduction. Le [repère parterres](../cartes/001-v2/donnees/reperes.csv#L27) et le dessin V2 guident l’implantation. Les dimensions, les ouvertures, les espèces et les couleurs sont des interprétations de l’atelier.

### Raccord à hauteur d’œil

Les pavots les plus hauts portent une coupe irrégulière de quatre pétales rouge carmin ou corail, des boutons penchés et des feuilles découpées. Les anémones basses mêlent des pétales ivoire et lilas autour d’un œil sombre. Les dorées dressent dix rayons couleur de miel. Au premier plan, deux faces galbées se rejoignent sur la lèvre de chaque pétale. La nervure, les pièces centrales, les anthères et le dégradé du creux vers le bord se lisent de côté. Les violettes et les rosettes descendent au ras des pierres. Entre les touffes, le lit de terre alterne bosses de moins de 1 cm, litière et mousse. Trois fréquences de bruit orientées différemment adoucissent la transition entre les teintes.

Le [tutoriel de rotation de profils du manuel Blender](https://docs.blender.org/manual/en/latest/modeling/meshes/tools/spin.html) a servi à distribuer les pétales par secteurs autour de l’axe de chaque fleur. L’[étude de construction d’une jacinthe sur Blender Artists](https://blenderartists.org/t/modeling-flowers-in-geometry-nodes-hyacinth/1369238) a guidé le choix de varier ensemble ouverture, taille et maturité. L’[aperçu des chapitres de How to model a flower in Blender](https://www.youtube.com/watch?v=CAY0gQhOdXM) a orienté la séparation des pétales, la courbe de la tige et le dégradé, à 5 min 15, 6 min 15 et 7 min 30. Seul le chapitrage de cette dernière vidéo a été consulté. Le [maillage de l’atelier](../../outils/plateau/flore_massifs.py) est original.

### Cotes à conserver

| Élément | Valeur |
| --- | --- |
| Centre et rayon d’axe | V2 (0, 3 280), Godot XZ (2 834, 3 062), rayon 141 m |
| Découpage | 12 secteurs. Pour chaque départ à 0,08 rad du rayon du secteur, 16 segments sur 0,35 rad |
| Implantation retenue | 103 segments de 35 bouquets. Les voies divisent la couronne en 13 bandes ouvertes, donc 26 traverses |
| Matière de la bordure | Pierre biseautée de 44 cm sur les arcs, de 29,3 cm aux traverses. Rayons des arêtes à 134,44 et 147,56 m |
| Niveau du lit | 6,1 cm au-dessus du terrain avant relief. Sommet des bordures à 8,2 cm au premier plan |
| Plantation | 1 168 bouquets d’anémones, 1 284 de pavots et 1 153 de dorées, échelles de 0,84 à 1,61 |
| Gabarit de contrôle | Rayon horizontal avant animation de 48 cm à l’échelle 1. Les plus grands bouquets atteignent 46,8 cm |

Le [semis](../../outils/plateau/flore.py) inscrit dans `arcs_fleuris` les numéros des segments retenus après les exclusions du bâti et de la voirie. Un numéro vaut 16 fois le secteur plus le rang dans le secteur, tous deux comptés à partir de zéro. Les bornes des secteurs restent toujours ouvertes sur la place. [La présentation dans Godot](../../jeu/plateau/flore.gd) déduit les traverses à afficher et rentre les touffes les plus proches du bord sur une copie de leurs matrices. Les codes UV2.y 41 et 42 commandent les deux traverses, 43 et 44 le recul des feuilles de rive. Le code 7 distingue les pétales des bouquets cultivés dans la [matière végétale](../../jeu/plateau/flore_vive.gdshader). La terre et les petites plantes suivent le relief. Les bouquets gardent l’animation du vent. La prairie conserve ses propres modèles, contrôlés jusque dans les mailles de 192 m.

### Refaire et contrôler le lot

Ouvrir [Flore_sol.blend](../../sources/plateau/Flore_sol.blend) dans Blender 4.5.17 LTS. Les deux plates-bandes de la planche éditable sont dégagées en face des six bouquets `Place`. Le script ramène les origines au pied des modèles pendant l’export. La première commande conserve les retouches de la source. Pour refaire aussi la planche à partir des fonctions de dessin, retirer `--depuis-blend` et utiliser `--sortie` dans un espace de travail distinct.

```powershell
blender -b -t 1 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/flore_blender.py -- --lot sol --depuis-blend
python -B -X utf8 outils/horunka/source_blender.py
godot --headless --path jeu --xr-mode off --audio-driver Dummy --import
python -B -X utf8 outils/plateau/flore_controle.py
godot --headless --path jeu --xr-mode off --audio-driver Dummy --script (Resolve-Path outils/plateau/flore_controle.gd).Path -- --massifs
```

Si le plan change, recalculer la plantation avec `python -B -X utf8 outils/plateau/flore.py` avant les contrôles. Avec un plan identique, la seule clé ajoutée au registre est `arcs_fleuris`. Livrer ensemble `flore.json`, le script Godot, la matière et `flore_sol.glb`. Les fichiers de placement FL01, de gazon, de relief, d’ombres, les appuis et les circulations sont conservés.

### Vérifications réalisées

- Sur la base `07d68e3`, reconstruction ciblée de `parterres()` avec les exclusions réelles et le relief. Les 3 708 matrices correspondent octet pour octet à celles du semis, et le registre reproduit le même JSON. Relecture de 153 190 cellules FL01. La passe de vérification Python a ciblé les modèles, le registre et les parterres.
- 65 modèles dans le GLB du sol, dont les 57 modèles antérieurs hors plates-bandes avec des attributs et des indices identiques. Les cinq collections comptent au total 132 modèles. La scène Blender expurgée et le générateur donnent le même GLB de 11 613 612 octets. SHA-256 `24cdde7063fb90b72952496ff3427240f58b69df2e7449912f13c2b3a99a025f`.
- Godot 4.8 a réussi les 66 contrôles fonctionnels avec `--massifs`. La garde la plus courte entre l’enveloppe statique des bouquets et la pierre vaut 49 mm. En majorant le mouvement des sommets bas, sous 15 cm à l’échelle 1, au réglage de vent maximal de 1,5, le rayon reste sous 48,6 cm avant application de l’échelle. Trois pointes de feuilles de rive par gabarit surplombent la pierre de 13,4 mm au plus. À la verticale de l’arête, elles passent à plus de 46 mm au-dessus du biseau sur la planche.
- À quantité constante, l’ensemble des segments et des bouquets représente 10 294 828 triangles de premier plan contre 10 642 262 auparavant, soit −3,26 %. Le modèle intermédiaire passe de 899 188 à 911 012, soit +1,31 %. Ces totaux géométriques cumulent la couronne entière avant sélection des secteurs. La [comparaison sur écran](essais.md#détails-de-la-cité) porte sur le jeu assemblé.
- Quatre vues de la version retenue à 1 536 × 790, en Équilibré, au soir et à 55° montrent la rencontre des deux bords, le dallage, le cœur des fleurs et la lecture du massif à distance. Le motif quadrillé et le contraste rouge de la première tentative de terre ont été corrigés. Les contrôles visuels de cette passe se limitent à ces conditions sur PC. La haute définition, les modes supérieurs et le casque restent à éprouver.
