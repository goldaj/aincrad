"""Coupe d'une améthyste, halte de tailleurs et quatorze tentes du plan 008."""
import csv
import json
from math import cos, sin, tau, pi, hypot, radians
from random import Random

from ensembles_blender import SCENES
from fabrique_blender import (Fabrique, ROOT, X, Y, Z, point as P, equerre, disque, lanterne, cable,
                              feuille, corolle, ÉTOFFE, ÉMAIL, LAITON, ROC, GRÈS, BOIS, FER, PLEIN, LAMPE)
from stachion_galey_ouvrage import Lot
from stachion_detour import banc, couchage, seau
from relief_jeu import Relief

NOM = "GeodesFriben"
X0, Z0 = 2470., -3200.
U = P(.765, 0., .644).normalized()
V = U.cross(Y)
LIN, SAFRAN, BRONZE, NUIT, CUIR = "ece1c3", "edb245", "c08b4f", "343348", "734337"
BOIS_CLAIR, BLE, LICHEN = "ac7347", "cdab72", "6e8145"
BASALTES = ("333647", "484858", "55535e", "695d66", "3e4547")
AMETHYSTE = ("342252", "582b89", "8048b9", "ad71da", "d1aaea", "f7e9ff")
AIGUE = ("11394a", "155472", "218098", "4db8b5", "99e3d8", "d9fff0")
MIEL = ("5e3427", "984923", "ba6d21", "e69f41", "fed278", "fff0ba")
TOILES = ("933f3d", "356676", "456451", "ae6335", "603c64", "9c4b35", "436c74")


class Atelier(Lot):
    def __init__(self, g, sol, nom):
        self.g, self.sol = g, sol
        self.cle = "geodes_" + nom.lower()
        self.o = g.lot(self.cle, "Geodes" + nom)
        self.d = g.lot(self.cle, "ProcheGeodes" + nom)
        self.c = g.contact(self.cle, "Geodes" + nom)
        self.r = Random(8290 + sum((j + 1)*ord(c) for j, c in enumerate(nom)))

    def sol_a(self, p, dy=0.):
        return P(p.x, self.sol.hauteur(p.x, p.z)+dy, p.z)

    def pied(self, u, v, dy=0.):
        return self.sol_a(P(X0, 0., Z0)+U*u+V*v, dy)


def face(o, points, normale, ton, mat):
    if (points[1]-points[0]).cross(points[-1]-points[0]).dot(normale)<0.:
        points = list(reversed(points))
    o.face(points, ton, mat)


def cristal(o, base, direction, r, h, palette, gen, simple=False):
    """Prisme à pointe décentrée. Face claire au bord d'une bande de croissance."""
    n = direction.normalized()
    u = n.cross(Y if abs(n.y)<.9 else X).normalized()
    v = n.cross(u)
    phase = gen.uniform(0., tau)
    axes = [u*cos(phase+i*tau/6)+v*sin(phase+i*tau/6) for i in range(6)]
    pied = [base+a*r*.83 for a in axes]
    centre = base+n*(h*.68)
    haut = [centre+a*r for a in axes]
    pointe = base+n*h+u*(r*gen.uniform(-.29,.29))
    for j in range(6):
        k = (j+1)%6
        ton = palette[(j+1)%3+1]
        if simple:
            o.face([pied[j],pied[k],haut[k],haut[j]], ton, ÉMAIL)
        else:
            a,b = pied[j].lerp(haut[j],.78),pied[k].lerp(haut[k],.78)
            o.face([pied[j],pied[k],b,a], ton, ÉMAIL)
            o.face([a,b,haut[k],haut[j]], palette[j%3+2], ÉMAIL)
        o.face([haut[j],haut[k],pointe], palette[3+j%3], ÉMAIL)


