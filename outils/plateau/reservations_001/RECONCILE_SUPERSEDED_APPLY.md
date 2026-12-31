# Apply prototype separe : test bare exclusivement, pas d'usage reel

Le code apply_reconciliation_superseded.py est un prototype distinct
de la dry-only B66C0B5E, en attente de revue. Ne pas executer sur le
vrai registre avant validation du coordinateur et deux avis independants.
Aucune integration ni publication incluse.

Commande future (apres dry approuve et gel de toutes les refs) :
python -B apply_reconciliation_superseded.py --repo REPO --key CLE --registry SHA_REG --main SHA_MAIN_FINAL --old SHA_HISTORIQUE --new SHA_CORRIGE --source-ref refs/heads/BRANCHE_SOURCE --inventory-csv CSV --inventory-summary SUMMARY --old-glb-sha256 SHA_OLD --new-glb-sha256 SHA_NEW --plan-raw-sha256 SHA_PLAN_OLD --qa-registry-sha256 SHA_QA_REG --qa-proof-sha256 SHA_DOC_QA --proposal PROPOSITION.json --expected-proposal-sha256 SHA_PROPOSITION --expected-refs-sha256 SHA_HEADS --confirm-coordinator-apply --out RECU_INEDIT.json

La raison provient uniquement de la proposition approuvee. Aucun argument
ne remplace l'ancien pin. Reconstitution canonique stricte de tout le
registre, nonce/time, schema dry, checks/chain/QA, hashes, refs. Avant push,
le commit local doit avoir pour parent unique le pin registre attendu,
un arbre contenant juste reservations.json blob regular 100644, contenu
canonique exactement la proposition. Push normal FF (jamais force).
Post-read : exact commit ou descendant; entree cible et son historique
identiques a la proposition, autres entrees exactes si tip=commit.
Si descendant, le bool descendant_observed rend explicite que le
registre a evolue apres le commit; ne pas pretendre que le tip actuel
a seulement un changement. Aucun retry apres une issue ambiguë.
Divergence d'une autre ref externe apres CAS confirme : status
verified_registry_but_other_refs_changed et code3, pas de rollback ou
retry. Code2 refusal ou outcome uncertain (verifier manuellement avant
toute autre action); code0 uniquement resultat registre confirme et
ref-only invariant. Aucun status n'autorise une publication additionnelle
ni remplace validation native.

Recu sortie hors repo/Git, parent existe, fichier exclusif neuf. Si
ecriture echoue apres verification registre, resultat imprime + erreur
explicite, ne pas refaire l'action. Le mode protect exact-ref (no-force, no-delete, aucun rewind de ref) et
pause de tous les producteurs restent des preconditions externes. Le
push FF ne serait pas une CAS stricte si un rewind de registre etait
permis. Git seul ne garantit pas transaction atomique inter-refs.

Tests: python -B -m unittest -v test_apply_reconciliation_superseded
Toutes fixtures exclusivement depots bare locaux et donnees synthetiques.

Inventaire : les octets Git LF peuvent etre differents du CSV CRLF
worktree atteste par le resume. Utiliser exactement les octets dont le
SHA correspond au resume ; si reconstruction EOL necessaire, prouver
la transformation LF->CRLF et egalite SHA, sans modifier load_inventory.
Sinon refuser.
