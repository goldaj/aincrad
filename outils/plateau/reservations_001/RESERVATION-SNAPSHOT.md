# Snapshot des adresses et rapprochement registre — proposition hors production

Outils lecture seule, sans création de branche registre, sans écriture sur main ni accès aux paramètres GitHub. Les producer lanes doivent toutes respecter le registre CAS existant.

## Snapshot et listes d'exclusions

Utiliser le CSV et son résumé issus de l'inventaire exact de la Cité du Départ, générés par l'outil existant inventaire_001.py. Le scope stable est 19 745 origines anonymes, 8 exclusions iconiques et aucun lieu hors-Cité. Les 46 autres candidats du plateau 001 devront avoir leur propre schéma; cet outil ne les invente pas. SHA CSV, digest d'origines, cardinalité, exclusions, et 10 blobs géométrie comparés entre source inventory et main courant. Les statuts CSV historiques ne sont pas utilisés pour disponibilité.

Commande (répertoire local existant, unique sortie):
    python snapshot_exclusions.py --repo <repo> --inventory-csv <candidates_001.csv> --inventory-summary <summary_001.json> --out <nouveau-dossier>

Deux lectures de toutes les refs heads encadrent la lecture des arbres Git **de chaque branche**, pas seulement les noms dot/interieurs001. Objets exacts requis localement; refus si commit manquant (ne pas télécharger automatiquement un gros dépôt). Les fragments main et clés d'adresse/monolithe, fragments des branches et noms dot explicites, entrées du registre non released forment une union d'exclusions. Un candidat inconnu trouvé dans une branche est bloqué (et signalé), même si le registre ne le contient pas. Un ancien candidat merged ou released ne redevient jamais libre si présent dans main ou une branche. L'outil rapporte pins candidat historiques plus visibles et scope inattendu; aucun statut QA n'est inventé.

Sorties:
* inventory-keys.json : clé stable lowercase, 19745.
* blocked-keys.json : union exhaustive pour reserve (inclut le registre); **ne pas utiliser cette liste pour release**, car la clé réservée à soi-même serait bloquée.
* published-blocked-keys.json : seulement main/branches publiées/noms candidats. Pour release d'une adresse réservée non publiée, fournir cette liste au registre; le registre CAS vérifie lui-même propriétaire/status.
* snapshot.json : SHA des listes, exact main/registry/refs au moment du scan, provenance CSV et arbres, clés hors scope et candidats non enregistrés.
Un changement pendant le scan est rejeté; générer un nouveau snapshot, ne pas recycler arbitrairement un ancien. Un snapshot reste un état ponctuel (pas un verrou); reserve/candidate/merge du registre emploient CAS et agents respectent le même protocole. Sélection de branches non conformes après scan ne peut pas être détectée de manière atomique par ce seul outil. Aucun blocage libéré automatiquement.

Témoins vivants Windows read-only à 11f1a805... plusieurs scans: 19745 inventory, 118 blocked, 22 main, registre97, scan 161 arbres/162 refs, 94 fragments candidats hors main, 0 clés branche non enregistrées ni hors scope, SHA stable des listes malgré transactions concurrentes. Pas de preuve de fraîcheur après ce scan.

## Rapprochement d'un known_candidate non assigné vers merged (dry-only)

Ne jamais convertir en released. Ne pas modifier par --owner unassigned. Un seul outil dédié propose un nouveau registre pour revue du coordinateur, ne pousse rien. Il exige exact main/registry/candidate historique et preuve de concordance: identité format/id, plan canonique candidat == main, SHA GLB candidat == main, QA registry valide tous les 5 checks, plan SHA et toutes assets SHA, fichier preuve au main exact. Si normalisation a changé plan/asset (même après QA), refus conservateur; revenir vers coordinateur avec preuve et mapping explicites. Le script ne prétend pas vérifier le contenu artistique des screenshots lui-même. Ref avance pendant vérification -> refus.

    python reconcile_known_candidate.py --repo <repo> --key eNNNNN --expected-registry <sha> --expected-main <sha> --expected-candidate <sha historique> --coordinator <identité coordonnée> --reason "<arbitrage précis>" --out <nouveau-fichier.json>

Le JSON propose la transition uniquement, statut merged, ancien owner unassigned conservé dans event, nouveau owner = coordinateur (pas attribution fictive de contribution), ancien candidate pin et registre parent, main exact, hashes plan/asset/QA, preuve, nonce, raison. L'ancien historique reste intact. Adoption réelle nécessiterait un outil de transaction dédié, revérifier tous pins et manifeste sous CAS fast-forward parent exact, **jamais** pousser automatiquement une proposition ancienne ou remplacer l'état d'un autre agent. Ne pas employer --apply: cette commande n'en a pas.

Tests: 9 snapshot (union, release exposé, branche générique, scope, inventaire, source geometry, commit absent, refs stale, dossiers no-overwrite), 8 reconcile (transition dry-only, owner, plan/asset, QA bool/hash, preuve path, stale). Tests fictifs, aucune donnée d'agent ni branche réelle dans fixtures.
