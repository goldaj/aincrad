# Cotes, décomptes et limites de lecture

[Atlas](../../README.md) · [Données en CSV](../../donnees/cotes.csv) · [Lire les coupes](echelles.md) · [Méthode](../methode.md) · [Catalogue](../sources/README.md) · [Exemplaires transmis](../lectures.md) · [Écarts par source](../divergences.md)

**281 lignes**, dont **235 longueurs, hauteurs ou distances**. Ce relevé compare les passages pour **20 numéros d’étage**, les règles du château et un essai d’ascension sans lieu certain. Une scène peut donner plusieurs axes, plusieurs unités ou plusieurs traductions. Le décompte inclut les variantes. Seule la [grille de connaissance](../methode.md) sert aux notes des étages.

Le périmètre couvre les cotes relevées dans le corpus littéraire, les documents de comparaison qui éclairent ces mêmes lieux et certains décomptes utiles pour dessiner une pièce, un volume ou un passage. Les jeux, les autres mondes et les dimensions des maquettes d’exposition sont documentés dans leurs propres dossiers. Aucun chiffre n’est tiré d’une mesure en pixels.

## Sommaire

[Château](#structure-commune) · [Indéterminé](#lieu-indéterminé) · [001](#étage-001) · [002](#étage-002) · [003](#étage-003) · [004](#étage-004) · [005](#étage-005) · [006](#étage-006) · [007](#étage-007) · [008](#étage-008) · [022](#étage-022) · [035](#étage-035) · [039](#étage-039) · [040](#étage-040) · [046](#étage-046) · [048](#étage-048) · [050](#étage-050) · [055](#étage-055) · [056](#étage-056) · [058](#étage-058) · [061](#étage-061) · [074](#étage-074)

## Comment lire les valeurs

| Statut | Lignes | Utilisation |
|---|---:|---|
| Référence | 5 | Lecture du texte japonais de la série principale pour l’objet indiqué. |
| Complément | 50 | Texte japonais de Progressive ou d’une annexe, ou légende de carte japonaise. Respecter les limites des romans SAO. |
| Provisoire | 162 | Texte traduit utilisable avec réserve. Vérifier la phrase dans l’original japonais. |
| À vérifier | 27 | Mesure concurrente ou conditionnelle, rapportée de mémoire, ponctuelle ou d’axe incertain. Lire la dernière colonne. |
| Variante | 37 | Autre version, chiffre non retenu, lecture automatique ou indication de lecteur. Conserver pour comparaison. |

Les signes >, <, ≥ et ≤ indiquent une borne. Le signe ≈ conserve une estimation. Une valeur sans signe reprend le nombre annoncé, sans garantie de précision. La notation « 7 à 8 » indique une plage. Les noms d’unité anglais sont abrégés en ft pour le pied, in pour le pouce, yd pour le yard et mi pour le mile.

Dans le CSV, **valeur_1** et **metres_1** désignent le premier nombre, jamais une valeur minimale par défaut. Les colonnes de rang 2 contiennent la seconde extrémité d’une plage. Le sens vient de **relation** et de **lecture**. Les fractions restent lisibles dans la colonne de lecture. Les conversions métriques sont données pour le tri, au plus à six décimales. Aucune conversion en mètres linéaires des surfaces, volumes, pourcentages, rangs et nombres d’objets. Les tatamis désignent une comparaison de surface sans convention géométrique arrêtée.

Pour un conflit, ouvrir le dossier D indiqué. Les identifiants de source renvoient à leur édition ou à la concordance des exemplaires. Certaines pages ont seulement été consultées par passage indexé. Le [catalogue](../../donnees/sources.csv) précise le type d’accès. Les chiffres seuls ne décident pas d’un arbitrage.

## Structure commune

[Enveloppe](../chateau.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C001 | **Aincrad**<br>Plateaux superposés | **100 plateaux** | SAO japonais<br>Référence | [EX1](../sources/dengeki.md#ex1) · [EX33](../sources/dengeki.md#ex33)<br>SAO 1, prologue et ch. 3, partie 3 | Le plateau d’entrée est inclus. Le 100ᵉ ne porte pas de plafond commun. [D66](../divergences.md#d66) |
| C002 | **Sous-face de la dalle**<br>Hauteur usuelle hors sommet | **≈ 100 m** | Progressive japonais<br>Complément | [BJP9](https://booklive.jp/product/index/title_id/382778/vol_no/009) · [JP9SONY](https://ebookstore.sony.jp/title/10237007/id/LT000219500003045715/)<br>Nocturne, ch. 1 | La prairie du 1ᵉʳ donne un témoin direct dans SAO. Ne pas en déduire le pas vertical des plateaux. [D03](../divergences.md#d03) · [D173](../divergences.md#d173) |

[Sommaire](#sommaire)

## Lieu indéterminé

[Enveloppe](../chateau.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C003 | **Pilier de bordure**<br>Ascension avant arrêt | **≈ 80 m** | SAO traduit<br>À vérifier | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires) · [ZN2D](https://www.bookwalker.com.tw/search?detail=1&m=3&order=rank&series=766)<br>T2 §1568–1586, [F2 p. 170–171 relues](../sources/sao-1-2.md#relecture-séquentielle-du-pdf-f2--pages-169176), souvenir rapporté au 22ᵉ | Essai dans une zone rocheuse sans numéro vérifié. Ni hauteur du pilier, ni hauteur d’arbre. [D243](../divergences.md#d243) |

[Sommaire](#sommaire)

## Étage 001

[Fiche](../../etages/001.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C004 | **Base du château**<br>Diamètre | **≈ 10 km** | SAO japonais<br>Référence | [EX1](../sources/dengeki.md#ex1)<br>SAO 1, prologue | Diamètre du disque. La paroi extérieure et les falaises peuvent rendre une partie du disque impraticable. [D88](../divergences.md#d88) |
| C005 | **Plaine**<br>Hauteur de la dalle du 2ᵉ | **100 m** | SAO japonais<br>Référence | [EX24](../sources/dengeki.md#ex24) · [V5](../sources/sao-1-2.md#relecture-séquentielle-du-pdf-v5--pages-1724)<br>SAO 1, ch. 2, partie 4 ; V5 p. 19 et 21 | Depuis la plaine sous la brume violette. V5 répète 100 m au-dessus de la place centrale ; témoin parallèle non indépendant. Épaisseur de la dalle inconnue. [D03](../divergences.md#d03) · [D173](../divergences.md#d173) |
| C006 | **Base du château**<br>Diamètre | **≈ 10 km** | SAO traduit<br>Provisoire | [T1](../lectures.md#concordance-des-exemplaires) · [V5](../lectures.md#concordance-des-exemplaires) · [F1](../lectures.md#concordance-des-exemplaires) · [F10](../lectures.md#concordance-des-exemplaires) · [T3 §804–805](../sources/retours.md#relecture-séquentielle-du-témoin-t3--8011000)<br>T1 §4, V5 p. 4, F1 p. 9, F10 p. 209, T3 §804–805 | Le souvenir du tome 10 compare deux formes. Les villes des deux mondes restent distinctes. T3 : comparaison arrondie en ALO 50 km / 5, pas une nouvelle mesure. [D88](../divergences.md#d88) |
| C007 | **Base du château**<br>Largeur | **> 6 mi**<br>seuil à 9656,064 m | SAO traduit<br>Provisoire | [EN8D](https://yenpress.com/titles/9780316560979-sword-art-online-8-light-novel)<br>SAO 8, ouverture de The First Day | Seuil arrondi en anglais, compatible avec les 10 km du prologue. [D88](../divergences.md#d88) |
| C008 | **Cité du Départ**<br>Part du disque | **≈ 20 %** | SAO traduit<br>Provisoire | [T1](../lectures.md#concordance-des-exemplaires) · [V5](../lectures.md#concordance-des-exemplaires) · [F1](../lectures.md#concordance-des-exemplaires) · [EN1A](https://yenpress.com/titles/9780316371247-sword-art-online-1-aincrad-light-novel) · [ZN1A](https://www.bookwalker.com.tw/product/5087)<br>T1 §511, V5 p. 36, F1 p. 59 | Indication prioritaire en attendant la phrase japonaise. Ne fournit pas un contour. [D67](../divergences.md#d67) · [D238](../divergences.md#d238) |
| C009 | **Cité du Départ**<br>Largeur du demi-cercle | **> 0,5 mi**<br>seuil à 804,672 m | SAO traduit<br>Provisoire | [EN8D](https://yenpress.com/titles/9780316560979-sword-art-online-8-light-novel)<br>SAO 8, ouverture de The First Day | Borne inférieure dans la traduction. Le périmètre exact auquel la narration se réfère reste à vérifier. [D67](../divergences.md#d67) |
| C010 | **Base du château**<br>Diamètre | **≈ 10 km** | Progressive japonais<br>Complément | [EXP3](../sources/dengeki.md#exp3)<br>Aria §3, avant la description des régions | Ordre de grandeur retrouvé aux 5ᵉ et 6ᵉ. Aucun taux de diminution constant ne s’en déduit. [D88](../divergences.md#d88) |
| C011 | **Base du château**<br>Superficie | **≈ 80 km²** | Progressive japonais<br>Complément | [EXP3](../sources/dengeki.md#exp3)<br>Aria §3, présentation du premier plateau | Estimation du dessin général. Ni surface de la prairie ni mesure du terrain praticable. [D88](../divergences.md#d88) |
| C012 | **Cité du Départ**<br>Diamètre du rempart en demi-cercle | **≈ 1 km** | Progressive japonais<br>Complément | [EXP3](../sources/dengeki.md#exp3)<br>Aria §3, extrémité sud | Enceinte décrite par Aria seulement. Ne pas l’appliquer à la superficie urbaine du premier roman. [D67](../divergences.md#d67) |
| C013 | **Tour du nord**<br>Diamètre | **≈ 300 m** | Progressive japonais<br>Complément | [EXP3](../sources/dengeki.md#exp3)<br>Aria §3, extrémité nord | Ce diamètre ne s’applique pas à la tour étroite du 5ᵉ. [D79](../divergences.md#d79) |
| C014 | **Tour du nord**<br>Hauteur | **≈ 100 m** | Progressive japonais<br>Complément | [EXP3](../sources/dengeki.md#exp3)<br>Aria §3, extrémité nord | La hauteur extérieure ne donne pas les hauteurs libres des étages intérieurs. [D03](../divergences.md#d03) · [D79](../divergences.md#d79) |
| C015 | **Tolbana**<br>Traversée du bourg | **≈ 200 m** | Progressive japonais<br>Complément | [EXP3](../sources/dengeki.md#exp3) · [EXP5](../sources/dengeki.md#exp5)<br>Aria, présentation du bourg, parallèle G1 §131 | D’un bout à l’autre dans la vallée. Le récit ne donne pas de second axe. |
| C016 | **Bois de Tolbana**<br>Diamètre de la clairière | **≈ 7 à 8 m** | Progressive japonais<br>Complément | [EXP2](../sources/dengeki.md#exp2)<br>Aria §2, parallèle S §81 et G1 §82 | La prairie au pied de la tour est un autre objet. |
| C017 | **Bois de Tolbana**<br>Vue vers la tour | **≈ 100 m** | Progressive japonais<br>Complément | [EXP2](../sources/dengeki.md#exp2)<br>Aria §2, parallèle S §81–86 et G1 §82–87 | La tour est à gauche du regard. Orientation absolue inconnue. |
| C018 | **Ferme à l’est de Tolbana**<br>Surface de la pièce commune | **≥ 20 tatamis** | Progressive traduit<br>Provisoire | [S](../lectures.md#concordance-des-exemplaires) · [G1](../lectures.md#concordance-des-exemplaires)<br>Aria, S §514 et G1 §509 | Unité de comparaison. Taille du tatami et revêtement du sol non spécifiés. [D68](../divergences.md#d68) |
| C019 | **Ferme à l’est de Tolbana**<br>Longueur de la cuve | **≈ 2 m** | Progressive traduit<br>Provisoire | [S](../lectures.md#concordance-des-exemplaires) · [G1](../lectures.md#concordance-des-exemplaires)<br>Aria, S §536 et 542, G1 §535 | Cuve en céramique. Aucune contenance empruntée à celle du 22ᵉ. |
| C020 | **Tour du nord**<br>Niveaux internes | **20 niveaux** | Progressive traduit<br>Provisoire | [G1](../lectures.md#concordance-des-exemplaires) · [S](../lectures.md#concordance-des-exemplaires)<br>Aria, G1 §740, S §730–751 | Rang du dernier niveau. Le total n’impose aucune hauteur d’étage uniforme. [D79](../divergences.md#d79) |
| C021 | **Tour du nord**<br>Largeur de la dernière salle | **≈ 20 m** | Progressive traduit<br>Provisoire | [S](../lectures.md#concordance-des-exemplaires) · [G1](../lectures.md#concordance-des-exemplaires)<br>Aria, S §751 et G1 §740 | Entre les murs latéraux, indépendamment du diamètre de la tour. [D46](../divergences.md#d46) |
| C022 | **Tour du nord**<br>Profondeur de la dernière salle | **≈ 100 m** | Progressive traduit<br>Provisoire | [S](../lectures.md#concordance-des-exemplaires) · [G1](../lectures.md#concordance-des-exemplaires)<br>Aria, S §751 et G1 §740 | De l’entrée au fond. La perspective fait paraître la salle plus grande. [D46](../divergences.md#d46) |
| C023 | **Grotte de la traversée nord-ouest**<br>Dernière bande de prairie | **< 20 m** | Annexe traduite<br>Provisoire | [SSC7](https://sao-p.net/novelty/)<br>The Seventh Day, sortie des bois | De la lisière au ressaut presque vertical. |
| C024 | **Grotte de la traversée nord-ouest**<br>Largeur de la grande salle | **≈ 20 m** | Annexe traduite<br>Provisoire | [SSC7](https://sao-p.net/novelty/)<br>The Seventh Day, entrée dans la grande salle | La voûte et les autres galeries restent sans cote. |
| C025 | **Grotte de la traversée nord-ouest**<br>Profondeur de la grande salle | **≈ 35 m** | Annexe traduite<br>Provisoire | [SSC7](https://sao-p.net/novelty/)<br>The Seventh Day, entrée dans la grande salle | Longueur horizontale interne, indépendante de la profondeur d’enfouissement. |
| C026 | **レーゼル**<br>Parvis restant avant le vide | **> 10 m** | Livret de film traduit<br>Variante | [MSZH](https://sao-p.net/aria/bddvd/)<br>Memorable Song §§2–3 | Depuis la position du regard. Le parvis est ouvert à cet endroit. [D162](../divergences.md#d162) |
| C027 | **Cité du Départ**<br>Part du disque | **≈ 30 %** | Version Web traduite<br>Variante | [WEB01](https://reekilynn.github.io/ultdonline/sao-web/)<br>Ancienne rédaction traduite, §144 | Ville au nord dans ce témoin. Le texte édité la situe au sud. [D238](../divergences.md#d238) |
| C028 | **Sous le palais de Fer Noir**<br>Part de la distance déjà parcourue | **≈ 70 %** | SAO japonais<br>À vérifier | [BJU107](https://booklive.jp/product/index/title_id/20055902/vol_no/107)<br>SAO 2, fascicule 107, première page | Le trait de galerie est absent. Ce pourcentage ne décrit aucune longueur totale ni fraction d’un plan relevé. [D271](../divergences.md#d271) |
| C029 | **Sous le palais de Fer Noir**<br>Progression dans la branche gauche | **≈ 10 m** | SAO traduit<br>À vérifier | [F2](../lectures.md#concordance-des-exemplaires) · [ZN2F](https://www.bookwalker.com.tw/search?detail=1&m=3&order=rank&series=766)<br>F2 p. 254, Rosée matinale, juste avant le seuil | Distance parcourue après le croisement. Ne fixe ni la longueur du couloir ni la distance au seuil. [D271](../divergences.md#d271) |
| C030 | **Salle souterraine protégée**<br>Ouverture de la pièce carrée | **1 entrée** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires) · [ZN2F](https://www.bookwalker.com.tw/search?detail=1&m=3&order=rank&series=766)<br>T2 §2465, F2 p. 262 | Seul accès décrit. Ni le côté du carré ni celui du bloc central n’est coté. [D60](../divergences.md#d60) |

[Sommaire](#sommaire)

## Étage 002

[Fiche](../../etages/002.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C031 | **Taran**<br>Fenêtre vers l’étal nord-ouest | **> 20 m** | Progressive japonais<br>Complément | [BJP1](https://booklive.jp/product/index/title_id/382778/vol_no/001)<br>Rondo §9, place orientale | Distance oblique depuis le sud-ouest. L’altitude de la fenêtre est inconnue. |
| C032 | **Taran**<br>Volume bâti relatif | **> 2 fois** | Progressive japonais<br>Complément | [BJP1](https://booklive.jp/product/index/title_id/382778/vol_no/001) · [JP1SONY](https://ebookstore.sony.jp/title/10237007/id/LT000060776000574704/)<br>Rondo §9, comparaison au bourg de plaine | À surface au sol comparable. Aucun coefficient donné pour une façade isolée. |
| C033 | **Descente vers Urbus**<br>Décompte de marches | **48 marches** | Progressive traduit<br>À vérifier | [G1](../lectures.md#concordance-des-exemplaires) · [S](../lectures.md#concordance-des-exemplaires)<br>Fin d’Aria, G1 §1150–1155 et S §1173–1178 | La volée ou l’ensemble selon la lecture. Ne pas en déduire la pente. [D160](../divergences.md#d160) |
| C034 | **Champ d’arrivée**<br>Distance vers Urbus | **≈ 1 km** | Progressive traduit<br>Provisoire | [G1](../lectures.md#concordance-des-exemplaires) · [S](../lectures.md#concordance-des-exemplaires)<br>Fin d’Aria, G1 §1080–1082 et S §1107–1109 | À distinguer de la descente elle-même. [D160](../divergences.md#d160) |
| C035 | **Urbus**<br>Diamètre de la mesa | **300 m** | Progressive traduit<br>Provisoire | [G2](../lectures.md#concordance-des-exemplaires)<br>Interlude §2–4 | Emprise de la montagne évidée. Épaisseur de la couronne inconnue dans ce passage. [D163](../divergences.md#d163) |
| C036 | **Urbus**<br>Largeur de l’arche de transfert | **5 m** | Progressive traduit<br>Provisoire | [G2](../lectures.md#concordance-des-exemplaires)<br>Interlude §9–10 et 13 | Arche en pierres superposées. Ne vaut ni pour la hauteur ni pour la terrasse. [D163](../divergences.md#d163) |
| C037 | **Vallon à l’ouest d’Urbus**<br>Hauteur du replat | **≈ 5 m** | Progressive traduit<br>Provisoire | [G2](../lectures.md#concordance-des-exemplaires)<br>Interlude §37–38 et 49 | La descente confirme le sens vertical de la mesure. La crête est distincte. |
| C038 | **Jardin de la cabane**<br>Hauteur du rocher | **≈ 2 m** | Progressive traduit<br>Provisoire | [G2](../lectures.md#concordance-des-exemplaires)<br>Interlude §138 | Bloc extérieur et ponctuel. |
| C039 | **Jardin de la cabane**<br>Diamètre du rocher | **≈ 1,5 m** | Progressive traduit<br>Provisoire | [G2](../lectures.md#concordance-des-exemplaires)<br>Interlude §138 | Ne donne ni l’épaisseur ni la hauteur des parois voisines. |
| C040 | **Marome**<br>Distance au sud-est d’Urbus | **≈ 3 km** | Progressive traduit<br>Provisoire | [RP1](https://bookwalker.jp/de3c94fe1c-592c-4801-b079-59ec05f68b1f/) · [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, achats à Urbus | Deux traductions ; [Curable Pain JP, p. 4–15](https://sao-p.net/bddvd/sample/) p. 14 corrobore la valeur dans la version film. Le texte relatif à la forge pose une autre question. [D07](../divergences.md#d07) |
| C041 | **Ravin au sud-ouest d’Urbus**<br>Dimension associée à la gorge | **≈ 30 ft**<br>conversion 9,144 m | Progressive traduit<br>À vérifier | [EP1](https://yenpress.com/titles/9780316259361-sword-art-online-progressive-1-light-novel)<br>Rondo, approche du pont naturel | Axe à confirmer en japonais. La traduction chinoise indique une profondeur voisine de 10 m. [D276](../divergences.md#d276) |
| C042 | **Seuil d’arrivée**<br>Hauteur au-dessus du terrain | **> 50 m** | Livret de film JP lu<br>Variante | [CPZH](https://sao-p.net/bddvd/) · [CPJP](https://sao-p.net/bddvd/sample/) p. 10<br>Curable Pain §2 | Mesure issue du livret, sans correspondance démontrée avec le compte des marches. [D160](../divergences.md#d160) |
| C043 | **Seuil d’arrivée**<br>Hauteur de la dalle du 3ᵉ | **100 m** | Livret de film JP lu<br>Variante | [CPZH](https://sao-p.net/bddvd/) · [CPJP](https://sao-p.net/bddvd/sample/) p. 10<br>Curable Pain §2 | Hauteur commune au-dessus du terrain, distincte de celle du seuil. [D160](../divergences.md#d160) |
| C044 | **Urbus**<br>Diamètre de la mesa | **300 m** | Livret de film JP lu<br>Variante | [CPZH](https://sao-p.net/bddvd/) · [CPJP](https://sao-p.net/bddvd/sample/) p. 13<br>Curable Pain, profil de la ville | À comparer à l’interlude du roman. [D163](../divergences.md#d163) |
| C045 | **Urbus**<br>Périmètre de la mesa | **≈ 940 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, profil de la ville | Longueur autour de la montagne. Ni traversée de la ville ni longueur de rue. [D163](../divergences.md#d163) |
| C046 | **Urbus**<br>Hauteur de la paroi | **≈ 40 m** | Livret de film JP lu<br>Variante | [CPZH](https://sao-p.net/bddvd/) · [CPJP](https://sao-p.net/bddvd/sample/) p. 13<br>Curable Pain, vue de la crête | La montée souterraine à l’échelle part de plus bas. [D164](../divergences.md#d164) |
| C047 | **Urbus**<br>Largeur de la crête | **< 5 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, sortie à l’air libre | Section du rebord annulaire. [D164](../divergences.md#d164) |
| C048 | **Urbus**<br>Diamètre de la dalle centrale | **≈ 10 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, sortie puis vue des ponts | Le livret évoque aussi un peu plus de 10 m. Le disque surplombe la place. [D163](../divergences.md#d163) |
| C049 | **Urbus**<br>Épaisseur de la dalle centrale | **≈ 1 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, observation de la dalle | Ne s’applique pas au plafond de l’étage. [D163](../divergences.md#d163) |
| C050 | **Urbus**<br>Ponts vers la dalle | **7 ponts** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, vue depuis la couronne | Disposition angulaire inconnue. [D163](../divergences.md#d163) |
| C051 | **Urbus**<br>Largeur des ponts | **< 2 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, vue depuis la couronne | Ne donne aucune longueur de franchissement. [D163](../divergences.md#d163) |
| C052 | **Urbus, quartier nord**<br>Maison vers paroi | **≈ 50 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, plan de la porte nord | Décalage horizontal entre la maison et la paroi. [D164](../divergences.md#d164) |
| C053 | **Maison abandonnée**<br>Hauteur de l’ouverture | **1 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, paroi mobile | Ouverture basse avant les marches. [D164](../divergences.md#d164) |
| C054 | **Maison abandonnée**<br>Largeur de l’ouverture | **80 cm** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, paroi mobile | La section de la galerie reste inconnue. [D164](../divergences.md#d164) |
| C055 | **Maison abandonnée**<br>Marches vers la galerie | **20 marches** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, descente | Aucune hauteur de contremarche fournie. [D164](../divergences.md#d164) |
| C056 | **Galerie sous Urbus**<br>Longueur du passage | **> 50 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, progression à l’horizontale | Du bas des marches vers l’échelle, sans certitude sur l’axe. [D164](../divergences.md#d164) |
| C057 | **Galerie sous Urbus**<br>Montée à l’échelle | **≈ 50 m** | Livret de film traduit<br>Variante | [CPZH](https://sao-p.net/bddvd/)<br>Curable Pain, remontée à la crête | Estimation au ressenti depuis le sous-sol. [D164](../divergences.md#d164) |
| C070 | **Urbus**<br>Première halte après la porte sud | **≈ 10 m** | Progressive traduit<br>Provisoire | [G2](../lectures.md#concordance-des-exemplaires)<br>Interlude §3–4 | Depuis la porte, avant la course vers la place. Ces dix mètres ne donnent pas la longueur de la rue. |
| C259 | **Ravin au sud-ouest d’Urbus**<br>Profondeur | **≈ 10 m** | Progressive traduit<br>Provisoire | [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, franchissement sur le pont de pierre | Profondeur selon le chinois. Largeur et portée inconnues. [D276](../divergences.md#d276) |
| C260 | **Cuvette des pâtures**<br>Grand axe | **≈ 200 m** | Progressive traduit<br>Provisoire | [RP1](https://bookwalker.jp/de3c94fe1c-592c-4801-b079-59ec05f68b1f/) · [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, vue depuis la mesa | Axe d’une ellipse décrite depuis la hauteur. Pas de cap. [D276](../divergences.md#d276) · [D277](../divergences.md#d277) |
| C261 | **Cuvette des pâtures**<br>Petit axe | **≈ 50 m** | Progressive traduit<br>Provisoire | [RP1](https://bookwalker.jp/de3c94fe1c-592c-4801-b079-59ec05f68b1f/) · [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, vue depuis la mesa | Largeur de la cuvette et non du défilé qui lui succède. [D276](../divergences.md#d276) · [D277](../divergences.md#d277) |
| C262 | **Vers le dernier village**<br>Distance au sud-est | **≈ 1 km** | Progressive traduit<br>À vérifier | [RP1](https://bookwalker.jp/de3c94fe1c-592c-4801-b079-59ec05f68b1f/) · [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, vue de la tour au-delà de la forêt | Origine locale sur le chemin, non localisée par rapport à Marome. [D277](../divergences.md#d277) |
| C263 | **Tour aux cornes**<br>Hauteur jusqu’à la sous-face | **≈ 100 m** | Progressive traduit<br>Provisoire | [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, vue au loin | Selon le chinois. Pluriel dans RP1. Ne pas appliquer cette hauteur au seul escalier de sortie. [D79](../divergences.md#d79) · [D278](../divergences.md#d278) · [D281](../divergences.md#d281) |
| C264 | **Tour aux cornes**<br>Diamètre | **≈ 250 m** | Progressive traduit<br>Provisoire | [ZP1](https://www.sanmin.com.tw/product/index/004578526) · [RP1](https://bookwalker.jp/de3c94fe1c-592c-4801-b079-59ec05f68b1f/)<br>Rondo, vue à travers la brume | Diamètre de la tour. Ne pas le confondre avec celui de la mesa d’Urbus. [D79](../divergences.md#d79) · [D278](../divergences.md#d278) |
| C265 | **Tour aux cornes**<br>Niveaux internes | **20 niveaux** | Progressive traduit<br>Provisoire | [EP1](https://yenpress.com/titles/9780316259361-sword-art-online-progressive-1-light-novel)<br>Rondo §10, repère anglais 309 | Décompte interne. Le nombre de volées de la spirale n’en découle pas. [D278](../divergences.md#d278) |
| C266 | **Tour aux cornes, arène**<br>Diamètre de la salle | **> 100 m** | Progressive traduit<br>Provisoire | [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, traversée du grand hall | Borne inférieure. Emprise intérieure distincte du cylindre de la tour. [D278](../divergences.md#d278) |
| C267 | **Tour aux cornes, spirale**<br>Distance pour un tour | **785 m** | Progressive traduit<br>À vérifier | [ZP1](https://www.sanmin.com.tw/product/index/004578526)<br>Rondo, montée vers le 3ᵉ | Le récit mentionne la hauteur en plus. Le calcul π × 250 donne environ 785,4 m en plan. [D278](../divergences.md#d278) |

[Sommaire](#sommaire)

## Étage 003

[Fiche](../../etages/003.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C058 | **Camp sud**<br>Largeur de l’entrée | **≈ 5 m** | Progressive japonais<br>Complément | [BJP2](https://booklive.jp/product/index/title_id/382778/vol_no/002) · [JP2SONY](https://ebookstore.sony.jp/title/10237007/id/LT000060776000574705/)<br>Concerto §2, deux bannières | Ouverture au début du défilé. [D73](../divergences.md#d73) |
| C059 | **Camp sud**<br>Diamètre de l’aire centrale | **≈ 50 m** | Progressive japonais<br>Complément | [BJP2](https://booklive.jp/product/index/title_id/382778/vol_no/002) · [JP2SONY](https://ebookstore.sony.jp/title/10237007/id/LT000060776000574705/)<br>Concerto §2, débouché du défilé | Surface circulaire après le resserrement. [D73](../divergences.md#d73) |
| C060 | **Camp sud**<br>Diamètre d’une tente | **≈ 8 m** | Progressive japonais<br>Complément | [BJP2](https://booklive.jp/product/index/title_id/382778/vol_no/002) · [JP2SONY](https://ebookstore.sony.jp/title/10237007/id/LT000060776000574705/)<br>Concerto §2, tente d’hébergement | Cette tente n’est pas la plus grande. [D73](../divergences.md#d73) |
| C061 | **Bois d’arrivée**<br>Largeur des petits troncs | **≥ 1 m** | Progressive traduit<br>Provisoire | [TP2](https://bookwalker.jp/de2b9b1ecc-684e-4ad9-b1f9-7b5d1416d5db/)<br>Concerto ch. 1, au seuil du bois | Spécimens locaux, sans lien avec les arbres creux de Zumfut. |
| C062 | **Bois d’arrivée**<br>Hauteur des petits arbres | **près de 30 m** | Progressive traduit<br>Provisoire | [TP2](https://bookwalker.jp/de2b9b1ecc-684e-4ad9-b1f9-7b5d1416d5db/)<br>Concerto ch. 1, au seuil du bois | Ne pas appliquer à la totalité du couvert. |
| C063 | **Zumfut**<br>Troncs habités | **3 arbres** | Progressive traduit<br>Provisoire | [TP2](https://bookwalker.jp/de2b9b1ecc-684e-4ad9-b1f9-7b5d1416d5db/)<br>Concerto ch. 4, repères 125–126 | En triangle autour de la place. Espacements indéterminés. [D74](../divergences.md#d74) |
| C064 | **Zumfut**<br>Diamètre des troncs | **≈ 30 m** | Progressive traduit<br>Provisoire | [TP2](https://bookwalker.jp/de2b9b1ecc-684e-4ad9-b1f9-7b5d1416d5db/)<br>Concerto ch. 4, repères 125–126 | La taille d’un tronc ne donne pas celle de la place comprise entre les trois. [D74](../divergences.md#d74) |
| C065 | **Zumfut**<br>Diamètre des troncs | **≈ 100 ft**<br>conversion 30,48 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rappel du tome 7, repère 121 | Comparaison avec le palais de Harin. La lumière verdâtre se rapporte au 7ᵉ. [D74](../divergences.md#d74) |
| C066 | **Zumfut**<br>Hauteur des arbres habités | **> 60 m** | Progressive traduit<br>Provisoire | [TP2](https://bookwalker.jp/de2b9b1ecc-684e-4ad9-b1f9-7b5d1416d5db/)<br>Concerto ch. 4, repères 125–126 | Hauteur des arbres, sans répartition des planchers. [D74](../divergences.md#d74) |
| C067 | **Camp de la rivière**<br>Montée de la falaise | **≈ 6 m** | Progressive traduit<br>Provisoire | [TP2](https://bookwalker.jp/de2b9b1ecc-684e-4ad9-b1f9-7b5d1416d5db/)<br>Concerto ch. 7–8, repères 221–223 | Ressaut au-dessus de la rivière, à distinguer du camp sud. [D73](../divergences.md#d73) |
| C068 | **Défilé sec**<br>Largeur du fond de cuvette | **≈ 100 m** | Annexe traduite<br>Provisoire | [MEANS14](https://www.kadokawa.co.jp/product/322606000124/)<br>Sugary Days 14, élargissement final | Localement au fond de la poche verdoyante. Aucune largeur courante de gorge. |
| C069 | **Défilé sec**<br>Dernier tronçon parcouru | **≈ 20 m** | Annexe traduite<br>Provisoire | [MEANS14](https://www.kadokawa.co.jp/product/322606000124/)<br>Sugary Days 14, derniers coudes | Cette distance ne cote ni le fond ni la profondeur de la gorge. |
| C071 | **Zumfut**<br>Diamètre des troncs | **≈ 30 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, premier aperçu de l’arbre de Harin | La comparaison porte sur la section d’un tronc. [D74](../divergences.md#d74) |

[Sommaire](#sommaire)

## Étage 004

[Fiche](../../etages/004.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C072 | **Îlot de l’escalier**<br>Diamètre de la butte | **30 m** | Progressive japonais<br>Complément | [BJP3](https://booklive.jp/product/index/title_id/382778/vol_no/003) · [JP3SONY](https://ebookstore.sony.jp/title/10237007/id/LT000060776000574706/)<br>Barcarolle §1, vue du pavillon | La butte supporte l’abri et l’arbre. Le lac de caldeira est ailleurs. [D99](../divergences.md#d99) |
| C073 | **Rive sud de l’îlot**<br>Profondeur d’eau | **≥ 2 m** | Progressive japonais<br>Complément | [BJP3](https://booklive.jp/product/index/title_id/382778/vol_no/003) · [JP3SONY](https://ebookstore.sony.jp/title/10237007/id/LT000060776000574706/)<br>Barcarolle §1, fond de sable visible | Estimation au bord de la pente, sans profil du lit. |
| C074 | **Rive de l’îlot**<br>Hauteur des falaises | **≥ 30 m** | Progressive japonais<br>Complément | [BJP3](https://booklive.jp/product/index/title_id/382778/vol_no/003) · [JP3SONY](https://ebookstore.sony.jp/title/10237007/id/LT000060776000574706/)<br>Barcarolle §1, regard porté depuis la rive avant la nage | Le sommet est masqué par la brume. |
| C075 | **Défilé de sortie**<br>Largeur de la passe | **≈ 3 m** | Progressive japonais<br>Complément | [BJP3](https://booklive.jp/product/index/title_id/382778/vol_no/003)<br>Barcarolle §1, dérive vers le sud-est | Les coudes masquent le chenal suivant. [D100](../divergences.md#d100) |
| C076 | **Rivière principale**<br>Largeur du chenal | **> 10 m** | Progressive japonais<br>Complément | [BJP3](https://booklive.jp/product/index/title_id/382778/vol_no/003)<br>Barcarolle §1, sortie du défilé | Section rencontrée au confluent. Courant d’ouest en est. |
| C077 | **Lac de caldeira**<br>Diamètre | **≈ 300 m** | Planche japonaise<br>Complément | [BJP9](https://booklive.jp/product/index/title_id/382778/vol_no/009) · [JP9SONY](https://ebookstore.sony.jp/title/10237007/id/LT000219500003045715/)<br>Nocturne, planche 第四層, légende en bas à droite | Carte d’édition japonaise. Ne pas étendre l’échelle de ce lac à la planche entière. [D77](../divergences.md#d77) |
| C078 | **Îlot de l’escalier**<br>Diamètre de la butte | **≈ 90 ft**<br>conversion 27,432 m | Progressive traduit<br>Variante | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, arrivée depuis le 3ᵉ | Le japonais donne 30 m. Conserver la conversion à titre de comparaison. [D99](../divergences.md#d99) |
| C079 | **Rovia**<br>Longueur du quai nord | **≈ 100 ft**<br>conversion 30,48 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, première course en gondole | La rue rejoint ce quai. Les autres embarcadères ont leur propre emprise. [D76](../divergences.md#d76) |
| C080 | **Rovia**<br>Largeur du canal principal | **≈ 60 ft**<br>conversion 18,288 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, première course en gondole | Entre les boutiques. Les bras secondaires sont plus étroits. [D76](../divergences.md#d76) |
| C081 | **Rovia, chantier naval**<br>Largeur du chenal intérieur | **≈ 5 yd**<br>conversion 4,572 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, atelier et mise à l’eau | Largeur de la voie d’eau à travers l’atelier. Porte et quais sans cote. [D124](../divergences.md#d124) |
| C082 | **Forêt de l’Ours**<br>Dénivelé jusqu’à l’eau | **≈ 50 yd**<br>conversion 45,72 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, consultation du plan en forêt | Au nord et à l’est du bois. Ne pas calquer ce profil sur toutes les rives. |
| C083 | **Lac de caldeira**<br>Largeur | **> 300 yd**<br>seuil à 274,32 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, entrée du plan d’eau | Borne compatible avec le diamètre japonais de la carte. [D77](../divergences.md#d77) |
| C084 | **Lac en croissant**<br>Distance à la tour visible | **près de 2 mi**<br>conversion 3218,688 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, départ au sud du croissant | Repère de visibilité. Le parcours des canyons est plus sinueux. |
| C085 | **Yofel**<br>Hauteur de l’ouverture | **≈ 15 m** | Progressive traduit<br>Provisoire | [ZP3](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-3-1)<br>Barcarolle §8, descente par la façade | Au cinquième niveau du bâtiment, au-dessus du sol. Hauteur du toit inconnue. [D217](../divergences.md#d217) |
| C086 | **Yofel**<br>Hauteur de l’ouverture | **≈ 50 ft**<br>conversion 15,24 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, descente par la façade | La conversion rejoint l’ordre de grandeur chinois. [D217](../divergences.md#d217) |
| C087 | **Yofel**<br>Saillie des fenêtres | **≈ 50 cm** | Progressive traduit<br>À vérifier | [ZP3](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-3-1)<br>Barcarolle §8, descente par la façade | Écart d’un facteur presque dix avec la lecture anglaise. [D217](../divergences.md#d217) |
| C088 | **Yofel**<br>Saillie des fenêtres | **2 in**<br>conversion 0,0508 m | Progressive traduit<br>À vérifier | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, descente par la façade | La différence change le profil de façade. Attendre la formulation japonaise. [D217](../divergences.md#d217) |
| C089 | **Yofel, plage ouest**<br>Étendue nord-sud | **≈ 200 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne §6, arrivée sur la plage | Le rivage s’observe des bains. Son axe ne fixe pas l’orientation du débarcadère. [D259](../divergences.md#d259) |
| C090 | **Yofel, plage ouest**<br>Largeur locale | **< 4 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne §6, inspection de la plage | Seulement aux resserrements. Eau peu profonde près du bord. |
| C091 | **Yofel, au-delà du bois**<br>Hauteur supposée de la falaise | **≥ 50 m** | Progressive traduit<br>À vérifier | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, rappel au retour vers la tour | Obstacle envisagé si l’on empruntait cette voie. Franchissement non vérifié. |
| C092 | **Yofel, lac**<br>Décalage de la brume par rapport à la rive | **≈ 100 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, dialogue avant le §6 | Limite privée sur l’eau. Ni paroi solide ni bord de la brume matinale. [D260](../divergences.md#d260) |
| C093 | **Yofel, lac**<br>Distance au château lors de la pause | **≈ 500 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, départ du château | La pause n’est pas centrée sur le lac. Rayon inconnu. [D260](../divergences.md#d260) |
| C094 | **Tour au sud**<br>Trajet estimé vers Usco | **≈ 4 km** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, choix d’un abri avant la descente | Itinéraire en remontant le courant. Ne pas le traiter comme un segment droit. |
| C095 | **Tour au sud**<br>Niveaux internes | **20 niveaux** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, descente puis retour | Le transfert au 7ᵉ est distinct de la montée au 5ᵉ. [D262](../divergences.md#d262) |
| C096 | **Tour, niveau 10**<br>Longueur de la galerie droite | **≈ 20 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, descente vers le refuge | Ouverture à gauche vers le milieu de la galerie. La cote ne concerne pas le refuge. |
| C097 | **Tour, niveau 18**<br>Écart au passage déjà relevé | **≤ 3 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, carte en volume | Ordre de grandeur maximal de la lacune. Épaisseur du mur inconnue. [D262](../divergences.md#d262) |
| C098 | **Tour, niveau 18**<br>Saillie du pilier | **≈ 15 cm** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, retour à la bifurcation cachée | Dans la galerie. À distinguer des fenêtres de Yofel. [D262](../divergences.md#d262) |
| C099 | **Tour, niveau 20**<br>Profondeur de la salle terminale | **≈ 50 m** | Progressive traduit<br>Provisoire | [ZP3](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-3-1)<br>Barcarolle §8, salle de granit | Du seuil vers le fond. Le hall précédent est circulaire. [D218](../divergences.md#d218) |
| C100 | **Tour, niveau 20**<br>Profondeur de la salle terminale | **≥ 50 yd**<br>seuil à 45,72 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, salle de granit | Le minimum anglais est compatible avec l’ordre de grandeur chinois. [D218](../divergences.md#d218) |
| C281 | **Seuil d’arrivée depuis le 3ᵉ**<br>Hauteur de la double porte | **10 ft**<br>conversion 3,048 m | Progressive traduit<br>Provisoire | [EP3](https://yenpress.com/titles/9780316348836-sword-art-online-progressive-3-light-novel)<br>Barcarolle, prologue | Hauteur du seuil gravé. La largeur et la hauteur intérieure du pavillon restent inconnues. [D286](../divergences.md#d286) |

[Sommaire](#sommaire)

## Étage 005

[Fiche](../../etages/005.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C101 | **Plateau**<br>Diamètre | **10 km** | Progressive japonais<br>Complément | [BJP4](https://booklive.jp/product/index/title_id/382778/vol_no/004)<br>Scherzo §1, souvenir de la montée | Donnée arrondie possible malgré l’absence d’approximation explicite. [D88](../divergences.md#d88) |
| C102 | **Plateau**<br>Part naturelle du terrain | **≤ 30 %** | Progressive japonais<br>Complément | [BJP4](https://booklive.jp/product/index/title_id/382778/vol_no/004)<br>Scherzo §1, répartition des vestiges | Plafond approximatif. Aucune disposition des îlots naturels n’en découle. [D10](../divergences.md#d10) |
| C103 | **Plateau**<br>Diamètre | **≈ 6 mi**<br>conversion 9656,064 m | Progressive traduit<br>Variante | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, présentation du plateau | Arrondi de traduction, conserver les 10 km du japonais. [D88](../divergences.md#d88) |
| C104 | **Karluin, sous une maison**<br>Largeur du passage | **≈ 1 ft**<br>conversion 0,3048 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, accès à la chapelle | Le franchissement se fait de profil. Les galeries ordinaires restent sans cote. |
| C105 | **Karluin, sous une maison**<br>Hauteur du tunnel | **≈ 2 ft**<br>conversion 0,6096 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, accès à la chapelle | Court passage rampant après le défilé étroit. |
| C106 | **Karluin vers Mananarena**<br>Trajet souterrain | **≈ 3 mi**<br>conversion 4828,032 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, retour par le tunnel | Parcours de la galerie. Le dénivelé du puits et la distance directe sont séparés. |
| C107 | **Shiyaya**<br>Grand côté de la salle de bains | **≈ 30 ft**<br>conversion 9,144 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, entrée du bain privé | Salle de granite poli. La cuve est en contrebas. [D123](../divergences.md#d123) |
| C108 | **Shiyaya**<br>Petit côté de la salle de bains | **≈ 25 ft**<br>conversion 7,62 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, entrée du bain privé | Aucune orientation absolue donnée. [D123](../divergences.md#d123) |
| C109 | **Dédale du nord-est**<br>Rayon du demi-cercle | **≈ 1/3 mi**<br>conversion 536,448 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, chemin de ronde | Les extrémités atteignent le bord du plateau. Rayon du dédale extérieur. |
| C110 | **Dédale du nord-est**<br>Hauteur du mur à prises | **> 60 ft**<br>seuil à 18,288 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, jonction sud-est du mur | Le chemin de ronde est en léger contrebas du sommet. |
| C111 | **Tour du nord-est**<br>Hauteur du cylindre | **300 ft**<br>conversion 91,44 m | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, vue depuis le chemin de ronde | Ici le récit anglais donne une hauteur en pieds. Au 1ᵉʳ les 300 m indiquent le diamètre. [D79](../divergences.md#d79) |
| C112 | **Tour du nord-est**<br>Rapport largeur sur hauteur | **≈ 1/3 fois** | Progressive traduit<br>Provisoire | [EP4](https://yenpress.com/titles/9780316545426-sword-art-online-progressive-4-light-novel)<br>Scherzo, vue depuis le chemin de ronde | Proportion du cylindre, indépendante du grand dédale périphérique. [D79](../divergences.md#d79) |
| C268 | **Tour, ouverture dans le plafond**<br>Montée avant le courant froid | **≈ 5 m** | Progressive traduit<br>Provisoire | [ZP4](https://www.sanmin.com.tw/product/index/005952013)<br>Scherzo §10, escalier d’arrivée | Longueur perçue après l’entrée dans le noir. L’épaisseur de la séparation est inconnue. [D279](../divergences.md#d279) |
| C269 | **Tour, salle circulaire**<br>Diamètre | **≈ 30 m** | Progressive traduit<br>Provisoire | [ZP4](https://www.sanmin.com.tw/product/index/005952013)<br>Scherzo §10, première vue de la salle | Dimension intérieure. Pas de déduction sur l’épaisseur du mur. [D79](../divergences.md#d79) · [D279](../divergences.md#d279) |
| C270 | **Tour, salle circulaire**<br>Hauteur estimée | **≈ 15 m** | Progressive traduit<br>Provisoire | [ZP4](https://www.sanmin.com.tw/product/index/005952013)<br>Scherzo §10, première vue de la salle | Estimation à vue. La coïncidence du plafond et de la dalle supérieure est une interprétation. [D279](../divergences.md#d279) |
| C271 | **Tour, salle circulaire**<br>Distance aux cercles lumineux | **≈ 10 m** | Progressive traduit<br>À vérifier | [ZP4](https://www.sanmin.com.tw/product/index/005952013)<br>Scherzo §10, examen des traits sur le sol | Depuis le regard à cet instant. Ni diamètre des cercles ni rayon de la salle. [D279](../divergences.md#d279) |
| C272 | **Tour, salle circulaire**<br>De la paroi à l’escalier | **≈ 15 m** | Progressive traduit<br>Provisoire | [ZP4](https://www.sanmin.com.tw/product/index/005952013)<br>Scherzo §10, retour au bord de la pièce | Cohérent avec une arrivée proche du centre. Le point exact le long du mur manque. [D279](../divergences.md#d279) · [D280](../divergences.md#d280) |
| C273 | **Tour, salle circulaire**<br>Écart des deux accès au sol | **3 m** | Progressive traduit<br>Provisoire | [ZP4](https://www.sanmin.com.tw/product/index/005952013)<br>Scherzo §10, appui de la nouvelle spirale | Devant la descente. Le texte ne donne ni l’azimut ni le décalage entre axes. [D280](../divergences.md#d280) |

[Sommaire](#sommaire)

## Étage 006

[Fiche](../../etages/006.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C113 | **Plateau**<br>Diamètre | **10 km** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006)<br>Canon II §6, bord de タルファ湖 | Le disque est partagé en cinq secteurs. La pente générale du château reste indéterminée. [D88](../divergences.md#d88) |
| C114 | **Stachion**<br>Côté de la place du portail | **50 m** | Progressive japonais<br>Complément | [BJP5](https://booklive.jp/product/index/title_id/382778/vol_no/005) · [JP5SONY](https://ebookstore.sony.jp/title/10237007/id/LT000094199000756487/)<br>Canon I §1, arrivée sur la place | Place carrée. La répartition résiduelle entre bordure et joints reste ouverte. [D87](../divergences.md#d87) |
| C115 | **Stachion**<br>Côté des dalles grises | **20 cm** | Progressive japonais<br>Complément | [BJP5](https://booklive.jp/product/index/title_id/382778/vol_no/005) · [JP5SONY](https://ebookstore.sony.jp/title/10237007/id/LT000094199000756487/)<br>Canon I §1, dallage | Module au sol, avec joints alignés. [D87](../divergences.md#d87) |
| C116 | **Stachion**<br>Dalles par côté de grille | **9 dalles** | Progressive japonais<br>Complément | [BJP5](https://booklive.jp/product/index/title_id/382778/vol_no/005) · [JP5SONY](https://ebookstore.sony.jp/title/10237007/id/LT000094199000756487/)<br>Canon I §1, examen des joints | Groupe carré de neuf sur neuf. [D87](../divergences.md#d87) |
| C117 | **Stachion**<br>Grilles par côté de place | **27 grilles** | Progressive japonais<br>À vérifier | [BJP5](https://booklive.jp/product/index/title_id/382778/vol_no/005) · [JP5SONY](https://ebookstore.sony.jp/title/10237007/id/LT000094199000756487/)<br>Canon I §1, hypothèse du narrateur | Déduction liée à la bêta. Une grille manque au portail. Pas de trottoir imposé par soustraction. [D87](../divergences.md#d87) |
| C118 | **Auberge de Stachion**<br>Largeur du couloir à l’étage | **2 m** | Progressive japonais<br>Complément | [BJP5](https://booklive.jp/product/index/title_id/382778/vol_no/005)<br>Canon I §1, montée vers la 201 | Dix modules contigus à cet endroit. [D87](../divergences.md#d87) |
| C119 | **Chambre 201**<br>Côté des carreaux de parquet | **20 cm** | Progressive japonais<br>Complément | [BJP5](https://booklive.jp/product/index/title_id/382778/vol_no/005)<br>Canon I §1, entrée de la chambre | Bois brun. Les modules de la place sont en pierre. [D87](../divergences.md#d87) |
| C120 | **Chambre 201**<br>Surface estimée | **≈ 10 tatamis** | Progressive japonais<br>Complément | [BJP5](https://booklive.jp/product/index/title_id/382778/vol_no/005)<br>Canon I §1, vue d’ensemble | Mesure de surface comparée, sans indication du type de tatami. |
| C121 | **Collines arides**<br>Distance au flanc gauche | **≈ 500 m** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006) · [JP6SONY](https://ebookstore.sony.jp/title/10237007/id/LT000097605000777443/)<br>Canon II §6, sortie du ravin | Écart latéral à la roche. La galerie est visible au pied. |
| C122 | **Collines arides**<br>Plantes visibles | **≥ 100 cactus** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006)<br>Canon II §6, premier regard | Estimation du nombre perceptible, sans aire d’échantillonnage. |
| C123 | **Collines arides**<br>Longueur des épines | **près de 10 cm** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006) · [JP6SONY](https://ebookstore.sony.jp/title/10237007/id/LT000097605000777443/)<br>Canon II §6, grand cactus | Observation ponctuelle. |
| C124 | **Collines arides**<br>Diamètre des fruits | **≈ 2 cm** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006) · [JP6SONY](https://ebookstore.sony.jp/title/10237007/id/LT000097605000777443/)<br>Canon II §6, grand cactus | Fruits rouges, présence passagère. |
| C125 | **Approche de タルファ湖**<br>Fin du trajet à pied | **≈ 2 km** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006) · [P6P](https://alexanderweichart.de/2_Areas/Japanese/cure-dolly/92-will-english-eat-japanese-loan-word-invasion-is-it-really-a-threat)<br>Canon II §6, avant le bord du lac | Le souvenir du 9ᵉ ne déplace pas ces kilomètres sur un autre étage. [D89](../divergences.md#d89) |
| C126 | **Approche de タルファ湖**<br>Écart entre les reliefs | **≈ 1 km** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006)<br>Canon II §6, premier aperçu du lac | Entre les parois, au point de vue du texte. [D88](../divergences.md#d88) |
| C127 | **タルファ湖**<br>Étendue de l’eau à franchir | **près de 1 km** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006)<br>Canon II §6, grève de sable blanc | Lac étoilé. Aucune hypothèse de cercle ou de traversée ordinaire. [D88](../divergences.md#d88) |
| C128 | **タルファ湖**<br>Distance à la rive redevenue nette | **≈ 200 m** | Progressive japonais<br>Complément | [BJP6](https://booklive.jp/product/index/title_id/382778/vol_no/006)<br>Canon II §6, fin de traversée | La brume se dissipe localement. Pas de visibilité maximale permanente. |
| C129 | **Stachion, quartier sud**<br>Module de bois des maisons | **≈ 20 cm** | Progressive traduit<br>Provisoire | [TP5](https://bookwalker.jp/debdf0719f-3ae2-4c6f-b644-30c985477fa6/) · [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1)<br>Canon I ch. 4, visite du sud | Reprise du rythme sur les maisons, avec changement de matériau. [D87](../divergences.md#d87) |
| C130 | **Suribus**<br>Éloignement lors de l’approche | **≈ 1,5 km** | Progressive traduit<br>Provisoire | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1) · [TP5](https://bookwalker.jp/debdf0719f-3ae2-4c6f-b644-30c985477fa6/)<br>Canon I, départ avant la nuit | Avant l’arrivée au pont. Les bornes exactes de la mesure doivent être confirmées. |
| C131 | **Suribus**<br>Longueur du pont habité | **≈ 25 m** | Progressive traduit<br>Provisoire | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1)<br>Canon I, visite de la maison sur le pont | Le logement est au-dessus de la voie. La longueur ne donne pas une portée unique. [D85](../divergences.md#d85) |
| C132 | **Suribus**<br>Largeur du pont habité | **≈ 6 m** | Progressive traduit<br>Provisoire | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1)<br>Canon I, visite de la maison sur le pont | Les supports occupent une partie du tablier. [D85](../divergences.md#d85) |
| C133 | **Suribus**<br>Niveaux de l’auberge | **4 niveaux** | Progressive traduit<br>Provisoire | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1) · [TP5](https://bookwalker.jp/debdf0719f-3ae2-4c6f-b644-30c985477fa6/)<br>Canon I, rive gauche près de la porte nord | Les terrasses donnent sur l’eau. |
| C134 | **Galey**<br>Diamètre de la dépression | **≈ 200 m** | Progressive traduit<br>Provisoire | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1)<br>Canon I, premières impressions après le pont | Contour du creusement, y compris les bâtiments. [D82](../divergences.md#d82) |
| C135 | **Galey**<br>Saillie du corps central sur le rebord | **≈ 5 à 6 m** | Progressive traduit<br>À vérifier | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1)<br>Canon I, vue du corps central | Dans le tome suivant en anglais, le faîte rejoint le rebord. [D82](../divergences.md#d82) |
| C136 | **Galey**<br>Niveaux latéraux | **3 niveaux** | Progressive traduit<br>À vérifier | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1)<br>Canon I, volumes des ailes | Le corps central comporte un niveau de plus dans les deux textes. [D83](../divergences.md#d83) |
| C137 | **Galey**<br>Niveaux au centre | **4 niveaux** | Progressive traduit<br>À vérifier | [ZP5](https://www.kobo.com/tw/zh/ebook/sword-art-online-progressive-5-1)<br>Canon I, emplacement de la salle haute | Décompte interne à comparer au passage du Canon II. [D83](../divergences.md#d83) |
| C138 | **Galey**<br>Rang du niveau sous le toit | **5 niveau** | Progressive traduit<br>À vérifier | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel) · [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II, repère 84 et §8 | Comble distinct ou différence éditoriale à vérifier. Aucun rapport avec le plateau 5. [D83](../divergences.md#d83) |
| C139 | **Suribus**<br>Longueur du pont habité | **≈ 24 m** | Traduction automatique<br>Variante | [AP5](https://bookwalker.jp/debdf0719f-3ae2-4c6f-b644-30c985477fa6/)<br>Canon I, visite du pont | Traduction automatique. Ne pas moyenner avec les 25 m chinois. [D85](../divergences.md#d85) |
| C140 | **Galey**<br>Saillie du corps central, lecture A | **4 m** | Traduction automatique<br>Variante | [AP5](https://bookwalker.jp/debdf0719f-3ae2-4c6f-b644-30c985477fa6/)<br>Canon I, profil de la forteresse | La traduction automatique propose deux chiffres disjoints. [D82](../divergences.md#d82) |
| C141 | **Galey**<br>Saillie du corps central, lecture B | **6 m** | Traduction automatique<br>Variante | [AP5](https://bookwalker.jp/debdf0719f-3ae2-4c6f-b644-30c985477fa6/)<br>Canon I, profil de la forteresse | La même traduction envisage quatre mètres. Le toit reste à contrôler. [D82](../divergences.md#d82) |
| C142 | **Galey vers Goskai**<br>Distance directe | **> 5 km** | Traduction automatique<br>Variante | [AP6](https://bookwalker.jp/def8ff1893-7ea0-4a3c-af43-20cecb2c853b/)<br>Canon II, arrivée dans le sud | Un peu plus de 5 km. La validation des grottes en japonais ne valide pas cette distance. |
| C143 | **Murutsuki**<br>Diamètre de la source | **≈ 25 m** | Traduction automatique<br>Variante | [AP6](https://bookwalker.jp/def8ff1893-7ea0-4a3c-af43-20cecb2c853b/)<br>Canon II, place du village | Valeur non retenue. L’index japonais donne 20 m. [D86](../divergences.md#d86) |
| C144 | **Tour du désert**<br>Rapport hauteur sur largeur | **≈ 2 fois** | Progressive traduit<br>Provisoire | [ZP6](https://www.sanmin.com.tw/product/index/007221597) · [AP6](https://bookwalker.jp/def8ff1893-7ea0-4a3c-af43-20cecb2c853b/)<br>Canon II, vue depuis le désert | Le rapport vient d’une appréciation de la silhouette. Les chiffres dérivés restent des estimations. [D284](../divergences.md#d284) |
| C145 | **Tour du désert**<br>Pas des joints | **20 cm** | Traduction automatique<br>Variante | [AP6](https://bookwalker.jp/def8ff1893-7ea0-4a3c-af43-20cecb2c853b/)<br>Canon II, arrivée au seuil | Une ressemblance avec Stachion ne confirme pas la mesure. [D87](../divergences.md#d87) |
| C146 | **Murutsuki**<br>Diamètre de la source | **≈ 20 m** | Index de lecteurs<br>Variante | [W6](https://w.atwiki.jp/saop/pages/286.html)<br>Index de lecteurs, renvoi au tome 6, repère 322 | Simple piste en japonais. La source centrale de Galey est indépendante. [D86](../divergences.md#d86) |
| C147 | **Galey**<br>Largeur de la dépression | **> 200 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel)<br>Canon II, repère 165 | Un peu plus de 200 m. L’enceinte comprend la cour et les bâtiments. [D270](../divergences.md#d270) |
| C148 | **Galey**<br>Largeur de la source centrale | **≈ 30 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel)<br>Canon II, repère 165 | Au pied de l’arbre. À distinguer de la source du village du désert. [D270](../divergences.md#d270) |
| C149 | **Galey**<br>Mur vers source | **≈ 80 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel)<br>Canon II, repère 165 | Estimation du récit. Ne pas remplacer par les 85 m calculés sur deux cercles idéaux. [D270](../divergences.md#d270) |
| C150 | **Galey, aile ouest**<br>Hauteur du parapet vers la cour | **à peine 1/3 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel)<br>Canon II ch. 8, repère 84 | Au droit du bord observé sur le toit. [D265](../divergences.md#d265) |
| C151 | **Galey, aile ouest**<br>Toiture vers pavement | **≈ 20 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel) · [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II ch. 8, repère 84 | Regard vers la cour dallée, côté intérieur. [D265](../divergences.md#d265) |
| C152 | **Galey, aile ouest**<br>Écart entre toiture basse et crête | **près de 10 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel)<br>Canon II ch. 8, repères 84–85 | Le faîte central monte plus haut que cette toiture. [D82](../divergences.md#d82) · [D265](../divergences.md#d265) · [D282](../divergences.md#d282) |
| C153 | **Galey, pointe nord**<br>Chute extérieure | **> 30 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel)<br>Canon II ch. 8, marche vers le nord | Estimation à vue d’œil depuis la lèvre rocheuse. [D265](../divergences.md#d265) |
| C154 | **Galey, pointe nord**<br>Distance à l’ouverture périphérique | **> 200 m** | Progressive traduit<br>À vérifier | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel)<br>Canon II ch. 8, carte consultée sur la crête | Un peu plus de 200 m. Cette cote se lit en plan. Le chinois place le bord un peu plus près. [D265](../divergences.md#d265) · [D282](../divergences.md#d282) |
| C155 | **Galey, porte sud**<br>Dénivelé jusqu’à la passerelle | **≈ 6 m** | Progressive traduit<br>Provisoire | [EP6](https://yenpress.com/titles/9781975383336-sword-art-online-progressive-6-light-novel) · [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II ch. 8, repère 111 | Point de vue à l’est de la porte. L’escalier quitte le côté ouest de la passerelle. [D265](../divergences.md#d265) |
| C274 | **Galey, aile ouest**<br>Écart entre toiture basse et crête | **≥ 5 m** | Progressive traduit<br>Provisoire | [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II §8, sortie de l’escalier | L’anglais estime l’écart à presque 10 m, ce qui satisfait cette borne. [D82](../divergences.md#d82) · [D265](../divergences.md#d265) · [D282](../divergences.md#d282) |
| C275 | **Galey, pointe nord**<br>Distance à l’ouverture périphérique | **< 200 m** | Progressive traduit<br>À vérifier | [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II §8, consultation de la carte | L’anglais se situe juste au-delà du repère de 200 m. [D265](../divergences.md#d265) · [D282](../divergences.md#d282) |
| C276 | **Stachion, résidence**<br>Rang du sous-sol à l’entrée du dédale | **2 niveau** | Progressive traduit<br>Provisoire | [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II §10, retour à la résidence | La sortie sous la statue est un accès distinct. Aucune cote altimétrique. [D283](../divergences.md#d283) |
| C277 | **Tour du désert**<br>Niveau de la grande salle | **10 niveau** | Progressive traduit<br>Provisoire | [ZP6](https://www.sanmin.com.tw/product/index/007221597) · [W6](https://w.atwiki.jp/saop/pages/286.html)<br>Canon II §14, arrivée | Niveau interne. Aucune hauteur d’étage ne se déduit de ce seul nombre. [D284](../divergences.md#d284) |
| C278 | **Tour du désert**<br>Hauteur supposée dans le récit | **≈ 100 m** | Progressive traduit<br>À vérifier | [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II §14, hypothèse de calcul | La hauteur est postulée pour raisonner sur la forme du pentagone. [D284](../divergences.md#d284) |
| C279 | **Tour du désert**<br>Diagonale du pentagone | **≈ 50 m** | Progressive traduit<br>Provisoire | [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II §14, estimation depuis le désert | Le raisonnement assimile la largeur apparente à une diagonale. [D284](../divergences.md#d284) |
| C280 | **Tour du désert**<br>Côté du pentagone | **≈ 30 à 31 m** | Progressive traduit<br>Provisoire | [ZP6](https://www.sanmin.com.tw/product/index/007221597)<br>Canon II §14, estimation puis précision | Deux arrondis du même calcul. Aucune épaisseur de paroi connue. [D284](../divergences.md#d284) |

[Sommaire](#sommaire)

## Étage 007

[Fiche](../../etages/007.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C156 | **Grand Casino, Volupta**<br>Niveaux du bâtiment | **4 niveaux** | Progressive japonais<br>Complément | [BJP8](https://booklive.jp/product/index/title_id/382778/vol_no/008)<br>Rhapsodie II §15, chemin extérieur | L’accès aux bains de l’hôtel se fait au troisième niveau. |
| C157 | **Grand Casino, bains**<br>Côté de la salle | **≥ 10 m** | Progressive japonais<br>Complément | [BJP8](https://booklive.jp/product/index/title_id/382778/vol_no/008) · [JP8SONY](https://ebookstore.sony.jp/title/10237007/id/LT000148215001268522/)<br>Rhapsodie II §14, vue d’ensemble | Au moins une dizaine de mètres. La surface de lavage occupe environ la moitié. |
| C158 | **Grand Casino, voie nord**<br>Hauteur du mur d’enceinte | **≥ 3 m** | Progressive japonais<br>Complément | [BJP8](https://booklive.jp/product/index/title_id/382778/vol_no/008)<br>Rhapsodie II §15, ouverture du chapitre | Hauteur de clôture. Le bâtiment blanc possède ses propres niveaux. |
| C159 | **Grand Casino, arrière-cour**<br>Écart à la porte de service | **< 5 m** | Progressive japonais<br>Complément | [BJP8](https://booklive.jp/product/index/title_id/382778/vol_no/008)<br>Rhapsodie II §15, observation de la porte | Depuis un point d’observation. Ne donne pas la longueur de la façade. |
| C160 | **Grand Casino, galerie**<br>Côté d’une petite pièce | **≈ 2,5 m** | Progressive japonais<br>Complément | [BJP8](https://booklive.jp/product/index/title_id/382778/vol_no/008)<br>Rhapsodie II §15, après l’arcade | Mesure locale d’une des pièces, sans largeur du couloir. |
| C161 | **Tour de l’ouest**<br>Parcours jusqu’au coude | **≈ 50 m** | Progressive japonais<br>Complément | [BJP9](https://booklive.jp/product/index/title_id/382778/vol_no/009)<br>Nocturne §2, sortie du refuge | La galerie est courbe. La porte cachée se trouve plus loin. [D262](../divergences.md#d262) |
| C162 | **Volupta**<br>Profondeur d’un palier fleuri | **≈ 10 ft**<br>conversion 3,048 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, rues en escalier | Axe du déplacement, sans hauteur de marche. [D269](../divergences.md#d269) |
| C163 | **Volupta**<br>Largeur de la voie en escalier | **≈ 30 ft**<br>conversion 9,144 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, descente vers le casino | Les fleurs occupent une partie de la largeur. L’escalier ouest est plus étroit. [D269](../divergences.md#d269) |
| C164 | **Volupta**<br>Première mesure des terrasses | **3 m** | Progressive traduit<br>À vérifier | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, regard vers le casino | Lecture en profondeur par comparaison avec l’anglais. Le mot chinois relatif à la surface ne donne pas une aire. [D269](../divergences.md#d269) |
| C165 | **Volupta**<br>Largeur de la voie en escalier | **≈ 10 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, regard vers le casino | Ordre de grandeur à contrôler avec le japonais. [D269](../divergences.md#d269) |
| C166 | **Forêt de Harin**<br>Hauteur de la trouée | **≈ 100 ft**<br>conversion 30,48 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, repères 107–111 | Entre le passage et le couvert de feuillage. [D266](../divergences.md#d266) |
| C167 | **Forêt de Harin**<br>Largeur de la trouée | **≈ 100 ft**<br>conversion 30,48 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, repères 107–111 | La file de piliers occupe seulement une partie de cette largeur. [D266](../divergences.md#d266) |
| C168 | **Forêt de Harin**<br>Hauteur de la trouée | **≈ 30 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, ouverture végétale | Mesure d’ensemble sous le feuillage. [D266](../divergences.md#d266) |
| C169 | **Forêt de Harin**<br>Largeur de la trouée | **≈ 30 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, ouverture végétale | Longueur du passage hors de vue. [D266](../divergences.md#d266) |
| C170 | **Forêt de Harin**<br>Sommet des pierres au-dessus de l’eau | **≈ 10 ft**<br>conversion 3,048 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, repère 111 | Le texte parle aussi du sol inondé. Origines à distinguer. [D266](../divergences.md#d266) |
| C171 | **Forêt de Harin**<br>Sommet des pierres au-dessus de l’eau | **≈ 3 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, premier passage | Cote d’émergence des appuis, distincte de la profondeur. [D266](../divergences.md#d266) |
| C172 | **Forêt de Harin**<br>Diamètre de certains petits sommets | **< 2 ft**<br>seuil à 0,6096 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, repère 111 | Extrême observé, sans minimum absolu. [D266](../divergences.md#d266) |
| C173 | **Forêt de Harin**<br>Diamètre de certains grands sommets | **> 4 ft**<br>seuil à 1,2192 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, repère 111 | Une large pierre peut être mobile. [D266](../divergences.md#d266) |
| C174 | **Forêt de Harin**<br>Diamètre des petits sommets | **≈ 50 cm** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, premier passage | Exemples dans un champ irrégulier. [D266](../divergences.md#d266) |
| C175 | **Forêt de Harin**<br>Diamètre de grands sommets | **≥ 1 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, premier passage | Borne compatible avec l’existence de sommets plus larges. [D266](../divergences.md#d266) |
| C176 | **Forêt de Harin**<br>Interstice ponctuel | **≈ 3 cm** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, examen du septième appui | Un seul écart. Aucune périodicité démontrée. [D266](../divergences.md#d266) |
| C177 | **Forêt de Harin**<br>Diamètre d’un appui mobile | **≈ 70 cm** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, examen du premier passage | Mesure distincte de la largeur de la trouée. [D266](../divergences.md#d266) |
| C178 | **Forêt de Harin**<br>Profondeur locale de l’eau | **≈ 1,5 ft**<br>conversion 0,4572 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, chute dans la zone humide | Le sol est irrégulier. Des trous plus profonds existent. [D266](../divergences.md#d266) |
| C179 | **Forêt de Harin**<br>Profondeur locale de l’eau | **< 50 cm** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, chute dans la zone humide | Retour à pied à cet endroit uniquement. [D266](../divergences.md#d266) |
| C180 | **Harin**<br>Fin de traversée vers la place | **≈ 100 m** | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel) · [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, juste avant le tronc, EP7 repère 121 | Dernière portion. Longueur totale du pont inconnue. [D267](../divergences.md#d267) |
| C181 | **Harin**<br>Diamètre du tronc | **≥ 150 ft**<br>seuil à 45,72 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, repère 121 | La section est plus grande que celle d’un arbre de Zumfut. [D74](../divergences.md#d74) |
| C182 | **Harin**<br>Diamètre du tronc | **50 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, apparition de l’arbre | Compatible avec la borne basse anglaise. [D74](../divergences.md#d74) |
| C183 | **Harin, porte sud**<br>Hauteur de la cavité | **près de 30 ft**<br>conversion 9,144 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, entrée depuis la place | Ouverture naturelle à distinguer du vantail en retrait. [D268](../divergences.md#d268) |
| C184 | **Harin, porte sud**<br>Hauteur de la cavité | **près de 10 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, vue de la place | Premier aperçu du creux du tronc. [D268](../divergences.md#d268) |
| C185 | **Harin, porte sud**<br>Hauteur de la cavité | **> 5 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, chemin entre les racines | Seconde description compatible avec la première. [D268](../divergences.md#d268) |
| C186 | **Harin, deuxième sous-sol**<br>Côté des barreaux carrés | **≈ 1 in**<br>conversion 0,0254 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, grille de bois à l’ouest | Section carrée de bois, pas un diamètre. |
| C187 | **Harin, deuxième sous-sol**<br>Intervalle entre barreaux | **≈ 6 in**<br>conversion 0,1524 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, grille de bois à l’ouest | Jeu libre ou entraxe à préciser. |
| C188 | **Harin, deuxième sous-sol**<br>Côté des barreaux carrés | **≈ 3 cm** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, grille de bois à l’ouest | Écart faible par rapport au témoin anglais. |
| C189 | **Harin, deuxième sous-sol**<br>Intervalle entre barreaux | **≈ 15 cm** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, grille de bois à l’ouest | Les pièces sont disposées dans les deux sens. |
| C190 | **Harin, fenêtre haute**<br>Hauteur de départ de la descente | **≈ 150 ft**<br>conversion 45,72 m | Progressive traduit<br>Provisoire | [EP7](https://yenpress.com/titles/9781975339913-sword-art-online-progressive-7-light-novel)<br>Rhapsodie I, descente extérieure, vers 145 | Ordre de grandeur du trajet ponctuel. Aucun escalier déduit. [D267](../divergences.md#d267) |
| C191 | **Harin, fenêtre haute**<br>Hauteur de départ de la descente | **≈ 50 m** | Progressive traduit<br>Provisoire | [ZP7](https://www.eslite.com/product/1001125122682111789005)<br>Rhapsodie I, descente depuis le septième niveau | Le vide de plus de 40 m évoqué ensuite est vu en cours de descente. [D267](../divergences.md#d267) |
| C192 | **De Lexio à Volupta**<br>Longueur estimée de marche | **≈ 5 km** | Annexe traduite<br>Provisoire | [SSC7B](https://www.kadokawa.co.jp/topics/10278/)<br>7th Floor, for the Third Time, place de Lexio | Souvenir d’un parcours. Ne fixe pas la distance à vol d’oiseau. |

[Sommaire](#sommaire)

## Étage 008

[Fiche](../../etages/008.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C193 | **Friben**<br>Hauteur de la formation rocheuse | **≈ 50 m** | Progressive japonais<br>Complément | [BJP10](https://booklive.jp/product/index/title_id/382778/vol_no/010) · [JP10SONY](https://ebookstore.sony.jp/title/10237007/id/LT000256415004805515/)<br>Nocturne §11 et planche du 8ᵉ | Le sommet aplani porte la place. Épaisseur des planchers inconnue. [D97](../divergences.md#d97) · [D263](../divergences.md#d263) |
| C194 | **Habitation en ruine**<br>Côté du soubassement carré | **< 3 m** | Progressive japonais<br>Complément | [BJP10](https://booklive.jp/product/index/title_id/382778/vol_no/010)<br>Nocturne §11, première parcelle | Un peu moins de trois mètres sur les deux axes. Forme de la toiture initiale à déterminer. |
| C195 | **Couronne extérieure, ouest**<br>Hauteur résiduelle des soubassements | **< 10 cm** | Progressive japonais<br>Complément | [BJP10](https://booklive.jp/product/index/title_id/382778/vol_no/010)<br>Nocturne §11, recherche vers l’ouest | Autres fondations cachées dans les herbes. Cote locale. |
| C196 | **Domaine intérieur**<br>Diamètre | **≈ 6 km** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, arrivée depuis Rovia | Forêt comprise. Le lac annulaire le borde. Ne pas donner ces 6 km à tout le plateau. [D263](../divergences.md#d263) |
| C197 | **Friben**<br>Largeur du rocher | **≈ 30 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, arrivée sur la place de Friben | Seule la hauteur est confirmée dans le japonais lu. [D263](../divergences.md#d263) |
| C198 | **Friben**<br>Diamètre de la place sommitale | **≈ 20 m** | Progressive traduit<br>Provisoire | [ZP9](https://www.kadokawa.com.tw/products/9786264455190)<br>Nocturne, premier regard sur la place | La place se situe sur la formation rocheuse, avec portail au sud. [D263](../divergences.md#d263) |

[Sommaire](#sommaire)

## Étage 022

[Fiche](../../etages/022.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C199 | **Lac au sud-ouest de Coral**<br>Diamètre | **≈ 1 km** | SAO japonais<br>Référence | [BJN22](https://booklive.jp/product/index/title_id/382776/vol_no/022) · [JP22SONY](https://ebookstore.sony.jp/title/10237006/id/LT000120860000980964/)<br>The Day Before §2 | Le grand bassin central et ce lac ne sont pas assimilés. [D15](../divergences.md#d15) · [D16](../divergences.md#d16) |
| C200 | **Lac au sud-ouest de Coral**<br>Fraction de rive suivie | **≈ 1/2 tour** | SAO japonais<br>Référence | [BJN22](https://booklive.jp/product/index/title_id/382776/vol_no/022) · [JP22SONY](https://ebookstore.sony.jp/title/10237006/id/LT000120860000980964/)<br>The Day Before §2, recherche du sugi | Sens de contournement inconnu. Ne pas traiter la rive comme un cercle parfait. [D15](../divergences.md#d15) |
| C201 | **Clairière du chalet**<br>Position en hauteur durant l’apparition | **90 m** | SAO japonais<br>À vérifier | [BJN22](https://booklive.jp/product/index/title_id/382776/vol_no/022)<br>The Day Before §4, presque sous la dalle | Au-dessus des observateurs à cet instant. Ni hauteur de maison, ni position permanente. [D03](../divergences.md#d03) |
| C202 | **Plateau**<br>Diamètre | **près de 8 km** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires)<br>Rosée matinale §1515 | Valeur de travail du roman principal, en attente du texte japonais. [D117](../divergences.md#d117) · [D188](../divergences.md#d188) |
| C203 | **Plateau**<br>Diamètre | **> 8 km** | SAO traduit<br>Provisoire | [F2](../lectures.md#concordance-des-exemplaires) · [ZN2D](https://www.bookwalker.com.tw/search?detail=1&m=3&order=rank&series=766)<br>Rosée matinale, F2 p. 165 et passage ZH | Le chinois indique un léger dépassement. En anglais, le dépassement est une possibilité. [D117](../divergences.md#d117) · [D188](../divergences.md#d188) |
| C204 | **Depuis le chalet**<br>Distance au secteur boisé au nord-est | **≈ 2 km** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Rosée matinale §1515, F2 p. 165 | Distance annoncée vers une destination. Le trajet contourne de l’eau et monte. [D15](../divergences.md#d15) |
| C205 | **Chalet**<br>Hauteur usuelle du plafond | **≈ 100 m** | SAO traduit<br>Provisoire | [F1](../lectures.md#concordance-des-exemplaires) · [ZN1D](https://www.bookwalker.com.tw/product/5087)<br>SAO 1, p. 225, ZH ch. 17 | Le japonais de SAO 22 indique une proximité de la dalle à 90 m. [D03](../divergences.md#d03) · [D173](../divergences.md#d173) |
| C206 | **Chalet**<br>Hauteur usuelle du plafond | **≈ 1000 m** | SAO traduit<br>Variante | [T1](../lectures.md#concordance-des-exemplaires) · [V5](../lectures.md#concordance-des-exemplaires)<br>SAO 1 §2030, V5 p. 144 | En conflit avec les vues et la règle générale. Valeur conservée à titre documentaire. [D03](../divergences.md#d03) |
| C207 | **Chalet**<br>Décompte des pièces | **2 pièces** | SAO traduit<br>À vérifier | [T1](../lectures.md#concordance-des-exemplaires) · [F1](../lectures.md#concordance-des-exemplaires) · [V5](../lectures.md#concordance-des-exemplaires) · [ZN1D](https://www.bookwalker.com.tw/product/5087) · [EN1D](https://yenpress.com/titles/9780316371247-sword-art-online-1-aincrad-light-novel)<br>SAO 1 §2029, F1 p. 225, V5 p. 144, EN et ZH ch. 17 | L’original de cette phrase manque. Sens du décompte à contrôler. [D102](../divergences.md#d102) |
| C208 | **Chalet**<br>Décompte des pièces | **3 pièces** | Annexe japonaise<br>À vérifier | [BJM1](https://booklive.jp/product/index/title_id/20192883/vol_no/001) · [SDJPBW](https://bookwalker.jp/de1e681cd1-a4ff-4b2a-b450-f78ef9e3b547/?sample=1)<br>Sugary Days §1, p. 15 et 35 | Décompte du récit annexe, à comparer à celui de SAO 1. La salle de bains doit être dessinée dans les deux cas. [D102](../divergences.md#d102) |
| C209 | **Chalet, salle de bains**<br>Petit côté de la pièce | **≈ 2 m** | Annexe japonaise<br>Complément | [BJM1](https://booklive.jp/product/index/title_id/20192883/vol_no/001) · [SDJPBW](https://bookwalker.jp/de1e681cd1-a4ff-4b2a-b450-f78ef9e3b547/?sample=1)<br>Sugary Days, description du matin, SDJPBW p. 43 | Orientation du grand côté non précisée. |
| C210 | **Chalet, salle de bains**<br>Grand côté de la pièce | **≈ 4 m** | Annexe japonaise<br>Complément | [BJM1](https://booklive.jp/product/index/title_id/20192883/vol_no/001) · [SDJPBW](https://bookwalker.jp/de1e681cd1-a4ff-4b2a-b450-f78ef9e3b547/?sample=1)<br>Sugary Days, description du matin, SDJPBW p. 43 | La pièce inclut du dégagement autour de la cuve. |
| C211 | **Chalet, salle de bains**<br>Grand côté de la baignoire | **2 m** | Annexe japonaise<br>Complément | [BJM1](https://booklive.jp/product/index/title_id/20192883/vol_no/001) · [SDJPBW](https://bookwalker.jp/de1e681cd1-a4ff-4b2a-b450-f78ef9e3b547/?sample=1)<br>Sugary Days, description du matin, SDJPBW p. 35, 43–44 et 49 | Cuve en hinoki alimentée par un conduit en céramique. |
| C212 | **Chalet, salle de bains**<br>Contenance de la baignoire | **≈ 500 L** | Annexe japonaise<br>Complément | [BJM1](https://booklive.jp/product/index/title_id/20192883/vol_no/001) · [SDJPBW](https://bookwalker.jp/de1e681cd1-a4ff-4b2a-b450-f78ef9e3b547/?sample=1)<br>Sugary Days, description du matin, SDJPBW p. 35 | Volume estimé. La forme de la section et la hauteur d’eau restent inconnues. |
| C213 | **Coral**<br>Hauteur de clôture | **≈ 1,5 m** | Annexe traduite<br>Provisoire | [MEANS1](https://www.kadokawa.co.jp/product/322606000124/) · [MEANS6](https://www.kadokawa.co.jp/product/322606000124/)<br>Sugary Days 1, recherche d’un meuble, retour dans le 6 | Clôture du village, distincte des garde-corps du chalet. |
| C214 | **Chalet**<br>Dépassement des rondins à l’angle | **≈ 50 cm** | Annexe traduite<br>Provisoire | [MEANS12](https://www.kadokawa.co.jp/product/322606000124/)<br>Sugary Days 12, trajet le long du mur | Saillie locale du bois, indépendante de l’épaisseur du mur. [D119](../divergences.md#d119) |
| C215 | **Plateau**<br>Rayon | **≈ 8 km** | Annexe traduite<br>Variante | [MEANS10](https://www.kadokawa.co.jp/product/322606000124/)<br>Sugary Days 10, après la découverte du noyer | Confusion possible entre rayon et diamètre. Aucune conversion en diamètre de référence. [D117](../divergences.md#d117) · [D188](../divergences.md#d188) |
| C216 | **Plateau**<br>Diamètre | **≈ 9 km** | Commentaire japonais repris<br>Variante | [KC11](https://yaraon.blog109.fc2.com/blog-entry-11862.html)<br>Message de Kawahara 246986911263117315 | Commentaire japonais repris à propos de l’épisode 11. Ne pas moyenner avec le roman. [D188](../divergences.md#d188) |
| C217 | **Plateau**<br>Diamètre | **> 8 km** | Version Web traduite<br>Variante | [WEBX2](https://reekilynn.github.io/ultdonline/sao-web/)<br>4 Days, jour 1 §49 | Un peu plus de 8 km dans le récit antérieur. [D117](../divergences.md#d117) · [D188](../divergences.md#d188) |
| C218 | **Plateau**<br>Hauteur de la dalle | **≈ 100 m** | Version Web traduite<br>Variante | [WEB05](https://reekilynn.github.io/ultdonline/sao-web/)<br>Aincrad, ch. 15–17 §301–306 | Valeur du texte antérieur, cohérente avec l’anglais de SAO 1. [D03](../divergences.md#d03) |

[Sommaire](#sommaire)

## Étage 035

[Fiche](../../etages/035.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C219 | **Bois compartimenté**<br>Distance visible jusqu’à la limite | **≈ 50 m** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Le Renne au nez rouge §2865, F2 p. 313 | Depuis la position du regard. Ce n’est ni le côté ni le demi-côté d’une section. |

[Sommaire](#sommaire)

## Étage 039

[Fiche](../../etages/039.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C220 | **Nolfret, demeure**<br>Niveaux | **2 niveaux** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 2 | Demeure proche d’une sortie. Identité avec la petite maison de SAO 1 à vérifier. [D104](../divergences.md#d104) |
| C221 | **Nolfret, pièce nord**<br>Surface | **≈ 10 tatamis** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 2 | Fenêtre vers le sud au niveau haut. [D104](../divergences.md#d104) |
| C222 | **Nolfret, pièce nord**<br>Largeur du bureau | **près de 2 m** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 2 | Largeur du meuble, indépendante des dimensions de la pièce. [D104](../divergences.md#d104) |
| C223 | **Source des collines**<br>Hauteur du rocher | **≈ 3 m** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 4 | La source émerge du flanc. Aucune hauteur de chute mesurée. |

[Sommaire](#sommaire)

## Étage 040

[Fiche](../../etages/040.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C224 | **Jaileum**<br>Hauteur de l’enceinte | **≥ 20 m** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 3 | Les quatre côtés ne suffisent pas à imposer une ville carrée. |
| C225 | **Ruines de la prison**<br>Largeur de la cour | **≈ 20 m** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 5 | Espace pavé à ciel ouvert derrière la grille. |
| C226 | **Ruines de la prison**<br>Profondeur de la cour | **≈ 30 m** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 5 | Axe depuis le seuil. Cour distincte de la place urbaine. |
| C227 | **Ruines de la prison**<br>Hauteur des murs latéraux | **> 10 m** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 5 | Des ouvertures donnent sur des passages sombres. |
| C228 | **Tour, niveau 23**<br>Largeur de galerie | **6 m** | Annexe traduite<br>Provisoire | [SSCH](https://sao-movie.net/sp/theater/novelty.html)<br>Hopeful Chant, partie 1 | Le rang du niveau est interne. Aucun décompte complet de la tour. |

[Sommaire](#sommaire)

## Étage 046

[Fiche](../../etages/046.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C229 | **Vallée des Fourmis**<br>Trajet vers le passage étroit | **≈ 30 m** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Le Renne au nez rouge §2617, F2 p. 280 | Le point de départ de la course reste à situer. [D201](../divergences.md#d201) |
| C230 | **Vallée des Fourmis**<br>Longueur du défilé | **≈ 30 m** | SAO traduit<br>Provisoire | [ZN2E](https://www.bookwalker.com.tw/search?detail=1&m=3&order=rank&series=766)<br>Le Renne au nez rouge, première section | La traduction chinoise évoque le total. La profondeur des grottes est indépendante. [D201](../divergences.md#d201) · [D242](../divergences.md#d242) |

[Sommaire](#sommaire)

## Étage 048

[Fiche](../../etages/048.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C231 | **リンダース, sortie de la forge**<br>Hauteur du plafond | **≈ 100 m** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Douceur du cœur §1448, F2 p. 156 | Distance à la dalle depuis le secteur de la boutique. [D03](../divergences.md#d03) |
| C232 | **Forge**<br>Niveaux du commerce et logement | **2 niveaux** | Annexe traduite<br>Provisoire | [MEANW](https://store.kadokawa.co.jp/shop/g/g301908000277/)<br>Sound of Water, Sound of Hammer, début | Magasin et atelier sur rue. Chambres et cuisine en haut. |
| C233 | **Forge**<br>Pièces au-dessus de l’atelier | **4 pièces** | Annexe traduite<br>Provisoire | [MEANW](https://store.kadokawa.co.jp/shop/g/g301908000277/)<br>Sound of Water, Sound of Hammer, début | Comprend la cuisine. Sens des pièces à confirmer. |
| C234 | **Forge**<br>Roue hydraulique arrière | **1 roue** | Annexe traduite<br>Provisoire | [MEANW](https://store.kadokawa.co.jp/shop/g/g301908000277/)<br>Sound of Water, Sound of Hammer, atelier | La roue à l’arrière et la meule intérieure sont distinctes. |
| C235 | **Commerce du nord**<br>Roues hydrauliques | **2 roues** | Annexe traduite<br>Provisoire | [MEANW](https://store.kadokawa.co.jp/shop/g/g301908000277/)<br>Sound of Water, Sound of Hammer, comparaison | Autre commerce, séparé de la forge. |

[Sommaire](#sommaire)

## Étage 050

[Fiche](../../etages/050.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C236 | **Algade**<br>Hauteur du portail | **5 m** | SAO traduit<br>Provisoire | [T1](../lectures.md#concordance-des-exemplaires) · [V5](../lectures.md#concordance-des-exemplaires)<br>SAO 1 §596, V5 p. 44 | Les deux témoins français donnent la hauteur, sans largeur libre. [D257](../divergences.md#d257) |
| C237 | **Algade**<br>Hauteur du portail | **> 5 m** | SAO traduit<br>Provisoire | [F1](../lectures.md#concordance-des-exemplaires)<br>SAO 1 p. 72 | L’anglais donne une borne. Contrôler le japonais avant de figer le sommet de l’arche. [D257](../divergences.md#d257) |
| C238 | **Algade, restaurant des ruelles**<br>Tables | **2 tables** | Annexe traduite<br>Provisoire | [MEAN6](https://store.kadokawa.co.jp/shop/g/g301908000277/)<br>Algade Showdown, retour dans l’échoppe | Capacité décrite pour ce petit établissement. |
| C239 | **Algade, restaurant des ruelles**<br>Places par table | **4 places** | Annexe traduite<br>Provisoire | [MEAN6](https://store.kadokawa.co.jp/shop/g/g301908000277/)<br>Algade Showdown, retour dans l’échoppe | Huit sièges aux deux tables. |
| C240 | **Algade, restaurant des ruelles**<br>Sièges au comptoir | **4 places** | Annexe traduite<br>Provisoire | [MEAN6](https://store.kadokawa.co.jp/shop/g/g301908000277/)<br>Algade Showdown, retour dans l’échoppe | Douze places au total en incluant les deux tables. |
| C241 | **Algade, commerce et logement**<br>Niveaux observés | **≥ 2 niveaux** | Annexe traduite<br>Provisoire | [MEANS10](https://www.kadokawa.co.jp/product/322606000124/) · [MEANS9](https://www.kadokawa.co.jp/product/322606000124/) · [MEANS11](https://www.kadokawa.co.jp/product/322606000124/)<br>Sugary Days 9–11, comptoir puis montée | Logement au-dessus du magasin. Aucun nombre maximal attesté. |

[Sommaire](#sommaire)

## Étage 055

[Fiche](../../etages/055.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C242 | **Montagne de l’ouest**<br>Hauteur maximale théorique | **≤ 100 m** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Douceur du cœur §867, F2 p. 98 | Limite imposée par la dalle. Le sommet reste sans cote précise. [D03](../divergences.md#d03) · [D21](../divergences.md#d21) |
| C243 | **Montagne de l’ouest**<br>Diamètre de l’orifice | **≥ 10 m** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Douceur du cœur §894, F2 p. 101 | Ouverture au sommet du puits de glace. [D21](../divergences.md#d21) · [D240](../divergences.md#d240) |
| C244 | **Montagne de l’ouest**<br>Diamètre du fond | **≈ 10 m** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Douceur du cœur §991, [F2 p. 110 relue](../sources/sao-1-2.md#relecture-séquentielle-du-pdf-f2--pages-105112) | La section intermédiaire peut changer. [D240](../divergences.md#d240) |
| C245 | **Montagne de l’ouest**<br>Du fond jusqu’au sommet | **≈ 80 m** | SAO traduit<br>Provisoire | [T2](../lectures.md#concordance-des-exemplaires) · [F2](../lectures.md#concordance-des-exemplaires)<br>Douceur du cœur §999, [F2 p. 111 relue](../sources/sao-1-2.md#relecture-séquentielle-du-pdf-f2--pages-105112) | Estimation donnée en discutant de la portée de la voix. [D03](../divergences.md#d03) · [D240](../divergences.md#d240) |
| C246 | **Granzam vers la tour**<br>Trajet jusqu’à la halte | **5 km** | SAO traduit<br>Provisoire | [T1](../lectures.md#concordance-des-exemplaires) · [F1](../lectures.md#concordance-des-exemplaires) · [V5](../lectures.md#concordance-des-exemplaires)<br>SAO 1 §1887, F1 p. 209, V5 p. 133 | Depuis la porte ouest à travers le relief. Le chemin continue au-delà de la halte. [D258](../divergences.md#d258) |

[Sommaire](#sommaire)

## Étage 056

[Fiche](../../etages/056.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C247 | **Siège fortifié en hauteur**<br>Grand côté du bain de marbre | **10 m** | Annexe japonaise<br>À vérifier | [BJM1](https://booklive.jp/product/index/title_id/20192883/vol_no/001) · [SDJPBW](https://bookwalker.jp/de1e681cd1-a4ff-4b2a-b450-f78ef9e3b547/?sample=1)<br>Sugary Days, comparaison au bain du 22ᵉ, SDJPBW p. 43 | Propos rapporté dans le roman. L’emplacement par rapport à Pani est inconnu. [D254](../divergences.md#d254) |

[Sommaire](#sommaire)

## Étage 058

[Fiche](../../etages/058.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C248 | **Montagne de l’ouest dans le récit Web**<br>Diamètre de l’orifice | **≥ 10 m** | Version Web traduite<br>Variante | [WEBX3](https://reekilynn.github.io/ultdonline/sao-web/)<br>Ex3, ch. 1–2, §218–253 | Le récit édité situe cette scène au 55ᵉ. Aucun puits ajouté au 58ᵉ. [D240](../divergences.md#d240) |
| C249 | **Montagne de l’ouest dans le récit Web**<br>Du fond jusqu’au sommet | **≈ 80 m** | Version Web traduite<br>Variante | [WEBX3](https://reekilynn.github.io/ultdonline/sao-web/) · [WEBX3B](https://reekilynn.github.io/ultdonline/sao-web/)<br>Ex3, ch. 1–2 §369–376, ch. 3–4 §106 | Autre attribution du même passage. Aucune transposition au 58ᵉ de référence. [D240](../divergences.md#d240) |

[Sommaire](#sommaire)

## Étage 061

[Fiche](../../etages/061.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C250 | **Selmburg**<br>Hauteur de la couverture | **≈ 100 m** | SAO traduit<br>Provisoire | [T1](../lectures.md#concordance-des-exemplaires) · [F1](../lectures.md#concordance-des-exemplaires) · [V5](../sources/sao-1-2.md#relecture-séquentielle-du-pdf-v5--pages-5764)<br>SAO 1 §816, F1 p. 95, V5 p. 60 | Au pied de l’escalier, en sortant du logement. Couverture d’acier et de pierre, nuit sans étoiles ; point de vue local, épaisseur inconnue. [D03](../divergences.md#d03) · [D173](../divergences.md#d173) |
| C251 | **Selmburg, résidence**<br>Niveaux du bâtiment | **2 niveaux** | SAO traduit<br>À vérifier | [T1](../lectures.md#concordance-des-exemplaires) · [V5](../lectures.md#concordance-des-exemplaires)<br>SAO 1 §725, V5 p. 54 | Décompte des témoins français. Ne pas appliquer de décalage systématique. [D186](../divergences.md#d186) |
| C252 | **Selmburg, résidence**<br>Niveaux du bâtiment | **3 niveaux** | SAO traduit<br>À vérifier | [F1](../lectures.md#concordance-des-exemplaires)<br>SAO 1 p. 86 | Décompte du PDF anglais, à vérifier dans le japonais. [D186](../divergences.md#d186) |
| C253 | **Selmburg, résidence**<br>Rang du logement | **3 niveau** | SAO traduit<br>À vérifier | [EN1B](https://yenpress.com/titles/9780316371247-sword-art-online-1-aincrad-light-novel) · [ZN1C](https://www.bookwalker.com.tw/product/5087)<br>SAO 1, arrivée dans le quartier résidentiel | La hauteur d’une porte dans le bâtiment ne donne pas le nombre total de niveaux. [D186](../divergences.md#d186) |

[Sommaire](#sommaire)

## Étage 074

[Fiche](../../etages/074.md) · [Retour au sommaire](#sommaire)

| ID | Lieu et grandeur | Lecture | Origine et statut | Passage | Limite et comparaison |
|---|---|---|---|---|---|
| C254 | **Chemin après la forêt**<br>Descente du talus | **près de 10 ft**<br>conversion 3,048 m | SAO traduit<br>Provisoire | [EN1C](https://yenpress.com/titles/9780316371247-sword-art-online-1-aincrad-light-novel)<br>SAO 1 ch. 8, retour sur le chemin | Cote locale avant la prairie. Les trois exemplaires transmis ne chiffrent pas le saut. [D241](../divergences.md#d241) |
| C255 | **Chemin après la forêt**<br>Descente du talus | **3 m** | SAO traduit<br>Provisoire | [ZN1B](https://www.bookwalker.com.tw/product/5087)<br>SAO 1 ch. 8, retour sur le chemin | Du point d’observation au sentier. La plante voisine est plus petite. [D241](../divergences.md#d241) |
| C256 | **Plateau du récit Web**<br>Diamètre | **près de 4 km** | Version Web traduite<br>Variante | [WEB01](https://reekilynn.github.io/ultdonline/sao-web/)<br>Ancienne rédaction, ch. 1–4 §29–30 | Le roman édité reste prioritaire. Cette valeur ne fixe pas le profil du château. [D239](../divergences.md#d239) |
| C257 | **Plateau du récit Web**<br>Hauteur de la couverture | **≈ 100 m** | Version Web traduite<br>Variante | [WEB01](https://reekilynn.github.io/ultdonline/sao-web/)<br>Ancienne rédaction, ch. 1–4 §29–36 | Valeur générale dans le témoin antérieur. [D239](../divergences.md#d239) |
| C258 | **Chemin dans le récit Web**<br>Dénivelé du talus | **3 m** | Version Web traduite<br>Variante | [WEB03](https://reekilynn.github.io/ultdonline/sao-web/)<br>Ancienne rédaction, ch. 8–11 §54 | Convergence avec les deux traductions du roman. La mesure japonaise reste à contrôler. [D241](../divergences.md#d241) |

[Sommaire](#sommaire)
