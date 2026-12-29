# Contrôles de l’édition des plateaux · 29 décembre 2026

[Atlas](../../../docs/cartes/README.md) · [Méthode](../../../PROJECT_TOOLKIT.md) · [Précédent du 002](../../../docs/cartes/002-v1/fabrication/controles.md)

## Question et critères avant comparaison des lecteurs

Une carte complète conserve-t-elle les mêmes accès, les mêmes repères et le même terrain lorsqu’on passe du navigateur au relevé de quartier indépendant, y compris au bord du cercle ? Le témoin du départ est la [sortie de la tour du 002](../../../docs/cartes/002-v1/atelier.json) dans l’état `0f3b26a`. La largeur de travail des disques suit [le calcul des superficies](../../../donnees/superficies.csv) avec arrondi du rayon aux dix mètres pour garder un nœud central. Chaque étage possède son propre zéro.

- Partir des 100 fiches et contrôler l’ensemble des cartes disponibles au regard du seuil choisi pour cette édition. Relever les rangs à réexaminer en cas de changement. Pour le 058, maintenir le hors série et la qualification des quatre côtés des deux raccords d’étude.
- Exiger (1 320, 4 154) m à l’arrivée au 003 et le même aplomb pour les accès choisis entre deux dessins successifs. Une éventuelle transformation de repère doit être explicite et réversible. Pas de raccord fictif entre des étages non consécutifs.
- Refuser un point hors du disque, un identifiant répété, une lecture déplacée ou un appui sans source. Contrôler les passages retenus dans les fiches et les contraintes particulières du dessin. Les choix éditoriaux restent révisables.
- Vérifier que l’accès, les étapes et la destination se rejoignent sur le réseau 2D. Repérer les franchissements d’eau imprévus et les conflits de toiture sur les axes. Distinguer batellerie, passages souterrains et tabliers. La coupe du terrain ne vaut pas profil du plancher.
- Comparer les hauteurs compactées au R16, les points et les emprises aux CSV, les carrés de 100, 250 ou 500 m aux mêmes relevés de l’atelier. Vérifier les nœuds sans sol. Toute différence de valeur sur ces cadres est un échec.
- Ouvrir dans Chromium, hors connexion, sans fenêtre. Contrôler les accès directs, les changements d’étage, la recherche, les calques, le déplacement, les profils, la mesure et les exports. Relire le ZIP puis vérifier l’ouverture des fichiers transportés. Comparer les vues en grand et petit cadre.

Les résultats portent sur le dessin et la navigation. Les tests de la promenade Windows, les collisions et la reconnaissance à hauteur d’œil en 3D ne relèvent pas de ces cartes.

## Vérifications obtenues sur les dessins

Les contrôles ont été repris après l’ajout des vues privées par lien et le redessin des quais et des quartiers. Les nombres du lecteur commun incluent les 13 repères de l’étude 058. Les cartes 001 et 002 restent à part.

| Objet du test | Observation |
|---|---|
| Sélection | Les 100 fiches et les 41 schémas documentaires référencés sont présents. 34 candidats à E ≥ 50 %, dont les deux premières cartes et le 058 écarté de la géographie de référence. Les 010, 036, 065 et 066 ont seulement des indications locales. Les 62 autres rangs n’ont pas de décor retenu. |
| 32 nouvelles éditions | 31 retenues, environ 1 322 km² arrondis au dessin, et 1 hors série. Les 701 repères de la sélection donnent 714 avec le hors série. |
| Attribution principale | 410 motifs des œuvres, 31 apports de lecteurs, 273 propositions de projet. Aucun appui du 058 ne le fait figurer parmi les 410. |
| Sol et emprises | 13 449 120 nœuds de sol, 3 721 768 nœuds sans sol. Valeurs identiques sur les trois sorties, vérification des CRC du PNG et du niveau zéro. Les 24 061 emprises concordent avec les CSV. |
| Assises | 21 895 empreintes de volumes comparées, y compris les troncs et les tentes. Aucun contact avec recouvrement en plan entre ces contours. Les 28 centres ou bords touchant le niveau de l’eau correspondent au chantier naval, aux deux ensembles de radeaux du 004 et à la plateforme de Harin du 007. |
| Relevé de quartier | 970 carrés comparés entre JavaScript et Python, dont les bords du disque. Égalité des lieux, formes et 402 195 altitudes extraites. L’essai de 250 m à Rovia donne un repère et 51 emprises. |
| Réseau | 329 voies, 94 franchissements enregistrés et 356 itinéraires en comptant les traversées composées. Les 8 326 couples distincts de repères du même étage donnent les mêmes distances dans les deux calculs, à 0,00001 m près. |
| Coupes en parcours | 96 tabliers identifiés sur les axes, 94 sur l’eau et deux sur le fossé sec du 100. Les 5 281,54 m projetés au total sont comptés avant la composition des parcours. La suite des modes, la fin de la coupe et l’inversion des transitions ont été contrôlées pour chaque couple du réseau. |
| Rues de quartier | 3 646 tronçons, soit environ 535,09 km de tracés et 73 petites passerelles. Le contrôle distinct du réseau principal relève 576 060 échantillons. Les rues locales ne créent aucun raccourci dans le calcul des itinéraires. |
| Eau | 18 voies de navigation ou de nage. Échantillon au plus tous les mètres. Au-delà des 12 premiers et derniers mètres de chaque segment de voie, aucune remontée du terrain au-dessus de 2,5 m de cote locale. |
| Lecteur intégral | Chromium 161.0.8219.4 en mode hors connexion. 714 repères centrés, 356 profils menés à leur extrémité, 661 appuis, 128 haltes, 54 dessins et 293 attaches. Les 30 plans intérieurs des deux tours et leurs sorties sont accessibles. |
| Sorties et cadres | 12 téléchargements vérifiés et 48 contrôles de format, dont le tactile simulé et des fenêtres de 320 × 568 à 1 400 × 884. Aucun chargement HTTP lors du parcours. Les deux lecteurs antérieurs s’ouvrent dans une copie complète. Leurs 251 entrées, y compris les deux vues générales, donnent une fiche et le titre attendu pour chaque lieu. Contrôle depuis le 075 des recherches de Horunka et d’Urbus en japonais et retour par la loupe. |
| Composition des 54 planches | Les 2 098 textes sont vérifiés dans la police du lecteur puis dans Arial. Contrôle du cadre des textes, des distances entre les pastilles, de la marge des cartouches et des recouvrements entre légendes et numéros. |
| Vues d’origine | Les 195 liens de 94 lieux de 19 étages, soit 193 images distinctes, existent aux révisions indiquées dans les fiches. Le contrôle a lu le type des objets du dépôt privé local aux chemins attendus. Le navigateur a vérifié la cible et la légende de chaque lien hors ligne. L’accès depuis un compte donné n’est pas évalué. |

