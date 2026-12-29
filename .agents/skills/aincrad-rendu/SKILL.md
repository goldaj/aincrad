---
name: aincrad-rendu
description: "Améliorer et tester les décors jouables d’Aincrad dans Blender et Godot, comparer les profils de qualité et livrer la promenade Windows et OpenXR. Pour une implantation ou une simple maquette de l’atlas, utiliser les compétences de cartographie et de volumes."
---

# Rendu jouable d’Aincrad

Lire les [consignes](../../../AGENTS.md) et le [journal](../../../docs/journal/README.md). Travailler depuis la racine. Le [guide de jeu](../../../docs/horunka/README.md) indique la version jouable. Identifier le commit, le profil et les fichiers que le joueur a réellement testés.

## Réutiliser

- Pour étendre le premier plateau, commencer par le [point de reprise](../../../docs/atelier/feuille-de-route-001.md#reprise-par-le-prochain-agent). Comparer la qualité aux [vues témoins d’Horunka](../../../docs/atelier/feuille-de-route-001.md#horunka-comme-référence-de-qualité). Définir les silhouettes et les vues propres au lieu, conserver les retouches manuelles à la régénération et [rechercher les motifs répétés](../../../docs/atelier/feuille-de-route-001.md#industrialiser-en-gardant-des-lieux-reconnaissables) à pied et en hauteur. Compléter la fiche de reprise avec chaque livraison.
- Vérifier [la répartition et la révision](../../../PROJECT_TOOLKIT.md#scènes-3d). Consulter `skills/scene-3d-qa/SKILL.md` dans la copie d’Agent Toolkit pour les GLB, placements et mesures. Lier cette version avant de lancer Blender, la validation des ressources, le banc ou l’emballage.
- Pour chaque [nouvelle zone](../../../docs/atelier/README.md#dune-zone-à-la-suivante), commencer par ses repères, ses seuils, quelques vues et le raccord avec la zone voisine. Garder les modèles et les décisions propres au lieu séparés des composants du plateau. Factoriser ce qui est partagé par deux utilisations réelles. Un besoin commun à d’autres projets va dans Agent Toolkit avec exemple indépendant et preuve de parité.

## Fabriquer

- Partir du [profil d’implantation](../../../docs/cartes/001-v2/fabrication/quartiers/horunka.json). Dans Godot, une unité vaut un mètre, X pointe vers l’est, Y vers le haut et Z vers le sud. Les cotes des portes, les positions de référence et les hauteurs de plantation doivent s’accorder avec la diagonale du terrain physique.
- Pour chaque nouveau type de création, étudier un tutoriel, indiquer ce qui est repris et qualifier les extrapolations dans les [notes de rendu](../../../docs/horunka/rendu.md). Juger l’ambiance par rapport aux références visuelles de l’animé et vérifier les volumes à hauteur d’œil.
- Reprendre les [étapes de fabrication](../../../docs/horunka/fabrication.md) strictement utiles. Après un changement des données du sol, relancer la construction Blender qui pose les ouvrages sur ce sol. Pour un réglage de matériau, reprendre directement la scène Godot importée. Conserver les sources, les licences et les empreintes des éléments extérieurs. Lancer `python -B outils/horunka/ressources.py` avant de livrer.

## Comparer puis livrer

Utiliser le [banc de comparaison](../../../docs/horunka/comparaison.md) et ses [cadrages](../../../outils/horunka/vues.json). Comparer les mêmes vues dans le même rendu aux deux réglages visés. Inspecter une vue générale, les silhouettes de profil et les raccords vus de près. Rechercher particulièrement les flottements au sol, les textures étirées, les répétitions, les intersections et les sauts de niveau de détail. Vérifier ce que la qualité haute ajoute réellement à l’image. Mesurer séparément la fluidité au réglage de départ sur le matériel disponible.

Pour les plantations, partir des repères `lupins`, `glycine_basse`, `fourre`, `canopee`, `souche`, `limbe`, `lichen` et `ramure_ilot`, au besoin avec un champ de 55°. Vérifier de profil, sous les branches puis en vol que la géométrie des feuilles et pétales reste visible. Comparer les profils 2 et 4 aux mêmes coordonnées sur les machines adaptées. Le poste courant sert aux profils inférieurs jusqu’à Équilibré. Réserver les essais réels en Ultra au PC de référence choisi par le propriétaire. Vérifier les nouvelles captures locales du joueur en fin d’intervention. Conserver les poses de test sans publier les images personnelles.

Juger en premier la promenade à pied à 1,67 m. Optimiser sans diminuer la qualité visible. La machine locale ne fixe ni le contenu ni les limites de l’Ultra. Vérifier les contacts, les feuillages de profil et les changements de finesse au pas et en tournant la tête. Utiliser `--controle --marche` et confronter la distance, les chocs, les écarts de déplacement de l’œil, les temps par image et le nombre de secteurs manquants. Inspecter le même tronc de deux côtés, le pied au sol puis face au jour. Vérifier la [capture en marche](../../../docs/horunka/comparaison.md#capturer-pendant-la-promenade). Une arrivée progressive des détails en vol accéléré est acceptable.

Pour [comparer deux PC](../../../docs/horunka/comparaison.md#comparer-deux-pc-depuis-la-distribution), utiliser la même distribution et `--controle --mesure=2` sur les deux postes. Mesurer l’Ultra séparément sur le poste adapté. Garder les rapports de sessions locaux.

Pour les futures extensions, suivre les [deux portées et le profil Max](../../../docs/atelier/portees-de-rendu.md). Contrôler séparément la distance de visibilité et le maintien du plein détail par famille, y compris les effacements des matériaux. Garder Ultra comme témoin. Vérifier les choix manuels après rechargement et comparer Max sur une machine adaptée lorsqu’il sera disponible.

Pour les changements de zone, de plantation, de caméra ou de distance, contrôler les [secteurs](../../../docs/horunka/secteurs.md) avec `--controle --secteurs`. Vérifier la libération au retour, le plan loin du village, les manques sous la caméra et le coût de la traversée. Distinguer les octets des matrices, les mesures du moteur et la mémoire physique. Se limiter à l’exploration solo de l’environnement.

Pour le deuxième plateau, lire la [phase active](../../../docs/atelier/feuille-de-route-002.md#point-de-reprise). Mesurer les raccords à la V1 avec `python -B outils/plateau/couverture_002.py --racine . --detail`. La couverture du contour, celle des chemins et la qualité des lieux se contrôlent séparément.

Pour les [abords du 002](../../../docs/plateau/passages.md#les-premières-pistes-autour-durbus), repartir du contour et des pistes fournis par `urbus_plan.py`. Préserver le repère local et les extrémités des routes V1. Après une modification de relief ou de placement, régénérer les volumes puis `python -B outils/plateau/urbus_carte.py` et son contrôle `--verifier`. Après import, essayer `--abords` (marches, ponts, plans, limites, haltes, aller-retour), `--abords --album` et `--ascension`. Le sous-ensemble `--abords --album --details` isole les vues de la pente et de la crête. Les sondes statiques et les poses complètent le trajet de la capsule.

Dans la ville, utiliser `--urbus --toits` pour contrôler les deux rampants de chaque maison, l’ouverture du portail, le refus au ras de la lucarne et une pose sur le versant libre. Ce parcours vérifie aussi la position et le délai des deux cloches au soir, même à l’arrêt. Garder la sortie audio factice en arrière-plan et distinguer le déclenchement vérifié d’une écoute réelle. `--urbus` comprend aussi la marche d’aller et retour. Si les modules ou leurs échelles changent, confronter le nouveau profil au test indépendant du jeu. Revoir la position de la colonne dans la V1 avant de déplacer le parvis nord. Conserver les deux vues opposées de `--urbus --album`.

Pour les plantations du 002, vérifier que les deux silhouettes d'un arbre gardent le même pied. Contrôler le relief sur lequel elles sont posées et la continuité des axes. Utiliser `--abords --album --prairie` puis le même essai avec `--leger`. Comparer les lisières dégagées, les sous-bois et le tracé depuis le ciel. Le fond de plan reprend `front` et `eperons` des volumes exportés.

Pour le seuil, utiliser `--abords --album --arrivee`. Regarder d’abord `sans_tourner` à la sortie du colimaçon, puis le quart de tour vers les marches et le demi-tour vers le taureau. Garder la hauteur des yeux et comparer les vues aux références du lieu en précisant leur portée. Une ambiance du même étage ne fixe pas une caméra. Pour une paroi accessible par le vol, vérifier la pose par G, le vide devant la crête et la cote de la corniche en plus du contrôle à pied. Vérifier la jonction des rampes en remontant.

Pour les [essais Windows en arrière-plan](../../../outils/README.md#essais-windows-en-arrière-plan), employer `controle_isole.py` avec un dossier neuf hors projet. Un seul rendu à la fois, son factice et aucun basculement du bureau. Distinguer la fin du bilan de la fermeture effective du processus. Conserver les résultats, captures et profils de contrôle hors du dépôt. Intégrer les seules vues publiques choisies dans les fiches concernées.

Suivre les [essais du jeu](../../../docs/horunka/essais.md) sur un nouvel export. Distinguer les résultats de l’éditeur, du jeu Windows, de la stéréo simulée et du casque. Préserver la version du joueur. Employer `livrer.py --existant` sur l’export contrôlé. Garder les captures personnelles et journaux locaux hors du dépôt. Documenter les limites observées et publier seulement les ressources de projet dont la diffusion est prévue.
