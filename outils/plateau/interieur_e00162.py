"""E00162 - Maison des anciens pigeonniers, invention non canonique."""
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
KEY="e00162";ID=100162;SCENE="E00162";NOM="Maison des anciens pigeonniers"
W,D=21.391644095,9.984000103;H,H2=3.615896309,3.131561549
ANCHOR=(2238.522301636,1281.003235168);NORMAL=(-.572432143,.819952097)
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
    typ="clos" if (i+12+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresPigeonniers","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-5.0;B=5.1;ZA=-8.51;ZB=-5.55;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="778896";OCRE="c3a975";OLIVE="91a68c";LIN="ebe5d7";NOYER="635346";PIN="b6a48b";SABLE="e3e3dc";TERRE="a88479";CUIVRE="c8a378"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.905355508,2.761010214,ferme=True,modele="Pigeonniers",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NUIT if n==0 else OLIVE,lambris=.74 if n==0 else .60,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=19,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=17,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcovePigeonniers{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseAilesSculptees","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def oiseau(m,v=0):
    # Sculpture de bois immobile, ce n'est pas un modèle vivant.
    ton=(NUIT,LIN,TERRE)[v%3]
    m.boule((0,.20,0),(.15,.16,.24),ton,BOIS,24,12)
    m.boule((0,.34,.15),(.10,.10,.10),LIN,BOIS,20,10)
    m.fut((0,.34,.237),(0,.327,.31),.039,.011,OCRE,BOIS,14)
    for u in (-1,1):
        m.boule((u*.129,.19,-.015),(.064,.12,.19),NOYER if v else OLIVE,BOIS,18,8)
        m.boule((u*.085,.364,.194),(.017,.018,.014),NOYER,BOIS,12,6)
        m.poutre((u*.057,.074,.08),(u*.07,.025,.10),.021,NOYER,BOIS)
    m.face([(-.07,.15,-.15),(-.096,.10,-.35),(.096,.10,-.35),(.07,.15,-.15)],ton,BOIS)
    m.taille_douce((0,.011,0),(.41,.035,.43),NOYER,BOIS,coupe=.027)

def nichoir(d,x,z,y,a,w=2.60):
    m=d.lot('AncienPigeonnierNichesBois','Mobilier')
    with place(d,m,x,z,y,w,.71,2.27,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,1.125,0),(.12,2.25,.66),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,1.125,-.30),(w,2.25,.09),PIN,BOIS,coupe=.03)
        for yy in (.16,.65,1.13,1.61,2.19):m.taille_douce((0,yy,0),(w,.11,.71),NOYER,BOIS,coupe=.023)
        for u in (-w*.19,w*.19):m.taille_douce((u,1.11,0),(.09,1.84,.65),PIN,BOIS,coupe=.021)
        for yy in (.22,.71,1.19):
            for i in range(3):
                u=(i-1)*w*.32
                m.fut((u,yy+.005,.07),(u,yy+.055,.07),.13,.19,LIN,BOIS,18)
                m.fut((u,yy+.07,.29),(u,yy+.07,.39),.035,.035,NOYER,BOIS,12)
        # Deux silhouettes d'objets sculptés exposés, niches hautes autrement vides.
        for i in (-1,1):
            with m.repere(i*w*.32,1.67,.02):oiseau(m,1 if i<0 else 0)

def table_souvenirs(d,x,z,y,a):
    m=d.lot('TableSouvenirsPigeonniers','Mobilier')
    with place(d,m,x,z,y,2.64,1.18,.98,a):
        for u in (-1.08,1.08):m.taille_douce((u,.35,0),(.22,.70,1.01),NOYER,BOIS,coupe=.043)
        m.taille_douce((0,.83,0),(2.64,.15,1.18),PIN,BOIS,coupe=.046)
        with m.repere(-.69,.907,-.03,pi/2):oiseau(m,0)
        with m.repere(.63,.907,-.06,-pi/2):oiseau(m,2)
        m.taille_douce((0,.96,.08),(.44,.108,.32),NOYER,BOIS,coupe=.029)
        m.bloc((0,1.02,.08),(.36,.012,.25),LIN,ÉTOFFE)
        for k in range(4):m.bloc((0,1.03,-.01+k*.052),(.26,.006,.013),NOYER,BOIS)
        m.poutre((.18,.914,.23),(.39,.931,.37),.012,CUIVRE,BOIS)

