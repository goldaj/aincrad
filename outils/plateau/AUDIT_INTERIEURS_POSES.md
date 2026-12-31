# Contrôle des poses de série d'un intérieur

## Pourquoi un adaptateur Aincrad ?

Le GLB stocke une géométrie locale par série. Les poses sont dans le JSON
`aincrad.interieur/1` et sont instanciées au moment du chargement Godot.
Un contrôle sur les maillages locaux centrés ne valide donc pas leurs
positions réelles. Ce diagnostic est indépendant de Blender et de Godot :
il applique `Basis(Vector3.UP,-angle)` dans le repère du jeu, puis (x,y,z).
Il délègue le calcul des triangles strictement non coplanaires et le BVH
à `mesh_intersections.py` de l'Agent Toolkit. Requiert la version contenant
ce module. Le reste du toolkit n'est pas modifié.

Les fixtures testent les rotations 0/±90/180°, translation de niveau,
changement de repère commun, positifs/négatifs, contacts coplanaires,
deux instances du même maillage, et exceptions motivées. Elles n'exigent
aucun asset protégé ni Blender.

## Commande

~~~
python outils/plateau/audit_interieurs_poses.py CHEMIN.glb PLAN.json CONTRAT.json --toolkit CHEMIN_TOOLKIT --report RAPPORT.json
python outils/tests/test_audit_interieurs_poses.py
~~~

`--toolkit` peut être remplacé par AGENT_TOOLKIT (obligatoire pour les tests).
Exemple `audit_interieurs_poses.example.json` : contract E00026 avec lots
de structure explicitement sélectionnés. Adapter les noms au GLB réel
de chaque maison. Sélectionner la structure utile ou les meubles hérités
d'un lot non instancié. L'outil audite toutes les poses retenues contre cette
structure et toutes les paires de poses distinctes (y compris d'une même
série). Il n'audite pas les paires entre deux lots statiques ; le module
toolkit couvre ces paires. Le sol, la coque et les appuis ne sont pas
implicitement autorisés ni contrôlés : la liste de maillages sélectionnés
définit le périmètre et est inscrite dans le rapport.

- `origin` optionnel : origine commune [x,y,z] appliquée aux poses et
  aux maillages statiques, utile en test d'invariance ou pour les coordonnées
  monde ; valeur par défaut [0,0,0] dans la carte indépendante.
- `exclude_series` : motifs préfixe et raison, exacts et explicites; par
  exemple des fenêtres scellées/lanternes fixées à la charpente qui
  nécessitent une autre revue. Préfixe inconnu ou raisons contradictoires échouent.
- `allowed` facultatif : exceptions ciblées sur deux occurrences identifiables
  (nom statique ou nom de maillage + #index de pose dans le plan), région AABB
  en coordonnées de l'audit (origine comprise) et raison non vide. Tous les
  points d'une traversée doivent appartenir à des régions explicitement
  autorisées de cette paire. Ne pas ajouter de dérogation pour une anomalie
  visuelle sans examen.

~~~json
{"pair":["SerieObjet_0#2","Pans_0"],
 "region":[[4.9,1.3,-1.2],[5.1,1.4,-1.0]],
 "reason":"Tenon d'ancrage dans le support, contrôlé visuellement"}
~~~

Code retour 1 : traversées strictes non expliquées. 0 : aucune dans ce
périmètre ; 2 : contrat invalide, dépendance ou fichier manquant. Les
résultats comprennent SHA-256 GLB/plan/contrat, nombre de poses, paires de
boîtes recouvrantes, traversées non expliquées et autorisées, et de petits
échantillons de points. N'utiliser que des sorties temporaires en dehors du
jeu, conserver les résultats de QA dans le dossier documentaire de travail.

## Comparaison de référence

Fixture réelle E00026 :
- itération 2 : 45 poses utiles, 127 couples AABB structure, 2285 traversées
  strictes ; 10 couples AABB entre instances, 114 traversées ;
- itération 3 : 45 poses utiles, 127 couples AABB structure, zéro traversée
  stricte ; aucun couple AABB entre instances, zéro traversée.
  Les corrections ont déplacé une étagère et resserré/rehaussé les cartes
  murales, puis espacé et légèrement relevé les rouleaux.
Les fenêtres et suspensions sont explicitement exclues pour leur montage,
les contacts avec le sol ne sont pas inclus dans le contrat. La différence
a été reproduite avec l'adaptateur sans modification des fichiers de jeu.

Le contrôle est un diagnostic strict non coplanaire ; il ne valide ni
l'interpénétration d'un volume complètement contenu, ni les contacts
coplanaires, ni les maillages internes, ni les collisions physiques
(appuis conservateurs), ni l'accessibilité de la carte. Ne jamais présenter
un résultat zéro comme une certification complète. Les tests de parcours
et les captures réelles restent obligatoires.
