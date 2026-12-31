# Snapshot batch V2 — témoin réel et adoption opt-in (prototype)

## Mesure historique, non live

Sur `9c00c0138715e2a093bdc31c0749ffe4b220dd2c`, le CSV extrait via `git show` est LF, SHA256 `2824cfe4bf6ecb30a4f9cfe0d5b5c20d3f0d7cd65b061d43ff88bcf1dd1570ca`, alors que le résumé enregistre SHA256 de l'original CRLF `ce68b1d5aff1d6ab88d2a56e8269a4a4a7a105f58900fcf8257992087ea32d4e`. Conversion CRLF dans copie isolée reconstitue exactement le SHA attendu : aucune relaxation de `load_inventory` ni changement du fichier Git. En cas d'autre écart, refuser.

Capture Windows BelowNormal, 26.5168s, 193 refs figées (189 pins de candidats à fragments uniques), 877 objets commit/tree/blob uniquement consultés, 2 838 470o avant compression; ZIP 1 999 186o SHA `ccc638df6d77f39b9165f27bd020ce525a6515e93b1cab253727cd69694ace5c`. Digest refs `2f06246d18f13e80214e197a7c365497e3ebd9329e5c4e9d05babe64526cf736`, aucune dérive pendant capture. Bundle contient un magasin **délibérément incomplet**, pas un clone fiable, aucune ancestry inutile, pas de GLB/Blend, pas de réseau ni remote à la restauration. Les objets exacts sont vérifiés en SHA1 type+taille+contenu; le bundle doit rester isolé et ne peut pas servir à une réservation. Les IDs de commit ne prétendent pas démontrer une nouvelle validation.

Restitution cloud du bundle exact : ancien + batch et capture donnent le **même SHA canonical du tuple intégral `(inventory,blocked,report)`** `3a572ea24387fc49d21035703db4eaa11afc4d495bdff948d51b52b16a8bfa10`. Le report inclut toutes refs/évidences candidates/statuts. Première paire .256351s contre .187496s (constructeur hors compteur). Cinq paires alternées avec constructeur+garde+fermeture inclus : médiane ancien .250287s, batch .191700s (1.31×), résultats identiques 10/10. Ce benchmark bare minimal cloud ne prédit pas Windows live, qui inclut Git distant, magasin plus grand et contention. Le capture PC incluait en plus compression et deux gardes. Les mesures précédentes de fragments seuls (9.98×) ne sont pas un gain end-to-end.

## Mise en service proposée, jamais implicite

Conserver `snapshot_exclusions.py` et ses garanties inchangés. Nouveau `snapshot_batch_cli.py` distinct, appelé explicitement ; utilise `load_inventory`, `snapshot()` original et `write_out` original. La garde SHA1/no partial/no alternates/quotePath true est obligatoire. Refuser si inventaire, source geometry, objets, refs ou schema divergent. Staging de sortie frais et local ; troisième `ls-remote` avant renommer le dossier complet, fail closed si divergence, pas de résultat incomplet publié. Le contrôle final CAS du registre reste **obligatoire** à la transaction, et revérifie les exclusions/refs conformément au protocole existant ; aucun verrou automatique, aucune mutation par le CLI.

Commande (depuis staging tool-only, `PYTHONPATH` pointe le dossier original et prototype) :

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHONPATH="<original>;<prototype>"
python <prototype>/snapshot_batch_cli.py --repo <exact-object-checkout> --remote origin --inventory-csv <csv-validé-sha> --inventory-summary <summary> --out <new-dir>
```

Une erreur est un **refus**; pas de fallback automatique qui masque une dérive. Reprendre le snapshot complet après dérive, ou l'ancien outil en mode explicitement choisi lors d'une nouvelle capture. Ne jamais mêler preuves/outputs d'une capture antérieure. Le test live PC en fenêtre calme reste requis (aucune réservation pendant ce test, rapport complet+hashes, refs avant/après, sous 30s attendu seulement à mesurer, pas promis). Après revue root et test, adoption opt-in par une lane pilote, comparer les sorties sur une nouvelle période stable, puis envisager l'usage des autres lanes. Aucune modification du registre, main, ni des règles GitHub.

Tests : fixture repository guard 27/27, forensic 7/7 (missing/corrupt/path/drift/result), CLI 4/4 (octets identiques, 2e/3e drift sans sortie, dossier existant intact), total 38. Le package forensic public est seulement un outil : **ne jamais publier le bundle réel** dans le repo principal, conserver comme preuve de mesure séparée.