def ouverture(m, p, u, largeur, hauteur, palette):
    """Boucles concentriques, croûte fracturée, calcédoine, cœur cristallin."""
    o, d, g = m.o, m.d, m.r
    v = u.cross(Y)
    n = 31
    phase = [tau*(i+g.uniform(-.18,.18))/n for i in range(n)]
    rayon = [g.uniform(.945,1.08) for _ in phase]
    # Les retraits suivent la même coupe. La paroi interne se creuse ensuite vers le fond.
    section = [(-.98,.16),(-.83,.77),(-.44,1.09),(-.05,1.),(.016,.966),
               (.02,.903),(.048,.865),(.077,.796),(.053,.761),(-.02,.715),
               (-.19,.695),(-.38,.58),(-.55,.417),(-.65,.21)]
    tons = [None,None,None,"7f777b","dbc7a6","ac816c","f5dfbd","c7a6a4",
            palette[4],palette[2],palette[1],palette[0],palette[1]]
    def radial(i):
        return u*cos(phase[i])+Y*sin(phase[i])
    boucles = []
    for k,(z,e) in enumerate(section):
        boucle = []
        for i,t in enumerate(phase):
            axe = u*(largeur*cos(t))+Y*(hauteur*sin(t))
            bruit = g.uniform(-.074,.074) if k<3 else .011*cos(5*t)
            boucle.append(p+axe*(rayon[i]*e)+v*(largeur*(z+bruit)))
        boucles.append(boucle)
    for k,(a,b) in enumerate(zip(boucles,boucles[1:])):
        for j in range(n):
            l = (j+1)%n
            axe = (radial(j)+radial(l)).normalized()
            direction = (axe-v*(.86 if k<2 else -.7)) if k<3 else (v if k<9 else v*.57-axe)
            ton = tons[k] or g.choice(BASALTES)
            for tri in ([a[j],a[l],b[l]], [a[j],b[l],b[j]]):
                face(o,tri,direction,ton,ROC if k<3 else GRÈS if k<8 else ÉMAIL)
                if k<=3 or k>=9:
                    face(m.c,tri,direction,ton,PLEIN)
            if k>=9:
                for t in range(3 if k<12 else 2):
                    h = largeur*g.uniform(.047,.16)
                    r = h*g.uniform(.18,.37)
                    f = (t+g.uniform(.15,.83))/3
                    q = a[j].lerp(a[l],f).lerp(b[j].lerp(b[l],f),g.uniform(.08,.87))
                    if q.y<p.y-.31*hauteur and abs((q-p).dot(u))<1.78: continue
                    sens = (v*g.uniform(.21,.89)-axe+u*g.uniform(-.23,.23)).normalized()
                    cristal(o,q-sens*r*.63,sens,r,h,palette,g,True)
                    for signe in (-1,1):
                        cristal(d,q+u*signe*r,sens+u*(signe*.43),r*.45,h*.6,palette,g,True)
    for k,z,sens in [(0,-1.,-v),(-1,-.69,v)]:
        centre = p+v*(z*largeur)
        for j,a in enumerate(boucles[k]):
            tri = [centre,a,boucles[k][(j+1)%n]]
            face(o,tri,sens,NUIT if k==0 else palette[1],ROC if k==0 else ÉMAIL)
            face(m.c,tri,sens,NUIT,PLEIN)
    m.g.eclairer(p-v*(largeur*.21),palette[4],largeur*1.27,1.72,.016)


def affleurement(m,p,u,r,h):
    """Prismes irréguliers du lit de roche, gros contacts regroupés par colonne."""
    v = u.cross(Y)
    a = m.r.uniform(.09,.31)
    n = m.r.randrange(5,9)
    contour = [u*cos(tau*i/n)+v*(.83*sin(tau*i/n)) for i in range(n)]
    tours = [[p+q*(r*e)+Y*(h*y-.42)+u*(h*y*a) for q in contour]
             for e,y in ((1.,0.),(.87,.86),(.57,1.))]
    for j in range(n):
        k = (j+1)%n
        for bas,haut in zip(tours,tours[1:]):
            m.face([bas[j],haut[j],haut[k],bas[k]],m.r.choice(BASALTES),ROC)
        m.face([p+Y*(h-.416)+u*(h*a),tours[-1][k],tours[-1][j]],"868083",ROC)

