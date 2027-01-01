"""Source au bord de la rue 74, puits à claire-voie et voiles sur la place."""
from math import cos, sin, tau, pi, radians
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, radial, equerre, disque, anneau, lanterne, cable,
    melange, PLEIN, BOIS, FER, LAITON, ÉTOFFE, GRÈS, ÉMAIL, ROC,
)
from stachion_relais_atelier import (
    pied, MER, NUIT, BLEU, VERT, CUIR, BOIS_NOIR, OR,
    LIN, BLANC, SAFRAN, GRENADE, PLATRE, ARGILE,
)
from stachion_relais_maisons import coupole

C = p(3240., 13., 1720.)
B = p(3211., 13., 1702.)
AZUR = ("33909b", "46abb2", "71d1cc", "559fac", "87d5cc")


def bassin(g, arbres):
    """Asymétrie des rives. Le dégagement vers le sud épouse la courbe de la rue."""
    cle = "relais_source"
    o, d = (g.lot(cle, a+"EauDesPalmes") for a in ("", "Proche"))
    c = g.contact(cle, "EauDesPalmes")
    r = Random(606)
    u = radial(.269)
    v = u.cross(Y)
    n = 64
    def bord(t, k=1., y=.414):
        a = tau*t/n
        largeur = 9.593*cos(a)
        h = (4.169 if t<=n/2 else 8.714)*sin(a)
        return B+u*largeur*k+v*h*k+Y*y
    for i in range(n):
        co = melange("cf9161", r.uniform(.86, 1.13))
        for obj in (o, c):
            a, b = [bord(t, 1., -.47) for t in (i, i+1)]
            y = Y*1.061
            obj.face([a, a+y, b+y, b], co, GRÈS)
            obj.face([B+Y*.406, b+Y*.876, a+Y*.876], NUIT, ÉMAIL)
            if obj is c:
                obj.face([a+y, bord(i, .914, .591), bord(i+1, .914, .591), b+y], LIN, GRÈS)
        a, b = [bord(t, .913, .314) for t in (i+.017, i+.983)]
        e, f = [bord(t, 1.006, .314) for t in (i+.017, i+.983)]
        co = (BLANC, LIN, "d69761", LIN)[i%4]
        for x, z in ((a, e), (e, f), (f, b), (b, a)):
            d.face([x, x+Y*.301, z+Y*.301, z], co, GRÈS)
        o.face([a+Y*.301, b+Y*.301, f+Y*.301, e+Y*.301], co, GRÈS)
        o.face([bord(i, .923, .391), bord(i+1, .923, .391),
                bord(i+1, .923, .59), bord(i, .923, .59)], MER, ÉMAIL)
        for j in range(7):
            def eau(t, rang):
                h = .46+.022*sin(rang*2.507+t*.693)+.019*cos(t*.404-rang*1.117)
                return bord(t, .94*rang/7., h if rang else .463)
            pts = [eau(i, j+1), eau(i, j), eau(i+1, j+1)]
            if j:
                pts.insert(2, eau(i+1, j))
            obj = o
            obj.face(pts, mat=ÉMAIL, tons=[melange(AZUR[(i//4+j+1)%3],
                                             .865+.145*sin(x.x*3.376+x.z*2.17)) for x in pts])
        # Une frise d'émail porte l'eau dans les reflets de la façade.
        d.face([bord(i, 1.001, .173), bord(i, 1.001, .271),
                bord(i+1, 1.001, .271), bord(i+1, 1.001, .173)], MER if i%2 else NUIT, ÉMAIL)
    # Trois ressauts de roche portent des palmes et le vase d'où jaillit l'eau.
    b = B-u*.91-v*2.489
    for k in range(13):
        a = k*2.388
        q = b+radial(a)*(.487*k**.5)
        rayon = r.uniform(.51, .928)
        t = q+Y*(1.744-.069*k)
        o.fut(q, t, rayon*1.14, rayon, "c48155" if k%2 else PLATRE, ROC, 7, nuance=.17)
        c.fut(q, t, rayon*1.113, rayon, PLATRE, PLEIN, 6)
        if k in (3, 5, 9):
            arbres["Cycas"+str(k%3%2)].poser(t-Y*.091, a, .821)
    arbres["Dattier1"].poser(b+Y*1.251-u*.97-v*.461, 3.747, 1.259)
    arbres["Dattier0"].poser(b+Y*1.116+u*.832-v*.662, 5.138, 1.128)
    q = b+Y*1.672+v*.721
    o.fut(q-Y*.586, q+Y*.901, .637, .462, MER, ÉMAIL, 12)
    disque(o, q+Y*.296, Y, .733, .155, OR, LAITON, 12)
    coupole(o, d, q+Y*.871, .673, .856, BLEU, 12)
    for k in range(5):
        a = .269+pi*.5+(k-2)*.652
        f = radial(a)
        point = q+f*.654+Y*.187
        o.fut(q+Y*.203, point, .184, .137, OR, LAITON, 8)
        o.fut(point, point+f*.091, .164, .138, NUIT, ÉMAIL, 8)
        cible = B+Y*.494+f*2.926-v*1.454-u*.97
        pts = [point.lerp(cible, j/9.)+Y*(1.681*j/9.*(1.-j/9.)) for j in range(10)]
        o.courbe(pts, [.082-.029*sin(j*pi/9) for j in range(10)], "aeeded", ÉMAIL, 7, lisser=True)
        for j in range(3):
            anneau(d, cible+Y*(.013*j), X, Z, .278+.164*j, .021-.004*j, "cdfaff", ÉMAIL,
                   14, a+j*.71, a+4.537+j*.71, .19+.121*j)
        for i in range(7):
            t = cible+radial(i*2.4)*r.uniform(.12, .37)+Y*r.uniform(.027, .217)
            d.boule(t, (.041, .081, .041), BLANC, ÉMAIL, 5, 3)
    g.eclairer(q+Y*.449+v*1.4, "90e5ff", 5.3, 1.368)
    g.ajouter(cle, o, d, c)


def place(g):
    cle = "relais_sept_voiles"
    o, d = (g.lot(cle, a+"PuitsDesVoiles") for a in ("", "Proche"))
    c = g.contact(cle, "PuitsDesVoiles")
    # Les voies 18 et 72 à 74 passent au droit du puits de la carte. Couverture
    # de métal ajouré à fleur du dallage, puis fourche suspendue au-dessus.
    disque(o, C, Y, 13.192, .042, "d4915d", GRÈS, 64)
    disque(c, C, Y, 13.192, .048, LIN, PLEIN, 64)
    disque(o, C+Y*.019, Y, 1.5, .027, NUIT, ÉMAIL, 40)
    for r, e, y, ton in ((1.373, .036, .036, OR), (1.493, .032, .034, NUIT),
                         (.478, .032, .036, OR), (4.439, .031, .031, LIN),
                         (4.598, .029, .028, NUIT), (12.863, .026, .019, LIN)):
        anneau(o, C+Y*y, X, Z, r, e, ton, LAITON if ton==OR else GRÈS, 64)
    for j in range(32):
        a = j*tau/32
        u, v = radial(a), radial(a+pi/2)
        d.poutre(C+u*.225+Y*.041, C+u*1.361+Y*.041, .044, BOIS_NOIR, FER)
        d.face([C+u*1.649+Y*.027, C+u*2.766+v*.207+Y*.027,
                C+u*4.183+Y*.027, C+u*2.766-v*.207+Y*.027], LIN if j%2 else MER, ÉMAIL)
        for r in (5.633, 8.725, 11.926):
            d.bloc(C+u*r+Y*.023, (.257, .008, .257), LIN if j%2 else CUIR,
                   GRÈS, equerre(radial(a+.7854)))
    disque(o, C+Y*.041, Y, .241, .045, MER, ÉMAIL, 16)
    # Un dais commun aux trois éventaires. Échancrures dans les coutures
    # entre les pans, rues rayonnantes à la lumière du ciel.
    piliers = []
    for j, deg in enumerate((-16., 68., 150., 225.)):
        a = radians(deg)
        u = radial(a)
        q = C+u*11.973
        h = (6.852, 5.674, 6.471, 7.082)[j]
        pied(o, c, q, h, VERT if j%2 else GRENADE, .214)
        t = q+Y*h
        piliers.append(t)
        lanterne(o, q-u*.436+Y*2.33, radial(a+pi/2), 1.301)
        d.poutre(q+Y*2.812, q-u*.53+Y*2.812, .101, BOIS_NOIR)
        g.eclairer(q-u*.533+Y*2.107, "ffc178", 5., 1.304)
    centre = C+Y*8.944
    anneau(o, centre, X, Z, 2.273, .128, BOIS_NOIR, BOIS, 32)
    for i in range(4):
        a, b = piliers[i], piliers[(i+1)%4]
        cable(o, a, b, 1.102, .066)
        def pan(t, y):
            ext = a.lerp(b, t)-Y*(4.*1.164*t*(1.-t))
            v = ext-centre
            v.y = 0.
            v.normalize()
            joint = centre+v*2.264
            return ext.lerp(joint, y)-Y*(4*y*(1-y)*(1.879+.142*sin(t*24.)))
        for j in range(13):
            ton = (GRENADE, VERT, SAFRAN, MER)[i] if j%3 else LIN
            x, z = (j+.021)/13., (j+.979)/13.
            for k in range(6):
                a0, b0 = k/6., (k+1)/6.
                o.face([pan(x, a0), pan(z, a0), pan(z, b0), pan(x, b0)], ton, ÉTOFFE)
            t = pan((x+z)*.5, 0.)-Y*(.533+.141*cos(j*.947))
            o.face([pan(x, 0.), pan(z, 0.), t], ton, ÉTOFFE)
            d.fut(t, t-Y*.21, .023, .074, OR, ÉTOFFE, 6)
        cable(o, a, pan(0., 1.), .787, .062)
    for j in range(12):
        u = radial(j*tau/12)
        a = centre+u*2.29
        b = C+u*1.784+Y*5.686
        d.poutre(a, b, .036, OR, LAITON)
        if j%2==0:
            lanterne(o, b-Y*.471, u, 1.701)
    anneau(o, C+Y*5.695, X, Z, 1.778, .089, OR, LAITON, 24)
    g.eclairer(C+Y*4.911, "ffd897", 9.3, 2.266)
    g.ajouter(cle, o, d, c)


def rues(g, plan):
    """Bordures des anneaux. Les douze axes sont au niveau du sable compacté."""
    cle = "relais_rues"
    o = g.lot(cle, "AnneauxDuRelais")
    d = g.lot(cle, "ProcheAnneauxDuRelais")
    for j in range(72, 81):
        points = plan["annexes"][j]
        r = (1.5 if j<75 else 2.5 if j==75 else 1.8)
        h = 13.006+(j-72)*.0015
        pts = [p(x, h, z) for x, z in points]
        dirs = []
        for i, t in enumerate(pts):
            v = pts[min(i+1, len(pts)-1)]-pts[max(i-1, 0)]
            if j==75 and i in (0, len(pts)-1):
                v = pts[1]-pts[-2]
            dirs.append(Y.cross(v).normalized())
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            u, v = dirs[i], dirs[i+1]
            o.face([a-u*r, b-v*r, b+v*r, a+u*r], "d5a474", GRÈS)
            for s in (-1, 1):
                x = a+u*s*(r-.097)+Y*.019
                t = b+v*s*(r-.097)+Y*.019
                o.poutre(x, t, .055, CUIR if j<75 else LIN, GRÈS)
                n = round((t-x).length/.73)
                for k in range(n):
                    q = x.lerp(t, (k+.5)/n)
                    d.bloc(q, (.087, .069, .553), LIN if k%3 else ARGILE,
                           GRÈS, equerre(Y.cross(t-x).normalized()))
    g.ajouter(cle, o, d)
