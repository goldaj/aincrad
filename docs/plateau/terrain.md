# Du plan au sol du premier plateau

[Promenade](README.md) · [Atlas V2](../cartes/001-v2/README.md) · [Sources du premier plateau](../../etages/001.md) · [Bâti](bati.md) · [Plantations](flore.md)

## Ce que désignent les coordonnées

L’atlas du projet propose **une implantation**. Les hypothèses concurrentes restent dans ses [écarts documentaires](../divergences.md). Les numéros L et F renvoient à ses [lectures](../cartes/001-v2/donnees/lectures.csv) et aux [propositions de fans](../../donnees/propositions_fans.csv) recensées dans les [fiches des lieux](../cartes/001-v2/donnees/reperes.csv). Le modèle n’apporte aucune preuve sur l’œuvre. Toutes les cotes de fabrication ci-dessous sont des choix du projet, sauf mention explicite.

Le premier SAO et le japonais de la série principale priment. Les récits annexes, les illustrations et les images de l’animé complètent les passages accessibles. Une traduction est un témoin provisoire. Pour la Cité, le « cinquième » de SAO 1 lu en traduction reste à vérifier en japonais. On conserve le grand segment au sud de la V2, y compris ses portes, au lieu de ramener son emprise à l’indication kilométrique d’*Aria*. Les dates des scènes ne modifient aucune note.

| Grandeur | Convention |
|---|---|
| Unité | Un mètre du plan vaut une unité dans Godot et un mètre dans les scènes Blender. |
| Repère V2 | Est vers la droite, sud vers le bas. Centre du disque en (0, 0), rayon 5 000 m. |
| Repère de jeu | Origine en plan à Horunka (−2 834, 218). X = est + 2 834. Z = sud − 218. Y est la hauteur. Le centre du disque est donc en (2 834, −218) dans le plan XZ. |
| Repère Blender | Pour une position de jeu (X, Y, Z), le point de la scène est (X, −Z, Y). Les lots exportés sont ensuite replacés par leurs ancrages. |
| Emprise de la grille | Origine locale (−2 240, −5 280), côté 10 240 m. Le bord visible s’arrête au rayon 5 000 m. La capsule reste à 44 cm au moins du vide. Le vol permet de sortir et de survoler le dessous. |

## Raccord d’Horunka

Le relief général reprend les 1 001 × 1 001 hauteurs au pas de 10 m de [la V2](../cartes/001-v2/donnees/hauteurs.r16.gz). Le compilateur [terrain.py](../../outils/plateau/terrain.py) rééchantillonne la grille au pas de 2,50 m, ménage les voies et les places, puis ajoute un microrelief sur les versants et les terrains libres. Il conserve le relief du pilote jusqu’à 343 m du centre du village et le fond progressivement dans celui de la V2 jusqu’à 456 m. Les 320 m de côté du terroir central conservent le pas d’Horunka de 31,25 cm.

Sur la branche `ouest`, l’abscisse V2 décroît quand on quitte Horunka. Les valeurs suivantes ont été relues sur la grille exportée avec `Terrain.altitude`, sans ajouter la hauteur de l’œil.

| Abscisse V2 | Est V2 | Sud V2 | Rayon autour d’Horunka | Sol du jeu |
|---:|---:|---:|---:|---:|
| 2 203,251 | −2 967,457 | 481,762 | 295,60 m | 6,433 m |
| 2 198,255 | −2 970,467 | 485,749 | 300,52 m | 6,231 m |
| 2 108,326 | −2 999,035 | 567,652 | 386,64 m | 5,445 m |

Coupe au deuxième point, direction à 0,65 radian de l’est vers le sud, presque perpendiculaire au chemin. Le terrain monte en continu sur la chaussée, sans marche au rayon de 300 m.

| Distance transversale en mètres | −10,5 | −7 | −3,5 | 0 | +3,5 | +7 | +10,5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cote en mètres | 5,35 | 5,69 | 5,95 | 6,23 | 6,44 | 6,57 | 6,39 |

