# E00012 — Maison aux Rosettes (prototype, non canonique)

**Statut :** banque et scène éditable construites ; contrôles géométriques natifs, import autonome Godot et prévisualisations Blender effectués. **Pas encore validé par le jeu Aincrad complet** : ne pas compter comme maison terminée. Les seuils à identifiants 100000+ nécessitent le routeur de fragments en cours chez l'intégrateur. Ne pas modifier le moteur partagé depuis ce paquet.

## Référence et hypothèse de conception
- SHA source Aincrad public `ddc478c0d4fb409b392c7598abfa3a6f52fedf3b`, Agent Toolkit public `817e076633d78a16231f258a8daaad2108c82e45` ; Blender cloud 4.3.2, Godot 4.8. Aucune ressource externe commerciale, aucun Codex/Work. Art dérivé des outils et atlas du projet, meubles et motifs originaux. Maison de particulier inconnue, pas un lieu canonique.
- E00012 / entrée 100012, famille Cite5, centre (2514.790039062,1189.719970703), seuil (2514.929728498,1185.679349976), normale dehors (.034550642,-.999402948), altitude sol 2.341120005. Coque 11.638755274 × 8.086069256 ; rez 3.881231597 et deux étages 3.230032183. Porte 1.580744406 × 2.847829018. Les baies utilisent la famille native et proportions de façade estimées ; pas de correspondance visuelle finale vérifiée sur l'extérieur en jeu.
- Maison à 6 pièces : cuisine-salle commune, salon, lingerie, bibliothèque, chambre, cabinet d'écriture. 17 meubles paramétriques réellement maillés, montants de lit tournés, reliefs de rosettes en laiton, panneaux de garde-manger, céramique, tissus tressés avec franges ; chaque lot éditable. Chêne sombre, chaux crème, ocre et bleu-ardoise, sols distincts. La galerie est volontairement libre de gros meubles pour servir de dégagement. La couture du tapis et les ornements sont géométriques, non simples recolorisations.
- Le blueprint v2 d'origine avait une trémie un peu courte pour le seuil natif .258 m/marche : on choisit `straight_x`, volées 5.720 m × 1.270 m, 22 puis 18 marches, hauteurs 3.881 et 3.230. Porte du niveau 1 décalée de z -0.8257 à -1.72 pour dégager l'appui de fenêtre. La deuxième volée a été construite avec limons ouverts et traverse haute au lieu d'un appui traversant sous le palier, afin de préserver la hauteur libre de la volée précédente. Garde-corps à l'étage autour de la trémie, chemin de retour dans le couloir et approche aux deux bouts. Les adaptateurs enregistrent le plan réellement produit, le blueprint reste témoin d'origine ; il ne doit pas servir de calcul exact du plan final.

## Contrôles effectivement réalisés
- Native `verifier_passages`: 918 rayons ; `tremies.verifier`: 288 rayons ; `surfaces.verifier_surfaces`: succès sans exception. GLB : 75 mesh nodes, 80 191 faces de maillage producteur, 162 698 triangles export ; 16 030 964 octets, UV0, UV1, COLOR_0; nom de matériau `Patine MaisonE00012`, pas de texture incrustée, conformément au shader à atlas du pipeline.
- `verifier_navigation_e00012.py` : grille 2,5 cm, rayon 0,218 m, obstacles occupés verticalement selon le plan, première volée retirée de la zone marchable au sol. 1 seule composante accessible à chacun des trois niveaux ; vérification des 26 stations et 4 pieds/arrivées d'escaliers. Ce test n'est ni une simulation physique ni une vérification des collisions runtime.
- Projet Godot 4.8 neutre : GLB importé et instancié en `PackedScene`, 75 `MeshInstance3D`, 0 maillage / UV2 / vertex color manquant. Ne démontre pas la transition E, la collision avec le personnage, les lumières, shader, masques, ou la bonne perspective de l'extérieur. Ces contrôles restent nécessaires dans Aincrad.
- Source Blender .blend sauvegardée avec les 6 atlas en chemins relatifs `//../../jeu/art/*.png`, aucun chemin absolu. Les atlas sont déjà dans Aincrad et ne sont pas redistribués dans ce paquet.
- Prévisualisations CPU Cycles (12 échantillons, 640×426, sans débruitage OpenImageDenoise absent du build), éclairage de QA ajouté par script, non représentatif du shader ni de la qualité graphique définitive en jeu. Les vues de cuisine et chambre montrent ameublement sculpté, tentures et finitions; galerie et palier confirment le dégagement visuel ; les deux vues depuis les pieds de volées montrent des escaliers et garde-corps réellement maçonnés/construits. Inspecter encore le rendu réel de jeu, la circulation et les éclairages ; la chambre est volontairement simple et la galerie sobre, pas une preuve d'égalité qualitative aux lieux iconiques.

