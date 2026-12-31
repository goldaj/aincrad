# AIR1 — extension du panel de parité CPU (E3 et E4)

**Expérience hors jeu et hors GPU**. E00003 source exacte `86b7f9c4270f076189b76af9acfd301ff741ba55`, E00004 source exacte `720fcac5e159ed540afd7f70aac80a951eaaad4d`, leurs GLB et leurs plans originaux. Les deux sont des locaux de deux niveaux, contrairement à E16 (trois niveaux). Toolkit révision `817e076633d78a16231f258a8daaad2108c82e45`. Capture Blender 4.3.2, 2 threads, commandes des objets natifs. Le précontrôle ne valide aucun lieu supplémentaire. Les JSON complets de parité sont à côté des deux recettes. Contrat et méthode de la preuve E16 conservés, pas de paramètres de tolérance changés après observation.

| Indicateur | E3 cordonnerie | E4 teinturerie | E16 atelier fil sec (témoin initial) |
|---|---:|---:|---:|
| GLB original, octets | 11 434 116 | 10 078 724 | 25 074 188 |
| AIR1, octets | 797 196 | 1 287 720 | 626 423 |
| Réduction relative GLB | 93,03% | 87,22% | 97,50% |
| Lots exacts / total | 30/30 | 32/32 | 121/121 |
| Ressources distinctes AIR1 | 28 | 32 | 87 |
| Triangles orientés identiques | 109386 | 101134 | 257856 |
| Poses exactes | 48 | 52 | 120 |
| Rayons Appuis exacts | 17/17 | 20/20 | 86/86 |
| Position max (m) | 1,19e-7 | 1,19e-7 | 4,77e-7 |
| UV0 max | 3,03e-6 | 3,52e-6 | 1,55e-6 |
| Normale max après résidus | 7,487e-5 | 7,492e-5 | 7,49e-5 |
| Tangente max après résidus | 2,600e-4 | 5,424e-4 | 2,59e-4 |
| Cold CPU génération + assemblage (2 mesures ms) | 1462 / 1596 | 1084 / 1105 | 1346 |
| Processus témoin RSS max (MiB, inclut import référence/écriture des dumps) | 269,15 | 125,70 | 135 (témoin antérieur) |

Le plan embarqué est exactement égal au plan JSON de référence pour chaque maison, toutes les séries et transformations exactes. Appuis : empreinte triangles orientés identique, rayons avec backface collision true sans erreur ni manque. Les attributs géométrie, couleurs, UV0/UV2, normales et tangentes passent tous les seuils de la même comparaison CPU `comparer_banques_cpu.py`. Les normales/tangentes du rejeu initial n'étaient pas suffisamment proches : E3 15978 normales + 9152 tangentes, E4 10768 + 22489, corrigées seulement aux coins correspondant exactement à un triangle orienté. Aucune correspondance ambiguë ni conflit de duplicata. Les résidus n'ajoutent pas de position ni d'indice. SHA AIR1 E3 `6169845eb6bebc1b79e28a8b2e94438f1da8d0ac8c7e2e1b25d71ef24a97e513`, E4 `b18e6b47659928baa64c2e2142ef3ae3f8758079f9fa18e5d6ad08aa653c4b52`.

La moyenne brute de ce panel est 903 780 octets. L'extrapolation arithmétique 19 745 × 903 780 ≈ 17,85 Go n'est **pas** une mesure de taille pour toute la ville. E3 contient un lot décompressé de 9,83 MB et sa pression mémoire est nettement supérieure à E4, malgré un conteneur plus petit : traiter le plus gros lot et la mémoire pic comme critères distincts avant généralisation. Pas de compression agressive au détriment de normales, géométrie, UV ou diversité. Rendus réels shader/GPU et comportement en jeu complet E3/E4 AIR1 non établis; le pilote runtime E16 reste séparé. Le PCK, avec coût de chargement différent, demeure une alternative préconstruite et complémentaire.

## Reproduction

Utiliser `capturer_recette_air_panel.py` dans `outils/plateau` avec le checkout exact propre pour chaque maison, atlas du projet, et `AGENT_TOOLKIT` de la version ci-dessus :

```sh
blender -b --factory-startup --threads 2 --python-exit-code 1 --python capturer_recette_air_panel.py -- OUTPUT SOURCE SOURCE/outils/plateau/interieur_e00003.py
```

Il produit `recipe.json` et `recipe.json.gz`. Dans le microprojet témoin `outils/tests/recette_air_001`, placer le GLB original sous `reference.glb`, le plan original `reference-plan.json`, et le JSON compressé sous `e16_complete_recipe.json.gz` (nom historique du banc). Importer avec `meshes/force_disable_compression=true`, rejouer `check_full.gd`, puis `corriger_base_coin.py recipe.json dumps_generated dumps_imported recipe-corrected.json --raw-glb reference.glb`, `pack_recette_stream.py recipe-corrected.json e16_complete_recipe.air`; rejouer `check_full.gd -- --stream` puis `comparer_banques_cpu.py dumps_generated dumps_imported parity-final.json`. Utiliser un dossier microprojet neuf à chaque maison et ne pas modifier la copie de jeu normale. Les fichiers de témoignage contiennent seulement des données synthétiques de créations originales du repo, aucun profil utilisateur.
