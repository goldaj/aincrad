# Industrialisation des recettes natives d'intérieurs Cite 001 — tronc exact

**GOLD-R&D, outillage seulement.** L'outil ne construit pas une scène, n'invente pas les meubles, ne publie pas sur main et n'exécute pas le fragment auteur au moment de la génération. Il rassemble un tronc métrique réutilisable et une recette spécifique, dans un nouveau fichier autonome particulièrement adapté au staging par adresse. Les trois maisons E00120, E00109 et E00107 ont permis d'éprouver les pistes de [prototype de disposition](https://github.com/goldaj/aincrad/blob/dot/interieurs001-layout-prototype/outils/plateau/PROTOTYPE_LAYOUT_RESIDENTIEL_001.md). Les deux dernières utilisent le tronc exact de cet outil. Seules leurs recettes, fiches, source Blender et plans/GLB ont été livrés sur leurs branches individuelles, non sur main. Aucun précontrôle analytique ne compte une maison comme validée.

## Hypothèse et contrat

H1 : mutualiser l'enveloppe des baies Cite ordinaires, le découpage métrique des trémies, le calcul d'appui des meubles posés et le parcours de vérification peut réduire les retouches techniques sans mutualiser les modèles artistiques. Le fragment auteur choisit des usages, les matériaux, les meubles, les cloisons du hall et les pièces ; l'outil n'accepte pas une liste arbitraire de maillages identiques repeints comme preuve de diversité. Les signatures réelles de triangles et la revue visuelle restent nécessaires.

Le générateur lit l'inventaire existant et un fragment Python UTF-8 : constantes littérales CLE, SCENE, ID, VARIANTE, W/D/H/U, SX/SY/SZ, DW/DH, SEUIL/DEHORS, VOLS ; une fonction construire(cle). Les valeurs doivent correspondre à une adresse E ordinaire Cite, a_faire/non_commence, seuil centré et nombre d'étages/volées conformes, sans trou ni collision d'identité. Le schéma précis est limité aux coques Cite sans profil Rue/FRONTS : pas de logettes, de bâtiments emblématiques ni d'autres modèles. Les paramètres des fenêtres sont dérivés de bati_maisons.py, pas d'une analyse visuelle de chaque façade. L'outil compile le texte résultant (syntaxe), mais n'exécute ni le code ni Blender. Les champs ou fonctions auteur supplémentaires sont disponibles ; ils doivent respecter les conventions projet et la scène reste un acte de fabrication à vérifier.

Le tronc réunit les helpers suivants :

- enveloppe métrique et baies recalées (façade principale impaire, latéraux 2, hauteur/largeur issues du modèle et de ses échelles) ;
- sol_avec_tremie et vol_et_garde : utiliser les vraies primitives natives de charpente, couper le plancher, protéger trois rives, écarter les deux montants de raccord pour éviter les faces superposées ; les sondes natives de passages et volées restent obligatoires ;
- poser_auto : transformer tous les sommets effectivement générés (repère Blender x,-z,y), appliquer pose x,y,z et rotation, calculer une AABB mondiale avec marge 0,018 m horizontale/haut et support bas attaché au niveau. Cela évite d'estimer la largeur d'un meuble sculpté ; le jeu conserve une boîte de collision, pas la possibilité de passer sous une table ;
- chemin : grille A* horizontale 0,17 m, rayon conservateur 0,28 m et vérification de segments à 0,08 m, cache des sondes, raccord explicite des deux extrémités de chaque volée. Visite toutes les stations une fois dans l'ordre choisi puis retour direct aux paliers et seuil, pas une répétition inutile du parcours inverse. Le contrôle analytique du support et les bancs natifs demeurent nécessaires, notamment têtes de volée, collisions réelles, lumière et images.

L'auteur peut toujours reprendre la recette autonome après génération, mais l'extraction du fragment n'est acceptée que si le tronc reste exact. La nouvelle copie ne remplace jamais une recette déjà présente. Rejouer tout contrôle après correction.

## Utilisation

~~~
python -B outils/plateau/generer_recette_native_001.py extraire --recette outils/plateau/interieur_e00109.py --cle e00109 --sortie <dossier-neuf>/spec.py
python -B outils/plateau/generer_recette_native_001.py generer --fragment <dossier-neuf>/spec.py --inventaire docs/cartes/001-v2/donnees/interieurs_ordinaires.csv --sortie <dossier-neuf>/interieur_e00109.py
~~~

La génération exige l'adresse toujours libre dans l'inventaire en entrée. Pour reproduire exactement une recette avant validation dans son contexte historique, utiliser la révision d'inventaire source de sa fiche, sans modifier l'état présent dans le monde. Le résultat est une recette self-contained, pas une nouvelle dépendance du moteur. Une seule maison par sortie, sans fichier commun ni autre adresse. Ensuite utiliser le lanceur Blender natif et la file QA réelle, comme indiqué dans la fiche de la maison.

## Qualification mesurée

7 tests sur 7 hors Blender/Godot : assemblage/extraction exacts, rejet d'ID/cote/état incompatible, seuil/volée/constante invalide, tronc modifié refusé, AABB sur maillage asymétrique tourné dans le repère Blender, préservation de toutes les stations et deux passages de volée avec retour direct, refus d'une station volontairement bloquée. Les deux recettes authored existantes sont extraites puis régénérées sans rendre ni lancer de jeu ; empreintes LF exactes E00109 2c8aec4394dbc614ac70d1b044a4cd458dd2355f57221cbe687badcb7b5800bf et E00107 e7745132d83fb702e7543dd4e16e4465e3f9a368ee007b4fb04ca7cb0a72fb29, deux égalités binaires, temps total d'outil <2s sur poste local. Données de référence des fiches de leurs branches, créées à partir de l'inventaire f5696ed7.

Comparaison avant/ après sur **deux cas différents**, pas essai statistique :

| Mesure | E00120 / méthode d'appuis dimensionnés à la main | E00109 / auto + chemin | E00107 / auto + chemin |
| --- | ---: | ---: | ---: |
| Appuis posés enveloppant strictement après corrections | 20/20 | 25/25 | 22/22 |
| Nombre d'ajustements d'enveloppe après premiers exports | 2 | 0 | 0 |
| Formes primaires | 12 | 13 | 12 |
| Niveaux | 2 | 3 | 2 |
| Longueur proposée avant retour direct | — | 278,35 m | 210,72 m |
| Longueur proposée finale (toutes stations conservées) | 116,27 m | 185,86 m | 129,90 m |
| Réduction longueur retour | — | 33,2 % | 38,4 % |
| Exports Blender finaux mesurés | non chronométré | 11,28 s | 10,77 s |
| Durée CPU des tentatives de fabrication cumulées | non chronométré | 44,91 s | 30,39 s |
| Validation réelle jeu | non | non | non |

Les temps excluent la création des modèles, l'investigation, les audits, les captures, le temps de calcul futur de Godot et le Git. Les premiers échecs de portes/stations ont été lus et corrigés, ce qui montre que le tronc ne supprime pas le besoin d'auteur. La comparaison de signatures à 14 autres maisons donne zéro chevauchement primaire. Limite majeure : la géométrie des bâtiments extérieurs reste nominale, pas une vérification d'occlusion exacte des façades. Le tronc est une accélération potentielle, pas une preuve de cadence des 19 745 maisons, et aucun rendu ou niveau de qualité artistique n'est présumé. L'intégrateur doit vérifier les parcours, E, carte séparée, restitution, jour/soir et décors de tous les niveaux avant publication.
