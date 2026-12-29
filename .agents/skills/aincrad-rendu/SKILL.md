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

## Décor emblématique

- Lire la [fiche et les contrôles du lieu](../../../docs/plateau/revue.md#contrôle-de-reconnaissance-des-lieux-emblématiques). L’image de l’animé fait référence pour le design, même face à un texte japonais différent. Conserver les deux lectures. La géographie et l’appartenance au bon monde se décident séparément. Une image manquante permet une interprétation signalée.
- [Contrôler le fonds, puis cadrer](../../../outils/README.md#cadrer-un-lieu-emblématique). Lors d’une reprise exhaustive, parcourir toutes les images y compris les non attribuées, puis vérifier les ajouts ou remplacements. Garder les images privées dans leur seul dépôt. Placer les liens au point précis où la fiche décrit chaque vue.
- Pour chaque scène emblématique de chaque étage, partir du champ de vision réellement disponible. Relever les contours, les vides entre plans et les alignements dans l’image avant de fabriquer. Revenir au point de vue dans le monde, sans aide de repérage. Comparer **à gauche l’original, à droite le jeu**, sans déformation, recadrage artificiel ni retouche de la capture. Utiliser [rapprocher.py](../../../outils/plateau/rapprocher.py) pour la revue locale du propriétaire. Ne jamais embarquer de planche dans le décor.
- Contrôler séparément la composition, le rendu des matières, la profondeur, les contrastes, la lumière et le cheminement autour du plan. Enregistrer coordonnées, angle, champ, moment et manière de retrouver la scène pour le point d’intérêt. Tant que la scène reste difficile à reconnaître ou qu’elle déçoit dans le jeu, la direction la maintient en travaux.
- Enregistrer la position des yeux et la cible du regard avant de modifier le décor. Revenir au même réglage, puis marcher quelques pas de côté et regarder en sens inverse. Distinguer une ressemblance obtenue en vol de celle qui se retrouve sur le chemin. Soigner le premier plan, les ajours, la lumière et l’arrière-plan au-delà de l’axe principal.
- Réutiliser les [profils de construction](../../../outils/plateau/profils.py) et les [bandes végétales](../../../outils/plateau/bosquets.py) lorsque le lieu s’y prête. Conserver les proportions, les seuils et les palettes dans son générateur. Vérifier les jonctions au changement de détail et le repère sur la carte ou transmettre sa clé à la personne chargée de l’intégration.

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

Suivre les [essais du jeu](../../../docs/horunka/essais.md) sur un nouvel export. Distinguer les résultats de l’éditeur, du jeu Windows, de la stéréo simulée et du casque. Préserver la version du joueur. Employer `livrer.py --existant` sur l’export contrôlé. Garder les captures personnelles et journaux locaux hors du dépôt. Documenter les limites observées et publier seulement les ressources de projet dont la diffusion est prévue.