## Reproduction / intégration
Copier exclusivement les fichiers des quatre chemins natifs `outils/plateau/{interieur_e00012.py,fabriquer_e00012.py,e00012_blueprint.json}`, `jeu/monde/interieurs_001_additions/e00012.json`, `jeu/art/interieurs_001/e00012.glb` et `sources/plateau/MaisonE00012.blend` dans le checkout coordonné par l'intégrateur. Lancer depuis le repo (avec Agent Toolkit installé et version projet Blender préférée) :
```
blender -b --factory-startup --threads 2 --python-exit-code 1 --python outils/plateau/fabriquer_e00012.py -- . .
python <chemin QA>/verifier_navigation_e00012.py jeu/monde/interieurs_001_additions/e00012.json
```
Rejouer les tests runtime du projet avec router fragments ID100012, rue E→intérieur isolé→deux étages→sortie E au seuil exact. Le script de recette ne modifie aucun fichier hors de ces sorties natives. Les preuves de QA et captures originales du prototype sont conservées dans le paquet de remise non publié, transmis au responsable d’intégration ; aucun journal technique local ni capture ne sont ajoutés au dépôt.

## SHA-256 des fichiers livrés
```
8845d943107898bf66f43ab6f3dac80256d1f4d3ddf9a44ae9aca3dcecbd6569  jeu/art/interieurs_001/e00012.glb
1f9a0690e79923901cbb5b929ddb6874ed9f8e225cdbe851216bf768deff80c2  sources/plateau/MaisonE00012.blend
470dc1ba8e8b50b60f614a8c766cecad943818591a5a0d309db6b775f0270919  jeu/monde/interieurs_001_additions/e00012.json
```


# E00012 — correction des chevauchements fenêtres/meubles (prototype)

Révision du candidat `f547239f2885350390fe748648d3950ccf6a8b5b`, non validé en jeu. Les quatre meubles au contact des appuis et rideaux de baie sont déplacés à l'intérieur de 0,26 m : 001 garde-manger, 007 armoire, 015 bureau (z décroissant), 010 bibliothèque (x décroissant). Même palette, détail, meuble, fenêtre (rideau compris), station, façade, repère de pièce et escalier. Les boîtes physiques et les vues ciblant le meuble suivent la position du blueprint. Les quatre positions du blueprint ont été rectifiées, pas de correction manuelle du GLB. Les fichiers de recette `.py` restent inchangés.

## Mesure avant/après, contrat strict identique (38 poses, 17 meubles, aucune exclusion, aucune dérogation)

| Paire | Avant | Après |
|---|---:|---:|
| W003 / Mobilier001 | 426 | 0 |
| W103 / Mobilier007 | 424 | 0 |
| W131 / Mobilier010 | 943 | 0 |
| W200 / Mobilier015 | 354 | 0 |
| total | 2147 | 0 |

Couples AABB mobilier/poses 6→3 ; pose/pose 0→0. Contrat et rapports JSON dans `e00012-audit-*.json`. Le contrôle non coplanaire ne garantit ni absence d'inclusion complète, ni appui moteur, ni qualité du rendu. Aucun compte de maison terminée.

Recette Blender 4.3.2, CPU 2 threads, Agent Toolkit version initiale, 75 objets 80 191 faces, 918 sondes de portes, 288 sondes volées : OK. Toutes stations des trois niveaux restent reliées aux accès; mask navigation rayon .218 m / pas .025 m. SHA GLB corrigée `421f5b5b776fa13eefbcaed46fc8ba5ff461e1a07dac9caef2df816a5385c02b`, plan `b4e3a72c1e1aee5362503b4e873d972af28187fbc0dd134fb61d143a9eda416f`, blend `6e065ba6759e2018c155dc48872e8864fabc0a7fe9f8dec6f0d2adf2ac422e0e`. Les sources atlas natives ne sont pas redistribuées. Le QA visuel dans le vrai Godot et le parcours E restent requis par l'intégrateur.


[Contrat](e00012-audit-contract.json) | [Avant](e00012-audit-avant.json) | [Après](e00012-audit-apres.json).
