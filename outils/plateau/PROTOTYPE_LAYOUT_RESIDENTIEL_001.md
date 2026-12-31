# Prototype d'implantation résidentielle par lots — Cité du Départ 001

**GOLD-R&D — expérimentation hors moteur, non livrée en jeu.** Ce n'est pas une nouvelle carte, une banque de maison, un générateur de rendu, une validation esthétique ni une attribution officielle SAO. Le but est d'accélérer le travail auteur en rejetant avant Blender des implantations métriquement incohérentes, et de ne pas réutiliser seulement une couleur ou un même graphe de pièces. Une maison compte terminée seulement après recette 3D éditable, vrais assets, parcours E/carte/niveaux et revue indépendante jour/soir.

## Hypothèse et protocole

H1 : le même outil de proposition peut livrer dix graphes distincts sur dix coques réelles de la cité, en respectant les règles de façade, réserves et proportions, tout en proposant une composition de mobilier structurellement différente. Témoin : même programme générique (une pièce par aile, par niveau ; mobilier fixe) et **exactement les mêmes coques**. Critères avant génération : seuil et nombre de niveaux conservés, dimensions source, aucune cloison dans la projection horizontale d'une baie, aucune emprise de mobilier/porte/cage ou de deux meubles en intersection avec marge, graphe relié, passage de diamètre joueur préservé sur une grille, banque réelle de formes distinctes, absence de validation automatique en jeu. Mesurer aussi le taux de rejet et les limites.

Panel d'identifiants conservé dès v1 : E00107, E00190, E00144, E00110, E00120 (2 niveaux), E00116, E00117, E00109, E00127, E00103 (3 niveaux), dix modèles Cite différents (0,2,10,4,6,3,5,7,11,9). Le panel est volontairement diversifié et accessible, pas un échantillon aléatoire des 19 745 adresses ; les dix lignes de l'inventaire réel sont dans la fixture. La topologie de la coque étroite a été adaptée après échecs, sans substituer une autre adresse. Les cinq catégories (2 de chaque) sont des **usages ludiques fictifs** :

- couple : salon, cuisine, chambre, lecture/stock ;
- famille : espace de vie, chambre parents/enfant, lecture et réserve ;
- guilde : salle commune, briefing, accueil, stock/équipement et dortoir/repos ;
- aventuriers : préparation, équipement, stock, repos, chambres ;
- artisan : atelier domestique, boutique, réserve, logement.

Chaque rôle est lié à des modules de formes mesurées (lit, table, rangement, banc), mais l'atelier métier, objets de famille, équipements d'aventure et décor de guilde spécifiques **restent à fabriquer**, ainsi que leurs matières et assemblages. Le banc de proposition ne prétend pas disposer d'un véritable dortoir, atelier outillé ou guilde jouable.

## Entrées et conventions

