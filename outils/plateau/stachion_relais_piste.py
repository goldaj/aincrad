"""Les deux chemins du dernier secteur et les détours de la mer de sable."""
from math import atan2, cos, sin, tau, pi, hypot
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, radial, disque, anneau, lanterne, cable,
    PLEIN, BOIS, FER, LAITON, ÉTOFFE, GRÈS, ÉMAIL, LAMPE,
)
from stachion_relais_atelier import (
    Modele, visser, MER, NUIT, BLEU, VERT, BOIS_NOIR, OR,
    LIN, GRENADE, PLATRE,
)
from stachion_relais_plan import jalons, pistes
from stachion_relais_erosion import (
    arche, banc, prisme, crete, modeles, ROUX,
)


def signal(g, k):
    m = Modele(g, "BorneDePiste"+str(k))
    o, d, c = m.o, m.d, m.c
    teinte = (MER, GRENADE, NUIT)[k]
    h = (2.981, 2.538, 3.587)[k]
    o.fut(-Y*.611, Y*h, .661, .244, PLATRE, GRÈS, 7, nuance=.112)
    c.fut(-Y*.521, Y*h, .622, .266, PLATRE, PLEIN, 7)
    for y, t in ((.602, teinte), (.747, LIN), (.881, teinte), (h-.048, BOIS_NOIR)):
        disque(o, Y*y, Y, .692-.365*(y/h), .132, t, ÉMAIL, 8)
    for s in (-1, 1):
        a = p(0., 1.581, .478*s)
        visser(d, a, X*s, .296, teinte, 6+k)
    if k==1:
        o.poutre(-X*.826+Y*h, X*.826+Y*h, .174, BOIS_NOIR)
        for t in (-1, 1):
            b = X*.659*t+Y*(h-.691)
            lanterne(o, b, X, 1.142)
            d.poutre(b+Y*.326, b+Y*.719, .052, OR, LAITON)
    else:
        prisme(o, Y*h, Y*1.193, .297, "87c8d1" if k else "ffcc79", LAMPE)
        anneau(d, Y*(h+.263), X, Z, .339, .049, OR, LAITON, 12)
    return m.enregistrer()


def point(sol, x, z, decal=.0):
    return p(x, sol.hauteur(x, z)+decal, z)


def assise(sol, q, rayon, tolerance):
    y = [sol.hauteur(q.x+rayon*cos(tau*i/8), q.z+rayon*sin(tau*i/8)) for i in range(8)]
    return max(y)-min(y)<tolerance


def arrets(g, sol, acces, mobilier, abris, arbres):
    """Le métier de la halte, son côté, son arrière-plan et ses abords varient."""
    for j, (n, s, cote, k, retrait) in enumerate(((6, 189., -1, 0, 12.914), (6, 512., 1, 2, 16.762),
                                         (6, 978., -1, 1, 22.128), (6, 1418., 1, 2, 12.914),
                                         (18, 409., -1, 1, 12.914), (18, 1035., 1, 0, 22.128),
                                         (18, 1581., 1, 2, 22.128), (18, 2104.28, 1, 0, 22.128))):
        for d, x, z, u, v in jalons(sol.plan["voies"][n], s, lambda t: 4.152):
            t = p(u, 0., v)*cote
            w = t.cross(Y)
            q = point(sol, x-w.x*retrait, z-w.z*retrait, -.097)
            if acces.libre(q.x, q.z, 7.955) and assise(sol, q, 3.115, .291):
                break
            if d>s+133.:
                raise ValueError(f"Déplacer l'abri {n} à {s:.1f} m")
        else:
            raise ValueError(f"Pas de terrain disponible pour la halte {n}, {s}")
        a = atan2(t.z, t.x)
        acces.reserver(q.x, q.z, 7.955)
        acces.reserver(q.x, q.z, 1.519, (x, z))
        abris[k].poser(q, a)
        g.eclairer(q+Y*2.311+w*1.31, "ffd393", 6.341, 1.662)
        for y in (-1, 1):
            b = q+t*y*(4.32+.51*(k%2))-w*1.166
            e = point(sol, b.x, b.z, -.052)
            if (j+y)%3==1:
                arbres["Dattier"+str(j%2)].poser(e, a, 1.076)
            else:
                mobilier["banc" if y==1 else "pots"+str(k%2)].poser(e, a+y*pi/2)
            b = q+t*y*4.141+w*2.681
            e = point(sol, b.x, b.z, -.038)
            if y>0:
                mobilier["bac"+str(j%2)].poser(e, a)
                arbres["Cycas0"].poser(e+Y*.84, a, .837)
            else:
                arbres["Cycas1"].poser(e, a, 1.23)


