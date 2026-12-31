# Extension du pilote PCK : 4 banques, visites répétées et reprise

31 décembre 2026. **Branche expérimentale uniquement, ne pas fusionner main.** Épreuve complémentaire au pilote natif E00003. Objectif préenregistré avant exécution : vérifier montage et identité des maisons absentes du socle, visites répétées (E natif des deux côtés, marche courte, retour au seuil, salle/banques libérées, plan distinct), temps et mémoire; tester sauvegarde/reprise locale dans un processus neuf et refus sans déplacement lorsque le paquet manque; élargir à un candidat trois niveaux et tester séparément la structure multibanque. Ne pas confondre visites et nombres de montages uniques, ni headless et qualité graphique.

## Panel exact et protocoles

La même copie jetable du jeu que le premier pilote (`573adb13...`) a été réutilisée; les payloads partagés n'ont été ni écrits ni réimportés. Les liens **de la copie seule** correspondant aux maisons désormais optionnelles ont été retirés. Les fragments et adresses ont été synchronisés par le validateur additif, les packs ont été préparés depuis les banques exactes. E15 trois niveaux est un candidat de l'artisan, pas une maison déclarée intégrée à ce stade. Pas de nouveau clone du jeu complet, pas de GPU.

| Clé | PCK minimal octets | SHA-256 PCK | SHA-256 plan exact du panel initial |
|---|---:|---|---|
| E00002 | 5 922 840 | `e7476c72d73786cadcca32c6c663d24c5fa7c364ac35f525553c4a57c1e5ef61` | `ac0d3a60233b846cc12e94c2509eb0813775fea41726f4c0edf786ec13fbf552` |
| E00003 | 3 143 128 | `122bf74009ba8cf7eeceef986b0da17522fe713480f0e2a5d9b2a5339a29b949` | `d20a0b061e4052ec564a6099bf16b7197b6d94ac6b60944ee9e3de0fe2ecda0c` |
| E00004 | 2 866 040 | `6b639bda346e5d475784ed7869d76722d5d5c6c15648a457c09649ecbce32aca` | `2dbbc8cc2b2c3a1bc8c913bbca53d2d72352d0bec47bf7f9e16abb01eed3d1ed` |
| E00015 v1 | 6 235 800 | `743621da98d91ec49cd4d2206c5272edaa235ab9b213ca013c7d379e2b7e2358` | `0b53b595e707843d01ef7c659c0661f622d298efced03f67110bc2e1de4f40d5` |

E15 banque GLB source `5c5f204f1c82b9b6eb901fe712c22ad6a3e4c99e273caaa4aca817de8b6f8fd7`, révision candidat initiale `13773a8942e3da253ce65e8f25864fda9218601d`. Import léger dans microprojet distinct, pas d'import du jeu lié. Les quatre packs totalisent 18 167 808 o; ils ne contiennent aucune autre maison. Les quatre banques étaient absentes du socle au début de chaque processus.

Le banc de cycles alterne les clefs e00002,e00003,e00004,e00015. Il rejoint le seuil via la fonction de carte existante (pas un trajet entre quartiers), presse E en orientation correcte, attend la fin du fondu, contrôle identité/collisions/salle/appui, effectue une avance courte et son inverse à la marche, puis E de sortie et vérifie retour et libération. Il consulte le plan lors des quatre premières visites et toutes les dix visites. Ce n'est pas le parcours exhaustif des stations et escaliers; les parcours complets restent un banc séparé.

```powershell
python -B outils/plateau/mesurer_cycles_paquets_001.py --projet "$copie/jeu" `
    --godot "$godot_natif" --manifeste "$packs/manifest.json" `
    --sortie "$nouvelle_sortie" --profil "$nouveau_profil" -- `
    --lieu=e00002,e00003,e00004,e00015 --visites=100