def tente(m, x, z, rayon, angle, i):
    o, d = m.o, m.d
    q = m.sol_a(P(x,0.,z))
    v = -P(cos(angle),0.,sin(angle))
    u = Y.cross(v)
    toile = TOILES[(i*3+i//3)%len(TOILES)]
    h = 2.69+.095*rayon
    fleche = rayon*(.61 if i%3 else .79)
    cote = q+Y*h
    pointe = cote+Y*fleche+u*(.24 if i%3==0 else .0)
    # Arêtes au droit de la couture et de la retombée, doubles pans au vent.
    def axe(k):
        a = tau*k/20.
        return v*cos(a)+u*sin(a)
    for k in range(20):
        a,b = axe(k),axe(k+1)
        p0,p1 = q+a*rayon,q+b*rayon
        t0,t1 = cote+a*rayon,cote+b*rayon
        a0,a1 = t0+a*.24,t1+b*.24
        couleur = toile if (k//2+i)%4 else LIN
        if k not in (0,19):
            for j in range(3):
                bas,haut = (-.179,h-.36,h-.23,h)[j:j+2]
                m.face([p0+Y*bas,p1+Y*bas,p1+Y*haut,p0+Y*haut],(LIN,toile,SAFRAN)[j],ÉTOFFE)
            if k%2:
                m.fut(m.sol_a(p0,-.17),t0+Y*.133,.063,.049,CUIR,BOIS,7)
                o.poutre(p0+Y*(h-.373),p1+Y*(h-.373),.053,BRONZE,LAITON)
        demi = (a0+a1)*.5
        o.face([a0,demi-Y*(.251+.05*(k%3)),a1],LIN if k%2 else toile,ÉTOFFE)
        a2,b2 = a0.lerp(pointe,.48)-Y*.14,a1.lerp(pointe,.48)-Y*.14
        for pol in ([a0,a1,b2,a2],[a2,b2,pointe]):
            face(o,pol,Y,couleur,ÉTOFFE)
            face(m.c,pol,Y,couleur,PLEIN)
        o.poutre(a0,a2,.033,SAFRAN,ÉTOFFE)
        o.poutre(a2,pointe,.031,SAFRAN,ÉTOFFE)
        d.poutre(a0,a1,.047,BRONZE,LAITON)
        if k in (3,7,13,17):
            t = m.sol_a(q+a*(rayon+1.23))
            cable(o,t0,t+Y*.194,.105,.018,BLE,6)
            m.fut(t-Y*.073,t+Y*.31,.053,.068,BOIS_CLAIR,BOIS,6)
    o.fut(pointe-Y*.21,pointe+Y*.637,.065,.037,CUIR,BOIS,9)
    disque(o,pointe+Y*.013,Y,.268,.123,SAFRAN,LAITON,10)
    haut = pointe+Y*.619
    o.face([haut,haut-Y*.394,haut+X*(.8+rayon*.139)-Y*.117],toile,ÉTOFFE)
    for k in (-1,1):
        p = q+axe(k)*rayon
        m.fut(m.sol_a(p,-.12),p+Y*(h+.16),.101,.083,BOIS_CLAIR,BOIS)
        for t in (.23,h-.22,h+.03):
            disque(o,p+Y*t,Y,.117,.077,BRONZE,LAITON,10)
        ancre = q+axe(k*2)*rayon
        # Le pan roulé s'évase dans la partie haute du montant.
        o.face([p+Y*.15,ancre+Y*.076,p+v*.061+Y*1.21],toile,ÉTOFFE)
        o.face([p+Y*h,ancre+Y*h,p+v*.061+Y*1.21],toile,ÉTOFFE)
        if k==1:
            lanterne(d,p+v*.211+Y*1.641,u,.694,"ffd485",CUIR)
    o.poutre(q+axe(-1)*rayon+Y*h,q+axe(1)*rayon+Y*h,.154,CUIR,BOIS)
    lanterne(o,q+Y*(h+.142),u,1.173,"fee1ae",NUIT)
    m.g.eclairer(q+Y*(h-.32),"ffcb94",rayon+1.14,1.09,.014)
    # Un tapis suit le terrain. Chaque échoppe a ses outils ou un couchage.
    for j in range(10):
        a,b = (j-5)*.24,(j-4)*.24
        tapis = [m.sol_a(q+u*w+v*l,.018) for w,l in [(-.784,a),(-.784,b),(.784,b),(.784,a)]]
        o.face(tapis,SAFRAN if j in (1,8) else toile,ÉTOFFE)
    if i%3==1:
        couchage(o,d,m.c,m.sol_a(q-v*(rayon-.99)),u,toile)
        seau(o,d,m.sol_a(q+u*(rayon-.68)),BRONZE)
    else:
        ton = (MIEL,AMETHYSTE,AIGUE)[i%3]
        p = m.sol_a(q-v*(rayon-.92))
        base = banc(o,m.c,p,u,rayon*.97,.91,.825,BOIS_CLAIR)
        for j in (-2,-1,0,1,2):
            t = base+u*(j*rayon*.153)+v*.075*(-1)**j
            disque(d,t+Y*.043,Y,.142,.086,NUIT,GRÈS,9)
            cristal(d,t+Y*.085,Y+u*(j*.09),.136,m.r.uniform(.23,.573),ton,m.r)
        banc(o,m.c,m.sol_a(q-u*(rayon-.83)),v,1.571,.463,.497,toile)
        if i%3==2:
            seau(o,d,m.sol_a(q+u*(rayon-.83)),CUIR,1.094)
    if rayon>3.1:
        a = m.sol_a(q+u*(rayon-.81)-v*.27)
        banc(o,m.c,a,v,1.458,.56,.817,CUIR)
        seau(o,d,a+Y*.817,SAFRAN,.74)


def comptoir(m, t, u, palette):
    """Tréteaux sous une aile de toile. Pierre brute, échantillons et maillets."""
    o,d = m.o,m.d
    v = u.cross(Y)
    p = m.sol_a(t)
    b = banc(o,m.c,p,u,4.52,1.086,.86,CUIR)
    for j in range(-4,5):
        a = b+u*(j*.445)+v*((j%3)*.131-.12)
        disque(o,a+Y*.041,Y,.192,.082,BRONZE,LAITON,12)
        cristal(o,a+Y*.076,Y+u*(j*.063),.156,.264+.116*(j%4),palette,m.r)
        d.fut(a-v*.315+Y*.032,a-v*.182+Y*.027,.025,.026,BOIS_CLAIR,BOIS,6)
        d.poutre(a-v*.185-u*.093+Y*.054,a-v*.186+u*.094+Y*.054,.073,NUIT,FER)
    for s in (-1,1):
        a = p+u*2.559*s
        m.fut(m.sol_a(a,-.148),a+Y*3.769,.141,.094,BOIS_CLAIR,BOIS,10)
        o.poutre(a+Y*2.733-v*1.388,a+Y*2.733+v*1.388,.177,CUIR,BOIS)
        lanterne(o,a+v*1.117+Y*2.387,u,.961,"ffc872",NUIT)
        for z in (-1,1):
            o.poutre(a+Y*1.867,a+v*z*1.23+Y*2.753,.133,CUIR,BOIS)
            o.poutre(a+Y*3.579,a+v*z*1.37+Y*2.73,.127,BOIS_CLAIR,BOIS)
    o.poutre(p-u*2.86+Y*3.643,p+u*2.86+Y*3.643,.181,CUIR,BOIS)
    for k in range(-5,5):
        a,b = p+u*(k*.55),p+u*((k+1)*.55)
        for s in (-1,1):
            c,e = a+v*(s*1.467)+Y*2.776,b+v*(s*1.467)+Y*2.776
            m.face([a+Y*3.696,b+Y*3.696,e,c],LIN if k%2 else palette[2],ÉTOFFE)
            o.face([c,e,(c+e)*.5-Y*.288],SAFRAN,ÉTOFFE)


def massif(m, p, taille):
    g = m.r
    for i in range(11):
        t = i*.817
        u = X*cos(t)+Z*sin(t)
        v = u.cross(Y)
        pied = m.sol_a(p+u*g.uniform(.0,.62)*taille,-.024)
        feuille(m.o,pied,Y*(g.uniform(.24,.57)*taille)+u*.28,v*(.073*taille),
                (LICHEN,"397551","829047","3c735a")[i%4])
        if i%3==0:
            b = pied+Y*(taille*g.uniform(.42,.722))+v*.086
            m.d.fut(pied,b,.017,.011,LICHEN,BOIS,5)
            corolle(m.d,b,u,v,.111*taille,("ffc459","e99376","b681cd","ecdbb1")[i//3],nb=6)

def construire(racine, nom=NOM, monde=None):
    SCENES[nom] = "friben"
    base = monde or racine/"jeu/monde"
    doc = json.loads((base/"friben.json").read_bytes())
    sol = Relief.depuis_disque(base/"friben.bin",doc)
    g = Fabrique(nom,"friben",racine)
    # Le chemin 10 reste ouvert au milieu des deux coupes. Le dos des colonnes
    # s'éloigne du chemin, la taille et la teinte suivent le gisement.
    for titre,u,v,r,h,minerai in (("Auvent",.0,-17.8,9.3,7.89,AMETHYSTE),
                                  ("Faille",-6.3,18.1,5.63,4.87,AIGUE)):
        m = Atelier(g,sol,titre)
        signe = 1 if v<0 else -1
        p = m.pied(u,v)
        ouverture(m,p+Y*(h*.412),U*signe,r,h,minerai)
        for k in (-1,1):
            for j in range(6):
                a = u+k*(r*(.94+.164*j)+m.r.uniform(-.42,.42))
                b = v+signe*m.r.uniform(-4.3,.73)
                pied = m.pied(a,b)
                affleurement(m,pied,U*k,1.51-.117*j,h*m.r.uniform(.457,.99)*(1.-.141*j))
                tour = m.pied(a,b+signe*1.77)
                cristal(m.o,tour-Y*.29,Y-U*k*.175,.41,1.248+m.r.random(),minerai,m.r)
                m.c.fut(tour-Y*.27,tour+Y*1.166,.429,.255,NUIT,PLEIN,6)
                massif(m,tour+V*signe,.78)
        m.ajouter()
    m = Atelier(g,sol,"Etals")
    comptoir(m,m.pied(-12.4,-8.7),U,AMETHYSTE)
    comptoir(m,m.pied(10.24,10.64),-U,MIEL)
    # Deux balises jumelles conduisent à la cavité sans fermer le passage.
    for k in (-1,1):
        a = m.pied(k*4.74,-11.07)
        m.fut(a-Y*.19,a+Y*.94,.639,.493,NUIT,GRÈS,9)
        for j in range(3):
            disque(m.o,a+Y*(.64+.132*j),Y,.583-.013*j,.056,BRONZE,LAITON,10)
        cristal(m.o,a+Y*.94,Y+U*k*.111,.37,1.52,AMETHYSTE,m.r)
        for j in range(6):
            axe = U*cos(j*tau/6)+V*sin(j*tau/6)
            cristal(m.d,a+Y*.914+axe*.33,Y+axe*.75,.149,.551,MIEL,m.r)
        m.g.eclairer(a+Y*1.73,"e5cfff",3.64,.8)
    for k in (-1,1):
        a = m.pied(k*24.,-5.)
        b = m.pied(k*24.,5.)
        for t in (a,b):
            m.fut(t-Y*.31,t+Y*4.61,.156,.121,CUIR,BOIS,10)
            disque(m.o,t+Y*4.472,Y,.184,.146,BRONZE,LAITON)
            cristal(m.o,t+Y*4.561,Y,.283,.61,MIEL,m.r)
        cable(m.o,a+Y*4.21,b+Y*4.21,.68,.041,BLE,21)
        for j in range(1,14):
            s = j/14
            f = a.lerp(b,s)+Y*(4.21-4*.68*s*(1.-s))
            if j in (2,7,12):
                lanterne(m.o,f-Y*.26,U,.94,"ffc468",NUIT)
                m.g.eclairer(f-Y*.48,"ffbd7d",5.21,.86,.021)
            else:
                m.o.face([f-V*.293,f+V*.293,f-Y*(.46+.134*(j%3))],
                         (LIN,SAFRAN,"3e7367","bc5133")[j%4],ÉTOFFE)
    m.ajouter()
    parcelles = ROOT/"docs/cartes/008-v1/donnees/implantations.csv"
    tentes = []
    with parcelles.open(encoding="utf-8-sig",newline="") as f:
        for ligne in csv.DictReader(f,strict=True):
            x,z,w,d,a = (float(ligne[k]) for k in ("x_est_m","y_sud_m","largeur_m",
                                                    "profondeur_m","angle_horaire_deg"))
            if hypot(x-X0,z-Z0)<102.:
                if ligne["type"]!="tente" or w!=d: raise ValueError(ligne)
                tentes.append((x,z,w*.5,radians(a)))
    if len(tentes)!=14: raise ValueError("Revoir les emprises du relais")
    for j in range(4):
        m = Atelier(g,sol,"Camp"+str(j))
        for i,(x,z,r,a) in enumerate(tentes):
            if int(a*2/pi)!=j: continue
            tente(m,x,z,r,a,i)
            outward = P(cos(a),0.,sin(a))
            u = outward.cross(Y)
            q = P(x,0.,z)
            for k in (-1,1):
                for b in range(2):
                    massif(m,q-outward*(r+1.23+b*.64)+u*(k*(1.986+b*.281)),m.r.uniform(.84,1.32))
            if i%2==0:
                for k in range(4):
                    p = m.sol_a(q+outward*(14.+1.97*k)+u*(1.49*k-4.1))
                    affleurement(m,p,u,m.r.uniform(2.6,4.24),m.r.uniform(4.5,12.76))
        m.ajouter()
    g.finir(P(X0,21.,Z0),113.)
