# ⚠ ERRATUM — anciennes images invalidées pour décision

Le commit 89edd51c contenait un défaut de proxy : l'import glTF Blender crée les objets en mode QUATERNION ; l'affectation de rotation_euler ne changeait donc **pas** la matrice monde. Les instances de série à angle non nul étaient mal tournées. Les images, rôles, signaux, bruit et recommandations de cadrage de ce premier lot sont **annulés pour toute décision**, même si la différence de vue paraît plausible. Les mesures de disponibilité Godot, identités SHA de sources et chronométrages descriptifs restent des observations, mais les rendus doivent être refaits avec la matrice corrigée avant utilisation. Ne pas modifier une maison à partir de ces anciens diagnostics.

Lire [ERRATUM transform natif](CPU-PREFLIGHT-TRANSFORM-ERRATUM.md) et les nouvelles preuves avant usage. Les anciens témoins restent conservés pour traçabilité, non pour QA.

# Prévol graphique CPU 001 — cadrage et rôle, pas qualification visuelle

Branche expérimentation. Ne jamais comptabiliser un intérieur comme terminé sur ce seul test.

## Pourquoi ce n'est pas Godot

Dans le cloud Debian, Xvfb absent, Xorg dummy + Mesa swrast présents mais deux tentatives Xorg locales échouent à créer les sockets ; diagnostic AF_UNIX socket() = EPERM. Aucun /dev/dri, pas de Vulkan lavapipe ICD. Godot 4.8 headless driver dummy, même Forward+ demandé : adaptateur vide, texture/image nulle. Aucune image Godot réelle. Ne pas contourner les permissions de l'environnement. Les logs Xorg/Godot gardent cette preuve négative. Le vrai rendu Windows GTX1070 reste obligatoire.

Alternative : Blender 4.3.2 Cycles CPU. Import des **GLB exactes** (SHA), objets Mesh natifs et instances du plan, Appuis masqués (collisions invisibles), repère Godot (x,y,z) → Blender (x,-z,y), rotation série -p[3] autour Z. Albedo des couleurs de sommets, lumière plan approximée + remplissage neutre, AgX, pas de textures ni shader natifs Godot. Vitrages peuvent apparaître opaques, émission/lumière différente ; pas de débruitage OpenImageDenoise (compilation Blender sans support). Ne pas juger le grain du bois/détails fins ni collision à l'image. Le prévol sert à éliminer les cadrages très faibles et observer la disposition/le rôle.

Arrivée nominale reconstruite selon le code source épinglé 03cc27c5 : interieurs_001.entrer/point_issue/axe_interieur + marche.placer/_recaler_vue (YEUX=1.67) et preferences défaut vertical 68°. Pied ancre+UP*.082−normale*accueil, œil +1.67, cap atan2(normale.x,normale.z)+orientation_accueil, pitch=regard (défaut -.048). Avant stabilisation physique réelle : pas de vérité automatique sur la caméra du joueur. Secondaire = pose auteur explicitement gelée. Le manifeste ne transmet pas les titres aux images; rapporter les objets observés, pas le métier lu dans le nom.

## Contrôle comparatif avant/après

Deux régimes : détail 640×360 32spp, rapide 480×270 8spp, 6 threads CPU, seed 42. Répétition seed43 même scène après mesure le bruit Monte Carlo. Mesures RGB sans crop ni alignement, pas les seuils de parité du banc GPU. La différence de caméra et éclairage neutre est attendue ; le ratio signal/bruit détecte un gros changement de cadrage, pas la qualité de celui-ci.

| Témoin | Détail MAE signal/bruit (0..255) | Rapide MAE signal/bruit | Observation |
|---|---:|---:|---|
| E13 arrivée, GLB même Git blob | 76,41 / 6,68 = 11,43× | 78,58 / 15,63 = 5,03× | flanc escalier et vide → porte cadrée, tiroirs/plante, activité lisible |
| E24 arrivée, GLB même Git blob | 69,82 / 10,11 = 6,90× | 71,85 / 23,95 = 3,00× | flanc escalier et ouverture latérale → tables, meules fromage, paniers et étagères |
| E12 W003 avant/après 2147→0 intersections strictes (banc poses précédent) | 6,00 signal ; arrivée MAE 0,0011 | non mesuré | déplacement meuble visible à caméra ciblée, collision non fiable visuellement |

