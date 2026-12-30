# Contrôles de l’édition des plateaux

[Atlas](../../../docs/cartes/README.md) · [Méthode](../../../PROJECT_TOOLKIT.md) · [Précédent du 002](../../../docs/cartes/002-v1/fabrication/controles.md)

## Cent plateaux · 30 décembre 2026

**Décision à éprouver.** Compléter les 37 disques antérieurs sans confondre la réussite d’une traversée avec la connaissance du premier SAO. Les 62 rangs sans implantation retenue reçoivent une création. Le [058 V2](../../../docs/cartes/058-v2/README.md) ferme la seule lacune restante. La [V1](../../../docs/cartes/058-v1/README.md), dessin de l’ancienne attribution, reste en archive avec ses propres identifiants. Le lecteur ne peut pas la proposer comme étape de la montée. Les 63 créations ne modifient aucun score du dépouillement.

Pour accepter un disque, confronter le tracé du lecteur aux emprises, aux lignes d’eau, aux paliers et aux trois fichiers de relief. Vérifier les aplombs, toutes les paires de lieux, les textes des planches, les renvois et les exports. La qualité d’une découverte se juge aussi au dessin et dans les quatre haltes. Une intersection calculée en plan ne vaut pas une ligne de vue éprouvée en volume.

| Périmètre | Vérification |
|---|---|
| 63 créations | 855 repères dont 695 inventions, 126 extrapolations et 34 emprunts locaux à des lecteurs. Aucun point classé comme motif du premier SAO. 389 itinéraires et 63 dessins de détail. |
| Lumière | 40 instants du nuancier pour 63 partis de couleur. 252 scènes originales en 63 planches de quatre images. Les données de cadrage accompagnent chaque disque. |
| 003 à 100 | 98 disques actifs, 1 654 repères, 774 tracés, 37 350 emprises et 141 ponts répertoriés. Les 001 et 002 gardent leurs propres relevés. |
| Itinéraires et cotes | 14 820 paires de lieux vérifiées, 2 438 cadres de quartier et 1 172 740 altitudes comparées. Le cumul de tous les tronçons mélangerait des parcours qui se recouvrent. |
| Édition technique | Les 27 tests de l’atelier passent. Les contrôles de planche comparent les cadres et les textes dans la police principale et avec Arial. |
| Fiches | `notices.py --creations --verifier` contrôle les 254 documents de l’édition ciblée. Les signatures des registres antérieurs retouchés à la main ne sont pas recalculées en bloc. |

### Traversées et limites

- Sur le [038](../../../docs/cartes/038-v1/README.md), les cent emprises des colombiers sont distinctes et dégagent les chemins. La première sortie du dessin a révélé une couleur de coupole passée comme une simple chaîne au lieu d’une palette. Le tirage du disque réussit après correction.
- Le [076](../../../docs/cartes/076-v1/README.md) donne trois débouchés au bassin. Les trois traversées mesurent environ 59,44, 69,61 et 70,64 m. Une halte peinte peut n’en cadrer que deux. Au 079, le redessin du bief laisse quatre tabliers courts. Les franchissements des 085 et 088 ont aussi été raccourcis.
- Au [089](../../../docs/cartes/089-v1/README.md) les deux eaux conservent chacune leur lit. Au [092](../../../docs/cartes/092-v1/README.md), la rue descend sur trois tours avec quatre raccourcis. Le profil de la rue et les chemins de traverse se relisent séparément.
- Au [098](../../../docs/cartes/098-v1/README.md), depuis l’avenue, la projection horizontale de la dernière porte est comprise dans celle de la porte large. Les trois intervalles sont disjoints depuis la dalle latérale. La largeur de la trouée et la hauteur du bandeau demeurent des choix de conception à contrôler à hauteur d’œil. Le [099](../../../docs/cartes/099-v1/README.md) rejoint l’entrée du [100](../../../docs/cartes/100-v1/README.md) au sud de la dernière couronne.

### Lecture hors connexion

| Sortie | Octets | Contenu |
|---|---:|---|
| [003 à 024](../../../docs/cartes/Aincrad-Cartes.zip) | 82 085 038 | 153 fichiers, dont les deux éclatés de tours. |
| [025 à 054](../../../docs/cartes/Aincrad-Cartes-025-054.zip) | 91 129 064 | 199 fichiers. |
| [055 à 100](../../../docs/cartes/Aincrad-Cartes-055-100.zip) | 93 953 986 | 301 fichiers, y compris les deux études du 058. |
| Intégrale locale | 365 410 845 | 618 fichiers avec les deux lecteurs antérieurs. |
| [Livre de lecture](../../../docs/cartes/Aincrad.pdf) | 102 533 041 | Fonds de 1 480 px. |
| Livre local | 329 297 460 | Fonds de 2 816 px, A3 paysage. |

Les quatre archives passent la relecture du contenu et des CRC. Le contrôle séparé `--tome` relit 40 232 587 valeurs du relief, archive comprise. Il ouvre les deux extrémités de chaque volume et une création intermédiaire sur les deux formats. Il vérifie la liste de destinations, les boutons des volumes et la fin du voyage. Au troisième volume, les deux visites du 058 contrôlent aussi le retour de la V1 à la V2.

