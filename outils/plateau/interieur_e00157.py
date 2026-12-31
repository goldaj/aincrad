"""E00157 - Maison des petits apprentissages, invention non canonique."""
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
KEY="e00157";ID=100157;SCENE="E00157";NOM="Maison des petits apprentissages"
W,D=22.685866292,12.067310178;H,H2=3.795412748,3.287032483
ANCHOR=(3550.860923767,1268.257019653);NORMAL=(.152640878,-.988281722)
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
    sx,sz,sy=W/16.64,D/10.24,H/3.591
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+44+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresApprentissages","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-5.15;B=5.20;ZA=-10.15;ZB=-6.1;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="6081a2";OCRE="d0b269";OLIVE="86a16d";LIN="e9ddc0";NOYER="614d42";PIN="c5af85";SABLE="e3e3d4";TERRE="b76b55";CUIVRE="c3a07a"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,3.081133282,2.898084588,ferme=True,modele="Apprentissages",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NUIT if n==0 else OLIVE,lambris=.74 if n==0 else .60,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=20,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=18,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveApprentissages{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseFormesEnfants","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def boulier(m,v=0):
    m.taille_douce((0,.06,0),(.62,.10,.35),NOYER,BOIS,coupe=.025)
    for u in (-.26,.26):m.taille_douce((u,.38,0),(.065,.65,.085),PIN,BOIS,coupe=.017)
    m.taille_douce((0,.69,0),(.62,.075,.09),NOYER,BOIS,coupe=.018)
    for k in range(5):
        y=.18+k*.105;m.poutre((-.26,y,0),(.26,y,0),.014,CUIVRE,BOIS)
        for i in range(5):
            u=-.20+i*.073+.017*((i+k+v)%2)
            m.boule((u,y,0),(.035,.045,.045),(NUIT,TERRE,OCRE,OLIVE,LIN)[(k+v)%5],BOIS,14,7)

def ardoise(m,v=0):
    m.taille_douce((0,0,-.045),(.91,.70,.09),NOYER,BOIS,coupe=.032)
    m.bloc((0,0,.005),(.81,.60,.02),"4e6460",BOIS)
    for i in range(3):
        u=(i-1)*.22
        if (v+i)%3==0:m.courbe([(u+.077*cos(tau*j/24),.03+.077*sin(tau*j/24),.022) for j in range(25)],.009,LIN,BOIS,6)
        elif (v+i)%3==1:
            a=[(u-.07,-.04,.022),(u,.10,.022),(u+.07,-.04,.022)]
            for k in range(3):m.poutre(a[k],a[(k+1)%3],.012,LIN,BOIS)
        else:
            for y in (-.04,.09):m.poutre((u-.065,y,.022),(u+.065,y,.022),.012,LIN,BOIS)
            for x in (-.065,.065):m.poutre((u+x,-.04,.022),(u+x,.09,.022),.012,LIN,BOIS)
        m.bloc((u,-.15,.023),(.10,.018,.009),LIN,BOIS)

def pupitre(d,x,z,y,a,v):
    m=d.lot('PupitresMaisonEnfants','Mobilier')
    with place(d,m,x,z,y,1.43,.95,1.48,a):
        for u in (-.59,.59):m.taille_douce((u,.32,0),(.16,.64,.84),NOYER,BOIS,coupe=.035)
        # Un plateau légèrement incliné, coins en bois doux et tablette de rangement.
        for u in (-.55,.55):m.poutre((u,.40,-.37),(u,.72,.37),.055,PIN,BOIS)
        m.taille_douce((0,.69,0),(1.43,.15,.95),PIN,BOIS,coupe=.042)
        m.bloc((0,.771,.10),(.50,.042,.32),LIN,ÉTOFFE)
        for i in range(4):m.bloc((0,.797,.0+i*.055),(.32,.006,.014),NOYER,BOIS)
        if v==0:
            with m.repere(.43,.77,-.32):boulier(m,0)
        else:
            for i in range(3):
                u=.23+i*.15;m.taille_douce((u,.84,-.19),(.12,.12,.12),(NUIT,TERRE,OCRE)[i],BOIS,coupe=.018)
                m.face([(u-.04,.914,-.23),(u+.04,.914,-.23),(u,.914,-.15)],LIN,BOIS)
        m.poutre((-.48,.78,.08),(-.60,.79,.30),.012,NOYER,BOIS)

def tableau(d,x,y,z,a,v):
    m=d.lot('ArdoisesFormesFictives','Ornement')
    with m.repere(x,y,z,a):ardoise(m,v)

def armoire(d,x,z,y,a,w=2.62,v=0):
    m=d.lot('ArmoireCubesEtLivres','Mobilier')
    with place(d,m,x,z,y,w,.67,1.98,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.97,0),(.12,1.94,.62),NOYER,BOIS,coupe=.024)
        for yy in (.16,.73,1.29,1.94):m.taille_douce((0,yy,0),(w,.11,.67),PIN,BOIS,coupe=.025)
        for yy in (.218,.786):
            for i in range(7):
                u=(i-3)*w*.11;m.taille_douce((u,yy+.15,.01),(.12,.30,.40),(NUIT,OCRE,OLIVE,TERRE,LIN)[(i+v)%5],BOIS,coupe=.018)
                m.bloc((u,yy+.23,.216),(.07,.025,.013),LIN,BOIS)
        for i in range(5):
            u=(i-2)*w*.16;m.taille_douce((u,1.43,.07),(.16,.16,.17),(NUIT,OCRE,OLIVE,TERRE,LIN)[(i+v)%5],BOIS,coupe=.022)
            m.face([(u-.05,1.515,.02),(u+.05,1.515,.02),(u,1.515,.12)],NOYER,BOIS)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancCoussinsFormes','Mobilier')
    with place(d,m,x,z,y,w,.69,.89,a):
        for u in (-w*.42,w*.42):m.taille_douce((u,.22,0),(.20,.42,.55),NOYER,BOIS,coupe=.032)
        m.taille_douce((0,.47,0),(w,.16,.69),PIN,BOIS,coupe=.043)
        for i in range(3):
            u=(i-1)*w*.30;m.taille_douce((u,.58,.03),(w*.29,.09,.53),(NUIT,OLIVE,TERRE,LIN)[(i+v)%4],ÉTOFFE,coupe=.033)
            m.boule((u,.632,.03),(.065,.01,.065),LIN,ÉTOFFE,12,6)
        for u in (-w*.40,w*.40):m.poutre((u,.54,-.23),(u,.91,-.28),.061,NOYER,BOIS)
        m.taille_douce((0,.86,-.27),(w-.11,.14,.085),NOYER,BOIS,coupe=.025)

