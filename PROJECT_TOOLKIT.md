# Outillage partagé et méthode d’essai

**Aincrad, branche main · 27 décembre 2026.** La [carte et les maquettes](outils/README.md) fonctionnent hors ligne. Les outils de production 3D utilisent une révision vérifiée d’Agent Toolkit.

## Choix pour Aincrad

Appliquer GOLD-R&D quand une décision repose sur une mesure vérifiable. Par exemple, le changement de format conserve-t-il les dimensions, un palier arrive-t-il au même endroit sur deux plans, un parcours franchit-il un obstacle ou une scène tient-elle le budget prévu sur un casque donné ? Consigner la question, le cas de référence, le critère d’échec et les données de départ avant la mesure. Conserver les échecs et les conditions réelles d’exécution. Rejouer avant de conclure.

Une retouche locale peut se limiter à un aperçu, un test et une entrée de journal. Ne pas traiter une préférence esthétique comme une expérience. L’origine d’un motif, la certitude du texte, la position retenue, l’appréciation de l’ambiance et la concordance numérique relèvent de décisions différentes. Les [instructions du projet](AGENTS.md) priment pour l’œuvre et sa géographie.

## Scènes 3D

Les [deux modules partagés](https://github.com/goldaj/agent-toolkit/tree/817e076633d78a16231f258a8daaad2108c82e45/tools/game-development/scene-3d) et le [skill de contrôle](https://github.com/goldaj/agent-toolkit/blob/817e076633d78a16231f258a8daaad2108c82e45/skills/scene-3d-qa/SKILL.md) sont maintenus dans Agent Toolkit. Version retenue `817e076633d78a16231f258a8daaad2108c82e45`. Les [empreintes](outils/atelier3d/revision.json) couvrent les deux fichiers de code après normalisation des fins de ligne en LF. Le contrôle utilise les octets lus puis vérifiés. Aucune connexion au lancement.

Le jeu Windows, son mode OpenXR, l’import Godot des ressources commises, la carte et les contrôles intégrés au jeu sont autonomes. La reconstruction des placements depuis Blender, le contrôle Python des ressources, l’assemblage du ZIP et le banc de vues utilisent ces deux modules. Pour les exécuter, désigner un clone de confiance à la bonne révision. Exemple depuis la racine d’Aincrad pour installer une copie de travail séparée. Choisir un chemin neuf pour `$kit`.

```powershell
$ref = Get-Content -Raw -Encoding utf8 outils/atelier3d/revision.json | ConvertFrom-Json
$kit = Join-Path (Split-Path (Get-Location).Path) ('agent-toolkit-3d-' + $ref.revision.Substring(0,8))
git clone --no-checkout $ref.depot $kit
if ($LASTEXITCODE -ne 0) { throw 'Échec du clonage' }
git -C $kit switch --detach $ref.revision
if ((git -C $kit rev-parse HEAD) -ne $ref.revision) { throw 'Révision inattendue' }
$env:AGENT_TOOLKIT = (Resolve-Path $kit).Path
python -B outils/horunka/ressources.py
```

Pour une copie déjà présente, seule l’affectation de `AGENT_TOOLKIT` est nécessaire. Le second choix est un fichier local `.git/aincrad-toolkit` en UTF-8 contenant uniquement le chemin absolu du clone. Une configuration absente, périmée ou corrompue arrête le contrôle. Avec un dépôt de travail lié par `git worktree`, employer la variable. Ne jamais embarquer de chemin de poste dans le dépôt ou l’exécutable.

| Lieu | Ce que l’on y change |
|---|---|
| Agent Toolkit | Lecture GLB, encodage MultiMesh, contrôle du tampon, captures, chronométrage et tests synthétiques sur données neutres. |
| [atelier3d](outils/atelier3d) | Révision et empreintes des modules adoptés, liaison Python. |
| [Profil d’export](outils/horunka/contrat.json), [adaptateur](outils/horunka/comparer.gd), [vues](outils/horunka/vues.json) | Ressources du jeu, conventions des canaux et des placements, correspondance avec le relief, caméra, profils graphiques et délais de stabilisation. |
| [Atelier d’Aincrad](docs/atelier/README.md#dune-zone-à-la-suivante) | Déclinaison des relevés, du plan et de l’identité visuelle d’une zone. |

La [recette source](https://github.com/goldaj/agent-toolkit/blob/817e076633d78a16231f258a8daaad2108c82e45/tools/game-development/scene-3d/PROVENANCE.md) a précédé le remplacement des outils du dépôt. La [dernière version autonome de la fabrication](https://github.com/goldaj/aincrad/tree/8e47fe2c44cfa9191a89a111fcb4bffc1e43d0a4) conserve le fichier Blender et le profil d’essai du transfert. Pour revenir au témoin, ouvrir ce commit dans une autre copie de travail. Ne pas réinitialiser une zone en cours.

Pour une évolution générique, valider d’abord les tests de l’outil et sa scène de démonstration dans Agent Toolkit. Proposer le nouveau SHA et les empreintes des deux fichiers dans une évolution distincte ici. Refaire un export de référence, comparer les compteurs, les octets des placements et les vues fixes, puis mesurer séparément le coût en mouvement. Une option de jeu ou une pose de caméra reste locale.

## Référence historique du contrôle cartographique

Agent Toolkit, version 0.11.3, révision `07bcfb5b6f937871b8862972cf9b6d7a912b83e9`. Intégration par consultation du catalogue et exécution locale facultative, sans sous-module, téléchargement automatique ni copie de code partagé. Les compétences `research-protocol`, `scientific-validation` et `data-provenance-audit` ont servi à préparer le [contrôle AC-001-001](recherche/AC-001-001/rapport.md).

| Élément partagé | Usage ici | Vérification locale |
|---|---|---|
| Protocole et niveaux GOLD-R&D | Documenter une mesure reproductible et ses limites | Protocole fixé avant confrontation, interruption conservée, deux mesures complètes |
| Validateur de manifeste | Contrôle des champs et empreintes déclarées | Structure acceptée aux deux enregistrements. La comparaison des fichiers aux empreintes est faite par l’outil d’Aincrad |
| `scientific-csv-comparison`, disponible à la révision indiquée | Relire les deux CSV avec un autre comparateur | Quatre tests de l’outil partagé et deux comparaisons locales réussies |

Les conventions du plateau, les plans d’intérieur, le repère des emprises et le dessin des tuiles restent propres au projet. Aucune modification du dépôt partagé, aucune contribution générique à reporter à cette étape. Aucune exécution en intégration continue n’est revendiquée.

## Contrôle cartographique complémentaire facultatif

Avec une copie de la révision indiquée dans `$kit`, les dépendances de `requirements-research.txt` disponibles et la sortie du [contrôle local](recherche/AC-001-001/rapport.md) dans `$essai`, depuis la racine d’Aincrad.

```powershell
git -C $kit rev-parse HEAD
python -B -m unittest discover -s "$kit\tools\scientific-research\reproducibility\tests"
python -B "$kit\scripts\validate-experiment.py" recherche/AC-001-001/manifeste.json
python -B "$kit\tools\scientific-research\reproducibility\compare_csv.py" "$essai\lecteur.csv" "$essai\atelier.csv" --numeric x y largeur profondeur rotation sol --rel-tol 0 --abs-tol 0.00001
```

Pour changer de révision, relire les capacités utilisées et refaire les essais ciblés. Pour revenir à l’état testé, indiquer une autre copie sur la révision ci-dessus. Les commandes publiques, les données et le lecteur restent identiques si l’on retire cette comparaison facultative. L’[édition cartographique seule](https://github.com/goldaj/aincrad/tree/b4e6d85c1bb8508724a9db30bba13c40e0d05bf6/docs/cartes/001-v2) reste disponible.


## Audit de diversité et preuves des intérieurs

La nouvelle commande générique `tools/game-development/scene-3d/interior_audit.py` d’[Agent Toolkit](https://github.com/goldaj/agent-toolkit/blob/592edf2f91f29e8801b73e72b50c9163c2e9fe4c/tools/game-development/scene-3d/interior_audit.py) est disponible depuis la [PR 16](https://github.com/goldaj/agent-toolkit/pull/16), intégrée sur `develop` et `main` au SHA `592edf2f91f29e8801b73e72b50c9163c2e9fe4c`. Le pin historique des modules de production 3D (817e076) reste identique ; aucun remplacement silencieux. Le nouvel audit est complémentaire, exécuté séparément sur une copie de confiance du toolkit à ce SHA. Vingt-cinq tests de développement de jeux et le contrôle de publication sont passés localement, les contrôles CI `contracts` et `metadata` sont passés sur le changement.

La signature des triangles normalise leur ordre, leur translation et leur échelle uniforme ; elle repère notamment les doublons malgré un changement de nom ou matériau. Elle ne normalise ni rotation ni retriangulation, ne prouve pas une qualité esthétique et ne remplace ni le contrôle des contacts et dégagements ni le passage E dans le jeu. Le manifeste doit nommer plusieurs meubles primaires originaux, séparer les éléments communs, identifier la carte et l'adresse, enregistrer les SHA des assets, images et journaux réels. Les prises restent hors du dépôt. L'index inversé évite de comparer les paires de pièces sans signature partagée et garde les rapports bornés ; un cas totalement redondant reste coûteux. Ne pas traiter la réussite de l'audit comme une maison terminée.

### Diagnostic de traversées et revue artistique indépendante

Les [PR 17](https://github.com/goldaj/agent-toolkit/pull/17) et [18](https://github.com/goldaj/agent-toolkit/pull/18) intégrées au SHA `b427d8a17114e4428ea801fa788791e201e5eaf6` sur main/develop ajoutent [scene-3d-art-review](https://github.com/goldaj/agent-toolkit/tree/b427d8a17114e4428ea801fa788791e201e5eaf6/skills/scene-3d-art-review), le diagnostic inter-lots `mesh_intersections.py` et le lint AST `literal_argument_lint.py`. 37 tests locaux, contrats et métadonnées CI verts. Les traversées sont recherchées après préfiltre AABB sur les paires et régions pertinentes ; les jonctions volontaires sont documentées et ne doivent pas être confondues avec les défauts. L'absence de traversée dans une région n'implique pas l'absence de collision globale. Le lint signale les largeurs littérales suspectes de poutre (p. ex. dernier argument métrique ≥2 m) pour relecture, sans exécuter la source. Pin de production Blender historique inchangé.

### Diagnostic de composition facultatif

Les [PR 19](https://github.com/goldaj/agent-toolkit/pull/19) et [20](https://github.com/goldaj/agent-toolkit/pull/20) intégrées au SHA `001b029067f622caa164bf86763f15651b4e55bf` sur main/develop ajoutent [composition_diagnostic.py](https://github.com/goldaj/agent-toolkit/blob/001b029067f622caa164bf86763f15651b4e55bf/tools/game-development/scene-3d/composition_diagnostic.py) : distance planaire au mobilier, couvertures et intervalles nus des murs, critères facultatifs décidés par le consommateur. 41 tests locaux et CI verts. Témoin E00007 : plus longs pans sélectionnés 15,35/17,06/12,04 m avant → 8,50/6,66/7,01 m après, fraction de points éloignés à l'étage haut 30,4 → 13,5 %. Le proxy n'a pas signalé un autre intérieur refusé artistiquement : faux négatif explicite, jamais un gate. La revue en jeu reste indispensable. Les données de calibration et captures restent locales, aucune modification du pin natif de production.

### Prévol facultatif des finitions des intérieurs 001

Le [compagnon de prévol des finitions](outils/plateau/PREVOL_FINITIONS_001.md) utilise les diagnostics `mesh_variation.py`, `mesh_region_topography_pinned.py` et `mesh_seam_continuity.py` d’[Agent Toolkit à la révision `ccb2c9808140f52f61a4af037d98e40405419c5b`](https://github.com/goldaj/agent-toolkit/tree/ccb2c9808140f52f61a4af037d98e40405419c5b/tools/game-development/scene-3d). L’auteur choisit les contrats et régions avant mesure ; le lanceur vérifie les SHA du candidat, des contrats et des huit sources transitives, exécute les diagnostics séparément et conserve les preuves dans un dossier neuf hors dépôt. Les 13 tests locaux passent avec ce Toolkit exact, avec contre-relecture indépendante. Un résultat `completed` indique une mesure disponible, pas un verdict artistique ; un diagnostic absent ou échoué reste `not_requested` ou `unavailable`. Ne pas considérer les métriques comme un gate supplémentaire, ni reprendre rétroactivement les maisons publiées. Les résultats utiles et limites entrent dans la fiche de la maison ; les preuves brutes restent locales. Aucun changement du pin de production 3D, du prévol historique, des recettes ni des contrôles natifs obligatoires.
