"""Formes taillées du mail, lis d'eau et saules des étangs. Modèles par cellule de 76 m."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *
from fabrique_blender import BLOC,MOUSSE,corolle
from stachion_sylve import toupet
from karluin_verger import racines

VIF,LAQUE,LIN,HELIOS="3372a1","195741","f1d8a2","ecbd69"
BLEU,CIEL,PRUNE="253e71","7ec3bd","853c5b"
FEUILLES=("356043","537943","6c933d","92a644","a7bf61")
JONCS=("4f7547","678351","a0ac4e","416f51")
BOISSON="604734"
MAI="mail_boutures"
FIN="mail_bourgeons"
CHARMES=("CharmePaille","CharmeFramboise","CharmeLierre")
ARBRES=("PeuplierDuMail","MagnoliaPrincier","SauleLevant")
RIVES=("HerbiersDesRois","LotusPerle","GlaieulsDuMail")
FLEURS=("ecb4ba","fff5dd","ea768c","bb8dda")
CORBEILLES=tuple("CorbeilleDuMail"+str(i) for i in range(4))
PAIRE=("ParaventDuMail","BancDesAnneaux","JarreDuMail","BorneDesDeuxRives")


class Greffe(Lot):
    def __init__(self,g,nom):
        # Base avec son appui, rehauts proches et ramure animée facultative.
        self.g,self.nom=g,nom
        self.r=Random(8239+sum(ord(x)*(i+1) for i,x in enumerate(nom)))
        self.modele=True
        self.o=g.lot(MAI,nom,modele=True)
        self.c=g.contact(MAI,nom)
        self.d=g.lot(FIN,"Proche"+nom,modele=True)
        self.f=g.lot(MAI,"Canop"+nom,modele=True)

    def ajouter(self):
        self.g.ajouter(MAI,self.o,self.c,self.f)
        self.g.ajouter(FIN,self.d)


def greffer(g,nom,p,angle,e=1.,limite=0):
    g.pose(MAI,nom,p,angle,e,limite)
    g.pose(FIN,"Proche"+nom,p,angle,e,77 if not limite else min(74,limite))
    if nom in ARBRES+CHARMES:
        g.pose(MAI,"Canop"+nom,p,angle,e,limite)


def charme(g,i):
    l=Greffe(g,CHARMES[i])
    o,d,f,r=l.o,l.d,l.f,l.r
    l.c.bloc(Y*.671,(3.785,2.104,4.997),LAQUE)
    o.bloc(Y*.076,(3.926,.685,5.001),TUF,BLOC)
    # Taille en pan coupé. Les lits du soubassement épousent la pente par ressauts.
    profils=[(-1.92,.351),(-1.79,1.653),(-1.427,1.982),(1.427,1.982),(1.79,1.653),(1.92,.351)]
    for j in range(5):
        a,b=[P(*p,0.) for p in profils[j:j+2]]
        c=FEUILLES[(1,2,3,2,1)[j]]
        for k in range(4):
            q=Z*(k-2)*1.25
            o.face([q+a,q+b,q+b+Z*1.25,q+a+Z*1.25],melange(c,r.uniform(.849,1.113)),MOUSSE)
    for s in (-1,1):
        a=Z*s*2.489
        for j in range(5):
            u,v=[a+P(*p,0.) for p in profils[j:j+2]]
            o.face([u,v,a+Y*.172],FEUILLES[1+j%2],MOUSSE)
        for k in range(5):
            q=X*s*1.887+Z*(k-2)
            o.bloc(q+Y*.346,(.286,.219,.988),melange(CREME,r.uniform(.82,1.1)),GRÈS)
            for h in (.816,1.492):
                brassee(f,q+Y*h,.369,FEUILLES,r,h=.786,nb=3)
                for j in range(3):
                    a=q+Y*(h+r.uniform(-.347,.21))+Z*r.uniform(-.52,.52)
                    feuille(d,a-X*s*.171,X*s*.272+Y*.192,Z*.123,r.choice(FEUILLES))
                if (k+i)%3==1:
                    corolle(d,q+X*s*.088+Y*h,Z*s,Y,.138,FLEURS[i],nb=5)
    for j in range(10):
        brassee(f,P(r.uniform(-1.42,1.42),1.893,r.uniform(-2.44,2.44)),.324,FEUILLES,r,h=.247,nb=4)
    l.ajouter()


def arbre(g,i):
    l=Greffe(g,ARBRES[i])
    o,d,f,r=l.o,l.d,l.f,l.r
    tons=(FEUILLES,("456641","638343","869d60","d9a7a5"),("33745b","6d9959","8baf5b","aed565"))[i]
    e=(1.34,.83,1.039)[i]
    base=[P(0,-1.412,0),Y*.231,P(.173,1.881,0),P(-.102,3.588,.184),P(.297,5.299,.392)]
    o.courbe(base,[.536*e,.382*e,.311*e,.244*e,.126*e],BOISSON,TRONC,9,lisser=True)
    l.c.courbe(base[:-1],[.557*e,.369*e,.302*e,.235*e],BOISSON,PLEIN,7)
    racines(d,d,ORIGINE,e,i,r)
    for j in range(15):
        u=radial(j*2.399+r.uniform(-.231,.231))
        v=u.cross(Y)
        a=base[2+j//5]
        h=(4.61+j*.592,3.615+j*.236,4.44+j*.236)[i]
        b=u*(1.434,3.042,4.137)[i]*(1.-max(0.,j-8)*.104)+Y*h
        q=a.lerp(b,.476)+Y*(.774 if i==2 else -.192)+v*.119
        o.courbe([a,q,b],[.108,.073,.023],BOISSON,TRONC,6)
        o.boule(b,(1.089,1.792 if not i else .959,1.089),r.choice(tons[:3]),MOUSSE,6,3)
        brassee(f,b,1.229 if not i else 1.344,tons,r,h=.62,nb=12)
        for s in (-1,1):
            t=b+v*.621*s+u*.247-Y*.158
            toupet(d,t,u,r,tons,False)
            d.fut(b,t,.027,.014,BOISSON,TRONC,5)
            if i==1:
                brassee(f,t,.823,FLEURS,r,h=.49,nb=6)
                corolle(d,t+u*.142,v,(Y-u*.692).normalized(),.221,r.choice(FLEURS),nb=7,relief=True)
            if i==2 and j<12:
                h=r.uniform(1.688,3.532)
                t1=t+u*.642-Y*h*.287
                t2=t1-Y*h*.752+v*.211
                o.courbe([t,t1,t2],[.044,.027,.008],BOISSON,TRONC,4)
                for k in range(8):
                    p=t1.lerp(t2,k*.132)
                    feuille(d,p,-Y*.465+u*.137+v*.426*(-1)**k,u*.131,r.choice(tons))
                    if k%2==0:brassee(f,p,.457,tons,r,h=.881,nb=3)
    if i==0:o.fut(base[-1],Y*12.628,.179,.039,BOISSON,TRONC,7)
    l.ajouter()


def floraison(g,i):
    l=Greffe(g,RIVES[i])
    o,d,r=l.o,l.d,l.r
    for j in range((23,13,16)[i]):
        u=radial(j*2.399)
        v=u.cross(Y)
        p=u*(.066+j*(.041,.149,.046)[i])
        if i==1:
            # La fente reste ouverte sur l'eau. La coupe au centre reçoit les pétales.
            t=p+Y*r.uniform(.007,.048)
            a=r.uniform(.176,.451)
            c=r.choice(JONCS)
            o.fut(t-Y*.663,t,.016,.009,c,TRONC,4)
            for k in range(10):
                q,b=[t+radial(j+y*.586)*a+Y*(.039+.017*sin(y+j)) for y in (k,k+1)]
                o.face([t,q,b],melange(c,.816+.266*r.random()),LIMBE)
                if k%2==0:d.poutre(t+Y*.006,q,.006,"b7c87b",LIMBE)
            if j%4:continue
            t+=Y*r.uniform(.137,.243)
            o.fut(p,t,.028,.021,c,TRONC,5)
            for a,h,ton in ((.224,.1,FLEURS[0]),(.167,.217,FLEURS[1]),(.093,.242,"f1c268")):
                for k in range(7):
                    q=radial(k*tau/7+j+h*5)
                    feuille(o if a>.2 else d,t,q*a+Y*h,q.cross(Y)*a*.54,ton,0.,PETALE)
            continue
        a=p-Y*.374
        c=r.choice(JONCS)
        t=p+u*.092+Y*r.uniform(.39,1.362)
        feuille(o,a,t-a,v*.044,c)
        feuille(d,a,t-a+v*r.uniform(-.444,.487),u*.069,r.choice(JONCS))
        if j%4:continue
        o.fut(a,t,.021,.014,c,TRONC,4)
        if i==0:
            o.fut(t,t+Y*.223,.051,.041,CHÂTAIGNE,FRUIT,6)
            d.fut(t,t+Y*.317,.016,.008,LIN,BOIS,4)
        else:
            corolle(o,t,v,(Y-u*.5).normalized(),.172,FLEURS[j%3],nb=5,relief=True)
    l.ajouter()


def mobilier(g,i):
    l=Greffe(g,PAIRE[i])
    o,d,c=l.o,l.d,l.c
    q=ORIGINE
    if i==0:
        # Deux hampes brisées se nouent sous un fleuron. Le revers porte aussi son émail.
        l.fut(q-Y*.389,4.271,.322)
        disque(o,Y*4.044,Y,.231,.542,BLEU,FER,10)
        disque(d,Y*4.126,Y,.291,.133,OR,LAITON,10)
        for k in (-1,1):
            t=q+Y*4.293
            u=X*k
            o.courbe([t,t+u*.932+Y*.53,t+u*.819+Y*1.351,t+Y*2.174],
                      [.182,.122,.061,.041],BLEU,FER,8)
            disque(o,t+u*.873+Y*.883,Y,.131,.196,OR,LAITON,8)
            d.poutre(t+u*.961+Y*.897,t+u*1.374+Y*2.365,.044,OR,LAITON)
            rosace(o,t+Y*.932+Z*k*.097,u,Y,.566,VIF,n=8)
        o.fut(t,t+Y*2.827,.102,.017,OR,LAITON,7)
        disque(d,t+Y*2.371,Y,.137,.172,OR,LAITON,9)
        for s in (-1,1):
            p=t-Y*.524
            a=p+X*(s*1.562)
            o.poutre(p,a,.088,BLEU,FER)
            o.poutre(p-Y*.741,a-X*s*.346,.073,BLEU,FER)
            l.lampe(a-Y*.244,Z,1.077)
    elif i==1:
        for j in (-1,1):
            t=q+X*.997*j
            l.bloc(t+Y*.063,(.247,.716,.703),TUF,GRÈS)
            o.poutre(t-Z*.291+Y*.233,t-Z*.429+Y*1.031,.066,BLEU,FER)
            anneau(d,t+Y*.585,Z,Y,.275,.023,OR,LAITON,13)
        c.bloc(q+Y*.341,(2.583,.724,.709),TUF)
        for k in range(5):o.bloc(q+Z*(k-2)*.126+Y*.443,(2.644,.081,.113),MIEL,BOIS)
        for j in range(3):
            o.bloc(q-Z*(.313+.022*j)+Y*(.661+.128*j),(2.581,.119,.078),CHÂTAIGNE,BOIS)
            for k in (-1,1):
                disque(d,q-Z*(.274+.022*j)+Y*(.661+.128*j)+X*k*.989,Z,.027,.029,OR,LAITON,6)
    elif i==2:
        l.bloc(q,(.976,.552,.976),CREME,BLOC)
        poterie(l,q+Y*.271,1.362,VIF)
        for j in range(9):
            u=radial(j*tau/9)
            chevron(d,q+u*.574+Y*1.152,u.cross(Y),Y,.118,.218,HELIOS)
    else:
        o.fut(-Y*.284,Y*.676,.383,.248,TUF,GRÈS,8)
        c.fut(-Y*.284,Y*.887,.349,.256,LIN,PLEIN,7)
        disque(o,Y*.634,Y,.318,.142,LAQUE,ÉMAIL,9)
        disque(d,Y*.548,Y,.285,.056,OR,LAITON,9)
        o.boule(Y*.887,(.219,.281,.219),SEL,GRÈS,7,5)
    l.ajouter()


def fabriquer(g):
    for i in range(3):
        charme(g,i)
        arbre(g,i)
        floraison(g,i)
    for i in range(len(PAIRE)):mobilier(g,i)
    for i,nom in enumerate(CORBEILLES):
        l=Greffe(g,nom)
        l.o.boule(ORIGINE,(.822,.681,.63),FEUILLES[1+i%3],MOUSSE,6,3)
        for w in (-1,1):
            touffe(l.d,X*.477*w+Y*.321,l.r,.874,FLEURS[i],7)
        l.ajouter()
