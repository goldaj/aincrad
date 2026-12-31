# Stratégie à long terme pour les 100 étages d’Aincrad

**Orientation du 28 décembre 2026** · [Journal de la décision](journal/README.md#stratégie-à-long-terme--28-décembre-2026) · [Travail en cours sur le premier plateau](atelier/feuille-de-route-001.md#reprise-par-le-prochain-agent) · [GOLD-R&D](../PROJECT_TOOLKIT.md#choix-pour-aincrad)

**Construire d’abord un monde dans lequel on a envie de se promener.** Le rendre ensuite habitable, y développer une aventure solo et garder la possibilité de le partager. L’exploration libre restera disponible même si les étapes suivantes aboutissent.

**Contexte d'auteur, distinct des décisions du projet.** Lors de la [conférence CEDEC du 30 août 2017](https://cedec.cesa.or.jp/2017/session/KN/s5966bc0d596d9.html), Kawahara a décrit comme souhait futur un RPG en réseau compatible VR dans lequel on joue un inconnu et parcourt les cent plateaux. Les [deux comptes rendus contemporains](https://www.gamer.ne.jp/news/201708310029/) ([Famitsu](https://www.famitsu.com/news/201708/30140772.html)) rapportent la même prise de parole. Ce rapprochement ne change ni l'ordre de réalisation ni le périmètre de l'exploration solo ; il ne signifie pas que ce projet serait approuvé ou licencié par l'auteur. [Source et limites](sources/complements.md#kawahara-au-cedec-2017--le-jeu-des-cent-étages-comme-souhait).


**Périmètre actuel.** L’exploration solo du premier plateau comprend les [extérieurs](plateau/README.md), les [dix bâtiments d’Horunka](horunka/interieurs.md) et les [passages](plateau/passages.md) sur PC. La grotte et les ruines traversent le relief. Depuis la 0.6.0, les [vingt niveaux du labyrinthe](plateau/passages.md#de-la-tour-à-urbus) mènent à la falaise du 002, puis à la vallée et aux rues d’Urbus. Les [cinq phases](atelier/feuille-de-route-001.md#les-cinq-phases) décrivent la construction des extérieurs. Les dix étapes ci-dessous indiquent une direction pour le projet entier. Les personnages, combats et fonctions réseau restent futurs.

[À anticiper maintenant](#à-anticiper-dès-maintenant) · [Dix étapes](#les-dix-étapes) · [Du premier au deuxième plateau](#du-premier-au-deuxième-plateau) · [Modes de visite](#les-modes-de-visite) · [Industrialisation](#industrialiser-sans-uniformiser) · [Décisions et essais](#décider-avec-gold-rd)

## À anticiper dès maintenant

Lorsqu’un secteur est repris, relever les contraintes qui changeraient sa géométrie ou rendraient sa révision coûteuse. Utiliser la [fiche de reprise existante](atelier/feuille-de-route-001.md#fiche-de-reprise). Les exemples suivants indiquent ce qui peut être décidé sur le plan, dans une coupe ou dans les notes du lieu.

| Décision lors du travail sur le décor | Ce qu’elle préserve pour la suite | Ce qui peut attendre |
|---|---|---|
| Distinguer les emprises établies, les environs incertains et les ajouts déplaçables. Conserver les sources, variantes et raisons du choix. | Une future lecture peut préciser le site d’un pont sans imposer de refaire le quartier. | Remplir toutes les parcelles ou attribuer une fonction à chaque ruine. |
| Coter les seuils, hauteurs libres, murs, fenêtres, planchers, escaliers possibles et caves. Regarder la façade depuis la rue et depuis le volume prévu. | Une auberge pourra recevoir des chambres, une boutique un arrière-magasin. | Ouvrir les portes, meubler ou programmer les interactions. |
| Réserver les deux extrémités des passages, les débouchés souterrains et le volume de la liaison verticale. Relever largeurs, pentes, virages, paliers et points de retour. | Marche, confort VR, futurs transports, circulation des habitants et gabarits des créatures. | Programmer la navigation des agents, les véhicules et les combats. |
| Distinguer les éléments fixes, mobiles et sensibles au climat. Relever les sources de lumière et de son, les abris et les écoulements. | Nuit, pluie, vent, eau et acoustique intérieure cohérents avec le lieu. | Simuler une météo complète ou imposer les mêmes saisons à chaque plateau. |
| Garder une identité stable pour les lieux, les accès et les objets qui devront conserver un état. Distinguer le lieu, son modèle et ses variantes graphiques. | Retrouver la même porte après un changement de maillage, de distance de rendu ou d’édition du plan. | Identifier chaque brin d’herbe ou construire une base de données générale. |
| Distinguer dans les notes ce qui relève du décor de référence, des modifications du monde et de la progression personnelle. Conserver graines, versions et corrections manuelles. | Sauvegarde, reprise après mise à jour et éventuel partage d’un monde. | Implémenter les sauvegardes de progression, comptes et serveurs. |

**Exemple pour le prochain agent.** Si la façade de l’auberge d’Horunka change, relever l’adresse stable du lieu, l’altitude du seuil, l’espace nécessaire derrière la porte et l’alignement des baies avec un plancher possible. Comparer les vues depuis la rue et les accès voisins. La façade peut rester fermée. Les [numéros E du relevé V2](cartes/001-v2/donnees/README.md#extraire-un-secteur) sont des rangs propres à une édition. Employer un identifiant durable du lieu dans les futures sauvegardes.

## Les dix étapes

L’ordre décrit ce que le visiteur découvrira progressivement. Tester une difficulté sur un petit périmètre avant de reproduire une solution sur cent plateaux. Préciser à chaque fois le secteur éprouvé et ce qui reste à généraliser.

| Ambition | Étapes | Question à poser au joueur |
|---|---|---|
| Explorer | [1. Atlas](#1-cartographier-en-partant-du-connu) · [2. Extérieurs](#2-construire-les-extérieurs) · [3. Découvertes](#3-enrichir-les-régions-par-des-découvertes-originales) | Qu’est-ce qui donne envie de quitter le chemin ? |
| Habiter | [4. Milieu](#4-faire-évoluer-le-milieu) · [5. Intérieurs](#5-donner-de-la-profondeur-aux-lieux) · [6. Interactions et persistance](#6-interagir-et-retrouver-le-monde-après-une-absence) · [7. Vie](#7-introduire-la-vie) | Où aimerais-tu t’installer et que voudrais-tu retrouver à ton retour ? |
| Jouer | [8. Activités et quêtes](#8-proposer-des-activités-des-quêtes-et-une-économie) · [9. Jeu de rôle](#9-faire-de-laventure-solo-un-jeu-de-rôle) | Quelle activité ou aventure aurais-tu envie de reprendre demain ? |
| Partager | [10. Multijoueur éventuel](#10-évaluer-le-multijoueur-en-dernier) | Qu’aimerais-tu faire à plusieurs que le solo ne permet pas ? |

### 1. Cartographier en partant du connu

**Échelle de travail.** Partir des [100 superficies de conception](cartes/superficies.md). Les minima par étage totalisent environ 3 300 km² projetés. Le cumul dépasse la moitié dès le 26ᵉ. Confronter la ligne du plateau aux passages de sa fiche avant de tracer ses limites. Les [arrondis pratiques](cartes/superficies.md#arrondis-pour-les-plans) sont permis. La surface ne mesure ni la finition ni la durée du chantier.

**À reprendre plus tard.** Le monde utilisera les [huit bras du socle du 1ᵉʳ](chateau.md#les-huit-bras-du-socle). Leur modélisation reste différée jusqu’à la décision sur leur rôle et leur accès. Ils restent hors du cumul et des travaux en cours.

Viser une carte continue de chaque plateau, avec ses accès, ses destinations et ses relations avec les étages voisins. Le [bilan documentaire du 27 décembre 2026](bilan.md) compte 100 fiches, dont 38 avec un repère exploitable du premier SAO. Pour les 62 autres, la première passe n’a retenu aucun décor de ce monde. Ces nombres décrivent le dossier des sources. La surface représentée, les chemins praticables et la finition ont leur [suivi propre](atelier/feuille-de-route-001.md#suivre-chaque-secteur).

Appliquer [l’ordre de référence](../AGENTS.md#ordre-de-référence-pour-la-géographie). Vérifier le monde, privilégier la série principale de SAO et le japonais, compléter par les autres romans puis les autres documents officiels. Employer l’animé de 2012 pour les aspects compatibles, les contributions de lecteurs créditées pour les lacunes restantes. Distinguer lecture de l’original, traduction provisoire, image, notice et piste indirecte.

Pour chaque choix, distinguer **attesté**, **déduit de plusieurs indices**, **extrapolé pour compléter un lieu** ou **création originale**. Qualifier séparément position et aspect. Cette distinction de conception complète les provenances existantes sans modifier les notes. Conserver les divergences au dossier et une implantation unique sur le plan. Si un original précise un lieu jusqu’alors incertain, réexaminer l’emprise, déplacer au besoin l’ajout original et contrôler de nouveau les accès voisins.

**Avant d’étendre le dessin**, vérifier ce que l’exemple apprend réellement. Le [4ᵉ](cartes/004.md) permet d’étudier le courant et les quais. Au [50ᵉ](cartes/050.md), quatre directions et une échoppe à l’ouest laissent la géométrie des autres voies ouverte. Au [85ᵉ](../etages/085.md), le thème reste à inventer pour le premier SAO. Les décors des jeux gardent leur provenance. Ces exemples illustrent trois degrés de liberté.

### 2. Construire les extérieurs

Représenter le relief, les eaux, les silhouettes, les grandes voies et les ouvrages à l’échelle réelle. Ouvrir la marche par régions reliées, puis détailler les abords et les détours. Conserver [Horunka comme référence de qualité](atelier/feuille-de-route-001.md#horunka-comme-référence-de-qualité) et une identité propre à chaque région.

**Avant de multiplier les secteurs**, éprouver les raccords dans les deux sens, en vol puis au retour au sol. Contrôler les appuis, les changements de détail, la restitution hors portée et les panoramas. Préserver les [deux portées manuelles, Ultra et Max](atelier/portees-de-rendu.md). Chronométrer le trajet et recueillir séparément l’avis du joueur sur les chemins alternatifs. Repérer sur le plan les besoins futurs de transport et de cartographie personnelle.

### 3. Enrichir les régions par des découvertes originales

Partir d’une lacune réelle. Vérifier les emprises, les vues et les accès que le projet doit préserver. Les idées possibles comprennent une arche naturelle, une source chaude, une ancienne chaussée, des jardins suspendus, un moulin isolé ou un sentier derrière une cascade. Garder des découvertes facultatives, sans balise, quête ou récompense obligatoire. Préserver aussi les longues perspectives, le silence et les espaces ouverts.

**Avant de retenir un ajout**, relire le trajet aller et retour. Décrire ce qui attire le regard, ce qui distingue le lieu de ses voisins et comment le déplacer si une source nouvelle occupe sa place. Conserver le statut de création du projet même quand ce décor sert de référence artistique pour un autre étage.

### 4. Faire évoluer le milieu

Étendre progressivement les ambiances existantes au cycle jour-nuit, aux ombres, aux fenêtres éclairées, au brouillard, aux précipitations et aux sols humides. Étudier vent, cours d’eau, moulins, fumées, rideaux, enseignes, lanternes et son spatialisé. Décider plateau par plateau des phénomènes compatibles avec les sources, y compris les saisons éventuelles.

**Premier essai futur.** Revoir la même rue de jour, de nuit puis sous la pluie. Franchir une limite de secteur, revenir et comparer lumière, mouvement, abri et son. Vérifier séparément le coût de chaque effet, la lisibilité à pied et l’écoute réelle. Un test muet laisse l’ambiance sonore à apprécier.

### 5. Donner de la profondeur aux lieux

Éprouver d’abord des bâtiments contrastés, puis les passages naturels, les réseaux sous les villes et les donjons. Distinguer les maisons et commerces modulaires, les auberges, les édifices singuliers, les grottes, les égouts, les labyrinthes secondaires et principaux et les salles destinées à de futurs affrontements. Prévoir des usages crédibles pour le mobilier et la décoration.

**Avant de répéter une architecture**, faire rue → seuil → pièce → escalier → étage → rue. Examiner contacts, hauteur libre, vues par les fenêtres, lumière et son. Dans les galeries, vérifier également les deux débouchés, les bifurcations et la possibilité de faire demi-tour. Le [premier essai de passage entre plateaux](#du-premier-au-deuxième-plateau) doit précéder la généralisation des tours.

### 6. Interagir et retrouver le monde après une absence

Introduire les actions simples avant les objets de combat. Ouvrir une porte, allumer une lampe, s’asseoir, dormir, lire, cueillir, déplacer un objet, puiser de l’eau et aménager une habitation permettent d’éprouver les commandes en vue subjective et en VR. Définir quels changements sont personnels, partagés dans le monde, temporaires, permanents ou réinitialisés naturellement.

**Premier essai futur.** Poser un objet sur une table, quitter la zone, revenir, fermer la partie puis recharger. Refaire le test sur une copie de la sauvegarde après une mise à jour du décor. Vérifier l’identité de l’objet et son emplacement. Prévoir un retour sûr si son support a disparu. Conserver l’ancienne sauvegarde pendant l’essai de migration.

### 7. Introduire la vie

Commencer par la faune compatible avec le lieu, puis les habitants, artisans, commerçants et voyageurs. Introduire ensuite les créatures et leurs territoires. Distinguer les espèces attestées des inventions. Étudier animations, habitudes, coexistence et déplacement avant d’ajouter des règles de combat.

**Avant de peupler une ville**, suivre un habitant entre domicile, atelier et place. Vérifier les portes, le croisement sur un passage étroit, le retour après déchargement du secteur et le comportement si la voie est bloquée. Refaire le trajet avec des gabarits différents. Conserver la possibilité de visiter le décor seul.

### 8. Proposer des activités, des quêtes et une économie

Rendre possibles des activités pacifiques indépendantes du combat. Pêche, agriculture, récolte, cuisine, couture, forge, artisanat, commerce, logement, transport, enquête et recherche de trésors donnent un usage aux lieux. Commencer par une chaîne courte, puis introduire des quêtes de découverte. Les objectifs d’affrontement suivront les règles de combat.

**Avant d’étendre l’économie**, suivre une ressource de la récolte à la fabrication puis à la vente. Consigner ce qui entre, se transforme, se consomme et sort. Interrompre la quête, sauvegarder et reprendre à chaque étape sensible. Vérifier qu’aucun bien ni paiement ne se perd ou ne se dédouble. Juger séparément l’intérêt de refaire cette activité librement.

### 9. Faire de l’aventure solo un jeu de rôle

Introduire le combat, les armes et armures, les compétences, les enchaînements, les statistiques, les niveaux, les états, le butin et sa rareté. Équilibrer ensuite les rencontres, boss, déblocages entre plateaux, conséquences de la défaite et réapparitions. Les choix précis de progression restent ouverts.

**Anticipation limitée.** Avant de multiplier les donjons, un futur essai isolé pourra confronter un couloir, une porte et une salle à des déplacements et à un affrontement rudimentaire sur écran et en VR. Vérifier l’espace de mouvement, la caméra, le recul et la lecture des actions. Garder cet essai distinct de la promenade distribuée. Pour l’aventure complète, éprouver victoire, défaite, reprise et déblocage sans affecter l’accès libre au décor.

### 10. Évaluer le multijoueur en dernier

**Décision facultative.** Une fois l’aventure solo convaincante, décider si une promenade coopérative entre amis justifie son coût. Tester alors deux visiteurs, une porte, un objet et une reconnexion. Préciser qui peut modifier quoi, ce que chacun conserve et ce qui arrive quand l’hôte part. Vérifier que les deux visites retrouvent un état cohérent.

Un monde persistant en ligne demanderait une décision supplémentaire sur l’hébergement, les coûts, la capacité, la maintenance, la modération et la reprise après incident. Un essai à deux ne prouve rien sur une population nombreuse. Le solo et les sauvegardes locales doivent rester utilisables même si le projet s’arrête avant cette étape.

## Du premier au deuxième plateau

**Pour la prochaine intervention**, lire les [consignes](../AGENTS.md), le [journal](journal/README.md), le [point de reprise du plateau](atelier/feuille-de-route-001.md#reprise-par-le-prochain-agent) et la [revue de la promenade](plateau/revue.md). Ils indiquent ce qui est livré et ce qui reste à vérifier. La séquence suivante guide les expériences après la revue des extérieurs. Elle évite d’attendre la finition de cent plateaux pour découvrir une erreur de proportions.

| Ordre | Cas utile | Ce qu’il faut établir avant de généraliser |
|---|---|---|
| 1 | Revoir la promenade extérieure du 001 avec le joueur. | Comparer les mêmes poses à hauteur d’œil, reprendre les défauts de contact et de transition, puis documenter séparément les [essais sur les autres matériels](plateau/revue.md#essais-qui-demandent-un-autre-matériel). |
| 2 | [Trois intérieurs pilotes testés, dix bâtiments d’Horunka ouverts en 0.4.1](horunka/interieurs.md). | Garder les alignements entre façade, pièces, escaliers et rue. L’avis du joueur sur le pilote et les essais de l’ensemble du village ont des portées différentes. |
| 3 | [Grotte d’Horunka et ruines de Medai](plateau/passages.md) traversables dans les deux sens sur PC en 0.5.0. | À apprécier en personne, la lecture des bifurcations dans la pénombre et le retour à la lumière en rejoignant un autre versant. |
| 4 | [Niveau témoin du labyrinthe](plateau/passages.md#tour-du-labyrinthe) ouvert jusqu’au palier. | Éprouver l’orientation et la hauteur libre avant toute répétition. Les [23 plans V2](cartes/001-v2/donnees/README.md#galeries-et-tour) comprennent **20 niveaux d’une seule tour du 001**, la grotte, les ruines et le passage sous la Cité. La 0.6.0 a ouvert les 19 autres niveaux. Le passage sous la Cité reste une étude de conception. |
| 5 | L’arrivée et Urbus sont ouvertes sur le [plateau 002](../etages/002.md). Étendre ses extérieurs au-delà de la vallée. | Établir son repère, ses dimensions et ses propres milieux. Distinguer colimaçon du 001, seuil à mi-falaise du 002 et descente extérieure. Les [48 marches en traduction](divergences.md#d160) laissent la portée du décompte et le dénivelé ouverts. |
| 6 | [Aller et retour 001 ↔ 002 éprouvés sur PC](plateau/essais.md#version-windows-060). Préserver le parcours à chaque extension. | Retrouver plateau, position et orientation au retour et après reprise. Charger la transition utile, libérer l’étage quitté et contrôler la stabilité sur plusieurs cycles. Identifier toute liaison encore simulée. [Contrôle de raccord préparatoire](cartes/002-v1/fabrication/controles.md#raccord-001--002--préparation-du-futur-essai-dorientation) pour distinguer tangente, sens d’arrivée et premier mouvement. |
| 7 | Étendre l’atlas et la construction par familles de lieux. | Choisir le plateau suivant selon l’appui des sources, ses liaisons et ce qu’il apprend de nouveau. Conserver les inconnues, éviter de recopier la taille ou le climat du premier disque. |

## Les modes de visite

Partager les mêmes données géographiques et les mêmes modèles. Une modification de quartier doit pouvoir servir à tous les modes. Les états de partie et les conditions d’accès diffèrent selon l’expérience choisie.

| Expérience | Ce que le visiteur doit pouvoir faire |
|---|---|
| **Exploration libre, à conserver** | Visiter le décor à pied, en vol ou en VR, sans personnages, monstres, quêtes ni obligation de progression. |
| **Monde vivant, à terme** | Habiter, rencontrer, exercer une activité et découvrir des lieux paisiblement. |
| **Aventure solo, à terme** | Jouer les quêtes, affronter les dangers, progresser et débloquer de nouveaux accès. |
| **Monde partagé, éventuel** | Voyager ensemble en coopération, puis envisager séparément la persistance en ligne. |

## Industrialiser sans uniformiser

1. **Expérimenter** sur un exemple soigné et conserver ses sources éditables, ses réglages et ses vues. Pour chaque future création, étudier un tutoriel technique pertinent et noter ce qui a servi.
2. **Diversifier** avec un cas qui résiste à la première méthode. Une venelle en pente mettra en défaut certaines solutions adaptées à une maison isolée sur terrain plat.
3. **Automatiser** le geste répétitif observé. Garder les formes, matières, usages et repères singuliers dans le profil du lieu. Conserver les graines de variation, les exceptions et les retouches manuelles.
4. **Généraliser** après comparaison. Mutualiser ici les usages communs à plusieurs régions. Suivre la [procédure Agent Toolkit](../PROJECT_TOOLKIT.md#scènes-3d) pour ce qui sert à d’autres projets. Documenter la commande, les entrées, les sorties et les limites dans l’outil effectivement employé.
5. **Contrôler** un voisin inchangé, la possibilité de reproduire le lot, les raccords et les coûts. Marcher dans les deux sens, survoler puis revenir au sol. Rechercher les [répétitions visibles](atelier/feuille-de-route-001.md#industrialiser-en-gardant-des-lieux-reconnaissables) et conserver les variantes originales qui servent l’identité du lieu.

## Décider avec GOLD-R&D

Appliquer la [méthode du dépôt](../PROJECT_TOOLKIT.md#choix-pour-aincrad) aux décisions qui dépendent d’une mesure. Une retouche locale peut se limiter à un aperçu, un contrôle ciblé et une entrée de journal. Séparer fidélité aux sources, appréciation artistique du joueur et résultat technique.

| Moment | À consigner dans la fiche du lot |
|---|---|
| **Avant** | Question et décision concernée, version témoin, entrées et empreintes utiles, seule différence étudiée, matériel, profil, deux portées, trajet, mesure, seuil d’échec et répétitions prévues. Fixer les budgets sur la machine cible avant de comparer. |
| **Pendant** | Conditions réelles, commandes, écarts au plan, cas réussis, échecs et interruptions. Mesurer aussi la traversée. Sur [un pont de la Cité](plateau/essais.md#revoir-les-tabliers-des-boulevards), l’arrivée réussie cachait une secousse en chemin. Conserver localement les traces brutes et les captures privées. |
| **Après** | Rejouer depuis les mêmes entrées, vérifier un cas voisin et publier une synthèse expurgée. Préciser ce qui est adopté, corrigé, différé ou indéterminé, sur quel périmètre et avec quelles réserves. Indiquer comment revenir au témoin. |

### Exemple de décision à préparer

**Peut-on réutiliser un modèle d’escalier intérieur sans dégrader la circulation ?** Ce protocole est proposé pour un essai futur. Aucune mesure n’a été effectuée.

- **Témoin et variante.** Même auberge, façade, seuil, étage, éclairage, trajectoire et profil. Comparer un escalier ajusté à la main à sa variante produite par l’outil. Relever les tolérances du plan et les budgets de temps d’image avant l’essai.
- **Épreuve.** Alterner les deux versions sur deux allers-retours chacune. Partir de la rue, monter, se retourner, descendre et ressortir. Refaire le contrôle dans une maison étroite. Garder une façade voisine comme témoin inchangé.
- **Échec.** Un passage bloqué, une perte d’appui imprévue, une cote hors tolérance, une modification du voisin ou un dépassement du budget fixé impose de corriger ou de restreindre le domaine d’emploi. Si l’adoption repose sur un gain de temps, compter la préparation et les corrections manuelles.
- **Conclusion permise.** Un succès sur écran concerne les bâtiments et les profils éprouvés. Garder distincts l’Ultra et le Max sur la machine prévue, la stéréo simulée, le Rift CV1 et le Quest 1 reliés au PC. L’avis sur le confort et la qualité du lieu reste à recueillir.

À chaque livraison, reprendre la [fiche de secteur](atelier/feuille-de-route-001.md#fiche-de-reprise), ajouter la contrainte préservée pour la suite, ce qui reste volontairement ouvert et le prochain essai utile. Consigner les changements de cap dans le [journal](journal/README.md). Les étapes futures évolueront avec les résultats et les décisions du propriétaire.
