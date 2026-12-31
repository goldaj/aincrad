# AIR1 dérivé natif — preuve PCK exporté headless (E3)

Microprojet distinct, pas d'écriture moteur, de GPU, de production ou de nouvel intérieur validé. Étape suivante après AIR1-PASSAGE-ECHELLE et AIR1-ABC-EXPORT-PROTOCOLE.

## Exécuté et mesuré

Godot 4.8 officiel Linux 6b1d9928daae3867beddb1110a99468b4b09cf34. E3 (30 lots, 28 uniques) : recette, plan, GLB aux identités SHA du manifeste exact. GLB préimportée une fois à la construction du PCK avec meshes/force_disable_compression=true ; script GDScript exporté .gdc (script_export_mode=2), .air et .json explicitement inclus, projet binaire exporté. PCK seul 4 558 288 octets, SHA256 efb43c0feb4ba3b046d8fd7a88eb16e6974a96e2c82a2fc55e752dfd5c009aad, chmod 0444. Exécution Godot **--main-pack** dans répertoire sans projet source, sans réseau ni importeur invoqué, profils HOME/XDG de test isolés.

Vérifications FileAccess : GLB brute absente, cache absent dans res://, metadata éditeur absente ; ResourceLoader PackedScene GLB préimportée disponible, recettes/plan SHA exactes depuis PCK. Le cache .scn compressé 2 592 096 octets créé dans user://, puis relecture séparée d'un nouveau processus. Au froid, tous les tableaux de surface, AABB et faces Appuis B/C égalité directe.

| Cas | Fournisseur attendu/obtenu | Contrôles | Temps étape |
|---|---|---:|---:|
| Profil neuf | cache froid | 14/14 | 1834,646 ms |
| Nouveau processus, même profil | cache chaud | 13/13 | 82,288 ms |
| Octet cache muté dans copie test | GLB préimportée | 12/12 | 88,729 ms |
| Build moteur dans sidecar modifié | GLB préimportée | 12/12 | 75,064 ms |
| Publication partielle, .pending | GLB préimportée | 12/12 | 34,154 ms |

**63/63** contrôles, 109 386 triangles, 1 550 triangles Appuis, 48 instances et 30 lots à chaque passage. Trois profils négatifs restent octet pour octet inchangés. PCK hash inchangé. Pas de cache corrompu chargé par ResourceLoader : empreinte vérifiée avant chargement. Le contrôle build compare le hash exact moteur, version, OS, identités recette/plan/GLB ; cela teste le rejet d'une metadata compatible/incompatible, **pas** la lecture avec un autre exécutable Godot.

La mesure est le temps microhost provider + contrôle triangles/instances, non le délai réel de fondu et non la RAM/GPU. Fallback A ici est une copie GLB importée **dans le PCK**, pas une GLB brute ni une reconstruction d'une maison. Aucun fichier source supprimé.

## Blocage restant : binaire release

La commande --export-release « Linux test » échoue réellement (code 1) : templates linux_debug.x86_64 et linux_release.x86_64 manquants dans l'environnement. Aucun exécutable standalone généré. --export-pack a néanmoins réussi. La preuve teste donc les ressources exportées PCK (script .gdc, remaps, accès user:// et ResourceSaver) via le binaire officiel Godot avec --main-pack, **pas** un template release autonome ni le véritable exécutable Windows. Ne pas annoncer un PASS release. Ne pas installer un gros template ni utiliser les crédits de Jason sans coordination ; sur Windows, rejouer protocole ABC-export après créneau et templates disponibles.

Le projet ne contient que E3, pas les vraies transitions, shaders, silhouettes ou sauvegardes joueur. Les seuils graphiques et la validation moteur complète restent bloquants. Le transport AD01 testé auparavant restaure AIR octet à octet, mais ce PCK embarque AIR préextrait pour isoler l'export ; une distribution AD01 finale doit prévoir pré-extraction autonome sans Python supposé chez le joueur. GLB/PCK source conservés.

## Reproduction

Le dossier fixture export contient project.godot, export_presets.cfg, main.tscn, main.gd et run_export_witness.py. Le script prend un microprojet AIR1 existant préparé par le protocole scale (avec les fichiers exacts art/e00003.air, art/e00003.glb, art/air1-panel.json, monde/interieurs_001_additions/e00003.json, plateau/recette_compacte_001.gd); aucun asset ou fichier utilisateur incorporé dans le dossier fixture. Il construit un nouveau répertoire exclusivement de test, importe, export-pack, rend le PCK RO, lance cinq cas indépendants et vérifie conservation des négatifs et PCK. Commande :

    python run_export_witness.py --fixture /path/scale/project --out /tmp/air1-export-neuf --godot godot

Le wrapper a été rejoué dans un nouveau répertoire : 63/63 à nouveau, code 0 du wrapper, release refusée code 1 (templates absents). Froid 1263,206 ms, chaud 46,155 ms, fallbacks 42,510 / 28,872 / 30,261 ms. PCK même taille 4 558 288 octets, SHA différent 49fb7519b5588bc007677c5192e8e625e1d0df0a27c208c41bce24cbc6fda9. Cache dérivé −2 octets (2 592 094). Ne PAS prétendre bit-reproductibilité du PCK ou SCN compilés : identité de source et parité des tableaux sémantiques stables, chaque artefact local a son SHA propre. Les PCK sont demeurés intacts pendant leurs tests. Il tente aussi --export-release dans un autre dossier, conservant le PCK témoin initial. Aucun chargement de cache depuis une source non vérifiée.

Limites propres au code témoin : admission séquentielle, pas de verrou inter-processus ni authenticité d'un sidecar modifié de façon malveillante avec nouveau SHA. La compilation valide les arrays et faces avant publication, mais rename de deux fichiers n'est pas une transaction atomique globale (publication partielle → fallback). Production exige store borné/versionné testé, ancrage manifest, politique eviction et coopération processus. Le chemin user:// est confirmé sur Linux ; Windows seul pourra lever la porte export Windows.
