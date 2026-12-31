# AIR1 — génération paramétrique native Godot CPU (prototype GOLD-R&D)

**Prototype isolé, non déployé.** La maison témoin E00016 est une vraie banque native de 121 lots, pas une réduction en cubes. Le résultat ci-dessous qualifie le replay de géométrie et du plan, pas le shader réel, l'expérience visuelle, le franchissement E ou la sauvegarde dans le jeu. Aucun registre de maisons validées ni moteur partagé n'est modifié. Le [cache de fabrication Blender](CACHE_INTERIEUR_RECETTE.md) et les packs de distribution restent deux possibilités distinctes et complémentaires.

## Hypothèse et méthode

Exécuter des commandes métriques déterministes du pipeline `Lot`, avec primitives, profils tournés et répétitions de pavage, dans **Godot GDScript CPU**. Ne pas importer de GLB au runtime joueur et ne pas imposer Blender, réseau ou service tiers. Fabriquer l'artefact de recette chez un auteur de confiance avec les modules natifs qualifiés ; la comparaison de parité utilise une banque GLB indépendante comme référence. La recette contient des paramètres, orientations et séries, pas un dump de sommets GLB. Les directes `face` de détails originaux gardent leurs points d'origine (primitives explicites) ; le travail supplémentaire consiste à porter plus de familles haut niveau. Une correction de base d'éclairage peut stocker de petits vecteurs résiduels par coin de triangle ; elle ne stocke pas de positions. Elle est liée aux triangulations et ne peut pas être réemployée après changement de géométrie sans contrôle.

Critères annoncés et contrôlés sur **chaque lot** : positions à 10⁻⁵ m, UV0 à 10⁻⁵, UV2 à 10⁻⁶, couleurs au pas 8-bit de Godot (+10⁻⁶), normales à 10⁻⁴, tangentes à 10⁻³. Triangles orientés et multiplicité exactement égaux après cartographie des positions de référence, champs du plan exacts et mêmes matrices d'instances, Appuis exact, rayons physiques à 0,1 mm. Le hash de triangles n'est pas le SHA des octets GLB ; la géométrie reconstruite est une ressource ArrayMesh en mémoire. La cible de temps et mémoire est mesurée, non imposée aux dépens des formes.

## Évolution sur la maison E00016, source native vérifiée

Aincrad ddc478c0d4fb409b392c7598abfa3a6f52fedf3b, mobilier métrique 6519bd887d5da822d2a53f96c4052f7e03a6b089, lanceur/index 86b7f9c4270f076189b76af9acfd301ff741ba55. GLB témoin E00016 `405561979cd3b4a31cc115ed31b4e1aaf073e807c672bbba31cf4714a3dab830`, 25 074 188 B ; plan `3ead0e3aedbc4d619245a0fd18878f8adcd30fe9278a6f339d030ff247ddf0a3`. Blender 4.3.2 cloud CPU 2 fils (auteur), Godot 4.8 headless (consommateur, aucun GPU).

| Étape | Taille comprimée | Résultat et limitation |
|---|---:|---|
| Appuis complet + établi structuré, commande partielle | 17 301 B | 4 580 tris et collision ; diagnostic préliminaire, pas la maison |
| 121 lots, capture primitive | 2 469 960 B | 118/121 triangles ; limites tie-break grain bois ; ~523 MB RSS |
| Orientation native des trois axes du bois | 2 474 728 B | 121/121 triangles/UV ; normale/tangente encore en écart |
| `retombe` (plis, ourlets, cordes, glands) + `pavage` | 975 476 B | mêmes 121 lots/UV et rayons ; pas de réduction de détail |
| + `tour` (profils tournés, lanternes, anneaux, garde-corps) | 342 649 B | mêmes 257 856 triangles et matériaux ; génération ~1,99 s |
| Résidus éclairage exacts (normales GLB brutes et tangentes Godot) | 563 428 B | tous critères numériques passent |
| AIR1 streaming, alias de 34 lots strictement identiques | **626 423 B** | 87 ressources pour 121 lots, toutes parités ; 97,50 % de réduction par rapport au GLB |

