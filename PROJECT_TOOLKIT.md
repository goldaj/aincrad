# Outillage partagé et méthode d’essai

**Aincrad, branche main · 27 décembre 2026.** Les [outils de ce dépôt](outils/README.md) et la carte fonctionnent sans accès à Agent Toolkit. Les scripts de contrôle du dépôt privé sont un second moyen de vérifier un résultat.

## Choix pour Aincrad

Appliquer GOLD-R&D quand une décision repose sur une mesure vérifiable. Par exemple, le changement de format conserve-t-il les dimensions, un palier arrive-t-il au même endroit sur deux plans, un parcours franchit-il un obstacle ou une scène tient-elle le budget prévu sur un casque donné ? Consigner la question, le cas de référence, le critère d’échec et les données de départ avant la mesure. Conserver les échecs et les conditions réelles d’exécution. Rejouer avant de conclure.

Une retouche locale peut se limiter à un aperçu, un test et une entrée de journal. Ne pas traiter une préférence esthétique comme une expérience. L’origine d’un motif, la certitude du texte, la position retenue, l’appréciation de l’ambiance et la concordance numérique relèvent de décisions différentes. Les [instructions du projet](AGENTS.md) priment pour l’œuvre et sa géographie.

## Référence vérifiée

Agent Toolkit, version 0.11.3, révision `07bcfb5b6f937871b8862972cf9b6d7a912b83e9`. Intégration par consultation du catalogue et exécution locale facultative, sans sous-module, téléchargement automatique ni copie de code partagé. Les compétences `research-protocol`, `scientific-validation` et `data-provenance-audit` ont servi à préparer le [contrôle AC-001-001](recherche/AC-001-001/rapport.md).

| Élément partagé | Usage ici | Vérification locale |
|---|---|---|
| Protocole et niveaux GOLD-R&D | Documenter une mesure reproductible et ses limites | Protocole fixé avant confrontation, interruption conservée, deux mesures complètes |
| Validateur de manifeste | Contrôle des champs et empreintes déclarées | Structure acceptée aux deux enregistrements. La comparaison des fichiers aux empreintes est faite par l’outil d’Aincrad |
| `scientific-csv-comparison`, disponible à la révision indiquée | Relire les deux CSV avec un autre comparateur | Quatre tests de l’outil partagé et deux comparaisons locales réussies |

Les conventions du plateau, les plans d’intérieur, le repère des emprises et le dessin des tuiles restent propres au projet. Aucune modification du dépôt partagé, aucune contribution générique à reporter à cette étape. Aucune exécution en intégration continue n’est revendiquée.

## Contrôle complémentaire facultatif

Avec une copie de la révision indiquée dans `$kit`, les dépendances de `requirements-research.txt` disponibles et la sortie du [contrôle local](recherche/AC-001-001/rapport.md) dans `$essai`, depuis la racine d’Aincrad.

```powershell
git -C $kit rev-parse HEAD
python -B -m unittest discover -s "$kit\tools\scientific-research\reproducibility\tests"
python -B "$kit\scripts\validate-experiment.py" recherche/AC-001-001/manifeste.json
python -B "$kit\tools\scientific-research\reproducibility\compare_csv.py" "$essai\lecteur.csv" "$essai\atelier.csv" --numeric x y largeur profondeur rotation sol --rel-tol 0 --abs-tol 0.00001
```

Pour changer de révision, relire les capacités utilisées et refaire les essais ciblés. Pour revenir à l’état testé, indiquer une autre copie sur la révision ci-dessus. Les commandes publiques, les données et le lecteur restent identiques si l’on retire cette comparaison facultative. L’[édition cartographique seule](https://github.com/goldaj/aincrad/tree/b4e6d85c1bb8508724a9db30bba13c40e0d05bf6/docs/cartes/001-v2) reste disponible.
