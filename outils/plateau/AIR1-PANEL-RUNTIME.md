# AIR1 — cache multi-adresses et protocole A/B natif

**Pilote opt-in, pas de fusion production.** Base du runtime E16 `e356734000c1c36b8d5dc974b52ed4dbe5a476f8`, panel géométrique E3/E4 `f38b8f27c7e7d4891e88d60307f6198d3f97856c`. Manifeste exact `outils/tests/recette_air_001/runtime-panel/air1-panel.json`, E3 30/28 lots/uniques, E4 32/32, E16 121/87. La banque native n'est pas chargée quand la recette sélectionnée est validée ; le reste du moteur (plans, lumières, shaders, collision, transitions) garde son chemin commun. Sans option, ni recette ni fournisseur AIR ne sont activés. Les baux/branches de création et les profils du joueur ne sont pas modifiés.

## Mesure cloud CPU et limites

Microprojet Godot 4.8 headless : 105/105 contrôles de sélection, tailles/poses, import GLB réel E3/E4, instances et liaison du matériau (shader natif exact avec ses trois includes explicitement inline car le tokenizer dummy ne prétraite pas les includes). Aucun avertissement ou erreur shader à l'essai final du microprojet; ne pas en conclure que les pixels ni matériaux GPU sont validés. Séquence E3,E3,E4,E4,E3,E16,E4,E4 = 5 constructions, 3 réemplois, 4 évictions, une banque résidente à tout instant après préparation. Rejeu froid 1,01–1,53 s dans ce lot; mémoire statique après réemploi environ 55,9–62,8 MB (hors grand jeu). Un appelant ne peut pas vider le cache en vidant sa copie de dictionnaire. Plan différent pour même ID, hash recette différent, compte de lots erroné, doublon de nom dans manifeste, corruption après un hit : refus ; le cache de A est conservé si B a une mauvaise empreinte détectée avant décodage. Une corruption de la banque courante évince celle-ci, même après hit. Le rehash post-décodage et la limite d'une banque restent. Le cache ne garantit pas l'immuabilité de fichiers hostiles (modification-restauration instantanée) : manifeste/recettes sont locaux et de confiance.

Le jeu complet est absent du cloud, donc pas de nouvelle preuve de vrai E clavier, montée/descente native, sauvegarde/reprise réelle E3/E4 ni shader GPU. Les bancs natifs ont passé l'analyse syntaxique Godot (le banc A/B hérite du test réel de parcours; son parse cloud utilise uniquement un stub d'héritage). Le microbanc précédent E16 reste distinct. La validation graphique et le passage réel E3/E4 restent obligatoires avant adoption.

## Préparer le microbanc hors jeu

Depuis un checkout isolé au commit de ce pilote, source des GLB E3/E4 et des plans exacts déjà présents (si le checkout expérimental ne contient pas les GLB, utiliser les fichiers exacts des `source-commit.txt` du panel). Ne pas importer sur les gros artefacts liés de l'autre staging.

```
python outils/plateau/preparer_air1_fixture.py . PATH_FIXTURE_NEUF outils/tests/recette_air_001/runtime-panel outils/tests/recette_air_001/check_provider_air1.gd
```

L'outil refuse les divergences SHA et ne modifie pas le checkout. Importer les deux GLB dans le nouveau microprojet Godot ; mettre `meshes/force_disable_compression=true` dans leurs `.glb.import` générés puis réimporter. Lancer `godot --headless --path PATH_FIXTURE_NEUF/project --script res://check_provider.gd -- --manifest=CHEMIN_ABSOLU/recipes/air1-panel.json`. Le test crée ses copies corrompues dans son dossier de recettes de travail, jamais dans la référence source. Utiliser un dossier neuf pour chaque reproduction. `check-final.log` contient les compteurs réels et aucun fichier joueur.

## Tests natifs PC à lancer ensuite (sans GPU)

Utiliser le staging natif distinct déjà créé du jeu, avec scripts du pilote et ses GLB/plans/indices exacts; jamais un profil personnel. `APPDATA`, `LOCALAPPDATA`, `TEMP`, `TMP` dédiés à ce banc. Ne pas mélanger le manifeste PCK avec le manifeste AIR; le manifeste AIR reçoit la priorité sur la clé déclarée. Les GLB sont autorisés présents pour l'A/B, mais le contrôle de fournisseur vérifie que la banque AIR est réellement sélectionnée.

