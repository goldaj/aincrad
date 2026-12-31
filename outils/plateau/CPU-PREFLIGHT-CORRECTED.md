# Prévol CPU corrigé : poses natives, 42 dossiers / 74 vues

**Diagnostic uniquement.** Remplace les appréciations visuelles V1 (voir [erratum](CPU-PREFLIGHT-TRANSFORM-ERRATUM.md)). Aucun nouveau lieu achevé, aucun contrôle graphique Godot, aucun changement candidat ou main.

Toutes les entrées sont figées dans le manifeste, SHA256 contrôlés du GLB, plan et PNG, 2 953 transformations de séries vérifiées; erreur maximale par échantillon 1,355e−6 m (seuil 2e−5 m). Blender 4.3.2, Cycles CPU, 6 threads, 480×270, 8 spp, seed42. Rendu 123,67 s, préparation 22,59 s (hors démarrage et entrées/sorties), par image 1,37–2,07 s. Le test natif Godot est toujours nécessaire.

## Contrôles de cadrage

E13/E24 : même GLB, arrivée changée, MAE RGB 79,800 / 70,616 sur 255; secondaire fixe identique pixel par pixel. Les arrivées corrigées montrent davantage le métier et l'espace. E109/E120 : GLB et caméra changés, arrivée MAE 59,751 / 63,598; mêmes vues secondaires MAE 0,001. Les nouveaux objets d'accueil sont visibles. E12 : angle fixe W003 MAE 6,353, entrée MAE 0,001; ce n'est pas un test d'intersection.

Les alertes de proximité E64/E68/E53/E36 du proxy V1 sont annulées (cf. erratum). Le prévol corrigé relève simplement des cadrages à examiner : E21/E37/E42/E47/E53 ont une arrivée dominée par le flanc d'escalier; E36/E53 vue secondaire très centrée sur la tête de lit; E79/E104 indices du métier plutôt latéraux; E92 escalier dominant, E94 contraste pâle. Les autres vues secondaires montrent des indices possibles, sans verdict artistique. Les 10 nouvelles entrées du second backlog sont réévaluées avec rotation exacte; aucune vue n'a justifié un rejet automatique.

## Artéfacts

`outils/tests/cpu_preflight_001/corrected/` contient le manifeste complet, 42 rapports avec poses et empreintes des 74 PNG originaux, 8 planches JPEG (visuels compressés pour inspection) et PNG originaux des cas contrôlés. Les chemins des entrées sont relatifs au dossier source fourni localement au reproducteur. Voir `preflight_cpu_manifest.py`; les GLB sources déjà versionnés ne sont pas dupliqués. SHA des PNG désigne le fichier brut, pas sa vignette. Couleurs, ombres, FOV/cadrage, shaders et texture simulés ne doivent pas être considérés équivalents à Godot/GTX1070.
