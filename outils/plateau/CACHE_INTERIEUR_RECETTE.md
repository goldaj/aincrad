# Cache de fabrication native sur demande (prototype GOLD-R&D)

**Expérience hors jeu, non activée au runtime et ne valide aucune habitation.** Complément au [lanceur additif](EXPORT_INTERIEUR_ADDITIF.md) et aux packs de distribution étudiés séparément. 19 745 × 25 Mo représenterait près de 495 Go si toutes les maisons étaient aussi grandes que le témoin E00016 (extrapolation illustrative, pas mesure de l'ensemble). Plutôt que livrer tous les GLB d'un coup, générer/cache les ressources au besoin dans un **worker Blender contrôlé**, puis préparer les packs de jeu. Aucun appel réseau, téléchargement automatique, ou usage de Blender sur la machine du joueur n'est requis par le prototype; distribuer les packs en amont pour le joueur sans Blender.

## Hypothèse préenregistrée et expérience

Pour une recette de confiance et exactement les mêmes entrées, un calcul de banque à froid reproduit les GLB et JSON au bit près, incluant la géométrie Appuis et le plan physique. À chaud, l'entrée de cache se valide par empreintes sans recalcul; la modification des entrées change la clé. Un verrou exclut deux producteurs sur une même clé; une entrée corrompue est signalée, jamais écrasée automatiquement. La preuve porte sur la banque métré E00016, pas toutes les maisons, ni la capacité graphique ou la jouabilité.

Clé SHA-256 du manifeste canonique : empreintes de modules `.py` dans les trois familles `outils/plateau`, `outils/horunka`, `outils/atelier3d`; 6 atlas; index nécessaires s'ils sont présents; fichier Toolkit `scene_assets.py`; recette et blueprint explicites; empreinte du script cache, version complète Blender, OS/architecture et nombre de fils. C'est une invalidation conservatrice, une modification sans effet sur la scène peut aussi produire une nouvelle clé. Chaque clé possède un dossier indépendant et un verrou atomique. Publication locale atomique du dossier après commande réussie, contrôles géométriques natifs et vérification des fichiers; échec conserve le dossier partiel pour diagnostic. Aucun nettoyage automatique de données ou de fichiers utilisateur.

## Commande

```bash
python outils/plateau/cache_interieur_recette.py \
  --source . --toolkit PATH_AGENT_TOOLKIT \
  --recipe outils/plateau/interieur_e00016.py \
  --blueprint outils/plateau/e00016_blueprint.json \
  --cache PATH_CACHE_NEUF_HORS_GIT \
  --reference PATH_SORTIE_NATIVE_VERIFIEE \
  --cle e00016 --scene FilsIndigoE00016 --threads 2
```

La référence facultative doit être la sortie native contrôlée. Le script compare le GLB individuel, la banque principale, le plan intégral; empreintes additionnelles sur la géométrie (BIN, meshes, accessors, transformations, matériaux), les primitives `Appuis` (indices, positions), champs de collision du plan (`seuil`, `dehors`, `pieces`, `murs`, `piliers`, `volees`, `stations`, `series`). Il ne prétend pas comparer les banques `_series` lorsque présentes : cette expérience est limitée à une banque principale et devrait être étendue avant adoption sur d'autres recettes. Le manifeste contrôle cependant le SHA de toute banque effectivement produite. Aucune recette non approuvée ne doit être passée à Blender. Une future intégration au jeu devra séparer recette autorisée, artefacts signés, cache local, et distribution; ne jamais exécuter un script Python provenant d'une source inconnue.

## Mesure témoin E00016, Blender 4.3.2 cloud CPU, 2 fils

| Condition | Mesure |
|---|---:|
| Clé et hachage des entrées, froid | 0,504 s |
| Fabrication native à froid, deux bancs de sondes et surfaces | 6,457 s |
| Total froid, clé + cache + parité | 7,080 s |
| Clé et hachage des entrées, chaud | 0,446 s |
| Validation cache, chaud, hors calcul clé | 0,021 s |
| Total chaud, clé + validation + parité | 0,589 s |
| GLB natif exact | 25 074 188 B |
| Plan JSON exact | 24 635 B |
| Cache GLB + plan + source éditable | 28 141 057 B |

Clé `0a4de7cf738a00a1c4eab14d213d877441089931fdcc9cfe20d252456f6e1d72`. Déterminisme vérifié par GLB SHA `405561979cd3b4a31cc115ed31b4e1aaf073e807c672bbba31cf4714a3dab830`, JSON SHA `3ead0e3aedbc4d619245a0fd18878f8adcd30fe9278a6f339d030ff247ddf0a3`, empreinte géométrique `b09006493f8101d07c66ad5d57e3da6fc2ee6ef26f1d3ab2f6239e3d06e1589b`, empreinte Appuis `dc5f898c444d21e466450c1dfc354ed21f9e8273abade522b39a1c12557a6fff`. Les compteurs natifs (1377 portes, 300 volées, 121 lots, 123384 faces) restent identiques. La source `.blend` est éditable mais **non bit-identique** entre sauvegardes (métadonnées); le cache conserve et vérifie l'empreinte propre à sa sauvegarde. L'égalité du GLB et du JSON ne garantit ni la qualité in-game ni l'entrée E. Mesures unitaires non benchmark multi-machines ou clairance de 19k objets.

Le [test](../tests/test_cache_interieur_recette.py) exerce une entrée déjà compilée, ajoute un octet dans une **copie** du blueprint pour constater une clé différente, pose un verrou concurrent et refuse une seconde production, retourne une erreur sur un GLB modifié d'un seul octet dans une **copie** du cache. Les trois contrôles sont PASS, l'original n'a subi aucune modification. À automatiser avec d'autres recettes, configurations Blender du projet, et contrôle de toutes les banques secondaires avant utilisation permanente. Le cache reste hors Git, seuls code/tests/documentation entrent dans le dépôt. La distribution de packs à la demande (sans Blender côté joueur) et la génération paramétrique native Godot restent chantiers séparés et nécessitent une mesure de parité complète avant adoption.

## Contrôle complémentaire de diversité

`outils/tests/comparer_mobilier_triangles.py` compare des lots de mobilier GLB explicitement sélectionnés par expressions régulières. E4 contre E16 : 13 × 48 comparaisons, aucune identité exacte de signatures normalisées. Voir la fiche E16. Ce test ne prouve pas l’absence de ressemblances, ni la qualité graphique; il exclut les réemplois exacts dans les lots sélectionnés.


## Durcissement du worker (v1, compatible avec le format mais nouvelle clé de code)

Le worker rehache toutes les dépendances et la version Blender une seconde fois après la compilation, avant `cache-manifest.json` et le renommage définitif. Si les entrées ne correspondent plus à la clé initiale, aucun cache n'est publié : le dossier `.partial.*` reste uniquement témoin, jamais accepté comme une entrée. Ceci est une détection de changement durable pendant compilation, pas un instantané immuable du filesystem ni une protection contre modification-restauration furtive. Pour de vraies productions concurrentes, préférer une source révisée et non modifiée pendant le worker.

La référence optionnelle teste maintenant présence/absence de la banque secondaire `_series.glb` des deux côtés; si elle existe, SHA des octets, empreinte géométrique, empreinte appuis (qui peut être vide dans une banque décorative) doivent être identiques. La banque primaire exige toujours Appuis. Toute différence échoue, y compris banque secondaire absente d'un seul côté. La source `.blend` n'est pas exigée bit-identique, mais l'empreinte de sa propre sortie est conservée et vérifiée au chargement du cache; le GLB et JSON restent bit-identiques pour le témoin natif. Aucun gain qualité/graphique revendiqué.

Le cache doit être un dossier dédié hors des arbres Git, de la recette, du projet source et du Toolkit (ni ancêtre ni descendant). Ne pas utiliser le cache dans le checkout, ni racine de disque. Le test synthétique `python outils/tests/test_cache_surete.py -v` exerce le rejet de dossier dans Git, le post-rehash qui empêche la publication sous une clé périmée, et la parité secondaire présente/absente/corrompue.

### Verrou et récupération explicite

Une seconde production refuse la clé déjà verrouillée; ne pas relancer en boucle ni écraser l'entrée. Le producteur retire son verrou dans `finally`; un arrêt brutal peut toutefois laisser `KEY.lock`. Vérifier d'abord que le processus propriétaire n'est plus actif (PID/journaux ou coordination du worker), inspecter le dossier `.partial.*` sans le déplacer, vérifier que l'entrée finale est absente ou qu'elle valide son manifeste, puis retirer **uniquement ce verrou vide** avec le chemin absolu résolu dans le cache dédié. Si l'entrée finale est invalide, garder pour diagnostic et demander une nouvelle racine de cache isolée : pas de suppression automatique, de renommage vers une clé publiée ni d'écrasement. Une interruption survenue après publication ne doit pas faire reconstruire ni remplacer une entrée intègre. La collecte de données est volontairement externe à ce worker; aucun nettoyage global implicite.
