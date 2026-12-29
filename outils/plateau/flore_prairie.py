"""Les nappes de la prairie de l'ouest, leur écrin et le débouché du déversoir."""

from math import hypot, sin, cos, pi
from bosquets import Station
from escales import AIGUILLES, ANSE_SOURCES, TABLES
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
        # Le sentier de la halte reste praticable dans la crique sud et
        # les deux fenêtres sur les Sources conservent leur dégagement.
        if hypot(x + 848, z - 1694.35) < 59 and abs(x + 848 - 0.285 * (z - 1694.35)) < 11.9 + r:
            return False
        if hypot(x + 1302.0, z - 1677.9) < 42.5 + r:
            return False
        if r > 0 and -1502 < x < -677 and 1196 < z < 1813:
            # Lisières en dents de scie et deux langues de pâture en lumière.
            u = x + 996.0
            lisiere = 1641 + 0.061 * u + 12.28 * sin(0.022 * u + 0.61) + 3.62 * cos(0.067 * u)
            if abs(z - lisiere) < (8.83 + 11.7 * cos(0.034 * u + 0.9)) and x < -854:
                return False
            if abs(z - 1505 - 0.18 * u - 17.5 * sin(0.031 * u)) < 14.5 and x > -1142:
                return False
            if abs(z - 1427 + 0.231 * u + 7.13 * sin(0.037 * u)) < 9.5 and x < -961:
                return False
            if hypot((x + 972.0) / 59.0, (z - 1683.0) / 49.0) < 1.0:
                return False
            if hypot((x + 1121.0) / 53.0, (z - 1582.0) / 45.0) < 1.0:
                return False
            if hypot((x + 1215.0) / 102.0, (z - 1657.0) / 42.0) < 1.0:
                return False
            if hypot((x + 1023.0) / 74.0, (z - 1446.0) / 21.0) < 1.0:
                return False
        if -876 < x < -772 and 1691 < z < 1780 and r > 1.8:
            return False
        if any(hypot(x - a, z - b) < w + 2.0 for a, b, w in aiguilles):
            return False
        return not any(hypot(x - a, z - b) < max(5.5, w * 0.19) + 2.5 * r for a, b, w in pointes)

    s = Station("001/gradins-boises", libre)
    # Laisser une coulée de lumière entre les haies, de l'anse à la ligne du ciel.
    for ligne, d, r, essences in (
        (
            [(-1440, 1536), (-1372, 1436), (-1228, 1394), (-1145, 1333), (-1080, 1297), (-928, 1314)],
            72.62,
            3.98,
            CONIFERES,
        ),
        (
            [(-1342, 1556), (-1197, 1582), (-1118, 1503), (-1049, 1454), (-928, 1447), (-789, 1465)],
            50.7,
            2.77,
            CONIFERES,
        ),
        (
            [(-1142, 1799), (-1082, 1706), (-1054, 1614), (-979, 1558), (-907, 1563), (-826, 1547)],
            38.6,
            2.4,
            CONIFERES,
        ),
        (
            [(-1028, 1709), (-980, 1652), (-946, 1622), (-890, 1614), (-835, 1593), (-785, 1536)],
            29.4,
            2.16,
            CONIFERES,
        ),
        (
            [(-994, 1734), (-951, 1704), (-934, 1671), (-880, 1647), (-834, 1636), (-777, 1606)],
            26.4,
            2.16,
            CONIFERES,
        ),
        ([(-947, 1747), (-988, 1776), (-1063, 1770), (-1172, 1754), (-1268, 1803)], 41.7, 2.44, CONIFERES),
        ([(-1073, 1803), (-1012, 1835), (-968, 1839), (-890, 1817), (-874, 1773)], 19.4, 2.128, CONIFERES),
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
        densite = 0.596 if r > 3.32 else 0.459
        if essences == CONIFERES and ligne[0][0] < -780:
            d *= 0.694
        s.bande(ligne, d, r, essences, densite, 0.834)
    for ligne in (
        [(-1146, 1524), (-1048, 1493), (-961, 1470), (-850, 1452), (-804, 1441)],
        [(-1150, 1440), (-1098, 1472), (-987, 1464)],
        [(-1361, 1347), (-1310, 1290), (-1230, 1275), (-1186, 1236)],
        [(-1344, 1647), (-1259, 1691), (-1188, 1738), (-1054, 1782)],
        [(-1054, 1636), (-981, 1603), (-912, 1614), (-877, 1620)],
        [(-927, 1716), (-952, 1796), (-984, 1823), (-1012, 1813)],
        [(-958, 1347), (-872, 1377), (-842, 1353), (-749, 1365)],
        [(-852, 1614), (-778, 1610), (-700, 1587)],
    ):
        s.bande(ligne, 17.42, 2.966, (8, 8, 8, 10, 10, 18, 18), 0.979, 0.665)
    s.planter(semis, "sillage")

    # Lignes de flèches sombres à travers les versants en biais.
    # Les brèches restent assez larges pour retrouver le lac à pied.
    bordure = Station("001/prairie/bandes-etroites", lambda x, z, r: libre(x, z, 0.0))
    for courbe, largeur, rayon in (
        ([(-1038, 1521), (-988, 1517), (-929, 1487), (-836, 1442), (-809, 1452)], 24.0, 3.32),
        ([(-1046, 1530), (-1008, 1551), (-965, 1544), (-933, 1549)], 19.4, 2.1),
        ([(-928, 1541), (-886, 1533), (-849, 1517), (-800, 1504)], 12.2, 2.26),
        ([(-884, 1562), (-818, 1538), (-762, 1512)], 11.92, 1.96),
        ([(-955, 1600), (-937, 1605), (-892, 1593), (-856, 1578), (-819, 1571)], 15.0, 2.11),
        ([(-1026, 1739), (-992, 1716), (-960, 1714), (-931, 1691), (-889, 1656)], 8.8, 1.589),
        ([(-927, 1717), (-919, 1697), (-893, 1681)], 4.71, 1.549),
        ([(-898, 1666), (-875, 1658), (-845, 1647), (-790, 1616)], 9.56, 1.739),
        ([(-845, 1633), (-794, 1622), (-752, 1605)], 13.6, 1.31),
        ([(-1198, 1841), (-1136, 1836), (-1102, 1776), (-1094, 1736)], 16.72, 2.65),
    ):
        bordure.bande(courbe, largeur, rayon, (8, 8, 8, 8, 8, 10, 10, 18), 1.81, 0.591)
    bordure.planter(semis, "aiguilles")

    # Rythme brisé côté bois. La langue d'eau, les iris et la vue sud demeurent.
    s = Station("001/anse", libre)
    cx, cz = local(*ANSE_SOURCES[:2])
    a, b, _, _, angle = ANSE_SOURCES[2:]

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