- Inventaire de goldaj/aincrad commit c9e76ede31db30fc5e636cc7eb5458111a3a0f69, blob CSV 318b12fb66e8368c12076c6438c7cbdd4ea83c1b, SHA-256 fichier complet ac11a39936c41fceb2ef24ba0bb42ab568fb04e865ced286e08dcdcd3f48e896. Fixture dix lignes f669f7b8af0ca00a4fce3e5f56429dd34fae8d42e1129b90f31d91dbae051a2e. Les cotes et rotations du monde sont conservées sans écriture de registre.
- Source extérieure outils/plateau/bati_maisons.py, blob dfea7c3eeccf81aae0dac3b27da1abdf032e76f5, fonction maison, famille Cite sans profil Rue/FRONTS : corps hors toit, largeur effective divisée par 3,87, nombre frontal impair et latéral 2, baie de largeur min(1,37 m, 0,426 pas) redimensionnée par sx/sz, centre au sol 1,937 m ou 1,548 m à l'étage redimensionné, centre de porte exclu à l'avant. Les réserves utilisent l'ouverture nominale et une majoration 0,12 m ; hauteurs near nominales et enveloppe 1,482 m conservatrice sont séparées. Il s'agit d'une reconstruction paramétrique de la source, **pas** d'une mesure directe de chaque volet, balcon, parement, repère de maillage extérieur ni scène canonique. Les positions exactes du seuil sont celles de l'inventaire. Sens de pignons symétriques (deux baies).
- semantic_layout.py réutilisé sans copie/fork, goldaj/agent-toolkit commit f59d16f445f8867c3b20129d163186a656b45703, SHA-256 source Windows CRLF 76bd94360c89b015aeeac1ed3a48b2397cf653544fa86f958f0a1ef8fadb3d2d, canon Git LF 73d46b7b0aa570d5ea92f0375933668814d9ee5a4d4014d2958fb03329e6b7c8. Le lot hache ses trois entrées texte après normalisation CRLF→LF, pour garantir le rejeu sous les deux environnements.
- Les 17 mesures Blender du prototype [mobilier](MOBILIER_VARIANTES.md) controle_mobilier.json SHA-256 original Windows CRLF 348c2d308f3b9c14c3b806f77b2103ca496dd3042b8deeb56dd6959c506b281d ; copie fixture normalisée LF d390d03f9d545e8a08ebaebcd73e8a104480513d0d31f1deea6db5d350fd619c, valeurs numériques inchangées. On sélectionne les 12 silhouettes uniques mesurées, utilise leur boîte locale conservatrice arrondie au mm (et non une taille fictive), empreinte shape et rotations cardinales. Les changements de palette ne comptent pas. Le même témoin forme peut être réutilisé dans plusieurs pièces, donc la diversité comptée est celle des **ensembles de formes**, pas 200 nouveaux modèles. Aucun nouveau GLB n'est construit.

Les murs de cloison de 0,16 m s'alignent hors baies, portes de largeur locale 1,10 m. Le hall central conserve deux passages continus autour d'une cage de deux volées opposées, avec hauteur métrique par étage, hauteurs de marche <=0,19 m, giron 0,25 m, palier 1,25 m. La cage est un volume réservé, **non** un système d'escalier 3D certifié (appuis, trémies, garde et échappée devront être construits/vérifiés). Les niveaux ne sont reliés qu'en tant que graphe prévu, pas par simulation de marche verticale. Les pièces fermées rectangulaires ont leurs propres portes, réserves et meubles ; le hall possède deux meubles d'attente et de rangement, sans occuper la cage, corridor central ni passages transversaux. Le solveur Toolkit utilise ses candidats bornés et marge 0,18 m. Ensuite grille BFS horizontale 0,20 m avec empreinte joueur disque approximé conservativement par dilatation carrée des obstacles de 0,34 m ; présence d'un témoin de porte côté hall et pièce, palier accessible, d'un point de service dans la même pièce/passage pour chaque meuble. Ne prouve pas tous les contacts géométriques 3D, la vraie largeur de collision du joueur, la qualité des silhouettes en contexte, les angles de caméra ni le passage des étages.

## Itérations et résultat

| Version | Propositions | Rejets | Changement |
| --- | ---: | ---: | --- |
| v1 | 3/10 | 7 | portes arrière bloquées par cage, réserves sortant des pièces |
| v2 | 9/10 | 1 | hall élargi, réserves ajustées ; meuble trop grand E00103 |
| v3 | 9/10 | 1 | sélection de rangement plus compacte E00103 ; solveur borné encore en échec |
| v4 | 9/10 | 1 | partition simplifiée, lit inaccessible au placement dans E00103 |
| v5 | 10/10 | 0 | deux pièces par niveau du même E00103, sans réduire la coque/porte ; premiers graphes et témoins |
| v6/v7 | 10/10 | 0 | cinq programmes fonctionnels, halls meublés, témoin de station limité à la pièce concernée, comparaison du témoin fixe exécutée |

