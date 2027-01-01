"""Suribus, quartiers bâtis de la carte 006-v1. Le quai reste indépendant.

L021, L023 et les pages 40–49 de Canon 1 relevées dans la fiche 006 motivent
les lumières orange, les croisillons et les pignons. Les métiers, l'adresse
du restaurant, les cours et les détails sont propres au projet.
"""
import csv
import json
from math import cos, sin, pi, radians
from random import Random

from fabrique_blender import (
    Fabrique, point as p, X, Y, Z, ROOT, radial, equerre, pale, disque,
    anneau, cintre, feuille, cable, melange, GRÈS, BOIS, TUILE, CHAUX,
    PLEIN, LAMPE, ÉMAIL, LAITON, FER, MOUSSE, FRUIT, TRONC, TERRE, ÉTOFFE,
)
from stachion_rues import modele, socle, cadre, lumignon, etal, enseigne, balcon
from karluin_rue import gerbe, pot, banne, jardiniere

BANQUE, FIN = "suribus_faubourgs","suribus_ornements"
ROC, ALB, SABLE, ARGILE = "78645d","eeddb3","c3a17a","ae5c41"
FERRE, BRUN, ROUX, MIEL = "302e38","503031","98613e","ba834f"
BRONZE, OR, LUEUR = "945327","ebb461","ff9e49"
VERT, MER, LIE, SOLEIL = "336856","306d79","942e3b","c38939"
ENDUITS = ("e5c290","d48c60","c96d47","edd1a5","a7b49b","e7bf76",
           "c0886c","dca27c","eacc95","9aaca4","f1d8ae","daa052")
VERNIS = (VERT,MER,LIE,SOLEIL,"617758","886149","5b6291","ce8756")
CHAUDS = ("ffb65c","ffe09f","f79654","ffcb76")
NIVEAUX = (2,3,3,4,2,3,4,2,3,3,2,4)
SOL = 2.2
RESTAURANT = 393
SOURCE = ROOT/"docs/cartes/006-v1/donnees"


class Lot:
    """Détail et appui héritent de la pose du volume principal."""
    def __init__(self,g,nom,groupe):
        self.g,self.nom = g,nom
        self.o = modele(g,BANQUE,nom,groupe)
        self.d = modele(g,FIN,nom+"Fin",groupe+" · près")
        self.c = g.contact(BANQUE,nom)

    def __iter__(self):
        return iter((self.o,self.d,self.c))

    def finir(self):
        self.g.ajouter(BANQUE,self.o,self.c)
        self.g.ajouter(FIN,self.d)
        return self

    def poser(self,q,a=0.,e=1.,detail=86,loin=0):
        self.g.pose(BANQUE,self.nom,q,a,e,loin)
        self.g.pose(FIN,self.nom+"Fin",q,a,e,detail)


