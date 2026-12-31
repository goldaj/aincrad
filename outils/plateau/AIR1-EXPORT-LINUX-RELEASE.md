# AIR1 — export autonome Linux : blocage template levé

Complément à AIR1-EXPORT-HEADLESS (qui établissait deux preuves PCK via --main-pack, 126/126, mais pas de binaire release). Microprojet isolé E3, pas le jeu Aincrad réel, pas une preuve Windows ou graphique.

## Templates officiels gratuits

Release officielle 4.8-stable : https://github.com/godotengine/godot-builds/releases/tag/4.8-stable ; asset Godot_v4.8-stable_export_templates.tpz, 1 351 038 273 octets, SHA256 officiel b8469c093e25fab3b78c8e3e12474cd962550116ba363eac7bb83adc9c730c78.

Lecture partielle HTTP Range 206 autorisée, index ZIP 64 KiB, uniquement membres linux_debug.x86_64, linux_release.x86_64 et version.txt, ~60,1 MB compressés au lieu de 1,35 GB. CRC ZIP exact de tous les membres, SHA calculés dans templates-report.json. Les deux binaires annoncent 4.8.stable.official.6b1d9928d, version.txt 4.8.stable. **SHA de l'archive entière non contrôlé**, car lecture partielle; source officielle HTTPS, CRC de membres et vérification build, pas une prétention de signature cryptographique de l'archive complète. Templates liés à un HOME/XDG de construction isolé, jamais au système global ni au PC de Jason.

## Export exécuté

Le microprojet E3 déjà importé à sources épinglées a été exporté via --export-release « Linux test », code 0; produit witness.x86_64 et witness.pck séparés. Démarrage depuis le dossier release vierge du projet (pas --main-pack, pas éditeur, pas importeur à l'exécution). PCK lecture seule; GLB brute absente, préimportée disponible, scène et script exportés. Même protocole chaud/froid/corruption et même SHA source E3 que le précédent témoin PCK.

| Cas | Résultat | Contrôles | Temps étape |
|---|---|---:|---:|
| Premier vrai exécutable release | Cache user:// froid | 14/14 | 1368,044 ms |
| Nouveau processus | Cache chaud | 13/13 | 64,066 ms |
| Cache octet modifié | Fallback GLB préimportée | 12/12 | 54,350 ms |
| Build metadata différent | Fallback GLB préimportée | 12/12 | 39,976 ms |
| Dérivé partiel | Fallback GLB préimportée | 12/12 | 45,033 ms |

63/63 du binaire autonome (cumul 189/189 avec deux essais PCK antérieurs). 30 lots, 109 386 triangles, 1 550 triangles Appuis, 48 instances. Fichiers exécutable/PCK intacts SHA; trois profils négatifs intacts. Cache compilé/pack non bit-reproductibles entre exports comme constat précédent, vérifier le SHA de l'artefact local. Le script s'exécute en mode headless : aucun résultat sur le renderer, pixels, jeu réel, E ou sauvegarde joueur.

## Reproduction (Linux)

Dans un dossier de staging neuf, lancer fetch_linux_templates.py <templates-neuf> ; l'outil refuse un serveur HTTP sans Range plutôt que télécharger l'archive entière. Il contrôle CRC et build et écrit templates-report.json. Ensuite run_release_witness.py --project <microprojet-E3-importé> --templates <templates-neuf> --out <staging-neuf>, en utilisant le microprojet AIR1-EXPORT-HEADLESS. Ces wrappers reproduisent les commandes exécutées pas à pas. Le wrapper de release est à rejouer séparément. Ne pas publier les binaires expérimentaux dans Git. Aucun besoin d'installer Blender/Python sur le joueur pour l'exécutable release déjà construit (ici AIR pré-extrait au PCK).

Gate restant : export Windows réel dans staging distinct avec templates Windows exacts, vrai provider natif dans scène de jeu, E/carte/reprise et graphique A/B/C de l'équipe. Ne pas remplacer QA GTX1070 ou main, ne pas distribuer automatiquement des assets de sources.
