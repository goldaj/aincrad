# Brouillon de preuves techniques des intérieurs 001

`python -B outils/plateau/preuve_qa_interieur_001.py DOSSIER_QA e00001 [--json]`

Produit sur stdout un tableau Markdown, ou JSON, à partir de la file QA déjà agrégée. Recalcule les empreintes des journaux, captures, plan et rapport, vérifie la concordance des quatre phases, des reçus, des identifiants, des totaux et niveaux, refuse les chemins hors des preuves. Ne crée aucun fichier du jeu, ni registre de validation, ni commit. Ne relance pas le moteur, ne vérifie pas le moteur courant et ne valide pas visuellement. Le fichier `rapport.json` est le verdict technique historique, pas une preuve d'identité avec un nouveau paquet. La revue indépendante, la régression sur intégration, la comparaison des dépendances et la décision finale restent obligatoires ; l'empreinte du plan brut n'est pas celle du JSON canonique.

Qualification GOLD-R&D : objectif avant essai, reproduire exactement les valeurs et empreintes d'un rapport réel, détecter les modifications de journaux/captures/reçus, incohérences de provenance, phase manquante/dupliquée et chemins étrangers, sans produire de validation. 12 fixtures locales (dont clefs E/R/L et suffixe zéro), données synthétiques, aucun moteur. Témoin E00001 (révision e26ab35f) : 501 contrôles, 38 images, 157,74 m et les quatre empreintes de journaux exactes réobtenues à partir des octets conservés. Les images sont revérifiées par octets et SHA (dimensions enregistrées dans la file initiale), pas par analyse artistique.

Voir aussi [file immuable et publication par maison](INSTANTANE_QA_001.md), avec un rapport partiel explicite via --rapport.
