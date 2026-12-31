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

## Lecture batch V3 : opt-in explicite et borné

Le lecteur `snapshot_exclusions.py` reste la référence par défaut, inchangée, ainsi que `reservations.py` (CAS normal fast-forward). `snapshot_batch_cli.py` est une autre commande **lecture seule**, opt-in après validation du coordinateur, qui appelle exactement la même politique `load_inventory`, `snapshot` et `write_out`. Il ne réserve rien. `snapshot_batch.py` lit les commits/arbres/blobs exacts via un seul `git cat-file --batch` et un cache immuable en mémoire borné, sans télécharger implicitement d'objets. Les refs restent consultées à distance, non seulement des noms de branches.

Prérequis stricts : dépôt SHA1 non partial/non promisor, aucun alternate ni override des magasins d'objets, aucun `refs/replace` ou `GIT_REPLACE_REF_BASE` personnalisé, `core.quotePath` true ou par défaut. Ces restrictions évitent une divergence de visibilité Unicode ou de remplacement vis-à-vis du lecteur original et protègent les versions Git qui ignorent `GIT_NO_LAZY_FETCH`. Ne pas assouplir ces gardes. Les objets manquants/corrompus, inventaire/géométrie divergent, délai dépassé, refs modifiées sont un refus. Aucun fallback automatique. Sur Windows, `os.rename` refuse une destination existante ; Linux `renameat2(RENAME_NOREPLACE)` garantit le même contrat, même si un dossier vide se crée au dernier instant. Autre OS/primitive non prise en charge : refus fermé. La sortie complète est préparée à côté, troisième lecture heads avant publication atomique. Un snapshot reste ponctuel, **pas un verrou**.

Depuis ce dossier, dans un staging neuf :

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python snapshot_batch_cli.py --repo <repo-objets-exacts> --remote origin --inventory-csv <csv-valide-sha> --inventory-summary <summary> --out <nouveau-dossier>
```

Les quatre sorties et leurs SHA sont identiques au lecteur original à refs identiques. `blocked-keys.json` reste la liste pour réserver, `published-blocked-keys.json` celle pour release (voir ci-dessus). Si refus, ne pas recycler une ancienne sortie : recommencer une lecture fraîche après coordination, ou appeler explicitement la commande de référence dans une nouvelle capture. Si `git show` donne un CSV LF et résumé un SHA CRLF d'origine, reconstituer uniquement dans une copie locale et accepter **seulement** si les octets atteignent exactement le SHA du résumé courant ; aucune relaxation du contrôle. Avant une transaction de production, vérifier à nouveau le digest de **toutes** les heads, main et registry attendus, l'adresse non bloquée et propriétaire réellement attribué ; coordonner une brève fenêtre calme. `reservations.py reserve` garde son CAS normal et audit de branche; si refs avancent, refuser la proposition et refaire un snapshot. Le pilote a ajouté ce contrôle all-heads immédiatement avant le push normal, sans modifier l'outil CAS. Pas de réservation fictive, d'expiration automatique ni de force push.

### Preuves de parité et pilote (historiques, ne pas réutiliser)

- Source prototype V3 isolée `e2562bcac6d07f9151d40b5ab19c8692ecbe2abf`. Parité exacte du tuple entire inventaire/listes/report sur 193 refs figées, 877 objets vérifiés, magasin forensic cloud volontairement incomplet. SHA canonique `3a572ea24387fc49d21035703db4eaa11afc4d495bdff948d51b52b16a8bfa10`. 5 paires alternées (constructeur/garde/close inclus) médianes .250287s original / .191700s batch sur ce bare minimal; **pas une extrapolation Windows ni un gain complet de production mesuré**. Capture forensic Windows 26.5168s incluant compression et deux gardes, sans dérive.
- Windows live V2 main `9c00c0138715e2a093bdc31c0749ffe4b220dd2c`, registry `2ef361c391ff99b956a51365789ede6a73e8df02`, 3 lectures concordantes, refs `aa1564b9aab70bb57ab9df2f2d8c74b2a33e692784a772a2e65eeea1dffa0d20`. Wall 4.4033s, snapshot 2.75868s. V3 durci live main `8744270465ec03094a935eb7ddc48613ee94d531`, même registre, refs `8dafa91a88e351084b14f7276a08c200fb45d79d6aeceddd67f042e5adbde345`, wall 3.2237s / snapshot 2.4063s, 880 objets, 19 745 inventaire et 136 bloqués. Aucun test original full Windows à mêmes refs et même charge, donc aucun ratio de vitesse PC complet revendiqué.
- **Pilote réel E00069** (foyer non canonique d'allumeur de lanternes, propriétaire `architecture-interieurs` approuvé) : main exact `7fbe4ca7fffc3f734911494d210ed207a46dc4b6`, registre parent `8188aabbcbd31642d42e50854455175b98eeef6d`. Nouveau snapshot V3 en 2.2418s, 879 objets, 19 745 inventaire, 136 bloqués, E00069 libre, refs SHA `ffd1234299cf72477040edd096f8bec5655504aad3a76ffb560281a92236ee40`, report SHA `f94b8e094abce7c17018c8edbe1cc02870be18c3c557ecbb64f493e029459ae4`. Vérification all-heads avant écriture, CAS fast-forward en une tentative, reçu registry `1c5d302d02585ec981301635182c7b8c45f265ee`, statut reserved, pin null, unique entrée modifiée et toutes autres refs inchangées ; digest post `6fa1774d131a21dbf21ef610311ec57af3d29652ca246ad1588a45ef009aebc5`. Ce témoin concerne uniquement la réservation, jamais la validation d'un intérieur.
- Tests fictifs : 28 guard/lexer/arbre/refs/cache, 5 CLI (sorties exactes, drift, destination préexistante et race), 23 tests de référence snapshot/CAS inchangés, **56/56** sur source intégrée cloud Linux (5.683s). Les 7 tests forensic supplémentaires restent dans la branche prototype (hors outil normal). Exécuter `python -m unittest -q test_snapshot_exclusions test_reservations test_snapshot_batch test_snapshot_batch_cli` depuis ce dossier. Aucun fixture ne contacte ou modifie un vrai dépôt.

Pour passer de l'opt-in pilote à un usage par lane, le coordinateur valide ce patch distinct et la fenêtre de travail. Ne pas modifier le runtime jeu, son export, les règles GitHub, le registre ni le workflow de validation artistique par cette intégration. L'ancien lecteur demeure disponible.
