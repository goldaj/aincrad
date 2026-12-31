# Primitives de vannerie et tressage géométrique

Module autonome hors moteur pour recettes Blender `Lot` natives. L'objectif
est de produire de vrais brins volumétriques et des profils d'objets différents,
pas de répéter un maillage ou une texture d'osier recolorée. L'auteur garde
la responsabilité du panier complet (fond, anses, ligatures, support, palette,
usage, placement, lumière et collision). Aucun système physique ni logique
interactive n'est introduit.

## API métrique

- `tige_tressee(m,points,r,ton,mat,reference,n,fermee)` : tube à section
  constante, frame orthogonal construit sur tangente centrée et référence
  transverse, faces et normales orientées, UV le long de la fibre en mètres,
  boucle fermée sans doubler l'anneau (seam UV explicite). Tube ouvert caps aux
  extrémités. Aucun fallback arbitraire pour direction nulle/parallèle.
- `profils_vannerie(profil,y)` : interpolation en hauteur d'un profil
  `(y,rayon_x,rayon_z)` elliptique, strictement croissant, borné.
- `trame_vannerie(profil,nb_montants,nb_rangs,r_montant,r_brins,amplitude,segments)`
  : retourne les axes géométriques verticaux et horizontaux. Les montants
  pairs permettent une alternance fermée. À chaque croisement, le déport
  est une vraie normale elliptique de magnitude au moins somme des rayons;
  rangs alternent leur phase, espacés métriquement. Les subdivisions 4–12 par
  croisement permettent une courbe et non un simple joint peint.
- `poser_vannerie` : génère sur Lot les montants, brins, et deux bordures
  rondes, les palettes restent authorées. Profils (évasé, haut, plateau) et
  densités nécessairement compatibles avec rayon, espacement et dimensions.
  Les pièces ouvertes, les anses et le fond ont leur géométrie indépendante.

Tous les rayons sont en mètres ; utiliser des entrées finies. L'alternance au
centre des croisements est vérifiée dans des témoins, pas la résistance aux
charges ou l'absence de toute auto-intersection entre segments pour tout profil.
Réunions intentionnelles des tiges et bordures à examiner visuellement.
L'auteur contrôle le coût : 8 côtés par brin et normales lissées dans le
pilote, aucune réduction automatique ni affirmation de LOD équivalent.

## Témoins

`python outils/tests/test_tressage_artisanal.py` : trois tests couvrent
vrai tube fermé après soudure géométrique (deux incidences par arête),
tube ouvert capé, normales unitaires et orientation vers l'extérieur,
alternance de côté/magnitude de déport à tous les croisements de 16×10,
rejet de densité incompatible et montant impair, déterminisme et trois
formes/densités distinctes. Aucun seuil esthétique.

`benchmark-tressage-artisanal.json` : cinq répétitions d'assemblage sur Lot
factice CPU cloud, hors export Blender, UV de jeu, Godot et rendu. 4 568 faces
panier ouvert / 14 440 panier haut dense / 6 320 plateau ovale. Médianes témoins
34,3 / 129,3 / 50,6 ms; signatures réellement différentes sans prétention
visuelle d'équivalence. Le coût augmente avec rangs et montants, ce n'est pas
une technique de compression au runtime. L0224 montre le coût réel du GLB
plus lourd par choix de détail. Ne pas adopter un niveau de détail réduit
sans preuve visuelle native à cadrage comparable; tester le pipeline AIR/PCK
expérimental séparément si nécessaire.

## Pilote L0224

Les profils ouverts/denses, tailles, palettes, ouvertures et anses diffèrent.
Le présentoir expose des paniers achevés ; l'établi montre un panier partiel
avec montants non rabattus, règle et outils; caisse de faisceaux de brins
préparés, claie/natte à croisement de fils, siège et dossier tressés avec
fonctions distinctes, objets utiles à l'étage. La recette embarque les bytes
exactes du module, sans dépendance d'exécution nouvelle du jeu. Diagnostic
CPU et vrai rendu Godot distinguent les matériaux déclarés et le shader
natif effectif. La revue et le test E/chemin/collision/retour rue restent
obligatoires pour toute adresse.
