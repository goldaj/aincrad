"""L026. Les deux passages, les caisses et le vieux puits du terrain vague."""
from math import ceil, cos, sin, tau, pi
from random import Random

from mathutils import Vector as V

from ensembles_blender import anneau, limbe, radial
from maillage import (X, Y, Z, rotation, melange, BOIS, BLOC, GRÈS, FER,
                       CHAUX, ÉMAIL, LAITON, TUILE, CUIVRE, LAMPE)

BRUN, CHENE, PIN, OSIER = "70452d", "ab7044", "d89b53", "c4a471"
CUIR, ACIER, CUIVRE_VERT, BRONZE = "583631", "49535a", "447365", "ce8c43"
PIERRE, CRAIE, BRIQUE, MOUSSE = "b2956f", "e4d1aa", "c97447", "889356"


def _face(o, p, dehors, ton, mat):
    if (p[1]-p[0]).cross(p[2]-p[0]).dot(dehors) < 0:
        p = p[::-1]
    o.face(p, ton, mat)


def claveau(o, p, u, v, t, debut, fin, ri, re, bas, haut, ton, mat, bord=.021):
    """Section biseautée en haut et en bas, dans le plan du puits ou de l'arc."""
    def vers(a):
        return u*cos(a)+v*sin(a)

    d = min(bord, .39*(re-ri), .39*(haut-bas))
    contour = [(ri+d, bas), (re-d, bas), (re, bas+d), (re, haut-d),
               (re-d, haut), (ri+d, haut), (ri, haut-d), (ri, bas+d)]
    r1, r2 = vers(debut), vers(fin)
    a, b = [[p+sens*r+t*y for r, y in contour] for sens in (r1, r2)]
    milieu = p+(r1+r2)*(.25*(ri+re))+t*(.5*(bas+haut))
    o.fibres(milieu)
    _face(o, a, r1-r2, melange(ton, .711), mat)
    _face(o, b, r2-r1, melange(ton, .807), mat)
    for i in range(8):
        pts = [a[i-1], a[i], b[i], b[i-1]]
        _face(o, pts, sum(pts, X*0.)*.25-milieu, ton if i%2 else melange(ton, 1.139), mat)


def limon(o, origine, u, v, longueur, graine):
    """Ronces basses sur le mur et bouquets de lierre au droit du chaperon."""
    g = Random(graine)
    for i in range(7):
        a = origine + u*g.uniform(-.33, .39)
        poids = longueur*g.uniform(.41, 1.177)
        depart = g.uniform(-1., 1.)
        points = [a + u*(.24*sin(j*.64+depart)+depart*j*.116)
                  - Y*(poids*j*.1) + v*(.037+.083*sin(.362*j)) for j in range(11)]
        o.courbe(points, [.018-.0011*j for j in range(11)], "736744", BOIS, 5)
        for j in range(1, 11):
            a = points[j]
            largeur = g.uniform(.12, .221)*(1.119-.032*j)
            t = u*((-1)**(j+i)*largeur*.864) + v*.041
            w = (t.normalized()*.65-Y+v*.283).normalized()*largeur
            b = a + t*.619
            o.fut(a, b, .008, .004, "8c954a", BOIS, 4)
            r = w.cross(v+Y*.172).normalized()*largeur*.71
            limbe(o, [b, b+r*.83-w*.18, b+r*.97+w*.64, b+w*1.52,
                      b-r*.97+w*.64, b-r*.83-w*.18],
                  g.choice(("47734c", "749547", "59713a", "86a753")),
                  uv=[(.5, 0), (.119, .178), (0., .506), (.5, 1.), (1., .506), (.881, .178)])


def miroir(o, fin):
    # Rayon réservé dans l'émail 16. Le cercle X vers Z donne une normale
    # vers le bas, les quadrangles sont parcourus en sens inverse.
    n, m = (64, 16) if fin else (24, 1)
    point = Y*.386
    for j in range(m):
        ri, re = 2.612*j/m, 2.612*(j+1)/m
        for i in range(n):
            a, b = radial(tau*i/n), radial(tau*(i+1)/n)
            pts = [point+a*ri, point+b*re, point+a*re]
            if j:
                pts.insert(1, point+b*ri)
            o.face(pts, "497970", ÉMAIL, vent=16.)