```

L'exécutable **sans suffixe `_console.exe`** est important : le wrapper console démarre un autre processus. Une première mesure témoin de working set (5,9 Mo) concernait ce wrapper et a été **écartée**. Le nouveau mesureur refuse ce binaire et exige que `CYCLE_PID` du moteur corresponde au PID exact lancé. `GetProcessMemoryInfo` Windows donne `WorkingSetSize` (RSS), `PeakWorkingSetSize` et `PrivateUsage`, échantillonnés toutes les .15s, horodatés. Les événements moteur sont associés à l'échantillon le plus proche sous .30s; sinon aucune mesure physique n'est attribuée. Le rapport sépare RSS, privé et `OS.get_static_memory_usage()` Godot. Les durées sont des temps muraux de E jusqu'à fin du fondu et contrôles, pas la simulation de durée de marche en gameplay réel ni mesures GPU. Les données utilisateur sont isolées par profil et les journaux restent dans une destination neuve.

## Résultats répétitions

| Essai | Visites terminées | Montages distincts dans processus | Contrôles | Temps processus | RSS pic processus | Entrée médiane / p95 empirique | Sortie médiane / p95 empirique |
|---|---:|---:|---:|---:|---:|---|---|
| 10 | 10 | 4 | 160/160 | 30,578 s | 1 524 871 168 o | 107,306 / 170,848 ms | 23,149 / 47,002 ms |
| 100 | 100 | 4 | 1519/1519 | 61,265 s | 1 516 199 936 o | 55,868 / 172,178 ms | 18,404 / 36,870 ms |

Code 0 et stderr vide les deux. PID réels concordants 14504 et 27296, respectivement 200/391 échantillons, 30/30 et 300/300 événements associés à un RSS. `PrivateUsage` pic 1 493 598 208 o et 1 499 172 864 o, démarrage inclus. Le p95 empirique est ici l'élément à l'indice entier inférieur `0,95 × (n-1)` des données triées. La première entrée E15 du lot 100 a pris **4 233,708 ms**, dont montage journalisé 1 457,552 ms, alors que le lot 10 montait E15 en 43,128 ms. La latence varie donc fortement; pas de promesse d'ouverture instantanée. Le montage inclut SHA, inspection et montage, mais pas toute l'instanciation; la différence de temps ne permet pas d'attribuer précisément le ralentissement (cache OS et activité locale non contrôlés). E2/E3/E4 montages du lot 100 : 207,095 / 24,095 / 22,361 ms.

Mémoire mesurée après sortie, lot 100 :

| Visite | Static Godot (o) | RSS (o) | Privé Windows (o) |
|---:|---:|---:|---:|
| 1 | 1 052 632 135 | 1 147 207 680 | 1 130 577 920 |
| 10 | 1 053 099 961 | 1 156 182 016 | 1 139 175 424 |
| 25 | 1 053 306 365 | 1 153 458 176 | 1 136 439 296 |
| 50 | 1 053 104 997 | 1 154 166 784 | 1 136 840 704 |
| 75 | 1 053 240 245 | 1 154 195 456 | 1 136 840 704 |
| 100 | 1 053 268 525 | 1 157 738 496 | 1 140 338 688 |

Après la sortie 10 jusqu'à 100, static +168 564 o ; RSS +1 556 480 o ; privé +1 163 264 o. Pas de croissance monotone détectée sur ce lot, mais quatre packs restent montés. Ce résultat **n'est pas** une preuve de consommation avec 100 packs distincts, ni d'absence de fuite mémoire à long terme. Il manque la comparaison de matrice de temps/mémoire selon matériel, le contrôle GPU/VRAM, le profilage de l'instanciation et au moins 10 puis 100 packs réellement distincts. Aucune extrapolation à l'inventaire entier n'est faite.

## Parcours exhaustifs et correction du candidat E15

- Banc `verifier_acces_001.gd` sidecar E2 : 109/109 et 128,64 m, E/carte/clavier, sortie; puis E15 v1 dans le même lot : 1 écart réel de marche vers `[0,-2.4,3.897821604]`, position `(-.079346,3.896301,-2.78894)` à environ .397 m horizontal du point, après avoir traversé le troisième niveau. Lot 217 contrôles/1 écart, code1; aucune approbation v1.
- L'artisan a révisé seulement le plan/trajectoire (`562baa88b1520ab8d4d797c9287be38631986f4c`, SHA plan `89bd361cee06789a41837cfb2221923a1ce7350e2ee7a23b903ee0aef9273930`). Pack SHA/GLB v1 inchangés. Nouveau manifeste v2 séparé, ancien plan et rapport d'échec conservés. Le parcours complet E15 v2, avec le correctif de carte et album de niveaux, a réussi **176/176, 233,4 m à pied**, E/M/Tab/carte et 1/2/1 volées niveau 0/1/2, code0, stderr vide, 21,25s. Le lot 100 a été fait avec le plan v1; ses visites courtes n'empruntaient pas le point fautif. Ne pas présenter ces 100 sorties comme validation du parcours complet v2.

- E4 sidecar complet après correctif de carte et album de niveaux : **148/148**, 182,5 m à pied, niveaux 1/1 volées, code0/stderr vide. Les quatre maisons ont ainsi un témoin de parcours complet distinct vert (E3 premier pilote, E2, E4 et E15 v2). La correction de carte utilisée pour E4/E15 est suivie dans une branche de production séparée, pas dans ce prototype de stockage.

## Sauvegarde/reprise expérimentale

Témoin historique du premier lot (E3 natif) : 19/19, `halte.retenir(p)==ERR_UNAVAILABLE` démontré. Les maisons 001 ordinaires n'étaient pas comprises parmi les lieux enregistrables. Le pilote étend ce mécanisme **seulement si un sidecar optionnel est réellement monté** : lieu `001.interieur`, clef/ID stable, empreinte du plan, coordonnées locales et orientation. Avant reprise, vérifier le plan, l'ID, le mode opt-in et la disponibilité du paquet; si invalide, conserver l'endroit courant. Si valide, monter la banque et réutiliser l'entrée native, puis contrôler l'appui retrouvé et la capsule avant de placer le joueur. Si un appui a changé, rester à l'accueil de la maison. Les anciennes catégories de halte restent inchangées.

E3 : sauvegarde **20/20** (profil isolé, fichier `user://halte_aincrad.json`, coordonnée locale `(0,.0023193,-1.0998535)`, cap0, tangage0), reprise dans processus neuf sans banque initiale **11/11**, l'orientation, le niveau, la carte, l'appui et E sortie sont retrouvés, et processus neuf avec paquet absent **4/4** : aucun montage/position/banque modifié. Tous code0/stderr vide. Les trois processus réutilisaient uniquement le même profil expérimental. Les autres profils restaient disjoints. Le témoin de fichier de halte copié dans un autre profil puis falsifié (`plan_sha256` remplacé par 64 zéros) est refusé à la lecture : **3/3**, aucun changement de position ou de banque, code0/stderr vide.

