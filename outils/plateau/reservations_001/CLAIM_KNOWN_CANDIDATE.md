# Reprise coordonnée d'un candidat historique non fusionné

Outil indépendant `claim_known_candidate.py`. Ne pas utiliser pour réserver une
adresse neuve, remplacer un ancien pin, concilier un candidat déjà publié, ou
valider un intérieur. Réservé au coordinateur, et sous la protection stricte des
références, avec tous producteurs suspendant temporairement leurs pushes.
Cette discipline n'est pas une authentification par rôle distincte : le mécanisme
Git existant utilise les mêmes accès, aucune modification des droits.

Le contrat vérifie la portée de l'inventaire exact (CSV + résumé vérifiés par
`load_inventory`), la parité des blobs statiques avec main, le registre à
l'état `known_candidate/unassigned`, le pin historique exact et le sommet de
la branche source nommée explicitement (même générique). Une branche avancée ou
absente est refusée, sans substitution par ancêtre. Le fragment et le GLB
historiques sont lus depuis cet objet Git, avec SHA-256, identité d'adresse,
en-tête GLB v2. Le GLB n'est pas recetté par cet outil. Main ne doit contenir
ni fragment, ni index d'adresse, ni validation, ni GLB/remap orphelin
correspondant. Aucune ré-attribution d'un candidat actif ou fusionné.
L'événement ajouté conserve l'ancien historique, et le pin ne change pas.
Toutes les autres entrées demeurent exactes.

Plan (lecture seule, sauf fichier de proposition inédit à écrire hors dépôt) :
```
python -B claim_known_candidate.py plan --repo REPO --inventory-csv CSV --inventory-summary SUMMARY --key CLE --expected-registry SHA_REGISTRE --expected-main SHA_MAIN --expected-candidate SHA_HISTORIQUE --source-ref refs/heads/BRANCHE_SOURCE --owner PRODUCTEUR --reason "motif explicite" --proposal PROPOSITION.json
```
La sortie est refusée dans le dépôt, ses répertoires Git ou une autre
copie de travail détectée, y compris via résolution des liens. Le JSON refuse
les clés dupliquées et valeurs non finies (même les exposants débordants).
Examiner le fichier brut, ses facts, le nom de producteur, le digest des refs
et son SHA-256. **Ne pas appliquer sur un registre réel sans validation du
coordinateur.** Appliquer distinctement, avec le même inventaire et les mêmes
arguments épinglés, sans `--reason`, et ajouter :
```
--expected-proposal-sha256 SHA_FICHIER --expected-refs-sha256 SHA_HEADS --confirm-coordinator-apply
```
La commande commence par `apply` plutôt que `plan`. Le moteur reconstruit
l'intégralité de la proposition avec égalité JSON canonique stricte (types
préservés : 1, 1.0, true distincts), vérifie les refs en plusieurs points, crée
un seul commit parent exact registre, et pousse en fast-forward uniquement.
Le post-contrôle relit le tip, vérifie commit/descendance et événement/owner/pin.
Pas de force, pas de suppressions, pas de retry aveugle après transport
ambigu ou concurrence, pas de modification de main ou de branche candidat.
Une modification simultanée d'une autre ref entre la dernière vérification
et le push est impossible à exclure atomiquement par ce seul Git multi-ref ;
la suspension coordonnée des producteurs est obligatoire. Tout drift après
le push est signalé, le résultat ne signifie jamais que la QA ou l'art ont
été validés. Refaire une nouvelle proposition après tout constat de drift.

Tests `python -B -m unittest -v test_claim_known_candidate`. Fixtures
synthétiques et dépôts bare locaux uniquement.
