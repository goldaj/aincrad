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

## Reprise historique V4 — fixations et parcours de recette

L'ancienne Maison aux Rosettes reste une habitation non canonique, produite avant la grille artistique renforcée. Pin historique `533f74b1202d9f0eca985205c2c9315edade6b65` (correctif des quatre meubles/fenêtres conservé). Rejeu **sans modification** de la recette, du loader et du blueprint exacts, Blender 4.3.2 cloud, un fil, dépendances git `ddc478c0d4fb409b392c7598abfa3a6f52fedf3b`, Agent Toolkit `817e076633d78a16231f258a8daaad2108c82e45` : GLB et JSON historiques reproduits octet pour octet. Aucun changement de blueprint, générateur partagé, fenêtres ou ameublement.

### Supports mesurés
- Neuf solives du salon, bibliothèque et cabinet (3/étage) étaient engagées de 30 mm dans la cloison gauche, mais s'arrêtaient 99,978 mm avant le mur droit ; neuf consoles, écart77,477 mm. Les étages inférieurs avaient aussi le dessus engagé42,5 mm dans leur dalle ; le haut présentait63,5 mm jusqu'au plafond apparent. V4 conserve toutes les anciennes 1680 triangles des solives, ajoute uniquement 18 tenons bois (+216 triangles) : 90/90 rayons sélectionnés confirment l'engagement physique 5–7 mm au mur. Les deux profondeurs arrière empêchent les faces superposées (36 avertissements coplanaires cachés V2 → 0 en V3/V4). Le plafond haut reste volontairement apparent, les poutres sont désormais tenues aux deux extrémités. Aucun changement aux 16 panneaux de galerie mesurés en contact à 0 mm ni aux 52 rayons de rive avant déjà couverts.
- Unique suspension supérieure du couloir à x2.603,z−3.3, ancien capuchon 19 mm sous plafond. V3 ajoutait un socle carré (contact réel mais préférence esthétique défavorable à l'aveugle), abandonné. V4 prolonge **seulement** la tige et le capuchon d'origine de24 mm, sans déplacer le luminaire, sa source de lumière, sa couleur ou le corps de la lampe. 5/5 rayons du capuchon : +19 mm → −5 mm de contact avec le plafond ; 3928/3996 anciennes triangles de Suspensions préservées, seules68 supprimées et68 ajoutées dans ROI x2.4708–2.7352,y9.9486–10.1463,z−3.4390–−3.1610 (tige/capuchon).
- V4 : 73/75 maillages exacts (accessors, indices et matériaux) ; changements seulement Solives et Suspensions ; tous nodes/materials strictement identiques. 503 croisements stricts ciblés pour les 18 tenons (144 mur,62 dalles historiques,297 solives anciennes),32 capuchon/plafond, tous dans les zones de contact physique autorisées et délimitées, zéro inexpliqué. Aucun nouveau contact fenêtre/meuble. Probe coplanaire axial des deux lots modifiés : zéro avertissement initial et final. 162914 triangles, aucune aire nulle/petite, normale nulle/non unitaire, UV0 dégénérée ni couche UV2 mélangée. Source Blender portable. Recette source Blender native 918 sondes portes, 288 sondes volées, 75 objets 80299 faces; pas d'exécution Godot alléguée.

### Parcours réellement à vérifier dans le moteur

Le fragment original n'avait pas `parcours` et E00012 n'était pas dans `Itineraires`, ce qui aurait laissé le banc passer sans marche. La seule modification sémantique du JSON est l'ajout du parcours 119 points, 26 stations (9/7/10) à travers trois niveaux, deux volées montées/descendues et retour réel au seuil. A* 0,15 m puis segments vérifiés au pas ≤ 0,05 m avec capsule .31×1.79, appui horizontal Appuis exact et marge .312. Parcours aller/retour prospectif 222,824 m, 4083 échantillons même niveau sur le GLB final, appuis présents, quatre alertes localisées uniquement aux pieds de volées x−4.2499,z−7.2011 (0,255694/0,269065 m) correspondant aux approches des premières marches, pas de heurt latéral démontré ; l'essai de marche moteur est indispensable et doit être effectif. Toutes 26 stations libres à rayon .31, quatre rapprochées à .32. Appuis exact, caméra historique y=sol+1.66 et orientation/réglage d'arrivée conservés. Le proxy de pied de vue .005 de levée signale le sol à .305 m sur neuf anciennes caméras, tandis que la requête native _poste lève .023 et conserve un dégagement .013 ; aucune correction automatique sans échec en jeu. Les 6 positions de preuve supplémentaires à hauteur1.67 sont sans alerte.

SHA exacts :
- GLB `4aa4d3c691bc73f9a3968641ce55eec27c21d71ada621fe581c56eeec5acd8e8`
- plan `cd09fb719878c7b44a7db72d16dcdfa4ceee3f542f4e2470a57d2bf701d69d3f`
- recette `1da7a7b2e64782a8366ef85fa8f852db5d9c62c7a1cc746f00846a989825485a`
- Blend `ce147858f46af529c252136cfe65a8a1311063ea3fc7abad21f067633ec3234d`

Rapports bruts de preuve (conservés producteurs, pas artefacts distribués) :
- `qa-targeted-v4.json` `5235e48c86a93d1cb0155c4e847f5d66cfb5462ace7b1120cdbeab19144b0617`
- `lamp-v4-proof.json` `7835459bb35667cb75ff9964234746b7735e09fb22a81ca2a5c773db38dc8b95`
- `coplanar-lamp-v4.json` `6775f62ddc7ea4fd6640c86e2b6128d0b2aa73c9a90c8d6c60eb8ab6a8455676`
- `finish-profile-v4.json` `9fc78a638aa24331bd2c45fa4696b48769e6530b0845e650963de83d5769b377`
- `parity-v4.json` `c9626bcb16692d51fc69ed1555aea1d2ddb200749b5e9d3c4dcf18d24c9eaeee`
- `route-final-exact-v4.json` `e658bd861a42f4cb90a51e480631bdcd5998744427a56e58e0ae775174a8772b`
- `qa-capsule-vues-review.json` `0a2940c17ddcd78159324e55174c9cefe858570f8ca69f24d5884be760d3e983`
- `route-prospective-full-readonly.json` `8c4d16d1d3f03d4b2e60e81ebca50d50134b38b6b94d246fbf37f969f01bf68a`

Aucun PASS du jeu à ce stade. Recette native jour/soir, déplacement complet, E et carte, inspection du visuel indépendant, puis intégration uniquement après résultats.

### Comparaisons CPU indépendantes et choix de correction

V3 comparée au témoin original : 7 poses strictement appariées, 14 PNG vérifiées par SHA, 480×270, 16 échantillons, 188,06 s CPU cloud sans débruitage. Relecture indépendante en aveugle verrouillée avant révélation : 6/7 équivalences (poutres, arrivée, salon, chambre, identité inchangée), 1 préférence ancienne au capuchon, malgré vide réel19mm ; le socle carré V3 se lisait comme une sombre ligne de raccord. V4 abandonne ce socle, prolonge la seule tige/rosette métallique.

V4 contre historique : 2 poses macro appariées (dont gros plan), 4 PNG SHA vérifiées, 640×360, 32 échantillons, 177,35 s CPU. Un autre relecteur indépendant en aveugle a verrouillé : préférence faible pour B à la première vue (capuchon un peu plus plein ; A plausible), deuxième vue équivalente, faible B si forcé, aucune nouvelle plaque carrée ni tige manifestement détachée, aucun blocage visuel crédible ni changement esthétique fort. La révélation donne A=V4, B=historique, dont le capuchon plus bas présentait pourtant un vide physique mesuré. V4 est la solution d'attache réelle préservant la silhouette d'origine, avec cette réserve esthétique mineure explicitement conservée pour la recette native. Le bruit CPU ne permet pas de trancher le joint millimétrique (rayons séparés) ni les matériaux du moteur.

Rapport de synthèse aveugle `893e71e5edc3d15f5296b5f1a05743aada9c6c07d7c0b088ddb2a3bdccb58144` ; V3 rapports `93a94db96ac4be97b5b000fe7a396ecc3678a115bb116b973733a74fae163931` / `2fe7cbfe65ff8927d60a33b6fbf6eaa7e7e75abd0146d78bf7375f23b384fe2e` ; V4 rapports `3dda71ad001eef821659dd945f35c824731fa13b9c9356605e89d478219878f5` / `3ec91acf8a8afdd59c9152e01f964d20267363df3ba17430d5cae08c57e3d1d8`, clé aveugle `caed028f7745c9f78bf1e94f27db9898b1ac6d38b98392e2c69265a6131c3781`. Aucun verdict natif ni autorisation de fusion issu de ces comparaisons.

Avis final independant cible favorable V4 ancienne norme apres revelation : la tres faible preference pour la cloche plus pleine du temoin ne justifie pas le maintien du jeu d'air physique; pas de nouvelle anomalie visuelle bloquante. Recette native toujours requise.
