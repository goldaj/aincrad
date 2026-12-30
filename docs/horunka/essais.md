# Horunka 0.2.0 · Vérifier la promenade

[Témoin 0.2.0](README.md) · [Mesures du plateau 0.3.4](../plateau/essais.md) · [Fabrication](fabrication.md) · [Décisions visuelles](rendu.md)

## Ce que couvre cette version

Le critère de cette livraison est la possibilité de juger **les extérieurs en marchant**. L'essai commence sur la place. Le joueur peut contourner le restaurant, longer le bassin, sortir vers les cultures ou le verger, passer au vol et se reposer sur un point accessible. La caméra libre peut traverser les murs. Les bâtiments n'ont pas de pièces visitables. Il n'y a pas de cycle jour-nuit. Le réglage d'ambiance déjà présent compare deux éclairages fixes.

[Vue en vol issue de l’exécutable](https://github.com/goldaj/aincrad/blob/74b822041ff6ce678b7fd5c86cf204a13116ab88/docs/horunka/vol.png)

## Contrôles de l’exécutable 0.2.0 du 27 décembre 2026

Sur Windows x64, Godot 4.8 stable, GTX 1070 et Vulkan. L’accueil, la place et la vue en vol du guide proviennent de l’export distribué. Les tests emploient un bureau isolé, un pilote audio factice et une priorité réduite. Les contrôles fonctionnels utilisent un plafond de 30 images/s hors parcours, avec enregistrement de PNG. Pour comparer des performances utiliser le [test de marche sans plafond](comparaison.md#comparer-deux-pc-depuis-la-distribution).

| Exécution | Résultat | Ce qui a été vérifié |
|---|---:|---|
| Forward+, 1 920 × 1 080, marche et secteurs | 169/169 | Déplacements, contacts, retours, destinations, affichage, réglages, reprise, F9, végétation et voisinage |
| Rendu Mobile, Économie, 1 280 × 720 | 57/57 | Parcours court et fermeture, avec réserves ci-dessous |
| CV1, stéréo simulée, fenêtre de 1 600 × 864 | 36/36 | Rendu des deux yeux, réglages et déplacements simulés |
| Quest 1, stéréo simulée, fenêtre de 1 568 × 864 | 36/36 | Même examen avec le profil Quest |
| OpenXR et logiciel Oculus, casque absent | 58/58 | Création de l’instance, signal `XR_ERROR_FORM_FACTOR_UNAVAILABLE` attendu puis parcours sur écran |
| Promenade en Équilibré sans plafond, 1 920 × 1 080 | 19/19 | Quatre trajets, rapport de performance séparé et absence d’incident de marche |

Sur le parcours à pied du contrôle complet, la capsule a parcouru 52,11 m en quatre tronçons. Aucun choc, perte de contact au sol, secteur manquant ou rattrapage de secteur au pied du marcheur. L’erreur au 95ᵉ percentile de l’avancée de l’œil reste inférieure à 0,87 mm sur chacun des tronçons. Le jeu a continué à afficher 40 images pendant l’enregistrement d’un PNG. La lecture initiale a pris 21 ms sur 623 ms au total. Le contrôle des rotations a trouvé 961 points de comparaison conformes. Les [essais de chargement](secteurs.md) détaillent le vol rapide et l’éloignement du village.

La distribution regroupe 13 fichiers. Le contrôle de livraison relit chaque entrée du ZIP et compare son SHA-256 à celui du fichier testé. Le jeu Windows n’a pas été reconstruit après les essais. L’archive suffit pour jouer. Les [sources Blender et leur procédure d’export](fabrication.md) restent dans le dépôt.

### Sortie et premier démarrage

Une fin de visite immédiatement après une capture lente pouvait laisser deux sons en mémoire. La sortie tient désormais compte de la [durée réelle des tampons audio](https://docs.godotengine.org/en/stable/tutorials/audio/sync_with_audio.html) et du [délai avant le prochain mixage](https://docs.godotengine.org/en/stable/classes/class_audioserver.html#class-audioserver-method-get-time-to-next-mix). Les six relances de développement vérifiées après le changement n’ont plus affiché cet avertissement.

Dans un essai distinct, le premier processus Économie est resté ouvert après avoir écrit son bilan de 57 contrôles réussis et la fin du journal. Le banc l’a arrêté après 113 secondes. Les quatre relances suivantes et deux relances avec un répertoire de données vierge se sont terminées normalement. La cause reste indéterminée. Un cache de jeu neuf n’efface pas le [cache propre au pilote](https://docs.godotengine.org/en/stable/tutorials/performance/pipeline_compilations.html). Les sessions d’essai n’ont pas modifié le profil du joueur.

## Historique des contrôles de la 0.1.0 du 27 décembre 2026

L’ancienne distribution sert de témoin. Les contrôles ci-dessous utilisaient la même configuration dans une fenêtre isolée à 30 images/s, avec pilote audio factice.

| Exécution | Résultat | Ce qui a été vérifié |
|---|---:|---|
| Export Windows, Forward+, 1 600 × 900 | 57/57 | Écrans, marche, saut, retour au sol, vol, reprise, neuf destinations, collisions, limites, comparaison terrain et physique, commandes simulées, prises de vue |
| Même export, rendu Mobile et profil Économie, 1 280 × 720 | 22/22 | Parcours court et lisibilité des écrans sur la voie de rendu allégée |
| Même export, profil CV1, stéréo simulée | 10/10 | Deux couches graphiques distinctes, échelle et enregistrement des deux yeux |
| Même export, profil Quest, stéréo simulée | 10/10 | Même examen avec le profil de rendu Quest |
| Source avant export, logiciel Oculus actif, casque débranché | 23/23 | Création de l’instance OpenXR, signal `XR_ERROR_FORM_FACTOR_UNAVAILABLE` attendu puis repli sur écran |
| Blender 4.5.17 LTS relancé en processus neuf | Conforme | 74 objets, 142 obstacles du bâti et du mobilier, mêmes octets pour le GLB, les collisions et les lanternes que lors du premier export |
| Distribution | 10 fichiers | Relecture de chaque entrée du ZIP et comparaison SHA-256 avec les fichiers locaux. Le condensat de toute l'archive accompagne la publication. |

Ces parcours se recoupent. Les vérifications stéréo emploient l'interface de simulation du moteur. Il reste à vérifier le suivi 6DoF, la hauteur du sol, les boutons et sticks Touch, le confort des rotations et de la téléportation, la cadence réelle et le retour à l’écran sur chaque casque. Le test court du logiciel Oculus est distinct de la validation des profils simulés. Le jeu Windows repose sur un système OpenXR déjà compatible. Le système Meta, ses pilotes et ses identifiants ne sont pas inclus dans le ZIP.

Les journaux, réglages et captures personnels restent hors Git. Les figures du dépôt proviennent uniquement des essais du projet. Les formes des arbres, les transitions de voirie, les répétitions de toiture et l'eau du bassin restent à évaluer avec les retours du joueur. Les mesures de fonctionnement ne valident pas la direction artistique.

## Reproduire les essais

Pour reconstruire les placements Blender, vérifier les ressources, produire des mesures comparables ou préparer le ZIP, configurer la [version 3D d’Agent Toolkit](../../PROJECT_TOOLKIT.md#scènes-3d). Le jeu et les contrôles de l’exécutable sont autonomes.

L’[éditeur Godot 4.8](https://godotengine.org/download/archive/) et son modèle Windows x86_64 de même version permettent de reconstruire. Le projet contient déjà les modèles et les données de l'atlas. Blender est nécessaire pour changer leur géométrie, voir la [procédure](fabrication.md). Utiliser un dossier de sortie neuf. L’outil de diffusion demande Python 3.11 ou plus récent.

```powershell
$sortie = 'D:\Codex\tmp\horunka-essai'
python -B outils/horunka/livrer.py --godot godot "$sortie\Windows" "$sortie\Horunka.zip"
$exe = Join-Path $sortie 'Windows\Horunka.exe'
& $exe --xr-mode off --disable-vsync --max-fps 30 --resolution 1920x1080 --audio-driver Dummy -- --controle --marche --secteurs
& $exe --rendering-method forward_plus --xr-mode off --disable-vsync --windowed --resolution 1920x1080 --audio-driver Dummy -- --controle --mesure=2
& $exe --rendering-method mobile --xr-mode off --resolution 1280x720 --audio-driver Dummy -- --controle --court --leger
& $exe --rendering-method mobile --xr-mode default --resolution 1600x864 --audio-driver Dummy -- --controle --stereo --profil=cv1
& $exe --rendering-method mobile --xr-mode default --resolution 1568x864 --audio-driver Dummy -- --controle --stereo --profil=quest
```

Lancer les lignes séparément et attendre la fin de chaque test. Les deux simulations requièrent le mode `default` pour compiler les variantes stéréo. Les commandes de test ne capturent pas la souris. Les mesures et images sont rangées dans `%APPDATA%\Aincrad\Horunka\controle`, dans un dossier par session. Le [scénario](../../jeu/controle.gd) écrit `resultat.json` avec le total et les échecs. Le code de sortie vaut 0 en cas de réussite et 9 si une assertion échoue. Pour une validation avec un vrai casque disponible, utiliser le lanceur du profil concerné, sans `--controle` ni pilote audio factice.

L'option `--existant` de [livrer.py](../../outils/horunka/livrer.py) assemble un export déjà testé sans remplacer le binaire ni son paquet de données. Le script ajoute les lanceurs, la notice et les textes de licence du dépôt, de l'éditeur, des polices et des ressources Poly Haven. Utiliser l'éditeur qui a construit l'export. Le ZIP et le condensat sont produits à côté du dossier Windows. Ne transmettre que ces deux fichiers. [Options de ligne de commande](https://docs.godotengine.org/en/4.8/tutorials/editor/command_line_tutorial.html), [export Windows](https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_windows.html), [obligations de licence](https://docs.godotengine.org/en/4.8/about/complying_with_licenses.html), [avis intégrés au moteur](https://docs.godotengine.org/en/4.8/classes/class_engine.html) et [archives ZIP](https://docs.python.org/3/library/zipfile.html).

## Exploiter les retours

Dans le jeu sur écran, **F3** affiche la cadence, le graphe des temps d’image et les principaux compteurs. **F9** écrit une image PNG et un événement `capture` avec le fichier, le mode de déplacement, la position et les angles. Pour retrouver un point de vue, chercher le nom exact du PNG dans les fichiers `aincrad_*.jsonl` depuis la 0.5.1 ou `horunka_*.jsonl` pour les sessions plus anciennes. Les nouvelles captures portent elles aussi le préfixe `aincrad_`. Les coordonnées sont locales, en mètres. Les captures n'ont pas de purge automatique.

```powershell
$racine = Join-Path $env:APPDATA 'Aincrad\Horunka'
$image = Get-ChildItem "$racine\captures" -Filter '*.png' | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if ($image) {
    Select-String -Path "$racine\journaux\*.jsonl" -SimpleMatch -Pattern $image.Name |
        ForEach-Object { ($_.Line | ConvertFrom-Json).data } |
        Select-Object fichier,position,angles,mode,lieu,qualite,horizon
}
```

Le [journal](../../jeu/diagnostic.gd) collecte les caractéristiques du démarrage, changements de réglage, lieux, événements de déplacement et de session. Les durées de chaque image sont regroupées environ une fois par seconde quand la trace détaillée est active. Chaque mesure donne les percentiles 50/95/99, le maximum, la cadence équivalente des 1 % les plus lents, le nombre de dépassements de budget, les durées CPU et GPU du rendu, la physique, les appels de dessin, les primitives, les ressources et la mémoire vidéo. Durées en millisecondes et mémoire en Mio. Certains compteurs peuvent être nuls ou indisponibles selon l’export et le pilote. La durée du rendu seule ne représente pas le temps complet d'image.

Les segments JSONL tournent à environ 16 Mio et seuls les douze plus récents sont conservés. Le moteur tient séparément son journal `journaux\moteur.log` avec rotation sur cinq fichiers. Le fichier `preferences-0.2.cfg` conserve les choix par profil. Les sessions de contrôle emploient des réglages provisoires. [Profileur](https://docs.godotengine.org/en/4.8/tutorials/scripting/debug/the_profiler.html), [mesures de rendu](https://docs.godotengine.org/en/4.8/classes/class_renderingserver.html), [journalisation](https://docs.godotengine.org/en/4.8/tutorials/scripting/logging.html) et [configuration](https://docs.godotengine.org/en/4.8/classes/class_configfile.html).

## Réglages graphiques et reprise

Dans la première version d’essai de la 0.2, chaque cran du curseur provoquait un changement de résolution. Comme le précise [la documentation de Range](https://docs.godotengine.org/en/stable/classes/class_range.html#class-range-signal-value-changed), le signal peut être émis à chaque image pendant le glissement. L’écran de réglages travaille désormais sur une copie. Le son reste audible en préécoute. **Appliquer et revenir**, **Échap** ou **M** valident les réglages ensemble. Fermer la fenêtre directement conserve les valeurs précédemment validées. Les réglages dans le casque restent indépendants et immédiats.

Le pied du menu donne la résolution interne prévue et le nombre approximatif d’échantillons du tampon 3D par image, soit largeur × hauteur après [mise à l’échelle](https://docs.godotengine.org/en/stable/tutorials/3d/resolution_scaling.html) × [facteur MSAA](https://docs.godotengine.org/en/latest/tutorials/3d/3d_antialiasing.html). L’arrondi et les dimensions de fenêtre au retour peuvent varier. L’avis à partir de 32 millions est un repère de prudence choisi pour les essais. Il ne chiffre ni les octets vidéo ni la cadence. Aucune valeur n’est bloquée. L’anticrénelage est réduit avant une hausse de résolution ou renforcé après la baisse. La reconstruction FSR est quittée avant un suréchantillonnage.

Un [témoin local](https://docs.godotengine.org/en/stable/classes/class_configfile.html) `rendu-pc.cfg` protège les essais exigeants. Il apparaît avant l’application d’un niveau supérieur à Équilibré pour la qualité, les ombres ou la végétation, du MSAA 4× ou 8× ou d’une résolution supérieure à 100 %. Il est retiré à la [fermeture normale](https://docs.godotengine.org/en/stable/tutorials/inputs/handling_quit_requests.html). S’il reste après une interruption et que son processus est terminé, le prochain lancement sur écran reprend en Équilibré automatique et le signale à l’accueil. Les commandes, le son et les profils casque restent disponibles. La fermeture forcée d’une session lancée dans ces conditions peut aussi déclencher le repli sans panne graphique. Le lanceur Économie reste disponible. Les mesures distinguent `cible_jeu` de `cible`, qui tient compte du plafond à 30 images/s dans les menus et 12 en arrière-plan. Le compteur `hors_budget` tolère 0,25 ms de variation. Les durées brutes restent disponibles.

### Incident de l’essai sur PC

Des vues de l’essai du 27 décembre montraient des façades noires ou roses, des surfaces vertes étirées et un assombrissement presque total après des changements de qualité. La session s’est terminée par `VK_ERROR_DEVICE_LOST` avec une [réinitialisation du pilote côté Windows](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/timeout-detection-and-recovery). La séquence comprenait une fenêtre de 3 840 × 1 973, un essai à 160 % avec MSAA 8× et un changement de profil. Impossible de déduire une cause unique ou de classer ces images comme un simple compromis de qualité. Les [sondes de réflexion](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/reflection_probes.html), les ombres et la végétation font partie des éléments à surveiller.

Les mêmes regards sur les maisons, le potager et la place sont restés lisibles sur un parcours réduit dans la première version d’essai, puis à 1 976 × 1 016 dans le jeu modifié avec les passages Équilibré, Ultra, Élevé, Ultra et Équilibré. Le premier essai à 3 840 × 1 973 en Équilibré automatique seul était également lisible. Le réglage extrême du plantage n’a pas été réappliqué à cette résolution. La baisse de la fréquence des réallocations et le repli au démarrage limitent les conséquences d’un échec. La cause de l’incident reste ouverte. Aucun paramètre de récupération du pilote n’a été modifié.
