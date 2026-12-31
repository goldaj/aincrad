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


## Résultat PC natif acquis ensuite, sans GPU

[Preuve structurée et empreintes des journaux](../tests/recette_air_001/runtime-panel/native-pc-proof.json). Staging isolé existant, Godot 4.8 headless, processus un par cas priorité BelowNormal, minimum RAM Windows libre 5,45 GiB. Tous les stderr vides. Les plans E3/E4 extraits d'un précédent checkout Windows avaient les CRLF, JSON sémantiquement exactement égal mais SHA octets différente. Retour aux octets LF gelés dans le staging uniquement; `.gitattributes` du prototype fixe `jeu/monde/interieurs_001_additions/*.json text eol=lf` et `*.air binary`. Ne pas adapter aveuglément le manifeste à des octets divergents; conserver la source approuvée.

| Cas | Contrôles |
|---|---:|
| huit cycles E3,E3,E4,E4,E3,E16,E4,E4 | 165/165 |
| parcours E3/E4 réel natif | 273/273 |
| E3 sauvegarde étage haut puis nouveau processus | 25/25 + 9/9 |
| E4 sauvegarde étage haut puis nouveau processus | 34/34 + 9/9 |
| total | **515/515, 0 écart** |

Le vrai moteur a marché 122,95 m dans E3 et 182,50 m dans E4, soit 305,45 m. Une banque résidente, 5 constructions/4 évictions/11 réemplois (double précontrôle réel, avant fondu et à l'entrée); terrain rue restauré, cartes, mini-carte, collisions, shader natif liaison au matériau et environnement caméra, sans GPU. Sauvegardes hautes natives y=4,019 m (E3), y=4,403 m (E4), SHA recette et plan exactes, position/orientation/altitude restaurées dans deux processus distincts. Aucune maison validée graphiquement sur cette base.

## Plan GPU A/B étendu — 3 maisons et deux ambiances

Le banc est préparé, **non exécuté GPU**. Ne pas lancer avant créneau validé de l'intégrateur ; aucune modification d'un modèle joueur ni nouveau gros checkout. Utiliser une copie de jeu isolée et importée avec les 3 GLB originales exactement vérifiées par le manifeste : E3 11 434 116 octets (`86b7f9c`), E4 10 078 724 octets (`720fcac`), E16 25 074 188 octets (`2a1bfda8`). E16 candidat est toujours distinct, cette procédure ne l'ajoute pas à main. Si la copie AIR actuelle n'a pas ces GLB, les matérialiser dans un staging graphique séparé, jamais dans les liens du vrai jeu, et importer avec les réglages natifs. Le hash de chaque fichier `.glb.import` est consigné et doit être identique entre GLB/AIR. Première modalité : import de production réellement utilisé. Si différence, refaire uniquement un témoin avec `meshes/force_disable_compression=true` en cache isolé pour distinguer compression d'import et génération; le second cas ne valide pas la première modalité. Pas de modification des vérifications géométriques natives.

1. Figer les deux profils de test à partir du même profil vierge; même exécutable Godot/renderer, résolution 1280×720, fixed-fps 30, XR off, même réglage qualité 2/soir, même option lanterne. Vérifier la vraie source GLB et son import, le fournisseur effectivement utilisé, et la présence des textures. Les lignes `ShaderMaterial`, environnement et maillages sont déjà vérifiées headless; compléter avec GPU.
2. Fumée rapide jour, trois vues distinctes par maison : E3 `essayage,atelier_haut,chambre`; E4 `cuves,metier,sechoir`; E16 `piece_0_0,piece_1_0,piece_2_0`. Deux répétitions par vue et deux fournisseurs, 36 captures. Exécuter avec `--cadre=essayage,atelier_haut,chambre,cuves,metier,sechoir,piece_0_0,piece_1_0,piece_2_0 --court` afin de conserver E/portes et capture native sans redoubler le parcours déjà validé headless. Vérifier les 9 vues et comparer avant le lot complet.
3. Toutes les vues jour (`--cadre=tout --court`) : 8 E3, 12 E4, 12 E16, 128 captures pour deux répétitions/deux fournisseurs. Puis 9 vues fumée au crépuscule `--soir=0.75`, 36 captures de plus. Option `--court` conserve mêmes scènes, cartes et transitions; le parcours complet est déjà attesté. En cas de fail visible, ne pas poursuivre le lot en aveugle. E16 `Itineraires` externe de la preuve native reste disponible pour retest complet.

```powershell
$man=(Resolve-Path outils/tests/recette_air_001/runtime-panel/air1-panel.json).Path
$route=(Resolve-Path outils/plateau/verifier_air1_panel_native.gd).Path
$common=@('--jouer','--lieu=e00003,e00004,e00016','--court','--air1-ab=1','--stabilisation=12')
$cadre='--cadre=essayage,atelier_haut,chambre,cuves,metier,sechoir,piece_0_0,piece_1_0,piece_2_0' # puis --cadre=tout pour le complet
& $godot --audio-driver Dummy --fixed-fps 30 --xr-mode off --resolution 1280x720 --path jeu --script $route -- @common $cadre --soir=0 --sortie=ABSOLU_GLB_JOUR
& $godot --audio-driver Dummy --fixed-fps 30 --xr-mode off --resolution 1280x720 --path jeu --script $route -- @common $cadre --soir=0 --sortie=ABSOLU_AIR_JOUR "--air1-manifeste=$man"
python outils/plateau/compare_air1_ab.py ABSOLU_GLB_JOUR ABSOLU_AIR_JOUR ABSOLU_DIFF_JOUR
```

Changer les trois chemins de résultats à chaque lot (fumée, complet, crépuscule) et vérifier le code de retour de chacun avant comparaison. Pour crépuscule reprendre le cadre fumée et `--soir=0.75` des deux côtés. Les deux modes vérifient en métadonnées la SHA du vrai GLB, celle de `.glb.import`, les plans, les shaders originaux et figés, chaque uniform scalaire, les octets réels de chaque image/couche texture (`bruit`, `pigments`, `normales`, `reponse`, `epaisseur`), caméra/pose/FOV, lumières y compris ombre/atténuation et environnement. Ces identités doivent toutes correspondre; différence de métadonnée ou instabilité intra-mode rend l'essai inconclusif, pas un pass. Les images/couleurs restent non alignées, sans crop ni masque. Pour les textures, le hachage de leurs couches exige readback GPU au démarrage de chaque maison (une fois par matériau), ce qui peut augmenter le temps. La revue visuelle doit vérifier toile, grain des bois, métal, réflections, transparence, continuité des ombres, escaliers, hauteur et coins aux mêmes poses. Une session non figée est obligatoire pour l'aspect vivant normal après le comparatif.

Durée de travail **estimée seulement** : 3–6 min pour fumée (36 captures), 6–12 min pour complet (128 captures), 3–6 min pour crépuscule (36 captures), plus inspection des images. Le lot complet rend au minimum 1664 frames de stabilisation/postdraw (128×13) ; à 20–30 FPS réels c'est 55–83 s de rendu minimum, auxquels s'ajoutent initialisation des six scènes, textures readback, transitions, capture PNG, imports/staging et éventuels ralentissements SSD. Budget total indicatif 12–24 min hors import éventuel et revue, ajuster après le premier lot mesuré. Aucun test GPU lancé depuis cette branche. L'analyse syntaxique du banc enrichi et les cinq tests synthétiques du comparateur restent verts, mais ne constituent pas une preuve de hachage texture ni de rendu au GPU.
