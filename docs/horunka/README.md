# Horunka · Visite du premier plateau

**[Promenade du premier plateau · 0.3.5](../plateau/README.md)**. La visite du plateau commence sur la grande place de la Cité du Départ. Le village reste accessible par la carte et par la route. Cette page conserve les commandes et la portée de la version 0.2.0 utilisée pour les comparaisons.

**[Les dix bâtiments ouverts · 0.4.1](interieurs.md)**. Depuis **M → Maisons**, choisissez une façade et avancez à pied. Six bâtiments ont un étage accessible et quatre sont de plain-pied. **M → Horunka** conserve le plan des environs.

Le village du premier étage japonais et ses abords forment le premier terrain d’essai de l'atlas. L’implantation suit [le profil commun](../cartes/001-v2/fabrication/quartiers/horunka.json). Voir les [choix et sources des modèles](fabrication.md). Dans le témoin 0.2.0, la visite couvre les extérieurs, sans personnages, combats ni quêtes. Les façades et les toits ont du volume. Les pièces ne sont pas aménagées.

## Jouer à la version 0.2.0

**[Télécharger Horunka pour Windows x64](https://github.com/goldaj/aincrad/releases/download/v0.2.0-horunka/Horunka-v0.2.0-Windows-x64.zip)** · [Somme SHA-256](https://github.com/goldaj/aincrad/releases/download/v0.2.0-horunka/Horunka-v0.2.0-Windows-x64.zip.sha256) · [Essais et limites](essais.md) · [Références de rendu](rendu.md) · [Chargement des secteurs](secteurs.md) · [Comparer deux PC](comparaison.md#comparer-deux-pc-depuis-la-distribution)

1. Décompresser le dossier complet et laisser `Horunka.pck` à côté de `Horunka.exe`.
2. Ouvrir `Horunka.exe` et appuyer sur **Entrée**. Depuis la place, marcher vers la tonnelle violette ou prendre la rue à gauche du restaurant pour rejoindre les pommiers.
3. En cas de ralentissements, ouvrir **Échap → Réglages**. Commencer par baisser la portée de vue ou l’échelle de rendu. Le lanceur `Horunka-Leger.cmd` utilise le rendu Mobile et le profil Économie en fenêtre.
4. Appuyer sur **F9** au moment d’une anomalie à l’écran. Le PNG se trouve dans `%APPDATA%\Aincrad\Horunka\captures`. Son nom permet de retrouver la position et la direction dans le journal de la partie.

[Accueil du jeu](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/accueil.png)

Les cinq qualités proposent des réglages de départ. Le menu permet ensuite de régler séparément la distance de 120 à 1 800 m, l’échelle de 55 à 160 %, l’anticrénelage jusqu’au MSAA 8×, la végétation et les ombres. Une marche couvre 300 m de rayon autour du centre. Le vol permet de sortir et d’inspecter le décor distant. Seuls les alentours du village sont prévus pour la promenade.

| Qualité PC | Horizon de départ | Échelle à 1 920 × 1 080 | Anticrénelage |
|---|---:|---:|---|
| Économie | 290 m | 65 % | Sans |
| Léger | 480 m | 85 % | MSAA 2× |
| Équilibré · PC | 750 m | 100 % | MSAA 2× |
| Élevé | 1 140 m | 100 % | MSAA 4× |
| Ultra | 1 800 m | 120 % | MSAA 4× |

**En 0.2.0**, Ultra étend la visibilité à 1 800 m. Les objets passent encore à des modèles simplifiés à distance. Le [profil Max et le curseur de plein détail](../atelier/portees-de-rendu.md) sont prévus pour une version ultérieure.

En Économie, Léger et Équilibré, le jeu calcule une échelle en fonction de la taille de la fenêtre. Elle est plafonnée respectivement à 70, 90 et 100 %. Elle ne varie pas en fonction des images par seconde. Déplacer le curseur désactive ce calcul. Les profils Élevé et Ultra démarrent à leur échelle fixe, quelle que soit la machine. Les modifications graphiques prennent effet ensemble en validant les réglages. Après une fermeture anormale sous forte charge, la visite peut reprendre en Équilibré. [Détails et limites](essais.md).

**Pour comparer deux cartes graphiques**, lancer `Horunka-Mesure-Equilibre.cmd` sur chaque ordinateur, puis `Horunka-Mesure-Ultra.cmd` sur celui destiné à l’Ultra. Le test mesure la marche sur la place, à la treille, en sous-bois et près des racines. Il ouvre un rapport local et conserve les préférences de la visite. [Lire le résultat](comparaison.md#comparer-deux-pc-depuis-la-distribution).

## Casques reliés au PC

Vérifier que le logiciel OpenXR du PC reconnaît le casque. Le paquet inclut deux raccourcis de commande avec des profils distincts. La partie repart sur écran si le casque reste indisponible. Le Quest 1 nécessite une liaison PC VR qui fonctionne avec la version installée de son logiciel. Le ZIP contient uniquement un jeu Windows.

| Profil | Lanceur | Horizon | Échelle | Cible initiale |
|---|---|---:|---:|---:|
| Rift CV1 | `Horunka-Rift-CV1.cmd` | 450 m | 90 % | 90 Hz |
| Quest 1 en PC VR | `Horunka-Quest-1.cmd` | 420 m | 85 % | 72 Hz |

Sur les commandes Touch, viser à la gâchette et la relâcher pour se téléporter. Le stick droit tourne par crans. **X** ouvre les réglages, **Y** recentre, **A** rappelle les commandes et **B** active ou coupe le déplacement continu au stick gauche. Dans le menu, utiliser le stick droit et **A**. L’échelle du monde reste à un mètre par unité. Les cibles sont des budgets de calcul. Voir les [preuves disponibles et limites des essais](essais.md).

## Lancer depuis les sources

Le [projet Godot](../../jeu/project.godot) utilise Godot 4.8 stable, le rendu Forward+ sur PC et Mobile en PC VR, tous deux sur Vulkan, et GodotPhysics3D. Sur Windows x64, depuis la racine, avec `godot` dans le chemin de recherche, les commandes suivantes importent les ressources puis démarrent la visite.

```powershell
godot --headless --path jeu --import --xr-mode off
godot --path jeu
```

Pour une visite OpenXR, choisir le casque dans **Réglages** puis **Réalité virtuelle** et **Lancer en VR**. Pour lancer directement le profil Rift CV1, utiliser `godot --path jeu --rendering-method mobile --xr-mode on -- --vr --profil=cv1`. Le profil `quest` vise le Quest 1 relié à un PC compatible. Le rendu stéréo et les déplacements peuvent aussi être vérifiés sur le PC sans casque. Un essai réel du suivi, des contrôleurs et du confort est indispensable pour valider un modèle de casque.

## Se repérer

| Action | Commande |
|---|---|
| Marcher, regarder, courir, sauter | ZQSD ou WASD selon le clavier, souris, Maj et Espace |
| Ouvrir le plan et aller à l’un des neuf points | M |
| Revenir sur la place | R |
| Passer en caméra libre, revenir au point de marche | F |
| Monter, descendre, accélérer, changer de vitesse | Espace, Ctrl, Maj, molette |
| Reprendre la marche sous la caméra si le sol est libre | G |
| Comparer les deux éclairages fixes existants | F6 |
| Masquer l'interface, afficher les mesures | F2, F3 |
| Enregistrer une vue et sa position | F9 |
| Options et libération de la souris | Échap |
| Plein écran | Alt + Entrée |

Sur manette standard, le stick gauche commande les déplacements et le droit le regard. Le clic gauche du stick accélère. A saute, Y change la caméra, les boutons d’épaule règlent la hauteur en vol. Le bouton de menu ouvre la pause.

Les données de jeu restent dans `%APPDATA%\Aincrad\Horunka`. Le fichier `preferences-0.2.cfg` conserve des profils séparés. Les onglets de diagnostic permettent d'ouvrir `journaux` ou `captures`. Les mesures JSONL et le journal natif du moteur sont distincts.
