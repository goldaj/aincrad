# AC-001-002 · Peut-on replacer tout le terrain 3D dans le repère du plan ?

**Archivé sans exécution le 27 décembre 2026.** La priorité va aux outils déjà employés pour les livrables demandés. Aucune mesure, aucune conclusion et aucune tâche active pour ce protocole.

**Plan fixé le 27 décembre 2026, avant fabrication et mesure du maillage complet.** Le [premier essai](../AC-001-001/rapport.md) vérifiait les relevés. Les tests de secteurs vérifiaient des découpes séparées. La question porte cette fois sur **un fichier glTF binaire couvrant le disque entier**, avec une seule surface texturée. Référence de conception de départ [4aba6ee](https://github.com/goldaj/aincrad/tree/4aba6eee4b990ebfc9586e129d3b962916c9271c/docs/cartes/001-v2).

## Décision de fabrication

Utiliser cette surface comme terrain nu à l’échelle de l’atlas si toutes les vérifications passent. Le dessin des toits, des ponts et des arbres sur la texture n’ajoute aucun volume physique. Les volumes locaux ont leur propre transformation. La question ne porte ni sur la justesse littéraire des hauteurs, ni sur celle des peintures, ni sur le confort d’un déplacement.

Le générateur JavaScript lit la grille condensée du lecteur. Un autre programme en Python relit les octets du GLB et le fichier de hauteurs R16, sans appeler les fonctions de géométrie du producteur. Faire tous les contrôles ci-dessous sur **chaque élément**, sans tirage aléatoire. Le nombre d’anomalies admises est **zéro** dans chaque catégorie.

1. Unité mètre, axes X est, Y haut, Z sud. Un seul objet maillé dans la scène et transformation identité. Les **785 349 nœuds valides** du R16 doivent être présents exactement une fois, aux positions horizontales de la grille de pas 10 m. Tolérance absolue **0,00001 m** sur la hauteur de ces nœuds. Les seuls sommets supplémentaires admis appartiennent au bord du disque. Aucune valeur non finie.
2. Chaque face a trois indices distincts valides, une aire horizontale strictement positive et une orientation vers le haut. Toute arête intérieure est partagée par deux faces parcourues en sens opposés. Les arêtes libres forment une seule boucle. Aucun sommet isolé ou double, aucun nœud de grille manquant, caractéristique d’Euler égale à 1. Chaque normale a une longueur de 1 à **0,00001** près et une composante verticale positive.
3. Chaque sommet du bord est à **0,001 m** au plus du cercle de rayon 5 000 m. Tous les sommets restent dans ce disque, à la même tolérance. L’erreur relative de l’aire projetée totale par rapport à πR² doit rester inférieure à **0,000002**. Cette enveloppe correspond à environ 157 m² sur 78,54 km². Elle permet les cordes courtes entre les intersections de la grille et du cercle.
4. Les deux coordonnées de texture correspondent à `(0,5 + X / 10 450, 0,5 + Z / 10 450)`. Après retour en mètres, tolérance absolue **0,001 m** par axe, nord en haut. Conserver l’image JPEG de l’étude. Le choix du multiplicateur vertical, de la caméra ou du coloriage dans le navigateur doit laisser le fichier téléchargé identique à celui produit hors navigateur.

Ces tolérances tiennent compte de l’écriture en nombres flottants de 32 bits. Elles n’expriment aucune précision de terrain réelle. Pour tester les comparateurs, décaler une hauteur de grille de 1 mm, déplacer la coordonnée de texture d’un mètre, inverser une face et rompre une boucle. Rejeter chaque témoin et préserver les originaux.

## Reproduction et arrêt

Versionner le code, la vue embarquée et les entrées de mesure avant de lancer le contrôle exhaustif. Enregistrer le manifeste et les empreintes des fichiers. Mesurer l’export hors navigateur et vérifier sa concordance avec le téléchargement de la visionneuse. Refaire la mesure depuis une extraction du dépôt sur le même poste. Conserver les synthèses agrégées. Pas d’inférence statistique sur des variantes ou des sources indépendantes.

Arrêter si un fichier requis manque, si les empreintes changent, si les contrôles négatifs échouent ou si la structure empêche le décompte. Conserver les résultats défavorables. Après correction, enregistrer une nouvelle exécution en laissant la précédente consultable.
