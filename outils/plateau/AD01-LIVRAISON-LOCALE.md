# AD01 — paquet indexé local pour la distribution de recettes AIR1

**Prototype hors jeu, hors GPU.** La source éditable Blender, les scripts métier, les GLB, plans et preuves originales ne sont ni modifiés ni supprimés. Le runtime Godot AIR1 reste exactement celui contrôlé sur les 515 tests natifs, pas de nouveau décompte de maison. Le paquet AD01 est une archive d'installation locale (Python stdlib; aucun accès réseau), permettant de sélectionner une entrée sans charger les autres. Le cache reçoit les **mêmes AIR1 complets octet pour octet**, vérifiés par SHA d'origine. Le format dispose de deux modalités : `raw-xz` (commandes originales, recompression gzip exacte lors de l'installation) ou `outer-xz` (compresse le fichier AIR1 lui-même, sans recompression gzip à la restauration).

## Panel gelé et méthode GOLD-R&D

E3 cordonnerie, E4 teinturerie, E16 atelier de fils sont les trois recettes réelles exactes du manifeste AIR1 natif (`db88959d` / `03cc27c5`). **97 sentinelles synthétiques différentes** générées par graines `31012026+i`, deux à quatre blocs de données structurées aléatoires de taille stratifiée (200/600/1500/3000/6000 lignes), format interne `aincrad.synthetic-sentinel/1`, identifiant `sentinel_NNNN`, échantillon `SENTINEL_NOT_HOUSE`. Elles n'ont ni Appuis ni mobilier jouable ni source officielle. Elles ne comptent pas comme maisons ni comme variété artistique. Le packer exige `--allow-synthetic`, le lecteur refuse par défaut; même en mode test, les sentinelles ne peuvent jamais entrer dans un manifeste runtime. La taille synthétique est un stress de transport, **pas** une distribution de taille représentative des 19 745 maisons à réaliser.

## Résultat quantifié du panel 100

| Artéfact / opération | Mesure |
|---|---:|
| Total fichiers AIR1 d'entrée (3 vrais +97 sentinelles) | 18 181 783 B |
| Dont sentinelles synthétiques | 15 470 444 B |
| AD01 raw-xz, index compris | 14 523 453 B |
| XZ solide 100 (benchmark précédent, commandes brutes) | 13 985 696 B |
| Surcoût indexé par rapport au solide | **+3,85%** |
| Index AD01 lu seul (8 octets + entête canonique) | **28 521 B**, 0,694 ms |
| Hash SHA256 complet archive (ponctuel, streaming) | 13,63 ms |
| Construction AD01 / solide | 32,82 s / 50,04 s |
| Restauration intégrale AD01 / solide | 8,61 s / 9,04 s |
| Décompression brute requise pour le solide | 83 222 832 B |
| Exactitude intégrale initiale puis code durci final | **100/100 puis 100/100** (8,886 s final) |

Le pic mémoire du benchmark complet (inclut le solide et les données de référence) est 431 MiB; il ne représente pas un lecteur par maison, ni le runtime. Les mesures d'entrée isolée sont prises ci-dessous dans un processus neuf, cache logique froid, sans vidage impératif du cache disque de l'OS. Les durées unitaires cloud sont indicatives, pas percentiles de production.

## Trois maisons réellement comparables, hors sentinelles

| Entrée réelle | AIR1 original | AD01 raw-xz chunk | AD01 outer-xz chunk | PCK delta déjà mesuré |
|---|---:|---:|---:|---:|
| E3 | 797 196 | 274 292 | 741 704 | 3 141 988 |
| E4 | 1 287 720 | 844 328 | 1 256 824 | 2 864 916 |
| E16 | 626 423 | 302 456 | 583 632 | non mesuré |
| Total paquet incl. index | 2 711 339 | **1 423 008** | **2 584 090** | — |

L'index du vrai trio est 1 932 B (`raw`) ou 1 930 B (`outer`). `raw-xz` économise **47,52%** sur AIR1; `outer-xz` 4,70% seulement mais complètement portable sur l'hôte. Le paquet solide XZ de trois maisons de l'essai `767817d8` faisait 1 445 736 B : AD01 raw est même 22 728 B plus petit ici grâce à un entête compact originel au lieu de base64/manifestation solide. La comparaison 100 montre le vrai coût de choix indexé (+3,85%); ne pas garantir la même relation ailleurs.

| Entrée | Raw cold logique / répétition processus | Raw RSS processus | Outer cold logique / répétition | Outer RSS | Warm hit (raw) |
|---|---:|---:|---:|---:|---:|
| E3 | 410 / 511 ms | 46,1 MiB | 46,6 / 58,6 ms | 31,1 MiB | 0,55 ms |
| E4 | 628 / 739 ms | 53,9 MiB | 65,9 / 62,5 ms | 35,6 MiB | 1,00 ms |
| E16 | 226 / 268 ms | 31,6 MiB | 33,7 / 30,6 ms | 22,6 MiB | 0,49 ms |

Lire une seule entrée ne lit que l'index puis son chunk : dans le panel 14,5 MB, E3 lit 28 521 B + 274 292 B, pas le reste. Le hit relit/hash le fichier local AIR1 et lit **zéro octet de chunk archive**. Nouveau processus Python réel E3 : 3,89 ms de hit, 28 521 B d'index, aucun chunk relu (processus total 79,36 ms). Le montage PCK E3 0,391s, E4 0,375s avec le microhost natif et la scène préconstruite, et tailles PCK ci-dessus, proviennent de la branche `dot/interieurs001-paquets-pilote` (`19dffecc18f5fca1beebe00eef27ff2a91770afe`, `outils/plateau/PANEL10_PAQUETS_001.json`, `PANEL_MONTAGES_PAQUETS_001.md`). **Pas de E16 PCK ni de PCK synthétique comparé.** La restauration AD01 n'est pas le montage d'une scène : la génération AIR1 vient ensuite (~1–2,5 s froide selon preuve CPU/natif), PCK embarque déjà des meshes importés; comparaison de taille seulement et délais par étape, aucun classement artificiel de latence entre machines différentes.

## Contrat d'intégrité et de reprise locale

- `AD01` = magic + taille index bornée + index JSON canonique + chunks XZ indépendants contigus. Chaque entrée contient offset, longueur compressée/brute, SHA chunk, SHA AIR1 final, identité native originale (ID, plan/GLB/recette, compte de lots) ou marque synthétique distincte. Tous les offsets/tailles/ID E/R/L et doublons JSON validés avant accès. Le lecteur exige le SHA256 d'index fourni **hors paquet** (manifeste de release de confiance); le SHA complet paquet est généré pour contrôle ponctuel d'acquisition, pas nécessaire à chaque entrée. Un paquet modifié au cours de session est refusé via stat et SHA chunk; un autre chunk non corrompu reste accessible par nouvel index authentifié. Cela détecte l'erreur/corruption, pas une source malveillante qui contrôle également le manifeste; signer le manifeste si distribution publique.
- Limites version 1 : 128 entrées/shard, index ≤1 MB, chunk/entrée AIR1 ≤8 MiB, frame brute d'une maison ≤32 MiB, lot brut ≤16 MiB, décompression XZ memlimit 64 MiB, payload paquet ≤512 MiB. Si dépassement, refuser explicitement et conserver original/PCK/autre paquet, ne jamais réduire la qualité pour entrer artificiellement dans un seuil. Les lectures corps sont bornées et vérifiées, pas de chargement complet du package. La construction spool chaque chunk sur disque puis publie sans écraser d'archive existante.
- Publication dans cache via fichier temporaire privé et `fsync`, vérification SHA, lien dur atomique **sans overwrite** dans le même dossier (support NTFS/ext4 à vérifier pour la plateforme finale). Un deuxième agent obtient `hit_race` si octets identiques; un ancien fichier différent/corrompu est conservé et refusé, pas silencieusement régénéré. Une `.partial` d'interruption n'est pas considérée un hit; nouvelle restauration exacte dans cache distinct. Un manifeste runtime optionnel ne référence que les AIR1 natives déjà restaurées et contrôlées et doit se trouver à côté du cache (nouveau nom, jamais overwrite d'un autre manifeste). Les sentinelles sont exclues même si restaurées avec option test.
- Résultats négatifs réels : index SHA erroné, chunk sélectionné corrompu et autre intact, modification du paquet après ouverture, cache corrompu conservé et récupération en nouveau dossier, sentinelle par défaut, sentinelle activée, manifeste existant différent; 7 refus ciblés dans panel + reprise après partial, concurrent `installed`/`hit_race`. 9/9 tests synthétiques du lecteur final. Les fichiers d'essai/corruptions restent dans staging, jamais dans le repo ni source.
- `raw-xz` reconstitue exactement chaque gzip original du témoin. Une différence plateforme de l'octet OS du wrapper gzip (0,3,255) peut être corrigée uniquement si le SHA original devient exact; aucun octet deflate n'est deviné. Si une version zlib différente donne un flux non identique, la restauration échoue explicitement; utiliser `outer-xz` qui décompresse le flux AIR1 original et ne recomprime pas gzip. `outer-xz` vérifié sur les trois vrais AIR1, SHA exactes. Il reste préférable pour une distribution hétérogène/latence d'installation. Le mode raw fournit le meilleur stockage si le roundtrip est verrouillé et vérifié sur l'hôte. Les deux modes vérifient tous les hashes des lots avant publication.

## Livraison durable recommandée (sans réseau obligatoire)

1. Garder les recettes/BLEND/GLB originales et fiches de QA dans le repo d'auteur. Ne retirer aucun GLB/Blend actuel; la branche de distribution est seulement code & expérience. Les matériaux et assets communs restent versionnés dans le jeu, sans copie dans chaque maison. Les paquets PCK restent une voie préconstruite complémentaire; choisir par budget latence/taille et parité réelle. Le jeu AIR1 est qualifié CPU/natif, le GPU A/B reste à qualifier avant adoption production.
2. Pour une release future, générer des shards AD01 locales **petits groupes géographiques**, maximum 128 maisons par package et plafond réel bytes/mémoire, plus registre `adresse → shard, index_sha, cle` de release; conserver ce registre/manifestes avec versions de source/plan. Distribuer sur disque/USB ou téléchargement facultatif; aucune connexion n'est requise pour installer une archive déjà locale. N'extrapoler pas les tailles des 97 sentinelles : mesurer chaque vraie maison et le coût complet du lot, pas le nombre de fichiers synthétiques.
3. Un installateur local hors Godot restaure les quelques AIR1 nécessaires au prochain secteur et un manifeste actif pointant vers leur cache. Préinstaller par district ou au démarrage (à décider après GPU A/B), ne pas décompresser un XZ solide dans le fondu E. L'installateur utilise stdlib Python sans dépendance de réseau; le lecteur natif AIR1 reste inchangé. Le mode outer est une voie portable fiable pour démarrage rapide; le mode raw réduit l'archive et peut être préparé en tâche de fond avant navigation. Si cache corrompu, créer nouvelle génération de cache et nouveau manifeste atomiquement, garder le précédent intact jusqu'à vérification. La politique de collecte/LRU du cache disque n'est pas testée; pas de suppression automatique. Le cache runtime d'une banque en mémoire, les ressources Godot, les sources éditables et les octets déjà installés AIR1 restent distincts. La taille cache joueur de trois AIR1 installées est 2 711 339 B, plus leurs plans/registre; garder aussi l'archive paie temporairement les deux. Aucune réduction RAM ou temps GPU attribuée à AD01.

## Reproduction

Depuis un checkout isolé disposant des trois recettes du panel runtime (version validée, aucun contenu protégé externe) :

```sh
python outils/plateau/bench_paquet_air1_local.py outils/tests/recette_air_001/runtime-panel PATH_BENCH_NEUF
python outils/plateau/reverify_paquet_air1_local.py PATH_BENCH_NEUF PATH_VERIF_NEUF
python outils/tests/test_paquet_air1_local.py -v
```

Le benchmark de comparaison solide utilise le module `bench_air1_storage.py` et `zstandard` 0.25.0 de l'expérience précédente; l'installateur AD01 `paquet_air1_local.py` est **stdlib uniquement**. Le rapport final contient l'empreinte du code du lecteur final, les deux paquet/index hashes, et les mesures. Les fichiers index gelés sont versionnés à côté du rapport pour inspection; les 97 archives synthétiques volumineuses se régénèrent par le test, pas besoin de les mettre dans Git.

Usage prototype réel, local (aucune sentinelle) :

```sh
python outils/plateau/paquet_air1_local.py pack outils/tests/recette_air_001/runtime-panel/air1-panel.json PATH_DEST/zone.ad01 --codec raw-xz
# Conserver index_sha256/package_sha256 retournés dans un manifeste release approuvé.
python outils/plateau/paquet_air1_local.py restore PATH_DEST/zone.ad01 --index-sha256 SHA_INDEX_APPROUVEE --cache PATH_CACHE_DEDIE --house e00003 --house e00004 --manifest-out PATH_CACHE_DEDIE/active.json
```

Ne jamais passer `--allow-synthetic` en usage réel. Si un hôte ne reproduit pas gzip exact sous `raw-xz`, fournir localement une archive séparée construite `--codec outer-xz`; elle reproduit les mêmes AIR1 sans recompression. Ne pas changer le manifeste natif pour contourner le refus. Toute nouvelle intégration de distribution et toute suppression éventuelle d'artefacts historiques restent des décisions futures après validation.
