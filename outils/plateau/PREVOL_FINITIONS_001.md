# Diagnostics de finition facultatifs par candidat 001

Compagnon de [prévol recette native](PREVOL_RECETTE_NATIVE_001.md), sans changement de son API ni du jeu. Il orchestre trois outils déjà publiés dans [Agent Toolkit](https://github.com/goldaj/agent-toolkit/tree/ccb2c9808140f52f61a4af037d98e40405419c5b/tools/game-development/scene-3d), sans recopier la logique dans Aincrad. Le pin de production de `PROJECT_TOOLKIT.md` et les candidats historiques restent intacts. Pas de diagnostic automatique par nom de meuble, ni de quota esthétique.

## Protocole prospectif GOLD-R&D

- Question : le détail corrigé est-il effectivement différent, les régions de couverture sont-elles occupées comme prévu, les jonctions visibles ont-elles des échantillons non traversables ? Les trois hypothèses sont indépendantes ; choisir explicitement les seules pertinentes, décrire avant mesure la région et le rôle attendu, conserver les témoins négatifs, même grille/pose sur A/B. Un cas sans contrat n'apporte aucune preuve.
- `variation` : payload de maillage entier exact des instances déclarées ; rôles/ancres/zones sont ceux de l'auteur, aucune exhaustivité si contrats partiels. Répétition volontaire (architecture/stock) n'est pas une faute, objets privés distincts à revoir. Pas de jugement de l'apparence.
- `topography` : projection verticale échantillonnée et hauteur visible dans la tranche Y déclarée ; ne mesure ni texture, ni matériau, ni véritable contact. Un trou plus petit que la grille peut être manqué. Prévoir tranche et grille justifiées et éventuellement densifier. Pas de score de beauté.
- `seam` : rayons horizontaux locaux finis sur les murs sélectionnés, hauteur/normal/distance explicites, vent volontaire séparément déclaré. Un hit peut être dû à une autre surface du mesh, les gaps peuvent passer entre rayons. Ne prouve ni étanchéité continue ni collision ni lumière native.

## Exécution locale, hors jeu

Fournir le répertoire `scene-3d` de la version exacte du toolkit ci-dessus. Les 8 fichiers transitifs sont vérifiés après normalisation CRLF→LF selon `prevol_finitions_001_revision.json`, puis copiés dans un dossier de preuve neuf. Aucune récupération réseau et aucun script externe choisi arbitrairement ; sous-processus Python `-I -B`, chemins d'exécution fixes. Le dossier de sortie ne doit pas recouper candidat, toolkit ou dépôt outil ; une sortie dans un checkout Git (marqueur `.git` fichier ou répertoire dans ses ancêtres) est refusée même si le candidat est hors dépôt. Cette protection ne prétend pas identifier un dépôt Git bare sans marqueur ni les répertoires étrangers non détectables ; conserver les preuves explicitement hors de tout dépôt. Le candidat doit être une adresse E/R/L ordinaire avec plan et GLB déjà fabriqués. Ce n'est pas un sandbox contre un processus adversarial simultané ; les fichiers sont des artefacts locaux de confiance en lecture seule.

Préparer les contrats exactement comme les documentations `MESH_VARIATION.md`, `MESH_REGION_TOPOGRAPHY.md`, `MESH_SEAM_CONTINUITY.md` du toolkit. Les fichiers JSON doivent être dans le même dossier que le manifeste. Exemple de forme (remplacer les empreintes, `purpose` obligatoire) :

```json
{
  "schema":"aincrad.prevol-finitions/1",
  "key":"e00001",
  "glb_sha256":"<SHA256 exact GLB>",
  "plan_sha256":"<SHA256 exact plan>",
  "contracts":{
    "seam":{"file":"seam.json","sha256":"<SHA256 brut contrat>","purpose":"Jonction haute sur les quatre pans visibles, comparaison des mêmes rayons après correction"}
  }
}
```

```powershell
python -B outils/plateau/prevol_finitions_001.py --stage $candidat --key e00001 `
  --manifest $manifest --toolkit "$kit/tools/game-development/scene-3d" --sortie $preuveNeuve
```

Les contrats non sélectionnés n'ont pas d'entrée (le rapport dit `not_requested`). Vérification exacte des clés, ID du plan, SHA d'actif et contrat, SHA de chaque source copiée, schéma et empreintes des rapports ; rehash après les analyses. Erreur de manifeste, chemin, pin ou source avant exécution : échec explicite sans créer le dossier. Après création, un outil échoué (sortie non nulle, stderr, délai 300s, preuve incohérente) est `unavailable` avec raison, les autres outils demandés restent évalués. Une exécution réussie est `completed`, même si des mesures défavorables existent ; elle n'est jamais un verdict favorable. Le code retour 0 signifie seulement que les diagnostics demandés se sont terminés, 2 qu'une entrée ou un diagnostic est indisponible. Tous les champs `game_qa_passed`, `visual_qa_passed`, `publication_allowed` sont faux. Les rapports bruts, contrats et logs hashés restent en preuve locale ; aucun dépôt de ces pièces brutes. Reporter les seuls résultats utiles et limites dans la fiche normale de la maison, poursuivre des angles réels et QA native indépendante. Ni Blender ni GPU ni registre ni publication.

## Contrôles

Tests autonomes : contrats vides, mauvais pin actif, sortie imbriquée ou dans un checkout Git, source absente, rapport mal épinglé, clés dupliquées, plan non objet ou ID non entier, mauvais type de manifeste de révision et plafond de taille plan avant hash. Les trois tests dépendant d'un toolkit explicitement fourni couvrent les vrais CLI synthétiques, une dépendance altérée et échec d'un diagnostic restant indépendant d'un autre. Aucun téléchargement automatique. Sur copie exacte :

```powershell
$env:AINCRAD_TEST_FINISH_TOOLKIT = "$kit/tools/game-development/scene-3d"
python -B -m unittest discover -s outils/tests -p test_prevol_finitions_001.py -v
```

Témoin prospectif non publié au moment de mesure : E00245 V6 après correction de la fente. GLB `bb19c6a2af556a449f74bd7b8f6dbfd52f060da86d0f6d94a5530dd28f202c2d`, plan `9f305351f1a82e65982db0aafb3b4603bf01e624b2662ce93b443adfe0bc2daa`. Même extrémités et hauteur que les 36 rayons d'une mesure préalable, espacement uniforme recalculé (pas une reproduction des positions irrégulières). 4 régions, 36 hits sur 36, 0 manque, 0.453 s sur ce processus local ; rapport brut `5b9f364da586398045459ac8783d40e0e64e5bc77bd37ceb8ad7a8a926744370`. Les deux autres diagnostics sont `not_requested` : aucune preuve de diversité/relief supplémentaire. Une mesure complémentaire indépendante et des captures natives sont nécessaires à toute décision de publication. Pas de conclusion générale ou rétrospective.
