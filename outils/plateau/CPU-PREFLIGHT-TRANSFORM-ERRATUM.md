# Prévol CPU — correction bloquante des transforms de série

Erreur détectée par comparaison indépendante Artisan : E64 tri/archives et E68 foyer du proxy initial étaient proches d'un objet, contrairement au vrai audit natif. Probe Blender E64 SerieTrieur_0 : import QUATERNION, pose [-3.89,0,-2.61,-π/2], affectation Euler seule → matrice rotation identité. Après mode XYZ + matrice explicite, rotation Z +π/2 et translation(-3.89,+2.61,0). **Cause démontrée**, pas un problème de maison. Anciennes recommandations de retouche annulées.

Nouveau transform explicite Blender = C*T*Ry(-angle)*C^-1, C(x,y,z)=(x,-z,y). Matrice monde Translation(x,-z,y)*RotationZ(-angle) ; vérifier chaque matrice et trois sommets par instance contre la formule native Godot X=x+cos(angle)u−sin(angle)w ; Z=z+sin(angle)u+cos(angle)w. Assert erreur <2e-5 m, seulement poses série de 4 valeurs, vues de 8 (sinon refus au lieu d'ignorer un roll). Caméra matrice explicite, direction -Z et FOV vertical vérifiés. Wrapper refuse tout rendu qui n'a pas contrôlé chaque instance. Le nouveau mode --rays-only vérifie 25 rayons sur maillages réels visibles (Appuis exclus), et identifie nom et distance de première surface, sans shader ni collision physique.

## Rayons version corrigée, mêmes GLB/plans/poses

| Cas | Centre erroné ancien | Centre corrigé | Témoin natif Artisan |
|---|---:|---:|---:|
| E64 archives | .117784 m | .988362789 m | .9884 m |
| E64 tri | .046214 m | .919150352 m | .9192 m |
| E68 foyer | .089550 m | 2.569250107 m Pans | 2.5693 m |
| E53 alcove | .344747 m | 1.680746555 m | non attendu |
| E36 alcove | .682387 m | .973546863 m | non attendu |

Zéro rayon <.2m ou <.5m dans les cinq vues corrigées, erreur transform max 1.35e-6m. Rayons vérifiés sur la vraie géométrie importée, concordance indépendante des distances centrales à <0.00005m sur trois cas. Les anciennes alertes d'occultation sont ANNULÉES, ne pas recadrer sur cette base. La preuve Blender n'est toujours pas un rendu Godot; tous anciens rôles/diagnostics restent non valides jusqu'à nouveau rendu corrigé, et chaque nouvelle observation reste seulement prévol. Aucun changement de candidat ou main. Données anciennes et corrigées gardées côte à côte.

Le script exécute uniquement le prévol sur GLB exactes autorisées; aucun GPU, aucune reconstruction automatique de bâtiment. Le résultat annule aussi les signaux/bruit antérieurs jusqu'au recalcul avec transform corrigé, même si leurs timings approximatifs restent observés. Rejouer le manifeste corrigé avant toute présentation ou choix de file GPU.

Les versions qui ignorent yaw sont à considérer comme invalides. Aucun remplacement silencieux d'artefact de preuve : ce correctif crée de nouveaux résultats dans un nouveau staging.
