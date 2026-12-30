# Distance de visibilité, plein détail et profil Max

[Feuille de route](feuille-de-route-001.md#les-cinq-phases) · [Horunka livré](../horunka/README.md) · [Chargement des secteurs](../horunka/secteurs.md) · [Premier plateau](../plateau/README.md)

**Extension du 27 décembre 2026.** Les deux commandes sont disponibles sur écran et dans le casque. Elles s’appliquent séparément à chaque profil d’appareil. **Max** se trouve au-dessus d’**Ultra**. Il sélectionne les deux extrêmes à la fois. Les essais graphiques locaux vont jusqu’à **Équilibré**. La validation visuelle et les mesures de Max restent ouvertes sur le PC prévu pour les hautes qualités.

## Régler les distances

Sur écran, ouvrir **Réglages** et choisir le préréglage graphique avant de déplacer les deux curseurs. Le bas de page avertit du coût et signale une distance de plein détail momentanément réduite. **Appliquer et revenir**, **Échap** et **Lancer en VR** valident l’ensemble.

Deux raccourcis permettent de quitter les réglages en gardant le rendu PC en service. **M** ouvre la carte. **Lancer avec le rendu VR par défaut** prépare le casque choisi. Ces deux actions abandonnent les modifications graphiques en attente, y compris le plein écran, la lumière du soir, la synchronisation verticale et la limite d’images par seconde. Elles conservent les commandes, le son, le diagnostic et la sélection du casque.

Le nom du préréglage porte la mention **ajusté** dès qu’une de ses valeurs change. Par exemple, après avoir sélectionné **Max** puis ramené le plein détail à **Selon le profil**, la visibilité reste **Sans limite**. Pour rappeler les deux extrêmes et les autres valeurs de Max, ouvrir la liste et cliquer de nouveau sur **Max**. Consulter les onglets ne change aucun réglage.

| Commande | Plage sur écran | Dernier cran |
|---|---|---|
| **Distance de visibilité** | De 120 m à 1 800 m par 10 m, puis jusqu’à 12 km par 100 m | **Sans limite** couvre le plateau actif, y compris depuis son rebord et en vol. |
| **Distance de plein détail** | **Selon le profil** garde les relais de chaque famille. Le réglage manuel commence à 10 m, puis suit les mêmes pas que la visibilité. | **Jusqu’à l’horizon** suit automatiquement la visibilité choisie. |

| Visibilité | Plein détail | Effet recherché |
|---|---|---|
| 1 800 m | Selon le profil Ultra | Retrouver les seuils de l’Ultra d’Horunka. |
| Sans limite | Selon le profil Équilibré | Voir les repères éloignés et conserver les transitions de l’Équilibré. |
| 3 km | 500 m | Maintenir les modèles proches sur au moins 500 m, puis alléger progressivement le décor. |
| 750 m | 2 km | Appliquer 750 m et conserver la demande de 2 km. En remontant la visibilité à 3 km, les 2 km reviennent. |
| 750 m | Jusqu’à l’horizon | Conserver le plein détail sur les 750 m visibles. |
| **Sans limite** | **Jusqu’à l’horizon** | Deux extrêmes de **Max**, aussi disponibles manuellement avec les autres profils. |

La finesse dépend des modèles disponibles. Une maquette garde la géométrie déjà produite. Les réglages de densité, d’ombres, de résolution, d’anticrénelage et de cadence restent indépendants. Dès le premier cran de plein détail, le jeu désactive la simplification automatique des maillages sur toute la vue et affiche tous les embruns des chutes visibles. Le menu signale ce coût même à 10 m. Une longue portée peut saturer le processeur graphique même avec une résolution modeste. Pour réduire le coût, ramener d’abord le plein détail à **Selon le profil**.

Après une fermeture imprévue sous forte charge, le jeu reprend sur PC avec les transitions du profil. **Économie**, **Léger** et **Équilibré** gardent leur niveau. Les niveaux supérieurs reviennent à **Équilibré**. Le jeu conserve les valeurs manuelles plus basses de visibilité, de résolution, d’ombres, de végétation, de vent et d’anticrénelage. Les commandes et la limite d’images par seconde restent inchangées. Un retour volontaire à un rendu léger enregistre les réglages puis retire le témoin de reprise. Si le jeu ne peut pas écrire le fichier de préférences, il garde le témoin même à la fermeture pour pouvoir alléger à nouveau le rendu au démarrage suivant. Tous les préréglages restent disponibles.

### Dans le casque

- **X** ouvre le menu. Le stick droit choisit la ligne verticalement et modifie sa valeur horizontalement. Le premier cran manuel de détail vaut 50 m. Les distances progressent par 50 m jusqu’à 1 800 m, puis par 250 m à partir de 2 km. Maintenir le stick fait défiler les distances après une demi-seconde environ.
- **Y** sur la ligne **Qualité** rappelle le préréglage affiché dans l’aperçu. **A** sur une ligne de rendu valide le groupe qualité, visibilité, plein détail et échelle. **X** applique et ferme. **B** abandonne les changements graphiques en attente. Les options de déplacement et de diagnostic prennent effet immédiatement. Le défilement ne réinstalle pas les secteurs à chaque cran.
- **Destinations** reprend les groupes de la [carte du plateau](../../jeu/marche.gd). Le stick droit change de région horizontalement et de lieu verticalement. **B** revient au menu. **A** prépare le lieu sous un voile opaque et recentre l’origine du suivi en conservant la hauteur du casque. **Cité du Départ** ramène directement à la grande place.
- **A** pour voyager, revenir à Horunka, démarrer, reprendre ou arrêter une promenade abandonne l’aperçu graphique en attente. Pour garder de nouveaux réglages pendant le voyage, les valider d’abord avec **A** sur une ligne de rendu. La rotation et les autres commandes déjà modifiées restent actives.
- Si une portée rend le démarrage du casque difficile, revenir sur écran, sélectionner le modèle de casque dans les réglages VR et utiliser **Lancer avec le rendu VR par défaut**. Ce lancement reprend le rendu initial du casque choisi et conserve les commandes. Les autres appareils gardent leurs propres valeurs.

Les [préférences](../../jeu/preferences.gd) utilisent `user://preferences-plateau.cfg`. Au premier lancement, le jeu relit les sections PC, Rift CV1, Quest 1 et OpenXR du fichier 0.2 disponible. Il conserve ce fichier pour l’ancien jeu. Une section sans plein détail retrouve les transitions de son profil. Le repli depuis le format 0.1 conserve la reprise des commandes. Les données de diagnostic restent sur la machine du joueur.

## Ce que fait Ultra dans Horunka 0.2.0

Lecture des [sources livrées](https://github.com/goldaj/aincrad/tree/54bb901894c905f057ab6f2b85013e6aee43618b/jeu). Le menu PC de ce témoin allait de 120 à 1 800 m. Les cinq préréglages graphiques conservent leurs visibilités nominales de 290, 480, 750, 1 140 et 1 800 m. Max utilise les mêmes indices de qualité des ressources qu’Ultra.

| Portée nominale à la sélection du profil | Équilibré | Ultra |
|---|---:|---:|
| Visibilité | 750 m | 1 800 m |
| Arbres au sol, passage au modèle intermédiaire puis à la silhouette | 67 / 218 m | 165 / 476 m |
| Sol local, passage au maillage moyen puis simplifié | 46 / 92 m | 129 / 269 m |
| Groupes de détails des fenêtres | 82 m | 210 m |
| Ombres du soleil | 61 m | 184 m |

Ces seuils sont des paramètres du code. Les marges, le centre des groupes et l’altitude modifient le passage à l’écran. Pousser uniquement la visibilité à 1 800 m en Équilibré laisse les deux seuils de base des arbres à 67 et 218 m. Les rameaux et les feuilles ont leurs propres distances.

## Contrat de rendu et sources techniques

Les distances sont des conventions de l’atelier. Les tutoriels et les références Godot ci-dessous ont servi à l’implémentation. Ils ne décrivent aucune mesure géographique de l’œuvre.

| Élément | Règle retenue |
|---|---|
| [Données communes](../../jeu/rendu/portees.gd) | `horizon` et `detail` sont en mètres. Pour le détail, 0 garde les relais du profil et −1 suit l’horizon. Une valeur positive est bornée à la visibilité pour le calcul seul. Le journal de jeu conserve la demande, le résultat et les deux indicateurs. F3 et l’affichage du casque les résument. |
| [Curseurs PC](../../jeu/interface/menus.gd) et [menu XR](../../jeu/immersion.gd) | Le [pas de Range](https://docs.godotengine.org/en/stable/classes/class_range.html) parcourt des indices, ce qui permet plusieurs pas en mètres. Les [actions XRController3D](https://docs.godotengine.org/en/stable/classes/class_xrcontroller3d.html) déterminent le sens et la répétition. Le [suivi à l’échelle de la pièce](https://docs.godotengine.org/en/stable/tutorials/xr/xr_room_scale.html) distingue le déplacement du corps de celui du casque. |
| [Rappel du préréglage](../../jeu/interface/menus.gd) et [reprise](../../jeu/preferences.gd) | Seule la liste des qualités accepte la [resélection](https://docs.godotengine.org/en/stable/classes/class_optionbutton.html#class-optionbutton-property-allow-reselect). Le [tutoriel de sauvegarde](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html) sert pour le contrôle de présence des fichiers dans le répertoire utilisateur. Le témoin et les préférences ont chacun leur [fichier de configuration](https://docs.godotengine.org/en/stable/classes/class_configfile.html). |
| [Secteurs](../../jeu/rendu/couvert.gd), [accessoires](../../jeu/rendu/atelier.gd) et [terrain](../../jeu/paysage.gd) | Les [plages de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) dépendent du centre des groupes. Les marges couvrent aussi les pièces aux extrémités. Pour le détail manuel, la [simplification automatique des maillages](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html) est désactivée sur la [vue](https://docs.godotengine.org/en/stable/classes/class_viewport.html#class-viewport-property-mesh-lod-threshold). Le seuil initial revient avec le profil. Les relais explicites continuent au-delà du rayon demandé. |
| [Arbres](../../jeu/rendu/frondaison.gd) et [herbes](../../jeu/rendu/prairie.gd) | Les [MultiMesh](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) partagent un tampon de rameaux par essence et des carrés de brins par modèle. À 10 et 20 m de détail, les petits carrés mobiles suffisent encore. Au-delà, les brins occupent des carrés fixes de 18 m, les céréales de 6 m. Les brins du village s’effacent entre 322 et 335 m du centre. |
| [Canopée des Balcons](../../jeu/rendu/panorama.gd) | Les quatre îlots restent dans le panorama. À portée finie, les [plages de visibilité](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) des trois modèles se rejoignent même en plein détail jusqu’à l’horizon. À 750 m, les transitions arbre par arbre sont centrées sur 870 et 964 m. Le fondu s’étend de part et d’autre sur 7,7 puis 17,49 m. La boîte du lot couvre le déport de toutes ses couronnes. Le dernier relais s’étend jusqu’à 3 450 m. Voir [l’essai des quatre îlots](../plateau/essais.md#transition-des-arbres-du-panorama). Avec le plein détail sans limite, seul le premier modèle reste actif, sans borne de fin. |
| [Ombres](../../jeu/rendu/panorama.gd) | Les [cascades du soleil](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) gardent leurs premiers seuils en mètres quand la portée augmente. L’atlas reste fini. La définition des ombres lointaines doit être jugée sur le matériel cible. |
| [Caméra](../../jeu/marche.gd) | Le [plan lointain de la caméra libre](https://docs.godotengine.org/en/4.5/classes/class_camera3d.html#class-camera3d-property-far) reste au minimum à 32 768 m. Il recule si la distance au centre du disque, augmentée du rayon et de 2 048 m de réserve, dépasse cette valeur. Le plan proche et la caméra du marcheur restent inchangés. |
| [Atmosphère](../../jeu/rendu/air.gdshaderinc) | Le voile de fond suit la portée au-delà de 1 800 m. Les sorties [FOG](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) du relief et des rives rejoignent la [couleur du ciel](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/sky_shader.html) avant la dernière tuile. Le fondu s’atténue au vrai rebord et reste inactif en Sans limite. En Sans limite, la brume de plaine s’allège progressivement entre 400 et 2 800 m de hauteur. |

## Déchargement et retour à Horunka

Le [gestionnaire du village](../../jeu/rendu/hameau.gd) compare les distances horizontales au centre d’Horunka. Le décor suit le plus proche de la caméra et du point de retour. Le sol physique et les obstacles suivent le marcheur. Les [règles d’accès à la scène](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html) conduisent à installer et à retirer les nœuds sur le fil principal. Le [gabarit de hauteur](https://docs.godotengine.org/en/stable/classes/class_heightmapshape3d.html) est reconstruit directement depuis les hauteurs flottantes.

| Ensemble | Préparation | Retrait |
|---|---|---|
| Décor | Début à la visibilité + 840 m. Fin forcée à la visibilité + 400 m si nécessaire. | Au-delà de la visibilité + 940 m pour les deux positions. La visibilité Sans limite conserve le décor. |
| Appuis et collisions | Début à 425 m. Fin forcée à 365 m ou à l’arrivée sur un repère. | Au-delà de 510 m pour le marcheur. |

Le retour **F** reste ancré au départ pendant le vol. Une arrivée par le plan, par **G** ou par le menu du casque prépare les volumes avant le premier contrôle de capsule. Les formes sont assemblées avant leur insertion dans le monde physique. Une première version les ajoutait après, ce qui laissait le mur du restaurant traversable pendant un pas de simulation.

**Libéré hors portée.** Les 77 objets de scène du village, 256 carrés de sol fin, 830 groupes de 72 652 pièces, arbres de la place, brins, cultures, jets, lanternes, foyer et sondes locales quittent la scène. Les 4 041 formes de collision, dont 3 825 cylindres des bosquets, quittent le monde physique. Les plantations des secteurs suivent leur [lecteur indépendant](../horunka/secteurs.md).

**Conservé pour la suite du trajet.** Les ressources communes restent accessibles, dont les modèles GLB, textures, masques, données de hauteur du sol, trois variantes de maillage, deux géométries de fontaine, indices de pièces et de plantations, cotes des obstacles, quatre îlots et ambiance du plateau. Les matrices des pièces sont relues à la demande. Les 99 autres étages restent absents.

**Fermeture de la visite.** Une dernière image peut demander un modèle avant que la simulation ne s’arrête. Le [chargement en arrière-plan](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) de Godot sépare la demande de la réception. À la sortie de l’arbre de scène, les [ensembles](../../jeu/plateau/ensembles.gd) et le [bâti](../../jeu/plateau/bati.gd) récupèrent chaque ressource encore attendue, sans construire de décor. La fermeture peut attendre la fin d’une lecture déjà engagée.

## Contrôles reproductibles

Dans PowerShell depuis la racine du dépôt, après [import du projet](../horunka/fabrication.md), affecter à `$godot` le chemin de Godot 4.8 console. Ces essais utilisent des préférences en mémoire. Le contrôle de reprise écrit un témoin temporaire distinct puis le retire. Aucun profil du joueur n’est modifié.

```powershell
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 --script (Resolve-Path outils/horunka/test_portees.gd).Path -- --options
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 --script (Resolve-Path outils/horunka/test_portees.gd).Path -- --balayage --brins
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 --script (Resolve-Path outils/horunka/test_hameau.gd).Path -- --vol-exterieur
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 -- --controle --court
foreach ($casque in 'cv1','quest') {
    & $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 30 --script (Resolve-Path outils/horunka/test_promenades_vr.gd).Path -- "--profil=$casque"
}
```

**Navigation et Balcons du 28 décembre 2026.** Les [contrôles PC](../../jeu/controle.gd) préparent les arguments du lancement normal et du lancement de secours sans redémarrage. Ils distinguent la validation par Échap de l’ouverture de la carte par M. Le [banc de promenades VR](../../outils/horunka/test_promenades_vr.gd) observe le [signal de validation](https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html) pendant un voyage vers l’anse, un départ, une reprise, deux arrêts et un retour à Horunka. Les six actions appliquaient l’aperçu sur la copie témoin. Après correction, les 161 contrôles rapides sur écran et les 77 contrôles de chaque profil simulé ont réussi. L’essai couvre les 80 choix de sens du catalogue, une marche vers la clairière et la traversée du pont de Tolbana par téléportation. La simulation ne mesure pas le confort sur casque.

Sur la même copie sans rendu, le témoin perdait les relais des îlots à 120 et 750 m de plein détail ainsi qu’au retour depuis la visibilité sans limite. Le balayage du relief, qui suspend la mise à jour des autres décors, laissait aussi une demande de silhouettes des Balcons sans réception à la fermeture. Après correction, `--balayage --brins` a passé 286 vérifications, y compris une sortie avec deux lectures en attente, les Brumes et la Tour. Les 58 vérifications de `--controle --balcons` ont réussi. Le mode `--verbose` ne signale plus d’objet résiduel. Six cas supplémentaires simulent ensuite un refus d’écriture à la reprise puis à la fermeture, un nouveau démarrage et le déverrouillage du profil. Le contrôle rapide `--options` a passé ses 139 vérifications.

**Reprise et menus du 28 décembre 2026.** Sur une copie isolée sans rendu graphique, les 133 contrôles rapides de `--options` ont réussi. Ils couvrent les six préréglages, les visites sans modification, le rappel sur écran et sur manettes simulées, l’avertissement dès le premier cran, la conservation des valeurs plus basses et un deuxième démarrage après incident. Avec le balayage et les brins, 276 contrôles ont réussi, dont les 133 précédents. Une épreuve séparée sur des fichiers de préférences temporaires a confirmé les 48 cas de relecture et de séparation entre PC et Quest. Les essais de qualité élevée portent sur les données et les menus.

Intégration du 27 décembre 2026 à partir de `5a7583b`, Windows, Godot 4.8 stable `6b1d9928d`. Les [contrôles des portées](../../outils/horunka/test_portees.gd) ont réussi 207 vérifications, dont 99 comparaisons exhaustives des dalles, nappes et maillages et un aller-retour sur 151 positions au-dessus des lacs. Le [contrôle du hameau](../../outils/horunka/test_hameau.gd) en a réussi 88, dont le parcours des 59 destinations dans le menu en casque simulé, l’appui physique à l’arrivée sur les trois jardins suspendus, le recul de la caméra et le retour de la brume à pied. Un profil 0.2 temporaire sur disque a aussi passé 12 vérifications de migration et de reprise séparées. La simulation ne mesure ni le confort ni la cadence du casque.

La révision du relief qui ajoute les cascades porte le total à **520 tuiles d’eau**, dont **172 de plein lac**. À chacune des huit poses de survol stabilisées, les compteurs ont retrouvé 3 206 tuiles de relief, 1 939 secteurs de cimes, 1 699 secteurs bâtis lointains, 26 ouvrages, 10 ensembles de tables et de ressauts, 3 chutes et 415 arbres de jardins suspendus. Le contrôle `--controle --marche --secteurs` à 30 images simulées par seconde a réussi ses 240 vérifications. Ces essais hors rendu complètent les mesures graphiques ci-dessous, réalisées avec les 519 tuiles d’eau du terrain précédent.

Le contrôle suivant inclut le tilleul de Tolbana et la nouvelle architecture de la vallée. Les huit poses retrouvent désormais **1 940 secteurs de cimes** et les mêmes effectifs pour les autres familles. Avec `--balayage --brins`, les 213 vérifications des portées réussissent. Les commandes `--vol-exterieur` et `--controle --marche --secteurs` en valident respectivement 88 et 255. Ces essais utilisent le profil Équilibré sans rendu graphique.

### Comparaison du balayage du relief

Question posée avant l’essai GOLD-R&D. Peut-on réduire le coût à portée illimitée de plus de 20 % au 95ᵉ percentile, conserver le trajet à 750 m et obtenir les mêmes tuiles et indices qu’un parcours exhaustif ? Le premier balayage borné autour de la caméra échouait sur 24 des 99 cas, en particulier en vue extérieure. La correction borne la grille réelle. En Sans limite, une fois tout le disque chargé, seuls les voisinages ancien et nouveau susceptibles de changer de finesse sont revisités.

Deux passages avant et deux après en alternance, chacun avec trois cycles 750 m, Sans limite, retour à 750 m. Profil Équilibré, plein détail selon le profil. L’œil parcourt 41 positions de Z = 0 à 320 m et retour par 16 m, X = 0, Y = 2,1 m, pied fixe. Le chronomètre mesure le fil principal pour le relief seul, hors dessin et hors modules régionaux. Valeurs en millisecondes.

| Mesure | Avant | Après |
|---|---:|---:|
| Médiane des 95ᵉ percentiles à 750 m, 12 trajets | 0,231 | 0,197 |
| Médiane des 95ᵉ percentiles en Sans limite, 6 trajets | 5,413 | 0,370 |
| Pointe en Sans limite | 6,897 | 0,697 |
| Médiane des activations de la portée illimitée | 35,537 | 31,080 |
| Retour à 750 m, coût maximal de la réapplication | 3,067 | 2,632 |

La portée illimitée engageait 3 206 tuiles et 519 nappes. Le retour retrouvait les 108 tuiles et aucune nappe du cadrage initial. La cible de 60 ms pour la première activation a tenu dans cette série. La cible de 33,33 ms à chaud a tenu dans les deux passages optimisés. Une relance ultérieure a atteint 33,793 ms à chaud. Le gain de balayage ne garantit donc pas un changement de portée en une image.

### Retour du village

Trois sorties et rappels forcés en Équilibré ont libéré **19,23 à 19,54 Mo** selon le compteur de mémoire statique de Godot. Le retrait a pris au maximum 2,545 ms par étape sur ces trois cycles. Le rappel immédiat du hameau seul a pris **70,6 à 86,0 ms**. Le voyage simulé en casque a atteint 90,8 ms. Le parcours synthétique de retour, avec 31 positions de vol à 520 m/s puis 101 positions autour de l’entrée de la physique, a donné 3,006 ms au 95ᵉ percentile et une pointe de 7,409 ms. Un lot indivisible peut dépasser le budget visé de 1,2 ms sur écran et 0,85 ms en casque. Les appels sans transition sont inclus dans le percentile. Ces relevés excluent les lectures du couvert, les voisins et le rendu. Le compteur statique ne mesure ni la mémoire vidéo ni la mémoire physique totale.

### Coût du trajet à pied

Le premier raccord atteint 386,64 m du centre. Le contrôle `--controle --premier-raccord --traversee=ouest`, en Équilibré à 30 images simulées par seconde, ajoute l’aller-retour vers la Cité et franchit les deux seuils de retrait. Sur une copie instrumentée, le temps cumulé du gestionnaire se répartit ainsi, hors rendu.

| Opération | Distance au début | Images de travail | Durée cumulée | Étape la plus lente |
|---|---:|---:|---:|---:|
| Retrait des collisions | 510,15 m | 4 | 4,70 ms | 1,23 ms |
| Retrait du décor | 1 690,17 m | 5 | 6,73 ms | 1,66 ms |
| Retour du décor | 1 589,85 m | 27 | 44,52 ms | 3,22 ms |
| Retour des collisions | 424,91 m | 28 | 43,09 ms | 7,46 ms |

Sur le [trajet à pied](../../jeu/marche.gd), une [requête physique](https://docs.godotengine.org/en/stable/classes/class_physicsdirectspacestate3d.html#class-physicsdirectspacestate3d-method-intersect-shape) réservée à la couche des perrons évite les essais de franchissement en leur absence. La boîte de 3 × 4 × 3 m a retrouvé les 954 contacts du témoin parmi 2 160 essais sur 30 perrons. Sur quatre passages alternés, témoin puis correction puis correction puis témoin, le 95ᵉ percentile médian des intervalles du premier raccord est passé de 6,55 à 4,40 ms à l’aller, de 4,07 à 3,07 ms au retour. Les 7 411 positions horizontales correspondent. Sur les 639 derniers mètres vers la Cité, il est passé de 1,97 à 2,06 ms à l’aller et de 2,11 à 1,79 ms au retour. Des pauses de 200 à 280 ms vues près de la Cité pendant le trajet complet n’ont pas été reproduites sur ce tronçon isolé. Ces essais CPU ne suffisent pas à établir leur cause.

### Fontaines après la sortie du village

Les [bassins de Tolbana](../../jeu/rendu/fontaine.gd) partagent les [ressources](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html) du modèle. Chaque réplique possède ses propres jets et son propre [compteur de gouttes visibles](https://docs.godotengine.org/en/stable/classes/class_multimesh.html#class-multimesh-property-visible-instance-count). Une première version du bâtiment copiait les enfants de la fontaine du village après leur retrait, ce qui privait les deux bassins de leurs jets.

Un essai hors rendu a suivi l’arrivée par le plan et, lors d’un second trajet, les 293,4 derniers mètres du col à pied. Après libération de la scène d’Horunka, chaque bassin présentait 184 gouttes en Équilibré et 96 après changement de profil. Le plein détail réglé à 250 m a étendu les jets de 184 à 254 m. Les 108 contrôles incluent le rétablissement du profil et le retour au village. La vérification porte sur les nœuds, les limites et le cadrage de la caméra.

### Vue lointaine

Une comparaison hors écran du cadrage `eaux` de la [série du plateau](../../outils/plateau/vues.json), à 1 440 × 810 et 68°, profil Équilibré, Forward+, GTX 1070, a montré une coupe anguleuse de l’eau à 750 m. Le fondu commun du sol et des rives l’a supprimée. Les vérifications ont aussi porté sur le soir, le vrai rebord, l’approche du bois à pied, la portée minimale et la visibilité Sans limite avec les relais de l’Équilibré. Ces images fixes précèdent les dernières plantations et les dernières retouches de l’eau.

### Survol du disque en Équilibré

**Sans limite** conserve les secteurs du plateau actif dans la vue, même lorsque la caméra dépasse le repère interne de 32 768 m. Pour repérer les secteurs à charger, [le calcul](../../jeu/rendu/portees.gd) borne le rayon horizontal à 18,5 km et l’altitude à ±18,5 km. À ces distances, même le point le plus proche du disque dépasse le dernier cran manuel de 12 km. Le point le plus éloigné reste dans la plage interne. Les coordonnées de la caméra, du marcheur et des volumes restent réelles. La brume s’allège aussi pour une vue latérale depuis l’extérieur, entre 14 et 22,5 km du centre.

Le test `--vol-exterieur` couvre huit poses, dont les deux côtés du seuil de 18,5 km, un survol à 40 km, le revers du plateau et une diagonale de plus de 70 km. Il attend les lectures en arrière-plan, vérifie le nombre de secteurs et les obstacles à Horunka, puis revient au sol. La commande **G** a refusé la pose hors disque et au milieu du lac, puis l’a acceptée sur la place depuis 40 km de hauteur. En image, la vue à 40 km et une diagonale d’environ 60 km montrent encore le disque, la Cité et les grands lacs. À cette distance, les bâtiments isolés occupent souvent moins d’un pixel.

Pour contrôler l’implantation générale sans activer Max, choisir **Équilibré**, puis uniquement **Visibilité → Sans limite**. Garder **Plein détail → Selon le profil**. Le [comparateur](../../outils/horunka/comparer.gd) accepte aussi les distances en mètres. `--plein-detail=horizon` étendrait le plein détail jusqu’à la visibilité choisie.

Après [installation du banc de mesures](../../PROJECT_TOOLKIT.md#scènes-3d), cette commande PowerShell produit une image puis une série chronométrée. Chaque sortie prend un dossier neuf hors projet.

```powershell
$lot = Join-Path $env:TEMP ("plateau-disque-" + [guid]::NewGuid().ToString("N"))
$banc = (Resolve-Path outils/horunka/comparer.gd).Path
$serie = (Resolve-Path outils/plateau/vues.json).Path
foreach ($images in 0,76) {
    & $godot --path jeu --rendering-method forward_plus --windowed --xr-mode off `
        --disable-vsync --resolution 1920x1080 --audio-driver Dummy --script $banc -- `
        --profils=2 --fov=68 --visibilite=sans-limite --plein-detail=profil `
        --stabilisation=900 --vues=disque "--images=$images" "--sortie=$lot-$images" "--serie=$serie"
}
```

Le 27 décembre 2026 à 8,9 km de hauteur, deux versions de travail ont chargé 3 206 tuiles dont 519 humides, 2 017 secteurs plantés et 1 696 secteurs bâtis. Les files de ces secteurs étaient vides après 900 images de stabilisation. La vue de 1 920 × 1 080 à 68° fait tenir les 10 km du disque sur environ 900 pixels. La deuxième version rend lisibles l’enceinte et les anneaux de la Cité, les lacs et les grandes masses boisées. Les cimes et les toits restent ponctuels à cette échelle.

| État de travail, GTX 1070, Forward+ | Images/s | 95ᵉ percentile | GPU médian | Appels | Primitives | Mémoire vidéo Godot |
|---|---:|---:|---:|---:|---:|---:|
| Avant allègement de la brume | 21,6 | 48,37 ms | 45,77 ms | 9 055 | 26,57 M | 1 187,1 Mio |
| Brume allégée, îlots abaissés et première ceinture de 112 pans | 18,4 | 56,63 ms | 54,22 ms | 8 908 | 26,38 M | 1 190,5 Mio |

Une série de 76 images par état, géométrie différente entre les deux séries. Ces relevés donnent un ordre de grandeur du coût de la vue d’ensemble. Ils ne permettent pas d’isoler le coût de la brume ni de conclure sur la promenade à pied. La dispersion des luminosités du disque intérieur augmente de 6,45 à 17,72 sur 255. Mesure sur les pixels d’un rayon de 437 pixels autour de (960, 548), écart type de 0,2126 R + 0,7152 V + 0,0722 B dans le PNG.

### Fonds des lacs vus de loin

Le [générateur des eaux](../../outils/plateau/eaux.py) désigne dans `plein_lac` les tuiles dont les 4 225 sommets ont une surface d’eau de cote constante et au moins 2 m de fond. La version avec le viaduc oriental en comptait **172 sur 519**. Les trois binaires de hauteur, d’eau et de matière sont restés identiques octet pour octet après ajout de l’index. Une régénération du relief recalcule ce dernier.

Au-delà de 1 225 m, hors de la zone de plein détail, [le relief](../../jeu/plateau/plateau.gd) et l’eau de ces seules tuiles utilisent ensemble la grille lointaine de 408 triangles au lieu de 8 192 par surface. Les [indices du maillage](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/arraymesh.html) conservent les 256 sommets du périmètre, espacés de 2,5 m. Rives, chenaux et petits fonds restent à la maille fine. L’absence de l’index conserve partout l’ancienne finesse de l’eau.

L’aller-retour de 1 200 m par sens face aux lacs part de (4 928, 51, −333) et progresse de 16 m vers l’est. Il a déclenché 146 changements de maille en 151 positions, sans déplacer les appuis ni ouvrir de joint. Les contrôles portent sur l’orientation et l’aire de chaque triangle, les deux sens de chaque arête intérieure et la concordance des sommets de bord. Sur quatre passages par variante hors dessin, la médiane des 95ᵉ percentiles du balayage seul était de 0,468 ms en grille fine et 0,464 ms en grille allégée. Une passe isolée a atteint 11,832 ms en pointe.

Pour tester le coût graphique, reprendre les réglages de la vue du disque ci-dessus et, sur une copie de travail, comparer l’index au même fichier avec une liste `plein_lac` vide. La seconde pose regarde de (2 734, 310, −512) vers (4 200, 7, −545), hauteurs relatives au sol. Le banc local a alterné les deux variantes A, B, B, A puis B, A, A, B, avec 900 images de chauffe au premier cadrage et 55 par changement. Chaque ligne donne la médiane de quatre séries de 76 images, à portée égale, sur la GTX 1070. Les cimes lointaines de cette version avaient 36 triangles.

| Vue | Grille du lac | Primitives | Appels | Images/s | 95ᵉ percentile | GPU médian |
|---|---|---:|---:|---:|---:|---:|
| Disque | Fine | 26 432 451 | 9 049 | 17,75 | 59,89 ms | 55,48 ms |
| Disque | Allégée | 23 754 755 | 9 050 | 18,45 | 57,70 ms | 53,63 ms |
| Oblique | Fine | 11 326 700 | 815 | 45,1 | 24,03 ms | 21,85 ms |
| Oblique | Allégée | 8 851 388 | 818 | 49,2 | 21,33 ms | 20,03 ms |

La mémoire vidéo indiquée par Godot est restée à 1 217,5 Mio pour le disque et 1 213,4 Mio pour l’oblique. Sur les captures de contrôle avec vent nul, l’écart maximal par canal est de 1 sur 255 dans la zone de raccord du lac proche, de X = 890 à 986 et Y = 528 à 560. Il atteint 3 sur 255 dans toute la vue oblique sous la ligne 419. Le mouvement des nuages empêche de comparer le ciel pixel par pixel.

### Silhouettes des arbres en vol

Une seconde comparaison reprend les 172 profondeurs allégées, les 26 ouvrages et les 519 tuiles d’eau du terrain de référence. Elle isole le passage de **36 à 10 triangles par cime** quand toute la maille dépasse le plein détail de 2 km. Le [lecteur des plantations](../../jeu/plateau/flore.gd) ménage 94 m de battement pour les demi-tours. Un contrôle hors rendu sur les 1 939 secteurs a vérifié le retour au même maillage, les bornes, le compteur et la conservation des matrices et couleurs. Les 425 914 arbres de ce témoin passent de 15 332 904 à 4 259 140 triangles de cimes dans la vue complète.

Protocole identique aux lacs, grille allégée dans les deux cas. À l’issue du chargement, l’adaptateur d’essai rappelle `_changer_cimes` pour chaque maille du niveau `CIME`, avec le centre de la maille pour le témoin et la position réelle pour le relais. Les deux ordres ont chacun repris le disque puis la vue oblique, avec 165 images de stabilisation au changement de cadrage. Les 16 séries ont démarré sans secteur en attente. Comparer les lignes de chaque paire, les conditions de charge de la machine ont varié depuis le relevé précédent.

| Vue | Cime | Primitives | Appels | Images/s | 95ᵉ percentile | GPU médian |
|---|---|---:|---:|---:|---:|---:|
| Disque | 36 triangles | 23 754 755 | 9 050 | 18,85 | 56,14 ms | 52,71 ms |
| Disque | 10 triangles au loin | 12 680 991 | 9 050 | 32,40 | 33,65 ms | 30,56 ms |
| Oblique | 36 triangles | 8 851 388 | 818 | 49,50 | 21,73 ms | 19,94 ms |
| Oblique | 10 triangles au loin | 6 237 478 | 818 | 65,15 | 16,22 ms | 15,12 ms |

La mémoire vidéo indiquée par Godot est restée à 1 217,5 Mio. Le 95ᵉ percentile dépasse encore légèrement les 33,33 ms sur la vue du disque. Ces vues faiblement animées ne préjugent pas de la cadence pendant un déplacement rapide.

Le changement laisse la silhouette des massifs lisible. Sur le disque intérieur, la luminosité moyenne descend de 156,85 à 155,97 sur 255. Les cimes paraissent un peu plus ouvertes de biais. L’écart moyen absolu par canal est de 2,10 sur 255 dans la bande des massifs de la vue oblique (lignes 420 à 594) et de 0,28 sur 255 à la ligne d’horizon de la vue `rive` (lignes 470 à 511). Le premier plan du quai reste visuellement identique. Les contrôles portent sur le profil Équilibré à 68°, vent coupé pour les captures. Les mesures de cadence rétablissent le vent du profil.

### Brins à grande distance

Les [grandes mailles des prés](../../jeu/plateau/flore.gd) entrent en jeu à partir de 90 m de plein détail manuel. Leurs côtés mesurent 48 m, puis 96 m à partir de 400 m de détail. Les cinq profils en automatique conservent leurs mailles de 8, 12 et 24 m. Les quatre motifs de la strate fine restent partagés.

Pour écarter une maille, il faut que le [programme des brins](../../jeu/plateau/flore_brins.gdshader) rabatte déjà tous ses sommets. La lecture de la [région de l’image](https://docs.godotengine.org/en/stable/classes/class_image.html#class-image-method-get-region) inclut les quatre voisins du filtre linéaire et 30 cm par bord pour un décalage de 26,35 cm au maximum. Une composante identique du masque doit suffire partout. Les franges mixtes gardent tous leurs brins. Sur les mailles conservées, les [boîtes de visibilité](https://docs.godotengine.org/en/stable/classes/class_geometryinstance3d.html#class-geometryinstance3d-property-custom-aabb) suivent les extrema du relief, avec 3 m sur les côtés, 2 m sous terre et 8 m en hauteur pour les tiges, le vent et le pas. Chaque vue et les ombres gardent leur propre sélection.

Ajouter `--brins` à la commande du contrôle des portées. En Équilibré, le test règle le module des prés à 250 puis 1 500 m de détail. Il pose et restitue une maille à la fois sur tout le disque. Les 43 156 cas couvrent les masques, la position des échantillons, les bornes verticales et le partage intact des motifs.

| Côté | Mailles testées | Mailles entièrement vides | Mottes candidates du témoin | Mottes restantes |
|---|---:|---:|---:|---:|
| 48 m | 34 435 | 2 826 | 371 898 000 | 341 377 200 |
| 96 m | 8 721 | 635 | 376 747 200 | 349 315 200 |

Le contrôle chronométré a alterné les deux versions de `_poser` dans le même processus hors rendu sur les ressources de la vallée et du tilleul. Pour le côté de 96 m, deux passages témoins encadrent deux passages modifiés. Le 95ᵉ percentile médian par pose passe de 75,5 à 72 µs. Pour 48 m, l’ordre inverse donne 76,5 puis 66 µs. La pointe de la série modifiée atteint 24,79 ms. La lecture initiale texel par texel avait porté le 95ᵉ percentile à 262 µs sur 96 m. La version retenue lit les octets du seul niveau zéro, sans copier la carte entière.

Pour séparer l’effet des masques de celui de l’orientation, une simulation des [six plans de la caméra](https://docs.godotengine.org/en/stable/classes/class_camera3d.html#class-camera3d-method-get-frustum) à 68° et au format 16/9 a repris les 54 [cadrages du plateau](../../outils/plateau/vues.json), puis une plongée sur la plaine et une vue oblique du parvis. Pour les mailles de 96 m, 119 983 intersections cumulées passent à 110 404 après retrait des zones vides puis 110 169 après ajustement des volumes. La plongée passe de 20 à 6 mailles. Dans la vue de la prairie, la marge latérale plus large en conserve trois de plus que le seul retrait des zones vides. Les mailles mixtes et les objets cachés derrière un relief restent candidats.

Ces totaux de mottes décrivent un balayage du disque avant cadrage. Ils donnent un ordre de grandeur du **risque de saturation**. Même après retrait des mailles vides, les modèles fins de 96 m représentent près de 177 milliards de triangles potentiels avant sélection par la caméra. Le même décompte dans Horunka donne 1 176 lots d’herbes, 105 de céréales et 542 groupes de détails de bâtiments. Un essai logique de portée ouverte à plus de 70 km a confirmé la conservation de ces lots puis le retour aux ressources mobiles et aux relais du profil. Aucune cadence de jeu ne se déduit de ces quantités.

### Dalle du deuxième plateau

La sous-face reste un décor du premier. [La grille mobile](../../jeu/plateau/dalle.gd) et ses 256 intervalles conviennent au profil et aux demandes de plein détail jusqu’à 192 m. Au-delà, les carrés de 576 m proches ont des intervalles de 3 m et partagent leurs sommets de bord avec le réseau lointain tous les 36 m. Le même relief se prolonge sur le disque jusqu’au plein détail demandé et s’estompe dans les mailles de transition. Au retour au profil, le jeu libère les plaques. [Couverture et contrôle des limites](../plateau/essais.md#portée-de-la-voûte).

### Lire les mesures avec les deux distances

La [mesure sur écran](../../jeu/controle.gd) indique séparément la visibilité et le plein détail dans `promenade.txt`. Avec Max, le texte reprend **Sans limite** et **Jusqu’à l’horizon**. L’objet `portees` du résultat JSON contient aussi les valeurs brutes, les drapeaux et la distance effective. Un ancien tirage du rapport indiquait la valeur de garde de 32 768 m et omettait la portée de plein détail. Dans les données numériques, regarder `sans_limite` avant d’interpréter les mètres.

Sur le poste destiné aux hautes qualités, comparer d’abord Équilibré et Ultra en suivant les [consignes du témoin](../horunka/comparaison.md#comparer-deux-pc-depuis-la-distribution). Pour mesurer le profil Max sur les quatre mêmes trajets, lancer `Options\Mesure-Max.cmd` dans le dossier décompressé de la version 0.3.4. Max demande la totalité du plateau au meilleur niveau de détail. Prévoir une charge de démarrage et de mémoire très élevée. Le mode de mesure laisse les réglages enregistrés intacts. Dans PowerShell, la commande équivalente est la suivante.

```powershell
& .\Aincrad.exe --rendering-method forward_plus --xr-mode off --disable-vsync --windowed `
    --resolution 1920x1080 --audio-driver Dummy -- --controle --mesure=5 --ouvrir-rapport
```

Le test des options du 28 décembre 2026 a réussi 144 vérifications, dont les trois présentations du rapport pour Équilibré, Max et un réglage manuel borné par la visibilité. Le contrôle utilise les données de profil sans charger la scène Max.

### Ce qui reste à éprouver

Sur le PC retenu pour les hautes qualités, figer la version, les poses, la lumière, la résolution et les budgets avant l’essai. Conserver Ultra comme témoin. Rejouer les combinaisons du tableau en ne changeant qu’un curseur à la fois. Suivre un arbre, une fenêtre et un morceau de terrain à l’aller et au retour, puis un repère dégagé au-delà de 6 480 m. Vérifier après redémarrage, demi-tour, vol et retour au sol. Relever les silhouettes remplacées tardivement, tout effacement prématuré, les ressources effectivement utilisées et les ruptures dans les matières. Mesurer séparément la mémoire vidéo, la mémoire système, les temps d’image et les pointes de chargement. Répéter en casque physique. Les essais de configuration de Max n’établissent ni sa qualité à l’image ni sa fluidité.

## Comparaison documentaire · organisation des biomes

[Retour de production Echoes, Stefan Loser](https://stefan-loser.de/unanounced-project/) : peinture du biome sur le relief, placement contextuel des objets de décor selon plusieurs couches, et validations spécifiques aux distances, niveaux de détail, collisions et matériaux. Ce témoignage ouvre une **piste**, pas une solution testée ici : dissocier toute future méthode de peuplements répétables de la topologie documentaire, conserver les points remarquables et les passages, et comparer densité, transitions et visibilité sur les mêmes trajets en fixant caméra et lumière. Évaluer les coûts propres au moteur du projet et ne pas transposer les chiffres ou les outils UE5 (aucun fourni). Aucune modification du réglage Max, du terrain, des assets ou du code. [Contexte et limites](../sources/echoes.md#production-des-décors--retour-du-responsable-technique-artistique).
