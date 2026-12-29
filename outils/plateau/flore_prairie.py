"""Les nappes de la prairie de l'ouest, leur écrin et le débouché du déversoir."""

from math import hypot, sin, cos, pi
from bosquets import Station
from escales import AIGUILLES, BASSIN, TABLES
from prairie_ouest import HAUTEURS
from terrain import local

# Épinements par vagues sur le versant, aulnaie en fond d'anse,
# buissons et fleurs rasantes autour du champ de l'ouest.
CONIFERES = (8, 8, 8, 9, 10, 10, 13)
CEPEES = (19, 19, 15, 12, 16, 5)
AULNAIE = (11, 12, 12, 13, 18, 18, 15)
OUVERT = (13, 15, 19, 5, 1, 16)


def peupler(semis):
    pointes = []
    for nom, (x, z, y, w, d, h, b, *_) in {**TABLES, **HAUTEURS}.items():
        u, v = local(x, z)
        pointes.append((u + b, v - (0.26 * b if nom in HAUTEURS else 0.0), min(w, d)))
    aiguilles = [(*local(a, b), r) for a, b, r in AIGUILLES]

    def libre(x, z, r):
        if any(hypot(x - a, z - b) < w + 2.0 for a, b, w in aiguilles):
            return False
        return not any(hypot(x - a, z - b) < max(5.5, w * 0.19) + 2.5 * r for a, b, w in pointes)

    s = Station("001/gradins-boises", libre)
    # Laisser une coulée de lumière entre les haies, de l'anse à la ligne du ciel.
    for ligne, d, r, essences in (
        ([(-1310, 1734), (-1228, 1671), (-1186, 1691), (-1088, 1676), (-1063, 1657)], 44.0, 3.81, CONIFERES),
        ([(-1306, 1719), (-1220, 1708), (-1158, 1697), (-1065, 1701), (-1024, 1692)], 36.0, 3.25, CEPEES),
        ([(-1180, 1519), (-1068, 1576), (-971, 1604), (-921, 1568), (-846, 1527)], 46.0, 4.18, CONIFERES),
        ([(-1060, 1565), (-985, 1588), (-909, 1528)], 21.0, 3.74, OUVERT),
        ([(-1227, 1829), (-1144, 1812), (-1066, 1851), (-995, 1830)], 28.0, 4.51, CONIFERES),
        ([(-1093, 1710), (-1007, 1674), (-957, 1680)], 22.0, 2.74, CONIFERES),
        ([(-998, 1751), (-945, 1733), (-911, 1749), (-897, 1744)], 17.0, 3.58, AULNAIE),
        ([(-939, 1683), (-898, 1662), (-859, 1659), (-816, 1644), (-793, 1654)], 24.0, 3.95, CONIFERES),
        ([(-832, 1649), (-771, 1654), (-737, 1632)], 23.0, 3.14, AULNAIE),
        ([(-684, 1511), (-602, 1546), (-536, 1532), (-466, 1498)], 18.0, 3.3, OUVERT),
        ([(-661, 1543), (-642, 1551), (-587, 1520)], 19.0, 3.92, CONIFERES),
        ([(-746, 1883), (-824, 1941), (-916, 1937)], 18.0, 4.38, CONIFERES),
        ([(-794, 1910), (-726, 1852), (-686, 1860)], 17.0, 2.68, CEPEES),
        ([(-664, 1689), (-686, 1676), (-749, 1672)], 17.0, 3.42, OUVERT),
        ([(-604, 1698), (-547, 1722), (-512, 1735)], 14.0, 3.15, CONIFERES),
        ([(-529, 1602), (-463, 1574), (-404, 1567)], 21.0, 3.16, CEPEES),
        ([(-362, 1618), (-382, 1605), (-442, 1606)], 14.0, 2.21, OUVERT),
        ([(-436, 1668), (-458, 1661), (-478, 1658)], 12.0, 2.53, OUVERT),
        ([(-324, 1712), (-286, 1715), (-246, 1754)], 13.0, 2.89, OUVERT),
        ([(-259, 1617), (-236, 1613), (-218, 1601)], 12.0, 2.14, CEPEES),
        ([(-287, 1693), (-262, 1692), (-247, 1699)], 9.0, 1.84, CEPEES),
        ([(-228, 1641), (-232, 1630), (-256, 1625)], 6.4, 1.73, OUVERT),
    ):
        s.bande(ligne, d, r, essences, 1.29)
    s.planter(semis, "sillage")

    # Rythme brisé côté bois. La langue d'eau, les iris et la vue sud demeurent.
    s = Station("001/anse", libre)
    cx, cz = local(*BASSIN[:2])
    a, b, _, _, angle = BASSIN[2:]

    def bord(t, d):
        u = (a + d) * cos(t)
        v = (b + d) * sin(t)
        return cx + u * cos(angle) - v * sin(angle), cz + u * sin(angle) + v * cos(angle)

    for debut, fin, appui, e, n, p in (
        (166, 248, 14, 3.54, 34, AULNAIE),
        (194, 201, 21, 4.76, 9, CONIFERES),
        (237, 307, 23, 3.11, 36, OUVERT),
        (287, 358, 16, 3.33, 26, AULNAIE),
        (125, 179, 8, 1.53, 21, CEPEES),
        (6, 24, 16, 1.75, 9, CEPEES),
    ):
        for _ in range(n):
            t = s.r.uniform(debut, fin) * pi / 180
            x, z = bord(t, s.r.uniform(0.61, 1.28) * appui)
            s.pied(x, z, s.r.uniform(0.436, 1.31) * e, s.r.choice(p))
    for k in range(54):
        t = s.r.uniform(104, 369) * pi / 180
        u, v = bord(t, s.r.uniform(6.0, 10.0))
        taille = s.r.uniform(0.7, 1.46)
        s.touffe(
            u, v, 1.79, 1.37, s.r.randint(10, 21), ("Iris", "Anemone", "Ronce", "Fougere", "Avoine"), taille, t
        )
        if k % 4 == 0:
            s.semer(u, v, taille * 1.6, "Calcaire" if k % 3 else "Schiste", t)
    s.planter(semis, "arriere-berge")
    # Les mêmes variétés passent du plein soleil à la marge du chemin.
    s = Station("001/alpage")
    for x, z, n, rx, rz, e, flore in (
        (-207.14, 1659.4, 33, 1.27, 0.68, 0.97, ("Aster", "Anemone", "Aster", "Trefle", "Avoine")),
        (-208, 1664.34, 41, 2.4, 0.61, 0.89, ("Trefle", "Achillee", "Aster", "Avoine")),
        (-209.7, 1658.2, 38, 1.62, 1.15, 0.88, ("Aster", "Bruyere", "Trefle")),
        (-212.0, 1665.4, 55, 2.7, 0.89, 1.06, ("Genet", "Bruyere", "Trefle", "Achillee")),
        (-216, 1654.7, 71, 4.0, 1.29, 1.22, ("Aster", "Avoine", "Genet", "Bruyere")),
        (-227.3, 1662.46, 59, 3.2, 1.16, 0.83, ("Aster", "Trefle", "Achillee")),
        (-233.7, 1670, 92, 4.13, 1.31, 1.21, ("Doree", "Bruyere", "Aster")),
        (-221, 1676.4, 87, 3.27, 1.68, 1.13, ("Achillee", "Avoine", "Trefle", "Aster")),
        (-217, 1660.4, 29, 1.29, 0.87, 0.61, ("Trefle", "Trefle", "Doree")),
        (-240, 1644.4, 96, 7.3, 2.87, 0.95, ("Aster", "Anemone", "Doree", "Trefle")),
        (-245, 1672, 71, 8.52, 1.98, 0.97, ("Bruyere", "Aster", "Avoine")),
    ):
        s.touffe(x, z, rx, rz, n, flore, e, s.r.uniform(-0.45, 0.41))
    for x, z, t in (
        (-208.7, 1661.83, 0.232),
        (-215.67, 1660.9, 0.39),
        (-211.6, 1663.08, 0.32),
        (-222.9, 1657.3, 0.51),
        (-236.0, 1654.0, 1.23),
    ):
        for i in range(6):
            s.semer(
                x + s.r.gauss(0, t),
                z + s.r.gauss(0, t * 0.7),
                t * (1.15 if not i else s.r.uniform(0.24, 0.69)),
                "Galet" if i else "Calcaire",
            )
    s.planter(semis, "herbages")
