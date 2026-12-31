"""Sertis de plomb et de cuivre autour d’un motif plan. Un seul tube, sans capuchons."""

from math import cos, sin, tau

from maillage import V, LAITON


def sertir(m, points, rayon, teinte, mat=LAITON, *, pans=8):
    """Couper les baguettes en onglet sur la bissectrice, dans un plan fixe.

    Les sommets suivent le contour sans répéter le premier. Un cadre tournant
    repliait deux anneaux l’un sur l’autre aux angles droits et décalait la
    soudure du premier et du dernier brin. Les pans partagent ici le même coin.
    """
    pts = [V(p) for p in points]
    if rayon <= 0 or len(pts) < 3 or pans < 4:
        raise ValueError("Serti sans épaisseur ou sans contour")
    segments = [p - pts[i - 1] for i, p in enumerate(pts)]
    if min(s.length for s in segments) <= 2 * rayon:
        raise ValueError("Segment trop court pour ce fil")
    directions = [s.normalized() for s in segments]
    axe = max((u.cross(directions[i - 1]) for i, u in enumerate(directions)), key=lambda a: a.length)
    if axe.length < 1e-5:
        raise ValueError("Motif de serti aligné")
    axe.normalize()
    if any(abs((p - pts[0]).dot(axe)) > 1e-4 for p in pts):
        raise ValueError("Motif non plan")
    cercle = [(cos(i * tau / pans), sin(i * tau / pans)) for i in range(pans)]
    sections, retraits = [], []
    for i, p in enumerate(pts):
        gauche, droite = directions[i], directions[(i + 1) % len(pts)]
        tangente = (gauche + droite).normalized()
        projection = tangente.dot(gauche)
        if projection < 1e-4:
            raise ValueError("Serti replié")
        lat = axe.cross(tangente) / projection
        retraits.append(rayon * abs(lat.dot(gauche)))
        sections.append([p + rayon * (c * lat + s * axe) for c, s in cercle])
    for i, segment in enumerate(segments):
        if segment.length <= retraits[i - 1] + retraits[i]:
            raise ValueError("Les onglets du serti se croisent")
        a, b = sections[i - 1], sections[i]
        u = axe.cross(directions[i])
        normales = [u * c + axe * s for c, s in cercle]
        for j in range(pans):
            p, q = normales[j - 1], normales[j]
            m.face([a[j - 1], a[j], b[j], b[j - 1]], teinte, mat, normales=[p, q, q, p])
