# AIR1 — banc d'intégration natif (expérimental)

Ne pas fusionner dans main : pilote CPU et navigation, pas de qualification graphique. Base paquets `19dffecc18f5fca1beebe00eef27ff2a91770afe`; encodeur/preuve complète `4dd8cc7b125af6d48eaad44e10a08b1ed8e8271f`; E16 natif candidat `2a1bfda8dbbfb60641798969a595984d7e702dbc`. Aucun changement du jeu par défaut sans `--air1-manifeste`. E16 est ajouté à ce banc seulement, sans GLB ni PCK de E16. Le manifeste désigne une recette, le SHA-256 du plan et celui de la GLB source. Le producteur du manifeste garantit l'identité de cette GLB de référence (elle n'est pas distribuée). AIR1 vérifie le plan et la recette avant le fondu, après décodage et à chaque réemploi, et vérifie l'égalité du plan embarqué. Une banque réutilisable en mémoire (une seule), l'assembleur et ses appuis/shaders natifs, pas de Blender chez le joueur. Pas de JPEG/PNG tiers, pas de ressource GPU ajoutée.

## Banc natif Windows (Godot 4.8, headless CPU)

Utiliser une copie de jeu testée/importée, jamais l'éditeur sur des fichiers liés. Isoler APPDATA/LOCALAPPDATA/TEMP/TMP, conserver APPDATA entre `--sauve` et `--reprendre`; utiliser le manifeste absolu. Dans un checkout de ce pilote et depuis sa racine :

```powershell
$man=(Resolve-Path outils/tests/recette_air_001/air1-runtime.json).Path
$godot='Godot_v4.8-stable_win64_console.exe'
& $godot --headless --audio-driver Dummy --fixed-fps 30 --xr-mode off --path jeu --script (Resolve-Path outils/plateau/verifier_air_cycles_001.gd).Path -- --jouer --lieu=e00016 --visites=2 --sauve "--air1-manifeste=$man"
& $godot --headless --audio-driver Dummy --fixed-fps 30 --xr-mode off --path jeu --script (Resolve-Path outils/plateau/verifier_air_cycles_001.gd).Path -- --jouer --lieu=e00016 --reprendre "--air1-manifeste=$man"
& $godot --headless --audio-driver Dummy --fixed-fps 30 --xr-mode off --path jeu --script (Resolve-Path outils/plateau/verifier_air1_parcours_001.gd).Path -- --jouer --lieu=e00016 --cadre=tout --profils=2 --clavier "--air1-manifeste=$man"
```

Toujours utiliser des chemins absolus pour `--script` si Godot résout différemment les chemins relatifs à `--path`. Pour refus, copier le manifeste dans le même répertoire, remplacer l'empreinte `sha256` par 64 zéros, puis lancer le premier script avec `--visites=1 --refus-air=Empreinte`. Pour sauvegarde incompatible, faire une copie du profil de test (jamais celui du joueur), changer `air_sha256` et lancer `--reprendre --refus-reprise`.

Résultats : cycles avec sauvegarde 40/40, après ajout du rehash post-décodage 40/40 à nouveau ; reprise dans un autre processus 11/11 ; parcours complet 102/102 et 72,32 m réellement marchées sur les trois niveaux, itinéraire déclaré dans le banc, pas dans le plan. Refus avant fondu avec empreinte volontairement erronée 7/7. Aucun GLB/PCK E16, banque 121 lots / 87 ressources, 257 856 triangles et 61 séries. Deux entrées après rehash : froide 2 492 ms (décodage/construction 2 400 ms), chaude 34,6 ms; sorties 31,7/25,2 ms, mémoire statique approximative +22,8 MB par rapport à la rue avant premier passage sur jeu ~1 GB. Mesure ponctuelle, pas une distribution, pas RSS ni profil GPU. Le cache reste volontairement résident après la sortie ; une seule banque garde les maillages. Le banc de parcours visite quatre volées dans les deux sens et contrôle plan/portes/sol. Aucun accès aux vrais profils joueur; aucune revendication de maison validée graphiquement.

Limites : sélection activée par manifeste local de confiance, pas signature, pas installateur, pas téléchargement ni montage ni gestion long terme; le format AIR1 actuel n'est pas un remplacement de la banque secondaire de mobilier séparée (`mobilier` refusé). Parité CPU établie sur E16 uniquement dans la branche précédente, à étendre E3/E4/2-niveaux et shader visuel GPU ensuite. Le défaut historique PCK est préservé; campagne de non-régression avant adoption.
