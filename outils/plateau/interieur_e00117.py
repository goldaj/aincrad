"""E00117 - Maison des guides des crêtes, invention non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase,parchemin
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00117";ID=100117;SCENE="E00117";NOM="Maison des guides des crêtes"
W,D=17.250133923,11.537655150;H,H2=4.109356951,3.419882290
ANCHOR=(2383.254402771,1252.021063843);NORMAL=(.584957683,-.811063813)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="88644e";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b79259";FERNOIR="44413f";PIERRE="c7b49e"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("b49b87","baa58e","c5ae98","bd9d85","ac917d")
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/3.737
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+20+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and (cote in (0,1,3) or n>0):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          MAUVE if n==0 else TERRE)
def tremie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton)
    sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("BalustresGuides","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-4.6;B=4.6;ZA=-9.56;ZB=-5.85;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="3e635e";OCRE="c59b4e";OLIVE="809073";LIN="f2d9a8";NOYER="594237";PIN="b8a683";SABLE="e0d9c3";TERRE="bc664f";CUIVRE="b89a56"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.342866747,3.015214547,ferme=True,modele="Guides",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NUIT if n==0 else OLIVE,lambris=.92 if n==0 else .70,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=22,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=19,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveGuides{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseBalisageSentiers","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def relief(d,x,z,y,a):
    m=d.lot("TableReliefSentiers","Mobilier")
    with place(d,m,x,z,y,2.85,1.53,.98,a):
        for u in (-1.17,1.17):
            m.taille_douce((u,.35,0),(.23,.70,1.14),NOYER,BOIS,coupe=.055)
            m.poutre((u,.19,-.50),(u,.61,.50),.073,OCRE,BOIS)
        m.taille_douce((0,.77,0),(2.85,.17,1.53),NOYER,BOIS,coupe=.055)
        m.bloc((0,.865,0),(2.65,.018,1.34),LIN,BOIS)
        for k in range(7):
            u=(k-3)*.35;v=.18*sin(k*1.65);h=.17+.075*cos(k)
            m.face([(u-.19,.877,v-.25),(u+.19,.877,v-.25),(u+.23,.877,v+.18),(u-.18,.877,v+.18)],OLIVE,BOIS)
            m.face([(u-.19,.879,v-.25),(u+.19,.879,v-.25),(u,.89+h,v)],OCRE,BOIS)
            m.face([(u+.19,.879,v-.25),(u+.23,.879,v+.18),(u,.89+h,v)],PIN,BOIS)
            m.face([(u+.23,.879,v+.18),(u-.18,.879,v+.18),(u,.89+h,v)],OLIVE,BOIS)
            m.face([(u-.18,.879,v+.18),(u-.19,.879,v-.25),(u,.89+h,v)],TERRE,BOIS)
        m.courbe([(-1.18,.885,.42),(-.74,.885,.52),(-.34,.885,.43),(.16,.885,.51),(.65,.885,.43),(1.17,.885,.46)],.019,"9c6856",BOIS,8)
        for u in (-1.15,.22,1.10):m.fut((u,.88,-.43),(u,.995,-.43),.036,.025,NUIT,BOIS,8)

def sac(m,v=0):
    m.taille_douce((0,.27,0),(.54,.51,.28),NOYER,BOIS,coupe=.075)
    m.boule((0,.29,.062),(.24,.25,.124),OLIVE if v else TERRE,ÉTOFFE,20,10)
    m.taille_douce((0,.52,.06),(.47,.095,.25),LIN,ÉTOFFE,coupe=.025)
    for u in (-.15,.15):
        m.courbe([(u,.07,.17),(u,.33,.198),(u,.54,.11)],.023,NOYER,BOIS,8)
        m.bloc((u,.26,.192),(.071,.064,.03),CUIVRE,LAITON)
        m.poutre((u,.10,-.18),(u,.54,-.18),.025,PIN,BOIS)
    m.fut((-.31,.60,0),(.31,.60,0),.102,.102,NUIT if v else LIN,ÉTOFFE,16)

def rack(d,x,z,y,a,w=2.65,v=0):
    m=d.lot("PortemanteauSacsGuides","Mobilier")
    with place(d,m,x,z,y,w,.68,1.92,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.94,0),(.12,1.88,.55),NOYER,BOIS,coupe=.018)
        for yy in (.18,.97,1.87):m.taille_douce((0,yy,0),(w,.11,.68),PIN,BOIS,coupe=.025)
        for u in (-w*.28,w*.05,w*.33):
            with m.repere(u,1.04,.02):sac(m,int(u<0))
        for u in (-w*.30,0,w*.31):
            m.taille_douce((u,.28,.05),(.26,.12,.43),NOYER,BOIS,coupe=.047)
            m.taille_douce((u,.48,-.045),(.21,.36,.25),TERRE,ÉTOFFE,coupe=.04)
        for i in range(2):
            with m.repere((i-.5)*.49,.42,.18,0):
                # Cordes statiques lovées et rangées.
                for rr in (.08,.11,.14):m.courbe([(rr*cos(tau*j/24),.03,rr*sin(tau*j/24)) for j in range(25)],.012,LIN,BOIS,6)

def banca(d,x,z,y,a,w=2.30,v=0):
    m=d.lot("BancCramponsBois","Mobilier")
    with place(d,m,x,z,y,w,.68,.86,a):
        for u in (-w*.41,w*.41):m.taille_douce((u,.21,0),(.29,.42,.55),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.48,0),(w,.15,.68),PIN,BOIS,coupe=.048)
        m.taille_douce((0,.59,.03),(w-.11,.095,.52),NUIT if v else LIN,ÉTOFFE,coupe=.034)
        for u in (-w*.31,w*.31):m.poutre((u,.55,-.25),(u,.88,-.31),.066,NOYER,BOIS)
        m.taille_douce((0,.84,-.30),(w-.10,.13,.09),NOYER,BOIS,coupe=.03)

def buffet(d,x,z,y,a,w=2.1,v=0):
    m=d.lot("BahutBalises","Mobilier")
    with place(d,m,x,z,y,w,.66,1.01,a):
        m.taille_douce((0,.45,0),(w-.07,.82,.59),PIN,BOIS,coupe=.048)
        m.taille_douce((0,.90,0),(w,.12,.66),NOYER,BOIS,coupe=.036)
        for u in (-w*.26,w*.26):
            m.taille_douce((u,.46,.306),(w*.43,.69,.045),NUIT,BOIS,coupe=.03)
            m.face([(u-.065,.46,.334),(u,.56,.334),(u+.065,.46,.334),(u,.36,.334)],CUIVRE,BOIS)
        if v==0:
            with m.repere(-w*.27,1.0,0):sac(m,1)
            m.bloc((w*.20,1.05,0),(.33,.10,.26),TERRE,BOIS)
            m.bloc((w*.20,1.13,0),(.30,.055,.23),LIN,BOIS)
        elif v==1:
            for i in range(3):
                u=(i-1)*.38
                m.fut((u,.968,0),(u,1.13,0),.115,.09,LIN,ÉTOFFE,16)
                m.boule((u,1.17,0),(.08,.063,.08),OCRE,BOIS,12,6)
        else:
            m.taille_douce((-.37,1.06,0),(.44,.16,.28),TERRE,BOIS,coupe=.02)
            m.bloc((.33,1.0,.04),(.35,.08,.28),LIN,BOIS)
            m.bloc((.32,1.08,.03),(.31,.05,.22),NUIT,BOIS)

def repas(d,x,z,y):
    m=d.lot("TableRepasGuides","Mobilier")
    with place(d,m,x,z,y,2.72,1.25,.84,0):
        for u in (-1.08,1.08):
            m.taille_douce((u,.34,0),(.20,.68,1.03),NOYER,BOIS,coupe=.045)
        m.taille_douce((0,.77,0),(2.72,.14,1.25),PIN,BOIS,coupe=.04)
        m.bloc((0,.85,0),(.43,.025,1.11),NUIT,ÉTOFFE)
        for u in (-.76,.76):
            for v in (-.36,.36):
                m.fut((u,.85,v),(u,.88,v),.15,.158,LIN,ÉMAIL,16)
                m.fut((u+.24,.85,v),(u+.24,1.0,v),.059,.064,TERRE,ÉMAIL,14)
        m.boule((.02,.92,0),(.19,.07,.13),OCRE,BOIS,16,8)

def lit(d,x,z,y,a,double=False,v=0):
    w,l=(1.68,2.12) if double else (1.13,1.94)
    m=d.lot("CouchesGuides","Mobilier")
    with place(d,m,x,z,y,w,l,.89,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.25,t),(.14,.46,.15),NOYER,BOIS,coupe=.025)
        m.taille_douce((0,.47,0),(w,.18,l),PIN,BOIS,coupe=.047)
        m.taille_douce((0,.64,0),(w-.08,.155,l-.09),LIN,ÉTOFFE,coupe=.05)
        m.taille_douce((0,.728,l*.18),(w-.16,.072,l*.68),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.027)
        for u in ((-w*.23,w*.23) if double else (0,)):
            m.boule((u,.79,-l*.28),(w*(.18 if double else .36),.08,.22),LIN,ÉTOFFE,18,8)
        if double:
            m.taille_douce((0,.91,-l*.44),(w-.07,.36,.087),NOYER,BOIS,coupe=.055)
            for u in (-w*.28,0,w*.28):m.face([(u-.055,.91,-l*.44+.046),(u,.99,-l*.44+.046),(u+.055,.91,-l*.44+.046),(u,.83,-l*.44+.046)],LIN,BOIS)
        else:
            for i in range(4):m.taille_douce(((i-1.5)*w*.22,.90,-l*.44),(.16,.31+(.09 if i in (1,2) else 0),.08),NOYER,BOIS,coupe=.028)

def cadre_sentier(d,x,y,z,a,w,h,v=0):
    m=d.lot("CadresSentiersFictifs","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.025)
        m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for k in range(3):
            u=(k-1)*w*.225
            m.face([(u-w*.10,-h*.23,.025),(u,h*(.12+.05*(k==v)),.025),(u+w*.10,-h*.23,.025)],NUIT if k%2 else OLIVE,ÉTOFFE)
        for i in range(2):m.bloc(((i-.5)*w*.38,-h*.33,.026),(w*.20,.025,.014),TERRE,BOIS)

def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisBalisage","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else TERRE if v==1 else OLIVE,ÉTOFFE)
        for u in (-w*.46,w*.46):m.bloc((u,.031,0),(.055,.014,l-.07),LIN,ÉTOFFE)
        for k in range(4):
            zz=((k+.5)/4-.5)*l*.79
            m.face([(-.18,.039,zz+.05),(0,.039,zz-.095),(.18,.039,zz+.05)],LIN,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des guides des crêtes, E00117",ANCHOR,NORMAL,ambiance="ferme",recul=2.12)
    d.plan.update(court="Guides des crêtes",superpose=True,largeur_entree=1.12,largeur_sortie=1.06,portee=2.90,accueil=2.08,orientation_accueil=-1.42,
        axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"ddd8c9","ambiant":"e3e7d9","energie":.42,"brume":"d5d9c6","densite":.0024,"lueur":.32})
    architecture(d)
    rack(d,7.40,-2.15,0,pi/2,2.50);banca(d,5.08,-1.03,0,pi,2.12,0)
    relief(d,6.12,-4.45,0,0);banca(d,6.12,-5.88,0,0,2.13,1)
    buffet(d,7.40,-7.75,0,pi/2,2.0,1)
    repas(d,-6.12,-2.68,0);banca(d,-6.12,-1.12,0,pi,2.28,1);banca(d,-6.12,-4.13,0,0,2.27,0)
    buffet(d,-7.36,-6.01,0,-pi/2,2.10,2);rack(d,-7.35,-9.45,0,-pi/2,2.17,1)
    buffet(d,-2.29,-.92,0,pi,1.34,2)
    cadre_sentier(d,-2.16,2.06,-.30,pi,.60,.71);cadre_sentier(d,2.16,2.06,-.30,pi,.60,.71,2)
    cadre_sentier(d,-8.25,2.04,-D/2,-pi/2,.80,.85,1);cadre_sentier(d,8.25,2.04,-D/2,pi/2,.80,.85,2)
    cadre_sentier(d,0,1.95,-D+.30,0,1.25,.84,0);cadre_sentier(d,-W/4,1.96,-D+.30,0,.92,.78,1);cadre_sentier(d,W/4,1.96,-D+.30,0,.92,.78,2)
    tapis(d,0,-2.55,0,2.55,3.00,0);tapis(d,-6.12,-2.68,0,3.34,2.80,1)
    lit(d,-6.42,-1.73,H,pi,True,0);buffet(d,-4.58,-.94,H,pi,1.39,2)
    lit(d,6.38,-1.74,H,pi,False,1);buffet(d,4.52,-.94,H,pi,1.46,0)
    banca(d,0,-.96,H,pi,2.12,0)
    buffet(d,-7.35,-5.0,H,-pi/2,2.06,1);banca(d,7.36,-5.01,H,pi/2,2.03,1)
    cadre_sentier(d,-2.16,H+1.91,-.30,pi,.60,.71,1);cadre_sentier(d,2.16,H+1.91,-.30,pi,.60,.71,0)
    cadre_sentier(d,-8.25,H+1.93,-D/2,-pi/2,.80,.85,1);cadre_sentier(d,8.25,H+1.93,-D/2,pi/2,.80,.85,2)
    for i in (-1,0,1):cadre_sentier(d,i*W/4,H+1.92,-D+.30,0,.95,.79,i+1)
    tapis(d,0,-2.10,H,2.55,2.75,2)
    # Chambre saisonnière et salle privée de préparation : stockage de sacs, souvenirs et table de lecture.
    lit(d,-6.42,-1.73,U,pi,False,2);buffet(d,-4.58,-.94,U,pi,1.43,2)
    rack(d,6.30,-.91,U,pi,2.75,0);banca(d,6.30,-3.18,U,0,2.50,0)
    banca(d,0,-.96,U,pi,2.14,1)
    buffet(d,-6.30,-10.65,U,0,2.70,1);buffet(d,0,-10.65,U,0,2.54,2);rack(d,6.30,-10.55,U,0,2.66,1)
    banca(d,-7.34,-8.35,U,-pi/2,2.22,0);banca(d,7.34,-8.35,U,pi/2,2.22,1)
    cadre_sentier(d,-2.16,U+1.91,-.30,pi,.60,.71,2);cadre_sentier(d,2.16,U+1.91,-.30,pi,.60,.71,1)
    cadre_sentier(d,-8.25,U+1.93,-D/2,-pi/2,.80,.85,2);cadre_sentier(d,8.25,U+1.93,-D/2,pi/2,.80,.85,0)
    for i in (-1,0,1):cadre_sentier(d,i*W/4,U+1.93,-D+.30,0,.95,.80,i+1)
    tapis(d,0,-2.10,U,2.52,2.56,0);tapis(d,0,-8.35,U,3.75,2.42,2)
    for x,z,p,t,r,e in [(0,-2.6,H,"f5e1b5",5.2,1.60),(-6.1,-2.61,H,"f6ddaa",4.9,1.67),(6.1,-2.55,H,"e3ebd7",5.1,1.65),(6.1,-6.8,H,"f7dfb3",4.9,1.60),(-6.0,-6.8,H,"f6ddaa",4.9,1.56),
        (-6.2,-2.05,U,"f4e0bb",5.1,1.65),(0,-2.12,U,"e4ead9",4.8,1.52),(6.2,-2.05,U,"f2e3bf",4.85,1.62),(-6.0,-7.1,U,"f6dcad",4.5,1.55),(6.0,-7.1,U,"e9ead3",4.5,1.48),
        (-6.15,-2.02,U+H2,"f4e1bc",4.9,1.66),(0,-2.05,U+H2,"e7e9d8",4.8,1.55),(6.1,-2.10,U+H2,"f5e3b6",4.9,1.60),(-6.25,-8.7,U+H2,"ece9d2",4.7,1.54),(0,-8.65,U+H2,"f4dfb6",4.9,1.60),(6.15,-8.7,U+H2,"f4dfbb",4.7,1.50)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.28)
    stations=[("Entrée",0,-2.08,0),("Sacs",6.14,-2.15,0),("Relief",4.10,-4.45,0),("Repas",-4.25,-2.68,0),("Réserve",-6.02,-6.01,0),("Pied de volée",-5.67,ZA,0),("Palier",5.67,ZA,H),("Galerie",5.67,ZB,H),("Parents",-4.88,-1.83,H),("Enfant",4.88,-1.83,H),("Palier deux",-5.67,ZB,U),("Chambre",-4.88,-1.83,U),("Préparation",6.30,-2.03,U),("Réserve haute",-6.3,-9.55,U),("Sacs hauts",6.3,-9.45,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,7.4,1.21,-2.15,74),("sacs",6.14,-2.15,0,7.4,1.25,-2.15,73),("relief",4.10,-4.45,0,6.12,.94,-4.45,74),("repas",-4.25,-2.68,0,-6.12,.98,-2.68,73),("reserve",-6.02,-6.01,0,-7.36,1.12,-6.01,74),("montee",-5.67,ZA,0,0,2.05,ZA,73),
        ("palier",5.67,ZA,H,5.67,H+1.40,-3.5,73),("parents",-4.88,-1.83,H,-6.42,H+1.06,-1.73,74),("enfant",4.88,-1.83,H,6.38,H+1.06,-1.74,74),("montee2",5.67,ZB,H,0,H+1.88,ZB,75),
        ("chambre",-4.88,-1.83,U,-6.42,U+1.06,-1.73,73),("preparation",6.30,-2.03,U,6.30,U+1.27,-.91,73),("reserve-haute",-6.3,-9.55,U,-6.3,U+1.12,-10.65,73),("sacs-hauts",6.3,-9.45,U,6.3,U+1.17,-10.55,73),("sortie",0,-4.5,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[6.14,-2.15],[4.12,-2.15],[4.1,-4.45],[3.75,-4.45],[3.75,-7.55],[0,-7.55],[-4.25,-5.54],[-4.25,-2.68],[-4.25,-5.54],[-6.02,-6.01],[-5.67,-7.55],[-5.67,ZA],[A,ZA,0],[B,ZA,H],[5.67,ZA,H],[5.67,ZB,H],[5.67,-3.88,H],[4.88,-1.83,H],[0,-1.83,H],[-4.88,-1.83,H],[0,-1.83,H],[4.88,-1.83,H],[5.67,-3.88,H],[5.67,ZB,H],[B,ZB,H],[A,ZB,U],[-5.67,ZB,U],[-5.67,-3.84,U],[-4.88,-1.83,U],[0,-1.83,U],[6.3,-2.03,U],[0,-1.83,U],[-4.88,-1.83,U],[-5.67,-3.84,U],[-5.67,ZB,U],[-5.67,-9.55,U],[-6.3,-9.55,U],[-5.67,-9.55,U],[6.3,-9.45,U],[-5.67,-9.55,U],[-5.67,ZB,U],[A,ZB,U],[B,ZB,H],[5.67,ZB,H],[5.67,ZA,H],[B,ZA,H],[A,ZA,0],[-5.67,ZA],[-5.67,-7.55],[0,-7.55],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00117");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
