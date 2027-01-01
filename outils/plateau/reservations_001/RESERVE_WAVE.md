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

## Distinguer le temps des objets et celui des échanges Git

Le traitement historique reste le défaut. Pour le diagnostic W87, le client distant a rapporté 30,779 s écoulées sur trois appels réseau avant la fin des lectures d’objets. Les sources de référence sont les blobs de `97f8ddecf` (empreintes SHA-256 de `reserve_wave.py`, `snapshot_exclusions.py` et `snapshot_batch.py` commençant respectivement par `d1908b9db8ab`, `2cd4a9446abb` et `10d49c871b16`). Le poste de coordination n’a pas reproduit cette latence sur le service distant.

L’option explicite `--separate-network` de `reserve_wave.py` conserve le budget **cumulé** de 30 secondes du lecteur. Elle en retranche exclusivement le temps d’un appel synchrone à Git pour lire les têtes, puis pour publier et relire le registre. Chacun de ces appels dispose de sa propre limite de 30 secondes. Le verrou du lecteur interdit toute consultation, même du cache, pendant cette attente. Le temps déjà consommé reste débité. Le délai des opérations locales, le bornage mémoire, la vérification des empreintes, les refus d’objets partiels et la désactivation du chargement à la demande restent en vigueur.

- Utiliser la même version et la même option lors des deux passes. Commencer par une simulation sur une copie isolée sans mutation distante. Comparer les propositions à événements identiques. Une horloge ou un nonce nouvellement générés ne constituent pas une comparaison à entrées égales.
- Vérifier les têtes distantes complètes avant et après l’inventaire et encore avant la publication. Le registre est le seul changement autorisé. Une avancée sur un autre étage invalide la photographie, même quand les adresses de la vague semblent intactes.
- Sur le poste partagé, [réserver le créneau](../../../AGENTS.md#créneaux-du-registre-des-intérieurs) **avant** de figer les références. La durée maximale du créneau est de cinq minutes. Le verrou n’agit que sur les producteurs qui partagent le même fichier local. Il ne garantit pas la stabilité des références distantes.
- Une erreur de transport ou une expiration après le début de l’écriture laisse un résultat incertain. Relire le registre sur le serveur et examiner le parent, le contenu et l’ensemble des références. Aucune nouvelle tentative automatique. Une nouvelle proposition exige une base actuelle et une revue indépendante.

Les essais de régression sont locaux. Depuis ce répertoire, exécuter `python -B -m unittest test_wave_clock test_reserve_wave test_snapshot_batch test_snapshot_batch_cli test_snapshot_exclusions test_reservations`. Les dépôts éphémères n’ont aucun lien avec les réservations réelles.

**Essai du 1er janvier 2027 sur le poste Windows.** Sur 70 cas, 69 passent. Le poste ne permet pas la création du lien symbolique requis par le dernier témoin. Les six cas de l’horloge passent, dont la dérive simulée d’une référence étrangère, la conservation de la proposition, la lecture concurrente suspendue, la reprise du budget après erreur, le chemin historique et l’unique écriture vers un dépôt d’essai local. La simulation et l’application réelles relèvent du responsable du registre. Ne jamais substituer cet essai aux contrôles sur les références courantes.

**Contre-vérification du même jour.** Sur `91fb04163`, l’atelier des intérieurs a confirmé les 70 cas sous Linux, les cinq cas du verrou et deux séries indépendantes de 29 scénarios. Le premier essai réel a produit 40 propositions en 39,910 s. Après actualisation sur `046e8e9f1`, le registre relu en `fa97dec46` conserve les 9 069 entrées historiques et en ajoute 40. Une seule des 240 références a changé. La fenêtre locale a été libérée avant son échéance.

Un appel direct à la lecture des objets ou une nouvelle suspension pendant une suspension réseau échoue désormais avant tout accès au cache. Le retour après exception réarme le lecteur. Les 15 essais ciblés de `test_wave_clock` et `test_reserve_wave` passent sur le poste, y compris les refus réentrants. Cette dernière modification a été contrôlée localement après la transaction.
