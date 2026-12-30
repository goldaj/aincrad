---
name: aincrad-cartographie
description: "Réviser une carte 2D d’Aincrad, intégrer une nouvelle source au bon plateau, corriger une implantation, un trajet, un relief ou une tuile, préparer un relevé de quartier et vérifier ce qui passe dans le lecteur. À employer pour les atlas, leur fabrication et les contrôles de provenance de ce dépôt."
---

# Cartographie d’Aincrad

Travailler depuis la racine du dépôt. Lire [les règles](../../../AGENTS.md) et [le journal](../../../docs/journal/README.md) avant de modifier les fichiers. Vérifier la branche et les changements en cours. Utiliser des outils hors écran et des fichiers de travail séparés sur D: sur le poste du projet.

## Établir ce qui change

1. Identifier le monde et le plateau sur le document original. Distinguer une salle au niveau 20 d’une tour du plateau 20. Ne jamais corriger globalement une numérotation française. Pour une nouvelle source, retrouver le passage lu ou le plan observé, son édition et ses limites.
2. Appliquer la priorité de SAO 1 et de la série principale, japonais en premier dans chaque œuvre. Garder la proportion de la Cité du Départ retenue dans [la décision de référence](../../../docs/sources/cite-depart.md) tant que le même passage original ne la corrige pas. Pour l’apparence, suivre d’abord les images de l’animé, même si le texte japonais diffère. Garder la version écrite visible avec sa provenance. Cette règle de dessin ne déplace ni le lieu ni son emprise. Identifier les ajouts de fans puis les extrapolations.
3. Enregistrer les variantes dans les dossiers documentaires. Garder une seule implantation dans le lecteur. Qualifier séparément l’existence du motif, ses mesures, sa position et ses matériaux. Une belle vue de projet ne constitue pas un nouveau témoignage.

Pour vérifier un ensemble d’images, [contrôler le fonds privé](../../../outils/README.md#cadrer-un-lieu-emblématique) et ses ajouts. Examiner aussi les plans dont le lieu demeure incertain. Documenter l’association au bon monde avant tout report sur la carte. Associer le lien direct au constat dans la fiche d’étage et la fiche source, sans créer de seconde galerie.

## Retoucher dans la bonne couche

Identifier l’édition active et lire sa notice de fabrication, [001-v2](../../../docs/cartes/001-v2/fabrication/README.md) ou [002-v1](../../../docs/cartes/002-v1/fabrication/README.md). Pour une nouvelle dalle, partir des [superficies retenues](../../../docs/cartes/superficies.md#les-100-étages), fixer le diamètre et vérifier les aplombs d’accès. Les hauteurs des deux plateaux ont des zéros distincts. Distinguer le cadre du fond peint, le cercle du plateau et la marge du tirage. Pour une retouche locale, repérer la fiche et les tuiles affectées. Exemple sur le premier plateau, à adapter à la portée réelle du dessin.

```powershell
python -B outils/aincrad.py inventaire horunka
python -B outils/aincrad.py tuiles --lieu horunka --cote 250 --marge 25
```

- Modifier les registres et le fichier de composition du repère à la source. Pour ces deux éditions, les arbitrages vont dans `fabrication/choix.py`. Respecter les identifiants L, C et F. Les numéros E sont des rangs locaux qui peuvent changer après une nouvelle implantation.
- Pour un déplacement, couvrir les anciens et nouveaux cadres, ombres incluses. Utiliser d’abord le rendu local. Avant publication, synchroniser les tableaux, le relief, les profils, les tirages, le lecteur autonome et l’archive affectés. Ne jamais retoucher directement les tableaux JS compactés.
- Pour une autre édition, sélectionner son descripteur avec `--carte chemin/edition`, par exemple `--carte docs/cartes/002-v1`, avant la commande. Vérifier la convention des axes et les unités. Une donnée absente au bord du plateau doit rester absente.

Pour réemployer les [outils de dessin](../../../outils/cartographie/), conserver les paramètres du lieu dans son édition. Vérifier les points du bord, les emprises et le raccord des niveaux. Le [contrôle de la carte 002](../../../docs/cartes/002-v1/fabrication/controles.md) fournit un exemple de comparaison des lecteurs et du relevé de quartier.

## Prouver la retouche

Appliquer les [contrôles adaptés](../../../outils/README.md) et ceux de la notice de l’édition. Comparer les relevés avant et après sur la zone modifiée. Contrôler au moins un voisin inchangé, la circulation, les vues lointaines et rapprochées et les calques d’origine. Signaler les limites des tests. Pour une mesure à enjeu, utiliser le [protocole de recherche](../../../PROJECT_TOOLKIT.md). Ne jamais mettre à jour une empreinte de référence uniquement pour faire passer un test.

Garder le journal et les liens publics à jour. Consigner ce qui a changé et ce qui reste conjectural. Pour une maquette, transmettre l’édition, le commit et l’export `aincrad.zone/1` à `$aincrad-volumes`.
