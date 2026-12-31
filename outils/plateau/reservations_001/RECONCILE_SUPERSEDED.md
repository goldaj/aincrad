# Reconciliation exceptionnelle apres publication d'un candidat historique corrige

Prototype **dry-only**. L'ancien outil reconcile_known_candidate.py refuse
a juste titre si le GLB du pin historique differe de celui publie main. Lui
passer le nouveau pin ne marche pas (registre contient ancien pin). Le
nouveau protocol ne modifie ni claim strict ni reconciliation reguliere.
Le script dry-only ne contient aucun code apply ni push. Le package fournit
un prototype apply distinct, decrit dans RECONCILE_SUPERSEDED_APPLY.md,
dont tout usage reel reste interdit avant approbation.

Preambule : publier d'abord le candidat corrige exact via les portes
habituelles (recette native complete independante et QA/finalizer/registre
de validation dans main). Ce dry-run n'est pas preuve artistique,
ni permission de merger, ni creation d'un nouvel owner actif. Il traite
uniquement une entree known_candidate/unassigned deja presente au registre.

Scope volontairement etroit :
- Quatre SHA Git distincts et exacts, registre, main, ancien candidat, nouveau
  candidat. Registre exact, nouvelle branche source nommee au tip exact.
- Chaine ascendante old -> new de 1 a 32 commits single-parent; tous les
  commits modifient seulement des chemin E/R/L exacts (GLB, recette
  Python, Blend, fiche); uniquement blobs Git mode 100644, modifications M (pas rename, ajout,
  suppression, merge, plan). Le plan source demeure byte-identique old/new.
  Preuve par commit et SHA des cinq artifacts old/new.
- Ancien et nouveau GLB SHA attends explicites et distincts, format GLB v2.
  Nouveau GLB et source/.blend byte-identiques aux blobs main. Plan
  publication canonique identique. Fiche source prefixe exact, suffixe
  autorise uniquement la ligne finale liee a la preuve QA (ou fiche
  inchangee). Aucun rewrite de fiche.
- Index adresse ordinary exactement projection canonique CHAMPS du plan et format
  epingle au code index main (analyse AST non executee); ensemble de 5 checks QA exactement attendu, chacun bool true (aucune clé ajoutée),
  SHA plan canonique et asset unique, SHA brut registre QA + preuve
  documentaire explicitement fournis. Le contenu de la preuve reste
  soumis a la revue normale ; aucun claim autonome ici.
- Inventaire existant CSV/resume, parite du socle statique, SHA refs avant
  et apres. Proposition change seulement entree cible (etat merged,
  owner coordinateur, pin main), historique precedent preserve, nouvel
  event contient ancien/nouveau pins et chain/artifacts/QA/refs.

Commande dry-only (exemple parametres) :

python -B reconcile_superseded_known_candidate.py --repo REPO --key CLE --registry SHA_REG --main SHA_MAIN_FINAL --old SHA_HISTORIQUE --new SHA_CORRIGE --source-ref refs/heads/BRANCHE_SOURCE --reason MOTIF --inventory-csv CSV --inventory-summary SUMMARY --old-glb-sha256 SHA_OLD --new-glb-sha256 SHA_NEW --plan-raw-sha256 SHA_PLAN_OLD --qa-registry-sha256 SHA_QA_REG --qa-proof-sha256 SHA_DOC_QA --out PROPOSITION.json

Sortie fichier hors repo, exclusive. Examen indépendant de cette
proposition puis decision coordinateur; ne lancer le prototype apply distinct
qu'apres approbation explicite et verification de ses preconditions.
Un futur apply separe doit reconstituer strictement JSON canonique
(type exact, bool/nonce/time), recheck live refs et inventory,
append-only CAS FF, pause producteurs et exact-ref protection, verifier
remote commit/descendance+event et ne jamais retry aveugle. Ne pas
passer cette proposition au vieux apply_reconciliation (schema distinct,
refus normal). Ne jamais fabriquer une branche ancienne pour contourner
le claim exact.

Tests synthétiques bare seulement, aucune ecriture du registre reel.
## Application distincte (prototype separe, non autorisee ici)

Apres double avis independant et recette native/push main deja termines :
prendre le lock coordonnateur, geler toutes les refs productrices et verifier
la protection exact-ref. Plan dry-only construit sous refs stables (ne pas
reutiliser preuve d'un autre HEAD). Le fichier proposition est revu et son
SHA brut approuve hors depot. Relever key, ancien/nouveau pins, source-ref,
registre et main, digest refs, 5 SHA attendus, inventaire et motif exact.
Le prototype apply distinct exige ces arguments et --confirm-coordinator-apply
bool exact; schema distinct et aucun fallback sur apply precedent.

1. Parse JSON strict (duplicate keys, finite float, bool exact, nonce string
   32 hex, utc_ns int >0), SHA du fichier exact, relire refs/digest.
2. Reconstruire frais via plan_reconcile_superseded avec preuves re-lues
   (pas de simulation de pin historique, pas de remplacement de qa).
   Comparaison JSON canonique stricte via validate_reconstructed_strict,
   temps/nonce approuves seulement. Check all entries & prior history
   inchanges hors append unique E28; aucun changement d'un autre champ.
3. Recheck refs avant creation locale commit, et avant push. WriteGit.make
   parent = registre exact, aucun commit main/branche source, puis
   WriteGit.publish fast-forward uniquement. Refus de ref advance, pas
   de force et pas de retry aveugle.
4. Relire le registre distant apres retour meme si push ambiguous; verifier
   tip = nouveau commit ou descendant avec evenement canonical identique,
   etat merged, owner coordinateur, pin main exact, prior historique
   conserve. Si un autre ref a avance entre dernier check et CAS,
   signaler drift a la coordonnation; Git ne permet pas l'atomicite generale
   des refs sans protection externe. Ne pas repeter le vieux plan.
5. Tests bare locaux success, tamper type, concurrent registry refusal,
   ambiguous accepted descendant, post drift, ref source drift, explicit
   approval. Revue independante de la version exacte avant usage reel.
   Le script dry-only ne contient PAS cette implementation ; elle reste dans
   le module apply distinct et non autorise ici.

Pour le cas E28, le nouveau GLB a recu sa recette native, mais cette
information et les hashes ne doivent jamais etre pre-remplis comme
autorisation generique. Une preuve finale dry doit etre ecrite apres
relecture live main et soumise a la revue, pas une mutation automatique.

Note EOL : l’inventaire suivi Git peut être LF alors que le résumé SHA
refère aux octets CRLF générés. Ne pas assouplir load_inventory : produire
une copie scratch CRLF uniquement si SHA exact du résumé est retrouvé,
provenance Git et transformation unique documentées ; sinon refuser.