Pour E13/E24, secondaire fixe 100% pixels identiques avant/après (seed42, PNG metadata peut différer). Preuve que le changement est cadrage, pas géométrie ; ne pas prétendre byte-identité GLB à partir d'une image : blobs Git comparés séparément. Sources exactes E13 fa99180c8784e404ec1b4ba80d5ed788817a991d → 59e28a4b690e803cf4a8fd2cfdb2ceabc43827d8, E24 b49b9d51ca3ea746f6f42a8a492e09b5362c9faa → 12bb019812e1cce650c6b799b3407bc0fbe744c0. E12 f547239f2885350390fe748648d3950ccf6a8b5b → 533f74b1202d9f0eca985205c2c9315edade6b65, GLBs différents. Caméra E12 W003 explicitement ciblée sur ancien contact. E12 correction structurelle précédente, pas qualification graphique. E3/E4 six images: vrais groupes d'objets, escaliers, mobiliers variés visibles, preuve d'usage du prévol.

Détail images ~8,5–12,8s chacune, E3 trois ~30,1s / E4 trois ~33,7s (hors import). Mode rapide 1,73–2,27s/image pour les changements de cadrage : ~5× plus rapide, mais bruit très élevé et perte de signal fin. Ne pas utiliser pour vérifier dentelles, raccords subtils, reflets, collisions ou textures.

## Lot06 (diagnostic sans titre)

4 pins Git et SHA exactes plan/GLB dans manifeste et I/O report. 44 127 249 octets, téléchargement individuel (plan+GLB) 15,46–15,72s par maison, quatre workers en parallèle. Premier rendu, temps setup+2 vues :

| ID | Temps CPU wall | Observation arrivée/secondaire |
|---|---:|---|
| E14 27302063 | 5,58s | longues tables/convives, secondaire fourneau et marmites — activité repérable |
| E26 978c29fd | 4,31s | table relief vue de côté, chevalet ; secondaire relief/cartographie claire ; arrivée encore latérale |
| E120 842ff75 | 3,21s | emblème étoilé, carnet/plume au premier plan, flanc escalier ; secondaire table artisan/écriture et rayonnage — fonction guilde ambiguë |
| E109 60acff | 4,11s | arrivée sol vide et flanc escalier, secondaire table carte ; rôle non repérable à l'entrée, signature E13 ancien |

Ce ne sont pas des décisions de validation. Remonter E109 et éventuellement E120 avant de dépenser GPU, mais garder le contrôle natif. Aucun objet ni plan modifié.

Le wrapper manifesté a rejoué les 4 candidats et vérifié hashes, poses, nombre d'images, dimensions/CPU/samples; 8/8 images reproduites **pixels exacts** seed42 (pas nécessairement PNG byte-identiques). 4/4 tests unitaires (orientation, regard, garde chemins/tag, SHA divergent).

## Outil réutilisable

Source explicite, jamais télécharger ou choisir une révision implicite. Donner un dossier de staging avec plan/GLB exacts à chaque emplacement relatif du manifeste lot06, puis :

    python -B outils/plateau/preflight_cpu_manifest.py --manifest lot06-preflight-manifest.json --source <staging> --out <nouveau-dossier> --mode fast --threads 6 --seed 42

Mode detail 640×360/32spp. Tags sans chemins, commit SHA40, plan/GLB SHA256 exact; refuse fichier hors staging, IDs/format plan incorrects, caméra non finie, hash divergent. Ne pas lancer deux gros lots simultanément tant qu'on n'a pas mesuré pic RAM et CPU. --python-exit-code rend l'échec Blender explicite (le Blender brut peut sinon quitter 0 après exception). Wrapper écrit résultats et images uniquement hors source; pas de modifications main ni configuration de jeu.

Le fichier comparaison métriques contient chaque pair et les rapports par maison, avec hashes sur toutes les images. PNG de témoins sélectionnés dans images/ ; autres poses régénérables via l'outil. Les images sont prévisualisations Blender **pas des captures Godot**. Le rapport indique explicitement les défauts de rendu et les limites. Aucun passage à la QA officielle automatique.

Protocole organisationnel : prévol rapide 2 images avant file GPU, si rôle illisible demander à l'agent producteur recadrage plutôt que réserver GPU ; garder contrôles d'intersections, appuis, cartes, station, vrai accès/sortie, et inspection haute qualité GPU de chaque maison. Pour les cas subtils E12, ne jamais utiliser une image comme remplacement de l'audit de géométrie. Pas de baisse de qualité pour industrialiser.
