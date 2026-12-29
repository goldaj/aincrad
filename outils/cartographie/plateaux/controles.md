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

## Vérifications obtenues sur les dessins

Le contrôle indépendant de la version des dessins intégrant les vues privées par lien, commit `c047c71`, a donné les résultats suivants. Les nombres du lecteur commun incluent les 13 repères de l’étude 058. Les cartes 001 et 002 restent à part.

| Objet du test | Observation |
|---|---|
| 32 nouvelles éditions | 31 retenues, environ 1 322 km² arrondis au dessin, et 1 hors série. Les 701 repères de la sélection donnent 714 avec le hors série. |
| Attribution principale | 410 motifs des œuvres, 31 apports de lecteurs, 273 propositions de projet. Aucun appui du 058 ne le fait figurer parmi les 410. |
| Sol et emprises | 13 449 120 nœuds de sol, 3 721 768 nœuds sans sol. Valeurs identiques sur les trois sorties, vérification des CRC du PNG et du niveau zéro. Les 20 080 emprises concordent avec les CSV. |
| Relevé de quartier | 970 carrés comparés entre JavaScript et Python, dont les bords du disque. Égalité des lieux, formes et 402 171 altitudes extraites. L’essai de 250 m à Rovia donne un repère et 37 emprises. |
| Réseau | 324 voies, 94 franchissements enregistrés et 351 itinéraires en comptant les traversées composées. Les 8 326 couples distincts de repères du même étage donnent les mêmes distances dans les deux calculs, à 0,00001 m près. |
| Eau | 16 voies de navigation ou de nage. Échantillon au plus tous les mètres. Au-delà des 12 premiers et derniers mètres de chaque segment de voie, aucune remontée du terrain au-dessus de 2,5 m de cote locale. |
| Lecteur intégral | Chromium 161.0.8219.4 en mode hors connexion. 714 repères centrés, 351 profils menés à leur extrémité, 661 appuis, 128 haltes, 54 dessins et 287 attaches. Les 30 plans intérieurs des deux tours et leurs sorties sont accessibles. |
| Sorties et cadres | 12 téléchargements vérifiés et 46 contrôles de format, dont le tactile simulé et des fenêtres de 320 × 568 à 1 400 × 884. Aucun chargement HTTP lors du parcours. Les deux lecteurs antérieurs s’ouvrent dans une copie complète. |
| Vues d’origine | Les 174 liens de 90 lieux de 18 étages existent aux révisions indiquées dans les fiches. Le contrôle a lu le type des objets du dépôt privé local aux chemins attendus. Le navigateur a vérifié la cible et la légende de chaque lien hors ligne. L’accès depuis un compte donné n’est pas évalué. |

### Défauts rencontrés et corrections

- Au premier essai hors connexion, l’export du canevas échouait après le chargement direct de certaines images locales. Le ciel et les fonds passent maintenant par les données locales du lecteur. Les trois PNG de carte obtenus par les commandes du lecteur font 4 096 px de large et ont des contenus distincts.
- Le nom `sources` désignait à la fois un onglet et un lieu sur les 003 et 020. L’adresse explicite `lieu:sources` rend les deux fonctions accessibles indépendamment. Le parcours des repères identifie la cible après chaque ouverture.
- Des axes de chaussée heurtaient des emprises. Déplacement des toitures ou du jalon devant la porte, puis vérification avec une marge de chaque côté égale à la moitié de la largeur. [Le contrôle](axes.cjs) traite les obstacles bâtis enregistrés. Il exclut les éléments ponctuels de décoration, les tours desservies, les passages variables, souterrains et nautiques. Les couches répétées d’une projection 2D ne permettent pas de conclure à l’accessibilité d’un volume.
- Le premier tracé de navigation enjambait de la terre au 004. Les bras communs et la sortie de l’îlot sont maintenant continus. Pour la passe de 3 m, les quatre sommets de chaque cellule traversée ont été ramenés au niveau d’eau. Le vecteur donne la largeur réelle du dessin. Au 061 la barque vire seulement après avoir quitté le quai.
- Les accès superposés du 005 n’étaient pas tous les deux sur la circonférence du fût. Leur écart au rayon de projet de 15,24 m est maintenant inférieur à 1 cm. La corde de la demi-enceinte rejoint les deux bords du disque à la même tolérance. Ce test porte sur la construction du dessin, sans gain de précision documentaire.
- La lecture d’un nom de fichier privé accentué du 075 a signalé un faux lien manquant. Décoder l’adresse avant de contrôler la forme du nom permet de conserver le caractère accentué et l’URL exacte de la fiche.

Les essais particuliers incluent les trois troncs et les dix-neuf tentes du camp sud du 003, le pont de Suribus, les trois franchissements du 007, les deux ponts du 008, la demi-rive du 022, les roues du 048, les quatre axes du 050 et la montée de 5 km au 055. Les visées du 055 et du 072 utilisent le relief du projet. Les tests de la vue éclatée vérifient aussi la conservation de la géométrie des premières tours.

## Livre de 100 pages

Les deux sorties conservent 100 titres retrouvés par extraction, 100 signets ordonnés et **612 liens internes**, dont quatre cibles graphiques dans chaque sens pour la porte des 004 et 007. Les 35 liens Web visent les fiches publiques et les cartes. Seules la couverture et les 34 pages de disque ont des images de définition différente. Une comparaison des deux rendus PDFium à 0,49 pixel par point donne 65 pages identiques, dont toutes les pages vectorielles de détail. Le plus grand écart moyen absolu des canaux est de 1,765 sur 255 sur la couverture. Relecture des 100 vignettes dans Poppler et inspection agrandie des deux portes, des galeries de la tour circulaire, de la chambre étoilée et des cartes d’ensemble.

Ces vérifications ne remplacent ni un tirage sur papier ni un contrôle sur appareil tactile réel. Les différences de polices et d’anticrénelage entre navigateurs, les accès aux exemplaires privés et la validation de la reconstruction par le propriétaire restent à apprécier. Les mesures de projet, les altitudes et les trajets ne certifient pas la marche dans un moteur de jeu.
