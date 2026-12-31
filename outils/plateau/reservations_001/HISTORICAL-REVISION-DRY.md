# Rattrapage d'un candidat historique corrigé (expérience, dry-only)

Un candidat connu `known_candidate` / `unassigned` demeure bloqué même
si son pin d'origine a été remplacé par un descendant après refus artistique.
L'outil de réconciliation actuel continue de refuser un changement d'asset.
Ne pas usurper un owner, relâcher, réserver à nouveau ni contourner ce refus.

Ce prototype **ne modifie aucun registre ni ref**: il produit seulement une
proposition JSON, schéma distinct `aincrad.coordinator-historical-revision-dry/1`.
L'APPLY existant la refuse explicitement; il n'existe aucun APPLY de ce schéma.
La proposition préserve owner `unassigned`, status `known_candidate`, historique
d'origine intact, append un événement qui indique le coordinateur (pas owner),
ancien et nouveau pin, refs, commits linéaires, hashes avant/après et QA exacte.
Le seul pin proposé avance au candidat corrigé. Aucune entrée libre.

Conditions:
- main, registre, ref du candidat et digest de **tous** les heads fournis
  explicitement et revérifiés avant/après; objets exacts déjà présents;
- ancien pin exact du registre et nouveau tip strict descendant linéaire,
  sans merges ni changements transitoires non contrôlés;
- déclaration exhaustive des chemins effectivement modifiés, seulement fiche
  `docs/atelier/interieurs-001-<key>.md` ou `docs/atelier/001/<key>.md`
  (convention E28 historique), plan, GLB, recette
  `outils/plateau/interieur_<key>.py`, Blend
  `sources/plateau/<KEY>.blend`; pas de changement de mode, lien, rename,
  ajout/suppression, autre adresse, helper commun; chaque modification doit
  avoir différence de contenu nette. Une seule fiche régulière doit exister
  à chacun des trois pins ancien/nouveau/main, même convention aux trois;
  ambiguïté, disparition ou déplacement refusés;
- ancien/nouveau identifiant carte exact, plan ou asset effectivement changé;
- **main doit déjà contenir le candidat révisé et validation officielle exacte**:
  mêmes plan et GLB, hash normalisé du plan, 5 contrôles vrais, tous assets
  attestés, preuve sous docs non vide. Les cinq fichiers du candidat (GLB, plan, fiche, recette, Blend) doivent
  exister comme blobs 100644 et correspondre à main octet pour octet,
  même s’ils n’ont pas changé dans la révision. Hash old/new/main tracés.
  Tous assets attestés par QA doivent aussi exister au pin révisé et avoir
  même hash, pas seulement sur main. Si la publication ajoute une section de validation, le défaut strict refuse.
  Le mode opt-in décrit ci-dessous permet uniquement cette section exacte.
- raison non vide, coordinateur coopératif. Aucun contrôle d'accès séparé;
  gel de pushes si futur APPLY un jour examiné.

Exemple (valeurs volontairement placeholders):
```sh
python review_historical_revision.py --repo /copie/locale --key e00028 \
 --registry <SHA-registre> --main <SHA-main> --old <SHA-ancien> \
 --new <SHA-nouveau> --candidate-ref refs/heads/dot/interieurs001-... \
 --refs-sha256 <digest-heads> --reason "Revue exacte nouvelle QA native" \
 --path jeu/art/interieurs_001/e00028.glb \
 --path sources/plateau/E00028.blend \
 --out proposition-e28.json
```
Inclure seulement tous les chemins modifiés exacts constatés. Aucun
`git push` dans cet outil. Le fichier ne peut pas écraser une proposition.

## Exceptions explicitement autorisées et bornées

- `--finalizer-append-sha256 <SHA>` : normalise uniquement CRLF en LF,
  interdit CR isolé, exige préfixe candidat exact (aucun trim), suffixe unique
  `### Validation finale` + lien exact `Recette complète et revue indépendante`
  vers preuve QA et ancre, une seule ligne de synthèse sans autre markup,
  digest SHA-256 explicite de l'append LF. Les hashes bruts fiche avant/après,
  suffixe et preuve sont enregistrés. La tolérance ne s'applique qu'à cette fiche.
  Témoin E827 : candidat d479d7ed058bb71293c1109baa0165fd6e8839db,
  main observé 95e015bffdd284247139ee7dac78193bb5929341. Fiche brute ancienne
  SHA ec806c9ba89727463d5ad2397deef7a9ee149a15fe994e6418b92c4d71dbb6da,
  fiche main 12f1334ddb8c355aa5941c06697734ae10edffd1de5fa6e76b5a6c050e7f8f61,
  suffixe f8f7b837b883d07f88473b352b6fae6f09d6f0591a5d073dd9266c8f6f68c2e6.
  Contrôle de cette fonction seul réussi (aucun registre concerné).
- `--canonical-main-plan` : seulement si le plan révisé est réellement
  changé et ses octets main diffèrent; contenu JSON strict identique
  (interdiction clés dupliquées et non-finis), SHA canonique du QA exact.
  Trace hashes bruts et SHA canonique. Ne jamais utiliser pour une GLB,
  recette, source Blend ou changement sémantique.

Tests: 40 fixtures simulées et 2 tests Git bare local (convention E28 réelle), dont refus du schéma
par l'APPLY historique existant. Les tests ne portent sur aucun vrai candidat
et ne constituent pas une validation E28.
