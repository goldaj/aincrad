"""La rosace suspendue de Lexio. Les quatre directions restent franchissables."""
from math import cos, sin, tau, radians, pi

from fabrique_blender import (
    X, Y, Z, point as p, equerre, radial, disque, anneau, lanterne, cable,
    melange, PLEIN, FER, LAITON, GRÈS, ÉMAIL, LAMPE,
)
from lexio_ville_atelier import (
    solide, rosace, etoile, MER, LAC, NUIT, OR, CRAIE, LAIT, LIN, GRIS, PIERRE, BRONZE,
)
from lexio_ville_plan import VILLE, SOL, PILIERS, OMBRAGES, rayons

C = p(VILLE[0], SOL, VILLE[1])
EAU, JOUR = "428792", "a6ece1"


def dallage(o, d, c):
    disque(o, C-Y*.163, Y, 46., .381, PIERRE, GRÈS, 96)
    disque(c, C-Y*.153, Y, 46., .373, GRIS, PLEIN, 96)
    a = C+Y*.036
    disque(o, a-Y*.004, Y, 7.182, .017, NUIT, ÉMAIL, 64)
    etoile(o, C+Y*.044, X, -Z, 6.831, LAC, 16, .719)
    etoile(o, C+Y*.047, X, -Z, 5.412, MER, 8)
    etoile(o, C+Y*.051, X, -Z, 3.156, LIN, 8, .588)
    disque(o, C+Y*.051, Y, 1.029, .016, MER, ÉMAIL, 32)
    etoile(o, C+Y*.064, X, -Z, .913, OR, 4)
    for i, t in enumerate((7.3, 8.115, 15.516, 19.921, 28.329, 38.133, 44.881)):
        # Listons, deux tons de pierre et quartiers de vigne.
        for j in range(96):
            a0, b = [tau*v/96 for v in (j+.012, j+.988)]
            u, v = radial(a0), radial(b)
            y = C+Y*.038
            couleur = (LIN, EAU, GRIS, LAIT)[(i+j//2)%4]
            e = .519 if i in (0, 3, 5) else .221
            o.face([y+u*t, y+v*t, y+v*(t+e), y+u*(t+e)], couleur, GRÈS)
            if j%2==0:
                x = radial((a0+b)*.5)
                d.bloc(y+x*(t+e*.49), (e*.351, .009, e*.35), OR, ÉMAIL, equerre(x))
    for j in range(32):
        u = radial(tau*j/32)
        v = u.cross(Y)
        for t, w in ((11.507, 2.814), (24.801, 3.128), (32.91, 4.229)):
            b = C+Y*.034+u*t
            o.face([b-u*w, b+v*.621, b+u*w, b-v*.621], LIN if j%2 else GRIS, GRÈS)
            d.face([x+Y*.006 for x in (b-u*w*.611, b+v*.293, b+u*w*.611, b-v*.293)], MER if j%2 else LAIT, ÉMAIL)
        d.bloc(C+Y*.045+u*6.576, (.259, .011, .256), OR, LAITON, equerre(u))


def pilier(g, o, d, c, angle, k):
    u = radial(angle)
    v = u.cross(Y)
    q = C+u*16.442
    c.fut(q-Y*.52, q+Y*1.12, 1.181, 1.118, GRIS, PLEIN, 12)
    c.fut(q+Y*1.061, q+Y*8.637, .743, .467, GRIS, PLEIN, 9)
    for y, h, r, r1, ton, mat in (
            (-.315, .639, 1.244, 1.244, GRIS, GRÈS), (.285, .147, 1.263, 1.229, BRONZE, LAITON),
            (.409, .497, 1.135, 1.018, CRAIE, GRÈS), (.884, .169, 1.119, 1.122, MER, ÉMAIL),
            (1.047, .218, 1.089, .719, LIN, GRÈS), (1.227, 5.137, .684, .471, LAIT, GRÈS),
            (6.354, .472, .473, .931, MER, ÉMAIL), (6.817, .211, 1.035, .931, OR, LAITON),
            (6.996, .481, .833, .456, NUIT, ÉMAIL), (7.371, 1.563, .447, .271, GRIS, GRÈS)):
        o.fut(q+Y*y, q+Y*(y+h), r, r1, ton, mat, 12, nuance=.061)
    for j in range(8):
        a = radial(angle+tau*j/8)
        d.fut(q+a*.663+Y*1.276, q+a*.484+Y*6.441, .076, .042, OR, LAITON, 6)
        o.courbe([q+a*.31+Y*5.1, q+a*.821+Y*6.066, q+a*1.094+Y*6.941],
                 (.079, .166, .027), BRONZE, LAITON, 7)
    for s in (-1, 1):
        a = q+v*s*.673
        rosace(d, a+Y*2.444, u*s, .307, MER)
    b = q-u*.999+Y*2.943
    o.poutre(b+Y*.467, b+Y*.548+u*.591, .09, BRONZE, FER)
    lanterne(o, b, v, 1.421)
    g.eclairer(b-u*.211, "ffdfa4", 6.833, 1.972)
    # Quatre nervures jumelles, feuilles de métal évidées et suspentes.
    def arc(x, signe):
        r = 16.442-13.737*x
        z = signe*1.109*sin(pi*x)
        return C+u*r+v*z+Y*(7.316+3.983*x+2.797*sin(pi*x))
    for s in (-1, 1):
        pts = [arc(i/28., s) for i in range(29)]
        o.courbe(pts, [.143+.112*abs(2*i/28.-1.) for i in range(29)], BRONZE, LAITON, 8)
        d.courbe([a+Y*.197 for a in pts], .044, OR, LAITON, 6)
        d.courbe([a-Y*.307 for a in pts], .039, MER, ÉMAIL, 6)
    for i in range(1, 14):
        a, b = arc(i/14., -1), arc(i/14., 1)
        o.poutre(a, b, .067, OR, LAITON)
        if i%2==0:
            t = (a+b)*.5
            z = t-Y*(1.696+.855*sin(i*.735+k))
            d.fut(t, z, .022, .021, OR, LAITON, 6)
            o.fut(z+Y*.106, z-Y*.419, .173, .012, JOUR, LAMPE, 7)
    o.fut(q+Y*8.714, q+Y*10.119, .389, .041, OR, LAITON, 9)
    o.boule(q+Y*9.137, (.373, .542, .373), JOUR, LAMPE, 9, 6)


def couronne(g, o, d, c):
    """La lentille ajourée et ses anneaux culminent sous la couronne de cuivre."""
    for k, deg in enumerate(PILIERS):
        pilier(g, o, d, c, radians(deg), k)
    t = C+Y*11.267
    for h, r, ep, ton in ((.0, 2.826, .233, BRONZE), (.23, 3.147, .091, OR),
                           (-.316, 2.446, .115, MER), (-.573, 2.208, .072, JOUR)):
        anneau(o, t+Y*h, X, Z, r, ep, ton, LAMPE if ton==JOUR else LAITON, 44)
    for i in range(24):
        u = radial(i*tau/24.)
        a = t+u*2.013-Y*.527
        b = t+u*3.153+Y*.324
        o.fut(a, b, .077, .103, OR, LAITON, 6)
        o.fut(b, b+Y*(1.337 if i%2 else .643), .212, .014, EAU, ÉMAIL, 8)
    q = C+Y*6.341
    for z, rayon, ep, teinte in ((0., 2.864, .136, BRONZE), (0., 2.444, .133, MER),
                                (-.109, 2.609, .057, OR), (.109, 2.609, .057, OR),
                                (0., 2.204, .091, JOUR)):
        anneau(o, q+Z*z, X, Y, rayon, ep, teinte, LAMPE if teinte==JOUR else LAITON, 64)
    for i in range(24):
        a = i*tau/24
        u = X*cos(a)+Y*sin(a)
        o.fut(q+u*2.424, q+u*2.813, .077, .159, LIN, GRÈS, 7)
        if i%3==0:
            s = q+u*2.657
            disque(o, s, Z, .301, .347, NUIT, ÉMAIL, 8)
            for k in (-1, 1):
                etoile(d, s+Z*k*.179, X*k, Y, .257, OR, 4)
    for i in range(7):
        a = i*tau/7
        def trait(j):
            t0 = a+1.123*j/14.
            return q+(.461+1.663*j/14.)*(X*cos(t0)+Y*sin(t0))+Z*(.181*sin(2*t0))
        o.courbe([trait(j) for j in range(15)], [.016+.056*sin(pi*j/14.) for j in range(15)],
                 "81e6ef", LAMPE, 6)
    o.boule(q, (.412, .628, .394), JOUR, LAMPE, 14, 8)
    for s in (-1, 1):
        cable(o, t+X*s*2.792, q+X*s*2.321+Y*1.781, .048, .087, OR)
        g.eclairer(q+Z*s*1.036, "8cfff3", 9.5, 2.54)
    # La projection au sol des anneaux reste franchissable. Le cerceau
    # supérieur porte un contact pour les approches en vol.
    anneau(c, q, X, Y, 2.631, .347, LIN, PLEIN, 32)
    anneau(c, t, X, Z, 2.789, .284, LIN, PLEIN, 24)


def jardins(g, o, d, c, objets):
    for j, deg in enumerate(OMBRAGES):
        a = radians(deg)
        u = radial(a)
        v = u.cross(Y)
        q = C+u*(32.461+1.312*sin(j))
        taille = (1.202, .872, 1.389, 1.31, .931, .886, 1.321, .913)[j]
        objets["Erable", j%3].poser(q, a, taille, 96)
        # Banquettes circulaires en pierre, interrompues à chaque accès.
        for i in range(18):
            if (i+j)%6 in (0, 1):
                continue
            t = a+tau*i/18.
            w = radial(t)
            p0 = q+w*3.652
            tangente = Y.cross(w)
            solide(o, c, p0+Y*.169, (1.093, .512, .714), GRIS, GRÈS, tangente)
            o.taille_douce(p0+Y*.432, (1.154, .161, .911), LIN, GRÈS, equerre(tangente), k=0)
            d.bloc(p0+w*.373+Y*.261, (.991, .083, .041), MER, ÉMAIL, equerre(tangente))
        for i in range(7):
            t = q+radial(i*2.398)*1.977
            objets["Fleurs", i%3].poser(t, a, 1.188, 54, 118)
        for s in (-1, 1):
            t = q+v*s*4.264+u*1.423
            objets["Vasque", (j+s)%3].poser(t, a, .855)
        objets["Fanal", j%3].poser(q-u*5.686, a+pi/2)
        g.eclairer(q-u*5.714+Y*2.971, "ffdb8d", 7.72, 1.841)


def construire(g, objets):
    cle = "lexio_puits_de_jour"
    o, d = (g.lot(cle, a+"CouronneLexio") for a in ("", "Proche"))
    c = g.contact(cle, "CouronneLexio")
    dallage(o, d, c)
    couronne(g, o, d, c)
    jardins(g, o, d, c, objets)
    g.ajouter(cle, o, d, c)


def chaussees(g, carte):
    """Séparer les faubourgs en carrés de chargement, conserver les courbes des rues."""
    secteurs = {}
    for nom, n, axe, largeur in rayons(carte):
        if nom=="voies" and n!=7:
            continue
        r = largeur*.5
        h = SOL+(.017 if nom=="voies" else .007 if n<9 else .012)
        pts = [p(x, h, z) for x, z in axe]
        normales = []
        for i, t in enumerate(pts):
            v = pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]
            if pts[0]==pts[-1] and i in (0, len(pts)-1):
                v = pts[1]-pts[-2]
            normales.append(Y.cross(v).normalized())
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            # L'ancienne bordure passait très exactement à 27,5 mm,
            # la cote de la mosaïque. Arrêter les rayons à sa périphérie.
            if n<9:
                da, db = (a-C).length, (b-C).length
                seuil = 46.069
                if max(da, db)<=seuil:
                    continue
                if da<seuil:
                    a = a.lerp(b, (seuil-da)/(db-da))
                elif db<seuil:
                    b = b.lerp(a, (seuil-db)/(da-db))
            q = (a+b)*.5
            cle = f"lexio_paves_{int((q.x-3490.)//164)}_{int((q.z+193.)//164)}"
            if cle not in secteurs:
                secteurs[cle] = [g.lot(cle, x+"PavageLexio"+str(len(secteurs))) for x in ("", "Proche")]
            o, d = secteurs[cle]
            u, v = normales[i], normales[i+1]
            o.face([a-u*r, b-v*r, b+v*r, a+u*r], "c2aca0" if n<9 else "afa698", GRÈS)
            for s in (-1, 1):
                x = a+u*s*(r-.138)+Y*.018
                t = b+v*s*(r-.138)+Y*.018
                f = (t-x).normalized()
                ton = MER if nom=="voies" else LIN if n<9 else PIERRE
                o.face([x-u*.13, t-v*.13, t+v*.13, x+u*.13], ton, GRÈS)
                # Dalles longues et joints perpendiculaires aux courbes, lus de près.
                longueur = (t-x).length
                nb = max(1, round(longueur/1.53))
                for j in range(nb):
                    m = x.lerp(t, (j+.5)/nb)
                    e = f*(longueur/nb*.474)
                    w = f.cross(Y)*.131
                    y = Y*.0025
                    d.face([m-e-w+y, m-e+w+y, m+e+w+y, m+e-w+y],
                           melange(ton, .947+.097*sin(j*2.39+n)), GRÈS)
                if nom=="voies":
                    disque(d, x+Y*.006, Y, .165, .023, OR, LAITON, 8)
    for cle, lots in secteurs.items():
        g.ajouter(cle, *lots)
