# Prérequis A/B/C natif réel et export (à exécuter après créneau QA)

Le témoin CPU isolé dans AIR1-PASSAGE-ECHELLE ne remplace ni une scène de jeu ni un exécutable. Ce protocole est préenregistré après le résultat du cache CPU mais avant toute observation GPU ou export dérivé.

## Identités et périmètre

A = GLB importée ; B = AIR1 direct ; C = cache natif .scn dérivé de la *même* recette AIR1. Ne pas comparer des révisions de maisons différentes, ne pas utiliser une variante du décor. E3/E4/E16 du manifeste air1-panel du pilote. Le CPU a déjà confirmé 183 lots, 468 376 triangles et 6 960 triangles Appuis pour le cache dérivé dans Godot Linux 4.8. Recompiler localement sous Godot Windows 4.8 build exact avant tout test C : ne pas faire passer le binaire cache Linux pour une preuve Windows.

Prendre une copie isolée du jeu et des profils de test du banc AIR1 (03cc27c5), GLBs et plans épinglés, un fichier dérivé par recette. Ne pas écrire dans le checkout utilisateur. Pour le hook expérimental C, garder le contrat existant :

1. interieurs_001.preparer_entree avant fondu vérifie plan, manifeste, recette source et dérivé (clé moteur/build/OS/compilateur, taille, SHA). Si cache absent, ne jamais créer la géométrie de synchronisation dans le fondu ; mesurer une préparation extérieure, reporter l'entrée ou replier A si disponible.
2. interieurs_001.charger_lieu fournit la banque de Mesh nommée identiquement, puis assembler, _coque, matériaux, ombres, appuis et caméra restent identiques. Ne pas charger un PackedScene arbitraire depuis un fichier non épinglé ; aucun script ou matériau externe dans le cache dérivé.
3. halte.retenir et reprendre_interieur utilisent l'identité du plan et de l'AIR source, **pas** l'empreinte du dérivé jetable. Le dérivé peut être évincé/reconstruit sans rendre la sauvegarde invalide ; une vraie nouvelle révision du plan/recette, en revanche, doit provoquer un refus explicite. Recette et cache contrôlés avant retour du joueur dans un local.

## Tests réels prévus

- Même maison, même séquence de vrais E au clavier, même seuil/vue extérieure et retour, chaque station, toutes les volées dans les deux sens, carte et niveaux. Échantillon de poses complet défini pour E3/E4 par verifier_air1_panel_native.gd ; E16 utilise le parcours externe documenté. Capturer positions, appuis/surface/capsule et test de chaque passage, mêmes identités de plan et caméra.
- Sauvegarder au dernier étage et relancer : A→A, B→B, C→C ; C dérivé effacé dans **cache test** puis reconstruire avant reprise ; B→C et C→B à recette/plan inchangés. Tester C absent/corrompu, mauvaise SHA du plan/recette/scène, autre version moteur, dépassement quota ; si GLB de repli absent, aucune transition destructrice. Écrire uniquement dans profil d'essai.
- Contrôler chaque lot (noms, indices, positions, normales, UV1/UV2, couleurs, tangentes, matériaux Uniform shader, textures référencées, transforms des séries) ; Appuis physiques, nombre de triangles et normals. Les tableaux peuvent avoir un ordre GLB différent ; comparer l'équivalence canonique déjà utilisée dans le banc AIR1, et l'égalité directe B/C. Mesurer provider froid et chaud, RAM RSS, mémoire Godot statique et GPU, délai de fondu et délai préchauffage séparés.
- Comparaison graphique A/B puis A/C puis B/C, mêmes deux répétitions par vue, aucun crop/alignement. Reprendre le protocole et seuils préenregistrés AIR1-PANEL-RUNTIME : moyenne RGB ≤0,5/255, p99 max RGB ≤3/255, >8/255 ≤0,5 % pixels. Shader TIME gelé au même instant, mêmes lumières, textures, uniforms, positions et FOV. Vérifier stabilité intra-mode et revue réelle ; un défaut perceptible bloque même si métriques passent. Rejouer sans gel après revue.
- Le store expérimental a une admission séquentielle. Avant mise en série, ajouter verrou de publication et quota, puis tests concurrence, interruption au milieu de génération, orphelins et nettoyage explicite des seuls dérivés de test ; aucune suppression des sources éditables.

## Export Windows réel (risques prioritaires)

Le preset actuel (03cc27c5) exporte all_resources, inclut monde/*.bin, monde/*.json, monde/interieurs_001_additions/*.json, interface/polices/*.txt ; script_export_mode=2, PCK séparé. Il n'inclut pas les .air via filtre explicite ; ne pas supposer que le transport AD01 ni les dérivés hors res:// sont automatiquement visibles dans le fichier PCK. Le binaire exporté ne doit pas nécessiter l'éditeur/importeur Godot, Python, Blender ni un accès réseau. AD01 est un **format de transport/préparation** ; si l'extraction actuelle Python doit faire partie du produit, nécessité d'un préinstallateur approuvé autonome (ou lecteur natif éprouvé), pas un Python supposé installé sur le PC joueur.

Sur un export *d'essai* de la copie isolée, pas de remplacement d'Aincrad.exe utilisé par Jason :

- Exécuter le témoin A avec seulement son .exe/.pck, vérifier le plan depuis res://, les GLB/PCK importées, le vrai E et un retour. Ne jamais utiliser --script externe pour prétendre tester l'export : ajouter si nécessaire une entrée de contrôle d'essai interne explicitement opt-in, non publiée en prod.
- B avec AD01 pré-extrait au répertoire user:// ou un répertoire absolu local déclaré, jamais contenu embarqué en écriture. C génère ou lit un .scn dans le cache local de test, vérifier ResourceLoader.load avec chemin user:// dans l'exécutable exporté sans dépendance de l'éditeur. Contrôler SHA plan depuis le PCK exporté et moteur/build/OS. Le pilote actuel tourne seulement en source ; le test export est à faire, pas un résultat promis.
- Tester premier démarrage hors ligne, extraction/compile avant entrée, entrée normale, reprise dans nouvel exécutable, purge cache test, cache invalide, restauration. Distinguer ressources embarquées (GLB native source et export PCK), paquet AD01 transport séparé et cache dérivé jetable.
- Mesurer taille distribuée réelle .exe+pck+packs nécessaires, stockage de cache, écriture limitée et latence. Conserver fallback GLB/PCK jusqu'à réussite export/A-B-C et décision de livraison explicite.

Gate : tous les contrôles ci-dessus PASS, aucun défaut visuel ni fonctionnel, avant seulement de proposer une intégration. Les 3 témoins ne prouvent pas les 19 791 maisons. Ne pas retarder la production manuelle déjà validée en attendant ce pilote.
