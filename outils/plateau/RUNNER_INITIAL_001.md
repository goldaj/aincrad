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

Tests : `python -B -m unittest discover -s outils/tests -p test_lancer_initial_001.py`. Fixtures synthétiques; aucun lancement du moteur par ces tests. Le test de lecture du rapport historique réel a confirmé 260 contrôles de marche, sans régression ni QA rétroactive. La voie complète a été qualifiée sur E00026 (retouche art03), le 31 décembre 2026 : 220 contrôles géométrie/marche, régression E00433 260/260, puis 582/582 contrôles agrégés et 50 captures réelles. Rapport SHA-256 `da7be36b4be633880a7e381e5771a9b4230d2be8d0e80675c4a351a91195187f`, plan du lanceur `aa4b9789c0c251d6b319a4f39eb25523b88d449c20e4bc7a6ec0e75710870b89`, publication indépendante de E00026 sur main `d2f486147d67a6af6a5d24a741b707c846e57032`. Le verrou a été libéré normalement. Aucun verdict artistique n’est émis par le lanceur.
