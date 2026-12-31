# Inventaire des bâtiments hors Cité du Départ, plateau 001

Étude GOLD-R&D distincte de l'inventaire figé de 19 745 maisons de la Cité. Aucun intérieur supplémentaire n'est déclaré créé ou validé. Ce registre est une liste de production à examiner, pas une source canonique et pas un registre d'adresses runtime.

## Résultat reproductible

Source Git : `3152cc91f3e71c7079802f317763c90c51856031`. Analyse de 25 443 poses LOD0 réelles et des 10 corps du hameau Horunka.

| Zone | Parcelles candidates | À relever | Exclusions / déjà équipées |
|---|---:|---:|---|
| Tolbana | 28 | 2 lots Cantons | 10 poses équipées, 1 galerie, 1 roulotte |
| Medai | 10 | 0 | 1 boutique attestée |
| Rēzeru | 8 | 0 | 0 |
| Horunka | 0 | 0 | 10 bâtiments avec logis |
| Confins | 0 | 3 annexes F003/F005 | aucun autre bâtiment autonome identifié |

Les 46 parcelles constituent le complément directement éligible. Si la portée élargie est retenue, base de travail 19 745 + 46 = 19 791, **avant** les cinq cas distincts à relever; ces derniers ne sont pas cinq maisons certaines. Les 10 poses équipées de Tolbana correspondent à 9 intérieurs : le fournil PainChaud et l'éolienne Eolienne0 relèvent du même Carillon. Horunka : les 10 IDs de quartier.json, les 10 clés de logis.json et les 10 nœuds Maison_* du GLB correspondent exactement. Le village est déjà équipé selon son propre système, non une nouvelle carte intérieure autonome; toute migration de ces lieux est exclue de ce chantier.

## Preuves / définition

- Les parcelles E viennent de la ligne d'implantations.csv, avec corrections QUAIS et offset (2834,-218) du code bati_plan.py. Correspondance nom de famille + centroïde dans le vrai lot LOD0 à < 0,01 m, une seule correspondance. Aucun ajout de Cite/Rue/Logette. Les 46 IDs numériques proposés 100000+rang n'ont aucun conflit avec les 34 IDs de registres réellement présents à ce commit. Avant attribution, relire les registres et respecter les IDs réservés; le CSV n'est pas publié comme registre moteur.
- TolPignon et TolBeffroi : exclusions lueurs/beffroi, cf. logis_tilleul.LISTE; LogisTerrasse : reliure. Eolienne0..2 : carillon/huilerie/papeterie, cf. tour_meuniere.ancrage. Ferme/écurie/grange : registre existant. PainChaud partage l'accès Carillon. La boutique Medai est attestée L034, repères.csv, même si sa façade est extrapolée. Pas de nouvelle mission sur ce lieu connu.
- Tol/Med : dimensions nominales des murs, baies principales +Z, hauteurs et nombre de niveaux issus bati_bourgs.TOL/MED/habitation et vantaux, transformés par les 16 flottants LOD0. Une ouverture latérale existante doit être examinée avant construction. Centre de seuil nominal, pas un test de capsule, de sol, d'approche ou une mesure intérieure.
- Reze : seuil latéral et vertical PIERRES, largeur/hauteur source vantaux, enveloppe et hauteur des murs RUE. Ne pas déduire arbitrairement un nombre de niveaux : cases vides = à relever. La marche physique et le seuil doivent être vérifiés.
- Cantons : deux poses distinctes, chacune trois volumes architecturaux; absence de preuve d'entrées séparées. Relevé manuel par façade/porte, sans compte par volume ni IDs runtime. LogeHaute est galerie entre pâtés, pas une maison.
- Cabane de pêche F005 et deux remises du port F003 : localisation issue de propositions de lecteurs, pas de canon. Leur présence dans le jeu est vérifiée; classées annexes à relever plutôt que maisons résidentielles. Roulotte mobile exclue. Tour/seuil du labyrinthe, aqueduc, vestiges, belvédère, escaliers, bancs, jardins, meules et accessoires écartés. Le rapport liste chaque modèle hors-ville écarté et échoue si un modèle nouveau non classé apparaît dans ces banques.
- Les X-* identifient les poses nommées par modèle et coordonnées cm; changement de position demande réconciliation au lieu de créer une adresse supplémentaire. H-* identifie les bâtiments Horunka. Les E gardent le rang source d'origine, comme la Cité.

## Protocole et reproductibilité

Exécuter depuis une copie contenant le GLB Horunka identique au blob Git sélectionné (vérification hash-object avant analyse du seul chunk JSON, aucune géométrie GLB chargée en mémoire). Pas d'import Godot, pas de Blender, pas de nouveau checkout. Le reste est lu par Git show au commit demandé, et les sha256 des blobs sont dans la preuve. L'inventaire n'écrit que dans --sortie.

```sh
python -B outils/plateau/test_inventaire_hors_cite_001.py
python -B outils/plateau/inventaire_hors_cite_001.py --repo . --ref 3152cc91f3e71c7079802f317763c90c51856031 --sortie /tmp/inventaire-hors-cite
```

6 tests unitaires (transform, match exact, ambiguïté, absence, stabilité, intégrité de lot). SHA-256 du **jeu des 74 identifiants** : 19ca69ecbd698e3b862c09e6521fc7a0d2762b3765152dd611934bdd1db84dca. Ces 74 lignes ne sont pas 74 maisons nouvelles. Le snapshot CSV/JSON est un témoin; relancer si source modifiée et comparer les IDs, les preuves et les ouvertures avant de modifier le périmètre.

## Limites

Ce travail couvre les implantations LOD0 et Horunka réellement livrés à ce commit, non des lieux non modélisés, ni des autres versions du plan, ni tous les supposés logements du récit. Pas de géométrie intérieure inventée, aucune validation graphique, aucune mise à jour des compteurs de livraison. Avant de mettre en production un candidat : branche indépendante, identité du plan, relevé de toutes les portes/fenêtres, contrôle physique, carte séparée E, sortie et reprise, revue graphique GOLD-R&D. Réserver explicitement les cinq cas non résolus puis étendre l'inventaire si une entrée autonome est prouvée.
