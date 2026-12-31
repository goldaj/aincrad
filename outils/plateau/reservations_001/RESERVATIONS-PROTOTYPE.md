# Réservations d'adresses : proposition multi-agents (non déployée)

**Aucun registre réel initialisé ici. Aucun push réel.** Source de référence : `reservations.py`, test local sur dépôt Git bare temporaire, Python standard. Utiliser un dépôt Git local existant avec les accès Git normaux (aucun secret dans les arguments/fichiers).

## Identité et contrat

Une adresse = clé canonique E00001 (5 chiffres), R1217 ou L0000 (4 chiffres), lower-case, provenant de l'inventaire exact. Le nom de l'agent n'est pas une authentification ; c'est un protocole coopératif pour agents autorisés au même repo. Ne jamais modifier main ni pousser avec force. `dot/interieurs001-reservations` contient un seul fichier JSON, commits append-only via push normal sur le parent exact. Aucune expiration automatique, aucune prise par un tiers, aucun effacement historique. Un bail est rendu explicitement par son titulaire, motifs obligatoires. Un candidat publié reste bloqué sauf arbitrage et vérification humaine/coordinator. Attacher le SHA exact du candidat; un merge est noté uniquement après vérification par le coordinateur du main et de la QA. L'outil ne vérifie pas lui-même les contrôles artistiques, le pin distant ni l'ascendance du merge: ces vérifications demeurent prérequis, pas des propriétés du registre.

## Concurrence et échecs

Chaque transaction lit `ls-remote`, fetch du commit exact de registre, relit la clé, crée un commit fils via index temporaire et pousse sans force. Si rejet concurrent, relit et réapplique. Si rejet sans avance concurrente, ne boucle pas (permission/réseau). Même clé ne peut pas être prise deux fois sous ce protocole; deux clés distinctes obtiennent deux transactions. Un crash avant push n’enregistre rien; après push, inspecter avant retry. Si le transport renvoie une erreur après réception côté serveur, un tip identique au commit propre ou un descendant avec nonce propre et ascendance vérifiée vaut succès, sans réappliquer. Git désactive gc et maintenance automatiques pendant ces petites transactions. Les `heartbeat` ne libèrent jamais automatiquement. Lors d'un transfert entre agents, demander au coordinateur, ne pas recycler une adresse silencieusement. La branche de registre ne doit ni être supprimée ni force-poussée.

## Bootstrap avant adoption

Instantané `bootstrap.json` : 110 refs distantes, 90 clés candidates distinctes, zéro collision de clés détectée. 32 clés nommées (le compte change avec grammaire R/L); 58 branches génériques candidates examinées via diff (54 plans reconnus, 4 via chemins GLB/docs/source, E00002 R1217 E00008 L0000). Ces clés indiquent **candidat publié/observé**, non titularité et non réservation courante. Vérifier main exact, inventaire, actualiser refs, faire confirmer aux producteurs leurs candidats actifs non publiés, puis créer une transaction bootstrap approuvée. `known_candidate` doit conserver propriétaire `unassigned` tant qu'il n'a pas été confirmé. Ne pas initialiser automatiquement; la CLI et chaque transaction refusent un registre absent, y compris si la branche disparaît entre la lecture CLI et la nouvelle lecture transactionnelle. Les instantanés ne sont pas un verrou et le scan par nom ne détecte pas les branches historiques génériques: les inclure dans les exclusions validées, à actualiser. Aucun nouveau candidat ne doit être publié sans réservation après activation.

### CLI proposée

- `python reservations.py --repo <clone> inspect`
- `python reservations.py --repo <clone> reserve e00133 --owner atelier-artisan --inventory inventory-keys.json --blocked-keys exclusions-verified.json`
- `... heartbeat e00133 --owner atelier-artisan`
- `... candidate e00133 --owner atelier-artisan --pin <40 hex> --reason 'pin distant vérifié'`
- `... merge e00133 --owner atelier-artisan --pin <main SHA> --reason 'main et QA vérifiés'` (coordinateur après vérification)
- `... release e00133 --owner atelier-artisan --inventory inventory-keys.json --blocked-keys exclusions-verified.json --reason 'abandonnée, aucun candidat publié'`

Deux listes JSON de clés exactes : inventaire exhaustif et exclusions figées par coordinateur (main déjà équipé, ancien candidat non importé dans le registre). Le scan complémentaire live de refs nommées est conservateur. Ne pas passer une liste vide par défaut. Ne pas considérer le bootstrap comme exhaustif des travaux non publiés. Le prototype n'autorise pas de transfert de propriété automatique ni de récupération de branche supprimée.

## Test reproductible

`python test_reservations.py`: 11/11 PASS, même clé en course à deux → un gagnant/un refus; clés distinctes → un gagnant/un retry conservé; non titulaire, release sans validation, candidat connu, branche nommée, inventaire. Ajout de deux cas d’erreur transport après push (même tip et descendant), exclusion au release et interdiction de modifier un candidat non assigné, absence du registre et refus de le recréer après suppression simulée. Dépôt bare isolé et deux clones fictifs. L'objectif est cohérence de réservation, pas autorisation ni qualité graphique.
