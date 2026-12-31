# Extension PCK — 10 ressources réelles et 100 synthétiques distinctes

31 décembre 2026. **Branche pilote, non production.** Complément au banc de 100 **visites** de quatre maisons : ici, ce sont réellement 10 puis 100 **paquets différents**, montés, lus et instanciés hors arbre puis libérés dans un hôte léger. Aucun joueur, trajet, collision en situation, scène rendue ou GPU. Un « monté » signifie que le PCK distinct a été vérifié et admis par le module `Paquets`, puis chaque PackedScene est chargée ; un « libéré » signifie que l'instance hors arbre et les références temporaires ont été libérées, pas que le PCK est démonté ni que tout cache est supprimé.

## Panel réel : 10 maisons/candidats

E2, E3, E4, E15 v2 : quatre packs déjà produits lors des essais natifs antérieurs; leur QA distincte ne compte pas ici. Six nouvelles banques latest fournies par les agents, dont E24 pré-audit de pose encore en attente. E18/E21/E23/E24/E25/E26 sont testées ici **uniquement en lecture, pas déclarées jouables ni validées graphiquement**. Révisions, SHA-256 exacts des plans, GLB sources et PCK disponibles dans `PANEL10_PAQUETS_001.json`. Les six nouveaux GLB ont été copiés avec vérification source/destination, importés dans un microprojet unique hors dépôt, puis empaquetés; quatre PCK existants réutilisés sans réimporter. Une faute de frappe dans le SHA attendu d'E18 (`...56bd` au lieu de `...56cd`) a d'abord fait avorter la préparation ; la copie partielle a été relue et comparée à sa source autorisée avant reprise. Aucune source/candidat modifié pour contourner ce refus.

| Clé | PCK (octets) | Maillages chargés | Chargement + instance |
|---|---:|---:|---:|
| E00002 | 5 922 840 | 16 | 47,732 ms |
| E00003 | 3 143 128 | 30 | 24,159 ms |
| E00004 | 2 866 040 | 32 | 22,195 ms |
| E00015 v2 | 6 235 800 | 25 | 44,144 ms |
| E00018 (candidat) | 3 254 680 | 59 | 28,580 ms |
| E00021 (candidat) | 4 952 312 | 32 | 37,308 ms |
| E00023 (candidat) | 1 392 824 | 27 | 14,419 ms |
| E00024 (candidat) | 7 174 072 | 33 | 52,621 ms |
| E00025 (candidat) | 2 083 352 | 35 | 18,400 ms |
| E00026 (candidat) | 2 821 464 | 48 | 28,365 ms |

Total 39 846 512 o PCK. **83/83 contrôles**, 10 montages distincts, 10 instances libérées, 0 visite. Code0, stderr vide, durée processus 2,875 s. PID natif 25640, 19 échantillons RSS, 40/40 événements associés (échantillonnage .15 s, plusieurs événements peuvent partager un même échantillon). Montage médian 57,438 ms, min/max 37,145/91,696 ; lecture+instance médiane 28,472 ms min/max 14,419/52,621. Static Godot avant premier montage 46 791 362 o, après dixième libération 47 142 054 o (+350 692 o). RSS 102 944 768 → 107 675 648 o (pic 121 790 464 o; pic privé 79 568 896 o). Les dix PackedScene restent adressables après libération des instances. Le coût de 39,85 Mo concerne exactement les dix candidats ci-dessus; il ne prédit pas la taille du jeu complet ni d'un autre panel.

