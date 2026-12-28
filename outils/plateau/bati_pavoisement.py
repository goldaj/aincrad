"""Lés du Palais de Fer Noir. Géométrie du tissu, de ses fixations et du métal voisin."""

from math import sin, sqrt

from maillage import FER, ÉMAIL, LAITON, ÉTOFFE
from bati_formes import BRONZE, OR
from bati_ferrures import NUIT, FONTE, POLI, LAME, LAITON_FUME
from bati_relief import cabochon, ecusson, palmette, chanfrein


def _le(m):
    """Le fil du motif et ses deux bordures appartiennent au lé animé.

    U vaut ±1 aux lisières, V va du fourreau à la pointe. Les pentes des
    losanges sont échantillonnées sur les deux côtés de la même couture,
    y compris lorsque deux bords coïncident et forment un seul sommet.
    """
    fond, ourlet, fil, soie, azur = "345981", "202d47", "ce8c3d", "ffe5aa", "6494a0"
    if m.pres:
        cotes = (
            0,
            0.081,
            0.109,
            0.186,
            0.234,
            0.319,
            0.371,
            0.416,
            0.47,
            0.516,
            0.58,
            0.65,
            0.711,
            0.788,
            0.845,
            0.87,
            0.913,
            0.974,
            1.0,
        )
    elif m.lisible:
        cotes = (0, 0.109, 0.319, 0.416, 0.516, 0.73, 0.87, 0.974, 1.0)
    else:
        cotes = (0, 0.516, 0.87, 1.0)
    colonnes = [-u for u in reversed(cotes[1:])] + list(cotes)

    def rangees(u):
        a = abs(u)
        # Champ d'azur, double bord brodé et étoile à quatre rais.
        exterieur = 0.186 * max(0.0, 1 - a / 0.516)
        interieur = 0.151 * max(0.0, 1 - a / 0.416)
        etoile = max(0.122 * (1 - a / 0.109), 0.03 * (1 - a / 0.319), 0.0)
        gemme = 0.023 * max(0.0, 1 - a / 0.081)
        milieu = 0.439
        return [
            0.0,
            0.042,
            0.059,
            0.067,
            0.138,
            0.222,
            milieu - exterieur,
            milieu - interieur,
            milieu - etoile,
            milieu - gemme,
            milieu + gemme,
            milieu + etoile,
            milieu + interieur,
            milieu + exterieur,
            0.691,
            0.757,
            0.831,
            0.911,
            0.946,
            0.956,
            0.984,
            1.0,
        ]

    bandes = (
        fond,
        fil,
        soie,
        fond,
        fond,
        fond,
        fil,
        azur,
        soie,
        ourlet,
        soie,
        azur,
        fil,
        fond,
        fond,
        fond,
        fond,
        fond,
        soie,
        fil,
        ourlet,
    )

    def position(u, v):
        # Sur les trois premiers centimètres le lé rentre dans le fourreau.
        pli, onde = 9.347 * u + v * 3.1, 5.377 * u - 4.1 * v
        amplitude = 0.037 + 0.104 * v
        p = amplitude * sin(pli) + 0.038 * v * sin(onde)
        bas = 0.115 * abs(u) * max(0.0, v - 0.691) / 0.309
        return (u * 1.9735, -(v - bas) * 11.541, p)

    def normale(u, v):
        dx = (position(u + 0.001, v)[2] - position(u - 0.001, v)[2]) / 0.003947
        dy = (position(u, v + 0.001)[2] - position(u, v - 0.001)[2]) / 0.023082
        k = 1 / sqrt(1.0 + dx * dx + dy * dy)
        return (-dx * k, dy * k, k)

    # En quittant le hall, garder les plis principaux et la forme de
    # l'étoile, puis seulement le losange, la pointe et les deux galons.
    rangs = m.echelle(range(22), (0, 1, 3, 6, 7, 8, 11, 12, 13, 14, 18, 20, 21), (0, 3, 6, 13, 14, 19, 21))
    for gauche, droite in zip(colonnes, colonnes[1:]):
        a, b = rangees(gauche), rangees(droite)
        rive = abs(0.5 * (gauche + droite))
        for i, j in zip(rangs, rangs[1:]):
            ton = bandes[i]
            if rive > 0.974:
                ton = ourlet
            elif rive > 0.913:
                ton = fil
            elif rive > 0.87:
                ton = fil if not m.pres else soie
            elif rive > 0.845 and m.pres and i not in (1, 2, 18, 19):
                ton = ourlet
            boucle = [(gauche, a[i]), (gauche, a[j]), (droite, b[j]), (droite, b[i])]
            pts = list(dict.fromkeys(boucle))
            if len(pts) < 3:
                continue
            m.face(
                [position(u, v) for u, v in pts],
                ton,
                ÉTOFFE,
                uv=[(0.5 + u * 0.5, v) for u, v in pts],
                vent=[0.183 * v**1.6 for u, v in pts],
                normales=[normale(u, v) for u, v in pts],
            )


