# Publication locale ordinaire du 001 (prototype)

Ce script ne crée **aucune** preuve de moteur, ne prononce aucun avis artistique et ne pousse jamais de branche. Il orchestre uniquement le finaliseur existant après le contrôle indépendant réel et regénère l’inventaire. Il requiert une branche de publication dédiée `dot/interieurs001-qa-pub-<cle>`, le HEAD du contrôle isolé et le SHA `origin/main` utilisé pour son intégration. Le contrôle initial demande obligatoirement le reçu prospectif de régression. Le mode rejeu reste disponible pour la compatibilité des dossiers historiques, sans synthèse de preuve.

## Utilisation

Sur le checkout exact associé au `plan.json` de contrôle, avec un dossier état extérieur neuf :

```powershell
python -B outils/plateau/publier_maison_001.py --repo <checkout> --qa <qa> --state <dossier-etat-externe> --cle <cle> --expected-head <HEAD-QA-40hex> --base-main <origin-main-40hex> --review <revue.md> --review-sha <sha256> --regression <dossier> --regression-cle <voisine> --regression-n <nb> --regression-proof-sha <sha256-recu> --fiche <docs/fiche.md> --resume <resume.md> --mode initial
```

La première exécution sans `--appliquer` réalise exclusivement le dry-run et consigne ses entrées/sorties. Si résultat exact et acceptable, rejouer **strictement la même commande** avec `--appliquer`. Aucun push, fetch, reset, merge, checkout ni suppression n’est réalisé. Le commit des cinq fichiers de validation est suivi d’un second commit des deux fichiers d’inventaire. Les registres, rapports et sources sont revérifiés par SHA ; l’inventaire regénéré hors checkout doit changer exactement une adresse, conserver le périmètre et les données géométriques, et augmenter le nombre validé de un. Les deux commits sont strictement linéaires, sans autres fichiers, et leur diff est vérifié (CRLF de CSV admis). `publication-proof.json` identifie les deux commits, les preuves et logs associés ; `push=false` et `fusion_autorisee=false` rappellent le périmètre.

Le journal et un verrou exclusif permettent une reprise sur la même branche. Si l’interruption survient après un commit mais avant le checkpoint, le parent et les blobs exacts sont réexaminés. Une application documentaire partielle ou toute modification inconnue arrête le processus **sans nettoyage automatique** : inspecter les fichiers et reprendre manuellement, sans écraser d’autres travaux. Le dossier état ne doit pas être partagé avec une autre publication. La branche ne doit pas être modifiée par d’autres processus durant l’application. Toute évolution du main local ou des données de preuve impose une nouvelle préparation explicite ; l’état local de `origin/main` ne prouve pas sa fraîcheur distante. Vérification finale du véritable Git distant, décision de push et suivi de publication restent séparés.

Tests synthétiques locaux, sans dépôt distant : `python -B -m unittest discover -s outils/tests -p test_publier_maison_001.py -v`. Le vrai finaliseur, les vrais reçus et le moteur ne sont pas simulés à des fins d’autorisation ; les fixtures ne testent que l’orchestration transactionnelle. Le premier usage réel reste à vérifier indépendamment, et doit conserver l’ancienne voie manuelle disponible.