Après le premier panel, l'agent a livré E24 correction poses `cb2bc7c6` (GLB SHA-256 `ba037bdf8f60166c6f16e64717865664cf2122e4b786944c07dee00607e357cc`, plan `fabb25ba117b676e0d79ff2cf552bb7997208445b8182b6b16f9a003b76a2038`). Le constructeur groupé a réutilisé les neuf autres packs **sans réimport**, importé seulement E24 v2, et un deuxième panel complet a été mesuré : **83/83**, 10 montages/10 instances hors arbre libérées, 0 visite, code0/stderr vide. Pack E24 v2 7 151 576 o, SHA-256 `e52ef5db82ef60772dac1b1313cc7b0e0ee664c9b79877a65adb4e73916bf36e`; panel total 39 824 016 o. Processus 3,344 s, PID 23844, 22 échantillons, 40/40 événements associés. Montage médian 60,834 ms (45,677–100,069), lecture/instance médiane 49,125 ms (22,809–135,006), static avant premier 46 791 314 → après dixième 47 142 006 o ; RSS 102 739 968 →106 668 032 o, pic 121 995 264 o. Le premier panel et ses mesures restent des preuves concernant E24 v1, pas v2. Le manifeste v2 complet est conservé dans `PANEL10_V2_PAQUETS_001.json`.

## Stress synthétique borné

100 GLB de triangles, clefs de fixture e90001…e90100, longueurs différentes 1,01 à 2,00 m, noms distincts. **Ce ne sont pas des intérieurs**, ni des actifs jouables. Source 46 012 o total, 100 PCK SHA-256 distincts, total 325 600 o. Import initial unique 11,985s, nouveau mode de création lot 0,907s pour 100 PCK; premier pack créé aussi au mode unitaire historique, hash strictement identique. Ce test contrôle la croissance du nombre de paquets à taille très faible, sans masquer le poids des maillages réels.

**803/803 contrôles**, 100 montages et 100 instances libérées, 0 visite, code0/stderr vide. 21,766 s processus. PID natif 24060, 143 échantillons RSS, 400/400 événements associés. Montage médian 32,123 ms (20,447–218,580), lecture+instance médiane 1,846 ms (1,592–41,352). Static avant premier montage 46 537 442 o, après centième libération 47 045 122 o (+507 680 o), progression des octets conservés observée sans attribution certaine à un seul cache. RSS avant premier montage 148 299 776 o, après centième 148 332 544 o, pic 148 594 688 o; pic privé 63 217 664 o. Le RSS physique de ce petit hôte n'est pas directement comparable au montant static ni au jeu complet; la pression mémoire Windows/cache OS n'a pas été contrôlée. Pas de généralisation à 100 vrais packs, 20 000 maisons ou à des textures/VRAM.

| Après instance | Static synthétique | RSS associé |
|---:|---:|---:|
| 1 | 46 902 470 | 148 328 448 |
| 10 | 46 913 378 | 148 328 448 |
| 25 | 46 937 510 | 148 328 448 |
| 50 | 46 970 410 | 148 332 544 |
| 75 | 47 005 702 | 148 332 544 |
| 100 | 47 045 122 | 148 332 544 |

Moteur des essais natifs : Godot 4.8, hash complet `6b1d9928daae3867beddb1110a99468b4b09cf34`, SHA-256 exécutable **sans suffixe console** `8c7728414c31641c0ce9411dc0e00f2f06915890d7fbf94e63b6592379ee491c`. Le mesureur garantit égalité du PID journalisé et du PID échantillonné. Ce sont des temps muraux en hôte léger, incluent hash + contrôle de table + montage, puis lecture + instance hors arbre; aucun rendu.

## Outils réutilisables

```powershell
python -B outils/plateau/preparer_panel_reel_001.py --repo . `
    --godot "$godot_console" --sortie "$nouveau_panel" --specification "$spec_local"
python -B outils/plateau/mesurer_montages_paquets_001.py --projet "$nouveau_panel/hote" `
    --godot "$godot_natif" --manifeste "$nouveau_panel/packs/manifest.json" `
    --sortie "$mesure" --profil "$profil_isole"
python -B outils/plateau/tester_panel_synthetique_001.py --repo . `
    --godot "$godot_console" --sortie "$nouveau_synthetique" --n 100
python -B outils/plateau/mesurer_montages_paquets_001.py --projet "$nouveau_synthetique/hote" `
    --godot "$godot_natif" --manifeste "$nouveau_synthetique/packs/manifest.json" `
    --sortie "$mesure_synthetique" --profil "$profil_synthetique"
```