Le choix de grain natif pour sections égales est capturé comme trois booléens par boîte, et les couleurs de pavage comme indices de palette + facteur + bits de grain. Les plis des rideaux restent à 24 × 14 subdivisions par rideau ; les profils tournés gardent tous anneaux, normales lissées et tessellations. L'alias est SHA-256 de toute la commande (incluant triangulation et corrections), pas une fusion selon couleur approximative. 34 alias de géométrie exacte de fenêtres, déjà identiques dans la banque native. Le décor propre à chaque lot n'est pas tronqué. 21 700 normales et 20 366 tangentes résiduelles sur 504 624 sommets (0 ambiguïté dans correspondance des coins), les autres sont recalculées. Le type UV2.x, UV2.y (verre/secteur), UV0 et couleur suivent la convention atlas du moteur. L'ArrayMesh ne remplace pas le shader `p.surface`; le banc utilise seulement un matériau neutre à couleurs de sommet.

## Résultat AIR1 final

- SHA-256 conteneur `4fc2ead200c7ea2f84f8a9b93ed22a0689d0865a331ff738966236e921214b76`, 626 423 B, en-tête 52 462 B, bloc décompressé maximum 1 040 753 B. Plan et 120 transformations d'instances identiques; 121 lots et 257 856 triangles orientés tous égaux (69 lots positions bit-identiques, le reste à ≤4,77×10⁻⁷ m). Appuis 3 812 tris, hash coordonnées de référence `3b5e313e7489d9918ebeb6e38d10255b8bcd4dd925c33376b90f1a77f1df37d1` exact.
- 121/121 seuils, max UV0 1,5455×10⁻⁶, UV2 4,769×10⁻⁷, couleur égale après quantification native, normale 7,495×10⁻⁵, tangente 2,595×10⁻⁴. [Détail par lot, empreintes orientées et maxima](../tests/recette_air_001/parity-e00016.json).
- 86/86 rayons Appuis (stations + volées), collisions double-face des deux côtés, positions touchées exactement égales. Le premier banc avec import Godot par défaut compressé avait jusqu'à 0,100076 mm d'écart (3 au-dessus de 0,1 mm) ; sans compression, la parité est exacte. Double-face correspond au moteur actuel `_coque`; le témoin unilatéral avait 34 absences de touche identiques. Ne pas modifier le moteur ou ses options d'import par déduction ; préciser ces deux conditions de comparaison.
- Froid isolé : 1,346 s génération/assemblage total, décodage 158 ms, maillage 1 023 ms, assemblage 10 ms ; temps processus 1,722 s; RSS max 135 528 KiB (~132 MiB). Mémoire interne moteur après génération 61,9 MB, avant 46,2 MB, pic 96,8 MB. Réassemblage chaud avec banque déjà en mémoire 0,832 ms, sans recalcul. Deuxième replay complet avec comparaison : total génération 1,276 s. Le moteur headless n'alloue pas les vraies ressources GPU ; aucune extrapolation de VRAM, de FPS, ni de taille de l'ensemble des 19 745 maisons à partir d'un seul témoin. Les valeurs sont des mesures unitaires, non un benchmark statistique.
- 6 négatifs PASS : troncature, mutation d'un octet d'un bloc, alias absent, plages qui se chevauchent, décompression annoncée au-delà de la limite, magic invalide. Les artefacts sont locaux et statiques ; pas de chargement de code depuis recette, pas de réseau.

## Conteneur AIR1 et sécurité

