# AC-001-001 · Compte rendu du transfert 2D

[Protocole](protocole.md) · [Manifeste](manifeste.json) · [Outil de contrôle](../../outils/audit/zones.py)

## Journal d’exécution du 27 décembre 2026

1. **Interruption avant la première mesure.** Le [premier manifeste](https://github.com/goldaj/aincrad/blob/abfb4bcbe0912c1ca601424de1bbc5a8eb802d84/recherche/AC-001-001/manifeste.json) décrit le code `fd37696`. L’export du lecteur a été lancé. Sur Windows, la lecture de sa première ligne par `next(fichier)` a échoué sur l’enveloppe du fichier temporaire. Aucun objet ni cadre n’avait été comparé. Remplacement par `fichier.readline()` et ajout d’un test utilisant la même enveloppe. Le code est enregistré à nouveau avant toute mesure. Les entrées cartographiques, le protocole et les seuils restent inchangés.
2. **Première mesure complète.** Le [manifeste de relance](https://github.com/goldaj/aincrad/blob/9f7c321c7264947dffd079ea14281ea0a3e8ca15/recherche/AC-001-001/manifeste.json) pointe sur `a60d76f`. L’empreinte du protocole est identique à la précédente. Les cinq témoins négatifs sont détectés et les huit tests locaux passent.
3. **Réplication.** Extraction de `9f7c321` avec `git archive`, même ordinateur, aucun chemin Python additionnel. Les trois fichiers (`lecteur.csv`, `atelier.csv`, `resultats.json`) sont identiques, chacun à son homologue de la première mesure complète, octet pour octet. Les huit tests passent à nouveau.

## Décision

Le transfert est accepté **dans le périmètre du protocole**. [Bilan lisible par programme](resultats.json).

| Vérification | Mesure |
|---|---:|
| Emprises uniques lues dans les deux parcours | 22 760 |
| Différences d’emprises hors tolérance | 0 |
| Plus grand écart absolu d’altitude avant arrondi | 0 m |
| Cadres vérifiés, 122 centres et 3 tailles | 366 |
| Cadres différents | 0 |
| Nœuds de terrain relus dans ces cadres, répétitions comprises | 431 998 |
| Dont nœuds sans sol au-delà du bord | 7 653 |
| Occurrences d’emprises et de repères dans ces cadres | 22 650 et 1 367 |
| Altérations volontaires détectées | 5 sur 5 |

Le lecteur et l’atelier n’écrivent pas les nombres entiers sous la même forme dans leurs CSV. Par exemple, `22` et `22.0` décrivent une même largeur. Les empreintes des deux CSV sont donc différentes **entre les deux parcours**. Un contrôle numérique supplémentaire a confirmé l’égalité de leurs valeurs. Le contrôle principal compare les types et valeurs avant écriture du CSV.

**Portée GOLD-R&D** — N2 et R2 pour l’égalité décrite ici. Une reproduction sur le même poste documente la répétabilité. Il n’y a pas eu de contre-expertise indépendante, d’échantillon réservé ni de mesure dans un casque. Le test ne tranche aucune traduction. Il ne couvre ni les masques de visibilité manuels, ni tous les centres arbitraires de la carte, ni les volumes dérivés.

## Reproduire sans modifier le projet

PowerShell depuis la racine du dépôt. Choisir deux emplacements de travail libres si ces noms sont déjà pris. Le contrôle emploie les bibliothèques standard de Python et Node. Consulter le [manifeste](manifeste.json) pour les versions d’origine.

```powershell
$revision = '9f7c321c7264947dffd079ea14281ea0a3e8ca15'
$travail = 'D:\Codex\tmp\aincrad-reproduction'
New-Item -ItemType Directory -Path "$travail\source"
git archive --format=tar --output="$travail\source.tar" $revision -- outils recherche/AC-001-001 docs/cartes/001-v2/atelier.json docs/cartes/001-v2/donnees docs/cartes/001-v2/relief.js docs/cartes/001-v2/releves.js
tar -xf "$travail\source.tar" -C "$travail\source"
Push-Location "$travail\source"
try {
  python -B -m unittest discover -s outils/tests -v
  python -B outils/audit/zones.py --etude --sortie "$travail\essai"
} finally {
  Pop-Location
}
Get-FileHash "$travail\essai\resultats.json", "recherche\AC-001-001\resultats.json"
```

Pour une révision ultérieure de l’atlas, lancer `outils/audit/zones.py` sans `--etude`. C’est une nouvelle observation. Les empreintes, seuils et résultats de cette expérience restent attachés à l’état enregistré.
