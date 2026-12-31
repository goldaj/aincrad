# Mobilier paramétrique métrique (candidat GOLD-R&D)

Composants originaux des recettes natives d'intérieur, sans adresse ou métier
canonique. Aucun registre modifié. Ce n'est pas un générateur de maisons terminées :
agencement, objets de métier, palette, composition et contrôles visuels restent à faire.

## Contrat et hypothèse

Hypothèse : une variation structurelle déterministe et vérifiable est plus utile
qu'une rotation ou une recoloration. Quatre familles, trois structures par famille :

| Famille | Structures |
|---|---|
| Rangement | étagère ouverte, commode à tiroirs, coffre |
| Table | tréteaux inclinés, pied central polygonal, établi à entretoise/tiroirs |
| Banc | dossier à barreaux, coffre-siège capitonné, tréteaux bas |
| Lit | montants, alcôve latérale, baldaquin à rideaux |

Les graines pilotent nombre de subdivisions, sections, proportions et assemblages;
dimensions en mètres, y vertical, façade +z. L'assemblage est statique,
pas d'ouverture interactive ni de simulation de menuiserie. Matériaux natifs,
aucune ressource externe ou musique.

~~~python
from mobilier_variantes import Meuble, Palette, placer, emprise, separe

s = Meuble("rangement", "commode", 1.75, .61, 1.26, 42017,
           Palette(ossature="60462e", panneau="b89165", sombre="443226"))
# d est un Interieur natif; angle selon sa convention, y = niveau de sol.
nom_mesh, boite = placer(d, s, -3.2, -2.0, y=0, angle=-1.57079632679)
~~~

`choisir(famille, largeur, profondeur, hauteur, graine, palette)` sélectionne
uniquement une structure admissible aux cotes. La recette peut imposer une variante.

`signature_structure` dépend des paramètres actifs, pas des teintes ni des
dimensions absolues. `signature_modele` inclut couleurs et dimensions. Le nom
de série est déterministe; la série est réutilisée seulement quand le modèle
complet est identique. Un échantillon de signatures distinctes n'est pas une
preuve de diversité exhaustive des maillages. Le test de triangles reste
obligatoire pour revendiquer une nouvelle silhouette. L'emprise en plan
`emprise(s,x,z,angle,marge)` est conservatrice et `separe` permet un contrôle
préalable. Elle n'intègre pas les obstacles existants d'une carte; la recette
doit les vérifier. La collision native est une boîte pleine, donc le joueur ne
traverse pas le dessous d'une table. Le banc de marche E reste nécessaire.
Ne pas placer près des seuils ni au débouché des escaliers.

## Expérience indépendante

Python : `python outils/tests/test_mobilier_variantes.py`

Blender : `blender --background --factory-startup --threads 1 --python-exit-code 1 --python outils/plateau/demo_mobilier_variantes.py -- SORTIE_NEUVE`

Utiliser le toolkit compatible, renseigné via AGENT_TOOLKIT, avec
`tools/game-development/scene-3d/interior_audit.py` et les primitives
`scene_assets.py` épinglées par le projet. Toujours donner un répertoire neuf,
extérieur au jeu. Les résultats incluent le .blend éditable, le GLB et
`controle_mobilier.json` (gabarits, empreintes de triangles et appuis).
Pour revoir les silhouettes dans un studio neutre CPU, exécuter le script Blender `preview_mobilier_variantes.py` avec le même répertoire en argument. La démo n'écrit pas de manifeste de portes. Le script enregistre uniquement
un identifiant de scène dans son propre processus.

Résultat de la troisième itération Blender 4.5.17 LTS, CPU 1 fil :
- 7 tests Python réussis; 17 cas synthétiques, 18 lots dont appuis, 6512 faces
  avant triangulation et 17120 triangles de mobilier.
- Vérification native des surfaces réussie.
- 17/17 gabarits GLB mesurés dans les limites (tolérance 1 cm) et contact y=0.
- 17 appuis natifs conservateurs; 12 variantes structurelles et quatre témoins
  de changement de graine produisent **16/16** signatures de triangles normalisées
  distinctes. Le 17e cas est un changement de palette de la table à tréteaux :
  son empreinte géométrique est identique, comme attendu.
- Une première prévisualisation studio CPU a révélé des plateaux supérieurs
  d'étagères coplanaires et des raccords de montants de lit. Deuxième itération :
  retrait du dernier rayon superposé, séparation des traverses/poteaux.
  La commode varie aussi désormais la proportion des cadres. Troisième itération : raccord du dossier latéral du lit en alcôve. Le rendu studio CPU de cette version finale (1160 × 900) a été examiné : les faces noires superposées observées auparavant ne sont plus visibles. Les meubles constituent des bases volontairement sobres, qui demandent un décor spécifique à chaque maison.

Un rejeu Blender indépendant a reproduit à l'octet près le GLB (SHA-256 a1b5c864584257f4200d7cd918ecc719ceaca27e43e8522d8ef6b62b46ed547c) et le JSON de contrôle (348c2d308f3b9c14c3b806f77b2103ca496dd3042b8deeb56dd6959c506b281d).

Ce contrôle est un témoin géométrique, pas une validation du rendu Godot,
de toutes les combinaisons extrêmes ni de l'accessibilité de milliers de
maisons. Il faut conserver une sélection de captures non retouchées en jeu
et examiner chaque intérieur terminé avant intégration.
