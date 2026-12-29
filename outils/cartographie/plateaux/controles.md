# Contrôles de l’édition des plateaux · 29 décembre 2026

[Atlas](../../../docs/cartes/README.md) · [Méthode](../../../PROJECT_TOOLKIT.md) · [Précédent du 002](../../../docs/cartes/002-v1/fabrication/controles.md)

## Question et critères avant comparaison des lecteurs

Une carte complète conserve-t-elle les mêmes accès, les mêmes repères et le même terrain lorsqu’on passe du navigateur au relevé de quartier indépendant, y compris au bord du cercle ? Le témoin du départ est la [sortie de la tour du 002](../../../docs/cartes/002-v1/atelier.json) dans l’état `0f3b26a`. La largeur de travail des disques suit [le calcul des superficies](../../../donnees/superficies.csv) avec arrondi du rayon aux dix mètres pour garder un nœud central. Chaque étage possède son propre zéro.

- Exiger (1 320, 4 154) m à l’arrivée au 003 et le même aplomb pour les accès choisis entre deux dessins successifs. Une éventuelle transformation de repère doit être explicite et réversible. Pas de raccord fictif entre des étages non consécutifs.
- Refuser un point hors du disque, un identifiant répété, une lecture déplacée ou un appui sans source. Contrôler les passages retenus dans les fiches et les contraintes particulières du dessin. Les choix éditoriaux restent révisables.
- Vérifier que l’accès, les étapes et la destination se rejoignent sur le réseau 2D. Repérer les franchissements d’eau imprévus et les conflits de toiture sur les axes. Distinguer batellerie, passages souterrains et tabliers. La coupe du terrain ne vaut pas profil du plancher.
- Comparer les hauteurs compactées au R16, les points et les emprises aux CSV, les carrés de 100, 250 ou 500 m aux mêmes relevés de l’atelier. Vérifier les nœuds sans sol. Toute différence de valeur sur ces cadres est un échec.
- Ouvrir dans Chromium, hors connexion, sans fenêtre. Contrôler les accès directs, les changements d’étage, la recherche, les calques, le déplacement, les profils, la mesure et les exports. Relire le ZIP puis vérifier l’ouverture des fichiers transportés. Comparer les vues en grand et petit cadre.

Les résultats portent sur le dessin et la navigation. Les tests de la promenade Windows, les collisions et la reconnaissance à hauteur d’œil en 3D ne relèvent pas de ces cartes.
