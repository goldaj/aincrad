"""Plantations des bacs et de la double banquette de la place du portail.

Repère du bois, Y vers le haut, Z vers la rue. Un pied de plante garde sa
position entre la vue de près et le relais. Les graines ne dépendent ni du
rang d’exportation ni du nombre de pétales retenu pour une autre plante.
"""

from math import cos, sin, tau, sqrt, pi
from random import Random

from maillage import BOIS, FER, LAITON, LIMBE, PETALE, PLEIN, FRUIT, V, Y, Z, axial, melange
from bati_formes import CHATAIGNE, FER_NOIR, NOYER, BRONZE

# UV2.y = 15 distingue la plante enracinée dans son bac des feuilles
# plaquées au sol ou suspendues. Le second UV ne porte pas une altitude.
BAC = 15.0
VERTS = ("426733", "456f36", "609140", "839f44", "729441", "437450")
JEUNES = ("86ad4b", "8cae56", "aabc5a", "62954e")
CREME = ("fff7da", "fffaf0", "ffdca2")
FRAIS = ("fc6572", "e64759", "ff9085", "ce365d")
CHAUD = ("ff9343", "ffb64d", "f87638", "ffce6c")


def feuille(m, base, bout, haut, rayon, ton, detail=False):
    """Deux pans raccordés le long de la nervure, pointe libre et limbe courbé."""
    axe = bout - base
    lateral = haut.cross(axe).normalized()
    if not lateral.length_squared:
        return
    normale = axe.cross(lateral).normalized()
    bosse = normale * (rayon * 0.53)
    coeur = base + axe * 0.445 + bosse
    gauche, droite = coeur - lateral * rayon - bosse * 0.71, coeur + lateral * rayon - bosse * 0.71
    sombre, vif, doux = (melange(ton, k) for k in (0.49, 1.14, 1.29))

    # Les deux bords ne ferment pas une pointe triangulaire unique. Les
    # folioles d’un même bouquet donnent des profils légèrement différents.
    def pan(b, signe):
        epaule = coeur + axe * 0.323 + lateral * (signe * rayon * 0.72) - bosse * 0.61
        n = (normale + lateral * (signe * 0.32)).normalized()
        milieu = (normale - axe.normalized() * 0.13).normalized()
        w = (normale + axe.normalized() * 0.39).normalized()
        u = 0.5 + signe * 0.5
        points = [base, coeur, bout, epaule, b]
        uv = [(0.5, 0), (0.5, 0.445), (0.5, 1), (0.5 + signe * 0.36, 0.77), (u, 0.445)]
        couleurs = [sombre, vif, doux, vif, ton]
        ns = [milieu, normale, w, (w + n).normalized(), n]
        if not detail:
            del points[3], uv[3], couleurs[3], ns[3]
        if signe < 0:
            points.reverse()
            couleurs.reverse()
            uv.reverse()
            ns.reverse()
        if detail:
            # Deux faces par pan pour conserver le pli quand la feuille
            # est vue de profil et supprimer les diagonales ambiguës.
            for ids in ((0, 1, 4), (1, 2, 3, 4)) if signe > 0 else ((0, 3, 4), (0, 1, 2, 3)):
                m.face(
                    [points[i] for i in ids],
                    mat=LIMBE,
                    uv=[uv[i] for i in ids],
                    vent=BAC,
                    tons=[couleurs[i] for i in ids],
                    normales=[ns[i] for i in ids],
                )
        else:
            m.face(points, mat=LIMBE, uv=uv, vent=BAC, tons=couleurs, normales=ns)

    pan(gauche, -1)
    pan(droite, 1)


