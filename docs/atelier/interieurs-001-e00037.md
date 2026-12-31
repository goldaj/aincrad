# E00037 — Logis du gardien des heures
Protocole avant génération : une habitation non canonique de 10,723555916 × 10,072275626 m, trois niveaux 3,717627085 / 3,219665897 / 3,219665897 m, porte extérieure 1,456444493 × 2,838689353 m, seuil 2602,116377258 /1207,862675781. Petite maison privée d'un amateur de mesure du temps : bois clair, pétrole, miel, cuir brun, rayonnement des lampes. Salon repas et cuisine, atelier haut de sabliers/cadrans décoratifs, chambre avec effets personnels au deuxième étage. Deux escaliers séparés, garde-corps et paliers, ouverture E native. Mobilier inédit : socles sabliers en verre peint et grains, cadrans à index décoratifs non fonctionnels, établi et rangement d'outils, banc et lit compacts, calendrier gravé. Aucun élément canonique ni son fourni.
Refus si obstacle dans sondes natives, route/capsule statique, flanc de rampe, gabarit et baies, traversée visible non voulue, panneau vide excessif. Vérification réelle E et contrôle visuel par parent sur SHA exact. Tutoriel officiel : https://docs.godotengine.org/en/stable/tutorials/3d/using_transforms.html (repères locaux), https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html. Aucun téléchargement supplémentaire.

## Résultats avant intégration

- Recette native Blender 4.5.17, un fil : premier échec de profil des petits sabliers, corrigé en normalisant les hauteurs sur le cylindre réel ; export v2 réussi. Contrôle itératif v2 → v3 : 1 038 traversées inter-lots vers 0 (cadrans/baies, tabouret/établi, lit/coffre). V4 ajoute poêle en pierre éteint et bouilloire, tablette de lecture haute ; 99 paires examinées sur 55 poses/lots, aucune traversée non coplanaire. V5 affine seulement le passage autour du banc haut (2 → 0 points heurtés), GLB SHA identique.
- 27 maillages / 92 152 triangles, 45 337 faces avant triangulation ; 330 sondes visibles sur volées. 58 enveloppes transformées dans la coque ; aucun argument de poutre ≥2 m ; contrôle AABB des baies : aucun chevauchement signalé ; 1 245 positions de capsule statique, aucune intersection, 14 repères libres ; contrôle flanc de rampe nul ; tapis contre balustrades : zéro croisement.
- Composition : rez-de-chaussée pierre et bois, table, poêle, bancs, buffets, réserve, cadrans ; atelier étage 1 avec vitrine neuf sabliers, établi, outils et cadrans muraux ; étage 2 chambre, coin lecture, console et banc. Les 3 niveaux partagent le même XZ mais restent distincts en altitude (superpose=true). Fenêtres de l'enveloppe réelle et mobilier aligné précisément ; 15 vues joueur à contrôler (jour/soir).
- Mesurer la circulation par le banc de recette du jeu : E aller puis retour, façon donjon, montée/descente des deux volées, portée d'interaction et retours. Contrôle qualité artistique par captures réelles obligatoire ; aucun PASS de jeu ni de rendu revendiqué ici. L'audit strict ne prouve ni le rendu, ni l'absence de recoupement interne voulu.
- Reproduction depuis la racine du dépôt : blender --background --factory-startup --threads 1 --python-exit-code 1 --python outils/plateau/interieur_e00037.py -- RACINE_SORTIE. Dépendance agent-toolkit 817e076633d78a16231f258a8daaad2108c82e45 (scène). Contrôle inter-lots avec agent-toolkit b427d8a17114e4428ea801fa788791e201e5eaf6 ; report de précontrôle disponible au producteur. Source Blender vérifiée portable.
- GLB SHA256 0ae5ee956c0006d4735d64e5507cdd6628324871d45189ee93c00e58389cbabc
- Fragment SHA256 cfcdb1e2df7703b1ffe549f1660e9484c7fb58e7d764171ea55cf87a52b5d678
- Maillages distinctifs : EtabliMesuresEtOutils_0, GalerieSabliersSocles_0, PoelePierreMielEtBouilloire_0, LitTetePendule_0, CadransDecoratifsHeures_0. Embase et découpe, géométrie des sabliers, volumes de l'établissement et boiseries créés pour cette maison (pas de changement de couleur seul).

