"""Col des deux vallées. Les écarts aux repères du plan sont en mètres.

Le col et ce petit sorbier battu par le vent sont des choix du projet.
Les trois bouquets se repèrent sur le plan V2, de la fourche à la crête.
"""

from math import atan, cos, radians, sin, tau
import random

from flore_especes import ARBRES, SOL


COL = "col-deux-vallees"
FOURCHE = (164.36, -2330.46)
TALUS = (167.1, -2369.57)
CRETE = (164.20, -2395.55)
# Une variante de forme garde l'indice de la silhouette physique parente.
# Les gabarits de toutes les autres essences restent à leur place dans FL01.
PARENT = next(i for i, a in enumerate(ARBRES) if a.nom == "Aubepine")
SORBIER = ARBRES[PARENT]._replace(nom="Sorbier", graine=51431, port="fruit",
                                 ecorce="948377", fronde="506a3a", revers="aac355")
RAYON = 2.3125
ANGLE = atan(.38)  # même axe positif que rendu/vent.gdshaderinc


def accotements():
    """Les mottes se raréfient en aval des pierres. Chaque poche a sa propre graine."""
    # Est, sud, rayon, roche et rotation. Les schistes se relèvent dans
    # le vent. Au carrefour c'est un feuillet bas entre les anémones existantes.
    eclats = (
        (FOURCHE, -.15,  .35, .76, "Calcaire",  19),
        (FOURCHE,  .53, -.71, .47, "Schiste",   37),
        (FOURCHE, 1.48, -.82, .29, "Galet",    -11),
        (FOURCHE, -.93, 1.16, .22, "Calcaire",  86),
        (CRETE,  -1.32, -.71, .94, "Calcaire",  15),
        (CRETE,  -2.94,-1.47, 1.1, "Schiste",   26),
        (CRETE,  -3.27,  .07, .47, "Galet",    117),
        (CRETE,  -4.13,-2.16, .32, "Calcaire",  68),
        (CRETE,  -1.29, 1.98, .58, "Schiste",   53),
        (CRETE,  -1.94, 2.74, .24, "Calcaire", 151),
        (CRETE,   1.17,-1.08, .55, "Galet",     51),
        (CRETE,   2.11,-1.49, .19, "Galet",    136),
    )
    for (x, z), dx, dz, r, nom, a in eclats:
        yield x+dx, z+dz, r, SOL.index(nom), radians(a)

    # Une traîne étroite dans la brèche. Une seule tache claire à mi-pente.
    # Un croissant de bruyère à l'abri des pierres sur la croupe.
    poches = (
        (FOURCHE, -.84,-1.51, 1.36, .51, .93, "Genet",    8),
        (FOURCHE, 1.82,  .43,  .87, .36, .74, "Avoine",   5),
        (FOURCHE, 2.72,-1.87, 2.03, .41, .96, "Genet",    9),
        (FOURCHE, 4.27,-1.39, 1.19, .45, .73, "Achillee", 6),
        (TALUS,   -.53, -.21, 1.17, .49, .82, "Bruyere",  8),
        (TALUS,   1.63, 1.13, 1.57, .64, .81, "Avoine",   7),
        (TALUS,   2.09, 1.62, 1.41, .63, .67, "Achillee", 5),
        (CRETE,  -6.31,-2.48, 1.96, .73, .81, "Avoine",   8),
        (CRETE,  -3.31,-3.31, 1.31, .49, .81, "Bruyere",  8),
        (CRETE,  -1.56,-2.52, 1.14, .43, .86, "Genet",    7),
        (CRETE,   -.12,-1.37,  .68, .21, .53, "Achillee", 4),
        (CRETE,   1.93, -.34,  .77, .31, .64, "Bruyere",  5),
        (CRETE,  -2.46, 1.05, 1.12, .43, .93, "Bruyere",  8),
        (CRETE,  -3.39, 1.84, 1.48, .85, .89, "Avoine",   8),
        (CRETE,   -.49, 2.91,  .88, .29, .84, "Bruyere",  5),
        (CRETE,    .74, 3.64, 1.11, .26, .71, "Achillee", 6),
        (CRETE,  -3.22, 5.17, 1.81, .61, .83, "Bruyere",  7),
        (CRETE,  -3.48, 7.03, 1.31, .47, .78, "Avoine",   4),
    )
    for repere, dx, dz, long, large, taille, nom, nombre in poches:
        rng = random.Random(round(dx*1e4+dz*1e5))
        debut = rng.random()*tau
        for i in range(nombre):
            d = ((i+.5)/nombre)**.5
            a = debut+i*2.39996+rng.uniform(-.26, .26)
            u, v = d*long*cos(a), d*large*sin(a)
            x = dx+u*cos(ANGLE)-v*sin(ANGLE)
            z = dz+u*sin(ANGLE)+v*cos(ANGLE)
            r = taille*rng.uniform(.91, 1.36)*(1.-.37*d)
            yield repere[0]+x, repere[1]+z, r, SOL.index(nom), rng.random()*tau