def dunes(g, sol, acces, r):
    # Deux langues de roche forment un couloir autour de la cote du désert.
    # Les croissants les plus hauts s'en écartent pour garder la lecture des pistes.
    secteurs = {}
    def lot(x, z):
        cle = f"relais_sables_{int(x//315)}_{int(z//315)}"
        if cle not in secteurs:
            nom = f"BancDesSables{len(secteurs)}"
            secteurs[cle] = g.lot(cle, nom), g.contact(cle, nom)
        return secteurs[cle]
    for s in (-1, 1):
        for j in range(9):
            x = 3100.+s*(46.+j*3.1)+12.*sin(.72*j)
            z = 1316.-j*25.128
            e = 6.8+3.26*(1.+cos(j+1.6*s))
            h = 12.+9.1*(1.+sin(j*.592+.824*s))
            if acces.libre(x, z, e*1.633):
                o, c = lot(x, z)
                q = point(sol, x, z)
                banc(o, c, q, e, h, j*.663, 1.388, ROUX, 14)
                acces.reserver(x, z, e*1.062)
    for i in range(213):
        if i<128:
            a = r.uniform(.0, tau)
            r0 = r.uniform(43., 356.)
            x, z = 3100.+r0*cos(a), 1210.+r0*sin(a)
        else:
            n = r.choice((6, 18))
            axe = sol.plan["voies"][n]
            x0, z0 = r.choice(axe)
            a = r.uniform(.0, tau)
            r0 = r.uniform(36., 133.)
            x, z = x0+r0*cos(a), z0+r0*sin(a)
        if hypot(x-3100., z-1210.)>413. and i<128:
            continue
        demi = r.uniform(28., 72.)
        ep = r.uniform(.432, .813)*demi
        # Le triangle extrême reste sous le terrain, même quand les cornes tournent.
        if not acces.libre(x, z, hypot(demi, 1.59*ep)+2.14):
            continue
        if not assise(sol, point(sol, x, z), demi, 14.):
            continue
        acces.reserver(x, z, .722*demi)
        o, c = lot(x, z)
        crete(o, c, sol.hauteur, point(sol, x, z), radial(r.uniform(-.347, .373)),
              demi, ep, .169*ep, r.uniform(.24, .529), r.uniform(0., tau))
    for k, (o, c) in secteurs.items():
        g.ajouter(k, o, c)


