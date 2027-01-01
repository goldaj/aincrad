# Intérieurs ordinaires du premier étage — contrat technique

Expérimentation du 31 décembre 2026, sur la base de l'intégration 0.8.0. Les décors emblématiques, les plans historiques et leurs 26 plans (38 seuils, dont 10 issues et 2 traversées) sont conservés sans changement. Les nouveaux intérieurs sont des interprétations, pas des éléments attestés de l'œuvre.

## Hypothèse et critères GOLD-R&D

Un registre compact et une indexation métrique des seuils doivent permettre de multiplier les bâtiments sans charger leurs scènes ni parcourir toute la ville par image. Témoin : recherche exhaustive des mêmes seuils dans le même rectangle. Critères fixés avant essai : résultats identiques, ordre stable par distance puis identifiant, moins de 64 adresses examinées par requête de porte sur une grille synthétique de 20 001 seuils ; aucune modification des identifiants historiques. Le cas synthétique ne préjuge pas du nombre maximal réel de seuils contigus ni de la cadence GPU.

Documentation technique consultée : classe [FileAccess](https://docs.godotengine.org/en/stable/classes/class_fileaccess.html) (lecture JSON brute), [dictionnaires](https://docs.godotengine.org/en/stable/classes/class_dictionary.html) (index par cellule), [filtres d'export](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html) (inclusion explicite des JSON hors ressources). Reprise du banc d'accès du projet, qui impose la marche et le fondu depuis la rue, la carte et la mini-carte, puis la libération de la banque au retour.

## Contrat d'une livraison indépendante

- Identifiant du bâti stable issu de l'inventaire : E00001 = 100001 / e00001 (5 chiffres, origine 1), R0000 = 200000 / r0000 et L0000 = 300000 / l0000 (4 chiffres, origine 0). Exemples : R1809 = 201809, L1687 = 301687. La clé en minuscules donne le nom du fragment et du GLB, la clé en majuscules le nom de scène Blender. Le suffixe reste celui de l'inventaire, sans renumérotation ni ajout de zéro.
- Une recette Blender éditable, un fragment plan **brut** `jeu/monde/interieurs_001_additions/<cle>.json` au format `aincrad.interieur/1` et un `jeu/art/interieurs_001/<cle>.glb`; si nécessaire une banque unique `<cle>_series.glb`. Ne pas éditer le JSON historique `interieurs_001.json`. Le repère intérieur est local, +Y haut, -Z fond et seuil (0,0,0). Le centre à altitude isolée du plateau est conservé (850 m dans les recettes de référence).
- Mesurer le seuil et son vecteur normal unitaire sur la façade existante, choisir un recul extérieur libre et en deçà de la portée de l'interaction. Les nouveaux plans n'ont qu'une entrée/sortie, pas de traversée ni de porche extérieur distinct. `parcours` (facultatif, recommandé) contient les pas [x,z] ou [x,z,y] joignant les postes de la maison depuis l'accueil et revenant au seuil ; doit être éprouvé au clavier/moteur, pas déduit d'un rendu fixe.
- Les plans complets restent séparés. Exécuter `python -B outils/plateau/index_interieurs_additions.py` après ajout du fragment et des GLB, puis `--check`. Le script vérifie les identifiants, les fichiers et les champs d'adresse, et régénère uniquement `jeu/monde/interieurs_001_adresses.json`. Ce manifeste n'est pas une source artistique. Ne pas l'éditer à la main ni merger en conflit : le régénérer depuis les fragments finaux.
- Le plan peut préciser `eclairage`: `fond`, `ambiant`, `brume` (chaînes hex), `energie` (0,1–1,2), `densite` (0–0,03), `lueur` (0–1). Garder les matériaux de la recette et les luminaires locaux. Aucun effet sur les plans historiques, sans ce champ.
- Le joueur reste dans un seul volume avec collision dédiée et une seule banque chargée. Les adresses nouvelles ne chargent que leurs métadonnées au démarrage ; le plan complet est lu lors d'une entrée ou de la consultation de sa carte. Une recherche par nom, clé ou ID dans le menu Intérieurs évite le défilement massif ; la carte régionale et la mini-carte ne posent que des marqueurs voisins bornés.
- Contrôler chaque livraison avec les scripts `controle_interieurs_001.gd` (géométrie, appuis, vues) et `verifier_acces_001.gd` (rue, E, M/Tab, collisions, retour). Lire les vues produites en vrai rendu isolé ; un test sans affichage ne certifie pas l'ambiance. Conserver les métriques et les limites dans le carnet de la maison.

## Résultat de la première épreuve

- Godot 4.8 stable, exécution locale isolée sans affichage du nouveau module sur une scène de test minimale : 105 contrôles, 0 écart, 100 requêtes comparées à la recherche exhaustive ; maximum 49 adresses examinées à un seuil sur 20 001, témoin et recherche compris environ 1 094 ms. Fixtures Python : 5/5 tests, dont le réexport des scènes nommées E/R/L, et les 38 positions extérieures historiques (ordre ancien contre porte la plus proche sur les mêmes candidats en plan, sans écart ; altitude/collision à vérifier en jeu).
- Contrôle complémentaire sur l'inventaire réel gelé le même jour : premier essai révélant la divergence R/L (4 chiffres, zéro admis, contre la convention E à 5 chiffres). Après correction stricte de ce format dans le moteur, le manifeste Python et le réexport Blender, 160/160 contrôles Godot cumulés sans écart. Projection de 19 745 nouveaux seuils potentiels et 38 historiques dans 18 446 cellules, max 3 seuils/cellule ; à chaque adresse, le voisinage utile examine au maximum 7 seuils (p95 = 4, max 4 dans le rectangle). 50 requêtes réelles comparées au témoin exhaustif ; un fragment effectivement livré et son manifeste relus et concordants. Environ 376 ms pour toutes les requêtes réelles et le témoin exhaustif sur la machine d'essai, non une mesure de FPS. Rejouer le même banc Godot avec `-- --inventaire=<chemin absolu vers docs/cartes/001-v2/donnees/interieurs_ordinaires.csv>`, depuis le projet jeu.
- Aucun GLB de production n'a été construit pendant cette épreuve. Les scènes réelles nécessitent encore le contrôle visuel et les tests de marche précédents ; ne pas assimiler les compteurs synthétiques à une mesure de FPS, de charge de tous les bâtiments ou de qualité graphique.

Les autres plateaux utilisent les destinations de leurs propres séries : 301–308 pour les transitions, 401–441 au 003, 501+ au 004, 601+ au 005, puis 1001–3099 pour les intérieurs historiques et leurs issues. Le nouvel espace 100001–399999 ne chevauche pas ces plages. La halte locale facultative n'était pas disponible dans les intérieurs 001 et reste inchangée : aucune préférence ou ancienne sauvegarde n'est migrée.

L'export miniature Windows, avec le même filtre des fichiers hors ressources, a inclus le manifeste et un fragment synthétique. Le PCK copié seul dans un répertoire neuf (aucun fichier JSON ni projet à côté) s'est lancé en mode sans écran et a lu les deux documents. Ceci vérifie le conditionnement, pas encore l'export complet du jeu.


## Inventaire des intérieurs ordinaires de la Cité du Départ (001)

### Périmètre et reproductibilité

Le dénominateur est **19 745 bâtiments** sur le commit `ddc478c0d4fb409b392c7598abfa3a6f52fedf3b` : 17 454 Cite, 603 Rue et 1 688 Logette. Les 8 adresses de métier déjà ouvertes sont conservées dans le CSV à titre d'exclusion. Les 26 entrées existantes ne sont ni recréées ni comptées dans les nouvelles réalisations. Les bâtiments particuliers, composites, reconnus ou emblématiques et les autres bourgs sont exclus. L'empreinte de la liste des origines dans le périmètre est `5bbb4478d48fd9120c6e3ec7c278a45e414aeb840386d5567192acb979c72ae2`. Un changement de la liste ou des exclusions arrête l'outil au lieu de changer silencieusement le dénominateur.

Rejouer depuis une copie de travail de confiance en lecture seule :

```powershell
python -B outils/plateau/inventaire_001.py --repo . --sortie "$env:TEMP/aincrad-inventaire-001" --ref HEAD
python -B -m unittest discover -s outils/plateau -p test_inventaire_001.py
```

`--ref` épingle les fichiers sources Git (HEAD par défaut). Le contenu de la copie de travail est comparé aux octets Git ; seules les différences de fins de lignes CRLF sont acceptées pour les textes. Le JSON distingue les SHA-256 Git et ceux du disque. Les fichiers d'ajouts non suivis sont signalés, jamais confondus avec une publication. Le CSV est stable, trié par provenance E/R/L et suffixe numérique ; les dix tests synthétiques contrôlent le matching 1 cm, l'ambiguïté, les doublons, l'empreinte de périmètre, la lecture de trois formes de fragments et la non-promotion automatique en QA.

### Identifiants et emprises

L'origine `E#####` est le numéro de rang de l'implantation V2, `R####` désigne un ajout de rive, `L####` un ajout Logette ; elle identifie une maison précise à travers les variations de modèle et matériaux. Un code `Cite3` ou `Rue1` est partagé par des dizaines ou des milliers de maisons et ne peut pas servir de clé. Les identifiants numériques réservés sont 100000+suffixe E, 200000+suffixe R, 300000+suffixe L ; ne pas re-numéroter ces origines. Les cinq voies de travail utilisent suffixe modulo 5 ; les tuiles géographiques de 256 m sont indicatives, pas des districts canoniques. Les coordonnées d'arrivée proviennent du binaire de placement LOD0, en mètres réels, et correspondent à 19 753/19 753 maisons dans le modèle actuel. Les dimensions sont celles de la coque extérieure, pas les mesures d'une scène intérieure déjà conçue. Les tâches peuvent avancer indépendamment sur un sous-ensemble de ces clés.

### Préfiltre d'accessibilité, puis test réel

Le rayon de 0,35 m et les sondes d'axe à 0,8/1,2/1,6/2/2,4/2,8/3,2 m du seuil, croisés avec les appuis extérieurs du plan, donnent 19 257 approches sans appui détecté et **488 obstacles proches**. Les 488 ne sont jamais retirés de la file. Ils sont traités comme des anomalies potentielles : contrôler la vraie collision et le terrain en jeu, rechercher la distance d'interaction et la pose de sortie utilisables depuis la rue, modifier la configuration du seuil (ou corriger le décor ordinaire sans toucher les bâtiments iconiques) si nécessaire, puis re-tester aller-retour et documenter. Une sonde plane ne prouve ni l'accessibilité de la rue, ni la géométrie finale, ni le franchissement de la carte. Les 19 257 sans appui doivent également passer les tests effectifs.

### Suivi des plans et de la qualité

L'outil charge le registre historique `jeu/monde/interieurs_001.json` et les fragments dans `jeu/monde/interieurs_001_additions/*.json`. Formats acceptés : plan direct `aincrad.interieur/1`, index `aincrad.interieurs/1` ou `{cle, plan}`. Toute collision de clé/ID, ID différent de l'origine stable, seuil sans emprise ou ambiguïté déclenche un échec. La simple présence d'un plan ne change jamais le nombre de maisons terminées : le CSV indique `a_faire`, `fragment_present` ou `a_controler` et une colonne QA indépendante. Le seuil d'un plan doit correspondre à la façade de cette origine avec moins de 3 cm d'écart : le recul du joueur peut changer, mais pas arbitrairement l'adresse.

Le registre explicite, **non créé par l'inventaire**, peut être passé avec `--qa-registre chemin.json` (sinon `jeu/monde/interieurs_001_validation.json` s'il existe). Exemple de schéma, uniquement fictif :