La spécification locale du panel réel est un objet JSON par clef stable. Chaque objet fixe `revision`, `plan` (chemin absolu du fragment), `plan_sha256`, et soit `glb`/`glb_sha256` (option `series`/`series_sha256` si plan multibanque), soit `pack`/`pack_sha256`/`moteur_hash` pour réutiliser un paquet. Le validateur d'adresse s'applique à tous les plans réels. Le constructeur groupé a été rejoué distinctement sur E3 déjà packé + E23 source neuf (2 packs produits/repris). Le hôte est destiné à la lecture seule, sans assets de jeu, et ne modifie aucun checkout. Le mode batch natif de `creer_paquet_interieur_001.gd` garde l'interface unitaire et produit une sortie par clef sans écrasement. `mesurer_montages_paquets_001.py` exige le panel entier sans doublon et marque `visites_jouables=0`. Quatre tests de complétude, doublon, absence et SHA mismatch (`test_panel_montages_paquets_001.py`) avec zéro lancement moteur; le stress réel/moteur est l'épreuve précédente.

## Chemin d'intégration cache → recette → pack, à conserver en recherche

1. La recette/blueprint et l'identité de bâtiment restent l'entrée canonique : plan, version de grammaire, toolkit, version Blender, palette, géométrie et appuis. Le cache de génération de l'agent inventaire est en amont : sa clef de contenu garde les SHA exacts du plan et des GLB, rejette les invalidations et évite de refaire une recette identique; un résultat de cache n'est pas un verdict artistique.
2. À partir du cache, préparer un lot d'assets candidats dans un seul microprojet ou worktree QA, puis **une seule importation** avec la version/configuration de Godot épinglée. Vérifier la parité source/cache et les import remaps. La clef du cache de paquet doit inclure, en plus de la version de format, les SHA des GLB, `.import`, `.scn`, plan, version exacte Godot et dépendances communes ; pas seulement l'identifiant de maison. Un paquet ne doit pas être régénéré s'il est identique et vérifié. Le manifeste local peut pointer à un objet immuable par hash sur le disque, mais le pilote exige actuellement `<cle>.pck`; tout changement de nommage doit garder le confinement et le contrôle de table avant montage.
3. Le socle garde les adresses et identifiants stables, et les plans selon la mesure de leur poids; le contenu réellement accessible dépend du manifeste de disponibilité/QA. Garde-fou : recette produite ≠ importée ≠ chargée en pack ≠ parcours complet validé ≠ revue artistique ≠ publiée. N'exposer à la version jouable que les contenus admissibles. Une maison non validée n'est pas marquée « terminée » par un test de montage.
4. Approche distribuée à étudier : paquets locaux par maison ou îlot avec dépendances versionnées; déduplication des matériaux et géométries partagées lorsqu'elle ne supprime pas la différence réelle des meubles, structures, métiers et agencements; sources éditables et cache de génération séparés des artefacts portables. Pas de génération Blender au moment où le joueur presse E. Ne pas mettre automatiquement une archive immense dans le PCK principal, n'activer ni serveur de téléchargement ni nouvelle dépense sans décision.
5. Avant toute promotion : 10 maisons **réellement validées** avec parcours et rendu complet, dont vraie multibanque, test de paquets distincts dans le **jeu complet** et non seulement l'hôte léger, contrôle des collisions de dépendances, sauvegarde/chargement, RSS/VRAM sur matériel cible, latence à froid/chaud et stratégie de cache/éviction/disponibilité hors-ligne. Le lot 100 synthétique et le lot 100 visites n'établissent pas les performances de 100 maisons réelles ni 100 packs de tailles importantes. Comparer à l'export monolithique exact sur un même lot et conserver le témoin. Aucune fusion sidecar ou modification de gameplay production à ce stade.
