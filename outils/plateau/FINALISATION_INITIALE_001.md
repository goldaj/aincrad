# Contrôle isolé initial d'une maison 001 (option de publication)

**Hypothèse GOLD-R&D** : un candidat prévolé hors moteur ou en headless de lot peut être intégré sur la base main récente et recevoir directement une recette isolée réelle en quatre phases. On évite alors un premier rendu de lot suivi du même rendu isolé. Le gain (potentiellement deux passages GPU vers un seul) reste à mesurer sur les maisons effectivement livrées. Le prévol de lot ne remplace aucune phase : ni géométrie, ni marche, ni jour, ni soir, ni régression. L'avis artistique de tout candidat reste indépendant, complet et lié aux captures exactes.

## Préparer puis contrôler

1. Figer les SHA complets non-merge et les cinq artefacts obligatoires et les dépendances facultatives nommées de **la seule** maison dans une spécification JSON hors dépôt (format de [staging](STAGING_CANDIDATS_001.md)). Utiliser la base `origin/main` actualisée, le worktree isolé et propre à cette base sur branche QA dédiée, jamais main. Exemple PowerShell, variables données par l'intégrateur :

```powershell
python -B outils/plateau/staging_candidats_001.py planifier --repo "$source" --base origin/main --godot "$godot" --specification "$specification_unique" --sortie "$plan_staging"
python -B outils/plateau/staging_candidats_001.py stager --manifest "$plan_staging" --worktree "$publication_isolee" --preuve "$preuve_staging"
```

2. Importer Godot dans **cette** copie. Vérifier les remaps spécifiques, les committer seuls si nécessaires (descendant direct), et attester l'import avec `staging_candidats_001.py attester-import` selon la documentation existante. Ne pas modifier les plans après la constitution de leurs preuves. Planifier la file sur le HEAD exact avec une seule clef :

```powershell
python -B outils/plateau/file_qa_interieurs_001.py planifier --repo "$publication_isolee" --godot "$godot" --sortie "$qa" "$cle"
# Option de prévol des mêmes phases sur le même plan immuable, puis quatre phases complètes :
python -B outils/plateau/rejouer_headless_001.py "$qa" "$cle" --sortie "$preuve_headless"
python -B outils/plateau/executer_qa_une_maison_001.py "$qa" "$cle"
python -B outils/plateau/file_qa_interieurs_001.py agreger "$qa"
python -B outils/plateau/preuve_qa_interieur_001.py "$qa" "$cle" --json
```

La voie standard `file_qa_interieurs_001.py executer "$qa"` convient également lorsque aucune phase n'a encore démarré. Conserver la recette de régression de la maison précédemment livrée, sur le **même HEAD importé**, avec le banc headless réel existant, ses journaux et compteur. En mode initial, le reçu prospectif est obligatoire : un plan distinct est écrit avant l'exécution, puis les empreintes des sources, imports, moteur et argv sont vérifiées avant/après, le journal est relu et son SHA lié au plan QA exact. L'adresse de régression doit déjà être validée et distincte du candidat. Le nouveau dossier de régression doit être inexistant, tout comme son plan préalable adjacent ; ne jamais fabriquer un reçu à partir de journaux préexistants.

```powershell
python -B outils/plateau/regression_native_001.py --repo "$publication_isolee" --qa "$qa" --regression "$regression" --cle "$regression_cle" --attendu "$regression_n"
$regression_proof_sha = (Get-FileHash -Algorithm SHA256 "$regression/recu-regression.json").Hash.ToLowerInvariant()
```

La preuve adjacente `$regression-plan-regression.json` (nom du dossier, suffixe `-plan-regression.json`) et sa copie interne doivent être conservées. Elle est une chaîne de preuves locale sous contrôle du coordinateur, pas une signature de tiers contre falsification complète. Le mode historique rejeu reste compatible avec anciens journaux sans reçu prospectif ; s'il reçoit un SHA prospectif, il doit le vérifier aussi.

Seul l'intégrateur choisit le créneau GPU et lance les commandes. Aucun avis de lot antérieur ni comparaison de lot n'est exigé pour la voie initiale ; ne pas utiliser artificiellement `staging_candidats_001.py rejouer` ni produire un faux reçu de lot.

## Revue et finalisation

Faire inspecter par un réviseur **toutes les captures jour et soir**, notamment rue, arrivée, sortie, usage/occupation sans titre et vues secondaires, niveaux, décors, collisions visibles, variations et éclairage. Le réviseur fournit un avis réel (non fabriqué par le script) ; seulement si favorable, écrire la ligne unique exactement `Verdict artistique indépendant : favorable sur le contrôle isolé initial` (point final facultatif), puis justifier précisément dans un autre paragraphe, sans réserve bloquante. Dans la copie qui contient les nouveaux outils :

```powershell
Get-Content "$avis_texte" -Raw -Encoding utf8 | python -B outils/plateau/record_initial_review_001.py "$qa" "$cle" "$review"
$review_sha = (Get-FileHash -Algorithm SHA256 "$review").Hash.ToLowerInvariant()
python -B outils/plateau/finaliser_maison_001.py --mode initial --repo "$publication_isolee" --qa "$qa" --cle "$cle" --review "$review" --review-sha "$review_sha" --regression "$regression" --regression-cle "$regression_cle" --regression-n "$regression_n" --regression-proof-sha "$regression_proof_sha" --fiche "$fiche" --resume "$resume"
```

La commande est **sèche** par défaut : elle ne modifie aucun registre sans `--appliquer`, n'exécute pas de moteur, ne publie ni commit ni push. Après revue du brouillon, l'intégrateur peut appliquer, contrôler diff/inventaire, puis fusionner uniquement cette maison. Le mode `initial` exige plan/rapport d'une seule maison et quatre phases exactes, reçus et journaux/captures vérifiés, HEAD propre, plan/GLB exacts, plan QA SHA dans avis, avis indépendant unique explicitement initial et régression native réussie. `--comparaison` est refusé pour ce mode pour éviter de revendiquer un ancien rendu de lot. La provenance reste le véritable rapport isolé, jamais un reçu synthétique. Le mode historique `rejeu` reste le défaut et préserve son avis « favorable sur le rejeu isolé » et l'option de comparaison. Les deux modes refusent les rapports multi-adresses et les avis contradictoires. Ni l'un ni l'autre ne prouve de qualité ou validation utilisateur, Ultra ou VR.

## Qualification

9/9 tests unitaires locaux : six historiques + distinction initial/rejeu, avis multiples, périmètre/exclusivité des quatre phases, refus de comparaison antérieure en mode initial. Vérification lecture seule du vrai rejeu E13 : ses 650 contrôles et 44 captures demeurent compatibles avec le mode historique ; son avis ne peut pas être utilisé en mode initial. Aucun nouveau candidat initial n'est présumé livré par ces tests. Mesurer les économies réelles sur les essais futurs et conserver le repli historique si nécessaire.

La qualification du reçu prospectif comprend 10/10 tests synthétiques (lanceur simulé, aucun moteur démarré) : preuve cohérente, SHA absent, mauvais HEAD, import changé, compteur faux même rehaché, log changé, ancien dossier interdit, plan préalable absent, dérive pendant exécution, compteur attendu différent. Les neuf tests de finaliseur restent verts. Aucun nouveau reçu natif n'est revendiqué par ces fixtures ; le premier essai réel doit être vérifié avant publication.
