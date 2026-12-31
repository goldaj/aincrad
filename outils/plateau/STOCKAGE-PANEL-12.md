# Stockage et distribution hors ligne : panel réel 12 GLB et quatre AIR1

**Étude hors production.** Aucune maison ajoutée au compteur par ce banc; aucun remplacement des sources ni modification du moteur. Échantillon de convenance, non représentatif : 9 GLB récents (E101v2/142/145/147/151/152/153/157/160) + 3 témoins E3/4/16. 12 adresses, 117 646 832 octets bruts. E404 quatrième témoin AIR1, distinct de ce panel GLB. Les projections sont des scénarios arithmétiques sur **19 745 adresses Cité**, pas prévisions ni preuve de budget total. Hors Cité/annexes non comptés ici. Toute nouvelle géométrie AAA devra conserver les mêmes contrôles et les tailles seront réévaluées.

## Transport source exact

| Format | Octets panel | Décode médian (ms) | Scénario Go (décimal) |
|---|---:|---:|---:|
| GLB brut | 117646832 | — | 193.58 |
| gzip6 | 15580077 | 14.02 | 25.64 |
| zstd9 | 10494571 | 5.61 | 17.27 |
| xz6 | 5955740 | 25.22 | 9.80 |

36/36 couples format/adresse restaurés bit-exact (3 répétitions de décodage, 108 vérifications). Processus Python pic RSS 211.15 Mio, cache OS chaud/non purgé. XZ est très compact mais n'est pas le lecteur des scènes Godot exportées. Zstandard est rapide, et le module Godot décompresse le frame source E404 exactement, mais le GLTFDocument généré n'est pas la scène importée : test négatif ci-dessous. Ces codecs sont pour transport/source, non une autorisation de changer format de rendu.

## Scènes préimportées / PCK et coût runtime

Godot 4.8 6b1d9928d Linux headless, import éditeur par défaut (compression activée), 12 GLB importés en 8,86 s, pic RSS processus 826,72 Mio, un import global (pas un chargement joueur). Un shard PCK minimal avec 12 remaps `.glb.import` et 12 `.scn` natives généré en 0,098 s : 31286340 octets (~51.48 Go si répété). Microhost vide, sans GLB ni réseau : montage 0.208ms, charge+instanciation médiane 10.175ms sur 12, 12/12 fichiers `.scn` montés SHA exacts; 12 scènes instanciées, comptages lots/triangles/Appuis enregistrés; mémoire statique après libération 43,99 Mio. Pas d'affichage, pas de test shaders/transition E/sauvegarde, ni mesure VRAM. PCK identique à l'import natif sur ce moteur et ce réglage, pas portable a priori Windows. Outer zstd 26649814o (décode 0.140s), outer xz 24510028o (1.053s), exacts mais nécessitent extraction avant montage. Gains modestes car `.scn` déjà comprimés.

### GLTFDocument direct : témoin négatif

12/12 GLB runtime donnent les mêmes noms et comptes sommets/triangles, mais 0/436 lots arrays ordonnés identiques (attention permutation/compression). E404 indépendant : frame zstd458329o, restitution SHA exacte dans Godot 18,683ms, GLTF generation76,175ms, mêmes AABB et 26 noms, mais comparateur sémantique face/attributs **rejette** : 13/26 triangles orientés, 0/26 positions/UV0/UV2/normales/tangentes dans les seuils AIR1, shadow mesh absent 26/26, format surface différent. Position max 0.000320592m, UV2 max 0.00114429, tangente 2.15936. Ne pas adopter ce raccourci sans contrôle de flags/optimisation, et QA réelle; pas de baisse qualité pour accélérer une entrée.

## AIR1 quatrième maison E00404

Source native exacte 06bacd2dcd06c25aac87c192e405a706b17959c4, dépendances f5696ed7 et toolkit817e0766 (cf. témoin cloud), plan SHA exact 6b2984… et GLB66edd6… . Capture de 26 lots, plan complet exact; monolithique gzip120849o avant résidus, 13 lots échouent aux seuils (normal/tangente). Correction par coin existante, 0 correspondance ambiguë, 2488 normales +3362 tangentes, aucune position/indice ajouté. AIR1 final **186629o**, SHA108be64cf5c6a5cc27b3d8862f9fcc3d2053f9d03806b00c7c393c0e2917d8f3, −96,26% vs 4989216o GLB. 26/26 lots, 50 587 tris orientés, 48 transformations plan exactes, 23 rayons exacts; position max2.38e-07m, UV0 2.52e-06, UV2 2.38e-07, normale 7.48e-05, tangente 0.00028, couleurs 2.38e-07; critères historiques inchangés. Build stream froid 358ms, mémoire statique pic65,66MB (pas RSS proces.). Pas de témoin graphique. Cache dérivé compilé 327,845ms + save31,691ms, 814970o, reload5,454ms, pic RSS104,57 Mio, 26 arrays et 1850 faces Appuis bit-identiques après resérialisation.

