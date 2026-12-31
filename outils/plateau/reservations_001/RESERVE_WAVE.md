# Réserver une vague d'adresses ordinaires (coordinateur)

Le modèle de production peut avancer en lots, mais une réservation ne vaut ni candidat exporté, ni QA, ni publication. Main reste réservé aux intérieurs effectivement testés et revus. Cet outil étend le protocole de réservation normal du projet sans le remplacer : un seul commit fast-forward sur `dot/interieurs001-reservations`, aucun changement de main/jeu, aucun `force`, aucun retry automatique. Les producteurs doivent respecter l'attribution et publier leurs candidats sur branches séparées, avec les preuves de source/GLB/plan/fiche. Pas d'expiration automatique ni de suppression de réservation.

## Spécification explicite

Une à quatre partitions disjointes, chaque propriétaire unique, 10–30 clés ordinaires par partition (maximum 120). `first`/`last` sont des bornes numériques inclusives et `prefix` vaut `e`, `r` ou `l`. Les clés doivent appartenir au vrai inventaire, respecter cette partition, être globalement uniques, et ne jamais être iconiques. Exemple synthétique de syntaxe (les adresses ne sont **pas** proposées par ce document) :

```json
{"schema":"aincrad.reserve-wave-spec/1","reason":"production d'une vague révisée","batches":[{"owner":"producer-test","partition":{"prefix":"e","first":90001,"last":90010},"keys":["e90001","e90002","e90003","e90004","e90005","e90006","e90007","e90008","e90009","e90010"]}]}
```

La selection de dimensions/roles/approches est distincte du registre et ne constitue pas un plan ni une validation. Il faut donner à chaque producteur les profils exacts de son inventaire. Ne pas déduire une identité canonique des seuls indices de façade. Les sorties de création restent propres à chaque adresse; les tests natifs et l'art QA sont différés, et jamais supprimés.

## Dry (lecture seule)

Utiliser l'inventaire exact CSV/résumé courant, le rapport de snapshot existant, les SHA complets `main`, registre et digest de **toutes** les heads. Le script reconstruit son propre snapshot (lecteur batch opt-in existant), vérifie les octets suivis de l'inventaire à main, les empreintes des dix sources de géométrie, les fragments de toutes les branches (même génériques), les index et validations et l'union des exclusions. Un scan complémentaire borné refuse tout GLB/remap, recette, blueprint, source Blender ou fiche/audit correspondant déjà dans les arbres des branches, y compris si le fragment manque. Les garde-fous du lecteur s'appliquent, sans fallback automatique. Les objets exacts doivent être disponibles localement. Pas de téléchargement de grosses données implicite dans le dry.

```
python -B reserve_wave.py --mode dry --repo <repo-objets> --main <sha> --registry <sha> --expected-refs-sha256 <sha256> --expected-spec-sha256 <sha256> --inventory-csv <csv> --inventory-summary <json> --spec <spec.json> --out <nouveau-proposal.json>
```

La proposition est externe au dépôt, contient tous les événements (nonce/temps/owner), le registre entier proposé, les preuves et les pins. Vérifier que seules les clés attribuées passent à `reserved`, pin `null`, que tous les autres historiques sont identiques, et que les 10–30 clés par owner correspondent aux partitions validées. Toute dérive exige un nouveau dry et nouvel avis. Aucun droit de publication n'est donné.

## Apply après avis indépendant et fenêtre calme

Le coordinateur doit avoir explicitement vérifié la protection serveur interdisant force push, retour de ref et suppression du registre, et fait suspendre toutes les mutations de refs des producteurs pendant le CAS. Il ne faut pas utiliser cet outil comme garantie d'atomicité multi-refs Git : la transaction porte sur une seule ref, les autres refs sont recontrôlées avant/après, sous discipline coopérative.

Rejouer les mêmes paramètres et remplacer `--mode dry` par `--mode apply`; ajouter `--proposal <proposal.json> --expected-proposal-sha256 <sha256> --confirm-coordinator-apply` et un `--out` neuf. La proposition complète est reconstruite exactement avec les événements approuvés; une modification de type JSON ou d'une entrée sans rapport est refusée. Le commit local a pour seul parent le registre épinglé, contient uniquement le fichier de registre canonique vérifié, puis un push normal fast-forward unique. Toujours relire le tip distant: tous les nouveaux historiques exacts et aucune ref étrangère modifiée. Si résultat ambigu ou drift, conserver la proposition et vérifier manuellement, sans retry. Un tip descendant éventuellement observé est signalé, pas confondu avec la preuve d'exclusivité. Code 3 en cas de résultat registre vérifié mais dérive d'autres refs ou descendant observé. Un échec de reçu après push ne doit jamais provoquer de deuxième push.

Les tests synthétiques sur bare local couvrent 120 clés en un seul CAS, transport ambigu vérifié, refus d'une spec hors partition, enregistrement iconique, chevauchement/duplicate, altération type/historique, refs stale, objet orphelin sur branche générique, environnement Git hérité et dérive juste avant push. Aucun test ne touche le registre réel, main, le GPU ou les candidats.