```json
{
  "format": "aincrad.qa-interieurs-001/1",
  "validations": {
    "E00001": {
      "plan_sha256": "sha256 du JSON canonique UTF-8 compact et cles triees",
      "assets_sha256": {"jeu/art/interieurs_001/exemple.glb": "sha256 du fichier valide"},
      "checks": {"assets_graphiques": true, "collisions": true, "entree_sortie_E": true, "carte": true, "regression": true},
      "preuve": "Lien exact vers le compte-rendu et les preuves de verification"
    }
  }
}
```

Il faut un enregistrement par origine, un SHA-256 correspondant au plan exact, des empreintes de ressources encore valables, les cinq contrôles explicitement positifs, et un pointeur de preuve non vide. La modification d'un plan ou d'un asset invalide l'état QA. L'outil ne fabrique pas ces preuves et ne prétend pas refaire les tests en jeu ; `qa_valide` est la lecture d'une validation existante. La publication sur main est à vérifier indépendamment, au ref choisi. Les résultats `completed_ordinary` ne comptent que les `qa_valide` explicitement enregistrés. Pour la validation visuelle, utiliser les outils de rendu et de test Windows isolés déjà documentés dans le dépôt, garder les sources Blender éditables et comparer les angles/détails au niveau de finition des lieux iconiques.