def corolle(m, tete, regard, r, rayon, teinte, soignee, double=False):
    """Les pétales partent du réceptacle et se recourbent vers le jour."""
    n, u, v = axial(regard)
    phase = r.random() * tau
    nombre = r.choice((5, 5, 6, 7))
    ouverture = r.uniform(0.23, 0.49)
    for j in range(2 if double else 1):
        for i in range(nombre):
            a = (i + 0.51 * j + r.uniform(-0.041, 0.041)) * tau / nombre + phase
            axe = u * cos(a) + v * sin(a)
            large = v * cos(a) - u * sin(a)
            longueur = rayon * r.uniform(0.88, 1.083) * (1.0 - 0.323 * j)
            haut = ouverture + r.uniform(-0.13, 0.14) + 0.46 * j
            largeur = (3.15 / nombre) * r.uniform(0.82, 1.11)
            ton = melange(teinte, r.uniform(0.79, 1.16))
            racine, bord, clair = (melange(ton, k) for k in (0.55, 1.22, 1.43))
            # Les faces convergent au creux du pétale. Des normales
            # continues évitent le reflet en étoile d’un éventail plat.
            profil = [
                (0.046, 0, 0.0),
                (0.43, -0.66, 0.35),
                (0.78, -0.89, 0.81),
                (0.971, -0.57, 0.96),
                (1.0, 0.026, 0.916),
                (0.958, 0.613, 0.994),
                (0.723, 0.927, 0.77),
                (0.419, 0.6, 0.35),
            ]
            if not soignee:
                profil = [profil[i] for i in (0, 1, 2, 4, 6, 7)]
            points, ns, couleurs, uv = [], [], [], []
            for t, b, h in profil:
                points.append(
                    tete + (axe * t + large * (b * largeur) + n * (h * haut + 0.12 * abs(b))) * longueur
                )
                ns.append((n - axe * (haut * (0.39 + 1.1 * t)) - large * (0.341 * b)).normalized())
                couleurs.append(racine if t < 0.1 else clair if t > 0.9 else bord if t > 0.65 else ton)
                uv.append((0.5 + 0.5 * b, t))
            milieu = tete + (axe * 0.56 + n * (haut * 0.38)) * longueur
            centre = (n - axe * haut).normalized()
            for k in range(len(points)):
                m.face(
                    [milieu, points[k - 1], points[k]],
                    mat=PETALE,
                    vent=BAC,
                    uv=[(0.5, 0.56), uv[k - 1], uv[k]],
                    tons=[ton, couleurs[k - 1], couleurs[k]],
                    normales=[centre, ns[k - 1], ns[k]],
                )
    # Le capitule est un volume et reste visible à contre-jour.
    coeur = tete + n * (rayon * 0.218)
    m.fut(tete - n * (rayon * 0.082), coeur, rayon * 0.118, rayon * 0.244, "e18a28", PLEIN, 8 if soignee else 6)
    if soignee:
        m.fut(coeur, coeur + n * (rayon * 0.084), rayon * 0.237, rayon * 0.153, "ffcd4c", PLEIN, 8)
        for k in range(6):
            a = k * tau / 6 + phase
            p = coeur + (u * cos(a) + v * sin(a)) * (rayon * 0.177)
            m.fut(
                p,
                p + n * rayon * r.uniform(0.093, 0.155),
                rayon * 0.052,
                rayon * 0.036,
                "fff082",
                PLEIN,
                4,
                cap=False,
            )


def touffe(m, base, centre, h, ton, graine, soignee):
    """Rosette évasée, hampes obliques et fleurs à des stades différents."""
    r = Random(graine)
    if not m.pres:
        m.boule(base + V((0, h * 0.53, 0.04)), (0.193, 0.131, 0.17), "557f36", PLEIN, 6, 3)
        m.boule(centre, (0.102, 0.089, 0.092), ton, PETALE, 6, 3)
        return
    phase = r.random() * tau
    for j in range(14 if soignee else 8):
        a = phase + j * 2.399963
        direction = V((cos(a), 0, sin(a)))
        d = r.uniform(0.066, 0.204) if direction.z < 0 else r.uniform(0.103, 0.251)
        t = h * r.uniform(0.33, 1.021)
        bout = base + direction * d + Y * t
        feuille(m, base, bout, Y * 0.616 - direction * 0.81, r.uniform(0.034, 0.079), r.choice(VERTS), soignee)
    n = 3 if soignee else 2
    for j in range(n):
        tete = centre.copy()
        if j == 1:
            tete += V((r.uniform(-0.145, 0.145), r.uniform(-0.132, 0.013), r.uniform(0.05, 0.124)))
        if j == 2:
            tete += V((r.uniform(-0.124, 0.124), r.uniform(-0.098, 0.097), r.uniform(-0.096, 0.037)))
        tige = base.lerp(tete, 0.517) + V((r.uniform(-0.027, 0.023), 0.025, -0.031))
        vert = r.choice(VERTS)
        m.fut(base, tige, 0.0064, 0.0047, vert, PLEIN, 4, cap=False)
        m.fut(tige, tete, 0.0048, 0.0038, vert, PLEIN, 4, cap=False)
        if soignee:
            sens = 1 if (j % 2) else -1
            feuille(m, tige, tige + V((sens * 0.097, 0.061, 0.031)), Y + Z, 0.031, r.choice(JEUNES), True)
        regard = V((r.uniform(-0.633, 0.633), r.uniform(0.211, 1.37), r.uniform(0.379, 1.21))).normalized()
        couleur = r.choice(CREME) if j == 1 and r.random() < 0.835 else ton
        rayon = r.uniform(0.051, 0.082) if j == 0 else r.uniform(0.036, 0.065)
        if j == 2 and r.random() < 0.375:
            m.boule(tete, (0.021, 0.031, 0.023), couleur, FRUIT, 7, 5)
            m.boule(tete - Y * 0.017, (0.023, 0.019, 0.022), vert, PLEIN, 6, 4)
        else:
            corolle(m, tete, regard, r, rayon, couleur, soignee, soignee and j == 0 and r.random() < 0.38)