def parcelles():
    traces = json.loads((SOURCE/"traces.json").read_text(encoding="utf-8-sig"))
    rues = [r["trace"] for r in traces["rues"][32:56] if len(r["trace"])>5]
    with (SOURCE/"implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        for i,ligne in enumerate(csv.DictReader(f,strict=True)):
            x,z = float(ligne["x_est_m"]),float(ligne["y_sud_m"])
            if (x-735)**2+(z+2720)**2>216**2 or ligne["type"] not in ("toit","arbre"):
                continue
            l,e = float(ligne["largeur_m"]),float(ligne["profondeur_m"])
            a = radians(float(ligne["angle_horaire_deg"]))
            rue = min((q for rue in rues for q in rue),key=lambda q:(q[0]-x)**2+(q[1]-z)**2)
            if rue[0]>x:
                a -= pi
            if i==RESTAURANT and abs(x-674.28)+abs(z+2739.45)>.01:
                raise ValueError("Revoir le restaurant du couchant")
            yield i,ligne["type"],p(x,SOL,z),a,((l-.77)/12.,1.,(e-.96)/13.)


def croisee(g,k):
    lot = Lot(g,"Volets"+str(k),"Lucarnes")
    o,d,c = lot
    couleur = VERNIS[k%len(VERNIS)]
    o.bloc(Z*.025,(1.823,2.079,.145),BRUN,BOIS)
    pale(o,Z*.114,X,Y,1.576,1.852,CHAUDS[k%4] if k%3==1 else MER,LAMPE if k%3==1 else ÉMAIL)
    cadre(d,Z*.163,X,1.728,2.006,ROUX,BOIS,.096,.112)
    o.bloc(Z*.16,(.089,1.937,.154),BRUN,BOIS)
    for s in (-1,1):
        d.bloc(Y*.381*s+Z*.177,(1.627,.064,.123),BRUN,BOIS)
        d.bloc(X*s*.434+Z*.152,(.039,1.825,.063),ROUX,BOIS)
        if k%4!=3:
            t = X*s*1.16+Z*.131
            o.bloc(t,(.483,2.056,.176),couleur,BOIS)
            for i in range(7):
                d.bloc(t+Y*(i-3)*.258+Z*.097,(.406,.113,.067),
                       melange(couleur,1+.177*sin(i*3.4)),BOIS)
            for y in (-.738,.738):
                d.bloc(t+Y*y+Z*.147,(.525,.079,.062),FERRE,FER)
    socle(o,c,-Y*.989+Z*.138,(2.207,.167,.479),ALB)
    if k%4==3:
        o.bloc(Y*1.084+Z*.113,(2.183,.215,.39),ALB,GRÈS)
        jardiniere(d,-Y*.743+Z*.082,X,Random(k+991))
    return lot.finir()


def cintree(o,d,q,u,ton,bois):
    v = u.cross(Y)
    t = q+Y*1.976
    mat = LAMPE if ton in (*CHAUDS,LUEUR) else ÉMAIL
    pale(o,q+Y*1.35+v*.061,u,Y,2.206,1.38,ton,mat)
    for i in range(10):
        a,b = pi*i/10,pi*(i+1)/10
        arcs = [t+v*.062+u*(1.106*cos(h))+Y*(1.059*sin(h)) for h in (a,b)]
        o.face([t+v*.062,*arcs],ton,mat)
        if i%2==1:
            d.poutre(t+v*.115,arcs[0]+v*.073,.062,bois)
    cintre(o,t+v*.123,u,v,1.103,1.047,.204,.308,ALB,GRÈS,13,claveaux=True,cle=.095)
    for s in (-1,1):
        o.bloc(q+u*(s*1.193)+Y*1.301+v*.126,(.213,1.403,.312),SABLE,GRÈS,equerre(u))
        d.bloc(q+u*(s*.397)+Y*1.342+v*.129,(.068,1.323,.12),bois,BOIS,equerre(u))
    o.bloc(q+Y*.671+v*.14,(2.756,.178,.539),ALB,GRÈS,equerre(u))
    o.bloc(t+v*.147,(2.251,.087,.168),bois,BOIS,equerre(u))


def charpente(o,d,c,h,k,ton,bois,r):
    """Deux pans de tuiles canal, faîtière, solives et joues à colombage."""
    montee = (2.92,4.118,3.546,4.681)[k%4]
    teinte = ("a94c35","bd603e","894238","bb724a")[k%4]
    sommet = Y*(h+montee)
    for s in (-1,1):
        bord = X*(s*6.376)+Y*(h-.139)
        ligne = (bord-sommet).normalized()
        n = s*Z.cross(ligne)
        largeur = (bord-sommet).length
        o.bloc((sommet+bord)*.5+n*.109,(largeur,.262,13.821),teinte,TUILE,(ligne,n,Z*s))
        c.bloc((sommet+bord)*.5+n*.109,(largeur,.262,13.821),ROC,PLEIN,(ligne,n,Z*s))
        for j in range(33):
            t = Z*((j-16)*.424)+n*.242
            d.fut(sommet+t,bord+t,.056,.084,melange(teinte,r.uniform(.81,1.26)),TUILE,5)
        for j in range(11):
            q = X*s*6.05+Y*(h-.162)+Z*((j-5)*1.227)
            o.bloc(q,(.832,.26,.217),bois,BOIS)
        q = Z*(s*6.5)
        o.face([q+Y*h-X*(6*s),q+Y*h+X*(6*s),q+sommet],ton,CHAUX)
        o.bloc(q+Y*(h+.481*montee)+Z*(s*.086),(.226,.98*montee,.157),bois,BOIS)
        for t in (-1,1):
            o.poutre(q+Y*h+X*(t*6.018)+Z*(s*.14),q+sommet+Z*(s*.14),.222,bois)
            o.poutre(q+Y*h+X*(t*4.277)+Z*(s*.081),q+Y*(h+.841*montee)+Z*(s*.081),.139,bois)
        q += Y*(h+.386*montee)+Z*(s*.21)
        disque(o,q,Z*s,.742,.13,ALB,GRÈS,12)
        disque(o,q+Z*(s*.082),Z*s,.562,.135,CHAUDS[k%4],LAMPE,12)
        for t in (X,Y):
            d.poutre(q-t*.583+Z*(s*.168),q+t*.583+Z*(s*.168),.094,BRUN)
        d.bloc(q+Y*.656+Z*s*.128,(.231,.274,.221),SABLE,GRÈS)
    o.fut(sommet-Z*6.991+Y*.286,sommet+Z*6.991+Y*.286,.219,.219,teinte,TUILE,10)
    haut = sommet+X*((-1 if k%2 else 1)*2.128)+Z*((k%3-1)*3.63)
    socle(o,c,haut-Y*.34,(1.009,3.713,.947),SABLE)
    o.bloc(haut+Y*1.511,(1.259,.192,1.254),ALB,GRÈS)
    for j in (-1,1):
        d.fut(haut+X*(j*.225)+Y*1.572,haut+X*(j*.225)+Y*2.038,.171,.217,ARGILE,TERRE,7)


def maison(g,k):
    lot = Lot(g,"Logis"+str(k),"Pignons")
    o,d,c = lot
    ton = ENDUITS[k]
    bois = BRUN if k%3 else "6e4033"
    h = 3.773+(NIVEAUX[k]-1)*3.174
    r = Random(6471+89*k)
    # La boutique s'insère dans la niche sans avancer la porte sur la voie.
    socle(o,c,p(0,1.311,-.618),(12.,4.174,11.764),ROC if k%3 else SABLE)
    for s in (-1,1):
        socle(o,c,p(s*3.742,1.311,5.882),(4.516,4.174,1.236),ROC if k%3 else SABLE)
    socle(o,c,Y*((h+3.398)*.5),(12.,h-3.398,13.),ton,CHAUX)
    for i in range(4):
        u=radial(i*pi/2)
        v=u.cross(Y)
        w,e = (12.,13.) if i%2==0 else (13.,12.)
        a = v*(e*.5)
        for j in range(3):
            t = a+u*(j-1)*w*.318
            if i==0 and j==1:
                continue
            genre = (i*3+j+2*k)%7
            if i==0 or genre>3:
                ton_baie = CHAUDS[(k+j+i)%4] if (i==0 or genre==4) else "507685"
                cintree(o,d,t,u,ton_baie,bois)
            else:
                q = t+Y*1.862+v*.093
                o.bloc(q,(2.456,2.088,.219),SABLE,GRÈS,equerre(u))
                pale(o,q+v*.126,u,Y,2.209,1.818,MER,ÉMAIL)
                o.bloc(q-Y*.979+v*.104,(2.653,.174,.512),ALB,GRÈS,equerre(u))
                cadre(d,q+v*.159,u,2.246,1.887,BRUN,BOIS,.097,.164)
                if genre==0:
                    for m0 in range(10):
                        q0 = q+v*.179+u*(m0-4.5)*.212
                        d.bloc(q0,(.204,1.774,.119),VERNIS[k%8],BOIS,equerre(u))
                    for s in (-1,1):
                        d.bloc(q+Y*.643*s+v*.25,(2.289,.085,.098),FERRE,FER,equerre(u))
                else:
                    for m0 in range(-2,3):
                        d.bloc(q+u*(m0*.379)+v*.172,(.058,1.885,.092),BRUN,BOIS,equerre(u))
                    d.bloc(q+Y*.286+v*.185,(2.202,.074,.095),BRUN,BOIS,equerre(u))
                    if genre==2 and j==1:
                        jardiniere(d,q+v*.118-Y*.821,u,r)
        for j in range(8):
            t = a+u*(-w*.5+.246)+Y*(.174+.414*j)+v*.057
            d.bloc(t,(.511+.132*(j%2),.398,.187),melange(SABLE,.769+.389*r.random()),GRÈS,equerre(u))
        for et in range(NIVEAUX[k]):
            y = 3.541+3.174*et
            o.bloc(a+Y*y+v*.038,(w+.247,.265,.334),bois,BOIS,equerre(u))
            d.bloc(a+Y*(y+.17)+v*.139,(w+.265,.078,.164),MIEL,BOIS,equerre(u))
        for j in (-1.5,-.5,.5,1.5):
            q = a+u*(j*(w-.312)/3)+Y*3.479+v*.048
            o.bloc(q+Y*((h-3.479)*.5),(.177,h-3.479,.186),bois,BOIS,equerre(u))
            if k%3!=1:
                for s in (-1,1):
                    if abs(j+s*.417)>1.5:
                        continue
                    d.poutre(q+Y*.121,q+u*(s*.652)+Y*.716,.141,bois)
    charpente(o,d,c,h,k,ton,bois,r)
    return lot.finir()


def entree(g,k):
    lot = Lot(g,"Auvent"+str(k),"Boutiques")
    o,d,c = lot
    laque = VERNIS[k%8]
    socle(o,c,Y*.041-Z*.552,(2.988,.208,1.416),SABLE)
    socle(o,c,Y*1.759-Z*1.148,(2.901,3.211,.222),BRUN,BOIS)
    o.bloc(Y*2.849-Z*.966,(2.671,.617,.146),LUEUR,LAMPE)
    for j in range(12):
        t = p((j-5.5)*.216,1.397,-.951)
        d.bloc(t,(.207,2.489,.186),melange(ROUX,.887+.2*sin(j*2.33)),BOIS)
    for s in (-1,1):
        t = X*s*1.51
        o.bloc(t+Y*1.73-Z*.492,(.293,3.532,1.031),laque,BOIS)
        for j in range(8):
            d.bloc(t+Y*(.214+.399*j)+Z*.073,(.377,.377,.292),SABLE,GRÈS)
        for y in (.719,2.176):
            t0 = p(.656*s,y,-.819)
            d.bloc(t0,(1.178,.12,.083),FERRE,FER)
            for i in range(-2,3):
                disque(d,t0+X*i*.231+Z*.046,Z,.028,.034,OR,LAITON,6)
        q = p(s*.216,1.23,-.798)
        disque(d,q,Z,.105,.148,BRONZE,LAITON,8)
        anneau(d,q+Z*.086-Y*.079,X,Y,.096,.018,OR,LAITON,10)
        lumignon(d,p(s*1.923,2.44,0),X,LUEUR)
    for j in range(11):
        d.bloc(X*(j-5)*.228+Y*2.867-Z*.836,(.049,.628,.123),BRUN,BOIS)
    o.bloc(Y*2.616-Z*.82,(2.674,.117,.164),BRUN,BOIS)
    if k>=4:
        s = 1 if k%2 else -1
        etal(o,d,c,X*(3.974*s)+Z*.572,k,laque)
        banne(o,p(3.894*s,3.367,.017),X,4.063,1.538,.458,laque,7,True,ALB)
        enseigne(d,p(-2.486*s,3.412,.046),k,laque)
    elif k in (1,3):
        jardiniere(d,p(3.883,.881,.128),X,Random(753+k))
    else:
        o.bloc(Y*3.265,(3.672,.223,.62),ALB,GRÈS)
    return lot.finir()


def balcon_fleuri(g,k):
    lot = Lot(g,"Balcon"+str(k),"Ferronneries")
    o,d,c = lot
    balcon(o,d,c,p(0,0,0),X,3.54,VERNIS[k+1])
    jardiniere(d,p((1 if k else -1)*.86,1.093,1.039),X,Random(k+901))
    return lot.finir()


def oranger(g,k):
    lot = Lot(g,"Oranger"+str(k),"Agrumes")
    o,d,c = lot
    r = Random(2841+k)
    socle(o,c,Y*.041,(3.089,.629,3.089),ROC)
    o.bloc(Y*.329,(3.253,.187,3.251),ALB,GRÈS)
    o.bloc(Y*.424,(2.977,.083,2.973),BRUN,TERRE)
    o.fut(Y*.436,Y*4.456,.277,.073,ROUX,TRONC,8)
    c.bloc(Y*2.412,(.453,4.14,.453),ROC,PLEIN)
    for i in range(7):
        u = radial(i*2.394)
        q = u*r.uniform(.944,1.788)+Y*(3.624+i*.287)
        o.courbe([Y*1.694,Y*2.937+u*.44,q],[.128,.104,.04],BRUN,TRONC,6)
        o.boule(q,(1.463,1.28,1.48),r.choice(("698440","446641","386a48")),MOUSSE,7,5)
        for j in range(18):
            v=radial(j*2.396)
            a=q+v*1.028+Y*r.uniform(-.806,.794)
            feuille(d,a,v*.719+Y*r.uniform(-.26,.511),v.cross(Y)*.235,
                    r.choice(("84a648","739e39","54874a")))
            if j%2==0:
                d.boule(a+v*.396-Y*.052,(.153,.143,.151),r.choice(("e38724","ffb637")),FRUIT,6,3)
    for j in range(6):
        gerbe(d,radial(j*1.047)*.921+Y*.453,r,.849,n=6)
    return lot.finir()


def repas(o,d,c,q):
    socle(o,c,q+Y*.843,(2.416,.119,1.159),ROUX,BOIS)
    for s in (-1,1):
        a = q+Z*s*.977
        socle(o,c,a+Y*.432,(2.34,.113,.398),MIEL,BOIS)
        for j in (-1,1):
            t = q+X*j*.853
            socle(o,c,t+Z*s*.371+Y*.399,(.107,.822,.094),BRUN,BOIS)
            socle(o,c,a+X*j*.802+Y*.211,(.214,.417,.314),BRUN,BOIS)
            assiette = q+X*j*.594+Z*s*.293+Y*.927
            disque(d,assiette,Y,.214,.037,ALB,ÉMAIL,12)
            disque(d,assiette+Y*.016,Y,.156,.014,MER,ÉMAIL,12)
            d.boule(assiette+Y*.062,(.113,.065,.071),MIEL,FRUIT)
    pot(d,q+Y*.902,.143,.347,VERT,True)
    gerbe(d,q+Y*1.24,Random(11),.665,n=6)


def restaurant(g):
    """Salle ouverte sur les arches du pont, au-dessus de deux niveaux d'habitation."""
    lot = Lot(g,"TableHaute","Restaurant sans enseigne")
    o,d,c = lot
    # Dégagement de la cage sur le flanc nord. L'escalier revient vers l'eau.
    socle(o,c,p(1.95,3.151,0),(8.1,7.938,13.),SABLE)
    socle(o,c,p(-4.05,3.151,-5.58),(3.9,7.938,1.84),ROC)
    socle(o,c,p(-5.914,5.398,0),(.173,11.506,13.),ARGILE,CHAUX)
    socle(o,c,p(-3.969,3.451,-3.58),(3.824,.218,2.16),ROUX,BOIS)
    socle(o,c,p(-3.014,7.012,5.45),(1.835,.216,2.10),ROUX,BOIS)
    for i in range(2):
        x = -4.90+1.853*i
        a = p(x,i*3.56,4.4 if i==0 else -2.5)
        b = p(x,(i+1)*3.56,-2.5 if i==0 else 4.4)
        l = X*.936
        c.face([a-l,a+l,b+l,b-l],ROC,PLEIN)
        for j in range(20):
            q = a.lerp(b,(j+.5)/20)
            o.bloc(q-Y*.002,(1.852,.182,.345),ROUX,BOIS)
            d.bloc(q+Y*.066+Z*(.166*(1-2*i)),(1.847,.047,.044),MIEL,BOIS)
        for s in (-1,1):
            t = X*s*.882
            o.poutre(a+t-Y*.196,b+t-Y*.196,.243,BRUN)
            o.poutre(a+t+Y*.925,b+t+Y*.925,.108,MIEL)
            for j in range(10):
                q = a.lerp(b,j/9)+t
                o.bloc(q+Y*.407,(.074,1.045,.082),BRUN,BOIS)
    # Retour plein entre les deux courses pour empêcher une chute dans la cage.
    socle(o,c,p(-3.971,3.518,.961),(.098,7.119,6.943),BRUN,BOIS)
    socle(o,c,p(-2.086,7.597,-.955),(.133,1.01,10.545),BRUN,BOIS)
    o.bloc(p(-2.086,8.136,-.955),(.214,.142,10.541),MIEL,BOIS)
    socle(o,c,p(1.952,9.117,-6.373),(8.108,4.102,.281),ARGILE,CHAUX)
    socle(o,c,p(5.879,9.117,0),(.253,4.102,13.),ROC,GRÈS)
    socle(o,c,p(-4.044,9.117,-4.73),(3.866,4.102,.179),ROC,GRÈS)
    socle(o,c,p(0,11.257,0),(12.,.231,13.),SABLE,BOIS)
    for x in (-5.984,-3.922,-2.117,1.909,5.92):
        socle(o,c,p(x,9.126,6.337),(.242,4.124,.267),BRUN,BOIS)
    socle(o,c,p(1.039,7.588,6.361),(10.107,.953,.113),BRONZE,BOIS)
    o.bloc(p(1.039,8.113,6.362),(10.321,.137,.233),MIEL,BOIS)
    for x in (-.545,3.591):
        for h in (.0,3.56):
            cintree(o,d,p(x,h,6.5),X,LUEUR,BRUN)
    for j in range(3):
        q = p(6.,0.,(j-1)*4.137)
        cintree(o,d,q,-Z,LUEUR,BRUN)
        cintree(o,d,q+Y*3.56,-Z,CHAUDS[j],BRUN)
        cintree(o,d,p(5.728,7.12,q.z),Z,CHAUDS[j],BRUN)
        cintree(o,d,p(-6.01,1.214,q.z),Z,CHAUDS[j],BRUN)
        cintree(o,d,p(-6.01,5.293,q.z),Z,LUEUR,BRUN)
    for x in (-4.,0.,4.):
        for y in (0.,3.56):
            cintree(o,d,p(x,y,-6.5),-X,CHAUDS[0],BRUN)
        o.bloc(p(x,8.72,-6.654),(.204,4.651,.324),BRUN,BOIS)
    # Les grandes fenêtres n'occupent pas le flanc réservé à l'escalier.
    for x in (-5.893,-3.97,-2.116,1.914,5.882):
        o.bloc(p(x,3.588,6.51),(.193,7.194,.266),BRUN,BOIS)
        for y in (3.034,6.588):
            d.bloc(p(x,y,6.596),(.347,.404,.337),MIEL,BOIS)
    for i in range(4):
        u = radial(i*pi/2)
        v = u.cross(Y)
        w,e = (12.,13.) if i%2==0 else (13.,12.)
        for h in (3.381,6.943,10.887):
            o.bloc(Y*h+v*(e/2),(w+.336,.281,.372),BRUN,BOIS,equerre(u))
    # Bancs et vaisselle de la salle en hauteur.
    repas(o,d,c,p(2.597,7.12,3.722))
    repas(o,d,c,p(.225,7.12,-2.36))
    for j in range(6):
        q = p(1.857,10.957,j*2.013-4.857)
        o.bloc(q,(8.11,.354,.269),BRUN,BOIS)
        for s in (-1,1):
            o.poutre(q+X*s*3.912-Y*.886,q+X*s*3.06-Y*.108,.179,ROUX)
    for x in (-.02,3.467):
        cintree(o,d,p(x,7.12,-6.186),X,CHAUDS[0],BRUN)
        lumignon(d,p(x,9.85,6.517),X,LUEUR)
    for z in (-3.287,1.43,4.118):
        lumignon(d,p(-5.788,4.842 if z<0 else 2.894,z),-Z,LUEUR)
        lumignon(d,p(5.701,9.463,z),Z,LUEUR)
    # Le portique reste libre côté entrée, aucune enseigne.
    lumignon(d,p(-3.451,2.411,6.51),X,LUEUR)
    jardiniere(d,p(1.033,8.118,6.432),X,Random(63))
    charpente(o,d,c,11.44,2,SABLE,BRUN,Random(728))
    return lot.finir()


def loge(g,k):
    lot = Lot(g,"Soie"+str(k),"Marché aux toiles")
    o,d,c = lot
    teinte = VERNIS[k*2]
    socle(o,c,Y*.005,(9.776,.077,9.729),ROC)
    for i in range(12):
        for j in range(12):
            q = p((i-5.5)*.81,.046,(j-5.5)*.81)
            teinte_sol = ARGILE if (i-5.5)**2+(j-5.5)**2<18 else SABLE
            pale(d,q,X,-Z,.792,.791,melange(teinte_sol,.917+.097*sin(i+2.111*j)),GRÈS)
    for i in (-1,1):
        for j in (-1,1):
            t = p(i*3.93,0,j*3.887)
            socle(o,c,t+Y*1.783,(.217,4.576,.244),BRUN,BOIS)
            socle(o,c,t+Y*.172,(.591,.832,.613),SABLE)
            o.bloc(t+Y*3.64,(.434,.259,.412),OR,LAITON)
            lumignon(d,t+Y*2.226+X*i*.12,-Z*i,LUEUR)
    for s in (-1,1):
        t = p(s*3.93,3.894,0)
        o.bloc(t,(.244,.228,8.846),BRUN,BOIS)
        o.bloc(p(0,3.861,s*3.887),(8.542,.255,.268),BRUN,BOIS)
        banne(o,p(0,5.749,0),X*s,8.877,4.49,1.983,teinte,11,True,ALB)
        for j in (-1,1):
            t = p(4.106*j,3.868,s*3.887)
            o.poutre(t,t-Z*s*3.887+Y*1.911,.149,ROUX)
    o.bloc(Y*5.715,(9.102,.165,.187),BRUN,BOIS)
    if k==0:
        etal(o,d,c,p(-1.723,0,-1.194),5,teinte)
        etal(o,d,c,p(1.891,0,-1.194),7,teinte)
        cable(d,p(-3.819,3.667,3.88),p(3.819,3.667,3.88),.611,.038,MIEL)
        for j in range(11):
            a = p((j-5)*.694,3.085+.481*((j-5)/5)**2,3.891)
            d.face([a-X*.286,a-Y*.571,a+X*.286],VERNIS[j%8],ÉTOFFE)
    else:
        repas(o,d,c,p(0,0,-.653))
        for j in (-1,1):
            q = p(3.566*j,0,1.871)
            pot(d,q,.477,.924,VERT)
            gerbe(d,q+Y*.849,Random(310+j),1.813)
    return lot.finir()


def construire(racine,nom):
    g = Fabrique(nom,"stachion",racine)
    maisons = [maison(g,k) for k in range(len(ENDUITS))]
    entrees = [entree(g,k) for k in range(8)]
    baies = [croisee(g,k) for k in range(8)]
    paniers = [balcon_fleuri(g,k) for k in range(3)]
    arbres = [oranger(g,k) for k in range(2)]
    salle = restaurant(g)
    lots = list(parcelles())
    if len(lots)!=169 or not any(i==RESTAURANT for i,*_ in lots):
        raise ValueError("Revoir les îlots de Suribus")
    for i,typ,q,a,e in lots:
        r = Random(6352+i*719)
        if typ=="arbre":
            arbres[i%2].poser(q,a,r.uniform(.894,1.197))
            continue
        sx,_,sz = e
        u,v = radial(a),radial(a+pi/2)
        def local(x,y,z):
            return q+u*(x*sx)+Y*y+v*(z*sz)
        if i==RESTAURANT:
            salle.poser(q,a,e,132)
            for x,y,z in ((-4.9,2.38,4.532),(-4.627,5.891,-3.682),
                          (1.356,9.712,3.911),(1.777,9.54,-2.16)):
                g.eclairer(local(x,y,z),LUEUR,6.135,1.062)
            continue
        k = r.randrange(len(ENDUITS))
        maisons[k].poser(q,a,e,100)
        front = local(0.,0.,6.5)
        rive = (387<=i<=401 or 459<=i<=469)
        # Des grappes d'ateliers dans les rues perpendiculaires des deux rives.
        marche = (rive and i%3!=2) or i in (402,403,407,409,420,421,432,445,452,
                                          470,471,477,483,484,501,502,510,511,527,532,545,546)
        porte = r.randrange(4)+(4 if marche else 0)
        entrees[porte].poser(front,a,e,78,147)
        if rive or r.random()<.658:
            g.eclairer(local(1.923,2.447,7.011),LUEUR,6.916 if rive else 5.34,.891,.012)
        for et in range(NIVEAUX[k]-1):
            y = 5.184+3.174*et
            for j in range(4):
                t = a+j*pi/2
                d,f = radial(t),radial(t+pi/2)
                l,b = (12.,13.) if j%2==0 else (13.,12.)
                w,h = (sx,sz) if not j%2 else (sz,sx)
                couleur = (k+2*et+j)%8
                for m in (-1,0,1):
                    pt = q+f*(b*h/2)+d*(m*l*w*.318)+Y*y
                    baies[(couleur+int(m==1 and i%3==0))%8].poser(pt,t,(w,1.,h),72,227)
            if (et==0 and (rive or k%2)) or et==2:
                paniers[(k+et)%3].poser(front+Y*(y-1.355),a,e,89,217)
    for k,(x,z,a) in enumerate(((760.,-2755.,-.149),(749.,-2700.,.132))):
        q = p(x,SOL,z)
        loge(g,k).poser(q,a)
        g.eclairer(q+Y*2.976,LUEUR,6.789,1.136)
    for ligne,objets in enumerate(g.lots.values()):
        index = 0
        for objet in objets:
            if not objet.name.startswith("Appuis"):
                index += 1
            objet.location = (21*(index%7),-21*(index//7+ligne*7),0)
    g.finir(p(65.,0.,115.),144.,appuis=[BANQUE])
