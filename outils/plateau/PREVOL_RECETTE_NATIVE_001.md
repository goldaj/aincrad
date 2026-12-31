# Prévol unifié des recettes natives ordinaires 001

Ce rapport est un diagnostic **advisory**, avant la QA native indépendante du
jeu. Il ne valide ni une maison ni sa publication. Le moteur, les sources
et le répertoire candidat ne sont jamais modifiés. Le programme échoue si
la sortie existe déjà, est située dans le candidat, ou inversement.

## Exécution

```powershell
python outils/plateau/prevol_recette_native_001.py --stage $candidat --key e00404 `
  --sortie $nouveauDossier --toolkit $toolkit `
  --posed-audit outils/plateau/audit_interieurs_poses.py --focus $focusJson `
  --reference $autreGLB --blender $blender --exporter outils/plateau/ensembles_blender.py
```

Le JSON de focus doit nommer **chaque vue**. Les valeurs sont une occurrence
exacte (`SerieComptoir404_0#0`), le nom d'une série (occurrence la plus proche
de la cible), ou `null` pour une vue architecturale. Cette déclaration est
un travail d'auteur, pas une reconnaissance automatique du métier. `--decorative`
répétable permet des exclusions explicitement consignées. `--reference` est
répétable, `--blender` et `--exporter` optionnels ensemble. Pour une version
compatible du prototype de diagnostic des aiguilles, on peut fournir
`--spike-audit $script` ; son SHA et son rapport sont conservés. Une absence
n'est pas un verdict positif. Le script d'aiguilles n'est pas nécessaire et
n'est jamais découvert/exécuté automatiquement.

## Contrôles

- Contrat JSON ID, source Python UTF8 LF compilable et quatre artefacts exacts
  (GLB, plan, recette, .blend). Portée actuelle : adresses ordinaires E/R/L, mono-banque,
  avec volées horizontales sur X. Hors de ce domaine le prévol refuse.
- Parcours échantillonné AABB .225 m (ancien proxy) et masque rectangulaire
  **analytique** .53 m sur volées. Seuls prolongements axiaux et courts du pied
  ou de la sortie sont explicités, transitions reconnues par leurs deux
  extrémités. Pas d'exception générale pour un segment proche de l'escalier.
- Capsule proxy triangle Appuis_0 rayon .31 m, hauteur 1.79 m, pas .05 m,
  support .025 m ; seuls prolongements du pied bas explicitement recensés
  peuvent être signalés séparément. Aucun repère touché ne disparaît.
- Appuis de mobilier : sommets posés, six faces contenues, écart maximal .08 m
  et boîte unique. Croisées et décorations déclarées hors de cette métrique.
- Poses contre structure et entre elles via audit existant ; croisées exclues
  de l'audit statique, mais présentes dans l'audit dynamique et gardes.
- Signatures triangulées normalisées des séries, comparaison avec références
  fournies (ne prouve ni diversité esthétique ni non-équivalence géométrique
  après rotation/retriangulation). Examiner aussi les objets et le rôle.
- Caméra premier impact opaque double face, grille 33×19, cadrage 16:9,
  centre/cible déclaré, proximité .6 m, yaw/pitch d'accueil. Ne simule ni
  matériaux ni éclairage ; le critère utile reste l'expérience réelle.
- Réexport Blender CPU isolé byte-à-byte, facultatif. Pour un parcours complet,
  fournir Blender et exporteur. Un échec est un flag, jamais un succès occulté.

## Preuves

Le reçu contient SHA256 des entrées, des modules réellement utilisés, du
contrat de focus, des rapports, des logs, des commandes et des temps. Les
entrées sont rehashées en fin de parcours. Un échec laisse un `failure.json`
si le dossier de sortie vient bien d'être créé. Code retour 0 = diagnostics
terminés, même avec drapeaux ; 2 = contrat/outil en échec. Les drapeaux ne se
convertissent pas en verdict moteur. Les trois champs `game_qa_passed`,
`visual_qa_passed`, `publication_allowed` sont toujours faux. L'outil compile
la recette Python sans l'exécuter ; seul le réexport explicite lance Blender.