def coffre(d,x,z,y,a,w=2.2,v=0):
    m=d.lot('CoffresSouvenirsPlumes','Mobilier')
    with place(d,m,x,z,y,w,.67,.95,a):
        m.taille_douce((0,.43,0),(w-.06,.77,.62),PIN,BOIS,coupe=.045);m.taille_douce((0,.89,0),(w,.13,.67),NOYER,BOIS,coupe=.042)
        for u in (-w*.25,w*.25):
            m.taille_douce((u,.44,.319),(w*.43,.65,.045),NUIT if v==0 else OLIVE,BOIS,coupe=.03)
            m.boule((u,.44,.354),(.045,.044,.032),CUIVRE,LAITON,14,7)
        if v==0:
            with m.repere(-w*.24,.956,0):oiseau(m,2)
            m.bloc((w*.21,1.00,0),(.35,.09,.26),LIN,BOIS)
        elif v==1:
            m.bloc((-.33,1.004,0),(.42,.10,.28),LIN,BOIS);m.bloc((-.31,1.083,0),(.36,.065,.24),TERRE,BOIS)
            m.fut((.28,.956,0),(.28,1.14,0),.09,.12,OLIVE,ÉMAIL,16)
        else:
            m.taille_douce((-.30,1.01,0),(.42,.10,.30),NOYER,BOIS,coupe=.02)
            m.bloc((.25,1.00,0),(.32,.08,.23),LIN,BOIS)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancAilesDossiers','Mobilier')
    with place(d,m,x,z,y,w,.69,.90,a):
        for u in (-w*.42,w*.42):m.taille_douce((u,.22,0),(.20,.42,.55),NOYER,BOIS,coupe=.032)
        m.taille_douce((0,.47,0),(w,.16,.69),PIN,BOIS,coupe=.043);m.taille_douce((0,.58,.03),(w-.11,.083,.53),LIN if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.034)
        for u in (-w*.40,w*.40):m.poutre((u,.54,-.23),(u,.91,-.28),.061,NOYER,BOIS)
        for sign in (-1,1):m.courbe([(sign*u,.78+.13*(u/(w*.46)), -.29) for u in (0,w*.16,w*.31,w*.46)],.055,NOYER,BOIS,10)
        m.taille_douce((0,.80,-.29),(.26,.14,.08),NOYER,BOIS,coupe=.025)

def repas(d,x,z,y):
    m=d.lot('TableRepasPigeonniers','Mobilier')
    with place(d,m,x,z,y,2.76,1.23,.84,0):
        for u in (-1.12,1.12):m.taille_douce((u,.34,0),(.21,.68,1.05),NOYER,BOIS,coupe=.04)
        m.taille_douce((0,.77,0),(2.76,.14,1.23),PIN,BOIS,coupe=.04)
        for u in (-.77,.77):
            for t in (-.35,.35):m.fut((u,.847,t),(u,.88,t),.14,.15,LIN,ÉMAIL,16);m.fut((u+.22,.847,t),(u+.22,.99,t),.057,.06,TERRE,ÉMAIL,14)
        m.boule((0,.94,0),(.18,.09,.13),OCRE,BOIS,18,8)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.15) if v==0 else (1.24,2.02)
    m=d.lot('CouchesAilesSculptees','Mobilier')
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

