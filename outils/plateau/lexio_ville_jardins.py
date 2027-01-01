"""Les feuillus de la place, les petites halles et les objets de ruelle."""
from math import sin, cos
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, radial, disque, anneau, lanterne, PLEIN, BOIS, FER, LAITON, ÉTOFFE, GRÈS, ÉMAIL, CHAUX, TRONC, FRUIT, corolle, feuille,
)
from karluin_rue import pot, gerbe, caisse, baril
from karluin_verger import brassee, racines
from lexio_ville_atelier import (
    Motif, solide, rosace, NOIX, BRUN, MIEL, JAUNE, ACAJOU, ROUGE, POMME,
    VERT, MER, BLEU, OR, LAIT, LIN, GRIS, PIERRE, BRONZE, EMAILS, VERGER, toit,
)

VERTS = (("3e774e", "649751", "b2b957", "629f64"),
         ("4b7f54", "96a03d", "98b852", "aec353"),
         ("2a7f64", "5b9764", "527b42", "82ba71"))


def erable(g, k):
    m = Motif(g, "FeuilluLexio"+str(k), VERGER)
    o, d, c = m.o, m.d, m.c
    r = Random(749+k)
    ton = VERTS[k]
    racines(o, d, p(0., -.072, 0.), .773, k, r)
    t = radial(k*1.371)
    tronc = [-Y*.337, Y*.649, Y*2.293+t*.152, Y*4.841+t*.379,
             Y*6.66+t*.117, Y*8.859+t*.722]
    rayons = (.643, .511, .412, .329, .241, .123)
    o.courbe(tronc, rayons, "70503b", TRONC, 10, lisser=True)
    c.courbe(tronc, rayons, NOIX, PLEIN, 8)
    for i in range(13):
        a = i*2.398+.346*k
        u = radial(a)
        v = u.cross(Y)
        q = tronc[2]+Y*(.992+.378*i)+t*.146
        rayon = r.uniform(3.41, 4.491)*(1.-.04*i)
        b = q+u*(rayon*.527)+Y*r.uniform(1.11, 2.094)
        f = q+u*rayon+Y*(3.46-.041*i+r.uniform(-.272, .441))
        o.courbe([q, q+Y*.647+u*.653, b, f], (.224, .179, .116, .042),
                 BRUN, TRONC, 7, lisser=True)
        brassee(o, f, 1.916, ton, r, .722, 22)
        for s in (-1, 1):
            t0 = b+u*.559+v*s*r.uniform(1.063, 1.861)+Y*r.uniform(.713, 1.873)
            o.courbe([b, b.lerp(t0, .54)+Y*.264, t0], (.089, .071, .024), NOIX, TRONC, 5)
            brassee(o, t0, 1.561, ton, r, .753, 18)
            brassee(d, t0-Y*.43, .993, ton, r, .541, 11)
            for j in range(4):
                z = t0+u*r.uniform(-.71, .57)+v*r.uniform(-.61, .591)-Y*.33
                feuille(d, z, v*s*.271-u*.157-Y*.11, u*.129, r.choice(ton))
                if k==1:
                    d.boule(z-Y*.124, (.088, .09, .088), "de7253", FRUIT, 5, 3)
    brassee(o, tronc[-1]+Y*1.23, 2.61, ton, r, .81, 26)
    return m.enregistrer()


def kiosque(g, k):
    """Les comptoirs latéraux gardent en traversée la nef des onze halles."""
    m = Motif(g, "HalleDesVergers"+str(k))
    o, d, c = m.o, m.d, m.c
    couleur = (VERT, ACAJOU, BLEU)[k]
    solide(o, c, Y*.0, (8.912, .068, 8.917), GRIS)
    for s in (-1, 1):
        for j in (-1, 0, 1):
            a = p(3.876*s, .0, 3.867*j)
            solide(o, c, a+Y*2.173, (.361, 4.261, .357), BRUN, BOIS)
            solide(o, c, a+Y*.511, (.611, 1.031, .609), PIERRE)
            o.bloc(a+Y*1.076, (.689, .19, .681), couleur, ÉMAIL)
            o.poutre(a+Y*2.886, a-X*s*.968+Y*4.028, .149, BRUN)
            if j:
                o.poutre(a+Y*2.886, a-Z*j*1.112+Y*4.028, .146, BRUN)
                t = a+Z*j*.36+Y*2.389
                lanterne(d, t, X, 1.031)
                d.poutre(t+Y*.311-Z*j*.226, t+Y*.311, .073, NOIX)
        y = 4.164
        o.bloc(p(3.876*s, y, .0), (.351, .356, 8.588), NOIX, BOIS)
        o.bloc(p(.0, y, 3.867*s), (8.587, .354, .351), NOIX, BOIS)
        solide(o, c, p(2.973*s, .473, 0.), (1.322, .918, 5.761), BRUN, BOIS)
        o.bloc(p(2.973*s, .976, .0), (1.514, .117, 5.911), MIEL, BOIS)
        for i in range(-3, 4):
            q = p(2.947*s, 1.034, i*.776)
            if k==1:
                pot(o, q, .314, .531+.163*cos(i*1.269), EMAILS[i], True, 9)
            elif k==2:
                for j in range(3):
                    a = q+Y*(.081+j*.148)
                    o.taille_douce(a, (1.053, .142, .657), EMAILS[(i+j)%8], ÉTOFFE, k=2, coupe=.04)
                    d.bloc(a+Z*.16, (1.062, .146, .113), LIN, ÉTOFFE)
            else:
                gerbe(d, q, Random(764+i+s*32), 1.53, True, VERTS[i%3])
                pot(o, q, .277, .259, ACAJOU, True, 8)
        touche = p(0., 4.337, 3.944*s)
        rosace(d, touche+Z*.139*s, X*s, .638, couleur)
    toit(o, d, c, Y*4.242, Z if k==2 else X, 9.784, 9.675, 2.314+k*.54, couleur, 1.96*k)
    return m.enregistrer()