```powershell
$man=(Resolve-Path outils/tests/recette_air_001/runtime-panel/air1-panel.json).Path
$cycle=(Resolve-Path outils/plateau/verifier_air1_panel_cycles.gd).Path
$route=(Resolve-Path outils/plateau/verifier_air1_panel_native.gd).Path
& $godot --headless --audio-driver Dummy --fixed-fps 30 --xr-mode off --path jeu --script $cycle -- --jouer --lieu=e00003,e00003,e00004,e00004,e00003,e00016,e00004,e00004 --visites=8 "--air1-manifeste=$man"
& $godot --headless --audio-driver Dummy --fixed-fps 30 --xr-mode off --path jeu --script $route -- --jouer --lieu=e00003,e00004 --cadre=tout --clavier "--air1-manifeste=$man"
```

Pour chaque clé E3 puis E4 : lancer `--lieu=e00003 --visites=1 --sauve-haut` sur profil de test neuf avec `$cycle`; puis dans un autre processus même profil `--reprendre --haut`, toujours avec manifeste AIR. Répéter E4. `--sauve-haut` utilise maintenant la hauteur réelle du dernier niveau, non le seuil 6 m historique. Un refus après changement contrôlé de SHA doit rester dans la rue avant fondu/déplacement. E16 ne contient pas de parcours intégré, son ancien banc témoin externe est conservé; ne pas l'utiliser avec `--sauve-haut` dans ce nouveau tableau.

## Protocole A/B graphique — préenregistré avant observation

Prérequis : GLB E3/E4 de référence SHA exactement égales au manifeste, imports natifs dans le staging, même exécutable/source Godot et même carte, même résolution, même renderer, mêmes profils (deux copies identiques d'un profil test propre), même lumière/soir et stabilisation. L'un démarre **sans** option AIR, l'autre avec `--air1-manifeste`; chacun vérifie explicitement le fournisseur, banc 30/32 lots et shader/texture natifs. Aucun GPU consommé lors de la préparation de ce protocole; le rendu suivant reste à lancer sur le PC plus tard.

```
& $godot --audio-driver Dummy --fixed-fps 30 --xr-mode off --resolution 1280x720 --path jeu --script $route -- --jouer --lieu=e00003,e00004 --cadre=tout --soir=0 --stabilisation=12 --air1-ab=1 --sortie=ABSOLU_GLB
& $godot --audio-driver Dummy --fixed-fps 30 --xr-mode off --resolution 1280x720 --path jeu --script $route -- --jouer --lieu=e00003,e00004 --cadre=tout --soir=0 --stabilisation=12 --air1-ab=1 --sortie=ABSOLU_AIR "--air1-manifeste=$man"
python outils/plateau/compare_air1_ab.py ABSOLU_GLB ABSOLU_AIR ABSOLU_DIFF_NEUF
```

Les deux modes utilisent exactement les poses de caméra natives du plan (`photos`, FOV/position/visée) et deux répétitions par vue. Pas d'alignement, crop, masque ni meilleur tirage. Dans `--air1-ab` uniquement, remplacer `TIME` par 17.25 dans une nouvelle ressource shader (les trois includes natifs identiques sont dépliés), recopier et vérifier les valeurs de tous uniforms non nuls. Cela limite l'instabilité du shader sans retirer de fonction visuelle. Métadonnées exactes : caméra, FOV/near/far, dimensions, SHA plan/shader figé/original, qualité, soir et positions/énergies/couleurs des lumières; différence >1e-5 sur les valeurs numériques => comparaison inconclusive. Si la météo, la lumière, les animations, HUD ou anti-aliasing produisent encore une différence intrinsèque aux répétitions, le banc affiche `TEMPORAL_INSTABILITY`, ne pas desserrer les seuils. Tester également une session non figée après le comparatif pour revue visuelle normale.

Seuils de présélection fixes : moyenne absolue RGB ≤0.5/255, p99 du maximum RGB par pixel ≤3/255, fraction de pixels avec écart >8/255 ≤0.5%. Comparer les répétitions intra-mode, puis GLB1/AIR1 et GLB2/AIR2, pas la meilleure paire. La sortie JSON précise le statut de chaque vue et produit cartes différences couleur pour inspection, pas une image altérée qui remplace la vue. `PIXEL_SCREEN_PASS_REVIEW_REQUIRED` oblige encore une revue de chaque paire aux mêmes poses (arêtes, pli des étoffes, éclairage, grain bois, vitrines, appuis) et un parcours réel validé. Un écart perceptible ou une anomalie structurelle bloque même si seuils passent. Les seuils ont été testés sur cinq cas synthétiques exact/métadonnées/instabilité/différence/paire manquante. Aucun résultat graphique annoncé avant exécution réelle sur PC.
