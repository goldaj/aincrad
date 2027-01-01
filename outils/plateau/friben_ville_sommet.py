"""Une place nue, trois entailles, le portail sur son avancée méridionale."""
# ruff: noqa: F403,F405
from friben_ville_atelier import *


def porte(m):
    o,d=m.o,m.d
    q=V(0.,HAUT,5.73)
    m.bloc(q+Y*.213+Z*.304,(6.093,.426,4.386),TENDRE)
    gradins(o,m.c,[q-Z*3.689,q-Z*1.889+Y*.426],2.96,teinte=CALCAIRE,
            socle=SILEX,nez=PIERRE,bas=HAUT-.036,bord=.129)
    for s in (-1,1):
        a=q+X*2.466*s
        m.bloc(a+Y*.863,(.911,.874,1.581),SILEX)
        m.bloc(a+Y*1.909,(.56,1.853,.668),PIERRE)
        for h,e in ((.681,.967),(1.282,.804),(2.512,.737)):
            o.bloc(a+Y*h,(e,.107,1.197),BRONZE,LAITON)
        for t in (-1,1):
            o.bloc(a+Y*1.9+Z*t*.341,(.152,1.012,.075),CIEL,LAMPE)
        m.feu(a+Y*1.606-Z*.671,-X,1.228,1.883,"8acfee")
    a=q+Y*2.27
    cintre(o,a,X,Z,2.218,2.416,.522,.645,TENDRE,ROC,24,claveaux=True,cle=.087)
    for z in (-.359,.359):
        anneau(o,a+Z*z,X,Y,2.394,.082,OR,LAITON,38,0.,pi,2.605)
    for i in range(13):
        t=i*pi/12
        p=a+X*(2.436*cos(t))+Y*(2.682*sin(t))
        disque(d,p-Z*.394,Z,.119,.078,FER_FONCE,FER,6)
        disque(d,p-Z*.433,Z,.074,.068,"80dcee",LAMPE,6)
    for e,r in enumerate((2.051,1.883)):
        anneau(o,q+Y*2.128+Z*.431*e,X,Y,r,.052,"74e6ec" if e else "2488cd",LAMPE,38)
    # Le seuil reste franchissable. Le point d'intérêt regarde la prairie au revers.
    m.g.eclairer(q+Y*2.73-Z*.891,"79d9ff",6.018,2.013)


def trappe(m,a):
    u=direction(a)
    w=Y.cross(u)
    t=rayon(7.63,a,HAUT)
    p=rayon(11.64,a,HAUT-1.38)
    # Le seuil droit de la première marche couvre la flèche de la corde.
    m.c.face([t+w*.844+u*.002,t-w*.844+u*.002,t-w*.844-u*.041,t+w*.844-u*.041],PIERRE)
    gradins(m.o,m.c,[t,p],1.687,teinte=MARCHE,socle=TENDRE,nez=CALCAIRE,bas=None,bord=.087)
    m.face([t+w*.847-Y*.457,p+w*.847-Y*.457,p-w*.847-Y*.457,t-w*.847-Y*.457],SILEX)
    ruban_sol(m,11.64,14.096,a-6.5,a+6.5,HAUT-1.38,MARCHE,pas=3.25)
    for s in (-1,1):
        gauche=rayon(7.63,a+6.5*s,HAUT)
        droite=rayon(11.64,a+6.5*s,HAUT)
        q=p-w*.841*s
        b=t-w*.841*s
        m.face([b,q,droite,gauche],SILEX)
        glissiere(m,gauche,droite,.762)
        m.o.poutre(gauche,droite,.227,MARCHE,GRÈS)
    # Un seul côté du palier bas donne accès à la volée courbe.
    mur_droit(m,a-6.5,11.633,14.185,HAUT-1.548,HAUT+.214,MARCHE)
    mur_droit(m,a+62.,11.569,14.176,HAUT-.225,HAUT+.179,TENDRE)
    cloison(m,14.049,a-6.5,a+62.,51.,57.256,TENDRE,.271,4.)
    cloison(m,11.551,a+6.5,a+62.,51.,57.231,PIERRE,.253,4.)
    cloison(m,11.551,a-6.5,a+6.5,51.,55.408,PIERRE,.277,3.25)
    for h in (a+16.,a+41.,a+58.):
        q=rayon(13.933,h,55.633-(h-a-6.5)*4.62/55.5+1.958)
        m.feu(q,-Y.cross(direction(h)),.812,1.126)
    for r in (11.57,14.041):
        pts=anneaux(r,a+6.5,a+62.,16,HAUT+.273)
        for p,q in zip(pts,pts[1:]):
            m.o.poutre(p,q,.218,CALCAIRE,GRÈS,.342)
            m.c.face([p,q,q+Y*.678,p+Y*.678],PIERRE)
    # Égouts étroits entre la marche et la joue, fermés au fond du puits.
    mur_droit(m,a+6.5,11.632,14.148,51.,55.496,SILEX)


def terrasse(g):
    m=Lot(g,"sommet","Terrasse")
    o,d=m.o,m.d
    ruban_sol(m,0.,7.63,0.,360.,HAUT,CALCAIRE,.336,3.)
    for a,b in creux(-90.,270.,((t-6.5,t+6.5) for t in (-90.,0.,180.,270.))):
        ruban_sol(m,7.63,11.64,a,b,HAUT,PALE,.336,3.)
    for a,b in creux(-90.,270.,((t-6.5,t+62.) for t in (-90.,0.,180.,270.))):
        ruban_sol(m,11.64,14.096,a,b,HAUT,TENDRE,.336,3.)
    ruban_sol(m,14.096,14.651,0.,360.,HAUT,PIERRE,.336,3.)
    for a in ENTREES:
        trappe(m,a)
    porte(m)
    for i in range(64):
        a,b=i*360./64,(i+1)*360./64
        p,q=rayon(14.554,a,HAUT),rayon(14.554,b,HAUT)
        # Rebord irrégulier en pierre sous le regard vers le pré.
        h=m.r.uniform(.249,.496)
        m.c.face([p,q,q+Y*.989,p+Y*.989],SILEX)
        o.poutre(p+Y*h*.438,q+Y*h*.438,h*1.109,m.r.choice(COEURS),ROC,.486)
        if i%7==3:
            d.fut(p,p+Y*(h+.193),.236,.197,PALE,ROC,7)
    for a,b in ((9.,171.),(189.,261.),(279.,351.)):
        n=ceil((b-a)/4.)
        for k in range(n):
            t=a+(b-a)*k/n
            v=direction(t)
            p=V(0.,HAUT+.014,0.)+v*9.887
            pale(d,p,Y.cross(v),-v,.527,.103,PIERRE,ROC)
    m.ajouter()