def clos(g, k):
    m = Motif(g, "JardinDuCoude"+str(k))
    o, d, c = m.o, m.d, m.c
    r = Random(7658+k)
    ton = (VERT, ACAJOU, BLEU)[k]
    solide(o, c, p(0., .14, .0), (5.701, .853, .531), PIERRE)
    solide(o, c, p(0., .58, .0), (5.783, .143, .622), LIN)
    for s in (-1, 1):
        a = X*2.731*s
        solide(o, c, a+Y*1.336, (.274, 2.77, .31), NOIX, BOIS)
        disque(o, a+Y*2.743, Y, .231, .149, ton, ÉMAIL, 8)
        o.fut(a+Y*2.821, a+Y*3.116, .183, .018, OR, LAITON, 8)
    if k==1:
        solide(o, c, Y*1.511, (5.221, 1.934, .211), LAIT, CHAUX)
        for i in range(-2, 3):
            t = p(i*1.012, 1.41, .167)
            o.bloc(t, (.144, 1.861, .103), BRUN, BOIS)
            d.bloc(t+Y*.597, (.179, .121, .149), BRONZE, LAITON)
        toit(o, d, None, Y*2.514, X, 5.914, 1.073, .653, "b95743", .342)
        for x in (-1.428, 1.428):
            rosace(o, p(x, 1.69, .188), X, .357, ton)
    else:
        for i in range(-8, 9):
            b = X*i*.307
            h = 1.851-.339*cos(i*.391)
            o.bloc(b+Y*(.58+h)*.5, (.204, h-.58, .087), BRUN, BOIS)
        c.bloc(Y*1.212, (5.223, 1.178, .104), NOIX)
        o.bloc(Y*1.224, (5.527, .124, .191), NOIX, BOIS)
        o.bloc(Y*2.464, (5.861, .193, .292), NOIX, BOIS)
        for i in range(-3, 4):
            q = p(.759*i, 1.619+.188*sin(i), .104)
            brassee(o, q, .713, VERTS[k], r, .871, 14)
            gerbe(d, q+Z*.261, r, .797, True)
            gerbe(d, p(.759*i, .023, .387), r, 1.185, True)
    return m.enregistrer()


def treille(g, k):
    m = Motif(g, "TreilleDuCoude"+str(k))
    o, d, c = m.o, m.d, m.c
    ton = (MER, ACAJOU)[k]
    r = Random(7986+k)
    for s in (-1, 1):
        a = X*(3.848*s)
        solide(o, c, a+Y*2.019, (.321, 4.751, .344), BRUN, BOIS)
        solide(o, c, a+Y*.413, (.632, .944, .681), GRIS)
        o.poutre(a+Y*2.993, a+Y*4.194-X*s*1.449, .176, NOIX)
        for h in (.842, 3.981):
            o.bloc(a+Y*h, (.451, .189, .439), ton, ÉMAIL)
        lanterne(o, a+Y*2.581-X*s*.483, X, .963)
        o.poutre(a+Y*2.902, a+Y*2.902-X*s*.513, .095, BRUN)
    o.bloc(Y*4.337, (8.484, .277, .367), BRUN, BOIS)
    o.bloc(Y*4.513, (8.573, .088, .422), ton, ÉMAIL)
    for i in range(-6, 7):
        a = p(.609*i, 4.64, .0)
        o.poutre(a-Z*.998, a+Z*.991, .148, NOIX)
        brassee(o, a, .896, VERTS[k], r, .662, 19)
        for s in (-1, 1):
            t = a+Z*s*.706-Y*.276
            h = r.uniform(.416, .787)
            d.fut(t, t-Y*h, .021, .011, VERT, TRONC, 6)
            for j in range(7):
                b = t-Y*(j/7.)*h
                u = radial(j*2.4)
                feuille(d, b, u*.185-Y*.147, u.cross(Y)*.119, r.choice(VERTS[k]))
                if j%2==0:
                    corolle(d, b+u*.161, u, Y, .098, (ROUGE, LIN, JAUNE)[i%3], nb=5)
    return m.enregistrer()


