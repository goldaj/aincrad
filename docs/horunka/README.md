# Horunka · Visite du premier plateau

Le village du premier étage japonais et ses abords forment le premier terrain d’essai de l'atlas. L’implantation suit [le profil commun](../cartes/001-v2/fabrication/quartiers/horunka.json). Voir les [choix et sources des modèles](fabrication.md). La visite couvre les extérieurs, sans personnages, combats ni quêtes. Les façades et les toits ont du volume. Les pièces ne sont pas aménagées.

## Lancer depuis les sources

Le [projet Godot](../../jeu/project.godot) utilise Godot 4.8 stable, le rendu Mobile sur Vulkan et GodotPhysics3D. Sur Windows x64, depuis la racine, avec `godot` dans le chemin de recherche, les commandes suivantes importent les ressources puis démarrent la visite.

```powershell
godot --headless --path jeu --import --xr-mode off
godot --path jeu
```

Pour une visite OpenXR, choisir le casque dans **Réglages** puis **Réalité virtuelle** et **Lancer en VR**. Pour lancer directement le profil Rift CV1, utiliser `godot --path jeu --xr-mode on -- --vr --profil=cv1`. Le profil `quest` vise le Quest 1 relié à un PC compatible. Le rendu stéréo et les déplacements peuvent aussi être vérifiés sur le PC sans casque. Un essai réel du suivi, des contrôleurs et du confort est indispensable pour valider un modèle de casque.

## Se repérer

| Action | Commande |
|---|---|
| Marcher, regarder, courir, sauter | ZQSD ou WASD selon le clavier, souris, Maj et Espace |
| Ouvrir le plan et aller à l’un des neuf points | M |
| Revenir sur la place | R |
| Passer en caméra libre, revenir au point de marche | F |
| Monter, descendre, accélérer, changer de vitesse | Espace, Ctrl, Maj, molette |
| Reprendre la marche sous la caméra si le sol est libre | G |
| Alterner jour et soir | F6 |
| Masquer l'interface, afficher les mesures | F2, F3 |
| Enregistrer une vue et sa position | F9 |
| Options et libération de la souris | Échap |
| Plein écran | Alt + Entrée |

Sur manette standard, le stick gauche commande les déplacements et le droit le regard. Le clic gauche du stick accélère. A saute, Y change la caméra, les boutons d’épaule règlent la hauteur en vol. Le bouton de menu ouvre la pause.

Les données de jeu restent dans `%APPDATA%\Aincrad\Horunka`. Le fichier `preferences.cfg` conserve des profils séparés. Les onglets de diagnostic permettent d'ouvrir `journaux` ou `captures`. Les mesures JSONL et le journal natif du moteur sont distincts.
