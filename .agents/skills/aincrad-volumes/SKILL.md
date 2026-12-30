---
name: aincrad-volumes
description: "Préparer les volumes d’Aincrad depuis l’atlas métrique, assembler une vue éclatée, contrôler un escalier ou un palier, exporter un plan vectoriel, extraire une zone de terrain et construire une maquette 3D de travail pour la préparation PC et VR."
---

# Volumes d’Aincrad

Lire [les consignes du projet](../../../AGENTS.md) et [le journal](../../../docs/journal/README.md). Travailler depuis la racine du dépôt, sur les entrées de l’édition demandée. Utiliser [l’atelier](../../../outils/README.md) et le [dictionnaire des données](../../../docs/cartes/001-v2/donnees/README.md). Identifier la version, les sources et les créations de projet avant de dessiner.

Sur un lieu emblématique, distinguer la cote connue du volume estimé sur une vue. L’animé prime pour la forme visible. Le [calcul de cadrage](../../../outils/README.md#cadrer-un-lieu-emblématique) ne donne une position qu’après choix d’une profondeur ou d’un plan. Vérifier la silhouette depuis une deuxième direction et l’appui du promeneur, en conservant la provenance des deux hypothèses.

## Assembler une série

1. Lire `atelier.json` et `donnees/interieurs.json` dans la carte choisie. Prendre le même axe de projection pour chaque coupe. Vérifier l’ordre des niveaux, les liaisons, les altitudes et les débouchés de la première et de la dernière salle.
2. Modifier les plans dans leur générateur. Pour le premier plateau, utiliser `fabrication/interieurs.cjs`, puis synchroniser les données de l’édition. Si l’escalier est décalé, corriger les coordonnées du plan qui porte l’erreur. Éviter les décalages de présentation qui masqueraient une rupture.
3. Produire un HTML autonome dans le dossier de travail. Examiner les deux états, la vue du dessus orientée au nord, les appuis et les fichiers SVG. La distance entre les disques éclatés est purement graphique. Dans la tour, la hauteur du niveau inclut la dalle.

```powershell
$travail = 'D:\Codex\tmp\aincrad-atelier'
python -B outils/aincrad.py eclate --serie tour --sortie "$travail\tour.html"
python -B outils/aincrad.py extraire --lieu horunka --cote 250 --sortie "$travail\horunka.json"
python -B outils/aincrad.py maquette --zone "$travail\horunka.json" --profil horunka --sortie "$travail\horunka.glb" --vue "$travail\horunka.html"
```

## Préparer une zone

Relever le lieu, l’édition et le commit. Dans le plan, x va vers l’est, y vers le sud et z vers le haut, en mètres. Recentrer toute maquette sur le cadre en conservant la transformation inverse. Avec l’axe vertical Y, utiliser les composantes locales (est, haut, sud). Vérifier sur deux repères asymétriques la rotation, l’échelle et le sens des faces.

Distinguer le sol, une couronne, un tablier, un toit et une enveloppe de bâtiment. Ne déduire ni hauteur de mur, ni élévation de pont, ni rayon de collision d’une simple empreinte. Décrire toute convention de volume ajoutée. Utiliser les faits retenus par la carte et le vocabulaire de l’animé de 2012. Garder les options écartées dans les archives.

Pour un autre cadre, omettre `--profil` pour produire le sol et les emprises projetées. Pour y dresser des bâtiments, employer un [profil partagé](../../../docs/cartes/001-v2/fabrication/quartiers/horunka.json) repris par le dessin et la maquette. Comparer les centres, angles et dimensions des empreintes. Garder les tracés locaux dans le profil et les prolongements dans les tracés du plateau. Après retouche des accès, contrôler aussi les débords des perrons, auvents et troncs.

Dans le dossier de fabrication, `npm run atelier` renouvelle les deux études de cette édition. Refaire la copie autonome après les études, puis exercer les allers-retours entre fiche, plan et volume. Le [contrôle de tous les secteurs](../../../outils/audit/maquettes.py) se lance depuis la racine avec `python -B outils/audit/maquettes.py`.

## Vérifier et transmettre

Exécuter les tests ciblés de géométrie et les [essais hors ligne](../../../outils/README.md). Rejouer au moins une construction à partir de ses sources. Accompagner un livrable d’un point d’entrée, de ses unités et limites et de la commande de régénération. Déclarer explicitement si les collisions, les performances ou le confort VR n’ont pas été testés. Pour un arbitrage métrique, suivre [la méthode retenue](../../../PROJECT_TOOLKIT.md).

Pour comparer l’implantation d’un quartier au relief général, utiliser [le terrain de l’édition](../../../outils/README.md#réutiliser-le-terrain-du-plateau). Revenir à 1:1 pour juger les proportions. Le tirage des toits sur le sol n’est pas un obstacle de collision.

## Horunka jouable

Commencer par le [guide](../../../docs/horunka/README.md), les [essais sur écran et en stéréo](../../../docs/horunka/essais.md) et les [choix de rendu](../../../docs/horunka/rendu.md). Relever les vues avec F9 et retrouver l’événement `capture` de même nom dans le journal local. Comparer à position et qualité constantes. Conserver intact l’export testé par le joueur. Reconstruire dans un autre dossier selon la [fabrication](../../../docs/horunka/fabrication.md). Utiliser `outils/horunka/livrer.py --existant` pour emballer exactement la version testée. Ne publier ni capture personnelle ni journal brut. Ne pas confondre stéréo simulée et validation au casque.

Pour la création des décors du jeu, les contrôles du rendu et les livraisons PC et VR, continuer avec [aincrad-rendu](../aincrad-rendu/SKILL.md).