def _armature(m):
    """L'axe et le fourreau sont repris par la traverse maçonnée à Z = 132,782 m."""
    n = m.echelle(16, 8, 6)
    m.fut((-2.562, 0, 0), (2.562, 0, 0), 0.083, 0.083, BRONZE, LAITON, n)
    if m.lisible:
        m.fut((-1.986, 0, 0), (1.986, 0, 0), 0.134, 0.134, "335276", ÉTOFFE, n)
    for k in (-1, 1):
        m.poutre((k * 2.166, 0, -2.451), (k * 2.166, 0, 0.063), 0.177, FONTE, FER)
        if m.lisible:
            m.fut((k * 2.024, 0, 0), (k * 2.275, 0, 0), 0.153, 0.153, LAITON_FUME, LAITON, n)
            m.boule((k * 2.513, 0, 0), (0.207, 0.181, 0.181), OR, LAITON, n, 6 if m.pres else 3, 0.037)
        if m.pres:
            cabochon(m, (k * 2.166, 0, 0.15), 0.094, OR, LAITON, 10)
            m.fut((k * 2.282, 0, 0), (k * 2.379, 0, 0), 0.131, 0.134, OR, LAITON, n)
            m.fut((k * 1.804, 0, 0), (k * 1.921, 0, 0), 0.146, 0.146, "dca856", ÉTOFFE, n)
            m.poutre((k * 2.169, -0.114, -1.242), (k * 2.168, -0.075, -0.065), 0.114, BRONZE, LAITON)


def _rivure(m, s):
    """Plats, joints, crosses et brides sur les piédroits et le fond de la travée."""
    with m.repere(s * 21.651, 0, 132.0):
        # Les cinq pointes du couronnement reçoivent des sertis de laiton.
        for k in range(-2, 3):
            x = k * 1.52
            for t in (-1, 1):
                m.poutre((x, 21.179, 4.181), (x + t * 0.479, 21.949, 4.181), 0.057, LAITON_FUME, LAITON)
                m.poutre((x + t * 0.479, 21.949, 4.181), (x, 22.792, 4.181), 0.057, LAITON_FUME, LAITON)
                for y in (21.39, 22.583):
                    cabochon(m, (x + t * 0.421, y, 4.174), 0.071, BRONZE, LAITON, 8)
            cabochon(m, (x, 21.906, 4.348), 0.158, LAITON_FUME, LAITON, 8, 0.656)
            cabochon(m, (x, 21.906, 4.446), 0.099, "408494", ÉMAIL, 8, 0.58)
        for k in (-1, 0, 1):
            x = k * 1.29
            for y in (5.583, 9.034, 12.503, 16.001, 19.499):
                chanfrein(m, (x, y, 3.389), (0.809, 0.172, 0.132), FONTE, FER, 0, 0.046)
                for t in (-1, 1):
                    cabochon(m, (x + t * 0.321, y, 3.449), 0.054, LAITON_FUME)
            for t in (-1, 1):
                m.bloc((x + t * 0.291, 12.588, 3.365), (0.034, 14.928, 0.058), LAITON_FUME, LAITON)
        for t in (-1, 1):
            for y in (8.106, 12.505, 16.92):
                ecusson(m, (t * 2.063, y, 3.101), 0.344, 0.741, 0.146, FONTE)
                cabochon(m, (t * 2.063, y, 3.166), 0.104, POLI, FER)
        for y in (21.016, 22.963):
            chanfrein(m, (0, y, 3.999), (8.112, 0.086, 0.206), LAITON_FUME, LAITON, 0, 0.033)
    for j in range(3):
        x = s * (24.7 + 4.021 * j)
        # Encadrement en retrait de la barre lumineuse. Le sommet
        # de cette dernière est à Y = 14,85 et son bord à Z = 132,94.
        for t in (-1, 1):
            m.bloc((x + t * 0.166, 12.0, 132.747), (0.083, 5.86, 0.224), LAME, FER)
        for y in (9.144, 14.856):
            chanfrein(m, (x, y, 132.802), (0.631, 0.193, 0.369), FONTE, FER, 0, 0.055)
            for t in (-1, 1):
                cabochon(m, (x + t * 0.202, y, 132.981), 0.058, BRONZE)
        palmette(m, (x, 15.117, 132.67), 1.223, 0.446, 0.173, 0, LAITON_FUME)
    # Trois panneaux entre les ouvertures de la grande façade et une
    # rangée au-dessus des rampes. Le nu du hall est bien en Z = 131,500.
    for j in range(3):
        x = s * (26.711 + 4.021 * j)
        for y in (6.171, 10.333, 14.495, 18.657):
            ecusson(m, (x, y, 131.483), 2.686, 4.096, 0.154, NUIT if j == 2 else FONTE, FER, 0.086)
            for t in (-1, 1):
                for b in (-1, 1):
                    cabochon(m, (x + t * 1.036, y + b * 1.701, 131.557), 0.079, LAME, FER)
    for x in (15.316, 18.108):
        for y in (7.894, 13.251, 18.608):
            ecusson(m, (s * x, y, 131.488), 2.755, 5.284, 0.133, NUIT, FER, 0.094)
            for t in (-1, 1):
                cabochon(m, (s * x, y + t * 2.297, 131.553), 0.104, LAME, FER)


def pavoiser(m, s):
    # La potence déborde du pilastre de 88 cm. À vent maximal, le
    # débattement de l'ourlet et la profondeur des plis restent en deçà.
    with m.repere(s * 28.0, 22.87, 133.82):
        _armature(m)
        _le(m)
    if m.pres:
        _rivure(m, s)
