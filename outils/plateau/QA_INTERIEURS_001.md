# File séquentielle des contrôles d'intérieurs ordinaires (001)

L'outil planifie, exécute en série et agrège les preuves existantes du moteur. Il ne dessine aucun décor, n'approuve jamais une maison, ne régénère aucun asset/registre et ne fusionne aucune branche. Un résultat `revue_visuelle_requise` signifie seulement que les quatre phases techniques sont vertes et les fichiers de preuve présents. Le responsable compare ensuite **toutes les vues jour et soirée** et les parcours au niveau de qualité artistique du projet; il consigne son verdict et fait la fusion de cette maison séparément.

Avant une QA de lot, [la file de staging des candidats](STAGING_CANDIDATS_001.md) prépare les artefacts exacts dans un worktree de QA dédié, régénère une seule fois le manifeste et ne publie rien. Elle exige ensuite la revue visuelle avant un rejeu isolé sur une base récente.

## Rejouer

Préparer une branche d'intégration propre, inclure les fragments/GLB et régénérer le manifeste via `index_interieurs_additions.py`, puis importer le projet Godot. L'outil refuse un cache local ne correspondant pas au GLB (contrôle source/destination MD5 de Godot, complété par SHA-256 des fichiers réellement testés).

```powershell
python -B outils/plateau/file_qa_interieurs_001.py planifier `
    --repo . --godot "$godot" --sortie "$nouvelle_sortie" e00004 e00005
python -B outils/plateau/file_qa_interieurs_001.py executer "$nouvelle_sortie"
python -B outils/plateau/file_qa_interieurs_001.py agreger "$nouvelle_sortie"
```

La première commande ne lance aucun banc; `--version` de Godot relève seulement la version. Le moteur normal (sans suffixe console) est celui du banc Windows existant; `--godot` doit le désigner. Garder la même révision et les mêmes imports durant la file. Un verrou interdit deux exécutions du même plan, mais le responsable doit également éviter de lancer une autre file GPU sur cette machine. Chaque phase crée son nouveau répertoire hors dépôt et sépare données utilisateur, journaux et captures; le bureau Win32 non interactif, l'audio Dummy et la priorité basse du lanceur sont conservés sans possibilité de fallback sur le bureau courant. Le script SceneTree n'active pas simultanément `controle.gd`.

Ordre, par maison :

1. Géométrie, appuis, collisions, vues : `controle_interieurs_001.gd` sans affichage.
2. Marche réelle, E, M/Tab, recherche au clavier, mini-carte, sortie : `verifier_acces_001.gd` sans affichage.
3. Le même parcours complet en mode équilibré de jour à 1440 × 810, toutes les vues déclarées, sans imposer de lanterne.
4. Le même parcours en soirée, toutes les vues.

Pour les plans additifs superposés, le banc capture en outre `plan_niveau_0`, `plan_niveau_1`, etc., dans chaque ambiance et imprime le compteur `PLAN_NIVEAU` (altitude et volées visibles). Le menu réel est présenté à chaque niveau, sans déplacer le joueur; la position et la sélection initiales sont rétablies. La file exige ces images en plus des vues et du plan d'entrée.

Aucune phase `--court`; un échec technique évite seulement de gaspiller les rendus suivants de **cette** maison, sans dispenser de leur rejeu après correction. La file continue avec les autres candidats. Pas de relance destructive ni de réutilisation de vieux journaux; un dossier incomplet existe comme preuve de tentative. Une nouvelle révision exige un nouveau plan et un nouveau dossier. Si l'exécution est interrompue sans nettoyage du verrou, le responsable vérifie l'arrêt réel du PID avant de retirer `execution.lock` pour reprendre; une phase incomplète doit être rejouée dans une nouvelle file.

`plan.json` garde la révision Git, version et SHA-256 Godot, empreintes des scripts, manifeste, plans, GLB et scènes importées, et les commandes exactes. `etats/*.json` garde l'heure, le code de retour, la durée et les SHA-256 des journaux/captures à leur création. `rapport.json` vérifie la provenance et les résultats : bilan final non ambigu, compteur non nul et zéro écart, absence de message d'erreur moteur, trajet nominal identifié, toutes les captures prévues et leur intégrité PNG (dimensions, CRC, IEND). Les images non revues restent non validées. Aucun score n'est créé pour une phase absente.

## Qualification GOLD-R&D

Hypothèse : une file séquentielle et réutilisable élimine les commandes manuelles répétitives, collisions de processus/nommage et rendus inutiles après échec, sans supprimer une phase du protocole. Témoin : commandes de QA séparées E00002/e00003; nouveau protocole conserve les deux bancs headless ainsi que les deux rendus complets. Critères avant essai : pas d'activation `--controle` avec le script direct; les anciens modes du lanceur inchangés; aucun verdict technique positif à partir d'une capture tronquée/ancienne, d'un journal incomplet, d'un échec moteur ou d'une provenance non vérifiée; aucune approbation visuelle automatique.

Tests sans GPU : `python -B outils/tests/test_file_qa_interieurs_001.py`, `python -B -m unittest discover -s outils/tests -p test_controle_isole.py`. Les rapports réels précédents géométrie E00002 (52/0) et accès E00003 (121/0) ont également été relus sans modification et leurs bilans reconnus; une capture E00002 1440 × 810 a passé le contrôle de structure et d'empreinte. Ce rejeu vérifie le parseur; ce n'est pas une nouvelle QA de ces maisons. Gain de temps réel de la file à mesurer après premier lot, pas d'estimation inventée.

Une vue de recette partageant un nom réservé du parcours (p. ex. `arrivee`) est enregistrée avec le préfixe `vue-`. Les deux images sont exigées : aucune preuve de marche n’est écrasée par une caméra de recette. Les doublons après préfixage restent refusés.

Le [brouillon de preuve technique](PREUVE_QA_INTERIEUR_001.md) recalcule et vérifie les empreintes des reçus, journaux et captures d’une recette historique, puis produit le tableau exact. Aucun changement de registre ni autorisation de fusion.
