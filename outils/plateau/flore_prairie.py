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


def eclaircir(x, z, cle):
    """Ouvertures obliques sur l'anse. Un boisement reste un groupe vu depuis le sentier."""

    def relief(t, a, b):
        f = max(0.0, min(1.0, (t - a) / (b - a)))
        return 1.0 - f * f * (3.0 - 2.0 * f)

    def fuseau(u, v, a, b, derive=0.0):
        return relief(hypot((x - u) / a, (z - v - (x - u) * derive) / b), 0.61, 1.0)

    # La canopée est continue sur la rive est. Deux trouées sinueuses
    # au-dessus de la rive ouest font apparaître les reflets entre les pieds.
    u = x + 880.0
    pli = z - 1658.2 + u * 0.671 + 4.5 * sin(0.087 * u) + 1.52 * cos(0.178 * u)
    rive = relief(abs(pli), 11.6, 25.6) * relief(abs(u + 9.0), 45.0, 78.0)
    aval = fuseau(-920.0, 1696.5, 50.0, 26.0, -0.46)
    arc = fuseau(-870.0, 1651.0, 39.0, 23.0, -0.51)
    anse = fuseau(-819.0, 1624.0, 41.0, 29.0, -0.54)
    col = fuseau(-1004.0, 1605.0, 94.0, 37.0, -0.42)
    pre = fuseau(-1096.0, 1717.0, 114.0, 69.0, 0.05)
    crete = fuseau(-1169.0, 1761.0, 132.0, 55.0, -0.37)
    bas = fuseau(-962.0, 1813.0, 104.0, 33.0, -0.32)
    lointain = max(fuseau(-1236.0, 1377.0, 282.0, 167.0, 0.183), fuseau(-876.0, 1298.0, 199.0, 149.0, -0.436))
    # Les limites entre taillis, grands pins et sol nu varient de façon
    # continue. Garder des arbres isolés en amont et des houppiers entiers en rive.
    jour = max(
        0.744 * rive,
        0.803 * aval,
        0.578 * arc,
        0.397 * anse,
        0.64 * col,
        0.69 * pre,
        0.788 * crete,
        0.31 * bas,
        0.457 * lointain,
    )
    if jour <= 0.0:
        return 1.0
    groupe = (
        0.5
        + 0.237 * sin(0.302 * u - 0.151 * z)
        + 0.174 * cos(0.139 * x + 0.235 * z)
        + 0.089 * sin(0.701 * x + 0.387 * z)
    )
    choix = ((cle >> 9) % 397) / 397.0
    exposition = jour * (0.78 + 0.421 * groupe)
    if choix < exposition:
        return 0.0
    age = ((cle >> 16) % 283) / 283.0
    reduction = max(
        0.559 * rive,
        0.565 * aval,
        0.51 * arc,
        0.433 * anse,
        0.321 * col,
        0.38 * pre,
        0.36 * crete,
        0.363 * bas,
        0.34 * lointain,
    )
    return 1.0 - min(0.646, reduction * (0.681 + 0.471 * age + 0.169 * groupe))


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

    lisiere_des_pres(semis)