def seau(o, haut, u, v):
    p = haut-Y*.977
    for i in range(15):
        a = tau*i/15.
        d = u*cos(a)+v*sin(a)
        axe = d.cross(Y)
        verticale = (Y+d*.137).normalized()
        o.taille_douce(p+d*.232+Y*.242, (.101, .481+.016*cos(8.*i), .041),
                       melange(CHENE, .886+.173*sin(7.*i)), BOIS,
                       (axe, verticale, axe.cross(verticale)), coupe=.006)
    o.fut(p-Y*.003, p+Y*.03, .207, .211, BRUN, BOIS, 15)
    for y in (.057, .314, .436):
        r = .256+(y-.242)*.137
        o.fut(p+Y*y, p+Y*(y+.038), r, r+.0046, ACIER, FER, 15, False)
    for s in (-1, 1):
        a = p+Y*.421
        o.fut(a+u*(s*.244), a+u*(s*.302), .052, .041, BRONZE, LAITON, 9)
        o.courbe([a+u*(s*.29), a+u*(s*.284)+Y*.25, haut+u*(s*.093), haut], .021, ACIER, FER)
    anneau(o, haut+Y*.03, u, Y, .064, .018, BRONZE, LAITON, 15)


def treuil(o, fin):
    """Deux fourches en chêne, tambour, manivelle et seau suspendu au-dessus de l'eau."""
    u, _, v = axes = rotation(-.29)
    axe = -v*.721+Y*2.444
    for s in (-1, 1):
        base = u*(s*2.747)-v*.721
        o.taille_douce(base+Y*1.853, (.339, 2.01, .424), BRUN, BOIS, axes)
        o.bloc(base+Y*2.87, (.418, .134, .497), CUIVRE_VERT, CUIVRE, axes)
        if fin:
            o.bloc(base+Y*1.163, (.417, .388, .472), CHENE, BOIS, axes)
            o.taille_douce(base+Y*3.018, (.284, .211, .324), CHENE, BOIS, axes)
            for h in (1.07, 1.276, 2.253, 2.686):
                e = .445 if h<2. else .369
                o.bloc(base+Y*h, (e, .078, e+.079), ACIER, FER, axes)
                for k in (-1, 1):
                    q = base+Y*h+v*(k*(e*.5+.047))
                    o.fut(q, q+v*(k*.026), .033, .027, BRONZE, LAITON, 6)
            a = base+Y*2.444
            o.fut(a-u*.202, a+u*.205, .218, .218, BRONZE, LAITON, 14)
    o.fut(axe-u*3.17, axe+u*3.09, .122, .138, CHENE, BOIS, 12)
    o.fut(axe-u*.736, axe+u*.742, .194, .194, BRUN, BOIS, 12)
    for s in (-1, 1):
        o.fut(axe+u*(.677*s), axe+u*(.805*s), .324, .303, CUIR, BOIS, 12)
    if not fin:
        return
    anse = axe+u*.465+v*.215-Y*.821
    fil = []
    for i in range(372):
        a = (i-371)*tau/16.
        fil.append(axe + u*(.465+(i-371)*.00289) + (v*cos(a)-Y*sin(a))*.215)
    o.courbe(fil+[anse], .022, OSIER, BOIS, 6, lisser=True)
    seau(o, anse-Y*.065, u, v)
    # La roue de fer est déportée pour laisser les deux poteaux libres.
    q = axe+u*3.071
    anneau(o, q, v, Y, .536, .045, ACIER, FER, 30)
    for i in range(6):
        angle = i*pi/3.-.953
        d = v*cos(angle)+Y*sin(angle)
        o.fut(q+d*.089, q+d*.534, .038, .034, BRONZE, LAITON, 7)
        o.fut(q+d*.478, q+d*.669, .049, .042, BRUN, BOIS, 7)
    a = q+(v*cos(.953)-Y*sin(.953))*.507
    o.fut(a, a+u*.51, .053, .067, BRONZE, LAITON, 8)
    o.fut(a+u*.18, a+u*.475, .087, .079, CHENE, BOIS, 8)


