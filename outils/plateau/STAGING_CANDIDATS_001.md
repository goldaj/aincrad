# File locale de staging des candidats ordinaires 001

Outil **avant QA**, indépendant du pilote PCK, ne modifie aucun runtime. Il assemble uniquement des copies d'artefacts candidats dans un worktree de QA existant, différent du dépôt source. Il ne valide pas visuellement, ne pousse aucun commit, ne fusionne aucune branche, ne lance ni Godot, ni Blender, ni import. L'objectif est de mutualiser un import de lot et d'éliminer les reconstructions manuelles, sans exposer de travaux non validés sur main.

## Étape 1 — Manifeste de candidats

Depuis un dépôt contenant les commits candidats récupérés (lecture seule pour l'outil) et une base `origin/main` actualisée par le responsable, préparer un JSON local :

```json
[
  {"cle":"e00018","commits":["cbe6baedceeb2f106d1ad23f9edc178154cc3d7a"]},
  {"cle":"e00024","commits":["c284397f42c8e693d1f6c4e74e9689332d034849","cb2bc7c6e67f6543367cd992fc73160c1f9d3def"]}
]
```

Exemple de révisions du 31/12/2026, pas une liste de maisons jugées prêtes. Chaque commit listé doit être un SHA complet non-merge, dans l'ascendance du dernier, et ne modifier que les fichiers propres à sa clef (pas les scripts moteur, catalogue commun, autres maisons ou inventaire). Les commits à portée mixte, suppression ou changement de type sont refusés: découper/revoir séparément, ne pas contourner le préflight. Le **dernier arbre Git** fournit la totalité du dossier, même si le dernier correctif ne change que le trajet ou si le GLB avait été créé dans un commit antérieur. Le champ facultatif `chemins` permet de fixer une liste exhaustive explicite; `hashes_attendus` permet de vérifier en amont les SHA-256 canoniques des blobs Git. Un GUID de branche seul ou un SHA abrégé n'est jamais suffisant.

```powershell
python -B outils/plateau/staging_candidats_001.py planifier --repo "$source" `
    --base origin/main --godot "$godot_natif" --specification "$spec" --sortie "$plan"
```

Le plan est nouveau, hors dépôt, et épingle la base, SHA des commits, ID/clef, blobs et SHA-256 **des octets Git canoniques** (texte LF normalisé, différent du SHA brut d'un fichier CRLF Windows), tailles, version et SHA du binaire Godot, empreinte du sous-arbre runtime/QA. Fichiers requis : GLB, plan, recette, source Blender éditable et fiche documentaire individuelle sous `docs/atelier/`; éventuelle banque de séries et remaps spécifiques. Dépendances facultatives propres à la clef : `outils/plateau/<cle>_blueprint.json`, `outils/plateau/fabriquer_<cle>.py` et, directement sous `docs/atelier/`, `<cle>-audit-avant.json`, `<cle>-audit-apres.json`, `<cle>-audit-contract.json`. Tous sont épinglés, hachés, restaurés et vérifiés comme les autres artefacts ; aucun autre script/JSON auxiliaire n'est admis par cette extension. Un audit historique conservé ne remplace jamais les preuves de la révision actuelle. L'outil ne déclare pas terminée une maison sans fiche. La validation d'adresse reste celle du projet. Si la base possède déjà un fichier candidat identique, il est signalé, pas dédoublé. Si la base contient un autre contenu sous le même chemin, le lot est bloqué (pas de régression silencieuse en restaurant une version ancienne). Deux candidats ne peuvent partager un chemin.

## Étape 2 — Worktree de QA existant, lot unique

Le responsable utilise un worktree d'intégration **distinct** du dépôt de lecture et du worktree principal, avec cache Godot local déjà disponible. Il le place explicitement, si propre, sur une branche locale dédiée `dot/interieurs001-qa-*` à la révision de base du manifeste. Ne pas créer un autre checkout complet par candidat; ne jamais écrire dans la copie d'un autre agent. Ne pas réinitialiser automatiquement un worktree qui contient des travaux. L'outil exige le même dépôt Git commun et refuse source, branche main, branche non dédiée, HEAD incorrect, fichiers modifiés ou non suivis.

```powershell
python -B outils/plateau/staging_candidats_001.py stager --manifest "$plan" `
    --worktree "$qa_worktree" --preuve "$preuve_staging"
```

Tout est vérifié avant les écritures. Restaurer uniquement les chemins exacts issus des blobs candidats, vérifier l'index Git et les octets du worktree avec filtres Git, et régénérer **une fois** le manifeste d'adresses commun pour l'ensemble du lot. Créer un commit local de QA dans cette branche distincte, sans push ni merge. `preuve_staging` contient révision locale résultante et empreintes exactes Git et fichiers bruts (ces deux formats peuvent différer par CRLF). Si une action échoue, l'état reste disponible pour audit, sans commande de reset/suppression. L'outil n'affirme pas que les assets peuvent être chargés avant import et ne modifie pas les caches existants.

Le responsable lance ensuite **un seul import Godot** de la copie de lot (si nécessaire; laisser le moteur détecter les caches à jour), puis l'outil existant `file_qa_interieurs_001.py planifier / executer / agreger` sur cette branche propre et toutes les clefs. Ne pas dupliquer les imports ou le checkout pour chaque maison. Les rapports du banc contiennent quatre phases per maison, comptes exacts, journaux/captures, provenance et statut `revue_visuelle_requise`. Échec d'une maison ne la rend jamais publiable; un lot de staging est un lot de recherche, pas une livraison à main. Conserver les preuves, faire vérifier visuellement chaque maison indépendamment (niveau artistique, plan de chaque niveau, jour/soir, anomalies) puis traiter uniquement les candidates acceptées.

### Import qui génère des remaps non suivis

Si l'import Godot produit des fichiers `<cle>.glb.import` absents du staging, le responsable ajoute **uniquement** ces remaps au commit suivant de la branche QA, avant `file_qa`. Le reçu de staging initial n'est jamais réécrit. Un second reçu, séparé et lié à son SHA-256, est produit après préparation du plan QA :

```powershell
python -B outils/plateau/staging_candidats_001.py attester-import --manifest "$plan" `
    --staging "$preuve_staging" --plan-qa "$qa_dossier/plan.json" --sortie "$preuve_import"
```

Le descendant doit être un commit direct non-merge, uniquement des créations des remaps attendus des GLB exacts (banque principale et éventuelle série) ; ni changement des plans/assets, ni modification de remaps existants, ni autre fichier/maison. Source GLB inchangée, chemin du cache local strict, type PackedScene, source/deps et destination concordantes, aucun script d'import ou extraction de matériau externe, aucun champ répété. Le reçu compare les empreintes des remaps canoniques/QA (LF ou CRLF possibles) et exige les deux empreintes du cache `.scn/.md5` consignées par la file QA, sans les re-créer ni se substituer à son contrôle d'import. Un fichier inutile ou manquant fait refuser le reçu.

Pour une QA dont le plan, rapport et revue portent le SHA de ce descendant, fournir ensuite `--import-atteste "$preuve_import"` à la commande `rejouer` ci-dessous. Le reçu initial, son SHA et le reçu d'import sont revalidés ; seul le remap de la maison sélectionnée est ajouté au nouveau manifeste. Au staging isolé, son blob est relu du Git et restauré après contrôle de sa source et du chemin, avec conflit de remap existant interdit. La copie doit encore effectuer l'import/caches Godot et retester sur la base récente ; aucune réutilisation aveugle du cache ou ancienne validation. Les fichiers remap générés n'entrent pas dans les commits source producteurs.

Qualification : quatre tests Git ciblés (reçu et rejeu avec restauration exacte, rejet changement runtime, rejet remap autre maison, rejet clé de remap dupliquée) ; le reçu initial conserve son SHA. Témoin réel lot de six : staging `ed88a6065be83f55411c3e725a33bb64d3e9c7ad`, descendant `f3874d4452803819132bb909bbca20fbeee587f3` ; six remaps attestés avec leurs GLB inchangés et empreintes cache QA. Aucun jeu lancé ni verdict QA présumé par l'attestation.

## Étape 3 — Rejouer une seule candidate sur main récente

Créer une revue visuelle explicite, **écrite par un réviseur effectif après inspection**, pas par ce script. Elle lie le commit de staging, le rapport QA, son plan et les hash Git d'artefacts. Exemple de forme (les chaînes ne sont pas de vraies empreintes) :

```json
{"cle":"e00018","statut":"accepte","commit":"SHA_COMPLET_QA","rapport_sha256":"SHA_DU_RAPPORT","plan_qa_sha256":"SHA_DU_PLAN_QA","artefacts_sha256_git":{"chemin":"SHA_DE_CHAQUE_ARTEFACT"},"reviseur":"reviseur identifié"}
```

```powershell
python -B outils/plateau/staging_candidats_001.py rejouer --manifest "$plan" `
    --staging "$preuve_staging" --plan-qa "$qa_dossier/plan.json" `
    --rapport "$qa_dossier/rapport.json" --revue "$revue" --cle e00018 `
    --base origin/main --godot "$godot_natif" --sortie "$plan_rejeu"
```

L'outil vérifie l'existence du commit local QA, son ascendance et ses blobs; aucun changement runtime/chemin non approuvé. Le plan du banc doit correspondre au commit/worktree, au binaire Godot et à sa version, à l'index d'adresses et aux octets bruts de plan/GLB effectivement testés. Il exige quatre phases distinctes (géométrie, marche, jour, soir), un résultat technique par maison entièrement vert avec provenance, puis une revue signée au sens d'une attestation explicite locale par un réviseur identifiable, liant les hash du plan QA et rapport. Ceci n'est pas une signature cryptographique d'identité. Le résultat est **un nouveau manifeste d'une seule candidate à rejouer**, avec mêmes candidats/blobs, nouvelle base/moteur, trace de l'ancienne revue et `retest_obligatoire=true`. Même moteur identique, une autre entrée/maison voisine peut changer; refaire l'essai sur la version récente.

### Réemploi conditionnel de la revue visuelle (jamais automatique)

Sur l'intégration finale d'une maison seule, refaire systématiquement les bancs natifs **géométrie et marche** sur le nouvel arbre : entrée/sortie E, parcours complet, collisions, recherche/carte/niveaux et restitution exacte de la rue. Un lot accepté n'est pas une preuve de l'intégration finale. L'option `retest_obligatoire=true` demeure inchangée.

Les captures jour/soir déjà examinées peuvent être réemployées par le responsable **uniquement** s'il vérifie et consigne une équivalence effective : binaire/version Godot et renderer/profil d'origine, arbre runtime/QA identique, GLB/plan/banques/ressources dépendantes exactement identiques (SHA-256 Git **et** fichiers bruts pertinents), matériaux/shaders/textures, import/remaps, géométrie et orientation du bâtiment extérieur, coordonnées d'accès et transform locales, échelle, réglages jour/soir, UI et cadrages. Une empreinte du seul code moteur ou l'identité du seul GLB ne suffit pas. Contrôler aussi les effets voisins de la modification du manifeste d'adresses; aucun changement d'un élément influant sur scènes, trajectoire, cadrage ou affichage. Si l'équivalence est incertaine, si le moteur, une dépendance visuelle, le profil ou le contenu a changé, ou si un contrôle natif échoue, refaire les quatre phases dont jour/soir avec nouvelle revue indépendante.

Joindre aux preuves de la maison finale les SHA de la revue précédente, plan QA, rapport QA et captures originelles, le commit du lot et celui de l'intégration, les comparaisons d'empreintes et de dépendances, ainsi que les résultats natifs de la nouvelle intégration et la décision motivée du réviseur. Distinguer une capture réellement refaite de celle reprise; ne jamais inventer un nouveau rendu ou présenter les tests headless comme une validation graphique. Si un autre agent a déjà une revue, son identité et sa preuve explicite sont conservées. Aucun mécanisme dans le script ne produit cette décision. Pas de push, pas de merge, pas de décision artistique. Si la base a déjà une autre version de la maison, refus.

### Comparateur automatique, sans lancer un jeu ou une nouvelle QA

Deux fichiers `plan.json` de la file QA suffisent à inventorier les différences mesurables, même si les worktrees ont évolué. Le dépôt source doit toujours contenir les deux commits. Exemple, après préparation de la QA isolée sur la version récente :

```powershell
python -B outils/plateau/comparer_dependances_qa_001.py --repo "$source" --lot "$qa_lot/plan.json" `
    --isole "$qa_isole/plan.json" --cle e00018 --sortie "$comparaison"
```

Le comparateur lit **uniquement** les objets Git et les deux plans de preuve ; il ne charge ni Godot, ni pack, ne modifie aucun worktree. Il épingle SHA-256 des plans, commits et empreintes comparées. Il compare :

- tout l'arbre Git suivi de `jeu/` (scripts, scènes, shaders, matériaux, textures, modèles de la rue, configurations, scènes source, imports/remaps, UID, métadonnées comprises), et les scripts de QA/launcher requis. Les seuls chemins séparés sont les fragments/GLB/remaps d'autres maisons additives strictement identifiés par leur clef, et le registre d'adresses. Une évolution de fichiers communs, même uniquement déclarative, est signalée de façon conservatrice ;
- la ligne exacte de l'adresse du bâtiment et les lignes des autres adresses à 32 m de son seuil, ainsi que l'ensemble des différences du registre et des artefacts des maisons voisines ou distantes ; les derniers sont signalés séparément car ils peuvent modifier la carte/recherche, même loin de l'intérieur ;
- le SHA du binaire/version Godot, les octets bruts effectivement consignés dans les plans QA (plan, GLB et éventuelle banque, .import, .scn, .md5, scripts et configuration commune), y compris le cache validé par le contrôle MD5 préalable du banc ; les quatre phases projetées, options, niveau/cadrages et mode graphique, en ignorant seulement leurs chemins de sortie propres au dossier ;
- tout fichier ou cache indispensable absent est un refus, pas un témoin égal.

Le code de sortie est 0 si `identite_technique_mesuree=true` (les éléments comparés concordent), 1 si un écart technique est détecté, et 2 si une preuve est incomplète/illisible. Un changement du seul contexte global reste `contexte_global_a_revoir=true`, même lorsque l'identité mesurée est vraie. Les valeurs `retest_obligatoire=true`, `parite_visuelle_demontree=false`, `fusion_autorisee=false` sont **toujours** émises. Ce comparateur ne détermine pas les dépendances dynamiques exhaustives, n'authentifie pas les copies de plans ni une revue, ne compare pas le contenu brut des caches globaux non consignés, ne mesure pas version/pilote GPU, profil OS ou FPS/rendu effectifs, et ne remplace ni la vérification des preuves/receipts du banc, ni la revue indépendante, ni la vérification du contexte extérieur effectif. Il compare des arbres Git, pas un PCK exporté ou une recette AIR1. Pour un PCK/une recette, vérifier en plus bytes du pack, manifests et remaps, chargement, matériaux/import et rendu selon le protocole pilote ; ne pas extrapoler cette comparaison.

Les résultats servent au responsable après inspection du lot, et **avant** de décider si les anciens rendus sont admissibles en complément de la nouvelle QA réelle. Si une différence est un fichier documentaire/metadata sans impact (à établir effectivement), le responsable peut l'annoter, mais jamais l'outil ne l'écarte de sa décision. Une équivalence incertaine implique jour/soir intégralement rejoués.

Test `python -B outils/tests/test_comparer_dependances_qa_001.py` : 7 fixtures Git isolées validées (égaux malgré chemin de sortie, autre maison distante signalée, voisin proche différent, shader différent, plan/GLB différents, profil/binaire/cache différents, cache manquant refusé). Contrôle lecture seule réel E00001 : dernier plan QA `e26ab35fd4c258a80b699d454bcf8d47b0c36f7c` comparé à lui-même donne identité vraie sans verdict visuel; comparaison de la version précédente `a65e875cb17a099d6188e6ebec88fac2ac3b5944` à celle-ci donne identité fausse (5 chemins Git dont GLB/plan/remap, 6 empreintes brutes dont .scn/.md5, 3 déclarations de phases différentes). Ce témoin négatif ne constitue pas un essai du nouveau lot : aucun rendu/jeu/staging exécuté.

## Qualification GOLD-R&D (31 décembre 2026)

Hypothèse : une sélection par blobs et une preuve de lot séparent préparation technique, comparaison visuelle et fusion finale, évitent la restauration de chemins communs et réutilisent un seul worktree/import. Critères avant essai : conserver l'intégrité de la source, reproduire tous les artefacts canoniques, index cohérent, jamais publier automatiquement; refuser un commit partagé, chemin de base différent, source ou worktree sale, empreinte modifiée, clef dupliquée, mauvaise provenance du rapport ou revue manquante. Les fixtures Git utilisent cinq petits fichiers factices et un plan minimal admissible, travail local isolé, jamais le vrai checkout, aucun Godot/Blender ou GPU.

`python -B outils/tests/test_staging_candidats_001.py` : **9/9 tests** sans moteur (staging exact, conflit base, clefs dupliquées, commit étranger, refus source, SHA faux, worktree sale conservé, candidat identique signalé, rejeu exigeant plan QA/rapport/revue et phases distinctes). Le témoin réel **lecture seule** a examiné E18 et E24 corrigée sur base `139605ab47ff80009043d76001294b13e8a4ef77`, Godot natif SHA `8c7728414c31641c0ce9411dc0e00f2f06915890d7fbf94e63b6592379ee491c` : 5 artefacts propres par maison (13 962 952 o et 27 792 347 o Git), deux candidats à stager, aucun fichier jeu écrit. L'intégration réelle complète n'a pas été déplacée pour cet essai. E23 avant correction documentaire ne comportait pas de fiche `.md` individuelle, un cas que le préflight strict n'accepte pas. L'agent a ensuite livré `docs/atelier/001/e00023.md` dans `ef1c3978969b15ab845aa5bf90621e2160b918ae`; un second plan réel lecture seule sur base `85b30a5a676f03508619bb67b9abbb9311627915` a accepté E18/E23/E24 (5 artefacts propres chacun, 3 candidats à stager), sans clone/stage/import. Le gain de temps de la vraie file reste à mesurer après premier lot, pas une promesse de cadence.