### Prochain lot possible

Les origines E00005 et E00006 sont des arbres : aucune maison à produire. Les trois bâtiments E00004, E00007 et E00008 ont un toit-terrasse et aucune obstruction plane détectée, sans contrôle de marche réel.

| Origine | Projet d'usage (hypothèse, non canonique) | Coque l × p (m) | Hauteurs de niveaux (m) | Seuil x,z (m) |
|---|---|---|---|---|
| E00004 Cite8 | Atelier couture/teinturerie, mobilier dédié, tissu et boiseries | 14,3474 × 10,0723 | 4,4004 + 3,5741 | 2708,51675 ; 1189,62566 |
| E00007 Cite3 | Fournil de quartier, four et réserves spécifiques | 17,4628 × 12,0320 | 3,6862 + 3,1925 + 3,1925 | 2769,82452 ; 1191,82453 |
| E00008 Cite3 | Maison d'un cartographe et relieur, rangements de plans | 20,3378 × 10,9550 | 3,7701 + 3,2651 + 3,2651 | 2593,89647 ; 1191,56738 |

Ces usages sont des pistes de conception. Ils ne constituent ni des références narratives, ni des habitations terminées. Préserver la façade existante et le gabarit humain ; distinguer la mise en scène, les mesures et les vérifications.