def puits(o, fin):
    """Lecture des trois disques de cite.cjs. Le trottoir mesure 3,90 m de rayon."""
    o.fut(-Y*.224, Y*.058, 3.914, 3.887, "86735e", BLOC, 44 if fin else 24)
    o.fut(Y*.047, Y*.349, 3.281, 3.17, PIERRE, GRÈS, 48 if fin else 24)
    miroir(o, fin)
    if not fin:
        for i in range(24):
            a = i*tau/24
            o.bloc(radial(a)*2.901+Y*.636, (.921, .677, .833), PIERRE, GRÈS, rotation(a))
        treuil(o, False)
        return
    # Le noyau sombre reste sous les joints ébréchés. Ni le dessus du
    # parement ni le miroir ne partagent la même surface avec le noyau.
    for i in range(40):
        a = tau*i/40
        o.bloc(radial(a)*2.847+Y*.572, (.54, .571, .493), "604f41", BLOC, rotation(a))
    g = Random(11173635)
    for j, (n, ri, re, y, h, ton) in enumerate((
            (37, 3.116, 3.902, .011, .114, "9e865f"),
            (30, 2.504, 3.233, .111, .352, "897256"),
            (30, 2.506, 3.218, .356, .626, PIERRE),
            (30, 2.459, 3.36, .623, .968, "dcbe90"))):
        for i in range(n):
            a = tau*(i+.48*(j%2))/n
            largeur = g.uniform(-.031, .018)
            claveau(o, X*0., X, Z, Y, a+.002, a+tau/n-.002, ri+largeur*.34, re+largeur,
                    y, h+g.uniform(-.011, .008), melange(ton, g.uniform(.725, 1.16)),
                    BLOC if j<2 else GRÈS, .012 if j==0 else .024)
    treuil(o, True)


def caisse(o, ligne, indice, fin):
    x, y, z, a, l, p, h = ligne
    pos = V((x, y, z))
    u, _, v = axes = rotation(a)
    ton = (CHENE, PIN, "b6834d")[indice]
    if not fin:
        o.bloc(pos+Y*(h*.5-.057), (l, h+.16, p), ton, BOIS, axes)
        return
    g = Random(11093591+indice)
    # Panneaux embrevés sur deux traverses, le couvercle est en retrait.
    o.bloc(pos+Y*(h*.5-.087), (l-.151, h-.022, p-.151), CUIR, BOIS, axes)
    for s in (-1, 1):
        for t in (-1, 1):
            o.taille_douce(pos+u*(s*(l*.5-.081))+v*(t*(p*.5-.081))+Y*(h*.5+.013),
                           (.174, h+.133, .174), BRUN, BOIS, axes)
    for e, f, w, prof in ((u, v, l, p), (v, -u, p, l)):
        for s in (-1, 1):
            q = pos+f*(s*(prof*.5-.096))
            n = 5+indice
            for i in range(n):
                y0 = (h-.24)/n
                o.taille_douce(q+Y*(.12+(i+.5)*y0), (w-.28, y0-.009, .071),
                               melange(ton, g.uniform(.688, 1.21)), BOIS,
                               (e, Y, f), k=0, coupe=.012)
            for y0 in (.079, h-.063):
                o.taille_douce(q+Y*y0+f*(s*.044), (w-.294, .157, .154), CHENE, BOIS, (e, Y, f), k=0)
            for t in (-1, 1):
                m = q+e*(t*(w*.5-.318))+f*(s*.107)
                o.taille_douce(m+Y*(h*.5), (.147, h+.013, .071), BRUN, BOIS, (e, Y, f), coupe=.01)
                for y0 in (.143, h-.156):
                    c = m+Y*y0+f*(s*.036)
                    o.fut(c, c+f*(s*.034), .037, .031, ACIER, FER, 6)
            if indice!=1:
                b = q+f*(s*.081)
                t = 1 if indice==0 else -1
                o.poutre(b-e*(t*(w*.5-.382))+Y*.241, b+e*(t*(w*.5-.382))+Y*(h-.25),
                         .136, CHENE, BOIS, .07)
            else:
                r = q+Y*(h-.31)+f*(s*.096)
                anneau(o, r, e, Y, .281, .031, OSIER, BOIS, 13, pi, tau, rayon_v=.198)
                for t in (-1, 1):
                    o.fut(r+e*(t*.281)-f*.086, r+e*(t*.281)+f*.086, .052, .055, ACIER, FER, 6)
    for i in range(9):
        ecart = -.086 if i==4 and indice==1 else 0.
        largeur = (l-.25)/9.
        o.taille_douce(pos+Y*(h-.064)+u*((i-4)*largeur)+v*ecart, (largeur-.013, .086, p-.256),
                       melange(ton, g.uniform(.78, 1.18)), BOIS, axes, k=2, coupe=.01)