AD01 quartet réels E3/4/16/404 : raw-xz 1542736o (scénario 7.62 Go), portable outer-xz 2756745o (13.61 Go). E404 frame raw119160o restore60,51ms, hit0,131ms; outer172088o restore8,21ms, hit0,137ms; zéro octet archive en hit. Le raw-xz exige reconstruction gzip exact selon implémentation; le portable outer-xz reste choix de compatibilité inter-OS tant que preuve Windows absente. La lecture cache native est plus rapide que décodage AIR à froid; préparer voisinages avant E ou utiliser PCK local exact si froid.

## Coût Git / sources éditables

Git pack réel isolé de 13 versions GLB+plan (12 adresses + E101 ancien, 26 blobs) brut 129315999o ; pack sans delta 17156946o, delta fenêtre10/profondeur50 14596083o. Objets vérifiés par index-pack/verify-pack, pas de push ni estimation de stockage GitHub; bénéfice delta dépend de l'histoire et des heuristiques serveur. Un checkout complet conserve fichiers décompressés (~193.58 Go scénario GLB seuls), même si pack compact. 9 Blend éditables réels, métadonnées API exacts 11245413o (~24.67 Go scénario), + recettes/plans/docs, ne pas supprimer ni dédupliquer avec perte. Séparer dépôt sources (travail auteur Git sparse/worktree par adresse), artefacts compilés versionnés (shards locaux), cache runtime jetable. Ne pas mettre chaque copie dérivée dans historique Git; ne pas migrer/détruire sources existantes. L'exécutable principal n'a pas à grossir avec les GLB si les extensions locales précompilées sont distribuées séparément; taille du jeu complet Windows non mesurée ici.

## Décision proposée (gates, pas de passage prod automatique)

1. Conserver source GLB/Blend/recette, manifeste par adresse, SHA exact des fichiers et identité import/moteur/version; paquet PCK natif par zone pour rendu fidèle, ressources physiques séparées mais jeu offline sans réseau une fois installé. Shards ≤128 adresses ou budget poids explicite; ne jamais écraser des chemins montés. Pack de secours local accessible même si cache absent. Un pack rejoué de version invalide doit échouer avant fondu.
2. Pour les maisons AIR1 démontrées (pas toutes), distribuer AD01 portable indexé, prédécoder une seule clé à la fois, compiler `.scn` local par moteur/plateforme, cache 512Mio maximum avec politique d'admission/eviction contrôlée. Pas de nouvelle géométrie générée pour alléger le poids; AIR est une recette de la même maison exacte. Empreintes du plan et source ancrées dans manifeste de confiance; vérification de chaque bloc/corruption. Aucune dépendance réseau pour ouvrir une maison.
3. Pour formes inédites AAA non couvertes par capteur, échec explicite et PCK fallback, non simplification. Ajouter de nouvelles primitives seulement avec parité exhaustive. CPU géométrie ne suffit pas : native Windows/GPU mêmes poses, atlas/UV/materials, lumière, parcours E, sortie/réentrée, save/reprise, RAM/VRAM, profil cache; mesurer p95 et cibles froid/chaud. LOD/shadow meshes et stockage doivent préserver image et gameplay. PCK montés non déchargés potentiellement; limiter zones actives, vérifier croissance mémoire longue durée.
4. A/B qualitative des futures maisons : arrivée sans titre, rôle/focalisation, deux détails à hauteur joueur (épaisseur/liaisons/chanfreins/attaches/décor), autre étage/angle et matérialisation native. Documenter anomalies observables, pas note automatique. Le proxy CPU ne rend pas les vrais shaders/atlas ni textures/ombres du moteur; les images rapprochées ne certifient pas qualité AAA.

**Preuves** : fichiers JSON du panel, comparateurs/capteurs existants, scripts de banc et rapports bruts sans chemins utilisateur; aucune GLB source ni .blend dupliquée dans branche. L'artefact E404 AIR1 témoin seul est sauvegardé pour reproduction.
