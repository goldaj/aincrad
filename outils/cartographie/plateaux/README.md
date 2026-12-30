# Dessiner et parcourir les plateaux

[Cartes et téléchargements](../../../docs/cartes/README.md#choisir-un-plateau) · [Contrôles de cette édition](controles.md) · [Atelier à l’échelle](../../README.md) · [Méthode documentaire](../../../docs/methode.md)

Dans une copie du dépôt, ouvrez [le lecteur](../../../docs/cartes/index.html#003/etages). Le numéro en haut à gauche donne accès aux cent cartes. Dans les ZIP, gardez les sous-dossiers à côté de `index.html`. La silhouette passe en or sur les plateaux du filtre courant.

## Les 63 créations

**Créations** réunit les 62 rangs pour lesquels le relevé ne permettait aucune implantation du premier SAO, plus la [seconde édition du 058](../../../docs/cartes/058-v2/README.md). La V2 emprunte son motif de lac à *Integral Factor*. Le japonais réédité et le manga rattachent la montagne au [055](../../../docs/cartes/055-v1/README.md). Le lien [Étude écartée](../../../docs/cartes/index.html?archive=058#058) ouvre l’ancien témoin et isole son trajet. La navigation reprend la V2 dès le changement de plateau.

Dans chaque création, **Origine de l’ambiance** présente trois couleurs du [nuancier de l’animé](../../../docs/visuel/nuancier.md), l’épisode, l’instant, le traitement de la lumière et la transformation imaginée. Les 63 disques puisent dans 40 plans différents. Les jeux et les propositions de fans ont leur propre provenance. La fiche du plateau renvoie aux sources avec leur niveau de lecture. Le registre cite les témoins, les solutions écartées et les apports F. S’il existe un lien privé à la seconde exacte dans la fiche visuelle, le registre le reprend. Aucune photographie de l’œuvre ne figure dans les créations.

Le [compilateur](choix.py) fixe la liste de l’édition dans `INVENTES`. Une nouvelle publication documentaire devra faire l’objet d’une décision distincte. Les `lectures.csv` des créations gardent leur en-tête sans numéro L local. Les cotes communes encadrent le dessin, sans établir de lieu. Le losange violet et le triangle doré indiquent respectivement un emprunt à un lecteur et une extrapolation. Chaque fiche de ces motifs sépare le point de départ, le prolongement et la partie inventée. Le carré rose est une invention entière. Les positions et les détails précis valent 0/0 sur ces disques. Les cartes ne changent ni K ni E.

### Composer un trajet

1. Réserver les deux aplombs des voisins. Tracer la liaison principale et choisir une découverte qui exige de changer de point de vue. Au [098](../../../docs/cartes/098-v1/donnees/README.md), les trois portes n’apparaissent séparément qu’en se décalant vers une dalle latérale. Au [053](../../../docs/cartes/053-v1/donnees/README.md), on descend sous la colline pour se retrouver dans la charpente d’un navire retourné.
2. Dessiner les régions jusqu’au bord. [Paysages](paysages.cjs) module la grille de hauteur, les lignes du terrain et la végétation selon la composition. Les six couleurs du dessin sont indépendantes des trois mesures du plan animé. La grille de 10 m ne suffit pas pour donner les marches ou l’épaisseur d’une paroi.
3. Donner une raison de quitter le chemin principal. Exemple au [092](../../../docs/cartes/092-v1/README.md), la rue descend sur trois tours et quatre raccourcis permettent de la traverser. La longueur de cette rue se mesure sur son tracé, celle des raccourcis sur leurs tronçons. Aux [cent colombiers](../../../docs/cartes/038-v1/README.md), les cônes de toiture laissent la tour double reconnaissable au-dessus du pré.
4. Reporter les supports dans [Ouvrages](ouvrages.cjs), puis les détails dans [Décors](../../../docs/cartes/lecteur/decors.js). Les tabliers, l’eau et le sol nu se contrôlent séparément. La planche vectorielle de chaque étage dans [inventions.js](../../../docs/cartes/lecteur/inventions.js) relie les cotes, les axes et les numéros aux repères du même disque. Une coupe de principe ne fixe aucune hauteur officielle.
5. Placer quatre haltes accessibles. Les 252 peintures originales sont des propositions de cadrage. La position des chemins, le nombre d’ouvrages et les cotes viennent des registres, y compris si un tableau simplifie la perspective. La jouabilité, les occultations verticales et la validation visuelle du propriétaire restent à examiner lors du passage en volumes.

## Les quatre cartes libres

Dans **Changer de plateau**, choisissez **Cartes libres**. La sélection du 30 décembre 2026 ajoute les 010, 036, 065 et 066 aux disques du 29 décembre. Chacun possédait un motif situé dans le premier SAO, trop local pour tracer le plateau par recoupement. Cette première extension portait le total à 37 disques. Le 058 et les 62 rangs sans implantation retenue ont ensuite reçu leur propre création.

Sur les quatre cartes, le bouton **Isoler les indices officiels** ne garde que les repères liés à l’œuvre. Les positions restent celles du projet. Les repères ronds signalent un motif attesté et les losanges une proposition de lecteur. **Extrapolé** signale un prolongement explicable par un indice ou une circulation récurrente. **Inventé** correspond à une création sans témoin. Sur les cartes plus anciennes, le triangle conserve son sens initial, qui regroupe les deux formes d’ajout.

- [010 · La vallée des toiles rouges](../../../docs/cartes/010-v1/README.md) relie les aplombs du 009 et du 011. La rue, l’étal et les séchoirs se lisent à trois échelles. Il n’y a pas de château de la bêta à la sortie.
- [036 · Les sept bouches de laiton](../../../docs/cartes/036-v1/README.md) reprend la sortie du 035. La place de transfert s’ouvre sur les herbes. Les deux apports de lecteurs restent à l’ouest.
- [065 · Les cours englouties](../../../docs/cartes/065-v1/README.md) suit une descente sous les murs. Le profil sous les pointillés reste celui du terrain de surface. La [cage des poids](../../../docs/cartes/index.html#065/plan:cage) conduit au [palier du 066](../../../docs/cartes/index.html#066/plan:palier) et réciproquement. Ce passage et la distribution du château sont proposés.
- [066 · Le revers des voûtes](../../../docs/cartes/066-v1/README.md) réserve l’assise des rues au-dessus des noues. Les deux disques partagent un aplomb, avec des zéros verticaux indépendants.

Les seize peintures ont été créées pour les cartes avec ImageGen. Chaque édition conserve la consigne et l’ordre des quatre cadres dans `ambiances.txt`. Aucune ne reproduit une image d’épisode. Les indications de matière et de lumière ne donnent ni adresse ni mesure dans l’œuvre.

## Essayer les cartes

- **Voir une autre échelle.** Zoomez sur les trois troncs de [Zumfut](../../../docs/cartes/index.html#003/zumfut). Dans les plans, ouvrez la place et suivez le numéro d’un arbre. Le repère retrouve le tronc correspondant. Les coupes, élévations et vues éclatées renseignent l’implantation en hauteur.
- **Suivre une route.** Sur le [004](../../../docs/cartes/index.html#004/trajet:0), faites glisser le curseur du profil. La courbe donne le relief sur le tracé. Sur les ponts ou sous une dalle, le sol du modèle peut être très différent de la surface parcourue. À la tour du sud, le niveau 18 mène à la porte froide du 007. Le colimaçon du niveau 20 mène au 005.
- **Entrer dans Rovia au couchant.** Ouvrez [le plan de la ville](../../../docs/cartes/index.html#004/plan:rovia). Le cartouche **Le tour** mène au [circuit des quatre quartiers](../../../docs/cartes/index.html#004/trajet:20). Lancez **Parcourir**, puis appuyez sur **L**. Les deux flèches passent d’un jalon à l’autre. Pour voir la mise à l’eau, ouvrez le cartouche **Chenal**. Dans le [pont de Suribus](../../../docs/cartes/index.html#006/pont), l’escalier borde le tablier. Sur la [voie des marchands](../../../docs/cartes/index.html#050/rue), les câbles et les enseignes traversent la vue à hauteur des toits.
- **Trouver un passage.** Sur le [022](../../../docs/cartes/index.html#022/relier:coral:chalet), remplacez le chalet par un autre repère. La longueur en ligne droite entre le repère et la voie la plus proche reste affichée séparément. Le château des falaises est isolé. Le point d’approche ne valide aucun passage jusqu’à lui.
- **Comparer des appuis.** Sur le [055](../../../docs/cartes/index.html#055/granzam), distinguez le motif décrit dans l’œuvre, le choix du quartier et l’aspect retenu. Depuis un repère, ouvrez un appui puis un autre lieu concerné. Sur une carte, le calque **Confiance** sépare la position de l’aspect. Les pourcentages locaux sont des appréciations du projet. Les valeurs K et E appartiennent à la fiche documentaire de l’étage.
- **Emporter une vue.** La touche **V** lance les quatre haltes du disque. Parcourez les vues avec les flèches. Vous pouvez télécharger une carte postale de 2 160 × 1 440 px indiquant l’emplacement. Le passage au prochain dessin saute les étages sans carte et le hors série. Il ne matérialise aucun escalier entre deux plateaux éloignés.

| Commande | Effet |
|---|---|
| Molette, pincement, touches + et − | Changer d’échelle autour du point visé |
| Glisser, flèches | Déplacer le plan |
| 0, F, R, L | Recentrer, agrandir le cadre, basculer les noms, voir le couchant |
| /, S, C | Rechercher, consulter les appuis, lire la confiance |
| M, B | Mesurer sur le plan, prendre un carré métrique |
| P, V, Échap | Plans, voyage illustré, retour |

Le tirage du disque entier peut conserver les noms ou les enlever. Un plan de lieu s’enregistre en PNG ou en SVG. Une mesure, un itinéraire et un quartier ont leurs propres exports JSON. L’ensemble du dessin et des textes est disponible avec **Exporter**. Le lecteur importe uniquement les données du plateau choisi. La recherche commune emploie les noms, les variantes renseignées, les titres des plans et les cotes. La recherche parcourt aussi les 122 entrées du 001 V2 et les 129 du 002 V1. Le [générateur](choix.py) rapproche leurs noms du registre des lieux, en conservant les identifiants des deux lecteurs. Par exemple, essayez « ホルンカ » ou « ウルバス ». Dans la copie complète, Entrée ouvre directement la fiche. La loupe du bandeau de ces deux lecteurs revient à la recherche du château. Dans l’archive réduite, les résultats des deux premiers plateaux indiquent le téléchargement du ZIP concerné. Les lecteurs antérieurs gardent leurs propres commandes.

Dans un itinéraire ou un trajet entre deux points, **Parcourir** déplace le cadre sur la ligne. Les boutons du bandeau permettent de faire une pause, de choisir un jalon et de changer l’allure. Le curseur du profil permet de reprendre à une distance précise. Une manipulation directe de la carte suspend la lecture. Échap revient au trajet entier. L’allure est celle d’une lecture du dessin. Elle ne sert pas au calcul des temps de déplacement.

## De la source au dessin

Les [fiches des cent étages](../../../README.md#les-cent-étages), le [registre des lectures](../../../docs/lectures.md), les [écarts](../../../docs/divergences.md), les [cotes](../../../docs/cartes/cotes.md) et les [propositions de lecteurs](../../../docs/cartes/lecteurs.md) restent les lieux de l’enquête. Le seuil éditorial et les cas limites sont expliqués [avec les cartes](../../../docs/cartes/README.md#pourquoi-ces-étages). L’aire du disque et la complétude du dessin ne font monter aucun score de connaissance.

Chaque dossier `NNN-v1` contient son choix de géographie. On y retrouve les documents consultés, les vérifications manquantes, l’apport des lecteurs et l’invention propre à chaque repère. La [table du 004](../../../docs/cartes/004-v1/donnees/README.md) donne un exemple. Les sources du premier SAO priment sur les versions dérivées. La série principale prime sur Progressive. Une traduction est provisoire. Dans le hors série, même les points inspirés du récit ancien relèvent du projet. Pour la géographie retenue, voir [le 055](../../../docs/cartes/055-v1/README.md) et [D107](../../../docs/divergences.md#d107).

1. `choix.py` donne un numéro L local aux lectures spatiales du [tableau de priorité](../../../donnees/priorite_jp.csv). `ordre-lectures.txt` fige l’ordre de leur couple passage et sources. Un retrait ou un remplacement demande de réconcilier ses renvois. Les C et les F gardent leur numéro dans le corpus. Une piste conditionnelle seule ne suffit pas à classer un lieu dans les œuvres.
2. [La composition](../../../docs/cartes/003-v1/composition.txt) donne les lieux, les relations, les formes et les limites à respecter. Une seule implantation subsiste par édition. Les longueurs et les surfaces sont des valeurs de projet. Le dessin ne constitue jamais une nouvelle source.
3. [Le terrain](terrain.cjs) applique les consignes particulières des bassins, des lignes d’eau, des crêtes et des sols aux variations de faible amplitude. [La mise en place](dessiner.cjs) organise les voies, franchissements, îlots et emprises. Les réservations de passage, les percées visuelles et certains implants sont explicites, notamment dans les campements. Les formes propres à chaque lieu viennent du [dessin du lecteur](../../../docs/cartes/lecteur/peinture.js) et des [planches](../../../docs/cartes/lecteur/plans.js).
4. Les peintures sont des études originales réalisées avec ImageGen. La première ligne de `ambiances.txt` donne les quatre identifiants dans l’ordre gauche, droite, puis rangée du bas. La suite conserve la consigne de création. Les haltes peuvent se visiter dans un autre ordre. Les octets de la mosaïque retenue font foi pour reproduire le lecteur. Une nouvelle génération varierait. Les fenêtres, le feuillage, l’heure et la perspective peinte ne donnent aucune mesure.
5. Le lecteur propose les images d’origine par les seuls liens déjà présents dans les fiches. L’épisode et le minutage ou le tome et la page restent visibles sur le lieu. Le dépôt privé conserve ces exemplaires. Aucun chargement de ces images au démarrage ou à l’ouverture de la fiche. Seul un clic explicite quitte le lecteur. La référence peut demander une authentification.

## Travailler en mètres

Le centre du plateau est l’origine. X augmente vers l’est, Y vers le sud. Le rayon est la moitié du [diamètre équivalent de conception](../../../donnees/superficies.csv) arrondie aux 10 m les plus proches. La grille de relief garde un nœud au centre. Un échantillon de valeur nulle est hors sol. Ailleurs, l’altitude locale vaut `(valeur − 6400) / 100` mètres. La surface du disque est complète. La grille ne décrit ni le dessous de la dalle, ni les étages d’un bâtiment, ni la garde libre sous un pont.

Les [rues secondaires](ruelles.cjs) sont stockées dans `donnees/traces.json`, dans le tableau `rues`. Les modes `rue`, `quai` et `passerelle` différencient ruelles, quais et petits franchissements. La coupe au droit des façades tient compte de l’orientation et de la largeur. Dans les îlots serrés, le dessin réserve une distance entre les façades en projetant les emprises sur les normales de leurs quatre côtés. Les rues restent des détails locaux. Le calcul du trajet s’appuie sur les tronçons nommés du tableau `voies`. Le profil d’eau n’indique pas de hauteur libre pour passer sous un pont.

Les assises ponctuelles sont données par les paliers de pente dans chaque composition. La rampe de la capitale du 009 conserve le palais à 59 m et répartit la montée sur une plus longue distance. Au 061, la rue des lampes à 37 m rejoint le portail à 57 m devant le vieux château. Le hameau des claies du 048 reste au ras de la berge. L’abri du nord-est du 022 repose sur un replat à 37 m. Ces valeurs servent au contrôle de la grille, sans précision documentaire supplémentaire. Les masses de l’ombrage sont plus larges que les corrections locales d’altitude. Lire la cote ponctuelle, la coupe ou le carré métrique pour étudier une pente.

Les [détails de quartier](../../../docs/cartes/lecteur/bourgs.js) mettent en place les quais et les boutiques de Rovia d’après L009, L010, L012 et L020, la cale d’après L011 et L044 et les deux rives de Suribus d’après L021 à L023 du 006. Les maisons, ferrures, terrasses, couleurs et lumières restent proposées. L004 et L005 du 048 guident la cour de la forge et la place du café. Les câbles et auvents d’Algade s’appuient sur les vues de l’animé citées en L013 et L014 du 050. Les plans détaillés de Rovia et de Collinia reprennent le tracé des rues et les toits du disque.

Les [raccords du 003](../../../docs/cartes/003-v1/atelier.json) prolongent le 002 en (1 320, 4 154) m. Un raccord compare les aplombs, jamais les zéros verticaux de deux dalles. Lorsque le nord du dessin change, la matrice de l’arrivée transforme le point du plan précédent. Le lecteur ne propose de franchissement direct que pour les voisins retenus ou la porte documentée. Les raccords des 057 et 059 désignent le lac du 058 V2. La version antérieure reste hors trajet.

### Écrire une composition

Une ligne commençant par # est un commentaire. Les arguments sont séparés par des espaces et les textes par une barre verticale. Les positions acceptent un identifiant déjà déclaré ou `x,y`. Les décimales du fichier utilisent le point. Une ligne de repère de la première forêt se lit ainsi.

```text
p seuil 1320 4154 seuil 12 1 88/60 7,17,21,22|La porte aux racines|…
```

| Instruction | Usage |
|---|---|
| `titre`, `accroche`, `choix`, `reserve` | Présenter le paysage, la direction du voyage, les choix et les contraintes de la reprise à l’échelle. |
| `p` | Identifiant stable, X, Y, motif, rayon indicatif, rang d’affichage, appréciations position/aspect, appuis, puis nom et description. |
| `7,17,C061,F012` | Exemple de syntaxe des appuis. Les entiers désignent les L de cette édition. Voir le relevé pour chaque attribution. `-` signifie qu’il n’y a pas d’appui, `~` signale un motif inventé malgré un renvoi de contexte. |
| `climat` | Famille du relief, épisode et minute au format mm:ss, six couleurs RVB hexadécimales puis la transformation du décor. Les couleurs de l’animé sont relues à partir de la paire épisode et minutage. |
| `!`, `q` | Pour les cartes libres et les créations, `!` marque une pure invention, sans renvoi documentaire et à 0/0. Sinon la ligne `q identifiant\|point de départ\|extrapolation` complète le repère. Le dernier champ de `p` contient alors la seule partie inventée. |
| `ecarter` | Garder une graphie du registre hors du dessin avec son motif d’exclusion. Le château de la bêta au 010 ne qualifie ni la tour ni son entrée. |
| `n` | Associer la graphie du [registre des lieux](../../../donnees/lieux.csv) à un titre différent sur le plan. |
| `j` | Donner le repère et les clés d’images déjà légendées dans la fiche d’étage. Une seule ligne par lieu, aucune image incorporée. |
| `v` | Donner l’identifiant peint, le titre et le texte d’une halte. Quatre lieux distincts par plateau. |
| `sol`, `z`, `l` | Fixer la palette, la hauteur, le relief, le boisement et les couvertures. Les zones de milieu et d’eau précisent un type, un centre, deux demi-axes et un angle. |
| `e`, `m`, `f` | Tracer un cours d’eau par sa largeur et ses points, un massif par son type, sa largeur, son amplitude et son axe, ou une forme par son type, sa largeur et ses points. |
| `h`, `i` | Créer un palier par son altitude cible, son rayon plat et son raccord. Pour une rampe, indiquer le numéro de voie, la portée latérale et une altitude par point de passage. |
| `r` | Mode, largeur, jalons, titre. La notation `lieu@x,y` conserve le repère à sa place et décale le passage, par exemple devant une façade. |
| `t` | Construire un parcours à partir des numéros des voies dans l’ordre du fichier, à partir de 1. Les extrémités doivent être communes. |

Les [tronçons du profil](../../../docs/cartes/lecteur/reseau.js) sont repérés par leurs distances de début et de fin. Les 101 ponts sur l’eau empruntent les mêmes segments que les voies, dans l’un ou l’autre sens. Au sommet, les deux chaussées du fossé sec se découpent sur les axes d’après leurs extrémités. Les passerelles de quartier hors des axes restent des détails. La bande au-dessus de la courbe distingue la marche, le pont, la navigation, le passage souterrain et le passage variable. Cliquez plusieurs fois sur **Pont** pour voir les deux franchissements du [lac du huitième](../../../docs/cartes/index.html#008/trajet:0). Le vert du profil donne le terrain. La hauteur du tablier reste à définir. La flèche et la barque de la lecture animée ont une taille fixe à l’écran.

Le [calcul de chemin](../../../docs/cartes/lecteur/reseau.js) utilise les sommets communs, dans les deux sens, et la longueur horizontale. Les circuits déjà composés ne sont pas ajoutés une seconde fois. Un simple croisement dessiné ne suffit pas pour changer de voie. Le tracé retient en priorité un jalon de la voie liée au repère. À défaut, il cherche le sommet du réseau le plus proche. La distance d’approche est donnée à part. Pour une voie variable, la carte représente un état possible. Les contrôles portent sur ce réseau, sans simulation de déplacement ni de durée.

Le [plan de la tour du 004](../../../docs/cartes/004-v1/tour.json) et le [pentagone du 006](../../../docs/cartes/006-v1/tour.json) emploient leurs cotes locales. [La préparation des intérieurs](interieurs.py) vérifie la continuité d’un palier au suivant. Les plans du 004 réservent les bifurcations du niveau 10, du niveau 18 et la sortie du niveau 20. Le dixième niveau du 006 est retenu comme dernier niveau dans le dessin. Les autres tours n’héritent d’aucun de ces nombres. Ainsi la galerie documentée au niveau 23 du 040 reste un extrait.

## Reproduire une édition

Ouvrir PowerShell à la racine du dépôt. La fabrication des cartes et les contrôles croisés utilisent Python 3.11 et Node 24. Les bibliothèques de dessin et Playwright Core sont fixées par [le verrou npm](package-lock.json). Prévoir un Chromium compatible dans le cache Playwright ou renseigner `AINCRAD_CHROME` avec le chemin de son exécutable. Les commandes de tracé et de navigation fonctionnent ensuite sans réseau. Les brouillons et les décompressions restent hors du dépôt.

```powershell
$atelier = 'outils/cartographie/plateaux'
$env:AINCRAD_CACHE = Join-Path $env:TEMP 'aincrad-cartes'
New-Item -ItemType Directory -Force -Path $env:AINCRAD_CACHE
npm ci --prefix $atelier
python -B "$atelier/choix.py" 4 6
python -B outils/aincrad.py --carte docs/cartes/004-v1 eclate --serie tour --sortie docs/cartes/004-v1/tour.html
python -B outils/aincrad.py --carte docs/cartes/006-v1 eclate --serie tour --sortie docs/cartes/006-v1/tour.html
node "$atelier/apercu.cjs" 4 6
python -B "$atelier/notices.py"
python -B "$atelier/verifier.py" 4 6
```

- Sans numéro, `choix.py` reprend tous les dossiers possédant une composition. `--lire` recalcule les lectures, repères et métadonnées d’atelier, sans dessin. `--texte` réemploie le fond et les implantations après une correction de texte. Après un changement des emprises, du relief ou des chemins, refaire le dessin complet du plateau concerné.
- `apercu.cjs` produit le plan entier, la vignette et la vue du lecteur. Le 003 produit aussi la vue du sélecteur. On peut examiner un point avec `node "$atelier/apercu.cjs" 22/chalet/plan:chalet`. Les suffixes `/soir` et `/noms` basculent l’éclairage et les toponymes. Pour rafraîchir tous les aperçus, passer la liste des étages compilés en terminant par le 003.
- `notices.py` actualise les guides d’édition, le registre du dessin et les paragraphes de carte des fiches existantes. Il vérifie une empreinte avant de remplacer un passage. En cas d’écart, reprendre les ajouts utiles dans les sources, réconcilier le texte et régénérer le bloc concerné. Les autres paragraphes restent indépendants.
- Le lecteur se lance avec `docs/cartes/index.html`. Le relevé suivant lit séparément les CSV et le relief du dépôt.

```powershell
python -B outils/aincrad.py --carte docs/cartes/004-v1 extraire --lieu rovia --cote 250 --sortie "$env:AINCRAD_CACHE/rovia.json"
python -B "$atelier/notices.py" --verifier
python -B "$atelier/verifier.py"
python -B -m unittest discover -s outils/tests -p "test_eclate.py"
node "$atelier/navigateur.cjs"
```

### Refaire les créations

```powershell
$creations = @(python -B -c "import sys; sys.path.insert(0,'outils/cartographie/plateaux'); import choix; print(*choix.INVENTES,sep=chr(10))")
python -B "$atelier/choix.py" @creations
node "$atelier/apercu.cjs" @creations
node "$atelier/apercu.cjs" --sommaire
python -B "$atelier/notices.py" --creations
python -B "$atelier/notices.py" --creations --verifier
python -B "$atelier/verifier.py"
```

Pour une retouche locale, remplacer `@creations` par les seuls numéros concernés dans les deux commandes de dessin. Le 058 désigne la V2. Le tirage du 038 vérifie qu’il reste bien cent colombiers positionnés sans recouvrir les chemins. La synchronisation `--creations` touche les nouveaux guides, les blocs cartographiques des fiches, les liens des anciennes notices et les lignes de jonction signées ou reconnues. Les paragraphes des autres chantiers sont préservés. Un registre ancien modifié à la main garde sa divergence de signature en attente du chantier documentaire. Ces contrôles ciblés ne recalculent aucun score.

### Refaire les quatre cartes libres

```powershell
python -B "$atelier/choix.py" 10 36 65 66
node "$atelier/apercu.cjs" 10 36 65 66
node "$atelier/apercu.cjs" --sommaire
python -B "$atelier/notices.py" --cartes-libres
python -B "$atelier/notices.py" --cartes-libres --verifier
python -B "$atelier/verifier.py" 10 36 65 66
```

[Ouvrages](ouvrages.cjs) place les volumes au sol avant le calcul des ruelles. [Décors](../../../docs/cartes/lecteur/decors.js) dessine les surfaces portées et les matières aux mêmes coordonnées. Les formes `aile` du 065 et `voute` et `arc` du 066 figurent dans `traces.json`. Le nombre d’emprises de `implantations.csv` ne compte pas les surfaces en surplomb. Pour les quatre cartes, `statut_geometrie` qualifie la forme dessinée. Le motif d’origine et ses limites figurent dans `reperes.csv` aux colonnes `point_depart`, `extrapolation`, `invention`. Le relevé de quartier les conserve sous les clés `pointDepart`, `extrapolation`, `invention`. Le champ `interpretation` reste la description d’ensemble.

Le mode `--cartes-libres` de [notices.py](notices.py) synchronise les fiches et les registres de ces quatre disques, le sommaire, les adresses du livre et les lignes de jonction adjacentes sur les 009, 011 et 035. Il conserve les ajouts manuels des autres chantiers. Une divergence de signature d’un ancien registre reste signalée par le contrôle global. Ce mode ciblé ne rejoue pas le dépouillement.

### Livrer une copie hors connexion

```powershell
$essai = Join-Path $env:AINCRAD_CACHE 'extrait'
python -B "$atelier/autonome.py" --extraire $essai
$env:AINCRAD_LECTEUR = $essai
node "$atelier/navigateur.cjs" --reunis --rapide
$seul = Join-Path $env:AINCRAD_CACHE 'tome3'
python -B -m zipfile -e docs/cartes/Aincrad-Cartes-055-100.zip $seul
$env:AINCRAD_LECTEUR = $seul
node "$atelier/navigateur.cjs" --tome
$complet = Join-Path $env:AINCRAD_CACHE 'integrale'
python -B "$atelier/autonome.py" --integrale $complet --extraire $complet
$env:AINCRAD_LECTEUR = $complet
node "$atelier/navigateur.cjs"
Remove-Item Env:AINCRAD_LECTEUR
```

[Le conditionnement](autonome.py) garde une liste explicite de fichiers, fixe l’ordre et la date des entrées, vérifie les CRC et relit chaque contenu face au fichier source. `--verifier` contrôle les archives existantes. Pour respecter la taille d’un fichier ordinaire sur GitHub, les trois volumes publics couvrent les 003–024, 025–054 et 055–100. Le troisième conserve aussi la première étude du 058. Les ZIP des 001 et 002 restent à part. La copie locale intégrale embarque les deux premiers lecteurs et leurs liens de retour.

Chaque volume contient le même lecteur. Le fichier `plateaux.js` détermine la sélection initiale. Après extraction des trois volumes au même endroit, **J’ai réuni les 3 ZIP** ajoute `?reunis=1` à l’adresse et donne accès aux 98 disques, quel que soit le dernier volume extrait. Pour le contrôle séparé, répéter le bloc de `$seul` dans un dossier vide pour chacun des deux autres volumes. Pour les contrôles du dépôt, ne pas définir `AINCRAD_LECTEUR`. Le délai des interactions se règle en millisecondes avec `AINCRAD_DELAI_MS` pendant les essais sur poste partagé.

Pour la diffusion publique, le sélecteur utilise deux vignettes de 180 px générées par `apercu.cjs --sommaire`. Le relief du ZIP est encodé sans perte. À chaque nœud, on mémorise l’écart à la somme du voisin de gauche et du voisin du haut diminuée du voisin diagonal, avec zéro hors grille. Chaque écart signé est ramené à un entier positif ou nul, puis encodé par groupes de sept bits et compressé en gzip. La lecture reconstitue exactement le R16. Le contrôle `navigateur.cjs` compare le tableau obtenu aux octets du terrain de chaque édition. Les fichiers sources et le ZIP intégral conservent le codage usuel.

### Tirer le livre

Le livre reprend les fonds du navigateur et les fichiers `ensemble.webp` des deux premiers lecteurs. Les noms, placés en points typographiques, évitent leurs voisins. Quand il manque de la place, seuls les premiers rangs apparaissent. La ligne cuivrée et sa courbe décrivent un trajet choisi sur chaque disque. Le 001 suit le chemin d’Horunka jusqu’à Tolbana. Les 128 dessins et les 30 niveaux des tours du 004 et du 006 restent vectoriels. Le sommaire de la page 2 dessert les cent cartes. La page 3 reprend la coupe schématique du château. Les pages 4 à 7 proposent chacune 25 entrées illustrées. Les 63 créations ont en plus une page de quatre haltes avec les couleurs de départ et les choix du dessinateur. Dans les deux dessins de la porte cachée, le cartouche, la porte, sa légende et le pied de page sont cliquables. Au 065 et au 066, le cartouche et le pied de page donnent accès à la planche de l’autre côté de la dalle.

[Tirages](tirages.cjs) emploie le Chromium du lecteur. [Montage et relecture](livre.py) utilisent ReportLab 4.4.10, pypdf 6.21.4 et pypdfium2 5.13.0. Le livre emploie les polices Windows Georgia et Segoe UI. Yu Gothic Medium (`YuGothM.ttc`) conserve les signatures des contributeurs en japonais et en chinois. `--polices` accepte un dossier contenant ces fontes.

```powershell
$presse = Join-Path $env:AINCRAD_CACHE 'impression'
$lecture = Join-Path $env:AINCRAD_CACHE 'lecture'
node "$atelier/tirages.cjs" $presse
python -B "$atelier/livre.py" $presse "$presse/Aincrad.pdf"
node "$atelier/tirages.cjs" $presse --lecture $lecture
python -B "$atelier/livre.py" $lecture docs/cartes/Aincrad.pdf
python -B "$atelier/livre.py" $lecture docs/cartes/Aincrad.pdf --verifier
```

Le fond de presse fait 2 816 px de côté, celui de lecture 1 480 px. La mise en page, les renvois et les dessins vectoriels sont communs. Les deux éditions utilisent les mêmes registres et les mêmes choix. Pour une impression à taille native, choisir le format A3 paysage. La barre d’échelle reste utilisable après une réduction proportionnelle.

Pour préparer une vue d’ensemble à valider, l’option `--mosaique` assemble les fonds sans leurs noms de lieux. Les 63 créations ont toutes le même diamètre à l’impression. Cette planche locale sert à comparer leurs silhouettes. Pour les distances, utiliser les échelles du livre.

```powershell
python -B "$atelier/livre.py" $lecture "$lecture/mosaique.pdf" --mosaique
pdftoppm -jpeg -jpegopt quality=94 -r 180 -singlefile "$lecture/mosaique.pdf" "$lecture/Aincrad"
```

## Lectures techniques appliquées

- Pour ces créations, le [tutoriel de Red Blob Games sur le relief](https://www.redblobgames.com/maps/terrain-from-noise/) aide à distinguer le bruit de détail des crêtes obtenues en repliant un champ par sa valeur absolue. Les lits de rivière et les emprises restent tracés à la main.
- Le [découpage d’un dessin avec Canvas](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Compositing) sert à limiter un motif à une emprise, puis à restituer le contexte du disque. Les [motifs répétables en SVG](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Patterns) ont guidé le calage des hachures de planches. Chaque planche garde des identifiants distincts lors de l’assemblage.

- [Red Blob Games · Terrain from noise](https://www.redblobgames.com/maps/terrain-from-noise/) a guidé le mélange de fréquences sur les versants. La position des passes, bassins et seuils vient de chaque composition.
- Le [tutoriel Canvas de MDN](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas) a servi pour préparer de petits motifs réutilisables hors écran et limiter le dessin au champ visible.
- Au 100, les exemples de [détourage](https://developer.mozilla.org/fr/docs/Web/API/Canvas_API/Tutorial/Compositing) et de [courbes de Bézier](https://developer.mozilla.org/fr/docs/Web/API/Canvas_API/Tutorial/Drawing_shapes) de MDN ont servi à limiter les rosettes au cadre des deux parterres et à tracer les haies du levant. Le contexte est restauré après chaque motif.
- Les exemples SVG de MDN sur [les coordonnées](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Positions) et [les motifs](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Patterns) ont servi à conserver une même fenêtre de dessin et des textures en unités fixes lors de l’agrandissement et de l’export.
- Le [tutoriel Canvas sur les transformations](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Transformations) sert à isoler la rotation des auvents et des toits. Chaque tracé retrouve le repère général à la sortie du groupe.
- Les [chemins SVG et leurs arcs](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Paths) ont guidé le sens des demi-ellipses de pierre dans la coupe des berceaux.
- Le [relief par bruit de Red Blob Games](https://www.redblobgames.com/maps/terrain-from-noise/) a guidé le calcul des crêtes par valeur absolue. La hauteur et la couleur des épis suivent la même courbe perturbée au 036.
- [Jamis Buck · Growing Tree](https://weblog.jamisbuck.org/2011/1/27/maze-generation-growing-tree-algorithm.html) a inspiré la croissance des embranchements dans la tour du canyon. Les galeries imposées et les points d’arrivée gardent leurs propres contraintes.
- Les [fonctions de navigation de ReportLab](https://docs.reportlab.com/reportlab/userguide/ch4_pdffeatures/) ont guidé la pose des signets et des liens internes. La [documentation pypdf](https://pypdf.readthedocs.io/en/stable/user/merging-pdfs.html) explique le partage de ressources entre pages importées. Chaque dessin imprimé conserve son repère dans un objet Form.