Magic ASCII `AIR1`, en-tête JSON canonique UTF-8 précédé de sa longueur uint32 little endian ; `plan_fields` est le plan natif intégral, `aliases` lie chaque nom de lot à une forme SHA-256, `entries` liste `offset` relatif au payload, longueur compressée/décompressée, SHA bloc gzip. Chaque bloc indépendant redonne des commandes en JSON ; SHA forme est vérifié après décompression bornée. Le lecteur valide les plages avant ouverture des formes, borne nombre de lots et longueur des blocs, puis matérialise les ressources par lot et libère son JSON. Une forme identique se construit une seule fois. La manifest et l'empreinte globale restent à vérifier contre un index de confiance au point d'intégration ; le format n'est pas une signature/autorisant une recette tierce. Ne jamais utiliser un artefact non approuvé. Pas de garantie de fuzzing exhaustif. Les résidus éclairage valident des attributs de la même géométrie, pas un assemblage arbitraire ; toute modification de recette/version exige revalidation.

## Reproduction (checkout qualifié)

- Source GDScript [`recette_compacte_001.gd`](recette_compacte_001.gd), auteur générique [`capturer_recette_air_001.py`](capturer_recette_air_001.py), correction coin [`corriger_base_coin.py`](corriger_base_coin.py), emballage [`pack_recette_stream.py`](pack_recette_stream.py), comparaison [`comparer_banques_cpu.py`](comparer_banques_cpu.py). Le témoin [capture E00016 explicite](../tests/recette_air_001/capturer_e00016_temoin.py) conserve les mêmes entrées et métadonnées originales.
- Avec la recette AIR témoin disponible, rejouer dans un répertoire neuf hors repo :

```bash
python outils/tests/recette_air_001/run_benchmark.py \
  --godot godot \
  --air outils/tests/recette_air_001/e16_complete_recipe.air \
  --glb jeu/art/interieurs_001/e00016.glb \
  --plan jeu/monde/interieurs_001_additions/e00016.json \
  --work-parent QA_HORS_REPO
```

Le runner copie uniquement les entrées dans un microprojet temporaire, exécute Godot headless, active l'import sans compression dans cette **copie**, compare les arrays binaires complets et teste les 6 négatifs. Le premier rejeu neuf a révélé que modifier le fichier `.import` seul laissait un `.godot` comprimé en cache (10 rayons au-delà de 0,1 mm). Le runner reconstruit donc uniquement son propre `.godot` temporaire après avoir vérifié son emplacement ; le rejeu complet qui suit passe import, construction, poses, physique, arrays et six négatifs. Le comparateur Python requiert NumPy/SciPy. Le projet natif et la scène GLB ne sont ni édités ni importés au passage. L'option `--raw-gzip` permet le témoin monolithique avant production des résidus. Pour reconstruire le conteneur : lancer le capteur auteur via Blender avec `-- SORTIE SOURCE_REPO RECETTE_PY`, exécuter le témoin monolithique via Godot pour les dumps, produire les résidus `corriger_base_coin.py RAW_JSON DUMPS_GENERATED DUMPS_IMPORTED SORTIE_JSON --raw-glb GLB_REFERENCE`, et emballer avec `pack_recette_stream.py SORTIE_JSON SORTIE_AIR`. En phase de correction, le comparateur peut justement refuser des normales/tangentes avant résidus : garder les dumps et corriger, ne pas annoncer un PASS anticipé.

## Prochaine phase (pas dans cette branche)

Éprouver le contrat sur plusieurs maisons indépendantes (notamment E3, E4, 2 niveaux) et mesurer les écarts. Puis intégrer uniquement dans une branche expérimentale: fournisseur opt-in `preparer_entree(id)` avant fondu, comparaison hash/adresse/version de fragment, retour `Dictionary {nom: Mesh}` vers `interieurs_001.assembler` natif, shader `p.surface`, Appuis/backfaces, cache de banque, contrôle de transitions E, éclairages, reprise de sauvegarde et revue réelle des captures. Les fenêtres/panoramas et matériaux historiques doivent rester inchangés. Le pack PCK natif reste témoin comparatif ; erreur d'une recette doit bloquer l'entrée avant fondu, pas sélectionner silencieusement une autre maison. Pas de remplacement ni fusion main avant vérification en jeu complet et qualité réelle.