def coffre(d,x,z,y,a,w,v=0):
    m=d.lot('CoffresApprentissages','Mobilier')
    with place(d,m,x,z,y,w,.69,.85,a):
        m.taille_douce((0,.36,0),(w,.61,.66),NOYER,BOIS,coupe=.047)
        m.taille_douce((0,.72,0),(w+.03,.17,.69),NUIT if v==0 else OLIVE if v==1 else TERRE,BOIS,coupe=.045)
        for u in (-w*.30,w*.30):m.bloc((u,.72,0),(.106,.175,.70),CUIVRE,BOIS);m.bloc((u,.39,.348),(.105,.45,.025),CUIVRE,BOIS)
        m.boule((0,.57,.36),(.055,.058,.032),CUIVRE,LAITON,14,7)
        m.taille_douce((-.30,.85,0),(.41,.069,.29),LIN,BOIS,coupe=.017)
        for i in range(2):m.taille_douce((.19+i*.17,.89,0),(.13,.13,.13),NUIT if i else OCRE,BOIS,coupe=.02)

def repas(d,x,z,y):
    m=d.lot('TableRepasFamilleEnfants','Mobilier')
    with place(d,m,x,z,y,2.88,1.25,.84,0):
        for u in (-1.18,1.18):m.taille_douce((u,.34,0),(.22,.68,1.07),NOYER,BOIS,coupe=.04)
        m.taille_douce((0,.77,0),(2.88,.14,1.25),PIN,BOIS,coupe=.04)
        for u in (-.79,.79):
            for t in (-.35,.35):m.fut((u,.847,t),(u,.88,t),.14,.15,LIN,ÉMAIL,16);m.fut((u+.22,.847,t),(u+.22,.99,t),.057,.06,TERRE,ÉMAIL,14)
        m.boule((0,.94,0),(.18,.09,.13),OCRE,BOIS,18,8)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.15) if v==0 else (1.24,2.02)
    m=d.lot('LitsFamilleApprentissages','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04);m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.04)
        m.taille_douce((0,.72,l*.18),(w-.14,.07,l*.65),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.028)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.22),LIN,ÉTOFFE,18,8)
        if v==0:
            m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
            for u in (-w*.28,0,w*.28):m.face([(u-.045,.92,-l*.44+.046),(u,1.03,-l*.44+.046),(u+.045,.92,-l*.44+.046),(u,.82,-l*.44+.046)],LIN,BOIS)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisFormesEnfants','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.10,.039,t-.09),(u+.10,.039,t-.09),(u,.039,t+.11)],OCRE,ÉTOFFE)
