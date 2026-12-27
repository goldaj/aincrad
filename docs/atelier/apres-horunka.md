# Après Horunka, comment agrandir le premier plateau ?

[Atelier](README.md#dune-zone-à-la-suivante) · [Carte V2](../cartes/001-v2/README.md) · [Promenade](../horunka/README.md) · [Journal](../journal/README.md#27-décembre-2026--horunka-sur-pc-et-en-réalité-virtuelle)

**27 décembre 2026 · Proposition à discuter après la finition d’Horunka.** Aucun développement engagé, aucun essai de l’extension effectué.

Je recommande de **donner une forme à tout le plateau et de faire grandir la promenade depuis Horunka**. Le premier voyage aurait une destination visible au sortir des bois, la porte nord-ouest de la Cité du Départ. On pourrait la rejoindre avant de devoir dessiner chacune des rues derrière le rempart.

## Ce que signifie « avoir tout le premier étage »

| État du décor | Ce que le visiteur peut faire | Ce qui reste à vérifier |
|---|---|---|
| Représenté | Survoler le relief, reconnaître les forêts et les villes, comprendre où passent les routes. | Une route dessinée peut encore buter sur un talus ou un pont sans tablier. |
| Praticable | Marcher entre deux lieux, quitter le chemin sur les abords ouverts et revenir sans rupture. | Un trajet réussi ne dit rien des secteurs voisins ni de la finition. |
| Détaillé | S’arrêter à un pas d’un tronc, se retourner, inspecter un seuil et retrouver la qualité recherchée à Horunka. | L’appréciation visuelle du joueur reste distincte des contrôles de circulation. |

Suivre séparément la surface représentée, les liaisons effectivement parcourues dans les deux sens et les secteurs revus à hauteur d’œil. Une seule jauge masquerait le travail restant.

## Comparaison des stratégies

Les avantages et les risques ci-dessous sont des hypothèses de production. Aucun délai ni gain de performance n’a été mesuré pour ces options.

| Stratégie | Avantage principal | Inconvénient principal | Quand la privilégier |
|---|---|---|---|
| **1. Étendre largement les alentours** par prés, champs et bois | On peut sortir du village, choisir sa direction et réutiliser les plantations sur de grandes surfaces. | Des bosquets trop semblables se remarquent vite à pied. Un bon résultat en plaine renseigne peu sur une porte de ville ou une falaise. | Pour obtenir rapidement une grande promenade libre autour d’Horunka. |
| **2. Rendre tout l’extérieur praticable en version simplifiée**, puis détailler | On peut tenter de vraies traversées, juger les distances, contourner un massif et choisir les prochains lieux en les visitant. | Même sommaires, les traversées d’eau, les pentes et les rues demandent des raccords. On risque de refaire beaucoup de volumes provisoires et de laisser longtemps des lieux pauvres de près. | Si la liberté d’aller partout dès la première version prime sur la finition des abords. |
| **3. Détailler un autre lieu isolé**, par exemple le pont et la ferme de Tolbana | On apprend à traiter une architecture différente et on obtient une seconde scène marquante. | Le voyage reste impossible. Des accès, niveaux ou perspectives peuvent devoir changer lors du raccord. | Pour lever une difficulté artistique précise avant de répéter un ouvrage ailleurs. |
| **4. Relier d’abord deux destinations** par un seul parcours soigné | Chaque avancée se ressent en marchant. On découvre les défauts de transition sur un trajet complet. | Un détour ou un survol révèle vite les limites du décor. Les terres éloignées restent absentes. | Si l’objectif immédiat est une traversée mémorable. |
| **5. Représenter tout le plateau et étendre la marche par régions voisines** | Le paysage lointain donne du sens aux trajets. Chaque nouvelle région prolonge la précédente et peut conserver ses formes simples pour les vues éloignées. | Il faut maintenir l’accord entre silhouette et décor proche. On peut voir une destination avant de pouvoir l’atteindre. | **Choix proposé** pour concilier l’échelle de l’étage, la liberté de détour et la priorité à la marche. |

## Pourquoi combiner les deux premières approches

La [V2](../cartes/001-v2/donnees/README.md#mesurer-un-emplacement) dessine un disque de 5 km de rayon, soit environ **78,5 km²** en projection (π × 5²). Son [relief exportable à 1:1](README.md#relief-du-plateau) fournit déjà le sol entier. Sur la texture, les ponts, arbres et toits sont peints. La [grille de 10 m](../cartes/001-v2/donnees/README.md#hauteurs-interprétées) laisse ouverts les petits franchissements et les fonds des cours d’eau. La [Cité](../cartes/001-v2/donnees/README.md) occupe à elle seule 15,71 km² dans le dessin. Le sud est confirmé en japonais, le cinquième retenu d’après les traductions de SAO 1 reste à vérifier dans la phrase originale.

La [promenade actuelle](../horunka/secteurs.md) couvre un rayon de **300 m**. Les plantations se chargent par secteurs. Le terrain, les bâtiments et les collisions proches restent disponibles dans le pilote. Le premier risque à lever est donc le passage d’un sol et de ses obstacles au suivant. Une grande forêt supplémentaire testerait mal les vues sur la ville. Une maquette générale vue du ciel laisserait ce passage sans réponse.

### Ordre proposé

1. **Franchir une première limite.** Une fois Horunka terminé, partir de la place, sortir par les champs du sud, dépasser le rayon actuel dans le bois et revenir. Garder la version achevée du village comme témoin. Vérifier ce raccord avant de le multiplier.
2. **Donner une silhouette à l’étage entier.** Reprendre le relief de la V2, les eaux, les masses forestières, le ressaut de Dalhari, les grands axes, les remparts et les volumes des bourgs. Garder la même implantation à toutes les distances. Limiter le chargement détaillé au voisinage utile du visiteur. Pour la porte, proposer dès ce stade une ouverture dans l’axe de la route et à son niveau. Les ferrures peuvent attendre.
3. **Ouvrir une vraie région autour du premier trajet.** Depuis Horunka, traverser la forêt, déboucher dans la prairie de l’ouest et rejoindre la porte nord-ouest de la Cité. Prévoir des détours dans les prés et une vue de retour vers les bois. S’arrêter au seuil évite de faire dépendre la sortie de l’aménagement de la Cité entière.
4. **Choisir la suite à pied.** Au nord, le chemin des racines mène jusqu’à l’entrée de la grotte, sur **1,63 km** de plan. Ce second axe éprouverait le sous-bois et la paroi. La galerie relève d’un chantier distinct. À chaque extension, conserver les formes utiles de loin et remplacer localement celles qui trahissent l’échelle de près.

**Pourquoi partir vers la Cité ?** En **2,52 km** de plan, on passerait d’un espace fermé sous les arbres à un paysage ouvert où le rempart aide à s’orienter. La marche inverse permettrait de juger si l’on retrouve le village depuis la prairie. Un unique tronçon confronte ainsi la qualité des feuilles à portée de main et la lecture d’une ville à distance.

### Appuis et limites du tracé

- Les [lectures de la V2](../cartes/001-v2/donnees/lectures.csv) distinguent la sortie nord-ouest, la prairie et le bois de SAO 1 en japonais (L003), le nom d’Horunka dans SAO 8 en traduction (L019) et les abords du village dans le récit annexe traduit (L047–048). Cette note reprend le relevé existant.
- Les [repères](../cartes/001-v2/donnees/reperes.csv) signalent l’apport de gingadude15 sur World Anvil pour la piste entre les masses boisées (F004). Les courbes, les coordonnées et le dessin de la porte relèvent du projet. L’animé de 2012 guide les ambiances compatibles.
- Dans les [itinéraires V2](../cartes/001-v2/donnees/itineraires.json), lire `troncons.ouest` en sens inverse (2 518 m) et `troncons.nord-bois` (1 634 m). Les 9 897 m de `circuits.ouest` vont de la Cité jusqu’à Tolbana. Ce sont des longueurs à plat du dessin, sans durée de marche déduite.

## GOLD-R&D · Comment remettre ce choix à l’épreuve

**Question pour un futur essai.** À qualité proche identique, la présence du plateau simplifié permet-elle de mieux s’orienter en gardant la marche fluide et les secteurs éloignés déchargés ? Suivre la [méthode du dépôt](../../PROJECT_TOOLKIT.md#choix-pour-aincrad) et le [guide de raccord](README.md#dune-zone-à-la-suivante). Ce dernier fournit les deux repères de contrôle, la coupe de frontière et l’attribution de chaque objet de bord à une seule zone.

| Étape future | Comparaison et règle de décision |
|---|---|
| Fixer le témoin | Archiver la révision d’Horunka achevé, la carte, le matériel, le profil, la résolution, l’horizon, les vues et les budgets de temps d’image et de mémoire avant les mesures. Rejouer la [marche locale](../horunka/comparaison.md#marche-à-hauteur-dœil) et le [contrôle des secteurs](../horunka/secteurs.md#vérification-en-mouvement). Ces parcours existants restent locaux. |
| Isoler le coût du paysage | Comparer le même raccord seul puis avec les volumes lointains, en alternant les versions. Refaire au moins deux allers-retours par version, en marche, en vol rapide puis au retour au sol. Relever les temps d’image au 95ᵉ percentile, les pointes aux limites, la mémoire et les secteurs encore actifs après stabilisation. |
| Détecter un échec | Un trou, un bloc nécessaire absent, un obstacle doublé, une perte de contact sur le chemin, un index conservé hors portée sans usage ou un budget dépassé invalide le passage concerné. Garder les échecs et rejouer après correction. Séparer les profils locaux jusqu’à Équilibré, l’Ultra sur le PC de référence et les essais physiques Rift CV1 et Quest 1. |
| Juger la visite | Aux mêmes points, comparer la sortie du bois, le demi-tour et l’approche du seuil. Le joueur reconnaît-il sa direction sans ouvrir la carte ? Repère-t-il des répétitions ou une rupture de qualité ? Consigner son avis séparément des mesures. |

Si le raccord échoue, corriger la limite avant toute extension. Si le raccord tient mais que le paysage général coûte trop cher ou aide peu à s’orienter, privilégier **l’option 1** autour du trajet. Si les deux tiennent et que les repères aident le visiteur, étendre **l’option 5**. Un résultat sur deux zones ne garantit pas la tenue de l’étage entier.

Pour réexaminer **l’option 2**, relever aussi le temps de préparation, de correction et de reprise après finition sur une parcelle de prairie, une traversée boisée et un accès bâti. Si le travail provisoire se réutilise bien dans les trois cas, avancer la mise en circulation générale devient plus intéressant. Extrapoler le seul coût d’un pré à toute la Cité fausserait la comparaison.
