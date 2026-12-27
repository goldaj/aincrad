# AC-001-001 · Le cadre de la carte arrive-t-il intact à l’atelier ?

**Plan de contrôle des données, 27 décembre 2026.** La V2 est déjà publiée et a déjà subi ses propres tests. Ce contrôle porte sur une nouvelle chaîne d’extraction. Il ne constitue pas un essai à l’aveugle de la carte.

## Question et critère de décision

Pour une même sélection, le lecteur HTML et un outil hors navigateur doivent désigner le même terrain, les mêmes objets et les mêmes appuis documentaires. Une inversion nord-sud, un décalage d’un rang dans le CSV ou une différence d’interpolation pourrait déplacer une maison en passant du plan à la maquette.

**Hypothèse** — Avec toutes les origines visibles, la nouvelle extraction reproduit les données métriques et la provenance du relevé de référence. La mesure principale est le nombre de différences hors tolérance. Pour accepter le transfert sur le corpus, exiger **zéro différence**, les effectifs complets et le rejet des témoins altérés. Ne pas modifier le seuil après lecture des résultats.

## Population et mesures fixées avant comparaison

La référence est l’édition `001-v2` du [lecteur publié](https://github.com/goldaj/aincrad/tree/b4e6d85c1bb8508724a9db30bba13c40e0d05bf6/docs/cartes/001-v2). Le programme Node exécute ses véritables fonctions `indexEmprises`, `RELIEF.alt` et `relever().extract()`. Python lit les deux CSV et le R16, sans décoder les tables JavaScript. Les deux parcours partagent des données de conception, ils ne sont pas deux observations indépendantes de l’œuvre.

1. Comparer les **22 760** lignes d’implantation en ordre original. Pour chaque objet, exiger les mêmes identifiant E, catégorie, forme, coordonnées, largeur, profondeur et angle. Pour la hauteur interpolée avant arrondi, admettre une erreur absolue au plus égale à **0,00001 m**, sans composante relative. Elle couvre les opérations en virgule flottante bien en deçà du centimètre de stockage. Aucune valeur non finie n’est admissible.
2. Centrer les trois carrés du lecteur, de **100, 250 et 500 m** de côté, sur les **122** fiches du registre, y compris le centre du disque. Soit **366** comparaisons de structure JSON. Le repère général `plateau` sert de centre, jamais d’objet local. Comparer sans tolérance, indépendamment de la mise en forme et de l’ordre des clés, les champs et valeurs, l’ordre des listes, les centres inclus bord compris, le terrain arrondi au centimètre, les absences de données, les textes et identifiants de provenance. Aucune couche d’origine masquée.
3. Vérifier par altération en mémoire que le comparateur rejette au minimum une coordonnée sud inversée, une altitude décalée de 1 mm, un objet supprimé, une référence de lecture changée et un nœud hors disque remplacé par zéro. Ces témoins n’écrivent rien dans le corpus.

Il s’agit d’un recensement déterministe de ces unités. Les cadres se recoupent. Pas d’inférence statistique, d’intervalle de confiance ou d’extrapolation à d’autres coordonnées. Une correspondance exacte n’implique aucune certitude canonique ou physique.

## Exécution et réplication

Geler les entrées, le protocole et le code dans Git. Enregistrer un manifeste incluant les empreintes des fichiers avant la comparaison. Les fichiers texte sont comparés en UTF-8 avec fins de ligne LF, les binaires octet par octet. Effectuer un passage local et une reproduction depuis les fichiers d’un état Git propre, sur le même poste. Python 3.10+ et Node 24, sans accès réseau pendant le contrôle. Conserver les résultats agrégés et les empreintes, laisser les grands tableaux de travail hors du dépôt. Un comparateur CSV externe est un contrôle auxiliaire facultatif.

Arrêter en cas de fichier absent, d’empreinte erronée, de structure illisible ou de témoin non détecté. Terminer l’inventaire des différences mesurables sinon. En cas d’écart, conserver le résultat défavorable, expliquer la correction et identifier séparément toute relance. Un résultat favorable ne concerne ni la surface entre deux nœuds en 3D, ni les collisions, ni les choix de forme du château.