def plateau_formes(d,x,z,y,v):
    m=d.lot('PlateauxFormesJeuxMaison','Mobilier')
    with place(d,m,x,z,y,1.05,.74,.62,0):
        for u in (-.39,.39):m.taille_douce((u,.18,0),(.14,.36,.62),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.41,0),(1.05,.14,.74),PIN,BOIS,coupe=.04)
        m.bloc((0,.488,0),(.87,.014,.58),LIN,ÉTOFFE)
        if v==0:
            for i in range(3):
                x1=(i-1)*.27;m.taille_douce((x1,.57,.07),(.17,.14,.19),(NUIT,TERRE,OCRE)[i],BOIS,coupe=.022)
                m.boule((x1,.67,.07),(.045,.035,.045),LIN,BOIS,12,6)
        else:
            for i in range(3):
                x1=(i-1)*.27;m.fut((x1,.49,-.07),(x1,.61,-.07),.085,.06,(OLIVE,OCRE,TERRE)[i],BOIS,12)
                m.face([(x1-.06,.613,-.1),(x1+.06,.613,-.1),(x1,.613,-.02)],LIN,BOIS)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des petits apprentissages, E00157",ANCHOR,NORMAL,ambiance="ferme",recul=2.16)
    d.plan.update(court="Petits apprentissages",superpose=True,largeur_entree=1.38,largeur_sortie=1.32,portee=3.12,accueil=2.12,orientation_accueil=1.47,
        axe=[[0,0],[0,-2.12],[0,-4.75]],eclairage={"fond":"e0e3d5","ambiant":"e6e9dc","energie":.46,"brume":"d6dccd","densite":.0024,"lueur":.34})
    architecture(d)
    pupitre(d,-7.55,-2.72,0,0,0);pupitre(d,-9.43,-2.72,0,0,1);banc(d,-8.49,-1.0,0,pi,3.0,1)
    armoire(d,-10.20,-5.12,0,-pi/2,2.77,0);coffre(d,-7.85,-7.2,0,0,2.15,1);banc(d,-7.6,-11.2,0,0,2.58,2)
    repas(d,7.8,-2.75,0);banc(d,7.8,-1.06,0,pi,2.63,0);banc(d,7.8,-4.25,0,0,2.58,1)
    coffre(d,10.15,-6.10,0,pi/2,2.2,2);armoire(d,10.15,-9.20,0,pi/2,2.53,1);banc(d,7.6,-11.2,0,0,2.58,0)
    tableau(d,-2.55,2.10,-.30,pi,0);tableau(d,2.55,2.10,-.30,pi,1);tableau(d,-10.93,2.08,-D/2,-pi/2,2);tableau(d,10.93,2.08,-D/2,pi/2,1)
    for i in (-1,0,1):tableau(d,i*W*.25,1.98,-D+.33,0,i+1)
    tapis(d,0,-2.44,0,2.67,3.15,0);tapis(d,-8.45,-2.72,0,4.1,2.50,1);tapis(d,7.8,-2.75,0,3.58,2.65,2)
    lit(d,-7.65,-1.80,H,pi,0);coffre(d,-5.73,-.95,H,pi,1.52,2);lit(d,7.65,-1.80,H,pi,1);coffre(d,5.73,-.95,H,pi,1.52,0);banc(d,0,-.96,H,pi,2.40,2)
    armoire(d,-10.15,-5.40,H,-pi/2,2.62,0);banc(d,10.15,-5.4,H,pi/2,2.47,1)
    tableau(d,-2.55,H+1.91,-.30,pi,1);tableau(d,2.55,H+1.91,-.30,pi,2);tableau(d,-10.93,H+1.91,-D/2,-pi/2,0);tableau(d,10.93,H+1.91,-D/2,pi/2,2)
    for i in (-1,0,1):tableau(d,i*W*.25,H+1.91,-D+.33,0,i+1)
    tapis(d,0,-2.1,H,2.61,2.62,2)
    lit(d,-7.65,-1.80,U,pi,2);coffre(d,-5.73,-.95,U,pi,1.52,0);armoire(d,7.65,-.95,U,pi,2.62,2);banc(d,7.65,-3.02,U,0,2.53,0)
    banc(d,0,-.96,U,pi,2.40,1);armoire(d,-7.65,-11.20,U,0,2.73,1);pupitre(d,0,-10.6,U,0,1);armoire(d,7.65,-11.20,U,0,2.72,0);banc(d,-10.15,-9.0,U,-pi/2,2.42,1);banc(d,10.15,-9.0,U,pi/2,2.42,0);plateau_formes(d,-2.36,-8.07,U,0);plateau_formes(d,2.36,-8.07,U,1)
    tableau(d,-2.55,U+1.91,-.30,pi,2);tableau(d,2.55,U+1.91,-.30,pi,0);tableau(d,-10.93,U+1.91,-D/2,-pi/2,1);tableau(d,10.93,U+1.91,-D/2,pi/2,0)
    for i in (-1,0,1):tableau(d,i*W*.25,U+1.91,-D+.33,0,i+1)
    tapis(d,0,-2.10,U,2.60,2.58,1);tapis(d,0,-8.70,U,3.8,1.58,2)
    for x,z,p,t,r,e in [(0,-2.52,H,"f4e3bf",5.3,1.73),(-7.65,-2.70,H,"e6eadd",5.2,1.77),(7.65,-2.70,H,"f5dfb9",5.2,1.72),(-7.65,-7.1,H,"f5dfb1",4.8,1.52),(7.65,-7.1,H,"e6e9d8",4.8,1.52),
        (-7.65,-2,U,"f4e3ba",5.1,1.63),(0,-2,U,"e9e8d8",4.8,1.57),(7.65,-2.05,U,"f4ddb3",5.1,1.63),(-7.65,-7.5,U,"f4dfb5",4.7,1.44),(7.65,-7.5,U,"e9e9d8",4.7,1.45),
        (-7.65,-2.05,U+H2,"e8ead7",5.1,1.65),(0,-2,U+H2,"f4e1b9",4.8,1.58),(7.65,-2.05,U+H2,"f4ddb2",5.1,1.60),(-7.65,-9.3,U+H2,"f4e1b6",4.7,1.45),(0,-9.3,U+H2,"eee7c6",4.9,1.47),(7.65,-9.3,U+H2,"f4dbaf",4.7,1.44)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.12,0),("Boulier",-6.25,-2.72,0),("Cubes",-8.49,-4.00,0),("Repas",5.70,-2.75,0),("Livres",8.84,-9.20,0),("Pied de volée",-6.2,ZA,0),("Palier",6.25,ZA,H),("Galerie",6.25,ZB,H),("Parents",-5.98,-1.83,H),("Enfant",5.98,-1.83,H),("Palier deux",-6.2,ZB,U),("Repos",-5.98,-1.83,U),("Livres hauts",7.65,-2.05,U),("Pupitre haut",0,-9.45,U),("Réserve",7.65,-10.05,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.12,0,-7.55,1.23,-2.72,74),("boulier",-6.25,-2.72,0,-7.55,1.15,-2.72,73),("cubes",-8.49,-4.00,0,-9.43,1.05,-2.72,73),("repas",5.70,-2.75,0,7.8,1.07,-2.75,73),("livres",8.84,-9.20,0,10.15,1.25,-9.20,73),("montee",-6.2,ZA,0,0,1.80,ZA,73),
        ("palier",6.25,ZA,H,6.25,H+1.3,-3.4,73),("parents",-5.98,-1.83,H,-7.65,H+1.08,-1.8,73),("enfant",5.98,-1.83,H,7.65,H+1.08,-1.8,73),("montee2",6.25,ZB,H,0,H+1.69,ZB,75),
        ("repos",-5.98,-1.83,U,-7.65,U+1.08,-1.8,73),("livres-hauts",7.65,-2.05,U,7.65,U+1.25,-.95,73),("pupitre-haut",0,-9.45,U,0,U+1.05,-10.6,73),("reserve",7.65,-10.05,U,7.65,U+1.25,-11.20,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.12],[5.7,-2.75],[5.7,-7.8],[8.84,-7.8],[8.84,-9.2],[6.25,-9.2],[6.25,-7.8],[0,-7.8],[-6.25,-5.5],[-6.25,-2.72],[-6.25,-4.0],[-8.49,-4.0],[-6.25,-5.5],[-6.2,-8.8],[-6.2,ZA],[A,ZA,0],[B,ZA,H],[6.25,ZA,H],[6.25,ZB,H],[6.25,-4.0,H],[5.98,-1.83,H],[0,-1.83,H],[-5.98,-1.83,H],[0,-1.83,H],[5.98,-1.83,H],[6.25,-4.0,H],[6.25,ZB,H],[B,ZB,H],[A,ZB,U],[-6.2,ZB,U],[-6.2,-4.0,U],[-5.98,-1.83,U],[0,-1.83,U],[7.65,-2.05,U],[0,-1.83,U],[-5.98,-1.83,U],[-6.2,-4.0,U],[-6.2,ZB,U],[-6.2,-9.45,U],[0,-9.45,U],[7.65,-9.45,U],[7.65,-10.05,U],[7.65,-9.45,U],[-6.2,-9.45,U],[-6.2,ZB,U],[A,ZB,U],[B,ZB,H],[6.25,ZB,H],[6.25,ZA,H],[B,ZA,H],[A,ZA,0],[-6.2,ZA],[-6.2,-8.8],[0,-8.8],[0,-2.12]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00157");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
