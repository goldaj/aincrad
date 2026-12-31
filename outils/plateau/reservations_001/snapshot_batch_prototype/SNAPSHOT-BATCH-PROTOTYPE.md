# Snapshot exclusions batch — prototype lecture seule, non adopté

Objectif: raccourcir la fenêtre pendant laquelle un push concurrent invalide
la photographie d'exclusions. Pas de changement de politique d'exclusion,
registre, protection, réservation ou runtime. Le module original
`snapshot_exclusions.py` est **inchangé**. Le prototype fournit un adaptateur
`BatchTreeGit` à passer à sa fonction `snapshot` pour une expérience explicite.
Pas d'exécution ou adoption automatique; root review nécessaire.

## Diagnostic mesuré

- Fixture 206 heads, 194 commits distincts, 193 tree scans, refs en direct
  avant/après, 5 cycles chacun sur cloud. V2 défensive: original médiane
  0.224821s, batch 0.064181s (3.50×). Original 219 subprocess
  (193 ls-tree, 20 rev-parse, 3 show, 2 ls-remote, 1 batch-check),
  prototype 4 (2 ls-remote, 1 batch-check, 1 cat-file batch persistant).
  256 objets lus/51640 octets, 999 hits cache exact. Digests résultats identiques.
- PC réel, **seulement 12 pins de lecture fragments**, sélection déterministe
  SHA256 sur 184 pins uniques tous présents localement. Original 4 threads
  12 ls-tree 0.777617s, batch 60 objets exacts 0.0778895s (9.98×),
  zéro cache hit sur ce panel distinct. Même résultat SHA256
  6a38df44dff0c7387dd424d0f72ebe61dc7f4534e01cec6eebd88378f9e6f058,
  refs before/after fe03a4b89be4c5151c553abe259f20c3ea475140056ee72f8a303b45c9cd5f78
  exactes. Head checks .687s + .560s. Mesure **pas du full snapshot** avec cache
  initial; defensive caps+timeout ajoutés depuis, pas de nouveau benchmark PC.
- Full original+batch sur objets historiques PC, BelowNormal, arrêt propre
  PID dédié au timeout 120s. Après ~70s, quatre enfants git ls-tree actifs,
  Python <1s CPU et ~25MiB RSS. Contention de processus/I/O plausible et
  réellement observée; aucun résultat complet ni extrapolation de vitesse.
- Full batch seul PC BelowNormal, limite 30s: ~5s end-to-end puis **ref drift
  détecté et refus** exact par contrôle original avant résultat. Aucun digest
  output/parité full, pas d'autorisation de réserver. Aucune relance lourde.
- V1 fixture .201623s/.065036s (3.10×) est aussi conservée. Version de code
  V2 ajoute bornes cache, poison pipe et deadline; les mesures PC concernent
  la première version, mais sécurité/semantics ciblées re-testées.

## Contrat et limites

Cat-file --batch en un processus, lecture SHA1 exacte type/longueur/hash
recalculé (SHA Git objet, pas seulement digest du commit demandé). Pas de
promisor lazy fetch demandé, pas de replace objects, no optional locks.
**Aucune écriture** dans repo Git, aucun fetch/checkout. Cache seulement en
mémoire de ce lecteur, bytes/tuples immuables par OID; 64MiB raw, 30k objects,
200k parsed entries, pas de cache disque. Si borne atteinte, lecture
sans cache, aucune clé perdue. N'utiliser qu'un contexte de lecture par
snapshot; nouveau lecteur pour nouvelle tentative. Parse trees direct,
visite aussi sous-arbres imbriqués (ne compte que clés directes selon regex
originelle; symlink/submodule nommé comme clé reste bloquant).
Objet absent/corrompu/tronqué/type inadéquat, chemin non-tree ambigu,
deadline batch 30s ou commande Git timeout30s: échec entier. Un reader
dont réponse batch est invalide est empoisonné/fermé; pas de resynchronisation.

Utilise fonction originale `snapshot`, donc inventaire/digest baseline,
20 comparaisons statiques, toutes refs (pas seulement dot), dédup pins,
registry/main/branch exclusions et final re-read all heads intacts.
L'original a une politique fail-closed si refs changent. La réduire en
durée ne rend pas les refs atomiques entre elles et ne remplace ni gel
coopératif ni CAS sur registre. Aucun skip/ignore proposé.
SHA1 repo uniquement (format projet actuel/existing pin), pas de promesse
SHA256 repo. Process deadline 30s précisément sur lecteur batch; les
deux checks remote ont chacun timeout 30s. En environnement lent, échec
est préférable à un résultat partiel; aucune réutilisation de keys.

## Reproduction (fixture uniquement)

```sh
cd outils/plateau/reservations_001/snapshot_batch_prototype
PYTHONPATH=.. python -m unittest -q test_snapshot_batch
```

20 tests fixtures Git locales: égalité du snapshot entier, autres refs
et doublons, symlink bloquant, tree nested absent, objet corrupt et type
incorrect, cache immutable/capacité, replace refs ignorés, static change,
registry absent, missing object/registry drift/all-ref drift, deadline.
Le test symlink peut être explicitement skipped sur hôte qui ne permet
pas création de lien; Linux 20/20. Benchmarks cloud et panel PC sont
preuves séparées. Ne pas exécuter snapshot avec output de réservation
avant revue root. Prototype n'est pas branch production.

PowerShell equivalent from prototype folder: `$env:PYTHONPATH=".."; python -m unittest -q test_snapshot_batch`.