def lisiere_des_pres(semis):
    """Le pli de luzerne à l'ouest. Éboulis bas dans le creux, sous-bois dans les plis."""
    bord = Station("001/pres/liseres")
    # Les flèches sombres de l'est sont à contre-jour et deux peupliers
    # marquent le col. Les massifs plus bas portent des essences à port étalé.
    for ligne, larg, taille, essences, densite in [
        (
            [(-104.31, 1769.56), (-124.484, 1775.512), (-147.523, 1761.612), (-166.487, 1755.543)],
            7.317,
            1.107,
            (8, 8, 9, 10, 19, 8),
            0.487,
        ),
        (
            [(-167.49, 1755.992), (-174.166, 1756.47), (-181.19, 1758.91)],
            3.434,
            0.732,
            (15, 19, 12, 16, 19),
            0.641,
        ),
        (
            [(-185.746, 1782.109), (-179.979, 1781.199), (-154.71, 1789.674)],
            4.167,
            0.791,
            (1, 0, 19, 14, 15, 19),
            0.714,
        ),
        (
            [(-213.718, 1750.93), (-223.477, 1748.255), (-229.465, 1749.421)],
            3.345,
            0.814,
            (1, 12, 19, 15),
            0.682,
        ),
        (
            [(-235.712, 1756.335), (-250.226, 1753.873), (-262.721, 1759.418), (-276.97, 1764.889)],
            7.184,
            1.364,
            (2, 5, 14, 15, 16, 19, 19),
            0.531,
        ),
        (
            [(-14.97, 1953.259), (-40.983, 1963.22), (-72.183, 1939.771), (-88.61, 1928.19)],
            11.414,
            2.184,
            (5, 2, 2, 8, 9, 13),
            0.586,
        ),
        (
            [(-276.17, 1949.83), (-247.509, 1977.554), (-224.65, 1982.921)],
            9.182,
            1.823,
            (1, 13, 16, 18, 19),
            0.655,
        ),
    ]:
        bord.bande(ligne, larg, taille, essences, densite, 0.654)
    for x, z, e, g in [
        (-156.694, 1751.363, 1.062, 8),
        (-154.839, 1752.1, 1.724, 8),
        (-150.067, 1753.434, 1.847, 10),
        (-159.712, 1756.115, 0.943, 1),
        (-168.683, 1752.491, 0.841, 17),
        (-193.591, 1788.441, 1.43, 18),
        (-190.119, 1788.377, 1.623, 18),
        (-243.297, 1758.289, 1.546, 5),
        (-251.548, 1761.979, 1.694, 4),
        (-258.417, 1761.413, 1.957, 5),
    ]:
        bord.pied(x, z, e, g, 0.44)
    bord.planter(semis, "horizon-sud")
    # Depuis la sente, les premiers sapins masquent le pied du bois
    # lointain. Un mélange bas bouche les jours sans fermer le col.
    pin = Station("001/pres/carrefour")
    for x, z, e, g in [
        (-168.55, 1731.75, 1.41, 8),
        (-170.43, 1729.11, 1.289, 8),
        (-171.572, 1728.59, 1.437, 8),
        (-174.87, 1728.73, 1.063, 8),
        (-177.334, 1728.241, 0.749, 10),
        (-169.638, 1732.34, 1.583, 8),
        (-170.441, 1731.824, 1.067, 10),
        (-171.238, 1730.961, 1.453, 8),
        (-171.804, 1733.597, 1.203, 8),
        (-172.948, 1731.317, 1.436, 10),
        (-174.943, 1730.19, 1.137, 8),
        (-175.701, 1728.927, 0.974, 10),
        (-178.762, 1726.814, 0.787, 8),
        (-182.137, 1728.739, 0.518, 1),
        (-185.921, 1760.258, 1.134, 18),
        (-184.572, 1757.131, 0.999, 18),
        (-235.435, 1735.318, 0.865, 5),
        (-233.524, 1736.175, 1.01, 2),
        (-229.951, 1735.753, 0.798, 5),
        (-242.362, 1734.197, 1.186, 2),
        (-241.75, 1736.332, 0.784, 14),
        (-244.13, 1736.397, 1.198, 15),
        (-238.718, 1736.365, 1.226, 14),
    ]:
        pin.pied(x, z, e, g, 0.212)
    pin.planter(semis, "sillage")
    ourlet = Station("001/pres/ourlet")
    for chemin, e, densite, sortes in [
        ([(-161.36, 1731.12), (-169.71, 1730.2), (-175.36, 1728.7)], 1.018, 0.67, (8, 8, 19, 8, 19)),
        ([(-166.11, 1728.12), (-176.13, 1727.41), (-182.89, 1725.517)], 0.611, 0.691, (19, 19, 15, 3)),
        ([(-166.44, 1734.91), (-176.78, 1732.6)], 0.897, 0.624, (8, 8, 10, 4)),
        (
            [(-224.26, 1735.84), (-229.504, 1734.17), (-239.199, 1732.613), (-251.03, 1735.76)],
            0.784,
            0.774,
            (5, 2, 19, 19, 4),
        ),
        ([(-223.993, 1735.72), (-228.671, 1731.33), (-242.53, 1731.219)], 0.678, 0.673, (19, 15, 19, 5)),
        ([(-202.419, 1758.512), (-213.157, 1754.246), (-224.52, 1752.395)], 0.749, 0.584, (19, 10, 19, 14)),
    ]:
        ourlet.bande(chemin, 2.274, e, sortes, densite, 0.553)
    ourlet.planter(semis, "ourlet")
    roches = Station("001/pres/calcaires")
    for x, z, t, g in [
        (-202.701, 1692.751, 0.109, "Calcaire"),
        (-202.902, 1692.798, 0.088, "Galet"),
        (-200.921, 1694.071, 0.178, "Galet"),
        (-200.974, 1707.655, 0.281, "Calcaire"),
        (-201.536, 1708.346, 0.269, "Schiste"),
        (-203.576, 1707.272, 0.156, "Galet"),
        (-206.87, 1706.72, 0.174, "Galet"),
        (-209.455, 1707.089, 0.314, "Calcaire"),
        (-216.425, 1773.736, 0.958, "Calcaire"),
        (-217.243, 1773.151, 0.714, "Schiste"),
        (-211.392, 1770.248, 0.565, "Galet"),
        (-234.247, 1766.107, 0.561, "Calcaire"),
    ]:
        roches.semer(x, z, t, g)
    roches.planter(semis, "pierres-sud")
    pres = Station("001/pres/luzerne")
    rose = ("Aster", "Aster", "Bruyere", "Trefle", "Anemone")
    paille = ("Trefle", "Achillee", "Doree", "Genet")
    for x, z, rx, rz, n, especes, e in [
        (-200.653, 1692.903, 0.76, 0.553, 36, rose, 0.391),
        (-201.072, 1691.244, 0.597, 0.171, 33, ("Trefle", "Bruyere", "Trefle"), 0.384),
        (-202.052, 1691.769, 0.181, 0.141, 13, ("Trefle", "Aster"), 0.296),
        (-204.943, 1692.796, 0.243, 0.215, 8, ("Doree",), 0.274),
        (-205.561, 1691.307, 0.236, 0.298, 13, ("Trefle", "Bruyere"), 0.336),
        (-201.531, 1691.939, 0.38, 0.42, 17, ("Trefle", "Bruyere", "Trefle"), 0.516),
        (-201.693, 1691.649, 0.31, 0.309, 13, ("Aster", "Bruyere", "Trefle"), 0.388),
        (-202.432, 1691.451, 0.204, 0.197, 15, paille, 0.256),
        (-199.744, 1693.941, 0.641, 0.337, 21, ("Doree", "Achillee", "Trefle"), 0.296),
        (-200.258, 1693.251, 0.691, 0.358, 43, ("Trefle", "Scolopendre", "Myrtille"), 0.475),
        (-205.403, 1691.667, 0.434, 0.447, 19, rose, 0.277),
        (-206.211, 1691.723, 0.479, 0.53, 25, ("Trefle", "Achillee", "Scolopendre"), 0.34),
        (-205.655, 1693.208, 0.446, 0.338, 29, paille, 0.243),
        (-204.872, 1691.383, 0.277, 0.147, 20, paille, 0.236),
        (-206.814, 1694.644, 0.959, 0.204, 34, ("Trefle", "Bruyere", "Myrtille"), 0.422),
        (-199.345, 1691.792, 1.436, 0.212, 53, rose, 0.653),
        (-207.725, 1690.733, 1.553, 1.257, 52, rose, 0.714),
        (-194.157, 1710.12, 3.257, 2.114, 66, rose, 0.734),
        (-200.452, 1715.117, 3.826, 1.559, 72, rose, 0.583),
        (-215.297, 1707.861, 3.181, 1.942, 44, ("Anemone", "Aster", "Trefle"), 0.591),
        (-216.993, 1714.358, 3.611, 2.932, 81, ("Anemone", "Avoine", "Trefle"), 0.831),
        (-229.097, 1725.612, 9.183, 3.318, 237, rose, 0.715),
        (-187.459, 1727.961, 3.633, 6.918, 183, paille, 0.718),
        (-158.617, 1911.326, 8.935, 3.713, 87, ("Doree", "Avoine", "Genet"), 1.131),
    ]:
        pres.touffe(x, z, rx, rz, n, especes, e, pres.r.uniform(-0.619, 0.34))
    # Les touches bleues se faufilent entre les bruyères de la rive
    # gauche. Garder la bande de lumière centrale à hauteur de cheville.
    for x, z, e in [(-202.154, 1691.76, 0.393), (-202.085, 1691.926, 0.388), (-201.934, 1691.928, 0.384)]:
        pres.touffe(x, z, 0.123, 0.116, 9, ("Aster", "Myrtille", "Trefle"), e)
    pres.planter(semis, "luzerne")
    capitules = Station("001/pres/capitules")
    for x, z, e in [
        (-127.446, 1838.731, 0.642),
        (-127.379, 1838.577, 0.883),
        (-126.677, 1841.324, 0.891),
        (-128.421, 1840.778, 0.945),
        (-133.914, 1840.74, 1.24),
        (-133.895, 1840.65, 1.018),
        (-132.88, 1840.72, 1.097),
    ]:
        capitules.semer(x, z, e, "Doree")
    capitules.planter(semis, "capitules")