def jardiniere(m, x, y, z, largeur, fleurs, auge=CHATAIGNE):
    if not m.lisible:
        return
    soignee = m.code == "Corbeille"
    graine = f"Aincrad/bacs/{m.code}/{x:.3f}/{y:.3f}/{z:.3f}/{fleurs}"
    r = Random(graine)
    with m.repere(x, y, z):
        # La feuillure des bacs repose sur le socle. Le dessus de la terre
        # reste en retrait de la rive du bois, même entre deux fleurs.
        m.bloc((0, -0.093, 0.166), (largeur, 0.248, 0.393), auge, BOIS)
        m.bloc((0, 0.036, 0.166), (largeur + 0.047, 0.037, 0.353), "43352b", PLEIN)
        for s in (-1, 1):
            m.bloc((0, 0.044, 0.166 + s * 0.194), (largeur + 0.064, 0.076, 0.057), NOYER, BOIS)
            m.bloc((s * (largeur * 0.5 + 0.002), 0.044, 0.166), (0.054, 0.076, 0.337), NOYER, BOIS)
        if m.pres:
            for s in (-1, 1):
                u = s * largeur * 0.363
                m.bloc((u, -0.091, 0.378), (0.069, 0.258, 0.04), FER_NOIR, FER)
                m.bloc((u, 0.051, 0.396), (0.072, 0.086, 0.029), FER_NOIR, FER)
                m.disque(u, 0.045, 0.416, 0.017, BRONZE, LAITON, 8, 0.014)
                if soignee:
                    m.bloc((s * (largeur * 0.5 - 0.036), -0.091, 0.378), (0.044, 0.239, 0.038), FER_NOIR, FER)
                    m.bloc((s * (largeur * 0.5 + 0.009), -0.014, 0.166), (0.034, 0.071, 0.383), BRONZE, LAITON)
            m.bloc((0, -0.081, 0.365), (largeur, 0.009, 0.006), "452918", BOIS)
            m.bloc((0, 0.072, 0.392), (largeur + 0.051, 0.011, 0.009), CHATAIGNE, BOIS)
        nombre = max(3, round(largeur / (0.207 if soignee else 0.26)))
        couleurs = (fleurs,) + (CHAUD if fleurs == "ec9634" else FRAIS)
        for i in range(nombre):
            u = (i + 0.5 - nombre * 0.5 + r.uniform(-0.16, 0.16)) * largeur / nombre
            h = r.uniform(0.185, 0.326) if soignee else r.uniform(0.129, 0.259)
            base = V((u, 0.047, r.uniform(0.132, 0.231)))
            sommet = V((u + r.uniform(-0.069, 0.069), h + 0.064, r.uniform(0.277, 0.429)))
            ton = r.choice(couleurs) if soignee else r.choice((fleurs, fleurs, "fff2d6"))
            touffe(m, base, sommet, h, ton, graine + f"/{i}", soignee)


def _coeur(m, p, taille, ton, r):
    """Noyau feuillu sous les pousses. Les normales suivent les trois rayons."""
    rx, ry, rz = taille
    n = m.echelle(16, 10, 7)
    rangs = m.echelle(6, 4, 3)
    haut = p + ry * Y
    pre = None
    for j in range(1, rangs + 1):
        angle = 2.27 * j / rangs
        h = cos(angle)
        rang = []
        for i in range(n):
            a = tau * i / n
            variation = 1.0 + r.uniform(-0.041, 0.039)
            dx, dz = cos(a) * sin(angle) * variation, sin(a) * sin(angle) * variation
            q = p + V((dx * rx, h * ry, dz * rz))
            normale = V((dx / rx, h / ry, dz / rz)).normalized()
            couleur = melange(ton, (0.57 + 0.54 * h) * r.uniform(0.82, 1.12))
            rang.append((q, normale, couleur))
        for i in range(n):
            suite = (i + 1) % n
            sommet = [(haut, Y, melange(ton, 1.22))] if pre is None else [pre[i], pre[suite]]
            face = sommet + [rang[suite], rang[i]]
            m.face([q[0] for q in face], mat=PLEIN, tons=[q[2] for q in face], normales=[q[1] for q in face])
        pre = rang