def bornes(g, sol, acces):
    bornes = [signal(g, i) for i in range(3)]
    for n in (6, 18):
        for i, (s, x, z, u, v) in enumerate(jalons(sol.plan["voies"][n], 46., lambda a: 71.+sin(a*.017)*22.)):
            k = (i+n//4)%3
            angle = atan2(v, u)
            cote = -1 if i%2 else 1
            q = point(sol, x-v*cote*5.31, z+u*cote*5.31)
            if not acces.libre(q.x, q.z, 1.134, retenir=True):
                continue
            bornes[k].poser(q, angle+pi/2)
            g.eclairer(q+Y*(3.52, 1.79, 4.11)[k], ("ffe29a", "ffbc73", "90cbff")[k], 6.3, 1.17)


def cirque(o, d, c, sol, t, u, v):
    """Des colonnes en retrait ouvrent deux échappées autour de la rose."""
    r = Random(621117)
    for s in (-1, 1):
        for j in range(7):
            a = .349+j*.266
            q = t+u*s*(26.461*sin(a))-v*(31.62*cos(a)+r.uniform(-3., 3.))
            q = point(sol, q.x, q.z)
            h = 8.116+14.*sin(1.639*j+.143*s)**2
            banc(o, c, q, 3.941, h, j*.726+s*2.71, 1.183)
            for k in range(4):
                z = q-u*s*r.uniform(2.07, 3.893)+v*k*.854
                z = point(sol, z.x, z.z, -.681)
                prisme(o, z, Y*(h*r.uniform(.233, .69))-u*s*.916+v*r.uniform(-1.11, 1.5),
                        r.uniform(.523, 1.129), r.choice(("f0f9f8", "afe5e5", "f9dab3")))
        for j in range(10):
            # Gerbes basses aux deux flancs du socle, deux passages latéraux.
            a = (j-5)*.177
            x = t+s*u*(5.614+cos(a)*2.841)+v*(j-4)*1.322
            q = point(sol, x.x, x.z)
            e = r.uniform(.519, 1.362)
            banc(o, c, q, e, e*.712, j*3.431, n=7)
            for k in range(6):
                z = radial(j*1.72+k*2.4)
                p0 = q+z*(e*1.113)-Y*.33
                prisme(d if k%2 else o, p0, Y*(e*r.uniform(1.11, 2.612))+z*.784,
                        .189+.156*e, r.choice(("eee9cc", "82c3ce", "e5b3b0")))
    for j in range(18):
        a = tau*j/18.
        q = t+radial(a)*2.299
        q = point(sol, q.x, q.z, -.073)
        if abs(radial(a).dot(v))>.683:
            continue
        prisme(d, q, Y*(.988+.483*cos(a*3.)), .229, "f6d8a2")


def vents(g, sol, acces):
    """La fourche au grand balancier et les deux relais de vent de la tour."""
    for j, (n, s, cote) in enumerate(((6, 496., 1), (6, 762., -1), (6, 1253., 1),
                                       (18, 632., -1), (18, 1422., 1))):
        _, x, z, dx, dz = next(jalons(sol.plan["voies"][n], s, lambda _: 1.))
        u = p(dx, 0., dz)*cote
        v = u.cross(Y)
        cle = "relais_vent_"+str(j)
        nom = "VeilleDesPistes"+str(j)
        o, c = g.lot(cle, nom), g.contact(cle, nom)
        d = g.lot(cle, "Proche"+nom)
        q = point(sol, x+v.x*12.911, z+v.z*12.911)
        if not acces.libre(q.x, q.z, 7.627):
            raise ValueError(f"Déplacer l'indicateur {j}")
        acces.reserver(q.x, q.z, 7.627)
        # Orienter la face des châles vers le voyageur, à l'écart de la piste.
        u = radial(atan2(u.z, u.x)+(.413 if j==0 else .927))
        v = u.cross(Y)
        co = (GRENADE, MER, NUIT, VERT, BLEU)[j]
        bouts = []
        for i in (-1, 1):
            t = q+u*(4.41*i)
            t = point(sol, t.x, t.z)
            h = 10.822+.683*sin(j*1.77+i*3.37)+1.653*i
            banc(o, c, t, 2.128, h, j*2.419+i*.673, nuancier=ROUX)
            for k in range(3):
                b = t+u*i*(1.448+k*.745)-v*2.091
                b = point(sol, b.x, b.z)
                prisme(o, b-Y*.674, Y*(1.73+.463*k)+u*i*.671, .437, "ecaf77")
            a = t+Y*(h+1.273)
            o.fut(a-Y*3.261, a+Y*.647, .257, .164, BOIS_NOIR, BOIS, 8)
            disque(o, a+Y*.493, Y, .344, .244, OR, LAITON, 8)
            bouts.append(a)
        a, b = bouts
        cable(o, a, b, 1.617, .093)
        for k in range(13):
            f = (k+.5)/13.
            haut = a.lerp(b, f)-Y*(6.47*f*(1.-f))
            bas = haut-Y*(2.814+.973*sin(k*tau/12.+j*.634))-v*.572
            w = u*.237
            q0 = (haut+bas)*.5+u*.323
            ton = co if k%2 else LIN
            o.face([haut-w, haut+w, q0+w, q0-w], ton, ÉTOFFE)
            o.face([q0-w, q0+w, bas+w, bas-Y*.733, bas-w], ton, ÉTOFFE)
            d.fut(bas-Y*.731, bas-Y*1.133, .036, .141, OR, ÉTOFFE, 7)
        if j==0:
            # Trois branches portant les signes de la palme, du jour, du couchant.
            t = q+Y*1.109
            o.fut(q-Y*.881, t, .961, .688, PLATRE, GRÈS, 8)
            c.fut(q-Y*.881, t+Y*2.449, .961, .368, LIN, PLEIN, 8)
            o.fut(t, t+Y*2.414, .624, .319, co, ÉMAIL, 8)
            for i, a0 in enumerate((.756, 2.088, -.337)):
                t0 = t+Y*(1.094+i*.467)
                d0 = radial(a0)
                o.poutre(t0, t0+d0*2.53, .239, BOIS_NOIR)
                prisme(o, t0+d0*1.834, d0*1.412, .387, (MER, OR, GRENADE)[i])
            lanterne(o, t+Y*2.908, u, 1.573)
            g.eclairer(t+Y*2.908, "ffde91", 7.772, 1.963)
        g.ajouter(cle, o, d, c)


def girouette(g, o, d, c, sol):
    """Au-delà du dernier arc, une rose d'aiguilles s'encadre dans le jour."""
    q = point(sol, 3997.31, 433.52)
    u = radial(1.34)
    v = u.cross(Y)
    cirque(o, d, c, sol, q, u, v)
    o.fut(q-Y*1.466, q+Y*1.184, 2.379, 1.652, LIN, GRÈS, 12)
    c.fut(q-Y*1.466, q+Y*1.211, 2.371, 1.65, LIN, PLEIN, 12)
    for y, r, h, ton in ((.911, 1.97, .264, MER), (1.137, 1.821, .184, OR),
                         (1.346, 1.661, .304, NUIT), (1.521, 1.756, .153, LIN)):
        disque(o, q+Y*y, Y, r, h, ton, ÉMAIL, 16)
    c.fut(q+Y*1.19, q+Y*1.611, 1.65, 1.74, MER, PLEIN, 12)
    t = q+Y*4.887
    for s in (-1, 1):
        b = q+Y*1.59+u*1.234*s
        e = t+u*2.947*s
        o.fut(b, e, .261, .133, OR, LAITON, 10)
        c.fut(b, e, .241, .123, LIN, PLEIN, 7)
        o.fut(e, t, .111, .114, NUIT, FER, 8)
        visser(d, e+v*.108, u, .346, MER)
    for r in (1.684, 2.129, 2.994):
        anneau(o, t, u, Y, r, .079 if r!=2.994 else .146, OR, LAITON, 40)
    o.boule(t, (.636, .636, .636), "fff1b1", LAMPE, 14, 8)
    for j in range(24):
        a = (j+.5)*tau/24
        z = Y*cos(a)+u*sin(a)
        prisme(o, t+z*.353, z*(1.721 if j%2 else 1.29), .155, "79c1c1" if j%2 else LIN)
        disque(d, t+z*2.589, v, .103 if j%2 else .188, .159, NUIT if j%2 else MER, ÉMAIL, 7)
        if j%2==0:
            d.fut(t+z*2.089, t+z*2.947, .043, .048, OR, LAITON, 6)
    g.eclairer(t+v*.321, "ffea98", 10., 2.183)


def voutes(g, sol, acces):
    axe = sol.plan["voies"][18]
    for j, (i, rayon, h, roche, rotation) in enumerate((
            (194, 11., 14., 3.714, .26), (207, 16.4, 23., 5.485, -.436),
            (215, 12.61, 16., 3.211, .071), (222, 23.8, 41., 7.319, -.031))):
        q = point(sol, *axe[i])
        x, z = axe[i-1]
        a = atan2(q.z-z, q.x-x)-pi/2+rotation
        u = radial(a)
        v = u.cross(Y)
        cle = f"relais_voute_{j}"
        nom = f"CouronneDeGypse{j}"
        o, c = g.lot(cle, nom), g.contact(cle, nom)
        d = g.lot(cle, "Proche"+nom)
        arche(o, c, q, u, rayon, h, roche, j*1.342+1.)
        for s in (-1, 1):
            b = q+u*(s*rayon)
            acces.reserver(b.x, b.z, roche*1.419)
            for k in range(6):
                a = k*2.399+s*.419
                t = b+u*s*(roche*(1.+.892*cos(a)))+v*(roche*sin(a)*1.611)
                e = roche*(.502+.19*sin(k))
                t = point(sol, t.x, t.z)
                banc(o, c, t, e, (.72+.362*cos(k*j+s))*h*.457, j+k*.672)
                for indice in range(5):
                    w = radial(indice*2.394)
                    f = t+w*(e*1.214)
                    f = point(sol, f.x, f.z, -.411)
                    prisme(d, f, Y*(1.719+.251*indice)+w*.655, .319, "ecfffa" if j%2 else "ecd5a7")
            if j==3:
                t = q+u*(s*44.6)+v*11.3
                t = point(sol, t.x, t.z)
                arche(o, c, t, u, 15.92, 23.4 if s==1 else 18.7, 4.031, 1.81*s)
                t1 = t+u*s*18.121
                banc(o, c, t1, 6.221, 31.32, 4.78*s)
        if j==3:
            girouette(g, o, d, c, sol)
        g.ajouter(cle, o, d, c)


def abords(g, sol, acces, arbres, rocs, r):
    for n in (6, 18):
        axe = sol.plan["voies"][n]
        # Le sel et les cristaux prennent le pas sur les argiles après le col.
        for j, (s, x, z, u, v) in enumerate(jalons(axe, 11., lambda t: r.uniform(12., 31.))):
            gypse = n==18 and s>1731.
            for k in (-1, 1):
                t = (6.773+.371*sin(s))*k
                q = point(sol, x-v*t, z+u*t)
                if acces.libre(q.x, q.z, 2.612) and assise(sol, q, 1.362, .233):
                    rocs["ride"+str(j%3)].poser(q, atan2(v, u)+.36*k, loin=93)
            for k in (-1, 1):
                d = k*r.uniform(15., 69.)
                x0, z0 = x-v*d, z+u*d
                echelle = r.uniform(.483, 1.632)*(1.76 if gypse else 1.)
                if acces.libre(x0, z0, echelle*3.824, retenir=True):
                    i = r.choice((1, 1, 3, 3, 2) if gypse else (0, 0, 2, 2, 3))
                    q = point(sol, x0, z0, -.076)
                    rocs["lame"+str(i)].poser(q, atan2(v, u)+r.uniform(-.733, .961),
                                                (echelle, echelle*r.uniform(.713, 1.956), echelle), 101)
                    if gypse and i%2:
                        g.eclairer(q+Y*echelle*1.4, "a4cdec", 3.73*echelle, .723)
            for k in range(6):
                d = r.choice((-1, 1))*r.uniform(4.433, 15.4)
                y = r.uniform(-8., 8.)
                x0, z0 = x+u*y-v*d, z+v*y+u*d
                a = r.uniform(.0, tau)
                echelle = r.uniform(.489, 1.236)
                if not acces.libre(x0, z0, 1.619*echelle, retenir=True):
                    continue
                q = point(sol, x0, z0, -.028)
                if k in ((0, 2, 4) if gypse else (1,)):
                    i = r.choice((1, 1, 3) if gypse else (0, 2))
                    rocs["cristal"+str(i)].poser(q, a, echelle, fin=46, loin=186)
                elif k in (3, 5):
                    rocs["pierre"+str(j%4)].poser(q, a, echelle, loin=135)
                else:
                    arbres["Herbe"+str(k%3)].poser(q, a, echelle, fin=44, loin=134)


def pistes_du_sud(g, sol, arbres, abris, mobilier):
    r = Random(86531)
    acces = pistes(sol.plan)
    acces.reserver(3240., 1720., 81.)
    rocs = modeles(g)
    voutes(g, sol, acces)
    acces.reserver(3997.31, 433.52, 12.)
    arrets(g, sol, acces, mobilier, abris, arbres)
    vents(g, sol, acces)
    bornes(g, sol, acces)
    dunes(g, sol, acces, r)
    abords(g, sol, acces, arbres, rocs, r)