## Production paramétrique de mobilier

Le module natif `outils/plateau/mobilier_variantes.py` et son [contrat](../../outils/plateau/MOBILIER_VARIANTES.md) proposent douze structures originales (rangements, tables, bancs, lits) et des graines actives sur la géométrie. Le témoin de recoloration est rejeté comme différence géométrique. Sept tests Python, 17 modèles de démonstration contrôlés dont 16 signatures distinctes, parité binaire GLB/JSON et revue studio. Ces formes restent des bases pour les recettes métiers, pas des maisons livrées. Le placement, les dimensions, le passage E, les collisions, la composition et chaque rendu doivent toujours être contrôlés. Les modules de fabrication et les objets propres au métier restent éditables ; limiter le stockage par instanciation des répétitions réellement identiques, sans présenter une recoloration comme une nouvelle structure.

Les poses de série sont instanciées à leur angle et position réels : le [précontrôle inter-lots transformés](../../outils/plateau/AUDIT_INTERIEURS_POSES.md) détecte des croisements qui échappent au contrôle du seul GLB local. Exécuter sur un contrat ciblé, vérifier et justifier les contacts voulus, corriger les défauts visuels réels puis passer le banc de marche et les rendus.

La [file de recette immuable et de publication individuelle](../../outils/plateau/INSTANTANE_QA_001.md) permet une adresse à la fois, des instantanés par maison, un contrôle de preuve, un précontrôle natif et la préparation contrôlée du registre. La revue indépendante et les rendus authentiques restent obligatoires.

## Registre de réservation et publication

Le 31 décembre 2026, le registre coopératif `dot/interieurs001-reservations` a été initialisé à `180cc29f45469704ca8a201c102a931a6fd1efd6` après audit exact des références et de l'inventaire : 97 adresses suivies, dont 88 candidats historiques protégés, 5 candidats avec propriétaire confirmé et 4 adresses réservées. Les 21 maisons déjà validées sur main n'ont pas été réimportées. La protection GitHub active, exclusivement sur cette référence, interdit suppression et poussée non fast-forward, sans dérogation. Aucun autre réglage de branche n'est modifié. Le premier changement concurrent de candidat (E00827) a été vérifié sur l'historique descendant. Ce registre est une coordination, pas une preuve d'authentification ni de validation graphique.

