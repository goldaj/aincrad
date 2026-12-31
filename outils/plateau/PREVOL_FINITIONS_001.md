# Diagnostics de finition facultatifs par candidat 001

Compagnon de [prÃ©vol recette native](PREVOL_RECETTE_NATIVE_001.md), sans changement de son API ni du jeu. Il orchestre trois outils dÃ©jÃ  publiÃ©s dans [Agent Toolkit](https://github.com/goldaj/agent-toolkit/tree/ccb2c9808140f52f61a4af037d98e40405419c5b/tools/game-development/scene-3d), sans recopier la logique dans Aincrad. Le pin de production de `PROJECT_TOOLKIT.md` et les candidats historiques restent intacts. Pas de diagnostic automatique par nom de meuble, ni de quota esthÃ©tique.

## Protocole prospectif GOLD-R&D

- Question : le dÃ©tail corrigÃ© est-il effectivement diffÃ©rent, les rÃ©gions de couverture sont-elles occupÃ©es comme prÃ©vu, les jonctions visibles ont-elles des Ã©chantillons non traversables ? Les trois hypothÃ¨ses sont indÃ©pendantes ; choisir explicitement les seules pertinentes, dÃ©crire avant mesure la rÃ©gion et le rÃ´le attendu, conserver les tÃ©moins nÃ©gatifs, mÃªme grille/pose sur A/B. Un cas sans contrat n'apporte aucune preuve.
- `variation` : payload de maillage entier exact des instances dÃ©clarÃ©es ; rÃ´les/ancres/zones sont ceux de l'auteur, aucune exhaustivitÃ© si contrats partiels. RÃ©pÃ©tition volontaire (architecture/stock) n'est pas une faute, objets privÃ©s distincts Ã  revoir. Pas de jugement de l'apparence.
- `topography` : projection verticale Ã©chantillonnÃ©e et hauteur visible dans la tranche Y dÃ©clarÃ©e ; ne mesure ni texture, ni matÃ©riau, ni vÃ©ritable contact. Un trou plus petit que la grille peut Ãªtre manquÃ©. PrÃ©voir tranche et grille justifiÃ©es et Ã©ventuellement densifier. Pas de score de beautÃ©.
- `seam` : rayons horizontaux locaux finis sur les murs sÃ©lectionnÃ©s, hauteur/normal/distance explicites, vent volontaire sÃ©parÃ©ment dÃ©clarÃ©. Un hit peut Ãªtre dÃ» Ã  une autre surface du mesh, les gaps peuvent passer entre rayons. Ne prouve ni Ã©tanchÃ©itÃ© continue ni collision ni lumiÃ¨re native.

## ExÃ©cution locale, hors jeu

Fournir le rÃ©pertoire `scene-3d` de la version exacte du toolkit ci-dessus. Les 8 fichiers transitifs sont vÃ©rifiÃ©s aprÃ¨s normalisation CRLFâ†’LF selon `prevol_finitions_001_revision.json`, puis copiÃ©s dans un dossier de preuve neuf. Aucune rÃ©cupÃ©ration rÃ©seau et aucun script externe choisi arbitrairement ; sous-processus Python `-I -B`, chemins d'exÃ©cution fixes. Le dossier de sortie ne doit pas recouper candidat, toolkit ou dépôt outil ; une sortie dans un checkout Git (marqueur `.git` fichier ou répertoire dans ses ancêtres) est refusée même si le candidat est hors dépôt. Cette protection ne prétend pas identifier un dépôt Git bare sans marqueur ni les répertoires étrangers non détectables ; conserver les preuves explicitement hors de tout dépôt. Le candidat doit Ãªtre une adresse E/R/L ordinaire avec plan et GLB dÃ©jÃ  fabriquÃ©s. Ce n'est pas un sandbox contre un processus adversarial simultanÃ© ; les fichiers sont des artefacts locaux de confiance en lecture seule.

PrÃ©parer les contrats exactement comme les documentations `MESH_VARIATION.md`, `MESH_REGION_TOPOGRAPHY.md`, `MESH_SEAM_CONTINUITY.md` du toolkit. Les fichiers JSON doivent Ãªtre dans le mÃªme dossier que le manifeste. Exemple de forme (remplacer les empreintes, `purpose` obligatoire) :

```json
{
  "schema":"aincrad.prevol-finitions/1",
  "key":"e00001",
  "glb_sha256":"<SHA256 exact GLB>",
  "plan_sha256":"<SHA256 exact plan>",
  "contracts":{
    "seam":{"file":"seam.json","sha256":"<SHA256 brut contrat>","purpose":"Jonction haute sur les quatre pans visibles, comparaison des mÃªmes rayons aprÃ¨s correction"}
  }
}
```

```powershell
python -B outils/plateau/prevol_finitions_001.py --stage $candidat --key e00001 `
  --manifest $manifest --toolkit "$kit/tools/game-development/scene-3d" --sortie $preuveNeuve
```

Les contrats non sÃ©lectionnÃ©s n'ont pas d'entrÃ©e (le rapport dit `not_requested`). VÃ©rification exacte des clÃ©s, ID du plan, SHA d'actif et contrat, SHA de chaque source copiÃ©e, schÃ©ma et empreintes des rapports ; rehash aprÃ¨s les analyses. Erreur de manifeste, chemin, pin ou source avant exÃ©cution : Ã©chec explicite sans crÃ©er le dossier. AprÃ¨s crÃ©ation, un outil Ã©chouÃ© (sortie non nulle, stderr, dÃ©lai 300s, preuve incohÃ©rente) est `unavailable` avec raison, les autres outils demandÃ©s restent Ã©valuÃ©s. Une exÃ©cution rÃ©ussie est `completed`, mÃªme si des mesures dÃ©favorables existent ; elle n'est jamais un verdict favorable. Le code retour 0 signifie seulement que les diagnostics demandÃ©s se sont terminÃ©s, 2 qu'une entrÃ©e ou un diagnostic est indisponible. Tous les champs `game_qa_passed`, `visual_qa_passed`, `publication_allowed` sont faux. Les rapports bruts, contrats et logs hashÃ©s restent en preuve locale ; aucun dÃ©pÃ´t de ces piÃ¨ces brutes. Reporter les seuls rÃ©sultats utiles et limites dans la fiche normale de la maison, poursuivre des angles rÃ©els et QA native indÃ©pendante. Ni Blender ni GPU ni registre ni publication.

## ContrÃ´les

Tests autonomes : contrats vides, mauvais pin actif, sortie imbriquÃ©e, source absente, rapport mal Ã©pinglÃ©, clÃ©s dupliquÃ©es. Les trois tests dÃ©pendant d'un toolkit explicitement fourni couvrent les vrais CLI synthÃ©tiques, une dÃ©pendance altÃ©rÃ©e et Ã©chec d'un diagnostic restant indÃ©pendant d'un autre. Aucun tÃ©lÃ©chargement automatique. Sur copie exacte :

```powershell
$env:AINCRAD_TEST_FINISH_TOOLKIT = "$kit/tools/game-development/scene-3d"
python -B -m unittest discover -s outils/tests -p test_prevol_finitions_001.py -v
```

TÃ©moin prospectif non publiÃ© au moment de mesure : E00245 V6 aprÃ¨s correction de la fente. GLB `bb19c6a2af556a449f74bd7b8f6dbfd52f060da86d0f6d94a5530dd28f202c2d`, plan `9f305351f1a82e65982db0aafb3b4603bf01e624b2662ce93b443adfe0bc2daa`. MÃªme extrÃ©mitÃ©s et hauteur que les 36 rayons d'une mesure prÃ©alable, espacement uniforme recalculÃ© (pas une reproduction des positions irrÃ©guliÃ¨res). 4 rÃ©gions, 36 hits sur 36, 0 manque, 0.453 s sur ce processus local ; rapport brut `5b9f364da586398045459ac8783d40e0e64e5bc77bd37ceb8ad7a8a926744370`. Les deux autres diagnostics sont `not_requested` : aucune preuve de diversitÃ©/relief supplÃ©mentaire. Une mesure complÃ©mentaire indÃ©pendante et des captures natives sont nÃ©cessaires Ã  toute dÃ©cision de publication. Pas de conclusion gÃ©nÃ©rale ou rÃ©trospective.