def mobilier(g):
    b = {}
    for k in range(3):
        b["Erable", k] = erable(g, k)
        b["Halle", k] = kiosque(g, k)
        co = (MER, VERT, ROUGE)[k]
        r = Random(788+k)
        for nom in ("Fleurs", "Haie", "Caisse", "Fanal", "Banc", "Vasque"):
            m = Motif(g, "Lexio"+nom+str(k))
            o, d, c = m.o, m.d, m.c
            if nom=="Fanal":
                h = 3.348+k*.222
                o.fut(-Y*.24, Y*h, .177, .092, NOIX, FER, 8)
                c.fut(-Y*.17, Y*h, .229, .124, NOIX, PLEIN, 6)
                for y, a, e in ((.233, .294, .646), (.518, .287, .156),
                                 (h-.451, .189, .119), (h+.041, .244, .149)):
                    disque(o, Y*y, Y, a, e, co if e<.3 else BRONZE, ÉMAIL, 8)
                t = Y*h+Z*.493
                o.poutre(Y*h, t+Z*.146, .117, NOIX)
                o.poutre(Y*(h-.659), t, .071, BRONZE, LAITON)
                lanterne(o, t-Y*.461, e=1.264)
                d.fut(Y*(h+.116), Y*(h+.446), .146, .011, OR, LAITON, 8)
                vis = Y*1.892+Z*.158
                rosace(d, vis, X, .193, co, 5+k)
            elif nom=="Banc":
                for s in (-1, 1):
                    o.bloc(p(.991*s, .144, 0.), (.224, .561, .611), PIERRE, GRÈS)
                    o.poutre(p(.993*s, .211, -.247), p(.993*s, 1.101, -.433), .12, BRUN)
                c.bloc(p(0., .177, 0.), (2.711, .647, .611), PIERRE)
                c.bloc(p(0., .756, -.373), (2.681, .612, .141), LIN)
                for j in range(3):
                    o.taille_douce(p(0., .452, (j-1)*.201), (2.69, .106, .179), MIEL, BOIS, k=0)
                    o.bloc(p(0., .661+.179*j, -.267-.037*j), (2.654, .153, .109), co, BOIS)
                    for s in (-1, 1):
                        disque(d, p(.99*s, .662+.179*j, -.216-.037*j), Z, .043, .027, OR, LAITON, 6)
            elif nom=="Vasque":
                o.fut(-Y*.244, Y*.611, .713, .891, GRIS, GRÈS, 10)
                c.fut(-Y*.216, Y*.659, .731, .884, PIERRE, PLEIN, 8)
                disque(o, Y*.321, Y, .824, .097, co, ÉMAIL, 10)
                anneau(o, Y*.61, X, Z, .851, .079, LIN, GRÈS, 10)
                for j in range(8):
                    q = radial(j*2.39)*.548+Y*.582
                    gerbe(d, q, r, 1.02, True, VERTS[k], 9)
                brassee(o, Y*.877, .791, VERTS[k], r, .711, 19)
            elif nom=="Caisse":
                caisse(o, p(-.406, .043, -.128), (.958, .773, .891))
                baril(o, p(.553, -.014, .146), h=1.197, r=.421, nb=9, ouvert=False)
                c.bloc(p(0., .367, 0.), (1.822, .896, 1.059), MIEL)
                for j in range(5):
                    a = radial(j*2.4)
                    d.boule(p(-.406, .871, -.131)+a*.171, (.129, .147, .129),
                            (JAUNE, ROUGE, POMME)[j%3], FRUIT, 6, 3)
            elif nom=="Haie":
                for i in (-1, 0, 1):
                    a = X*i*.577
                    o.fut(a-Y*.114, a+Y*.681, .053, .033, BRUN, TRONC, 6)
                    brassee(o, a+Y*.506, .717, VERTS[k], r, .776, 23)
                    gerbe(d, a+Z*.527, r, .931, True, VERTS[k], 8)
            else:
                gerbe(o, Y*(-.051), r, 1.044, False, VERTS[k])
                gerbe(d, X*.056, r, 1.091, True, VERTS[k])
            b[nom, k] = m.enregistrer()
    return b