Le relief du chemin et son aspect emploient deux emprises différentes. Pour le relief seul, un flou gaussien de rayon 2,45 texels étale le masque sur les bas-côtés. La moyenne des quatre centres autour d’un sommet est saturée à 99 sur 255. Ce coefficient atténue les vagues du microrelief près du chemin. La texture garde la largeur du dessin. Voir la [comparaison des talus](essais.md#la-sortie-du-bois).

Le point de demi-tour se situe à 409,56 m le long de la polyligne de jeu. Le retour dévie jusqu’à 1,60 m vers l’est autour du rayon de 355 m. Les deux côtés des limites se lisent sur les poses `approche`, `apres`, `lisiere` et `retour` du [banc photographique](../../outils/plateau/vues.json). Le tapis des cultures s’ouvre sur la clairière, les châtaigniers et les arbres clairs de la lisière cèdent la place à un couvert plus dense. Les vues en sens inverse permettent de contrôler le retour de la lumière.

## De la route à la sente

Les [lectures de la forêt et de Rata](../cartes/001-v2/donnees/reperes.csv) distinguent la traversée sous le couvert, les pistes visibles et les prairies. Le pinçage d’Horunka suit le parti de la V2, en s’appuyant sur la contribution F004 de gingadude15. Ni le nombre de roues, ni l’écartement, ni l’état du sol de chaque mètre du parcours ne sont donnés par l’œuvre. Il s’agit du dessin de la promenade.

Le [calcul de la distance latérale](../../outils/plateau/usure.py) part des quatorze axes extérieurs distincts du plan. Sur la route de la Cité, les ornières se perdent en entrant sous les arbres. Au marais aussi, le chemin se réduit. Les sentes du lac et des racines gardent un passage unique. La terre de l’ouest se couvre de litière, celle de Rata de petites dépressions humides. Les croisements, les perrons et les dessous de pont conservent leur propre traitement. Les abords directs d’Horunka gardent la peinture d’origine.

Le [même déport](../../jeu/plateau/usure.gdshaderinc) anime le dessin du sol et le pied des herbes, en mètres, sans déplacement dans le temps. Les deux roues suivent la même courbe. L’écart volontaire de la trace principale reste inférieur à 0,36 m en plaine et 0,91 m sur une sente, hors grain du bord. Ces déports n’interviennent ni dans le relief ni dans le guidage. La grille RG8 demande 8 Mio une fois décompressée. Les [mesures](essais.md#distance-aux-pistes) concernent la précision de la grille avant ces déports.

## Secteurs et contacts

- Les fichiers `plateau_sol.bin` et `plateau_eau.bin` sont des grilles 4 097 × 4 097 de flottants 32 bits petit-boutistes comprimées avec zlib. `plateau_sol_rgba.bin` contient 4 096 × 4 096 texels aux centres des cellules. Rouge pour la voie, vert pour le pavement, bleu pour la densité du couvert, alpha pour la proximité de l’eau. Les quatre canaux sont des signaux de dessin.
- Les 3 210 tuiles de 160 m de côté incluent une marge qui couvre le cercle. Quatre laissent place au terroir fin. Une cellule est divisée selon la diagonale nord-est – sud-ouest, avec le même calcul dans [Python](../../outils/plateau/terrain.py), [la marche](../../jeu/plateau/plateau.gd) et le maillage. Les sommets de bord gardent le pas fin entre deux niveaux de détail. Les triangles en éventail évitent un jour vertical lorsque la tuile voisine est plus grossière.
- Le lecteur crée au plus 25 cartes de hauteur autour du corps. Pendant le vol, le regard déplace les ressources visibles. La capsule conserve ses appuis. Une pose avec **G** prépare les appuis de destination et vérifie l’espace avant de déplacer le corps. Un échec rétablit les appuis du point de départ. La physique distingue le sol du ravin, un tablier et une terrasse situés sur la même verticale. Les perrons ont leur propre couche.
- Les grilles comprimées sont déployées en mémoire au départ. Le filtrage concerne les maillages visibles, les corps actifs et les lots de décor. Les descriptions du disque, les textures communes et les modèles réutilisables gardent un coût fixe. Aucun autre étage jouable n’est ouvert.
- Les règles de [portée](../atelier/portees-de-rendu.md) restent indépendantes du rayon de collision. La [carte du jeu](../../jeu/interface/voyages.gd) lit les mêmes hauteurs, textures, rues et axes. Le changement de région ne remplace jamais l’implantation.

## Eaux et ouvrages

[La construction des eaux](../../outils/plateau/eaux.py) part des bassins et des cours du [relief V2](../cartes/001-v2/fabrication/relief.cjs). Elle creuse les rives, les marais, les douves, le cours urbain et les îles du jardin. L’eau accompagne le fond sur 524 tuiles. Sur 172 tuiles entièrement profondes et de cote constante, le lointain peut être simplifié sans toucher la rive. Le marcheur s’arrête lorsque l’eau dépasse le sol accessible de 31 cm. Les ponts donnent un appui indépendant. Le vol et le plan permettent de changer de rive.

[Les tabliers](../../outils/plateau/ouvrages.py) gardent un profil commun au dessin, à la collision et au calcul du bruit de pas. Les voisinages sont lus dans une grille de 160 m. Les pièces proches et les silhouettes lointaines partagent les mêmes axes. Les détails de bois, boulons, liens, claveaux, filets, barques, assises et paniers relèvent de la création originale.

| Voie ou lieu | Décision d’implantation et d’aspect |
|---|---|
| Forêt du sud et Rata | Le pont des Châtaigniers franchit sur 51 m le ruisseau du bois. Deux passages sur pilotis de 36 et 38 m traversent les marais de Rata. Les milieux viennent des lectures L003, L019, L043, L044, L046 et L098, à leurs niveaux de consultation respectifs. Le dessin des franchissements complète la V2. |
| Tolbana | Le pont décrit dans les sources du bourg franchit ici un creux à ciel ouvert. Travée de 46 m, largeur 5,40 m, flèche de 48 cm vers le bas. Le vallon reste planté et praticable dessous. L’état sec est un choix de la promenade pour cette implantation. |
| Rēzeru | L’entrée de la ville et son arche sont des motifs documentés. Les 22 m de maçonnerie usée, les parapets entamés et la faille sèche relèvent du dessin du projet. |
| Cité | Les dix ponts sur les boulevards suivent les axes de `traces.json`. Les trois passerelles du jardin relient la rive et les trois îlots. Une mention officielle des jardins n’atteste pas chacun des ouvrages. Les deux passerelles du square de l’Anse, au nord-est, traversent un canal distinct. |
| Chemin oriental | **Trois Arches** passe au-dessus du bras d’eau en amont du ruisseau des Chenaux. L’axe de marche rencontrait une pente de 49° dans le lit. L’ouvrage ajouté mesure 54,64 × 7,30 m. Le pont des Chenaux reste distinct. Le chemin des Hauts utilise une autre charpente à treillis. |
| Cabane et port | Les pistes de lecteurs F003 et F005 conduisent à la rive orientale et au lac du sud-ouest. L’atlas crédite gingadude15 sur World Anvil et Project Aincrad sur VierEspada. Le ponton de pêche, le grand quai et ses trois doigts d’amarrage, les filets et les coques sont dessinés pour la visite. |

Les fiches [forêt et passerelle](../cartes/001-v2/donnees/reperes.csv) proposent deux ruisseaux. La piste entre les massifs et l’accès au port s’inspirent du relevé de gingadude15 sur World Anvil, F004 et F003. L’eau sous les deux ponts, ses cotes et le tracé des berges sont des inventions du projet. Les ruisseaux suivent leurs lits respectifs à −1,5 % et +2,2 % dans le repère transversal de chaque tablier. Après le creusement du terrain, les deux fenêtres reçoivent un semis propre à chaque rive. Voir les [peuplements](flore.md).

La rive gauche des Chenaux présentait une intrusion de terre sous le parapet. Le profil de sept ouvrages est maintenant raccordé sur toute la largeur des culées. Le [contrôle](../../outils/plateau/controle.py) sonde 41 points par seuil, puis une grille de 41 × 371 points sur la travée. Il exige moins de 2 mm d’écart transversal aux appuis et plus de 3 mm d’air au-dessus du terrain entre les deux raccords. Tolbana conserve un passage dégagé sous les suspentes. Le calcul du plancher tient compte de la hauteur actuelle du marcheur pour ne pas le remonter sur le tablier.

Les nénuphars poussent en groupes aux deux platelages de Rata, près du ponton de pêche et le long des cinq passerelles des jardins de la Cité. Les 625 feuilles portent 159 fleurs. Jaune des marais, blanc près du pêcheur et couleurs mêlées au jardin permettent de distinguer les lieux. L’implantation réserve la largeur du passage et l’espace de chaque disque foliaire. Le [clapot](../../jeu/plateau/clapot.gdshaderinc) est interpolé selon les mêmes triangles que la surface de l’eau. Les plantes suivent les petites vagues sans flotter au-dessus d’elles.

## Grands reliefs, abris et horizon

- Le [profil de Dalhari](../../outils/plateau/dalhari.py) lit la ligne de la lèvre dans la fabrication V2. Les replis et strates s’écartent de la ligne à l’approche du défilé. Des contrôles à moins de 80 cm d’intervalle réservent les chemins. Les morceaux proches sont regroupés en 139 lots, avec leurs enveloppes de collision simplifiées et 2 410 exclusions pour les plantations. La roche garde un grain vertical, des cassures et des plaques de lichen.
- Les [élévations du plan](../cartes/001-v2/fabrication/sites.cjs) et les lectures L044, L046, L048 à L051 et L098 guident les approches de la grotte et des ruines. On rejoint le seuil bas de la grotte par le bois du nord et son seuil haut par le col. Même distinction pour le portique et la colonnade du levant. Les fronts à l’ombre ne débouchent sur aucune galerie. Les tracés intérieurs `roche`, `colonnes` et `citerne` restent dans le corpus.
- Au seuil haut, la [terrasse de la V2](../cartes/001-v2/fabrication/sites.cjs#L646-L657) est tournée de −0,23 radian. Les neuf assises de 6 m de large descendent doucement vers elle. Les lits chanfreinés dépassent le niveau du seuil de 2 à 8,4 cm. Le sol de jeu y accepte les poses en vol et les pas de pierre. La rose en cuivre et laiton, le calepinage, le nombre de pans et les matériaux sont des créations du projet. Le plus long rayon indique la direction de Tolbana. La perspective sur la vallée et l’eau qui suinte des fissures s’appuient sur les notes de [_The Seventh Day_](../../etages/001.md#L362-L374), traduction anglaise consultée. La position et le couvert de la carte, ainsi que l’horizon du profil, peuvent masquer la ville. Le jeu ne simule aucune ouverture de galerie.
- SAO 1, dans le passage japonais sur la prairie relevé au [dossier du premier plateau](../../etages/001.md), donne la sous-face à quelque 100 m, les irrégularités, une brume violette et l’ouverture latérale. La [dalle](../../jeu/plateau/dalle.gd) distingue cette face vue d’en bas du bord de notre disque. La découpe à 4 950 m, les anneaux, les raccords métalliques et le profil inférieur jusqu’à −474 m sont des hypothèses de volume. Le plafond est une enveloppe visuelle sans collision. Les quatre anciens îlots lointains d’Horunka gardent leur centre en plan, avec des cotes revues pour rester sous cette enveloppe.
- Le modèle n’ajoute ni destination vers un deuxième étage, ni intérieur de la tour. Les ouvertures fermées sont des limites de cette promenade extérieure.

### À la limite du disque

L’[image japonaise du château](../../etages/001.md) commentée pour *Design Works* montre une ceinture, des bras en saillie et des retombées séparées par des jours. La maquette répartit son profil sur 112 pans et place 15 pointes secondaires par pan, graine 180 927. Au droit du sol, son arête supérieure reprend les triangles du marcheur. La [frise de bronze et d’ardoise](../../jeu/plateau/ceinture.gdshader) et les incrustations vertes à la lèvre sont des propositions. Les rosaces ont été recentrées dans la face verticale pour éviter leur déformation sur les angles. Les pointes et les bras ne forment aucun chemin au-dessous de la plate-forme. En vol libre, la caméra peut traverser les parois, y compris les faces creuses du soubassement.

La [voûte](../../jeu/plateau/plafond.gdshader) conserve les 100 m de référence. Elle se raccorde au fût de la tour et garde ses bosses entre 90,40 et 104,35 m. La fenêtre active utilise une grille de 256 intervalles par côté, dont 184 à 3 m au centre. L’emprise générale suit le carré de 10 006 m avant découpe du disque. En [plein détail manuel](../atelier/portees-de-rendu.md), le parement conserve ses reliefs et ses joints jusqu’à la portée demandée. Au-delà de 192 m de détail, la grille se divise en carrés de 576 m. Les carrés proches gardent le pas de 3 m et une marge pour le raccord. En Max, les 268 plaques du disque entier restent fines. La visée rasante se fond toujours dans le ciel. La pierre reste opaque vers le haut et se fond dans l’azur à l’horizon. L’atténuation selon la visée et les deux éclairages réglables sont des choix d’ambiance, sans simulation d’orbite céleste.

Au-delà de la lèvre, le [volume de nuages](../../outils/plateau/nuees.py) combine quatre réseaux de 6, 12, 24 et 48 cellules de côté, avec les graines 87 219, 42 775, 1 581 et 91 289. Les quatre canaux conservent le relief, la transmission de la lumière de jour et du soir, et la part de ciel dégagée. Le champ de synthèse isotrope mesure 3 744 × 3 744 × 1 248 m. Le [matériau](../../jeu/plateau/nuees.gdshaderinc) le comprime à 3 584 × 3 584 × 534 m, entre −387 et −921 m. La partie utile est intégrée entre −401 et −892 m en demi-résolution. Le défilement horizontal se raccorde à la fin du cycle de 3 600 s. Le volume est périodique en plan et vide aux deux extrémités verticales. Les nuées tiennent dans 9 Mio de texture 3D, hors copies éventuelles du pilote. Formes, profondeur et vitesse relèvent du projet.

La [marche](../../jeu/marche.gd) conserve 44 cm entre l’axe du corps et le vide. Au contact, la composante vers l’extérieur s’arrête. Le saut retombe et la marche oblique suit le bord. Au-delà des 31 cm d’eau admis, la tangente se déduit de la profondeur locale et le nouveau pas est vérifié de nouveau sur les appuis. La dépose par **G** refuse le vide et l’eau profonde. **F** rend la main au marcheur resté sur le plateau.

## Seuils et circulation

L’[empreinte urbaine](../../outils/plateau/parvis.py) tient dans un masque R8 de 3 840 × 2 816 à 1,50 m, suréchantillonné trois fois à la fabrication. Les 2 560 premières lignes couvrent la Cité depuis l’angle V2 (−2 880, 1 200). Les 256 suivantes réunissent trois encarts de 384 m de côté autour de Rēzeru, Tolbana et Medai. Ces encarts ont la même échelle que la ville. La même empreinte fait apparaître les parcelles sur la carte, écarte les brins d’herbe et habille l’accès des maisons. Quand une façade regarde une rue sur sol sec, un dallage ou une allée la rejoint, selon la largeur du retrait. L’orientation de la pierre change à la limite du trottoir. Un bâtiment sur le plan ne promet pas une porte ouverte.

- Le [terrain de l’est 5](../cartes/001-v2/donnees/reperes.csv) reste distinct de la place à margelle. L026 guide l’association du magasin d’occasion et du terrain arrière. Le dégagement en L064 reste à part. La vitrine à l’ouest et la terre battue à la porte orientale suivent le choix d’implantation de la V2.
- À Rēzeru, le livret *Memorable Song* est connu ici par sa traduction chinoise, L099 et L100. La pente reste dénudée. Depuis la place, le dessin des pierres suit la descente jusqu’au pont, s’ouvre sur le dernier dégagement puis s’interrompt au vide. Les joints disparus et les modules d’usure relèvent du dessin de la promenade. Les trois volées de 6, 8 et 5 marches et leurs deux paliers suivent la pente de la V2. Les largeurs, hauteurs et espacements sont proposés. Le volume de marche conserve les parties horizontales et relie les nez par des biseaux courts pour que la semelle garde contact dans les deux sens. Le parvis est laissé sans garde-corps. La marge de sécurité de la marche s’applique au rebord comme ailleurs.
- Les [affleurements de Rēzeru](../../outils/plateau/rocailles.py) sont une interprétation locale de la pente. Les lames d’ardoise et de grès ocre pointent en biais par rapport à la descente. Les groupes d’éclats se resserrent au pied du portail, entre les murets et près de la brèche. Les [joints du dallage](../../jeu/plateau/sol_local.gdshaderinc) se décalent d’un lit à l’autre, avec des arêtes ébréchées et des endroits polis dans l’axe du passage. Les références ne donnent ni matériau précis du sous-sol ni détail des fractures. Les 1 110 pierres occupent la partie déjà réservée hors semis. Pour les 122 blocs dépassant 9 cm de hauteur nominale, la silhouette sert de collision même en vue rapprochée. Les petits éclats restent visuels. Chaque contact est vérifié depuis les sommets du GLB et le terrain triangulé.
- Les [empreintes de surface](../../jeu/plateau/empreintes.gdshaderinc) distinguent le fond d’un vallon de la bande de chemin que la carte dessine sur son pont. Sous les deux porches et les deux entrées des ruines, la roche ombrée et le sol usé prennent le relais de l’herbe. La couleur est continue. Le changement de son au pas repose sur l’emprise dominante, sans lecture des pixels affichés.

### Les huit maisons de Rēzeru

Depuis l’axe `parvis-r`, huit petites voies desservent les perrons de pierre. Deux partent du même point après l’arche. Elles suivent les interruptions entre les murets et les réserves de bois. Le registre de ces détours se déduit des [poses des huit seuils](../../outils/plateau/bati_plan.py) et des [tracés du projet dans le repère du pont](../../outils/plateau/dalhari.py). Le masque de surface les inscrit sous la rue et les parvis des maisons. L’usure latérale est moins marquée. Les pas hors du pavé retrouvent la terre nue. L’implantation des venelles est une invention du projet.

Au droit de la maison `Reze6`, la berge du côté habité remonte plus tôt. Une courte banquette rattrape le niveau du perron, d’après la hauteur, le nombre de girons et le débord de la marche basse. La partie qui supporte l’arche reste épargnée. Les deux familles de roche vérifient les rectangles de dégagement des portes avant de retenir un bloc. Les réserves de semis subsistent même à l’emplacement des pierres retirées. Les [essais des accès](essais.md#les-huit-entrées-de-rēzeru) suivent les huit bifurcations à pied.

### Du trait de la carte au passage entre les maisons

La [fabrique de la Cité](../cartes/001-v2/fabrication/cite.cjs#L480) découpe les rues au rempart. Tracer les courbes entières sur le sol avait laissé deux anneaux pavés dans la campagne. Les [44 entrées du dessin](../cartes/001-v2/donnees/traces.json) sont conservées. Elles deviennent **47 passages** dans le jeu. Les anneaux 04 et 05 sont interrompus par la muraille et le vide. L’avenue 21 contient déjà deux départs. Le suffixe `-bis` désigne la deuxième partie. Les cinq passages courts ont déjà leur propre mention sur le plan. Les autres traits se lisent sur le fond régional.

Les [reprises de voirie](../../outils/plateau/voirie.py) donnent les parties à conserver et les 269 sommets locaux qui reprennent 21 entrées, en mètres de l’atlas, avec les numéros à partir de zéro. Les tracés évitent notamment les fondations du Palais, les socles du marché et les garde-corps. La rue 40 contourne la maison E22082 puis rejoint le pont du boulevard 06 pour gagner la rive opposée. Dans les passages ouverts, la courbe de la V2 reste inchangée. Aucun de ces choix de circulation ne modifie les coordonnées du plan de référence. Une empreinte du dessin impose de revoir les raccords si la source est modifiée.

Le [compilateur de sol](../../outils/plateau/terrain.py) et celui des [promenades](../../outils/plateau/chemins.py) partagent cette même ligne. Le second la subdivise à 5,01 m au plus pour la marche, 40 m pour la carte. Quatre parcours courts ou moyens reprennent des tronçons sans ajouter de nouveaux rubans de pierre. L’onglet *Cité* propose huit promenades que l’on peut inverser. La décoration des rues, le choix des détours et les noms de promenade relèvent du projet. Les repères auxquels elles conduisent conservent leurs [sources respectives](../cartes/001-v2/donnees/reperes.csv).

## Quatorze jardins de la Cité

Pour le grand bassin au sud de la place, voir [le tracé de la rive du jardin aux trois îlots](berge-aux-ilots.md), les quatre raccords de la margelle, les volumes d’appui et la lecture du bord sur la carte.

Le [dessin adopté par le projet](../cartes/001-v2/fabrication/cite.cjs#L54-L69) sert de plan. La [routine graphique](../cartes/001-v2/fabrication/cite.cjs#L274-L298) indique les rotations, la croix, le rond de promenade à 63 % du rayon, les toits pâles et les centres en eau. Le [générateur](../../outils/plateau/parcs.py) relit les quatorze centres et leurs dimensions dans le dessin. Les calages de la promenade restent des interprétations. La composition change aux deux abris qui mordaient sur les rues, déplacés de 16 et 11 m environ. L’allée circulaire du petit jardin du chenal se resserre à 40,5 % du rayon pour rester au sec.

- **Anse au nord-est.** [F006](../cartes/lecteurs.md#f006--couronne-deau-et-franchissements-urbains) consigne la lecture de la carte de [Project Aincrad](https://vierespada.github.io/ProjectAincrad/tob.html) sur le site VierEspada de RUSK et 96_mu. Les carrés plantés et les tabliers sur fond clair inspirent le motif. La position (810, 2 290), la forme du canal et la fontaine au milieu relèvent de la V2. La promenade creuse un arc de rayon 53 m, de largeur 15,70 m et de cote 0,661 m. Les deux passerelles mesurent 26 m, avec des flèches de 56 et 39 cm. Les quatre placettes réunissent bancs et fanaux. La couronne de saules accompagne l’eau sans la raccorder à la rivière. Le cercle de repérage de 117 m dans la fiche de l’Anse reste distinct du rayon de dessin de 124 m.
- **Jardin aux trois îlots.** Le pavillon ouvert de l’îlot ouest garde ses deux rangées de cinq colonnes. La [fiche L057](../cartes/001-v2/donnees/reperes.csv) renvoie au dessin du jardin vu en plongée dans l’animé. La forme exacte des dalles, le nombre de colonnes et le raccord aux allées sont proposés par le projet.
- **Serre et autres préaux.** La serre du sud est une proposition du projet au point (360, 4 350). La verrière et ses pots sont dans le [bâti](bati.md). Huit autres jardins accueillent des abris ouverts à quatre pans de cuivre, à voûte de tuiles ou en toile rayée. Les fermes et les supports gardent la géométrie des pentes du toit. Les places basses se traversent dans les deux sens.
- **Cinq fontaines.** Les trois anneaux de la [vignette V2](../cartes/001-v2/fabrication/pinceaux.cjs#L284-L293) guident la coupe centrale et deux rangs de jets. Les buses reprennent les rayons de 14,8 % et 43 % avec un déport du bec extérieur de 35 cm. La retombée à 43 % et 78 % donne les centres des rides. Le jeu relie la hauteur de sortie au temps de vol de l’eau. Les couronnements, l’ambre, le laiton, les teintes et le son de l’eau sont des choix de scène.

Le [masque commun des seuils](../../jeu/plateau/parvis.gdshaderinc) réserve les accès sur le sol et sur le plan. Il marque à Tolbana un chemin entre les deux fontaines et les colonnes de l’amphithéâtre, à Medai les dalles entre la boutique et l’abreuvoir. Les cinq cours reprennent les rangs de pierre du [plan des bourgs](../../outils/plateau/bati_plan.py). L’encart de Tolbana est centré en (266, −3 083) dans la V2 pour couvrir également la ferme. Autour des maisons de Medai, les accès de terre restent distincts de la calade. À Rēzeru, les dalles usées débutent au portail. Les appuis et les jardins des 48 maisons des bourgs gardent les cotes et rotations du bâti. Voir la [composition botanique](flore.md) pour les exclusions et les variantes.

## Tables et cascades

Les plans de l’[épisode 1 de 2012](../visuel/01.md) montrent des plateaux aux extrémités amincies, des bosquets perchés, une chute, une irisation et des disques lumineux. Voir notamment les plans de 03:41, 04:49 et 05:58–06:01 puis les vues de la plaine à 06:46 et 07:39. Le repère `table` de l’atlas désigne une vue possible depuis la prairie. La superposition exacte des plans, la distance et la nature de ces formes restent ouvertes. Les jardins et leur accès sont des créations du projet. Les cinq groupes d’aiguilles issus du dessin des [sites V2](../cartes/001-v2/fabrication/sites.cjs) restent au sol.

| Départ depuis l’onglet Cascades | Centre V2 et altitude de la promenade | Identité retenue |
|---|---|---|
| Jardin des Sources | (−3 682, 1 820), 61,72 m | Rotonde cuivrée, huit jets de la vasque, canal de fuite, iris et fougères. Trouée vers les herbages du sud-est. |
| Sphère de cuivre | (−3 200, 1 694), 55,36 m | Quatre anneaux inclinés, couronne graduée, rose des vents, conifères, asters bleus et bruyères. Vue occidentale dégagée. |
| Verger suspendu | (−3 912, 2 086), 64,15 m | Tonnelle de toile ourlée, ceps et grappes, bancs, rangs à l’ouest et bouquets plus libres à l’est, pavots et trèfle. |

Les [cotes des escales](../../outils/plateau/escales.py) donnent l’assise, les rayons en plan, la hauteur, le déport de la pointe et les ruptures de pente sur les deux cours d’eau de l’est. La graine 61 023 du [peuplement](../../outils/plateau/terrasses.py) est indépendante de la décoration des balcons. Les chemins radiaux et le tour des jardins restent dégagés. La cour et les arbres partagent l’appui de la terrasse. L’accès depuis la carte place les pieds sur le sol du jardin. Passer sous une île en vol puis appuyer sur **G** permet de se poser sur la prairie si le site est accessible.

Au-dessus, les [pavillons](../../outils/plateau/pavillons_blender.py) sont des créations du projet. Les verrières étroites épousent la pente des tourelles. À la rotonde, les douze travées de la voûte se retrouvent dans le dessin en pétales des pierres du sol. Au Verger, les ceps montent aux chevrons, avec des intervalles ouverts entre les feuilles et les grappes. La treille couvre des bancs à lattes, un rameau d’émail court sur le sol. Les [trois calepinages](../../jeu/plateau/jardin.gdshader) distinguent les séjours sous abri. Les [brins en relief](../../jeu/plateau/pelouses.gd) et le revêtement lisent le [même tracé](../../jeu/plateau/plan_jardin.gdshaderinc) pour réserver les allées, les ronds des tourelles et le canal.

Le départ aux Sources donne sur les jets et la rotonde depuis la rive orientale du canal. Le contrôle de traversée conserve le premier axe à 13 m de long derrière la vasque. Les deux autres terrasses gardent leurs points de départ. Le regard dans le casque reste libre.

La chute des Sources quitte le jardin à 61,90 m pour un bassin à 1,63 m. Le centre du premier contact est calculé par déplacement horizontal à 2,52 m/s pendant une chute de 60,27 m sous 9,81 m/s². Le dessin ajoute un sillage, des gerbes balistiques et un arc d’embruns. Le belvédère et les deux sauts de la région des lacs restent des extrapolations. Le [cours animé](../../jeu/plateau/chute.gd) et le lit du terrain utilisent les mêmes cotes de départ et d’arrivée. La simulation ne calcule aucun débit hydraulique.

Les deux sauts de la région des lacs suivent les axes des deux cours du dessin V2. Leur emplacement sur le segment, leur hauteur et leur [paysage rocheux](../../outils/plateau/ressauts_blender.py) sont inventés pour la promenade. Les images du film Progressive et les parcours du jeu *Integral Factor* signalés dans la [fiche d’étage](../../etages/001.md) restent distincts. Aucune de leurs cotes n’est appliquée aux deux sauts.

| Départ | Lèvre V2 en mètres | Chute et largeur | Identité retenue |
|---|---|---|---|
| Chute des lacs | 2 733,15 · 1 060,60 | 10,57 m et 19,70 m | Lits de tuf clair, frondes découpées sur le dessus des bancs, hampes mauves et blanches. Lame large, lumière verte au bassin. |
| Chute du ravin | 3 881,14 · −1 117,04 | 8,52 m et 11,46 m | Prismes de lave à joints ferrugineux, couvert d’un pin coudé, floraisons orangées. Jets resserrés et reflets bleus. |

Les deux hauteurs sont déduites des profils proposés dans les [cotes des escales](../../outils/plateau/escales.py). Aux deux lèvres, une courte feuille d’eau prolonge le jet en amont et plonge dans le cours. Juste sous le jet, les sommets de la surface régulière descendent de quelques décimètres. L’emprise de cette correction dépend de la largeur et du point d’impact de chaque chute. Le fond et les collisions conservent leurs cotes. La mousse et les rides s’écartent à partir du même impact. L’animation des Sources garde son propre dessin.


Depuis la prairie, les [armatures de la sous-face](../../outils/plateau/armatures_blender.py) distinguent les trois jardins. Aux Sources, deux rangs de pierre bleue conduisent vers les consoles et les seize arcs dégagent la sortie d’eau. Les douze méridiens de l’Astronome rejoignent un anneau plus bas. Le Verger répartit le poids de sa cour sur neuf nervures de bois, avec des branches et des rideaux de lianes. Dans les deux maillages, les mêmes ancrages gardent l’orientation du volume. Les grappes et les feuilles restent suspendues malgré les ondulations. Cette structure décorative n’ajoute aucun appui sous les terrasses.

Le dessin initial des deux cours rejoignait les lacs en ligne droite. Depuis la crête des cascades, leurs deux rives évoquaient des canaux taillés. Le [fond des rivières](../../outils/plateau/eaux.py) suit maintenant de légers méandres et s’élargit à l’embouchure. Le décalage d’axe reste inférieur à cinq mètres, soit une demi-maille de relief V2. Les points du plan, le dénivelé et le profil central du déversoir ne bougent pas. La déformation reste nulle de 14 m en amont à 25 m en aval de la lèvre, ainsi qu’aux jonctions avec les tronçons voisins. Le masque d’eau, les triangles de marche et les plantations de berge suivent la nouvelle distance au lit.

Les calcaires s’empilent par bancs d’épaisseur et d’incidence variables. Des fougères reprennent sur certains retraits. Au ravin, un petit pin aux branches étagées est enraciné sur les prismes. Dans les deux décors, les ornements de proximité des frondes, des fleurs et du pin ont des nervures et un revers en volume. Sur les grottes et les trois tables suspendues, le même procédé ferme les feuilles de près autour d’un contour commun.

### Vue des herbages

Le [sol des prés](../../jeu/plateau/herbages.gdshaderinc) prend le relais au-delà des touffes en volume. La lumière accroche les mêmes bandes que les [brins animés](../../jeu/plateau/flore_brins.gdshader). Le vent parcourt une trouée, puis la lisière. L’humidité, le sol et le couvert varient à plusieurs échelles. Les petites fleurs s’effacent lorsque l’image ne les sépare plus. La première version formait des rangées de taches roses en vol. Le dessin final regroupe les couleurs autour des poches de maturité des prés et laisse de grandes trouées. La projection des trois jardins sur le sol tient compte de la hauteur et de la direction du soleil. Sa silhouette simplifiée prend le relais au-delà des ombres proches.


### Le Pré du couchant

Le [nouveau relevé des traductions du premier roman](../sources/sao-1-2.md#relecture-séquentielle-du-témoin-t1--1200) apporte des indices de détail sur la pente, les pierres et le couvert bas. Le détour dans les herbes entre les rochers et la [pente mesurée en jeu](essais.md#pré-du-couchant) sont compatibles avec ces indices. Le rocher cité en T1 §169 n’est ni localisé ni coté. Aucun bloc de la promenade ne lui est attribué. La phrase japonaise correspondant à ces détails reste à contrôler.

La [description de SAO 1 au chapitre 2](../../etages/001.md#sources-sur-le-premier-sao) a été vérifiée en japonais dans le corpus du projet, dont le [relevé du passage](../sources/dengeki.md#ex2). Les quatre directions et les changements de couleur au soir guident la composition. Les [plans du premier épisode de 2012](../visuel/01.md) complètent le traitement de la lumière, des feuillages et des tables suspendues. Le roman ne donne aucune coordonnée pour le regard.

Le [plan V2](../cartes/001-v2/donnees/reperes.csv) place le repère `prairie` dans une zone de 795 m de rayon autour de (−3 040, 1 880). Depuis son centre, les arbres et les replis du terrain masquaient le reflet du lac. Le point d’observation retenu se trouve au sud-ouest dans ce même pré, en (−3 536, 2 453). Une crête et son épaule se raccordent tangentiellement à la surface sur environ 273 × 170 m. C’est une interprétation du relief par le projet. Les axes du plan, le contour de l’eau et l’implantation des édifices restent inchangés.

Un détour d’environ 130 m depuis le chemin de pêche mène à la crête entre les rochers. L’herbe ne porte aucune marque de chaussée. Sur la carte du jeu, choisir **Ouest → Pré du couchant**. La vue s’ouvre sur le reflet au sud, à travers les arbres. Au nord, le couvert ferme la prairie. Vers l’est, la porte nord-ouest de la Cité s’élève à environ 1,44 km. Choisir 2 km de visibilité pour inclure cette vue, le profil Équilibré seul s’arrête à 750 m. En regardant vers l’ouest le soir, un banc bas reçoit les tons cuivrés du soleil. Les mêmes zones exposées rougissent dans les hautes herbes en volume et sur le fond du pré. Le revers des tiges reste vert.

Les quatre vues `couchant_lac`, `couchant_foret`, `couchant_porte` et `couchant_nuees` partagent le même point à 1,67 m au-dessus du sol dans les [cadrages de contrôle](../../outils/plateau/cotes.json). Le reflet est une variation du matériau de surface en fonction du regard et de la pente des rides. Il ne rend pas une seconde fois la scène.


## Les quatre balcons d’Horunka

Les [images relevées dans l’épisode 1 de 2012](../visuel/01.md#formes-de-lumière-dans-la-prairie) à 03:19–03:30, 03:41 et 04:49 donnent la silhouette effilée, la verdure et la présence de constructions. Elles ne situent aucun de ces quatre bois. **Les noms, les tours, les essences, les positions et l’accès à pied sont des créations du projet.** Les quatre centres et silhouettes en plan reprennent le [choix conservé après le premier essai d’Horunka](../horunka/rendu.md). Ce sont des repères de la promenade, distincts des trois jardins à l’ouest et des cinq groupes rocheux de la V2.

| Onglet Balcons | Centre en plan dans le repère V2 | Sol du départ | Repère d’arrivée et promenade |
|---|---|---:|---|
| Arches des hêtres | −2 509,29 · −677,99 | 69,68 m | Les digitales bordent le sentier qui monte entre les fûts. Une branche conduit à la porte aux rameaux de métal. Les croisillons de bois ouvrent la vue à l’est. |
| Flèche des érables | −2 058,01 · 1 040,74 | 67,86 m | La tour claire porte une flèche ocre et un auvent à feuille dorée. La pente aux pavots se prolonge au sud jusqu’aux losanges de bois. |
| Campanile des vents | −3 828,98 · 641,09 | 71,97 m | Les trois cloches dominent les bruyères et les asters. Depuis la tour, chemin vers la rambarde aux anneaux et le surplomb du nord. |
| Tour des brumes | −3 887,50 · −682,90 | 71,49 m | Opaline et deux arcs de métal au-dessus des battants bleus. Une allée entre les charmes rejoint les festons de la rive nord-ouest. |

Les [appuis du jeu](../../jeu/plateau/hauts.gd) utilisent 4 592 triangles du sommet de chaque île après import. Les deux couronnes de mousse rabattues vers la roche restent en dehors du sol de marche. Les garde-corps passent par 112 points relevés chacun sur sa pente. La dépose est refusée au-delà, sur la mince bande herbeuse extérieure. Les piliers et les tours reçoivent une coque et un volume plein. En vol, **F** rend la main au marcheur resté sur l’île. **G** au-dessus du jardin permet de descendre à pied sur le sommet dégagé, **G** en contrebas de rejoindre le sol du plateau lorsqu’il est libre.

L’itinéraire vers le portail rejoint un point situé 2,35 m devant le battant. La bifurcation doit être visible depuis ce côté de la tour. À la Tour des brumes, le point de sentier le plus proche était derrière le bâtiment. Les pas distinguent désormais le cœur de la piste, les pavés du seuil et les herbes. Chacun des quatre bois se termine à une balustrade. Aucune galerie n’est ouverte.


### Le terrain vague du district est 5

Le [relevé de la Cité](../sources/cite-depart.md) et la [fiche du premier plateau](../../etages/001.md) renvoient à *Rosée matinale*, L026. T2 `2051, 2070–2072, 2131 et 2176 et F2 p. 218–219 et 230 situent le dégagement derrière le magasin d’occasion et indiquent des accès au nord et au sud. Le feuillet japonais 102 recoupe le passage resserré. Les numéros de district viennent des traductions. Le dégagement à grande margelle de l’[épisode 11 à 20 min 30 s](../visuel/11.md) reste distinct sur le plan, dans le quartier de la place.

Les [repères](../cartes/001-v2/donnees/reperes.csv) `terrain` et `occasion` et le [dessin V2](../cartes/001-v2/fabrication/cite.cjs) fixent le parti du projet. La façade regarde l’ouest. À l’est, la terre battue relie la porte fermée au cœur du terrain en (1 128, 3 624). Le pavé reprend sous les deux arcs. Les murs clairs, le puits, l’arbre et les caisses appartiennent à cette proposition. Ni l’animation de l’eau ni le seau ne signifient qu’un puisage est jouable.

- Le puits aux trois anneaux se trouve en (1 117, 3 635), avec des rayons de 3,90, 3,36 et 2,45 m. Puits de service à treuil et cuvelage bas, distinct de la vasque ouverte proche des arcades et de sa déclinaison à Medai. Le diamètre dessiné sert ici au décor. La profondeur de la nappe reste indéterminée.
- Les caisses prennent les trois positions du plan, sur la terre et contre le retour du mur nord. Leurs hauteurs, ferrures, traverses et panneaux varient. Le grand orme à (1 135, 3 601) garde le rayon de couronne de 10 m. Le centre du dessin, en (1 145, 3 601), tombait à 7,63 m à l’intérieur de la chaussée. Le tronc rejoint donc son bord de couronne occidental et laisse 2,36 m jusqu’à la limite de la voie. Des asters, des fougères, des digitales et du fragon poussent en bordure, avec un grand espace vide au milieu.
- Les porches de la [cour](../../outils/plateau/cour_est.py) enjambent les entrées en (1 128, 3 565) et (1 121,15, 3 652). Les deux marques dessinées en abscisse 1 125 sont centrées sur les axes praticables correspondants. Côté sud, le mur suit le biais de `venelles` et libère la branche `rue-37` le long du boulevard. Les volutes du lierre, les grilles, les lanternes et les tuiles des murs sont des ajouts libres. Le promeneur garde également accès à la rue en contournant la boutique.


### La placette sud et la margelle de la Cité

Le [passage de Lisbeth](../../etages/001.md#L619-L622), fiction audio complémentaire au film *Aria*, donne le banc de pierre et une direction de marche. L102 repose sur une transcription traduite. La bande japonaise reste à contrôler. La place est petite dans le récit. Ses dimensions et son orientation sont des choix du [dessin V2](../cartes/001-v2/fabrication/cite.cjs#L867-L870). La grande voie qui mènerait au bord est une indication du personnage. Sa position exacte dans le projet reste libre. Le [banc d’un autre récit](../cartes/001-v2/donnees/lectures.csv) plus au nord, en (−325, 3 542), est distinct.

Sur le pavé de 143 × 72 m, les six arbres gardent leur alignement à l’ordonnée 4 716, espacés de 21 m. La lumière passe entre les couronnes. Les fosses de terre sont ouvertes sur un rayon de 3,18 m. Chaque tronc reçoit deux groupes de plantes qui suivent une direction et une dominante propres. Les couleurs, les espèces et la découpe des bordures sont des ajouts de la promenade. [Le semis](../../outils/plateau/placette.py) prend la graine 24 728.

La bande claire de 16 m du plan se lit à hauteur d’œil comme une [assise de pierre](bati.md) de 4,60 m à trois pieds, en (−250, 4 728). Deux jardinières de longueurs différentes la prolongent. Du côté des bleus, il reste 1,37 m entre le bout du banc et la lèvre du bac. Du côté safran, le passage mesure 1,58 m. La rosace de pierre, l’ardoise et le filet de laiton se prolongent sous l’assise, de plain-pied.

La [grande margelle](../visuel/11.md) du quartier de la place suit un autre motif. L064 relève à l’image un rebord bas près d’un arbre et des fenêtres hautes. Son usage demeure ouvert. Le [cercle de la V2](../cartes/001-v2/fabrication/cite.cjs#L1137-L1138), centré en (349, 3 027), empiéterait sur le rayon nord-est. Au plus près, le centre n’est qu’à 4,47 m de l’axe `rue-10` pour un bord de pierre à 5,30 m. Le [pivot 3D retenu](../../outils/plateau/bati_plan.py#L607), en (345, 3 021), est à 11,68 m de cet axe. Un anneau de pavement aux joints décalés l’entoure, avec une ombre plus dense au contact de l’eau. La boucle à 6,535 m du centre passe tout autour. Le puits à treuil de l’est 5 reste un autre lieu.

### Les ponts des boulevards et les rives du parc est

Le repère `pont-est` de la [carte V2](../cartes/001-v2/donnees/reperes.csv) propose en (1 328, 3 892) un pont de pierre sur l’un des boulevards. L’axe de `Boulevard07` passe à moins d’un mètre de ce centre. Le modèle garde le tracé du plan. Le public arrive à pied sur la berge où la grande arche se découvre entre un rocher couvert de mousse et une prairie d’asters. La rive opposée, ses premières corbeilles de faïence et les iris restent accessibles en traversant. Les coordonnées, les trois arches, le dessin des lampes et le choix des plantes sont des extrapolations.

Sous les pavés, les dix ponts de 22 m gardent un seul corps de collision chacun. Lorsque la largeur dépasse quatre fois le pas longitudinal, [le maillage de contact](../../jeu/plateau/ouvrages.gd) partage chaque rectangle dans la largeur en quatre bandes. Cela réduit les à-coups de la capsule sur de longs triangles. Les [mesures à 90 Hz](essais.md#revoir-les-tabliers-des-boulevards) comparent six découpages et vérifient les trajets en biais.

Les pavés changent de direction en suivant l’axe de chaque ouvrage. Seuls trois des dix larges franchissements portent une rosace. Les pétales ocre accompagnent les pavots du deuxième, le bleu de la faïence et six lobes signalent le septième et l’olive ponctue les dorées du neuvième. Les vases restent propres au septième. Sur les passerelles plus étroites du jardin au sud du Palais, les iris, les épilobes puis les aigrettes des linaigrettes se relaient en approchant des îlots. Les vasques et les motifs ne qualifient aucun lieu des romans.

À la pointe sud, la nouvelle arrivée cadre le compas de pierre entre les deux doubles lanternes. La clôture du bord reste visible derrière la pointe de la rose. [Vues de contrôle](../../outils/plateau/cotes.json) de `jardins_rive` à `pointe_compas`.


### Descendre sous le rempart, revenir à la lumière du col

Les [repères V2](../cartes/001-v2/donnees/reperes.csv) distinguent quatre bouches à Dalhari. Les coordonnées qui suivent sont des mètres du plan, avant le décalage d’origine vers Horunka. Les positions précises, les dimensions des fronts et la nature des obstacles au fond sont des partis du projet. Les repères et propositions d’intérieur restent consultables sur le plan. La promenade s’arrête aux fonds rocheux ou effondrés.

| Repère | Centre V2 | Niveau de départ | Ce qui motive le décor visible |
|---|---:|---:|---|
| Grotte occidentale | −3 275, −1 142 | 3,45 m | L046, L048–050 et L098. Au nord d’Horunka, ombre du bois, dernière bande d’herbe, terre puis rocher et gravier. |
| Sortie haute de la grotte | −3 117, −1 483 | 21,80 m | L049–051. Retour du jour et ouverture vers les hauteurs. Le belvédère et l’orientation du dallage viennent du projet. |
| Ruines du levant | 2 292, −1 592 | 8,51 m | L046 et L098. Les ruines souterraines sont au nord de Medai. Le quatrième croquis Atwiki, contribution F001, est aussi en faveur d’un passage à l’est. |
| Seuil haut des ruines | 2 130, −1 791 | 22,40 m | Extrapolation V2 `ruines-haut`. L’escalier éventré du canal tari suggère la brèche d’une ancienne voûte. |

Les [passages en traduction anglaise de *The Seventh Day*](../../etages/001.md#L357-L374) situent le dernier bout de prairie à moins de 20 m de la paroi et décrivent des suintements. Les grandes concrétions appartiennent à la salle profonde. Au seuil, on a imaginé de petits dépôts au bout des fissures. Les racines, fougères et fleurs des deux expositions sont des inventions. La vérification des phrases japonaises reste ouverte. Le [relevé de la carte](../cartes/001-v2/README.md) et les écarts [D115](../divergences.md#d115) et [D161](../divergences.md#d161) conservent les limites de ces rapprochements.

Au levant, l’arrivée basse décale l’axe de l’arc de 1,40 m vers les décombres. L’arc de la brèche haute est reculé de 6,85 m dans l’axe du canal. Les trois lits d’approche du bas mènent à sept marches de 15,1 cm et de 70,1 cm de giron. En haut, neuf lits mènent à neuf marches de 16,7 cm et de 55,3 cm de giron. Le dernier rang se trouve à 7,5375 m et 20,9815 m respectivement. La largeur d’appui est de 10,264 m. La [coupe commune](../../outils/plateau/vestiges.py) commande l’usinage des pierres, les 54 hauteurs entaillées du terrain et les triangles de contact. L’eau et le canal du plan conservent leurs lits.

La marche, les pas sur pierre et la dépose en vol utilisent la même coupe. Un biseau de 18 cm de chaque côté du nez permet de descendre sans sauter. On a conservé le profil anguleux des pierres à hauteur d’œil. La série `levant_portail` à `grotte_belvedere` des [cadrages](../../outils/plateau/cotes.json) couvre les arrivées, les revers et les joints sous les deux surplombs.


### Deux chemins à la verticale de la faille

Le [livret de *Memorable Song* en traduction chinoise](../../etages/001.md) situe la pente nue, les marches usées, l’arche dégradée et le parvis ouvert sur le vide. C’est une variante liée au film Progressive. Les entrées L099 et L100 des [lectures](../cartes/001-v2/donnees/lectures.csv) conservent cette provenance. Le japonais reste à vérifier. Le dessin de lecteur publié sur Atwiki, révision 4, complète la position en plan. Le texte disponible laisse ouvert ce qu’enjambe le pont. Dans la maquette une rigole sèche passe entre douze bancs de grès et d’ardoise. Elle s’étrécit sous les piles puis s’ouvre vers le ciel. Les ravinements de la terre et les 249 pierres ajoutées au pied des cassures appartiennent au projet.

Le sol bas et le tablier conservent deux hauteurs et deux sons de pas. La maçonnerie descend à 71 cm sous le profil à la clef et à 4,40 m aux naissances. Le même [tableau de cotes](../../outils/plateau/ouvrages.py) sert aux pierres de Blender et à la [collision](../../jeu/plateau/ouvrages.gd). Le passage sous l’ouvrage relie les deux côtés de la gorge sur 26 m de traversée contrôlée. Il est possible de s’y poser en vol libre. La rue haute rejoint le parvis à ciel ouvert et les huit perrons.

### Galerie de la porte nord-est et départ des pontons

Sur la liaison vers Medai, la voie `est` tourne dans l’épaisseur de la pile occidentale de la porte. Une [plage de pavement](../../outils/plateau/parvis.py) suit la traverse. En prenant la porte dans son axe, on rejoint la campagne. En longeant les vannes, on reste sous la voûte. La galerie et ses organes mécaniques sont des choix d’architecture du projet.

À la cabane de pêche et au petit port, les premiers madriers remontent de 27 mm à l’entrée. La contre-pente suit la terre jusqu’à une surélévation maximale de 89 mm à la cabane et 101 mm au port. Chaque jetée rejoint ensuite son ancien niveau pour conserver la ligne d’eau des barques. La peau du bois, les pas et les obstacles suivent ce profil. Les [cadrages](../../outils/plateau/cotes.json) `peche_ponton` et `port_chenal` permettent de juger les joints dans le sens de la marche.

### La corniche vue du bord

Les [irrégularités du plafond et la brume violette](../sources/dengeki.md#ex2) viennent du premier roman en japonais. La maquette prolonge le bord de la voûte par un retour de pierre à consoles. En levant la tête au pied de la gorge de Rēzeru, on voit les décrochements en contre-jour. En s’élevant, on retrouve la même alternance à l’échelle de la ceinture. Ce modelé, le laiton et le profil entre 4 930 et 4 950 m du centre sont des inventions. La corniche appartient au décor du premier plateau. Aucun contenu de l’étage suivant n’est chargé.


### Deux mares sur le chemin du canyon

À partir du sud, les herbages ouverts précèdent les mares et la route en ressort avant le canyon. Ce choix suit les [lectures du premier plateau](../../etages/001.md) L044 et L046. Les extraits de *The Next Day* et *The Seventh Day* utilisés ici sont en traduction anglaise. La formulation japonaise reste à contrôler. Les [descriptions des deux récits](../divergences.md#d116) sont compatibles avec une zone humide localisée. Les silhouettes, le microrelief, la palette et les plantes sont des choix du projet. Les distances exactes et le nombre de bras décrivent la promenade, sans valeur de mesure sur les œuvres.

Le premier tablier traverse une eau vert olive entre des grappes de petits épis cuivrés. Les Brumes, plus au nord, ont une eau plus froide et des épis blancs retombants. Les nénuphars ont priorité au milieu des deux chenaux. Les lentilles se regroupent dans les faibles profondeurs. La limite de la tourbe suit la ligne d’eau sur les triangles du terrain. Le chemin sec quitte le deuxième tablier en direction des parois grises. La pente, le profil des madriers, les règles de profondeur à pied et la position des 79 feuilles flottantes de ces deux franchissements restent ceux des essais précédents.


### Un détour au bord de Dalhari

Le repère `hauts` des [données V2](../cartes/001-v2/donnees/reperes.csv) propose une corniche autour de (−1 120 m, −1 757 m) avec un rayon indicatif de 141 m. Ce point relève du dessin du projet. Les [lectures L046 et L051](../cartes/001-v2/donnees/lectures.csv) reprennent des extraits de *The Seventh Day* en anglais. La première décrit l’escarpement gris et les trois franchissements. La seconde porte sur la terrasse de Tolbana et la vallée des moulins. Leur texte japonais reste à vérifier. Les révisions des cartes de lecteurs sont [conservées en D115](../divergences.md#d115). L’ordre retenu d’ouest en est demeure la grotte, le canyon et les ruines.

Dans le jeu, la route haute conserve son axe. Depuis sa position initiale, les sapins masquaient le bord à plus de 300 m. Le point **Corniche de Dalhari** avance de 40 m sur la route, à (−1 078,505 m, −1 752,193 m) sur le plan. Un petit groupe de pierres apparaît au départ. En quittant la voie vers le sud, on peut suivre un sol plus pâle, puis les éclats de schiste. Le bois se referme à mi-chemin. Au sortir des arbres, deux groupes d’aiguilles encadrent la vue sur la plaine en contrebas.

La sente fait 256 m et se termine sur un épaulement à (−926,5 m, −1 562,5 m), à la cote 27,90 m du jeu. L’arrêt est dans **Promenades → Paysages** dans les deux sens. La sente, les rochers, le point de vue et leurs cotes sont des créations pour la marche, extérieures aux trois franchissements. La V2 reste inchangée.

## Contacts au sol et en vol · 0.3.5

Les [cadrages de la 0.3.4](../atelier/feuille-de-route-001.md#finitions-visuelles-en-attente) et les contrôles du modèle du projet ont guidé ces changements. Les couches de schiste et de tuf, les marques d’érosion et les dépôts sont des interprétations locales. Les sources géographiques et le rayon du disque restent inchangés.

**Dalhari et Rata.** Les [cassures](../../outils/plateau/eclats_blender.py) recoupent les grands flancs en conservant les lignes de contact dans le modèle de collision. Les [petites dalles](../../outils/plateau/rocailles.py) suivent les pentes des triangles du jeu. Les plus basses sont purement visuelles. Les épaules de la piste et la sente au-dessus du front restent libres. Les genévriers prennent appui sur le maillage final.

**Ruines du levant.** Les [dernières assises](../../outils/plateau/dalhari_blender.py) se terminent en pans brisés. Les pierres déchaussées et les premières frondes sont calées sur le sol. La ligne des rochers orientaux reçoit des fractures en profondeur. Les deux seuils restent séparés en prévision de leur raccord intérieur.

**Rēzeru.** Dans le [lit sec](../../outils/plateau/eaux.py), le sillon change de bord entre l’amont et l’aval du pont. La comparaison des grilles avant et après trouve 42 nœuds abaissés de 1,182 m au plus. Les dépôts d’ardoise et de grès laissent la rigole centrale dégagée. Les abords dénudés, l’escalier, les huit accès et les cotes des culées restent en place.

**Chute des lacs et district est.** Sur les [gradins du lac](../../outils/plateau/ressauts_blender.py), les pans obliques et les éboulis prolongent les berges de chaque côté de la chute. Le déversoir, l’axe et la nappe gardent leurs cotes. Devant le district est 6, deux lits de bordure décalés et le mélange [gravier, sable et joints](../../jeu/plateau/sol_local.gdshaderinc) précisent la fin de la rue dans le matériau du sol. Les plantations suivent les deux rives sans créer de quai ni de nouvelle traversée.

**Tour et voûte.** Dans le survol de référence, la brume rasante effaçait le plafond en dehors de la bague. La [densité de la voûte](../../jeu/plateau/brume_voute.gdshaderinc) dépend aussi de la hauteur et de la proximité du fût. La transition commence au-dessus de 44 m et atteint son effet maximal à 83 m à proximité de la tour. Le regard au sol, la hauteur du plafond, les limites de visibilité et le logement d’un futur raccord vertical restent inchangés.
