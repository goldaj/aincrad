# Contrôle isolé initial 001

`lancer_initial_001.py` orchestre la préparation et les quatre phases techniques d'une seule adresse, sans fusion, publication, ni validation artistique. À utiliser dans un worktree de publication réservé, jamais dans le checkout de travail d'un autre agent. Le défaut est **plan sec** (JSON stdout, aucune écriture ni lancement de Godot), et `--executer` déclenche le vrai banc. Les preuves antérieures sont relues mais jamais modifiées.

```powershell
python -B outils/plateau/lancer_initial_001.py `
  --repo $Source --worktree $Publication --base $BaseSHA `
  --cle e00001 --prev e00002 --tag initial-e1-v1 `
  --prior-qa $QaPrecedente --prior-report-sha $RapportSHA `
  --spec $SpecJSON --godot $Godot --console $GodotConsole `
  --staging-dir $Staging --qa-dir $QaRoot --gpu-lock $VerrouCommun
```

Les répertoires de sortie et le parent du verrou doivent déjà exister en dehors des deux repos. `--pythonpath` et `--dll-path` sont répétables pour une installation locale des dépendances Python et DLL (aucun chemin personnel codé). `$BaseSHA`, les SHA de commits dans la spécification JSON et le SHA256 du rapport précédent sont complets. Le plan refuse les états sales, une adresse déjà validée, une précédente adresse non validée à cette base, une branche retry existante, des preuves de sortie existantes, une ascendance incompatible, une phase marche absente/dupliquée, un reçu divergent et des journaux de marche falsifiés. Le nombre attendu de régression est celui de la **phase marche seulement**, non le total géométrie + marche. Le rapport, les logs et le pied de page natif concordent.

Après contrôle du plan sec, ajouter `--executer` dans un créneau GPU réservé. Le verrou est coopératif : tous les lanceurs doivent utiliser le **même chemin absolu** et aucun autre banc manuel ne doit tourner en parallèle. Il protège ce lanceur jusqu'à la fin du GPU ; il ne détecte pas un moteur lancé hors protocole. Chaque exécution crée des répertoires de profils APPDATA/LOCALAPPDATA et XDG isolés pour éviter les réglages partagés. Ne pas supprimer un verrou après un crash sans vérifier l'arrêt effectif des processus. Les preuves de l'essai interrompu restent intactes, un nouveau tag est nécessaire ; le worktree doit d'abord être revenu proprement à une base contrôlée par le responsable (aucune réinitialisation automatique).

L'outil réutilise `staging_candidats_001.py`, `file_qa_interieurs_001.py`, `rejouer_headless_001.py`, `regression_native_001.py`, `executer_qa_une_maison_001.py`. Contrôle stage unique, remaps uniquement attendus et descendant direct, import réel avec sortie/erreur conservées, attestation import + QA source exactes, géométrie/marche et nouvelle régression avant GPU natif. L'ancien rapport ne certifie pas le nouveau HEAD. En cas d'échec, arrêt sans publication ni rollback destructif. Le rapport agrégé favorable signifie `revue_visuelle_requise`, non validation. La revue indépendante de toutes les prises de vue de jour et soirée puis finalisation par le responsable restent obligatoires.

Tests : `python -B -m unittest discover -s outils/tests -p test_lancer_initial_001.py`. Fixtures synthétiques; aucun lancement du moteur par ces tests. Le test de lecture du rapport historique réel a confirmé 260 contrôles de marche, sans régression ni QA rétroactive. La voie d'exécution complète doit encore être qualifiée sur un candidat réel avec le responsable GPU avant adoption.