def veilleuse(o, p, u, v, hauteur):
    """Lanterne en cuivre dans l'axe du passage, lueur ambiante sans source ajoutée."""
    q = p-Y*hauteur
    o.fut(p, q+Y*.42, .026, .018, ACIER, FER, 7)
    anneau(o, q+Y*.379, u, Y, .086, .018, ACIER, FER, 11)
    o.fut(q+Y*.198, q+Y*.367, .272, .06, CUIVRE_VERT, CUIVRE, 6)
    o.fut(q-Y*.173, q+Y*.196, .14, .197, "ffdb95", LAMPE, 6)
    o.fut(q-Y*.212, q-Y*.168, .181, .197, ACIER, FER, 6)
    o.fut(q-Y*.318, q-Y*.215, .029, .171, BRONZE, LAITON, 6)
    for i in range(6):
        w = u*cos(tau*i/6)+v*sin(tau*i/6)
        o.fut(q+w*.169-Y*.186, q+w*.219+Y*.209, .022, .017, ACIER, FER, 5)


def portail(o, p, axes, r, h, sud, fin):
    """Arc surbaissé en blocs de grès, nervures de tuile et clé appareillée."""
    u, _, v = axes
    debut = .563 if sud else .397
    ri = (r-.494)/cos(debut)
    centre = p+Y*(h-.687-ri*sin(debut))
    n = (13 if sud else 17) if fin else 9
    pas = (pi-2*debut)/n
    for i in range(n):
        angle = debut+pas*i
        cle = i==n//2
        if not fin:
            a, b = [centre+(ri+.268)*(u*cos(t)+Y*sin(t)) for t in (angle, angle+pas)]
            o.poutre(a, b, .59, PIERRE, GRÈS, 1.382)
            continue
        d = .76 if cle else .638
        ton = "d3af7f" if cle else melange(CRAIE if sud else PIERRE, 1.096+.125*sin(i*8.01))
        claveau(o, centre, u, Y, v, angle+.0019, angle+pas-.0019,
                ri-(.128 if cle else 0.), ri+.571, -d, d, ton, GRÈS, .038)
        claveau(o, centre, u, Y, v, angle+.0013, angle+pas-.0013,
                ri+.561, ri+.712, -.725, .725, melange(BRIQUE, .836+.183*cos(i)), TUILE, .019)
    if fin:
        q = centre+Y*(ri+.195)
        for k in (-1, 1):
            o.fut(q+v*(k*.753), q+v*(k*.836), .223, .189, BRONZE, LAITON, 8)
            o.fut(q+v*(k*.823), q+v*(k*.891), .143, .075, CUIVRE_VERT, CUIVRE, 8)
        veilleuse(o, centre+Y*ri, u, v, .778 if sud else 1.091)


def pile(o, q, axes, haut, porche, fin):
    w = 1.174 if porche else .874
    o.bloc(q+Y*(haut*.5-.088), (w, haut+.198, w+.05), "a89277", BLOC, axes)
    o.bloc(q+Y*(haut+.107), (w+.289, .225, w+.288), CRAIE, GRÈS, axes)
    if not fin:
        return
    o.taille_douce(q+Y*.21, (w+.18, .782, w+.182), "937e5f", BLOC, axes, coupe=.086)
    o.bloc(q+Y*.605, (w+.23, .153, w+.229), PIERRE, GRÈS, axes)
    for i in range(6):
        a = (haut-.521)/6.
        ton = melange(PIERRE, 1.+.118*cos(i+q.z))
        o.taille_douce(q+Y*(.601+(i+.5)*a), (w+.084, a-.012, w+.091), ton, GRÈS, axes, coupe=.067)
    o.taille_douce(q+Y*(haut+.262), (w+.21, .134, w+.213), BRIQUE, TUILE, axes)
    if porche:
        o.taille_douce(q+Y*(haut-.821), (w+.256, .19, w+.312), CRAIE, GRÈS, axes)
        o.bloc(q+Y*(haut+.366), (w*.89, .087, w*.912), "a75532", TUILE, axes)