- Utiliser [l'outil de réservation](../../outils/plateau/reservations_001/RESERVATIONS-PROTOTYPE.md) sur un clone Git normal : `inspect` avant toute prise, `reserve` avant la fabrication, `candidate` après vérification du pin distant exact, `merge` seulement après confirmation par l'intégrateur de la présence du résultat validé sur main. Les propriétaires de chantier doivent rester identiques dans ces transactions. Fournir l'inventaire et les exclusions à jour, issus du main exact et des branches; les clés de l'inventaire sont en minuscules. Aucun renouvellement par suppression, aucun force push. Les candidats historiques non attribués ne peuvent pas être modifiés ou rendus libres sans arbitrage explicite.
- Pour l'intégrateur, [publication locale contrôlée](../../outils/plateau/PUBLICATION_LOCALE_001.md) : dry-run avec preuves exactes d'entrée, de marche, visuelles et d'avis indépendant, puis application explicite si conforme. Le script ne réalise aucun push et ne crée aucun avis ; il produit deux commits locaux, vérifie le changement d'une seule adresse et consigne leurs preuves. La régression est le nombre de contrôles de la phase `marche` précédente, pas le total géométrie + marche. Vérifier main distant, ascendance, diff et effectuer un push normal uniquement après validation complète.
- Les deux outils ont subi respectivement 14 et 8 tests synthétiques indépendants sur Windows. La publication locale a également été éprouvée sur E00728 et E00433 V2, avec inventaires et preuves réels, sans stderr pour les étapes dry-run, application et inventaire. Le dossier d'état reste hors checkout. Toute divergence arrête l'automatisation : conserver les preuves, inspecter et reprendre explicitement, plutôt que réécrire un travail en cours.


Pour préparer les exclusions d’une nouvelle réservation, utiliser [le snapshot exact en lecture seule](../../outils/plateau/reservations_001/RESERVATION-SNAPSHOT.md), qui inspecte les arbres de toutes les branches et les clés du registre, vérifie le périmètre et les empreintes des sources de géométrie, et refuse un changement des références pendant la lecture. Utiliser `blocked-keys.json` pour réserver, et `published-blocked-keys.json` uniquement pour rendre une réservation propre jamais publiée. Les propositions de réconciliation coordonnateur restent en mode sec et ne rendent jamais libre un candidat historique. [L’application coordonnateur séparée](../../outils/plateau/reservations_001/RECONCILIATION-APPLY.md) ne peut marquer un tel candidat « merged » qu’après preuve QA et identité exacte des artefacts sur main, revue du JSON, gel bref des pushes, vérification de la protection du registre, confirmation explicite, puis push normal du seul registre. Les 12 tests bare et la revue indépendante ont réussi ; aucune application réelle n’est encore revendiquée. L’outil a été testé sur 17 cas synthétiques et un snapshot réel couvrant 165 arbres de branches, sans clé non enregistrée ou pin obsolète au moment du contrôle.

La [recette initiale isolée portable](../../outils/plateau/RUNNER_INITIAL_001.md) produit par défaut un plan sec, puis utilise un verrou GPU commun en mode explicite. Elle vérifie le nombre de contrôles de marche réels de la maison précédente, l’identité des artefacts, les remaps, l’import, la marche, la régression et les captures natives. Qualifiée sur un cas réel E00026 : 582 contrôles, 50 images, régression E00433 260/260. Aucun lancement automatique sans l’option d’exécution, aucune décision artistique, aucune publication. La revue indépendante et la publication locale contrôlée restent deux étapes distinctes.


## Finition locale d'une pose de serie

Le plan genere par la recette peut declarer, uniquement pour une correction ciblee du relief du bois, le champ facultatif suivant (nom de serie fictif) :

    "finitions_series": [{"serie":"SerieBanc_0","instance":0,"bois_pente":0.0}]

Chaque entree contient exactement ces trois cles. La serie doit exister dans le plan et dans sa banque, et l'instance designe son index entier de pose a partir de zero; la pente est un nombre fini entre 0 et 1 inclus. Une declaration vide, dupliquee, inconnue, hors bornes ou visant une serie sans triangle UV2 couche 2 est refusee. Les maillages specialement assembles pour l'eau ou la perspective ne sont pas eligibles. L'index de carte conserve ses champs et sa serialisation. Le controle hors moteur lit les accessors TEXCOORD_1 float32 et indices de la seule banque ciblee, refuse les encodages non pris en charge et ne remplace pas l'import natif. Le moteur verifie a nouveau la couche sur les triangles du Mesh importe avant d'entrer.

Le parametre d'instance multiplie seulement la perturbation des normales du bois de couche 2. La valeur par defaut 1 conserve l'expression historique exacte, sans reglage d'instance sur les anciennes maisons. Une valeur 0 supprime uniquement cette perturbation du scan; elle ne supprime pas les veines d'albedo, la rugosite, les autres normales, ni les reflets. Aucun changement de matiere partagee, aucune commande joueur ni cas special d'adresse. Ne pas employer ce reglage sans preuve locale et revue visuelle des deux ambiances. La recette source doit produire le plan; ne pas modifier la geometrie, les portes ou les trajets pour ce reglage.

Verifier par les tests Python de l'index, puis le temoin natif synthetique sans image (commande atelier a lancer sur copie complete et importee) : godot --headless --path jeu --script outils/plateau/verifier_finitions_series_001.gd. Le test ne remplace pas le banc graphique. Pour toute adoption du shader, comparer aussi une maison sans champ et des matieres non ciblees jour/soir, avec une revue independante des captures; la parite semantique du code ne garantit pas une sortie pixel identique. Un changement de plan requiert une nouvelle preuve native complete.

Qualification E29 (jouetterie sans opt-in), 31 décembre 2026 : 13/13 tests Python, 20/20 contrôles du témoin natif synthétique. Les essais naturels A/B et A/B/A restent en HOLD : le témoin A/A varie aussi, notamment avec la phase temporelle des lampes. Sans ajuster les seuils, le témoin A/B à phase de lampe identique (19,375 s, instrumentation de test uniquement) a passé 4 x 220/220 contrôles et produit 96 captures natives : 47/48 paires PNG identiques octet pour octet, la dernière diffère de 125 composantes RGB d'une unité (moyenne absolue 0,000035722245). Les ROI cheval et toitures sont strictement identiques jour/soir. Revue indépendante favorable sur ce périmètre seulement. Comparaison SHA-256 `720571d959bd4cf8c17edd958c76b28135fb1178a0c586525ea4e47cf40785f9`, plan `440d1b4bb59e0b18e4412017e049123892656acf748039c694e04483f05656f5`, revue `bd9f386ce5f4729594e9ae14cc6b629bf85e485a520d905152499cb4e3e49c39`. Essais naturels conservés (`2e6fcfffcef9ed7d8ff529cfbc7f0e33aad8aa03cb90b6cc3c4db21c3af5e996`, `f50992d15810b779d124fa0e83f014b13b1b795b8a932709987afe81ed8436e2`). Les deux branches instrumentées ne sont pas intégrées ; le code des lampes reste inchangé. Ce résultat ne prouve pas une identité universelle en temps libre. La première maison avec opt-in, E05124, reste soumise à sa recette native intégrale et à sa revue artistique.

Premier opt-in E05124 V9, recette réelle du 31 décembre : HOLD à l'entrée de la banque importée, avant marche ou rendu (2 contrôles, 1 écart ; QA `ad78494ed7dd788bbfb65666c7b152040e52312e`, erreur SHA-256 `57b269841d11308c67d008e625fff365a8318c5f14e0d34ec2b8401deae2e387`). L'ancien témoin synthétique construisait directement un ArrayMesh, sans compression d'import. Sur la scène Godot importée exacte (`8186ee3728ca577490de5154f272a37125ae3f1290028480983135fbf806e967`), les 1 032 sommets bois de la série ont UV2.x = 1,99986219406128, soit un écart supérieur à 0,0001 ; 580 triangles correspondent à la couche bois du GLB. Le shader classe déjà `round(UV2.x)`. Le validateur natif utilise désormais la classe 2 non ambiguë (1,5 < x < 2,5, finitude et trois sommets obligatoires, demi-entiers refusés), tandis que le validateur source GLB conserve ses codes entiers stricts. Ni shader, ni réglage d'import, ni géométrie, ni plan modifiés. Témoin CPU headless indépendant isolé : ancien refus reproduit, 29/29 cas synthétiques dont frontières/mélanges, 580/580 triangles reconnus, seule instance 0 sélectionnée, index erroné refusé ; 13/13 tests Python, 13 fichiers d'entrée re-hachés sans changement. Reçu SHA-256 `c6ec1c1e1183cd9f014ed95bb43e39cdc0f02d0d3099465e7925640917d0ded0`, patch `45e42251786551754fad38f570fbb27b7d68140ed55d19565e3058765309caf6`. Cette preuve spécifique ne valide pas la maison : nouvelle recette native complète et revue graphique indépendante obligatoires.

## Mesure de cadence : lecture groupée des objets Git (expérience non adoptée)

Le 31 décembre 2026, quatre recettes natives closes ont fourni 651,68 s de durée cumulée, dont 377,55 s graphiques (58 %), 34,67 s d'import (5,3 %), 49,46 s de remap/attestation. La lecture groupée `cat-file --batch` avec hachage SHA-256 diffusé et SHA Git vérifié a été comparée au lecteur normal sur les quatre mêmes dossiers dans un ordre A/B alterné. Après contre-revue, garde-fous contre les dépôts incomplets et références de remplacement, relecture des remaps contrôlée et reconstruction UTF-8 stricte, la V3 finale a obtenu 8/8 comparaisons exactes et 22/22 tests (13 historiques et 9 nouveaux). Temps de la portion mesurée : 15,388121 → 13,358891 s (−13,19 %, médiane 3,97162 → 3,34494 s, gain 0,507 s par paire). Le seuil pré-enregistré de réduction d'au moins 20 % n'est pas atteint ; **ne pas intégrer ce prototype comme accélération**. Aucun contrôle, rendu, ni preuve du moteur n'a été supprimé ou réutilisé. Ce résultat n'est pas un gain de la recette entière. Rapport final SHA-256 `1ba4cc7b6e39db9ea0851dcb6d831d187a6b56628f733bfb127dd2594faf7d2b`, patch expérimental non intégré `a06294b80e9fc2c7d11bd3d9d19c7e2d3d0943ceed475c88e8365e22787797ec`, manifeste `b10a75cc54ccf17b1ccba231ebaf4863255412873984a5ee52117b01669d12c7`, protocole et résultats `cec68d77420f54e83719ddb7e225bdf9bff72dfec3f1561fb1d870afac35736d`. Privilégier la préparation CPU de candidats distincts et les preuves de qualité en parallèle, tout en réattestant leur base courante et en conservant la recette native complète et le verrou GPU.

## Production en masse et file de contrôle indépendante (décision du 31 décembre, 22 h 34)

La fabrication prend désormais la priorité : quatre ateliers autonomes préparent des compositions distinctes avec le [tronc commun](../../outils/plateau/INTERIEURS_001_BATCH_TRONC.md) versionné, puis un contrôle rapide d’identité, géométrie, accès, route, fichiers et empreintes. Le [coordinateur de réservations groupées](../../outils/plateau/reservations_001/RESERVE_WAVE.md) garde les clés disjointes. Un blocage de géométrie est enregistré ; la clé reste réservée, sans relâcher les contraintes de marche. Les nouveaux modules ne réécrivent pas les recettes déjà figées.

Le [contrôle d’intégrité du stock](../../outils/plateau/reservations_001/AUTHORED_STOCK.md) distingue les adresses réservées, les modèles effectivement exportés et archivés, les candidats matérialisés avec leurs cinq fichiers, puis les maisons validées et intégrées. Les sources compactes, plans, fiches et manifestes de stock sur une branche dédiée n’activent pas le jeu ; aucun binaire non vérifié n’est fusionné dans main. Les empreintes des archives et de chaque fichier sont conservées, les localisateurs privés ne sont pas publiés. Le contrôle de stock ne remplace ni import, ni preuve de collision, ni direction artistique.

Deux premières réservations de 120 adresses chacune ont été effectuées. La première vague a livré 118 exports complets vérifiés par reçus de hachage et contre-lecture de quatre archives échantillonnées ; les deux exceptions demeurent réservées. Les quatre ateliers poursuivent la fabrication sans attendre la totalité de la QA. L’intégrateur intercale un premier témoin natif d’une nouvelle recette dans la file historique, pour détecter les défauts systématiques tôt ; cet échantillon ne valide aucune autre maison. Les tests natifs, E aller et retour, collisions, marche, performance, revue des deux ambiances et contrôle des finitions restent obligatoires avant intégration individuelle.

L’atelier ancien E00012 (1 015 contrôles, 36 vues) et E00016 (1 477 contrôles, 46 vues) ont franchi les contrôles techniques mais présentent des intersections de rideaux/appuis et de tringles/cloisons confirmées par intersections de triangles. Ils restent en attente de correction localisée ; aucun gain de maisons validées.

## Compatibilité des couleurs d’éclairage des premières recettes groupées

La première maison de stock matérialisée (E10077) a arrêté la phase géométrique native sur 44 contrôles : `Color.html_is_valid` recevait un tableau RGB au lieu d’une chaîne HTML, puis l’environnement était nul. Les 120 plans de commerces des quatre premières vagues utilisent exactement les valeurs linéaires produites par `maillage.rgb(hex)` (gamma 2,2), multipliées par 0,82 pour le fond ; ambiant et brume sont déjà des chaînes hexadécimales. Les autres ateliers produisent des chaînes. La V5.1 des commerces émet également des chaînes.

Le décodeur conserve le chemin existant pour les chaînes HTML valides. Pour les anciens tableaux numériques RGB ou RGBA bornés et finis, il applique l’inverse gamma 2,2, quantifie sur 8 bits et conserve l’alpha linéaire ; toute forme invalide laisse la valeur par défaut. Ce n’est pas une conversion sRGB normalisée par morceaux ni une autorisation de nouveaux formats arbitraires. Ni le shader, ni le modèle, ni les plans archivés ne changent.

Contre-revue du patch ; hôte Godot isolé : 1 383 contrôles du décodeur dont 64 plans historiques et 21 paramètres identiques, puis 120/120 couleurs attendues exactement reconnues. Test du script chargeant le runtime complet : 35/35, stderr vide ; E10077 exact importé avec correctif local : 210/210 contrôles géométrie/marche et régression native E41 112/112. Preuves SHA-256 `179ed95134bb4070e119dc754d818dcf17a4ba0e504280dbc10fbea6349e5c16`, `2536dea052b80cd8a215c679e003f180ed9d9e0e29396b03bf842f813fcfcb7e`, `6c4ffb0b83a6a4f3e6c6a89d73f617395c97c6692d8a81764f70482aa8dcad8c`. La recette graphique complète E10077 sur la base intégrée reste requise : aucune validation de maison par échantillonnage.

### Reprise des rosettes et des fils d’indigo · 1er janvier 2027

Sur la branche `atelier/001-tentures`, la classe `BaieCourte` s’emploie à la demande dans les recettes de fenêtres sur des murs étroits. La menuiserie de la Cité, les battants clos et les autres maisons gardent leur réglage initial. Deux consoles portent une tringle moins longue que la baie. Les cinq attaches de chaque pan rejoignent le sommet de ses plis. Les fenêtres trop proches des marches, poutres, cloisons ou meubles reçoivent des losanges de bronze dans le plan du vitrage. Chaque recette nomme les travées qui le nécessitent.

L’[exemple de construction et de recoupement des volumes de Blender](https://docs.blender.org/api/current/mathutils.bvhtree.html?highlight=bvh) sert à confronter les triangles des GLB après remise en place de leurs exemplaires. `controle_tentures.py` compare l’étoffe à son appui, puis l’étoffe et la tringle aux autres décors. Sur les témoins d’origine, les 33 voilages de E00012 et les 40 de E00016 traversaient leur appui. Après une première coupe, 9 et 12 emplacements restaient encombrés. Avec les vitrages ajustés, les 24 et 28 voilages conservés passent ces contrôles. Les montants ancrés dans les murs et les surfaces de collision ne font pas partie des tentures. Le test ne tranche ni le style ni la marche.

```powershell
$sortie = Join-Path $env:TEMP 'controle-lin'
foreach ($adresse in 'e00012','e00016') {
  & $blender --background --threads 1 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/fabriquer_tentures.py -- $sortie $adresse
}
& $blender --background --threads 1 -noaudio --factory-startup --python-exit-code 1 --python outils/plateau/controle_tentures.py -- $sortie e00012 e00016
```
