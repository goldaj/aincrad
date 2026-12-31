# AIR1 / AD01 : décision de passage à l'échelle, témoin CPU natif

**Pilote en branche, aucun changement de production.** Objectif : distribuer de petites recettes, sans rendre le chargement de chaque maison lent ni réduire la qualité. 19 745 maisons de la Cité + 46 parcelles ordinaires hors Cité = 19 791 candidats potentiels, hors lots/annexes à relever. **Une mesure d'outillage ne valide aucune nouvelle maison.**

## Protocole reproductible et biais

- Trois maisons réelles gelées avant test : E3 86b7f9c4, E4 720fcac5, E16 2a1bfda8, identités exactes dans air1-panel.json. 9/9 SHA-256 recettes/plans/GLB. E3/E4/E16 ont 30/32/121 lots, 468 376 triangles. Les témoins CPU antérieurs comprennent la preuve de parité du panel et les 515 contrôles natifs Windows de parcours/reprise/transition. Les présents tests cloud ne les remplacent pas.
- Godot officiel **4.8 6b1d9928d Linux**, --headless --audio-driver Dummy; microprojet neuf, sans jeu complet, sans GPU. Import GLB avec meshes/force_disable_compression=true. Mêmes plans, instances/transform/meshes et Appuis (create_trimesh_shape); matériau/pixels, vrai joueur et portes exclus de ce microbanc.
- Séquence gelée E3,E3,E4,E4,E16,E16,E3,E4,E16. Par mode 3 processus indépendants, 27 étapes (18 froide au sens changement de banque, 9 chaude même banque); ordre GLB/AIR puis AIR/GLB puis GLB/AIR, cache natif ajouté ensuite (pas randomisé avec eux). Pas d'évacuation du cache OS donc « froid » est **banque froide**, pas SSD froid. Timings et mémoire static Godot, pic RSS processus Linux via resource.getrusage ; machine partagée et bruit mesuré, pas un chiffre de PC joueur.
- Métadonnées de tailles : 12 refs publiques épinglées (main 4fc3bb62 et 11 branches candidats), 20 IDs GLB uniques et 20 révisions, sélection stratifiée de disponibilité non probabiliste, ni qualité, ni couverture, ni nombre de maisons terminées.

## Résultats

| Mode | E3 froid/chaud ms | E4 froid/chaud ms | E16 froid/chaud ms | RSS médian pic MiB | CPU médian s (9 visites) |
|---|---:|---:|---:|---:|---:|
| GLB importé | 17,40 / 0,002 | 15,31 / 0,002 | 38,56 / 0,003 | 113,06 | 0,398 |
| AIR1 direct | 1078,81 / 2,70 | 943,58 / 4,40 | 1073,63 / 2,42 | 274,79 | 6,476 |
| Cache natif dérivé AIR1 | 25,22 / 9,03 | 19,87 / 7,44 | 40,44 / 13,14 | 100,98 | 0,595 |

Mesures provider excluant assemblage (médiane ~1,6–11 ms suivant maison/mode), teardown séparé. GLB modèle ne rehash pas chaque accès, témoins AIR/cache oui : comparer les coûts réels des politiques testées, pas une comparaison algorithmique à garanties identiques. Cache chaud hashé un peu plus lent que la banque déjà résidente; solution directe AIR froide 25–70× plus lente que la GLB importée. Aucun intérêt à faire le décodage AIR pendant le fondu d'entrée.

Cache dérivé : compiler_air1_cache.gd crée un PackedScene comprimé des mêmes Mesh, relecture via CACHE_MODE_IGNORE, égalité mot pour mot des tableaux de surface (incluant indices/normales/tangentes/UV/couleurs), compte lots, AABB et faces Appuis. E3 2 592 094 octets, E4 2 169 574, E16 3 298 963. 183 lots, 468 376 triangles, 6 960 triangles Appuis, zéro différence. Décodage ~0,90–1,27 s, sérialisation ~53–100 ms, relecture 10,39–19,40 ms. Le cache produit ensuite peut être chargé séparément sans reconstruire ni Blender.

AD01 réel : 1 423 008 octets (3/3 AIR restaurés SHA exact), extraction 0,418/0,611/0,243 s, hit 0,49–0,93 ms et zéro octet archive. La composition AD01→AIR exact→cache natif exact est ainsi transitive à identité constante. Préparer en tâche de fond hors interaction; pas de cache complet obligatoire. Le format portable outer-xz précédemment mesuré maintient la restitution octique indépendamment du zlib hôte (~2,584 MB/3, plus rapide à restaurer); raw-xz peut refuser si zlib diverge. Distribuer portable si nécessaire, ne jamais substituer une recette différente.

## Stockage / débit (scénarios, non prévisions)

20 GLB réels : moyenne 11,147 MB, médiane 9,384 MB, min 4,315 et max 25,074 MB. Répéter cette moyenne sur 19 791 donnerait 220,61 GB GLB seuls; le trio testé, plus lourd, 307,33 GB. Pas d'intervalle de confiance légitime.

Si les ratios du seul trio se généralisaient (non prouvé) :

| Couche | Taille moyenne échantillon | Scénario 19 791 |
|---|---:|---:|
| AIR1 gzip | 903 780 o | 17,89 GB |
| AD01 raw-xz index compris | 474 336 o | 9,39 GB |
| AD01 portable outer-xz | 861 363 o | 17,05 GB |
| Cache natif dérivé local .scn | 2 686 877 o | 53,18 GB |
| PCK natif | 3,142/2,865 MB E3/E4 ; E16 : non mesuré | Ne pas extrapoler depuis deux |