### Livraison et reprise

Le lot de dessin `fcb9b51` de `cartes/003-100` a été confronté à `main` au commit `4cbccc8` puis réuni dans `7d3b835`. Les sources de cette édition sont arrêtées à cet état. Les deux parents de la fusion finale indiquent la cible effective et le lot comprenant l’archive. Les [dépendances et la fabrication](README.md#reproduire-une-édition) concernent la reproduction. Le lecteur décompressé demande uniquement un navigateur.

Les fichiers partagés sont les guides du dépôt et des cartes, le journal, les fiches des étages concernés, leurs schémas et la vue éclatée de l’atelier (`outils/atelier/eclate.py`, `outils/vues/eclate.js`, `outils/tests/test_eclate.py`). Les 26 tests de l’atelier et le contrôle de 4 307 liens locaux dans 133 documents passent sur la version réunie. Les deux premières éditions et la promenade 3D conservent leurs fichiers de dessin.

| Archive | Contrôle du contenu extrait |
|---|---|
| Intégrale locale, 188 593 846 octets | 214 fichiers relus à l’octet près. Parcours intégral hors connexion reproduit avec les résultats du tableau, y compris les 251 entrées des deux premiers lecteurs. |
| [Nouvelles cartes](../../../docs/cartes/Aincrad-Cartes.zip), 99 613 707 octets | 211 fichiers vérifiés. Les 210 communs et le corps du sommaire correspondent à l’intégrale. Le drapeau du ZIP oriente vers les anciennes éditions séparées. Ouverture des 32 cartes et de leurs illustrations hors ligne, recherche par numéro et par les noms japonais d’Horunka et d’Urbus. |

### Défauts rencontrés et corrections

- Au premier essai hors connexion, l’export du canevas échouait après le chargement direct de certaines images locales. Le ciel et les fonds passent maintenant par les données locales du lecteur. Les trois PNG de carte obtenus par les commandes du lecteur font 4 096 px de large et ont des contenus distincts.
- Le nom `sources` désignait à la fois un onglet et un lieu sur les 003 et 020. L’adresse explicite `lieu:sources` rend les deux fonctions accessibles indépendamment. Le parcours des repères identifie la cible après chaque ouverture.
- Des axes de chaussée heurtaient des emprises. Déplacement des toitures ou du jalon devant la porte, puis vérification avec une marge de chaque côté égale à la moitié de la largeur. [Le contrôle](axes.cjs) traite les obstacles bâtis enregistrés. Il exclut les éléments ponctuels de décoration, les tours desservies, les passages variables, souterrains et nautiques. Les couches répétées d’une projection 2D ne permettent pas de conclure à l’accessibilité d’un volume.
- Le contrôle étendu aux rues secondaires identifiait 33 emprises en conflit sur 13 étages. Leur découpe utilise désormais les contours des façades et les rives. Le second contrôle ne trouve plus de conflit de ce type. La lecture rapprochée a aussi conduit à distinguer les accès par pont et en gondole des seize îlots de Rovia, les façades du grand pont couvert de Suribus et les quatre axes marchands d’Algade.
- Deux étals au sud de Zumfut mordaient sur les arbres. Leur décalage d’environ 3 m vers l’extérieur laisse le passage. Le [contrôle des assises](verifier.cjs) compare les disques et les rectangles orientés. Les arbres ordinaires, statues, portails, puits, horloges, fontaines, bornes et piliers en sont exclus.
- Le premier sondage de l’assise signalait 110 fortes variations de terrain. Le dessin applique désormais des paliers locaux aux camps, au hameau des claies et aux bâtiments isolés, puis des raccords plus longs autour des deux hauteurs royales des 009 et 061. Au 022, le chalet repris est l’abri des charpentiers au nord-est. La maison de la clairière conserve sa cote de 28 m. Après reprise, aucun écart supérieur au plus grand de 3 m ou 22 % de la diagonale de l’emprise rectangulaire. Ce seuil de relecture repère une différence de l’ordre d’un niveau pour les petites maisons et tient compte de la taille des grands volumes. La comparaison échantillonne le centre et les angles ou seize points du cercle. Le résultat indique où examiner le sol. Il ne valide ni une pente de rue ni des fondations.
- Le premier tracé de navigation enjambait de la terre au 004. Les bras communs et la sortie de l’îlot sont maintenant continus. Pour la passe de 3 m, les quatre sommets de chaque cellule traversée ont été ramenés au niveau d’eau. Le vecteur donne la largeur réelle du dessin. Au 061 la barque vire seulement après avoir quitté le quai.
- Les accès superposés du 005 n’étaient pas tous les deux sur la circonférence du fût. Leur écart au rayon de projet de 15,24 m est maintenant inférieur à 1 cm. La corde de la demi-enceinte rejoint les deux bords du disque à la même tolérance. Ce test porte sur la construction du dessin, sans gain de précision documentaire.
- Le premier dessin du 100 laissait les jardins lointains séparés des axes et faisait se chevaucher deux toits de galerie aux angles. Les trois parcours de jardins, les douze galeries et les deux grands volumes figurent dans les relevés. La flèche est inscrite dans un cercle d’emprise. Le contrôle arrête la dernière montée sur le parvis, à 8 m de ce cercle. Les deux ponts du fossé rejoignent les rives. Le repère de la coupure est maintenant au fond du fossé. La silhouette d’AJ14 à 19 min 10 a servi à la nouvelle élévation.
- Le troisième numéro du détail de Stachion masquait le chiffre 7. Le cadre de la dalle et le numéro sont séparés. Le premier repère de la coupe d’Ozmalt est déporté avec une ligne de rappel pour laisser la cote de 50 m lisible. Le cartouche de l’étude 058 s’élargit pour recevoir les capitales, y compris dans la police de repli.
- Les voies variables partageaient une note propre au 035. Le 007 signale maintenant les pierres mouvantes de Harin. Le 035 conserve l’avertissement sur les portes. La bande de la coupe suit les segments du tracé et le symbole de position distingue la navigation de la marche.
- La lecture d’un nom de fichier privé accentué du 075 a signalé un faux lien manquant. Décoder l’adresse avant de contrôler la forme du nom permet de conserver le caractère accentué et l’URL exacte de la fiche.

La commande **Parcourir** déplace le centre de la carte et la coupe sur le même tracé. Essai sur le tour de Rovia avec pause, saut à l’étape du théâtre et retour au départ. Un essai continu à allure ×4 a retrouvé le quai à (1 040, −2 920) m en fin de boucle. Deux autres essais ont suivi le calcul d’itinéraire du 022 à 390 × 844 et le grand axe du 050 à 320 × 568. Les allures restent des vitesses de lecture. Les distances concernent le plan.

Les essais particuliers incluent les trois troncs et les dix-neuf tentes du camp sud du 003, le pont de Suribus, les trois franchissements du 007, les deux ponts du 008, la demi-rive du 022, les roues du 048, les quatre axes du 050 et la montée de 5 km au 055. Les visées du 055 et du 072 utilisent le relief du projet. Les tests de la vue éclatée vérifient aussi la conservation de la géométrie des premières tours.

## Livre de 100 pages

Les deux sorties conservent 100 titres retrouvés par extraction, 100 signets ordonnés et **616 liens internes**, dont quatre cibles graphiques dans chaque sens pour la porte des 004 et 007. Les 35 liens Web visent les fiches publiques et les cartes. Seules la couverture et les 34 pages de disque ont des images de définition différente. Une comparaison des deux rendus PDFium à 0,49 pixel par point donne 65 pages identiques, dont toutes les pages vectorielles de détail. Le plus grand écart moyen absolu des canaux est de 1,765 sur 255 sur la couverture. Relecture des 100 vignettes dans Poppler et inspection agrandie des deux portes, des galeries de la tour circulaire, de la chambre étoilée et des cartes d’ensemble.

Ces vérifications ne remplacent ni un tirage sur papier ni un contrôle sur appareil tactile réel. Les différences de polices et d’anticrénelage entre navigateurs, les accès aux exemplaires privés et la validation de la reconstruction par le propriétaire restent à apprécier. Les mesures de projet, les altitudes et les trajets ne certifient pas la marche dans un moteur de jeu.
