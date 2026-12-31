# Lanceur commun des recettes d'intérieurs additifs (001)

Le code de géométrie reste propre à chaque lieu. Ce lanceur réduit seulement le travail répétitif de fabrication, de vérification et d'export. Le projet continue de choisir les identités visuelles, plans, modèles 3D, emprises et parcours indépendamment. Il n'assemble aucune liste de bâtiments, ne modifie ni le catalogue historique, ni le registre d'adresses commun, ni les autres maisons. La fusion reste soumise au contrôle du jeu et à la revue graphique.

## Contrat de recette

- Fichier Python local de confiance, avec `CLE="e00002"` (ou clef d'inventaire R/L), `SCENE="ApothicaireE00002"` (nom ASCII de la source, suffixe clef obligatoire). Aucun nom historique du registre ne peut être repris.
- Une unique fabrique `construire(cle)` ou `construire()`. Les deux recettes pilotes utilisent encore `construit()` / `constructeur()` ; elles sont acceptées sans retouche. La fabrique retourne l'objet `Interieur` et ses lots au repère du jeu. La validation spécifique `verifier(objet)` est acceptée ; sinon le validateur de l'objet est appliqué. Un futur générateur de plans peut fournir cette même interface sans changer l'export.
- Le plan est un fragment `aincrad.interieur/1` conforme à `index_interieurs_additions.adresse(cle, plan)`. Le validateur d'adresse existant décide de la plage de clefs et de champ : pas de duplication du contrat moteur.
- Les murs, appuis, séries, passages libres, volées, stations et vues restent dans le contrat de fabrication actuel. Une série peut rester dans le GLB principal ou être divisée dans une banque `<cle>_series` si la recette le demande. Le lanceur contrôlera toutes les banques réelles.

## Commandes

Dans une copie Aincrad avec l'infrastructure additive disponible, définir `AGENT_TOOLKIT` sur la révision qualifiée par `PROJECT_TOOLKIT.md`. Utiliser une nouvelle destination locale pour la fabrication et les essais, pas la copie d'un autre chantier. La première destination suit impérativement `--` pour rester compatible avec `ensembles_blender.livrer`.

```powershell
& $blender --background --factory-startup --threads 1 --python-exit-code 1 `
    --python outils/plateau/export_interieur_additif.py -- "$sortie" `
    --recette outils/plateau/interieur_e00002.py
```

Compte rendu JSON `BILAN_INTERIEUR_ADDITIF` dans stdout : SHA-256, tailles, niveaux, surfaces, repères, vues, séries et poses, compteurs de sondes et faces. Fichiers produits : GLB de la maison, éventuelle banque de mobilier, source .blend éditable, fragment JSON. JSON canonique UTF-8/LF. En cas de refus, conserver le log et les sorties locales sans intégrer. Le seul index commun est régénéré séparément par le responsable de l'intégration.

Pour une retouche visuelle du .blend, ajouter `--reexport` à la commande. Le plan doit déjà exister. Le lanceur vérifie que le registre interne du .blend concorde avec le plan, réexporte et contrôle les surfaces de chaque GLB. Il ne réécrit pas le plan (contrôle d'identité octet à octet). Une modification de l'emprise, de la circulation, des séries ou des appuis impose de réexaminer toute la recette, pas simplement de réexporter.

## Rejeu et résultat GOLD-R&D du 31 décembre 2026

Question : peut-on factoriser la fabrication sans changer le résultat livré au jeu ? Critère préalable : égalité binaire des GLB et égalité exacte des JSON après normalisation des fins de ligne, mêmes compteurs, zéro triangle écrasé et zéro reprise de face. La pose de travail de la caméra dans le .blend peut différer et ne constitue pas un résultat moteur. Témoin : recettes directes E00002 [b8ea407a](https://github.com/goldaj/aincrad/commit/b8ea407a943c51544d7fa27224a13a764280a7f2), E00007 [f152ea11](https://github.com/goldaj/aincrad/commit/f152ea11b5ca4e4a6b8b11c9761382f23cfe4859), E00010 [6e586702](https://github.com/goldaj/aincrad/commit/6e58670231404932eb1775e045f5851edf4287e5). Tous les essais Blender 4.5.17 LTS 1 fil ont été effectués sur des destinations fraîches, sans réécrire ces témoins. Module `scene_assets.py` contrôlé sur l'empreinte attendue de `PROJECT_TOOLKIT.md`; validateur d'adresse additif du chantier d'infrastructure utilisé, SHA-256 du fichier 921b452441d0f260c0eb596f7b8d15b4f78585719c9025eb9cddd57426a8212c.

| Clef | GLB SHA-256 (lanceur = témoin) | Plan canonique LF SHA-256 | Sondes des volées | Faces | Verdict de fabrication |
|---|---|---|---:|---:|---|
| E00002 | `07e030482e6a84ec6a29c745284661bddebd38af62384bbec5c9130e8452ba0e` | `1cda66c7b4b22e989bf3c5028100a7bcf6cf4db976861a12af62bb2b46a90dff` | 192 | 95 284 | Identique |
| E00007 | `c0b6709496a27d1df238ed78c19176c4975f96f2b8a474fc5fe24468d8e97ac5` | `d0390e8050e1a0c9f04ede4ba76f0306181c9211b0bfc1bd6c526600898e2471` | 330 | 60 244 | Identique |
| E00010 | `606da25db43b2fb7d5c2c16d522629113946fd67d17c972b0267f79aae658353` | `29784ecb610159a096c71cf1a048d36471a01ad92655bba59f1a3922d48a298d` | 339 | 55 410 | Identique |

Les 3 GLB sont strictement identiques, les 3 JSON sont identiques en LF (les témoins Windows ont CRLF final ; aucune coordonnée ni valeur changée). Les trois contrôles de surfaces sont réussis. Réexport depuis le .blend du rejeu E00007 : plan strictement inchangé et hash GLB strictement identique au témoin. Les sources .blend du lanceur utilisent un cadrage initial calculé sur les bornes du plan, le binaire source n'est donc pas comparé à l'octet.

Six tests unitaires contrôlent la clef, le nom source, la signature de fabrique, le non-lancement de `__main__` à l'import, les bornes, la partition des séries et les empreintes. Lancer `python -B outils/tests/test_export_interieur_additif.py`. Aucun GPU, Godot ou test VR n'a été exécuté pour la qualification de cet outil. La parité GLB et JSON garantit ici la même entrée du moteur, pas le verdict de marche ou de reconnaissance esthétique des trois maisons. Les tests de la version intégrée et les images du jeu restent obligatoires, notamment pour les futures recettes qui n'ont pas encore de témoin.