Ne pas supprimer les GLB/.blend/recettes/plan des sources. Le cache natif complet annulerait une partie du bénéfice disque. Cache borné proposé 512 MiB de dérivés (~199 au poids moyen du trio, moins pour les plus lourdes), une banque GPU/CPU chargée à la fois, nombre de préchauffages à la fois = 1 tant que la mémoire/IPC du PC n'est pas testée. 3 dérivés locaux 8 060 631 octets vérifiés, budget 9 MB ; 3 réemplois vérifiés. Store expérimental cache_air1_natif.py : identité recette+plan+engine/build+plateforme+compilateur; publication exclusive atomique de chaque fichier, corruption conservée/refusée, restauration d'un sidecar manquant si octets identiques, refus budget et liste d'éviction indicative en lecture seule. 6/6 tests. Pas de suppression automatique, pas de LRU runtime, admission **séquentielle** seulement ; verrou entre processus, réponse aux annulations et validation après crash à implémenter avant production.

Le goulet qualité GPU : un budget hypothétique de 20 / 60 / 120 secondes GPU par maison donnera respectivement ~110 / 330 / 660 heures GPU, même avec productivité CPU infinie. **Ce ne sont pas des durées observées**. Mesurer temps GPU par cohorte, reprises, revue humaine, p95 et mémoire, sans transformer un contrôle géométrique en validation visuelle. Ne pas préchauffer 19 791 maisons à l'installation : ~1,3 s moyen compilation seule ≈7,1 h CPU séquentielle hors extraction, non représentatif du jeu réel.

## Matrice de décision

| Risque/porte | Preuve disponible | Décision |
|---|---|---|
| Identité source | SHA exact ×9, AD01 ×3, 183 lots/scène et Appuis exacts | CPU PASS panel |
| Traversée, sortie, reprise | Native Windows 515/515 sur AIR panel précédent, pas dérivé .scn | Cache dérivé : À rejouer |
| Pixel/matière/détails/lumières | Protocole A/B fixé, pas de nouveau rendu | Bloquant |
| Style/métier distinct | Asset réel original E3/E4/E16 seulement, pas les 20 tailles | QA maison par maison |
| Coût CPU | 81 étapes ; cache froid 20–40 ms, pic 101MiB cloud | Bon candidat, PC natif encore à mesurer |
| Pic RAM / cache eviction | Une banque, RSS cloud; store borné séquentiel | Concurrency, abandon/préchauffage PC à tester |
| Corruption/reprise | AD01 intégrité, store 6 tests | Payload de confiance, manifestes ancrés, version/OS exacts, test panne + rollback |
| Compatibilité | Même Godot Linux 4.8 ; Windows non testé pour dérivé | Ne pas livrer de cache précompilé inter-OS sans preuve |
| Sources éditables | Conservées ; aucun commit production | Obligatoire |

**Recommandation** : garder GLB/PCK comme témoin/solution de repli, ne pas intégrer AIR1 direct. Faire A/B graphique GLB↔AIR1↔cache natif sur PC identique avec shaders/poses originales et mêmes profils, puis parcourir/entrer/sortir avec E, carte/sauvegarde, tester annulation préchauffage, corruption et LRU native. Au moindre échec, GLB reste le comportement par défaut. Si validé, installer paquets AD01 locaux indexés par zone (≤128 maisons), préparer les 1–3 voisines par tâche CPU bornée, mettre en service uniquement un dérivé dont le manifest et les SHA sont valides. Une maison non préchauffée garde l'accès GLB de repli jusqu'à mesure acceptable. Aucun réseau obligatoire. Ne jamais retirer les fichiers d'auteur ni forcer une bascule générale à partir du trio.

## Reproduction du microbanc

Dans un dossier neuf, copier les trois GLB/plans/recettes vérifiés SHA du manifeste de la branche dot/interieurs001-air1-offline, les GLB/plans aux commits ci-dessus. project/art/<id>.glb et <id>.air, art/air1-panel.json, monde/interieurs_001_additions/<id>.json, plateau/air1_interieurs_001.gd + recette_compacte_001.gd (branche pilote); project.godot min config_version=5, gl_compatibility. Copier les deux scripts .gd à la racine du microprojet, importer headless et forcer désactivation compression GLB avant réimport. Séparer HOME/APPDATA du joueur.

- godot --headless --path <microprojet> --script res://compiler_air1_cache.gd -- --key=e00003 (dossier cache neuf, une fois par clé). Le compilateur est un banc, écrit le fichier local ; **publication durable via store vérifié**, pas sortie brute vers jeu. Faire cache/cache-manifest.json à partir des 3 lignes CACHE_BENCH, indexées par clé.
- python run_cpu.py <microprojet> <resultats>/glb-1.json glb, etc. Trois processus par mode, même séquence. Le wrapper RSS est Linux uniquement.
- python -B test_cache_air1_natif.py puis python summarize_scale.py <resultats>.
- paquet_air1_local.py pack + restore déjà documentés sur branche AD01, vérifier SHA des recettes.

Les traces brutes et synthèses sont dans le dossier fixture scale ; pas de GLB/Blend/SCN dupliquée dans cette branche.
