# Primitives de finition artisanale — pilote E00651

Outil **hors moteur**, destiné aux recettes Blender natives. Il fournit des
briques génériques sans imposer une forme de meuble, une palette ou un rôle.
Les plans, collisions, objets, éclairages, détails et variantes restent authored
par maison. Il n'existe ni seuil automatique « AAA », ni certification esthétique.

## Interface (coordonnées métriques Y vertical)

- `contour_galbe(w,l,poire,taille,n,exposant)` : contour fermé paramétrique,
  largeur/profondeur normalisées, poire et étranglement contrôlés; exposant
  2–6 permet ellipse ou silhouette plus rectangulaire. `n` multiple de 4,
  24–256, ne réduit pas automatiquement la géométrie.
- `coquille_galbee(m,contour,niveaux,couleur,matiere,bandes,uv_scale,lisser)` :
  anneaux de profil `(y,sx,sz)` strictement croissants, quads orientés vers
  l'extérieur, normales par sommet à partir de différences centrées, UV
  continues en déroulé métrique (seam explicite). Renvoie les anneaux exacts.
- `table_ajouree` : table plane fermée par bandes annulaires autour d'un
  vrai orifice. Pas de face opaque au centre; UV planes métriques. Le domaine
  impose une marge de rayon; l'auteur contrôle centre et silhouette.
- `fermer_dos` : capuchon orienté vers le bas; inverser l'anneau pour la face
  haute. `filet_surface` : liseré en volume suivant le contour exact.
- `chevilles_joint`, `patine_zone` : fixations affleurantes et micro-patine
  localisée déterministe. Placer sur des zones réellement planes, sans
  contacts externes non désirés. Ne pas transformer la saleté en bruit total.
- `couture`, `textile_drape` : points discontinus et tissus épais à pliures
  déterministes. Le drapé est une approximation paramétrique, pas une
  simulation textile : l'auteur vérifie son support, ses contacts et le rendu.
- `revolution_ouverte` : profil de tour extérieur, lèvre et intérieur, deux
  centres de fond triangulés sans dégénérescence, soudure du volume avec
  vrai creux accessible par le dessus; l'auteur vérifie le profil, car
  l'outil ne détecte pas toutes les auto-intersections. Utile à céramiques.

Les primitives appellent le `Lot` natif, utilisent ses matériaux et UV, sans
modifier le `.gdshader`. L'export GLB possède un matériau commun « Patine »
par conception ; Godot lit la couche entière dans `UV2.x` et le shader
`jeu/plateau/interieurs_001.gdshader` produit les détails, rugosité et métal.
Échelles de référence de `outils/horunka/maillage.py` : bois 2,8×1,35 m,
textile 1,3×1,3 et grès 2,7×2,7. Le PBR constant de l'asset GLB ne prouve
pas la rugosité effective en jeu. Les détails sont des formes originales,
pas des surfaces copiées d'un média commercial.

## Contrôles

`python outils/tests/test_finition_artisanale.py` : neuf tests (dimensions,
signatures distinctes, normalisation des normales, continuité UV/normales
entre quads, orientation, couture, patine reproductible, drapé fermé et
orifice ouvert après soudure quantifiée à 1e-8 m). Le seul bord ouvert de
la coquille fermée par dos + table annulaire est la boucle d'ouïe attendue,
64 arêtes ; le volume textile a deux occurrences sur toutes les arêtes.
La mesure est sur un lot factice et n'est pas le pipeline Blender complet.

`../tests/finition_artisanale_benchmark.json` : cinq répétitions d'assemblage de profil+
coquille+table+dos sur lot factice, sans textures/Blender, horloge CPU cloud.
Nombre de faces 192/288/384/576 pour n=32/48/64/96 ; médianes de traitement
environ 0,69/1,02/1,36/1,96 ms. Les quatre signatures de géométrie sont
explicitement distinctes : aucune équivalence visuelle, pas de niveau de
détail réduit adopté. E00651 utilise n=64 pour ses instruments et séries
spécifiques. Toute optimisation doit conserver une comparaison native des
silhouettes et détails à grossissement égal avant acceptation.

## Intégration pilote

La recette de E00651 contient exactement le texte de ce module au SHA
mentionné dans son code (assemblage autonome, aucune dépendance nouvelle
pour rejouer la maison depuis sa branche). Trois instruments fictifs
muets aux contours et assemblages distincts (ouïe réelle, manche, filets,
marqueterie, frettes et cordes), support vertical, mobilier spécifique,
patine au banc de travail, coussins et drapé. La première passe artistique
et les retouches conservent leurs bytes, images et reçus séparés. Le
modèle final n'est pas une reproduction musicale; aucun son ajouté.

Le prévol unifié et le profil de finition GLB sont complémentaires ; ils
ne certifient ni caméra joueur, ni éclairage natif, ni esthétique. La QA
jour/soir native, inspection rapprochée par famille et retour rue restent
obligatoires avant main. Ne pas confondre la réussite du lot factice avec
l'acceptation d'une maison.
