# Primitives métriques de tessellation artisanale

Module hors moteur, destiné aux recettes Blender `Lot` natives. Ce n'est
ni un générateur de maisons arbitraires, ni une source de motifs canoniques.
Le concepteur choisit palette, motif central, rythme, relief, support,
position, joints, matériaux, usure et lumière en fonction de l'adresse.

## API

- `retrait_polygone(p,d)` : intersection des droites parallèles à chaque arête
  après retrait métrique. Polygones strictement convexes, ordre x,z positif,
  retrait non négatif ; rejette un retrait incompatible avec les arêtes.
- `poser_tesselle(m,p,y,e,biseau,ton,mat,uv_scale=(2.7,2.7))` : volume fermé,
  bord chanfreiné, face supérieure indépendante avec UV métriques. `0<biseau<e`.
  Avec (n) sommets il y a (2n+2) faces polygonales, pas une texture plaquée.
- `trame_briques(w,l,nx,nz,joint,decalage,graine,irr)` : cellules régulières ou
  décalées, bords tronqués, retrait d'angle optionnel déterministe ; pas de
  géométrie ajoutée hors de chaque cellule.
- `trame_rayonnante(rayons,secteurs,joint,decalage)` : anneaux de secteurs aux
  géométries convexes. Le rayon intérieur est corrigé du creux de la corde
  polygonale, conservant une marge avec l'anneau précédent malgré le nombre
  différent de secteurs. Ne construit pas la pièce centrale ni le mortier.

Utiliser des entrées finies, métriques, et respecter les seuils du domaine.
Les paramètres sont des dimensions et des choix géométriques, pas un profil LOD
ni un seuil esthétique automatisé. En particulier, un retrait de coin trop
important n'a pas d'intérêt pour des tesselles fines. Les joints et reliefs
restent contrôlés par la recette. Les contrôles natifs n'exemptent pas d'une
vraie revue visuelle. Les très petits volumes sont des détails de surface,
pas des obstacles de collision individuels.

## Témoins

`python outils/tests/test_tessellation_artisanale.py` : trois tests couvrent
le volume soudé (deux incidences par arête), l'aire du retrait, invalidité de
retrait et d'anneau mince, SAT sur toutes paires des 100 cellules rectangulaires
et 92 radiales, limites du motif, déterminisme et variantes. Ce sont des témoins
finis ; aucun théorème général d'absence de recouvrement hors domaine.

`benchmark-tessellation-artisanale.json` : sept répétitions de trame et
assemblage des faces sur lot factice CPU cloud ; aucune exécution Blender
incluse. 96 tesselles alignées/960 faces, 100 décalées/1 200 faces ;
92 tesselles radiales/920 faces dans chacun de deux arrangements. Les quatre
signatures géométriques sont distinctes, sans assertion d'équivalence visuelle.
Médianes mesurées 2,15/3,11/2,78/2,74 ms dans ce témoin. Le vrai coût dépend
ensuite de la triangulation, de l'UV, des matériaux et du rendu.

## Intégration pilote E00919

La recette autonome de cette maison incorpore les bytes du module et de
`finition_artisanale.py`, sans nouvelle dépendance du moteur. Les tesselles
ont des reliefs et joints réellement modélisés, couleurs locales déterministes,
une rosace en cours de pose et un second motif terminé distinct, un panneau
vertical à motifs décalés, des casiers de calibrage, outils, et un petit jeu de
formes à l'étage familial. Les maillages et matériaux ont été inspectés via
les diagnostics existants et la passe CPU. Le verdict de la vraie scène
Godot jour/soir, des vues rapprochées et des trajets appartient à la QA native.
