# La rive du jardin aux trois îlots

[Retour au plateau](README.md) · [Jardins de la Cité](terrain.md#quatorze-jardins-de-la-cité) · [Mesures](essais.md)

## Choix de la rive · 28 décembre 2026

Sur la promenade Windows 0.3.2, l’avenue passait par-dessus l’angle nord-ouest du bassin. Son masque avançait par cases de 2,50 m. De face, les pavés basculaient dans l’eau. En longeant la rive vers le pavillon, on voyait des dents et le marcheur finissait dans les hauts-fonds. Une petite poche d’eau demeurait isolée derrière la chaussée.

Le [relevé de l’épisode 1](../visuel/01.md#de-la-porte-au-bâtiment-à-coupoles) à **02 min 10 s – 02 min 12 s** et les entrées `bassin` et `pavillon` du [plan V2](../cartes/001-v2/donnees/reperes.csv) situent les observations tirées de l’animé. La plongée permet de retenir le rectangle d’eau, les trois masses plantées et le pavillon. La circulation et les détails de la rive ne s’y lisent pas. Cette reprise s’appuie sur le relevé existant. L’emplacement au sud, les dimensions, le détail des ponts et la margelle sont des interprétations du projet.

En arrivant de l’avenue, les dalles suivent le coude de la rue. Une frise d’émail à six pétales et deux filets de bronze séparent la promenade du chaperon de pierre claire. Les assises sous le chaperon se foncent près du clapot. Les rives plantées conservent une bande rase de mousse et de gravier derrière la frise. Les massettes et les iris restent sur leurs points d’implantation.

## Cotes à préserver

Le lieu conserve l’identifiant `bassin` de la carte. Toutes les valeurs suivantes sont en mètres dans le repère du jeu. X va vers l’est, Z vers le sud et Y indique la hauteur.

| Repère | Valeur ou passage |
|---|---|
| Bassin de [eaux.py](../../outils/plateau/eaux.py) | Centre (2 834, 3 842), emprise de 410 × 182, niveau moyen −1,285. Les grèves des îles de rayons 42, 24 et 28 restent libres. |
| Rive extérieure | X de 2 629 à 3 039, Z de 3 751 à 3 933. Au nord-ouest, le bord quitte la ligne droite pour suivre `rue-01` à 8,90 m vers le sud. Z atteint 3 779,84 à X = 2 703. Le raccord suit la même table de 256 cotes pour le plan, le sol et le reflet. |
| Coupe | Dessus du chaperon à −0,731 côté avenue, −0,993 dans la partie plantée, soit respectivement 55,4 et 29,2 cm au-dessus de l’eau. Table de pierre de 70,5 cm puis chanfrein et frise de 40 cm. Le raccord se prolonge sous l’ancien sol jusqu’à 8,50 m en retrait. |
| Passages | Les trois passerelles `Nenuphars1`, `Nenuphars2` et `Nenuphars3` de [ouvrages.py](../../outils/plateau/ouvrages.py) gardent leurs 3,80 m de largeur, leurs deux débouchés et leurs profils. Le dernier tablier traverse la rive est. Préserver le chemin `ilot`, l’accès au pavillon et le retour vers l’avenue. |

La [berge](../../jeu/plateau/berge_ilot.gd) et le [plateau](../../jeu/plateau/plateau.gd) utilisent les tampons de travail de l’étage. Au dos de la rue, 343 sommets de la poche coupée du bassin remontent à −0,965. La texture des régions suit le contour corrigé avant la génération de ses niveaux de détail. Elle sert également à la mini-carte et à la carte de voyage. Les binaires du relief, de l’eau, des régions et des plantations restent intacts.

Pour une révision du quartier, conserver le passage de `rue-01` et les trois accès. Toute modification du tracé demande de reprendre le raccord et d’examiner les plantations aux deux extrémités. La pierre reste fixe. Le vent agit sur le contact de l’eau avec le parement, le soir sur les reflets. La ligne humide, les pentes et l’espace dégagé autour des ponts restent disponibles pour une future reprise de la pluie ou des écoulements.

## Chargement et contacts

Un anneau continu évite des joints entre secteurs. La géométrie comporte 8 384 sommets et 15 600 triangles en une surface. Le sol physique emploie 5 200 triangles de couche 1. Les deux gabarits sont préparés au chargement du plateau. Les tableaux de construction totalisent 609 152 octets de coordonnées, attributs et indices avant traitement par le moteur. Cette somme ne mesure ni la mémoire du processus ni celle du GPU.

- Avec une portée finie, la distance de l’œil est mesurée en plan jusqu’au point le plus proche du rectangle qui englobe le raccord. Le [voile du plateau](../../jeu/rendu/air.gdshaderinc) devient opaque 45 m au-delà de l’horizon demandé. À l’approche du bassin, le jeu installe l’anneau avec une marge de 52 m sur cet horizon. En repartant, le jeu attend 93 m au-delà de l’horizon pour retirer l’instance. À 120 m de visibilité, les seuils sont donc de 172 m et 213 m. La visibilité sans limite conserve tout l’anneau. Le plein détail se transmet au [matériau](../../jeu/plateau/berge_ilot.gdshader).
- Les contacts dépendent séparément du marcheur. Le corps physique apparaît dans une marge de 62 m autour du bassin et se retire après 94 m. La caméra qui s’éloigne en vol laisse le sol en place sous le marcheur. Les gabarits restent réutilisables après le retrait des instances.
- Le centre du pied s’arrête en haut du mur à 4 cm en retrait du tracé de la rive et peut glisser le long de la courbe. Les abords du tablier oriental restent franchissables. **G** refuse la dépose dans le remblai et dans l’eau.

## Refaire le contrôle sur PC

La [construction d’un ArrayMesh](https://docs.godotengine.org/en/stable/tutorials/3d/procedural_geometry/arraymesh.html) a servi au choix des tableaux de sommets, des deux jeux de coordonnées et des indices. La [référence sur les matériaux spatiaux](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/spatial_shader.html) sert au passage en coordonnées du monde. Le [parement](../../jeu/plateau/berge_ilot.gdshader) et le [reflet](../../jeu/plateau/rives.gdshader) réutilisent le bruit et les couches de matières d’Horunka. Le décor ne requiert aucun nouvel apport extérieur.

Dans une [copie avec les ressources importées](fabrication.md), placer dans `$godot` le chemin de Godot 4.8 console. L’essai utilise des préférences temporaires et une cadence physique de 90 Hz.

```powershell
$controle = (Resolve-Path -LiteralPath 'outils\plateau\test_berge_ilot.gd').Path
& $godot --headless --path jeu --xr-mode off --audio-driver Dummy --fixed-fps 90 --script $controle
if ($LASTEXITCODE -ne 0) { throw 'Échec de la berge du jardin' }
```

Le [contrôle](../../outils/plateau/test_berge_ilot.gd) a réussi ses **26 vérifications** sur la copie de développement. Un premier essai avait calculé le nombre de pas à 60 Hz. Le passage à la cadence réelle du marcheur, 90 Hz, a permis de parcourir les longueurs prévues.

| Contrôle | Résultat |
|---|---|
| Sol de la promenade | Sur 7 044 rayons verticaux hors tabliers, aucun manque. On soustrait l’altitude donnée au jeu à la hauteur du premier sol physique rencontré. La différence va de −9,636 à +5,813 mm. Le maximum absolu de **9,64 mm** situe donc l’appui physique plus bas que le calcul, autour de (2 625, 3 779,985). Le seuil d’alerte du test est 29 mm. |
| Marche et traversées | Arrêt à sec puis glissement sur environ 92 m, variation verticale par pas de 1,65 mm au plus. Les trois tabliers se traversent dans les deux sens sans choc latéral ni perte d’appui. La plus forte variation verticale par pas y reste sous 4,55 mm. |
| Rive et carte | La nappe à sa cote moyenne couvre les sondes placées à 24 cm du bord dans le bassin. La couche d’eau de la carte est du bon côté à 2 m de part et d’autre du contour sur les quatre côtés. La poche à l’arrière reste sèche. |
| Vol et portée courte | Refus de la pose sous la margelle et dans l’eau, retour sur sa surface. Activation et retrait contrôlés à une visibilité de 120 m. |

Le [banc de prises](../horunka/comparaison.md) a repris les deux directions de marche, puis quatre vues du parement et de ses raccords. Godot 4.8, Forward+, profil Équilibré à 1 536 × 790, visibilité de 1 140 m, plein détail selon le profil, champ de 55°, soir à 1 et 60 images de stabilisation. La cible a reçu la même translation verticale que le regard. Les premières vues sur l’est ont montré les tiges à travers le dallage. La seconde passe vérifie leur retour sur sol planté. L’extension de ce traitement aux trois pieds du coin nord-ouest a été contrôlée sur les coordonnées du semis, hors des six vues.

Ces prises portent sur la copie de développement. Elles ne mesurent pas la cadence sur le PC du joueur. Les [contrôles sur l’assemblage Windows](essais.md#version-windows-034), l’avis du joueur et la vérification sur casque restent distincts.
