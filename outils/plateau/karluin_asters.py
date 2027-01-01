"""Calades du pavillon, asters de pierre et derniers vestiges du dôme."""
from karluin_meridien import U,F,q,PATINE,FEUILLES_CLAIRES
from karluin_pavillon import P,R
from karluin_lichen import *
from karluin_mecanique import *


def pierrier(o,d,f,c,p,u,v,r):
    # La tablette repose encore sur les deux premières assises du mur.
    # Les pierres se dispersent autour d'un linteau de basalte cassé.
    for j in range(7):
        a=p+u*(j-3)*1.047
        h=(.46,.79,1.14,1.78,1.391,.86,.54)[j]
        socle=a+Y*(h-.692)*.5
        bloc(o,c,socle,(1.043,h+.692,1.473),r.choice(PAREMENT),BLOC,u,.049)
        moellon(d,a+Y*h,1.054,.151,1.592,u,PÂLE,.063,j)
        if j==3:
            disque(o,a+Y*(h+.193),Y,.787,.198,MARBRE,GRÈS,12)
            q0=a+Y*(h+1.191)
            o.poutre(a+Y*(h+.18),q0,.201,BRONZE,LAITON)
            disque(o,q0,v,.828,.137,BLEU,ÉMAIL,17)
            for s in (-1,1):
                roue(d,q0+v*s*.136,u*s,Y,.967,8)
            disque(c,a+Y*(h+.881),Y,.594,1.716,PIERRE,PLEIN,8)
        else:
            t=a+Y*(h+.137)
            brassee(f,t,.799,JAUNE_LICHEN if j%2 else FOUGERES,r,.236,9,True)
            if j%2: lierre(d,t+v*.763,u,v,r,.941,1.062,FEUILLES_CLAIRES,4)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="vestibule_du_ciel"
    o,c=paire(g,cle,"FleurDesDalles")
    d=g.lot(cle,"ProchePavillon")
    f=g.lot(cle,"CanopPavillon")
    r=Random(565431)
    relief=lecture(racine)
    for i in range(12):
        a=tau*(i+.5)/12+(.119 if i==0 else -.119 if i==11 else 0.)
        v=U*sin(a)+F*cos(a)
        u=v.cross(Y)
        p=P+v*R
        h=(1.93,4.66,7.15,7.15,7.15,7.15,7.15,7.15,7.15,7.15,2.67,1.16)[i]
        t=p+Y*h
        # Le regard traverse la brèche des deux fûts courts. Le limbe
        # d'émail regarde vers le centre et la coupe garde son ciel ouvert.
        if i in (0,1,10,11):
            a=p+Y*(h*.611)
            for j in range(3):
                anneau(d,a-Y*.077*j,X,Z,.661,.023,BRONZE if j!=1 else PATINE,LAITON,20)
            t=p+Y*(h-.183)
            brassee(f,t,.754,FOUGERES,r,.633,9,True)
            lierre(d,t-v*.636,-u,-v,r,min(h-.174,1.273),.876,FEUILLES_CLAIRES,3)
        else:
            a=p+Y*4.324
            for y in (0.,.333):
                couronne(o,a+Y*y,.697,.103,BRONZE,LAITON,18)
            for s in (-1,1):
                q0=a+u*.631*s
                o.poutre(q0,q0+u*.611*s,.089,BRONZE,LAITON)
                o.poutre(q0+u*.541*s,q0+u*.541*s-Y*.271,.024,OR,LAITON)
                lanterne(o,q0+u*.541*s-Y*.621,u,.86,"ffd494")
            if i in (2,4,7,9):
                q0=p+Y*9.826-v*.491
                lierre(d,q0,-u,-v,r,4.541,2.449,FEUILLES_CLAIRES,6)
                brassee(f,q0,1.011,FOUGERES,r,.52,10)
        # Rester hors du passage vers la porte basse et de sa plateforme.
        for j in range(5):
            n=v*cos(j*1.193)+u*sin(j*1.193)
            q0=p+n*1.081+Y*.031
            if abs((q0-P).dot(U))<2.616: continue
            nappe(d,q0,u,v,r.uniform(.36,1.037),.613,r.choice(FEUILLES_CLAIRES),r)
            gerbe(d,q0,r,r.uniform(.672,1.418),True,FOUGERES,11)
            brassee(f,q0,.677,FOUGERES,r,.318,8,True)
    # Dalles sciées en biais. Une légère variation de joint fait
    # disparaître la limite géométrique entre le socle et le relief.
    for i in range(11):
        for j in range(-4,5):
            d0=9.811+i*1.237
            x=j*1.397+.084*d0+(.32 if i%2 else -.32)
            p0=q(x,d0)
            p0.y=relief.hauteur(p0.x,p0.z)
            if (p0-P).length<10.737: continue
            col=r.choice(PAREMENT)
            moellon(o,p0-Y*.094,1.374,.223,1.205,U,col,.036,r.random())
            if j in (-3,3):
                a=p0+Y*.033
                pale(d,a,U,F,.143,1.137,OR,LAITON)
                for s in (-1,1):
                    pale(d,a+U*.186*s,U,F,.072,1.09,VERT,ÉMAIL)
            if abs(j)>=3 and r.random()<.691:
                gerbe(d,p0+Y*.043,r,.784,True,FEUILLES_CLAIRES,6)
    for j in (-1,1):
        p0=q(j*12.713,6.158)
        p0.y=relief.hauteur(p0.x,p0.z)
        pierrier(o,d,f,c,p0,F*j,U*j,r)
        for i in range(43):
            x=j*r.uniform(7.936,15.731)
            z=r.uniform(-9.885,17.716)
            q0=q(x,z)
            if (q0-P).length<10.479 or abs(x-j*12.713)<1.399 and abs(z-6.158)<4.618: continue
            q0.y=relief.hauteur(q0.x,q0.z)
            taille=r.uniform(.467,1.344)
            brassee(f,q0+Y*.181*taille,taille,FOUGERES,r,.366,9,True)
            gerbe(d,q0,r,taille*1.583,True,JAUNE_LICHEN,8)
            nappe(d,q0+Y*.029,F,U,taille*.813,taille*.563,r.choice(FEUILLES_CLAIRES),r)
    g.ajouter(cle,o,d,f,c)
    g.finir(P,22.)