Les tests unitaires incluent le contre-exemple de coin d'escalier esquivé par
un échantillonnage, contact tangent, volée inversée, transition inconnue,
interdiction d'exempter une collision au palier haut, dossier séparé et hash
incompatible. Les candidats réels e00404 et e00476 ont été contrôlés en local
hors GPU, sans publication, et leurs résultats sont dans le journal de lot.

### Mesures reproductibles de l'outil exact

Le [résumé des reçus hashés](../tests/prevol_recette_native_001_evidence.json)
identifie les deux commits candidats et les empreintes des programmes,
artefacts et rapports bruts locaux. Deux exécutions CPU complètes de la version
publiée, avec Blender 4.5.17 et diagnostic aiguilles optionnel, ont donné :

| Candidat | Temps cumulé commandes externes | Drapeaux | Stations capsule | Abords bas explicités | Appuis ajustés | Poses dynamiques | Formes distinctes | Vues centre manqué |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| E00404 | 34,63 s | 0 | 0 | 2 | 15 | 40 | 11 | 0 |
| E00476 | 41,66 s | 0 | 0 | 2 | 16 | 41 | 12 | 0 |

Les deux réexports GLB reproduisent le SHA exact du candidat. Le temps est
la somme des processus externes, non le temps de mur (les contrôles Python
internes et le calcul des hashes s'ajoutent). Sept tests unitaires sont verts.
Cette démonstration porte sur deux maisons réelles, pas sur l'intégralité des
adresses ni sur l'expérience joueur. Toute révision de géométrie, de plan,
d'outil ou de focus impose un nouveau reçu. Les pièces brutes de chaque
exécution restent localement disponibles et sont identifiées par leur SHA.

### Extension du domaine R/L

Les clés R et L portent leurs propres plages d'identifiants (200000+n ou 300000+n); elles ne sont jamais confondues avec E, ni n=0 refusé dans ces deux familles. Nouveau contrôle unitaire positif/négatif. E03468 Rue5 et L0001 Logette3 ont réellement exécuté la version étendue : 0 flag tous deux, 26,51 s / 41,27 s somme processus externes, E : 14 appuis/38 poses, L : 13 appuis/42 poses, 9 modèles et 14 vues chacun, SHA réexport identique. Ce ne sont pas des validations jeu. Preuves hashées dans fichiers de données et fiches des deux candidats. Les résultats E404/E476 référencent la version précédente exacte, qui est conservée dans son commit.

### Diagnostics explicites des appuis caméra et plans coplanaires

Les options sont facultatives et n'exécutent aucun script nouveau par défaut.
Elles utilisent le répertoire `--toolkit` fourni ; versions compatibles
épinglées : develop agent-toolkit `ea3430b1846ec977cd40ea4dd2a68f56dcd08ba6`,
coplanar axe PR38 et view-feet. Exemple (en plus de la commande de prévol) :

```powershell
--foot-diagnostic --coplanar-mesh SerieTable_0 --coplanar-mesh SerieArmoire_0
```

- `--foot-diagnostic` génère un contrat exact pour **toutes les vues authored**,
  y compris les niveaux hauts, sans exception sur le huitième champ. Un seul
  Appuis_0 non instancié, rayon .31, hauteur 1.79, œil 1.67, tolérance appui .23,
  rayons pied .128 et tête .133, descente max 30 m, normales minimales .75/.661,
  relèvement capsule .023 et grille .55. Le reçu contient chaque avertissement
  et la vue correspondante, même si le contrôle natif historique tolère une
  vue élevée. C'est un proxy rayons/surfaces, pas une preuve de collision,
  d'appui, de trajectoire, ni un verdict esthétique.
- `--coplanar-mesh` répète 1–24 noms exacts de maillage **sélectionnés par
  l'auteur**, pas tout le GLB. Budgets bornés par maillage : 2 000 000 paires
  AABB positives et 5 000 000 paires de plan, tolérance plane 1e-6 m et aire
  projetée minimale 1e-6 m². Le diagnostic local distingue les paires dans
  le même sens et les opposées, avec aire positive cumulée par paires (non-union).
  Les surfaces cachées et raccords voulus peuvent apparaître. Pas de preuve
  d'absence générale de z-fighting. Choisir en priorité coins de tiroirs,
  plans de tables et détails visibles plausibles ; ne pas en faire un gate.
- Les deux outils refusent les géométries ambiguës/non baked : chaque maillage
  doit avoir un nœud racine actif unique et transformée identité (pas de
  parent, animation/skin/morph/extension de nœud); les placements de séries
  du plan restent distincts et ne sont **pas** analysés entre eux par le
  probe coplanaire intra-lot. Le reçu contrôle précisément le SHA de l'asset
  et du contrat/sélection, le schéma, la couverture et les compteurs, enregistre
  les versions et SHA des dépendances, les fichiers et les temps. Les dépendances indirectes (dont capsule_route pour les pieds) sont vérifiées avant et après le processus ; une modification concurrente rend le diagnostic unavailable. Un diagnostic
  demandé mais non exécuté ou échoué est **unavailable** avec raison, distinct
  d'un résultat **completed** avec zéro avertissement. La console imprime
  aussi l'état des options demandées. Aucun de ces compteurs ne se convertit
  en `flagged` natif, qui reste `null` pour ces états. Les drapeaux historiques
  et les trois champs faux de QA/publication sont inchangés.

Le test de contrat offline est autonome; l'intégration CLI synthétique utilise
explicitement le toolkit épinglé (définir `AINCRAD_TEST_TOOLKIT` vers sa copie
locale complète). Sans cette variable ce seul test est marqué skipped;
aucune récupération réseau automatique. Les témoins comprennent appui étage
haut, macro trop basse, maillage translaté/parenté, transformation ambiguë,
rapport faux SHA, avertissement coplanaire same-facing, contact opposé, et
absence d'outil. Les recettes anciennes sont conservées à leurs pins exacts.

### Parité observée sur E05219

[Reçu de comparaison](../tests/prevol_recette_native_001_optional_evidence.json)
sur le candidat exact `f627264accc5c50dcf9b313244ae0694bf7eb0a3` (sans
Blender, sans jeu) : 10 états historiques identiques, 17 rapports/logs
SHA identiques, quatre empreintes d'entrée identiques, puis 31 vues pieds
sans avertissement et six maillages coplanaires sélectionnés avec zéro paire
same-facing. Cela ne signifie pas zéro paire de contact opposé, ni absence
générale de z-fighting. Somme des processus externes baseline 87,21 s,
surcoût options réel local 0.249 s + 1.133 s (ne pas extrapoler à 19 745
maisons). Les 14 tests passent avec la dépendance explicite, dont appel CLI
synthétique positif et avertissements non transformés en gate.

### Convention de rotation des séries (correctif diagnostic)

La pose native utilise `Basis(Vector3.UP, -angle)` ; la convention locale
du diagnostic caméra applique au contraire `yaw` dans le sens positif
(x'=cx+sz, z'=-sx+cz). L'adaptateur doit donc transmettre `-angle`,
sans changer l'angle zéro. Le moteur, les maillages et les plans sont inchangés.
Le témoin synthétique utilise un GLB asymétrique translaté et des angles
±0,65 rad : centre manqué avant, hit à 1,20 m après ; zéro inchangé.
16 tests passent (dont les 14 précédents). [Reçu comparatif](../tests/prevol_camera_yaw_001_evidence.json) :
E00069 mêmes octets, trois centres manqués avant et zéro après, les autres
états identiques ; E05219 exact, 31 centres avant et après, quatre distances
modifiées mais mêmes objets. Aucune requalification des anciens reçus,
aucune validation native ou artistique déduite des résultats de ce diagnostic.