def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('CadresPlumesFictives','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for i in range(3):
            u=(i-1)*w*.23
            m.face([(u,-h*.26,.025),(u-w*.10,h*.04,.025),(u,h*.27,.025),(u+w*.10,h*.10,.025)],(NUIT,OLIVE,TERRE)[(i+v)%3],ÉTOFFE)
            m.poutre((u,-h*.31,.029),(u,h*.24,.029),.008,NOYER,BOIS)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisPlumesPigeonniers','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.10,.039,t-.09),(u+.10,.039,t-.09),(u,.039,t+.11)],LIN,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des anciens pigeonniers, E00162",ANCHOR,NORMAL,ambiance="ferme",recul=2.12)
    d.plan.update(court="Anciens pigeonniers",superpose=True,largeur_entree=1.30,largeur_sortie=1.24,portee=3.10,accueil=2.10,orientation_accueil=-1.52,
        axe=[[0,0],[0,-2.10],[0,-4.75]],eclairage={"fond":"dfe2e0","ambiant":"e6e9e1","energie":.45,"brume":"d6dccd","densite":.0024,"lueur":.33})
    architecture(d)
    nichoir(d,9.42,-2.50,0,pi/2,2.60);table_souvenirs(d,7.20,-3.84,0,0);banc(d,7.20,-1.03,0,pi,2.60,1);coffre(d,9.42,-6.12,0,pi/2,2.14,1);coffre(d,7.25,-9.10,0,0,2.19,2)
    repas(d,-7.2,-2.70,0);banc(d,-7.2,-1.05,0,pi,2.60,0);banc(d,-7.2,-4.19,0,0,2.48,1);coffre(d,-9.42,-6.15,0,-pi/2,2.13,0);nichoir(d,-7.75,-8.87,0,0,2.10)
    panneau(d,-2.67,2.01,-.30,pi,.76,.70,0);panneau(d,2.67,2.01,-.30,pi,.76,.70,1);panneau(d,-10.28,2.0,-D/2,-pi/2,1.05,.82,2);panneau(d,10.28,2.0,-D/2,pi/2,1.05,.82,1)
    for i in (-1,0,1):panneau(d,i*W*.25,1.98,-D+.33,0,1.02,.79,i+1)
    tapis(d,0,-2.45,0,2.65,3.0,0);tapis(d,-7.2,-2.7,0,3.46,2.60,1)
    lit(d,-7.25,-1.80,H,pi,0);coffre(d,-5.30,-.95,H,pi,1.46,2);lit(d,7.25,-1.80,H,pi,1);coffre(d,5.30,-.95,H,pi,1.46,1);banc(d,0,-.96,H,pi,2.35,2)
    coffre(d,-9.42,-5.0,H,-pi/2,2.26,1);banc(d,9.42,-5.0,H,pi/2,2.24,0)
    panneau(d,-2.67,H+1.91,-.30,pi,.76,.70,2);panneau(d,2.67,H+1.91,-.30,pi,.76,.70,0);panneau(d,-10.28,H+1.91,-D/2,-pi/2,1.05,.82,1);panneau(d,10.28,H+1.91,-D/2,pi/2,1.05,.82,2)
    for i in (-1,0,1):panneau(d,i*W*.25,H+1.91,-D+.33,0,1.02,.79,i+1)
    tapis(d,0,-2.1,H,2.57,2.52,2)
    lit(d,-7.25,-1.80,U,pi,2);coffre(d,-5.30,-.95,U,pi,1.46,0);nichoir(d,7.25,-.93,U,pi,2.64);banc(d,7.25,-3.02,U,0,2.47,1);banc(d,0,-.96,U,pi,2.35,0)
    nichoir(d,-7.25,-9.12,U,0,2.63);table_souvenirs(d,0,-8.65,U,0);coffre(d,7.25,-9.12,U,0,2.62,2);banc(d,-9.4,-7.70,U,-pi/2,2.18,1);banc(d,9.4,-7.7,U,pi/2,2.18,0)
    panneau(d,-2.67,U+1.91,-.30,pi,.76,.70,1);panneau(d,2.67,U+1.91,-.30,pi,.76,.70,2);panneau(d,-10.28,U+1.91,-D/2,-pi/2,1.05,.82,0);panneau(d,10.28,U+1.91,-D/2,pi/2,1.05,.82,1)
    for i in (-1,0,1):panneau(d,i*W*.25,U+1.91,-D+.33,0,1.02,.79,i+1)
    tapis(d,0,-2.10,U,2.60,2.52,1);tapis(d,0,-7.15,U,3.50,.97,0)
    for x,z,p,t,r,e in [(0,-2.52,H,"f4e3bf",5.1,1.73),(-7.2,-2.7,H,"e6eadd",5.0,1.77),(7.2,-2.7,H,"f5dfb9",5.0,1.72),(-7.2,-6.3,H,"f5dfb1",4.7,1.52),(7.2,-6.3,H,"e6e9d8",4.7,1.52),
        (-7.25,-2,U,"f4e3ba",5.0,1.63),(0,-2,U,"e9e8d8",4.7,1.57),(7.25,-2.05,U,"f4ddb3",5.0,1.63),(-7.25,-6.5,U,"f4dfb5",4.6,1.44),(7.25,-6.5,U,"e9e9d8",4.6,1.45),
        (-7.25,-2.05,U+H2,"e8ead7",5.0,1.65),(0,-2,U+H2,"f4e1b9",4.8,1.58),(7.25,-2.05,U+H2,"f4ddb2",5.0,1.60),(-7.25,-7.65,U+H2,"f4e1b6",4.6,1.45),(0,-7.65,U+H2,"eee7c6",4.8,1.47),(7.25,-7.65,U+H2,"f4dbaf",4.6,1.44)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.10,0),("Anciennes niches",8.15,-2.50,0),("Souvenirs",5.43,-3.84,0),("Repas",-5.3,-2.70,0),("Niches arrière",-7.25,-7.93,0),("Pied de volée",-6.1,ZA,0),("Palier",6.2,ZA,H),("Galerie",6.2,ZB,H),("Parents",-5.60,-1.83,H),("Enfant",5.60,-1.83,H),("Palier deux",-6.1,ZB,U),("Repos",-5.60,-1.83,U),("Anciennes niches hautes",7.25,-2.04,U),("Souvenirs hauts",0,-7.42,U),("Réserve",7.25,-7.93,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.10,0,9.42,1.24,-2.50,74),("niches",8.15,-2.50,0,9.42,1.28,-2.50,73),("souvenirs",5.43,-3.84,0,7.2,1.23,-3.84,73),("repas",-5.3,-2.7,0,-7.2,1.07,-2.7,73),("niches-arriere",-7.25,-7.93,0,-7.75,1.25,-8.87,73),("montee",-6.1,ZA,0,0,1.80,ZA,73),
        ("palier",6.2,ZA,H,6.2,H+1.3,-3.4,73),("parents",-5.6,-1.83,H,-7.25,H+1.08,-1.8,73),("enfant",5.6,-1.83,H,7.25,H+1.08,-1.8,73),("montee2",6.2,ZB,H,0,H+1.69,ZB,75),
        ("repos",-5.6,-1.83,U,-7.25,U+1.08,-1.8,73),("niches-hautes",7.25,-2.04,U,7.25,U+1.25,-.93,73),("souvenirs-hauts",0,-7.42,U,0,U+1.20,-8.65,73),("reserve",7.25,-7.93,U,7.25,U+1.25,-9.12,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.10],[8.15,-2.50],[5.43,-2.50],[5.43,-3.84],[5.43,-7.05],[0,-7.05],[-5.3,-5.34],[-5.3,-2.70],[-5.3,-5.34],[-6.1,-7.93],[-7.25,-7.93],[-6.1,-7.93],[-6.1,ZA],[A,ZA,0],[B,ZA,H],[6.2,ZA,H],[6.2,ZB,H],[6.2,-4.0,H],[5.6,-1.83,H],[0,-1.83,H],[-5.6,-1.83,H],[0,-1.83,H],[5.6,-1.83,H],[6.2,-4.0,H],[6.2,ZB,H],[B,ZB,H],[A,ZB,U],[-6.1,ZB,U],[-6.1,-4.0,U],[-5.6,-1.83,U],[0,-1.83,U],[7.25,-2.04,U],[0,-1.83,U],[-5.6,-1.83,U],[-6.1,-4.0,U],[-6.1,ZB,U],[-6.1,-7.42,U],[0,-7.42,U],[7.25,-7.42,U],[7.25,-7.93,U],[7.25,-7.42,U],[-6.1,-7.42,U],[-6.1,ZB,U],[A,ZB,U],[B,ZB,H],[6.2,ZB,H],[6.2,ZA,H],[B,ZA,H],[A,ZA,0],[-6.1,ZA],[-6.1,-7.05],[0,-7.05],[0,-2.10]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00162");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