Dans la copie locale intégrale, Chromium 161.0.8219.4 en mode hors connexion ouvre les 1 654 repères du lecteur commun et les 251 entrées du 001 et du 002. Les visites passent par 392 haltes, 811 profils incluant les circuits composés, 830 fiches d’appui, les 30 niveaux, les 128 planches, leurs 603 renvois numérotés et leurs 4 386 libellés. Les contrôles portent aussi sur 122 configurations de vue, 12 téléchargements et les 195 renvois à des images privées. Ils comparent les adresses sans télécharger ces images.

Les deux résolutions du livre ont **308 pages**. Les trois accès aux cent cartes passent par le sommaire de la page 2, la silhouette de la page 3 et les vues des pages 4 à 7. Les 128 dessins et les 30 niveaux de tours sont vectoriels. Le montage contrôle 1 529 libellés, les signatures en graphie d’origine, les 308 titres et signets, 2 544 liens internes et 229 liens vers le dépôt. Le premier montage a signalé les caractères manquants de plusieurs signatures, puis la limite de profondeur lors du clonage de l’arborescence. Yu Gothic Medium couvre les caractères concernés. Le relèvement de la limite est réservé à cet appel. Les liens des trois suggestions de la page 3 sont vérifiés en plus de ceux de la silhouette.

**Livraison de la branche `cartes/cent-plateaux`.** Le chantier part de `0b6c56f`. Les dessins sont dans `8604e18`, `fe75ff3`, `db25be7` et `562aa0f`, les détails dans `7120a18`, les notices dans `ad8bdcc` et les tirages dans `e8bcba4`. La reprise des autres travaux documentaires conserve leurs paragraphes. La cible et le sommet livré sont les deux parents du commit d’intégration. Les fichiers communs sont les fiches d’étage, les guides de carte, le sommaire, le lecteur, l’atelier et le journal. Aucune dépendance au chantier de décor des autres agents.

Le contrôle des 340 documents de cette édition a vérifié 9 699 renvois locaux dont 29 vers l’archive. Il contrôle les destinations internes, les ancres et la correspondance avec les identifiants des plans. Les 469 liens externes sont recensés. Ce décompte ne vaut pas contrôle de disponibilité des sites tiers.

Les contrôles portent sur les cartes et leurs lecteurs. Le passage en 3D, la reconnaissance depuis les points d’intérêt et la validation artistique du propriétaire restent à faire. La promenade et ses fichiers de sauvegarde sont inchangés.

## Quatre cartes libres du 30 décembre 2026

