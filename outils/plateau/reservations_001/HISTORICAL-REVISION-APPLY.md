# APPLY historique révision — prototype séparé, coordinateur seul

Ce fichier **n'est pas une adoption ni une transaction réelle**. Il dépend
du dry contract V3 (`review_historical_revision.py`) et du writer de
réservation déjà testé (`reservations.py`). L'ancien reconcile strict
known_candidate→merged et son APPLY restent intacts.

## Contrat et étapes

1. Revue indépendante de la proposition dry historique V3 et de son SHA-256
   entier. Le candidat doit être nouveau pin exact et descendant linéaire,
   avec QA nouvelle exacte sur main, et fichiers source/GLB/plan/fiche vérifiés.
2. Coordinateur gèle tous les pushes Aincrad/réservations. Confirmer règle
   exacte de protection registre (pas de suppression/non-FF, FF normal autorisé).
3. Repasser la proposition, SHA intégral, identité key/old/new/ref/main/registry,
   digest tous refs explicites. Deux confirmations distinctes obligatoires:
   coordinateur approuve et gel/protection attestés. **Sans ces deux options
   aucune opération Git n'est effectuée.** Rôle coordinateur coopératif,
   pas une authentification indépendante sur GitHub.
4. Regénérer proposition dry entière à partir des objets/ref actuels, comparer
   récursivement en conservant uniquement nonce/utc_ns approuvés. Le nonce ne
   doit pas exister dans un événement antérieur. Vérifier baseline brut SHA,
   intégrité historiquement connue, une seule entrée modifiée: owner
   `unassigned`, status `known_candidate`, pin ancien→nouveau, historique
   antérieur exact + un event coordinator. Jamais libérer/réserver/merger ici.
5. Avant création et avant push, recontrôle de tous heads. Créer commit enfant
   du registre antérieur exact, tree contenant seulement reservations.json,
   contenu JSON égal à proposition. **Push FF normal; aucun force ou retry.**
   Git ne fournit pas de CAS atomique de tous refs via ce push mono-ref;
   la protection et le gel coopératif sont essentiels, les dérives sont
   observées avant et après. Ne pas relâcher le gel avant reçu.
6. Relecture registre distant: commit exact ou descendant prouvé, entrée
   cible exactement égale à proposition (pas seulement nonce présent).
   Si exact commit, registre entier exactement égal. Transport ambigu
   récupérable uniquement via ce reçu; si reçu incertain, ne jamais
   réessayer la proposition obsolète. Dérive autre ref après push signalée,
   pas d'annulation automatique d'une écriture réelle. Si reçu confirmé mais
   relecture de tous refs indisponible, résultat explicite `post_ref_check`
   indisponible et audit séparé obligatoire.
7. Si la révision historique a bien rempli son rôle, le registre reste
   `known_candidate/unassigned` au nouveau pin. Une nouvelle proposition
   du reconcile strict historique original peut ensuite envisager
   `merged` avec sa propre revue, son propre SHA et fresh snapshot.

Exemple volontairement placeholders (ne pas lancer tant que revue root
et gel n'ont pas eu lieu):

```sh
python apply_historical_revision.py --repo <copie-locale> \
 --proposal <proposition-exacte.json> --expected-proposal-sha256 <SHA> \
 --key e00028 --expected-registry <SHA> --expected-main <SHA> \
 --expected-old <SHA> --expected-new <SHA> \
 --candidate-ref refs/heads/dot/interieurs001-... \
 --expected-refs-sha256 <SHA> --coordinator coordinateur \
 --confirm-coordinator-apply --confirm-frozen-and-protected
```

Tests sur fixtures locales sans aucun réseau: 26 tests nouvelle APPLY
(22 Git bare réel et 4 validations synthétiques), plus 42 dry V3;
68/68 verts. Cas succès, owner/status/pin/historique altéré, SHA et nonce,
proposition modifiée ou double clé, ref périmée, concurrent registry, dérive
avant CAS, parent/contenu transaction invalides, annulation avant accès,
ambiguïté transport même commit/descendant/exception, descendant cible
altérée refusée, post-ref drift, reçu distant impossible et relecture
post-ref impossible. Aucun candidat réel E28 ni registre réel touché.