def buis(m):
    """Haie taillée en coussins. Les folioles dépassent les cœurs en volumes."""
    r = Random("Corbeille/bois/001")
    if m.lisible:
        m.bloc((0, 1.341, 0), (6.491, 0.185, 0.504), "4d3929", BOIS)
        for s in (-1, 1):
            m.bloc((s * 3.223, 1.359, 0), (0.09, 0.194, 0.544), NOYER, BOIS)
            m.bloc((s * 3.261, 1.43, 0), (0.035, 0.023, 0.552), BRONZE, LAITON)
            if m.pres:
                # Quincaillerie des deux abouts visibles en arrivant de l’allée.
                with m.repere(s * 3.268, 1.354, 0, -s * pi / 2):
                    for k in (-1, 1):
                        m.bloc((k * 0.215, -0.003, 0.005), (0.049, 0.149, 0.017), FER_NOIR, FER)
                        for y in (-0.044, 0.037):
                            m.disque(k * 0.215, y, 0.014, 0.012, BRONZE, LAITON, 8, 0.016)
                    m.disque(0, -0.002, 0.005, 0.063, FER_NOIR, FER, 12, 0.018)
                    m.disque(0, -0.002, 0.014, 0.051, BRONZE, LAITON, 12, 0.011)
                    m.disque(0, -0.002, 0.021, 0.027, "d4a84e", LAITON, 8, 0.014)
    for i in range(11):
        # Indépendant de la finesse de la couronne et du mouvement du vent.
        p = V(
            (
                (i - 5) * 0.546 + r.uniform(-0.045, 0.045),
                1.52 + r.uniform(-0.021, 0.067),
                r.uniform(-0.046, 0.046),
            )
        )
        taille = (r.uniform(0.391, 0.491), r.uniform(0.287, 0.398), r.uniform(0.258, 0.315))
        ton = r.choice(("35582f", "426837", "375d35", "527135"))
        graine = f"Buis/{i}"
        _coeur(m, p, taille, ton, Random(graine + "/socle"))
        if not m.lisible:
            continue
        rx, ry, rz = taille
        # Répartition hélicoïdale, perturbée à l’échelle des jeunes rameaux.
        # Le relais conserve un échantillon de la même distribution.
        # Les extrémités, à hauteur du regard, ne sont pas protégées
        # par les fleurs. Ajouter des pousses sur cette seule demi-coque.
        extremite = i in (0, 10)
        for j in range(146 if extremite and m.pres else 86):
            if not m.pres and j % 5:
                continue
            germe = Random(graine + f"/{j}")
            h = germe.uniform(-0.435, 0.974)
            a = tau * (j * 0.61803398875 + germe.uniform(-0.031, 0.031))
            if j >= 86:
                a = ((j * 0.61803398875) % 1 - 0.5) * 2.163 + (pi if i == 0 else 0)
                h = germe.uniform(-0.269, 0.856)
            dx = cos(a) * sqrt(1.0 - h * h)
            dz = sin(a) * sqrt(1.0 - h * h)
            # Une partie des branches naîtrait à l’intérieur du buisson voisin.
            if (i or dx > 0) and (i < 10 or dx < 0) and abs(dx) > 0.78 and h < 0.26:
                continue
            normale = V((dx / rx, h / ry, dz / rz)).normalized()
            facteur = 0.947 if j >= 86 else 0.904
            base = p + V((rx * dx, ry * h, rz * dz)) * facteur
            axe = (normale + Y * 0.354).normalized()
            _, u, v = axial(axe)
            phase = germe.random() * tau
            longueur = germe.uniform(0.075, 0.145)
            if not m.pres:
                longueur *= 1.076
            jeune = h > 0.075 and germe.random() < 0.196
            nombre = 4 if m.pres else 3
            for k in range(nombre):
                a = phase + tau * k / nombre
                biais = u * cos(a) + v * sin(a)
                ton = germe.choice(JEUNES if jeune else VERTS)
                direction = (axe * germe.uniform(0.622, 1.26) + biais * 0.937).normalized()
                bout = base + direction * longueur * germe.uniform(0.847, 1.13)
                feuille(
                    m,
                    base,
                    bout,
                    axe - biais * 0.35,
                    longueur * germe.uniform(0.177, 0.344),
                    melange(ton, 0.85 + 0.25 * h),
                    detail=m.pres and (j >= 86 or j % 4 == 2),
                )