### Normalisation des artefacts texte UTF-8 / LF

Recette et fiche : UTF-8 sans BOM, fins LF et LF final. Plan : contenu JSON canonique identique (égalité structurale vérifiée), seule normalisation de fin de ligne ; recette écrit désormais LF explicitement sur Windows. Aucun changement de géométrie ni de poses.

- Plan brut avant : cfcdb1e2df7703b1ffe549f1660e9484c7fb58e7d764171ea55cf87a52b5d678 ; après : 0bd506a370a6fe8172959dc7a6d3a67293d876e2c1df905d8f1ffb94239267cb.
- Recette brute avant : 2bb7e192a95e3beb65fafb4cb977a89ae3c0d09d9ac74100ea432ec3627ff14d ; après : 1199d809bc1943470c70d2f7ce2c0fe7f0cd86786d49685807470e35dd25f02b.
- Fiche brute avant : 557b1b2acbbc37f437e37f36bd80948f85937dcb7128e3cd614285ff4e22ff26 (la présente section modifie la fiche).
- SHA256 GLB 0ae5ee956c0006d4735d64e5507cdd6628324871d45189ee93c00e58389cbabc ; source f85a74fdf988e77687fc18a7354103d46399c8bd4ab42301848446ba7508231b ; plan 0bd506a370a6fe8172959dc7a6d3a67293d876e2c1df905d8f1ffb94239267cb.


## Prévol capsule réelle et détours de circulation

Le gardien des heures rentre au repas et salon, vérifie le poêle et réserves, rejoint l'atelier des sabliers puis sa chambre et lecture. Détour autour du meuble rez via x -3,72, z -7,48 ; galerie haute z -4,50 et passage étroit x3,76 côté droit, sans changer mobilier. Proxy capsule exact : uniquement quatre transitions pieds .2692/.2777, aucune autre station/segment sous .34.

Vérification recette : construction native Blender 4.5.17 un fil sans réexport, plan produit strictement identique au fragment corrigé pour chaque champ. Source, plan et fiche modifiés seulement ; GLB et Blend inchangés. Proxy capsule rayon .31 m, hauteur 1.79, axe y+.31..y+1.48, distance axe-triangle Appuis_0, grille .55, pas .05 m, supports sous y+.025 ignorés, changements de niveau non testés. Diagnostic géométrique local, pas verdict moteur. SHA plan avant 0bd506a370a6fe8172959dc7a6d3a67293d876e2c1df905d8f1ffb94239267cb, après d38bd5d50934b1b0f3f5692de381e3de276cbe052170efa5c2bc4e65c3c97766.

## Retouche de l’accueil après prévisualisation CPU
L’axe initial privilégiait le flanc de la volée. Nouvelle orientation native -1.247843849900 rad et vue d’entrée concordante vers pendule du séjour et meubles proches à droite. Trajectoire occupant : entre, perçoit cet usage domestique, rejoint les pièces et étages documentés ; rangement et vie privée restent lisibles en second plan. Aucun changement de GLB, Blend, parcours, stations, appuis ni éclairage ; libellé de sortie propre. Ancien SHA plan d38bd5d50934b1b0f3f5692de381e3de276cbe052170efa5c2bc4e65c3c97766, nouveau b8a221e48aa224b8699fc4611266e297271620de699eaf8ea23214197c80884d, SHA GLB inchangé 0ae5ee956c0006d4735d64e5507cdd6628324871d45189ee93c00e58389cbabc. Aperçu et contrôle graphique natif nécessaires sur cette version exacte avant acceptation.
Rejeu natif Blender source/plan exact : PLAN_REPLAY True, aucun champ inattendu. 