Aucun échec interprété comme impossibilité mathématique ; les trois premières contraintes étaient une combinaison trop restrictive du prototype. Les résultats détaillés sont dans outils/tests/layout_residentiel_001/resultat.json.

| Mesure (lot de 10 + témoin) | Proposition variée | Témoin fixe réel |
| --- | ---: | ---: |
| implantations 2D acceptées analytiquement | 10/10 | 10/10 |
| graphes normalisés (sans métrique, miroir, identité ou couleurs) | 10 | 2 |
| ensembles de mobilier de formes triangulées distinctes | 10 | 1 |
| niveaux / halls | 25 | 25 |
| pièces fonctionnelles | 72 | 50 |
| placements de mobilier | 200 | 160 |
| programmes assignés distincts | 10 | générique fixe |
| maisons réellement livrées en jeu | 0 | 0 |

315 baies nominales analysées, 72 portes de pièce, 200 positions témoin mobilier dont 50 dans les halls, 84 737 cellules accessibles cumulées. Les 10 propositions variées et le témoin fixe sont tous calculés, et non extrapolés : environ 3,9 s CPU sur le PC local, une première tentative du solveur par niveau réussie v7. Le temps inclut la grille et la comparaison, **pas** le temps des essais de conception v1–v6 ou de la production artistique. Aucune occupation GPU.

Limite majeure observée : le choix symétrique de cloisons alignées avec les baies avant/arrière réserve encore ~49,9–51,5 % de la largeur au hall. Ces halls peuvent être utiles à une guilde, mais sont disproportionnés pour une petite habitation ; même meublés, ils ne sont pas un parti final validé. La variation par nombre de pièces, usage et formes reste limitée à deux ailes et une cage. Prochaine recherche : corridors dissymétriques, cloison décalée en profondeur avant d'atteindre une baie, plans en L, alcôves, pièces traversantes ou en enfilade, étages décalés, trémies réellement mesurées. Pour logettes et Rue, créer un autre adaptateur métrique spécifique avant toute généralisation. Prévoir surfaces/volume, silhouettes et mobilier métier originaux, densité utile, éclairages, portes et seuils exacts. La méthode est destinée à proposer plusieurs candidats à l'artiste, pas à publier une gaine de coques monotones sur main.

![Schéma des dix implantations, rendu technique des plans seulement](../tests/layout_residentiel_001/diagnostic.svg)

## Reproduction et contrôle indépendant

Depuis un Agent Toolkit au commit épinglé (ou copie exacte du module), sans ouvrir Blender ou Godot :

~~~
$fixture = "outils/tests/layout_residentiel_001"
$semantic = "<toolkit>/tools/game-development/scene-3d/semantic_layout.py"
python -B outils/plateau/prototype_layout_residentiel_001.py --inventaire "$fixture/inventaire.csv" --mobilier "$fixture/controle_mobilier.json" --semantic-layout "$semantic" --sortie "<nouveau>/lot.json"
python -B outils/tests/test_prototype_layout_residentiel_001.py --semantic-layout "$semantic"
python -B outils/plateau/schema_layout_residentiel_001.py "<nouveau>/lot.json" "<nouveau>/diagnostic.svg"
~~~

6 tests passés : cinq catégories et diversité mesurée, audit indépendant des boîtes/baies/refends/graphes/portes et formes des 20 propositions, rejet d'un meuble déplacé hors coque, rejet d'une porte volontairement bouchée par un objet, rejet d'une coque/porte incompatible, rejeu déterministe aux octets JSON canoniques près hors temps écoulé. Le SVG est un schéma 2D de lecture des preuves, pas un rendu d'ambiance ni une capture en jeu.

Le prochain auteur reprend cette proposition **seulement** comme plan de travail initial : adapte l'architecture et crée tous les modèles 3D distinctifs, valide emprises réelles, poses, intersections, appuis, volées, chemin E et captures, fait examiner chaque maison indépendamment. Aucune modification du moteur, du registre ou des sources de maisons existantes n'est nécessaire pour cette expérience.
