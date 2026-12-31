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

Le plan est nouveau, hors dépôt, et épingle la base, SHA des commits, ID/clef, blobs et SHA-256 **des octets Git canoniques** (texte LF normalisé, différent du SHA brut d'un fichier CRLF Windows), tailles, version et SHA du binaire Godot, empreinte du sous-arbre runtime/QA. Fichiers requis : GLB, plan, recette, source Blender éditable et fiche documentaire individuelle sous `docs/atelier/`; éventuelle banque de séries et remaps spécifiques. L'outil ne déclare pas terminée une maison sans fiche. La validation d'adresse reste celle du projet. Si la base possède déjà un fichier candidat identique, il est signalé, pas dédoublé. Si la base contient un autre contenu sous le même chemin, le lot est bloqué (pas de régression silencieuse en restaurant une version ancienne). Deux candidats ne peuvent partager un chemin.

## Étape 2 — Worktree de QA existant, lot unique

Le responsable utilise un worktree d'intégration **distinct** du dépôt de lecture et du worktree principal, avec cache Godot local déjà disponible. Il le place explicitement, si propre, sur une branche locale dédiée `dot/interieurs001-qa-*` à la révision de base du manifeste. Ne pas créer un autre checkout complet par candidat; ne jamais écrire dans la copie d'un autre agent. Ne pas réinitialiser automatiquement un worktree qui contient des travaux. L'outil exige le même dépôt Git commun et refuse source, branche main, branche non dédiée, HEAD incorrect, fichiers modifiés ou non suivis.

```powershell
python -B outils/plateau/staging_candidats_001.py stager --manifest "$plan" `
    --worktree "$qa_worktree" --preuve "$preuve_staging"
```

Tout est vérifié avant les écritures. Restaurer uniquement les chemins exacts issus des blobs candidats, vérifier l'index Git et les octets du worktree avec filtres Git, et régénérer **une fois** le manifeste d'adresses commun pour l'ensemble du lot. Créer un commit local de QA dans cette branche distincte, sans push ni merge. `preuve_staging` contient révision locale résultante et empreintes exactes Git et fichiers bruts (ces deux formats peuvent différer par CRLF). Si une action échoue, l'état reste disponible pour audit, sans commande de reset/suppression. L'outil n'affirme pas que les assets peuvent être chargés avant import et ne modifie pas les caches existants.

Le responsable lance ensuite **un seul import Godot** de la copie de lot (si nécessaire; laisser le moteur détecter les caches à jour), puis l'outil existant `file_qa_interieurs_001.py planifier / executer / agreger` sur cette branche propre et toutes les clefs. Ne pas dupliquer les imports ou le checkout pour chaque maison. Les rapports du banc contiennent quatre phases per maison, comptes exacts, journaux/captures, provenance et statut `revue_visuelle_requise`. Échec d'une maison ne la rend jamais publiable; un lot de staging est un lot de recherche, pas une livraison à main. Conserver les preuves, faire vérifier visuellement chaque maison indépendamment (niveau artistique, plan de chaque niveau, jour/soir, anomalies) puis traiter uniquement les candidates acceptées.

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

## Qualification GOLD-R&D (31 décembre 2026)

Hypothèse : une sélection par blobs et une preuve de lot séparent préparation technique, comparaison visuelle et fusion finale, évitent la restauration de chemins communs et réutilisent un seul worktree/import. Critères avant essai : conserver l'intégrité de la source, reproduire tous les artefacts canoniques, index cohérent, jamais publier automatiquement; refuser un commit partagé, chemin de base différent, source ou worktree sale, empreinte modifiée, clef dupliquée, mauvaise provenance du rapport ou revue manquante. Les fixtures Git utilisent cinq petits fichiers factices et un plan minimal admissible, travail local isolé, jamais le vrai checkout, aucun Godot/Blender ou GPU.

`python -B outils/tests/test_staging_candidats_001.py` : **9/9 tests** sans moteur (staging exact, conflit base, clefs dupliquées, commit étranger, refus source, SHA faux, worktree sale conservé, candidat identique signalé, rejeu exigeant plan QA/rapport/revue et phases distinctes). Le témoin réel **lecture seule** a examiné E18 et E24 corrigée sur base `139605ab47ff80009043d76001294b13e8a4ef77`, Godot natif SHA `8c7728414c31641c0ce9411dc0e00f2f06915890d7fbf94e63b6592379ee491c` : 5 artefacts propres par maison (13 962 952 o et 27 792 347 o Git), deux candidats à stager, aucun fichier jeu écrit. L'intégration réelle complète n'a pas été déplacée pour cet essai. E23 avant correction documentaire ne comportait pas de fiche `.md` individuelle, un cas que le préflight strict n'accepte pas. L'agent a ensuite livré `docs/atelier/001/e00023.md` dans `ef1c3978969b15ab845aa5bf90621e2160b918ae`; un second plan réel lecture seule sur base `85b30a5a676f03508619bb67b9abbb9311627915` a accepté E18/E23/E24 (5 artefacts propres chacun, 3 candidats à stager), sans clone/stage/import. Le gain de temps de la vraie file reste à mesurer après premier lot, pas une promesse de cadence.