E15 v2 en hauteur : marche réelle du seuil jusqu'au troisième niveau en suivant le début du parcours déclaré, sauvegarde locale à `(-4.281006,7.276001,-1.730225)` et cap `1.572761` (**32/32**), puis reprise dans un second processus sans banque initiale (**8/8**), appui, position, orientation et carte du niveau haut retrouvés, code0/stderr vide. Le banc de reprise haute ne redescend pas et ne prétend pas faire une sortie; la descente complète est vérifiée séparément dans le 176/176 v2. Relancer avec `--lieu=e00015 --visites=1 --sauve-haut` puis `--reprendre --haut` dans le même profil expérimental. Le mécanisme est un signet de halte, pas une sauvegarde universelle de l'état monde ou un transfert en ligne.

## Multibanque et conflit de chargement

Les quatre candidats réels du panel ont leurs séries intégrées dans le GLB principal. Le microtest distinct `tester_paquets_multibanque_001.py` génère localement deux petits GLB synthétiques, triangles géométriquement différents (1 m et 2 m), les importe dans un microprojet et fabrique un PCK avec quatre entrées (deux remaps et deux `PackedScene`). Il monte dans un autre microprojet vide avec le même module `Paquets`, puis charge et instancie les deux scènes distinctes. Un registre nouveau tentant de monter les mêmes ressources est refusé pour collision de chemin/ressource; un autre paquet valide en SHA mais incomplet (une seule banque alors que le plan en demande deux) est bloqué avant montage. Résultat **10/10** témoin multibanque, **7/7** témoin incomplet, rejoué avec le constructeur de fixture publié, code0/stderr vide. Le test prouve la structure et le chargement de deux ressources, pas le merge métier de séries ni la marche d'une vraie maison multi-banque. Le véritable témoin d'une maison à deux banques reste requis avant promotion.

```powershell
python -B outils/plateau/tester_paquets_multibanque_001.py --repo . `
    --godot "$godot_console" --sortie "$nouvelle_fixture"
python -B outils/tests/test_mesurer_cycles_paquets_001.py
```

Deux tests d'appariement RSS (échantillon le plus proche, échantillon absent/écart trop grand) sans moteur réussis. Tous les exercices sont des preuves techniques distinctes de la validation graphique. La nouvelle logique de sauvegarde et le stockage optionnel sont ici volontaires, pas un changement de la version jouable principale.
