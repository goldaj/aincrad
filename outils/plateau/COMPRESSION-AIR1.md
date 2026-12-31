# AIR1 — compression de transport, essai gelé E3/E4/E16

Résultat hors jeu, hors Git runtime, hors GPU. **Aucune modification de la géométrie, des collisions, des attributs de matériaux, ni du format de lecture AIR1.** Les trois fichiers AIR1 validés CPU par le panel `f38b8f27c7e7d4891e88d60307f6198d3f97856c` sont les données gelées. Le script restaure les AIR1 complets octet pour octet et exige l'égalité des SHA d'origine. Le paquet expérimental n'est pas installé dans Godot et ne constitue pas un nouveau format runtime. 25 variantes réversibles sur les vraies maisons et cinq tests synthétiques; corruption volontaire du paquet refusée.

## Mesure de stockage : octets effectifs, tous entêtes et dictionnaires inclus

| Variante | E3 | E4 | E16 | Panel total |
|---|---:|---:|---:|---:|
| AIR1 original | 797 196 | 1 287 720 | 626 423 | 2 711 339 |
| compression extérieure gzip9 | 775 242 | 1 263 308 | 586 118 | 2 624 668 |
| compression extérieure zstd9 | 771 000 | 1 276 140 | 592 764 | 2 639 904 |
| compression extérieure xz6 | 741 704 | 1 256 824 | 583 632 | 2 582 160 |
| Zstd9 par bloc brut indépendant | 459 996 | 1 066 823 | 555 525 | 2 082 344 |
| Zstd9 par bloc + dictionnaire 32 KiB tenu hors cible | 474 214 | 1 123 491 | 573 415 | 2 171 120 |
| Zstd9 solide par maison (blocs bruts) | 438 105 | 1 074 950 | 400 052 | 1 913 107 |
| XZ6 solide par maison (blocs bruts) | **282 700** | **850 864** | **319 632** | **1 453 196** |

Paquets trois maisons ensemble (dédupliqués par empreinte exacte des blocs) :

| Paquet | Taille | Gain supplémentaire sur AIR1 | Reconstruction exacte |
|---|---:|---:|---:|
| Zstd9 des blocs gzip d'origine | 2 619 497 | 3,39% | 6 ms |
| XZ6 des blocs gzip d'origine | 2 557 580 | 5,67% | 53 ms |
| Zstd9 des commandes brutes | 1 926 330 | 28,95% | 1,209 s |
| XZ6 des commandes brutes | **1 445 736** | **46,68%** | **1,250 s** |

Compression XZ6 brute solide du panel en 5,654 s (Zstd9 0,304 s). Les commandes brutes sont les objets JSON exacts issus de la décompression gzip; pas de reconstruction approximative des coordonnées. Les entêtes AIR1 originaux et leurs empreintes sont stockés ; chaque bloc recréé par gzip9 mtime=0 doit reproduire les octets et le SHA d'origine, puis le conteneur entier doit lui aussi avoir son SHA initial. (Les trois cas utilisent Python 3.12.16/zstandard 0.25.0 et le gzip déterministe identique de l'expérience; si une autre implémentation gzip produit des différences, le paquet est refusé, pas silencieusement converti.) Un seul bloc de forme exact partagé entre E3/E4 économise 41 206 octets gzip dans ce panel. 147 blocs physiques initiaux, 146 distincts inter-maisons; ce faible recouvrement ne justifie pas une bibliothèque géométrique qui dégraderait la diversité.

Dictionnaires : 32 KiB appris **uniquement sur les deux autres maisons** (échantillons fixes de blocs, aucun octet du témoin cible dans son entraînement). Le coût complet du dictionnaire est inclus dans la taille; ils sont tous plus gros que Zstd indépendant direct. Ne pas adopter de dictionnaire partagé pour ce panel. Les tailles ne permettent pas de conclure sur des ensembles plus grands/homogènes; une étude future doit garder des maisons entières hors entraînement et compter le coût du dictionnaire distribué.

## Ce qui économise réellement (et ce qui n'économise pas)

- **Transport et stockage d'archive :** le meilleur paquet mesuré est 1,446 MB contre 2,711 MB d'AIR1 d'origine. Les archives par maison coûtent presque autant (1,453 MB) que le paquet joint, tout en permettant récupération partielle; je privilégierais des paquets par maison, ou petit groupe géographique plafonné, pas un unique fichier solide 19 745 maisons. Un transfert par district peut amortir le coût de décompression sans faire grossir arbitrairement la mémoire. L'extrapolation 1 453 196/3 × 19 745 ≈ 9,56 Go d'archive est une arithmétique indicative, **pas** une mesure de la ville ni de Git.
- **Disque joueur et cache runtime :** le paquet de transport libère les fichiers AIR1 originaux, donc 2,711 MB apportés au cache pour trois maisons, plus leurs plans JSON et registres requis. Si on conserve aussi le paquet de transport, on paie temporairement les deux. Aucun gain de RAM, frame time, nombre de lots (183), ni de ressources distinctes (28/32/87) établi. Un paquet solide reconstruit ≈34,02 MB de commandes brutes uniques dans ce panel; mémoire importante, pas de décompression au fondu dans le jeu. Le runtime conserve la banque unique et l'identité SHA AIR1. La reconstruction gzip est une tâche d'installation/caching en amont et peut être parallélisée modérément, pas un délai de passage E imposé.
- **Git et sources éditables :** le prototype continue de versionner les AIR1 et les recettes/sources `.blend`/GLB d'auteur; aucune suppression ou modification de source et aucun gain du packfile Git réel revendiqué. Les `.blend` restent nécessaires à l'édition, non chargées chez le joueur, et leur compression n'a pas été mesurée ici. Les textures natives partagées sont identiques, hors périmètre. La taille des GLB originales reste 46 587 028 octets pour trois maisons. Toute stratégie de distribution doit décider explicitement quel artefact est livré et lequel reste dans les sources, sans perdre les preuves reproductibles.

**Choix de méthode pour la suite :** garder AIR1 runtime inchangé. Tester d'abord une archive d'installation XZ de quelques maisons avec limite explicite de mémoire et de taille de bloc et vérification SHA finale. Le zstd9 par bloc peut être un candidat futur pour un décodage direct plus compact et sélectif, sans changement de géométrie, mais c'est un autre format/chargeur et requiert de nouvelles mesures CPU et de parcours A/B. Ne pas changer le moteur en se basant sur la seule réduction du support de transport. Les mesures sont unitaires, temps de wall clock sur cloud, non des distributions de performance.

## Reproduction

```
python outils/plateau/bench_air1_storage.py outils/tests/recette_air_001/runtime-panel/e00003.air outils/tests/recette_air_001/runtime-panel/e00004.air outils/tests/recette_air_001/runtime-panel/e00016.air --report CHEMIN_NEUF/report.json
python outils/tests/test_bench_air1_storage.py -v
```

Les fichiers du panel runtime portent leurs identifiants distincts. Exiger la version de codec mesurée ou requalifier le roundtrip complet. Le script ne télécharge rien, ne construit rien dans Blender, n'écrit que le rapport demandé. Cette expérimentation utilise des archives locales de confiance, pas un décompresseur exposé à des fichiers arbitraires. Rapport brut `outils/tests/recette_air_001/compression/report.json`.