def travee(o, p, axes, l, haut, fin):
    u, _, v = axes
    o.bloc(p+Y*(haut*.5-.114), (.629, haut+.228, l), "e7d6b5", CHAUX, axes)
    o.bloc(p+Y*.279, (.723, .847, l+.014), "988461", BLOC, axes)
    o.bloc(p+Y*(haut+.039), (.788, .155, l+.024), PIERRE, GRÈS, axes)
    if not fin:
        o.bloc(p+Y*(haut+.192), (.855, .165, l+.033), BRIQUE, TUILE, axes)
        return
    o.bloc(p+Y*.714, (.756, .16, l+.031), PIERRE, GRÈS, axes)
    o.bloc(p+Y*(haut-.171), (.69, .084, l+.009), BRIQUE, TUILE, axes)
    n = ceil(l/.426)
    for i in range(n):
        q = p+v*((i-(n-1)*.5)*l/n)+Y*(haut+.192)
        o.taille_douce(q, (.877, .158, l/n-.004), melange(BRIQUE, 1.+.186*sin(2.94*i+p.x)),
                       TUILE, axes, k=2, coupe=.047)
    # Rainures verticales, assises et anciennes reprises du badigeon.
    for k in (-1, 1):
        for i in range(3):
            t = k*(.319+.0025*i)
            a = p+u*t+Y*(.982+i*.326)
            n = max(1, round(l/.69))
            for j in range(1, n):
                p0 = a+v*((j-n*.5+(i%2)*.39)*l/n)
                if sin(j*4.116-i*2.965+p0.x)+cos(i*6.353+p0.z*1.6)<.425+i*.37:
                    continue
                o.taille_douce(p0, (.038, .304, l/n-.017),
                               melange("c8a980", 1.+.15*sin(p0.z*7)), GRÈS, axes, coupe=.014)


def passage(o, ligne, indice, fin):
    x, y, z, a, nord, sud, r, h = ligne
    p = V((x, y, z))
    u, _, v = axes = rotation(a)
    portail(o, p, axes, r, h, indice==1, fin)
    for k in (-1, 1):
        q = p+u*(k*r)
        pile(o, q, axes, h, True, fin)
        for m, distance in ((-1, nord), (1, sud)):
            hauteur = h-(.634 if indice==0 else .474)+(k*m)*.176
            if distance<2.:
                continue
            n = ceil(distance/6.324)
            for i in range(n):
                base = q+v*(m*distance*(i+1)/n)
                station = q+v*(m*distance*(i+.5)/n)
                travee(o, station, axes, distance/n, hauteur, fin)
                pile(o, base, axes, hauteur+.236, False, fin)
                if fin and (i+indice+(1 if k<0 else 0))%3==0:
                    sens = -k if i%2==0 else k
                    racine = station+Y*(hauteur+.196)+u*(sens*.345)
                    limon(o, racine, v, u*sens, 1.63 if m<0 else 2.481, 143+37*i+k+127*indice)


def retour(o, ligne, indice, fin):
    """Le dernier pan laisse voir la cime et le boulevard à travers les barreaux."""
    x, y, z, a, l, h, grille = ligne
    p = V((x, y, z))
    u, _, v = axes = rotation(a)
    n = ceil(l/5.944)
    if indice==4:
        pile(o, p, axes, h+1.172, False, fin)
    for i in range(n):
        pos = p+v*((i+.5)*l/n)
        q = p+v*((i+1)*l/n)
        travee(o, pos, axes, l/n, h, fin)
        pile(o, q, axes, h+(1.172 if grille else .244), False, fin)
        if grille:
            for j in (.412, 1.006):
                o.bloc(pos+Y*(h+j), (.082, .098, l/n), ACIER, FER, axes)
            montant = max(3,round(l/n/(.219 if fin else .367)))
            for j in range(1, montant-1):
                e = pos+v*((j+.5-montant*.5)*l/(n*montant))
                w = .048 if fin else .066
                o.bloc(e+Y*(h+.756), (w, 1.125, w), ACIER, FER, axes)
                if fin:
                    o.fut(e+Y*(h+1.274), e+Y*(h+1.424), .069, .004, CUIVRE_VERT, CUIVRE, 5)
                    if j%3==0:
                        o.fut(e+Y*(h+.935), e+Y*(h+1.066), .054, .061, BRONZE, LAITON, 6)
        elif fin and i==0:
            s = 1 if indice!=2 else -1
            limon(o, pos+Y*(h+.182)+u*(s*.372), v, u*s, 1.729, 912+i+indice*7)


def arriere(o, d, fin):
    puits(o, fin)
    for i, ligne in enumerate(d["caisses"]):
        caisse(o, ligne, i, fin)
    for i, ligne in enumerate(d["passages"]):
        passage(o, ligne, i, fin)
    for i, ligne in enumerate(d["retours"]):
        retour(o, ligne, i, fin)