> **Lecture des essais précédents.** À partir de cette section, les nombres, exclusions et tailles désignent la livraison de l’époque. Les liens de téléchargement courants desservent les nouvelles éditions. Le dépôt conserve les [sorties des quatre cartes libres](https://github.com/goldaj/aincrad/tree/0b6c56f/docs/cartes) dans l’historique.

Le 29 décembre, le seuil de sélection laissait de côté quatre plateaux avec un indice local. La commande du lendemain permet de dessiner le disque entier dès qu’un tel indice subsiste. Les [100 fiches](../../../donnees/etages.csv) et les éditions du lecteur ont été croisées avant le tracé. Les 010 et 036 ont un indice de connaissance K de 5 %, les 065 et 066 de 15 %. Les 62 autres rangs sans décor exploitable restent vides. Les scores du relevé ne changent pas. Le 058 reste une étude séparée.

| Contrôle | Résultat pour les quatre nouveaux disques |
|---|---|
| Étendue | 145,15 km² cumulés, d’après les rayons arrondis des dessins. Chaque disque rejoint sa limite. Les 010 et 036 rejoignent les tours du 009 et du 035. La tour du 010 correspond au départ du 011. Le puits du 065 et la sortie du 066 ont les mêmes coordonnées en plan. |
| Provenance | Sur 98 repères, 6 reprennent un motif de l’œuvre, 2 une idée de lecteur, 15 sont extrapolés et 75 entièrement inventés. Le motif commun du vieux château est compté une fois sur chacun des deux plans. Les 6 repères ne valent donc pas 6 témoignages indépendants. Les positions et les paysages restent proposés. |
| Extraits | 130 cadres indépendants, 50 898 altitudes et 2 050 emprises. Au 036, le test de l’atelier retrouve les quatre provenances dans les relevés de la place, des maisons, de la lisière et des orgues. Il vérifie qu’un élément inventé ne reçoit ni passage, ni cote documentaire, ni signature de lecteur. |
| Chemins | 64 voies et 73 itinéraires avec les parcours composés. Les deux calculs retrouvent les mêmes distances pour les 1 152 paires de lieux. 39 837 échantillons des axes, 7 tabliers et 107 rues locales, soit 36,65 km de rues. La coupe sous les galeries représente la surface. La hauteur du plancher reste à étudier en volume. |
| Lecture | 16 haltes illustrées et 12 dessins de détail. Vérification du filtre **Cartes libres**, du masquage du paysage avec **Isoler les indices officiels**, des quatre types de fiche et des deux sens de la [liaison](../../../docs/cartes/index.html#065/plan:cage). Le lecteur conserve les emplacements du projet quand le paysage est masqué. |
| Relecture visuelle | Disques, vues du lecteur, illustrations et agrandissements revus avant livraison. Légende de hauteur déplacée au 010. La largeur de la rue est libre. Les toits bleus du 036 et les voûtes du 066 relèvent du dessin. Les 16 vues sont des interprétations inédites. Aucun photogramme de ces décors n’a servi de modèle. |

### Vérifications communes

Les deux cartes initiales et les 35 autres disques retenus donnent 37 plateaux, plus le hors série. Les chiffres ci-dessous concernent le lecteur commun du 003 au 100, hors série compris.

- [Vérification géométrique](verifier.py) sur 36 disques. Les 14 900 440 nœuds de sol et 4 123 812 nœuds hors sol donnent 19 024 252 valeurs de relief. Les 1 100 cadres relus donnent 453 093 altitudes identiques en JavaScript et Python. Les registres recensent 26 111 emprises, dont 23 821 contours vérifiés pour les assises.
- Le réseau de 393 voies donne 429 itinéraires et 9 478 paires. Les 103 tabliers comprennent 101 franchissements d’eau. Les 3 753 tronçons de rue totalisent 571,74 km. Les accès secondaires sont distingués des tronçons qui participent au calcul des itinéraires.
- [Navigation](navigateur.cjs) dans Chromium 161.0.8219.4 hors connexion. Les essais complets parcourent les 812 repères, les 429 profils, les 672 renvois, les 144 haltes, les 66 planches, leurs 354 numéros et les 30 niveaux de tour. Le sommaire de l’intégrale retrouve les 251 entrées des deux premiers lecteurs.
- Pendant la création de la copie d’intégration, un essai du ZIP intégral a dépassé le délai de 45 s au premier affichage d’Horunka. Le même essai, relancé après la copie avec les mêmes fichiers et le même délai, ouvre Horunka et Urbus, parcourt les 251 entrées puis revient au sélecteur. Ce contrôle ne garantit pas de durée de chargement sur une machine occupée.
- Les 27 tests de l’atelier passent. La [fabrication des notices](notices.py) avec `--cartes-libres --verifier` compare 52 documents sans écart. Le contrôle des liens locaux incluant les anciennes cartes porte sur 149 documents. Les liens externes ne sont pas un nouveau dépouillement.
- Le contrôle de **tous** les registres reste distinct. Des compléments antérieurs dans les 004, 011, 022, 035, 047, 048, 055, 056 et 075 ont modifié leurs empreintes. Le contrôle global des notices demande une relecture avant de réécrire ces textes. Le mode ciblé protège ces ajouts. Aux 009, 011 et 035 il ne corrige dans les registres que les lignes de jonction. La mise à jour des autres sources reste au chantier documentaire.

### Livraison des quatre cartes

Les commandes figurent dans [la fabrication](README.md#refaire-les-quatre-cartes-libres). Le jeu et les deux premiers lecteurs conservent leurs dessins. Il n’y a pas d’essai de marche ou de reconnaissance en 3D dans cette livraison. L’avis du propriétaire sur les quatre partis artistiques reste à recueillir.

La branche `cartes/derniers-plateaux` part de `8bb13e0`. Les sources des disques sont dans `b7f6de1`, les planches et le conditionnement dans `f769b61`, les notices et l’essai sur les provenances dans `dfbc921`. La remise partage les entrées de l’atlas, les guides d’édition, le lecteur, l’extraction de quartier, les fiches et le journal. Les parents de la fusion finale donnent la cible intégrée et le dernier état livré.

| Sortie | Taille en octets | Contenu et vérification |
|---|---:|---|
| [Téléchargement public](../../../docs/cartes/Aincrad-Cartes.zip) | 102 879 152 | 236 fichiers. Les altitudes sont reconstituées au centimètre près et comparées à tous les nœuds du R16. Les lecteurs 001 et 002 se téléchargent séparément. |
| Intégrale locale | 196 396 230 | 239 fichiers. Les deux premiers lecteurs sont inclus, avec retour au sélecteur. Les entrées des deux archives sont relues à l’octet près. |
| Livre de lecture | 64 449 824 | Fonds de 1 900 px. Repères, légendes, agrandissements et plans de niveaux vectoriels. |
| Livre local | 132 328 835 | Fonds de 2 816 px pour l’impression. Mêmes pages et même navigation. |

Le [livre](../../../docs/cartes/Aincrad.pdf) contient la couverture, le sommaire, 38 cartes, 66 agrandissements et 10 pages pour les 30 niveaux. Les quatre suites occupent les pages **40–43**, **63–66**, **97–100** et **101–104**. Les pages 100 et 102 communiquent dans les deux sens. La relecture des deux résolutions contrôle les 116 pages et leurs signets, les 731 liens intérieurs et les 39 destinations d’archives.

## Question et critères avant comparaison des lecteurs

**État initial du 29 décembre 2026.** Les résultats et les tailles de fichiers qui suivent décrivent la livraison antérieure. Les liens permanents de téléchargement ouvrent l’édition courante.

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
