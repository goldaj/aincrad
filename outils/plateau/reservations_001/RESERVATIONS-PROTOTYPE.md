# Réservations d'adresses : proposition multi-agents (non déployée)

**Aucun registre réel initialisé ici. Aucun push réel.** Source de référence : `reservations.py`, test local sur dépôt Git bare temporaire, Python standard. Utiliser un dépôt Git local existant avec les accès Git normaux (aucun secret dans les arguments/fichiers).

## Identité et contrat

Une adresse = clé canonique E00001 (5 chiffres), R1217 ou L0000 (4 chiffres), lower-case, provenant de l'inventaire exact. Le nom de l'agent n'est pas une authentification ; c'est un protocole coopératif pour agents autorisés au même repo. Ne jamais modifier main ni pousser avec force. `dot/interieurs001-reservations` contient un seul fichier JSON, commits append-only via push normal sur le parent exact. Aucune expiration automatique, aucune prise par un tiers, aucun effacement historique. Un bail est rendu explicitement par son titulaire, motifs obligatoires. Un candidat publié reste bloqué sauf arbitrage et vérification humaine/coordinator. Attacher le SHA exact du candidat; un merge est noté uniquement après vérification par le coordinateur du main et de la QA. L'outil ne vérifie pas lui-même les contrôles artistiques, le pin distant ni l'ascendance du merge: ces vérifications demeurent prérequis, pas des propriétés du registre.

## Concurrence et échecs

Chaque transaction lit `ls-remote`, fetch du commit exact de registre, relit la clé, crée un commit fils via index temporaire et pousse sans force. Si rejet concurrent, relit et réapplique. Si rejet sans avance concurrente, ne boucle pas (permission/réseau). Même clé ne peut pas être prise deux fois sous ce protocole; deux clés distinctes obtiennent deux transactions. Un crash avant push n’enregistre rien; après push, inspecter avant retry. Si le transport renvoie une erreur après réception côté serveur, un tip identique au commit propre ou un descendant avec nonce propre et ascendance vérifiée vaut succès, sans réappliquer. Git désactive gc et maintenance automatiques pendant ces petites transactions. Les `heartbeat` ne libèrent jamais automatiquement. Lors d'un transfert entre agents, demander au coordinateur, ne pas recycler une adresse silencieusement. La branche de registre ne doit ni être supprimée ni force-poussée.

## Bootstrap avant adoption

Ne pas intégrer d'observations de branches réelles aux tests. Le bootstrap sec est un artefact séparé, à revoir avec coordinateur. Actualiser le main exact, inventaire et refs, confirmer les travaux actifs non publiés; `known_candidate` doit conserver propriétaire `unassigned` tant qu'il n'a pas été confirmé. Ne pas initialiser automatiquement; CLI et transaction refusent registre absent. Un push normal ne peut pas empêcher atomiquement recréation si une branche est supprimée entre dernière lecture et push; convention stricte de non suppression/non force, vérifier protection serveur appropriée avant activation. Un instantané d'exclusions n'est pas un verrou; scan complémentaire des refs nommées ne détecte pas branches historiques génériques. Toute lane doit adopter le même protocole.

### CLI proposée

- `python reservations.py --repo <clone> inspect`
- `python reservations.py --repo <clone> reserve e00133 --owner atelier-artisan --inventory inventory-keys.json --blocked-keys exclusions-verified.json`
- `... heartbeat e00133 --owner atelier-artisan`
- `... candidate e00133 --owner atelier-artisan --pin <40 hex> --reason 'pin distant vérifié'`
- `... merge e00133 --owner atelier-artisan --pin <main SHA> --reason 'main et QA vérifiés'` (coordinateur après vérification)
- `... release e00133 --owner atelier-artisan --inventory inventory-keys.json --blocked-keys exclusions-verified.json --reason 'abandonnée, aucun candidat publié'`

Deux listes JSON de clés exactes : inventaire exhaustif et exclusions figées par coordinateur (main déjà équipé, ancien candidat non importé dans le registre). Le scan complémentaire live de refs nommées est conservateur. Ne pas passer une liste vide par défaut. Ne pas considérer le bootstrap comme exhaustif des travaux non publiés. Le prototype n'autorise pas de transfert de propriété automatique ni de récupération de branche supprimée.


### Bootstrap explicite (pas une transaction ordinaire)

1. Refaire le relevé main/refs/inventaire, confirmations des agents et exclusions; produire `review.json` avec schema et entries valides, SHA du fichier et digest de **toutes** les refs heads relevées au même instant. `python reservations.py --repo <clone> refs-snapshot` affiche digest et main; si une ref change, refaire l'audit plutôt que remplacer seulement le hash.
2. `python reservations.py --repo <clone> bootstrap --review-file review.json --expected-sha256 <SHA256 du fichier> --expected-main <main exact> --expected-refs-sha256 <digest exact>` ne pousse rien.
3. Après revue coordinateur, et seulement une fois protection du périmètre exact confirmée, ajouter `--apply --confirm-exact-ref-protection`. Le push normal crée une seule racine. Ref présente, snapshot changé, candidate pin absent ou fichier altéré => refus. `--confirm-exact-ref-protection` est une attestation explicite de l'opérateur, pas un contrôle automatique de GitHub.

Protection souhaitée : cible **exacte** `refs/heads/dot/interieurs001-reservations`, règles `deletion` et `non_fast_forward` actives, aucune règle bloquant la création/les pushes fast-forward normaux (pas de required PR/reviews pour ce registre, pas de restriction autres refs). Aucune dérogation autorisant force/delete pour les agents. Aucune protection de main ni autre branche modifiée. Si la protection serveur n'est pas établie, rester en mode sec. Sur un dépôt de test distinct, prouver (i) création unique; (ii) deux commits descendants normaux acceptés; (iii) tentative de suppression et non-FF refusées par serveur; (iv) autre branche unaffected. Ne pas tester suppression/force sur le vrai registre. Ne pas exécuter modification de réglage dans cet outil.

## Test reproductible

`python test_reservations.py`: 14/14 PASS, même clé en course à deux → un gagnant/un refus; clés distinctes → un gagnant/un retry conservé; non titulaire, release sans validation, candidat connu, branche nommée, inventaire. Ajout de deux cas d’erreur transport après push (même tip et descendant), exclusion au release et interdiction de modifier un candidat non assigné, absence du registre et refus de le recréer après suppression simulée, bootstrap explicite dry/apply en bare et refus si fichier ou refs changent. Un hook synthétique pre-receive ciblant seulement la ref reproduit les cas FF accepté, force/delete refusés, autre branche non affectée; ce n’est pas une preuve de configuration GitHub. Dépôt bare isolé et deux clones fictifs. L'objectif est cohérence de réservation, pas autorisation ni qualité graphique.
