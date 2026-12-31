"""E00122 - Maison des horizons peints, invention non canonique."""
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
KEY="e00122";ID=100122;SCENE="E00122";NOM="Maison des horizons peints"
W,D=21.123555034,7.927172310;H,H2=3.836495211,3.322612115
ANCHOR=(2788.193523102,1263.025534973);NORMAL=(-.304365583,.952555296)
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
    m=d.lot("BalustresHorizons","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-5.0;B=5.1;ZA=-6.66;ZB=-4.42;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="735b76";OCRE="bfa14b";OLIVE="729080";LIN="e9cfb0";NOYER="5c4c47";PIN="c8ad83";SABLE="e5e3d3";TERRE="a9594f";CUIVRE="c19b70"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.868944374,2.929454154,ferme=True,modele="Horizons",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NUIT if n==0 else OLIVE,lambris=.74 if n==0 else .60,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=21,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=18,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveHorizons{int(y>H)}{int(xw>0)}")])
    m=d.lot("FrisePaysagesFictifs","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def toile(m,w,h,v=0):
    # Miniatures inventées, dessin géométrique original, sans reprise de décor officiel.
    m.taille_douce((0,0,-.045),(w,h,.09),NOYER,BOIS,coupe=.035)
    W1,H1=w-.10,h-.10
    m.bloc((0,0,.005),(W1,H1,.021),("b9c9b8","ddc0ab","b2bccc")[v%3],ÉTOFFE)
    y=-H1*.45;x=W1*.46
    if v%3==0:
        m.face([(-x,y,.019),(-x,-H1*.08,.019),(-x*.32,H1*.27,.019),(x*.12,-H1*.06,.019),(x*.56,H1*.19,.019),(x,y,.019)],OLIVE,ÉTOFFE)
        m.face([(-x,y,.024),(-x,-H1*.27,.024),(-x*.38,H1*.04,.024),(x*.23,-H1*.21,.024),(x*.59,-H1*.06,.024),(x,y,.024)],"4d766c",ÉTOFFE)
        m.face([(-x*.13,y,.029),(-x*.02,-H1*.02,.029),(x*.14,-H1*.08,.029),(x*.35,y,.029)],"b9d1c9",ÉTOFFE)
    elif v%3==1:
        m.boule((x*.55,H1*.22,.025),(.074,.077,.010),"e8d39b",ÉTOFFE,20,8)
        m.face([(-x,y,.022),(-x,-H1*.12,.022),(-x*.55,H1*.04,.022),(0,-H1*.13,.022),(x*.58,H1*.16,.022),(x,-H1*.21,.022),(x,y,.022)],TERRE,ÉTOFFE)
        m.face([(-x,y,.026),(-x,-H1*.22,.026),(-x*.17,-H1*.05,.026),(x*.28,-H1*.20,.026),(x,y,.026)],"877466",ÉTOFFE)
        m.face([(-x*.12,y,.030),(x*.10,-H1*.12,.030),(x*.27,-H1*.18,.030),(x*.48,y,.030)],LIN,ÉTOFFE)
    else:
        m.face([(-x,y,.019),(-x,-H1*.05,.019),(-x*.56,H1*.31,.019),(0,-H1*.08,.019),(x*.48,H1*.29,.019),(x,-H1*.11,.019),(x,y,.019)],"788993",ÉTOFFE)
        m.face([(-x,y,.024),(-x,-H1*.25,.024),(-x*.25,H1*.01,.024),(x*.15,-H1*.22,.024),(x*.58,-H1*.04,.024),(x,y,.024)],NUIT,ÉTOFFE)
        m.face([(-x*.57,H1*.31,.025),(-x*.68,H1*.15,.025),(-x*.53,H1*.21,.025),(-x*.44,H1*.14,.025),(-x*.43,H1*.18,.025)],LIN,ÉTOFFE)

def peinture(d,x,y,z,a,w,h,v):
    m=d.lot('CadresHorizonsInventes','Ornement')
    with m.repere(x,y,z,a):toile(m,w,h,v)

def chevalet(d,x,z,y,a,v):
    m=d.lot('ChevaletsTripodes','Mobilier')
    with place(d,m,x,z,y,1.48,.88,2.13,a):
        for u in (-.60,.60):
            m.poutre((u,.055,.27),(u*.27,2.08,-.14),.075,PIN,BOIS)
            m.poutre((u,.16,.27),(-u*.44,1.68,-.08),.043,NOYER,BOIS)
        m.poutre((0,.055,-.42),(0,1.85,-.14),.074,NOYER,BOIS)
        m.taille_douce((0,.88,.14),(1.43,.09,.19),NOYER,BOIS,coupe=.02)
        m.taille_douce((0,1.78,-.01),(.40,.07,.17),NOYER,BOIS,coupe=.018)
        with m.repere(0,1.33,.115):toile(m,1.28,.86,v)
        m.taille_douce((.48,.98,.18),(.30,.035,.16),PIN,BOIS,coupe=.02)
        for i in range(3):m.poutre((.35+i*.045,.998,.12),(.42+i*.045,.998,.23),.009,NOYER,BOIS)

def pigment(m,v):
    m.fut((0,0,0),(0,.12,0),.074,.095,(OLIVE,NUIT,TERRE,OCRE,LIN)[v%5],ÉMAIL,16)
    m.fut((0,.12,0),(0,.14,0),.095,.084,NOYER,BOIS,16)
    m.fut((0,.14,0),(0,.153,0),.071,.068,(TERRE,OCRE,NUIT,OLIVE,LIN)[v%5],ÉMAIL,16)

def table_pigments(d,x,z,y,a,w=2.65,v=0):
    m=d.lot('TablePaletteEtBrosses','Mobilier')
    with place(d,m,x,z,y,w,.98,.99,a):
        for u in (-w*.42,w*.42):
            for t in (-.36,.36):m.taille_douce((u,.39,t),(.13,.78,.13),NOYER,BOIS,coupe=.028)
        m.taille_douce((0,.82,0),(w,.14,.98),PIN,BOIS,coupe=.041)
        m.taille_douce((0,.57,0),(w-.20,.15,.76),NOYER,BOIS,coupe=.023)
        m.taille_douce((0,.57,.40),(w*.38,.10,.035),CUIVRE,BOIS,coupe=.018)
        m.boule((-.49,.907,.08),(.30,.021,.19),LIN,BOIS,24,8)
        for i in range(5):
            u=-.66+.084*i;m.boule((u,.937,.10+.035*cos(i)),(.035,.015,.037),(NUIT,TERRE,OCRE,OLIVE,LIN)[i],ÉMAIL,12,6)
        for i in range(4):
            with m.repere(.22+i*.21,.895,-.15):pigment(m,i+v)
        for i in range(3):
            u=.18+i*.06;m.poutre((u,.905,.12),(u+.06,.915,.36),.012,NOYER,BOIS)
            m.fut((u+.06,.915,.36),(u+.079,.918,.42),.023,.009,LIN,BOIS,10)
        m.bloc((-.81,.94,-.22),(.26,.08,.23),TERRE,ÉTOFFE)

def rangement(d,x,z,y,a,w=2.60,v=0):
    m=d.lot('RayonnageToilesHorizons','Mobilier')
    with place(d,m,x,z,y,w,.64,1.98,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.99,0),(.11,1.98,.61),NOYER,BOIS,coupe=.021)
        for yy in (.15,.74,1.28,1.94):m.taille_douce((0,yy,0),(w,.105,.64),PIN,BOIS,coupe=.021)
        for yy in (.21,.80):
            for i in range(4):
                u=(i-1.5)*w*.19
                m.taille_douce((u,yy+.19,-.04),(.11,.38,.43),NOYER,BOIS,coupe=.016)
                m.bloc((u+.06,yy+.19,-.04),(.014,.33,.36),LIN,ÉTOFFE)
        for i in range(5):
            with m.repere((i-2)*w*.16,1.34,.08):pigment(m,i+v)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancsAccoudoirsRecourbes','Mobilier')
    with place(d,m,x,z,y,w,.72,.95,a):
        for u in (-w*.42,w*.42):
            m.taille_douce((u,.24,0),(.18,.48,.56),NOYER,BOIS,coupe=.035)
            m.courbe([(u,.45,.28),(u,.78,.27),(u,.87,.15),(u,.80,-.25)],.065,PIN,BOIS,12)
        m.taille_douce((0,.47,0),(w,.18,.72),PIN,BOIS,coupe=.048)
        m.taille_douce((0,.59,.045),(w-.14,.09,.52),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.045)
        m.taille_douce((0,.86,-.29),(w-.15,.15,.10),NOYER,BOIS,coupe=.03)

def buffet(d,x,z,y,a,w,v=0):
    m=d.lot('CommodesMoulureBrosse','Mobilier')
    with place(d,m,x,z,y,w,.68,.98,a):
        m.taille_douce((0,.48,0),(w,.86,.63),PIN,BOIS,coupe=.048)
        m.taille_douce((0,.95,0),(w+.04,.105,.70),NOYER,BOIS,coupe=.032)
        for yy in (.31,.61):
            m.taille_douce((0,yy,.335),(w-.10,.26,.055),NUIT if v==0 else OLIVE,BOIS,coupe=.03)
            for u in (-w*.25,w*.25):m.boule((u,yy,.37),(.045,.045,.035),CUIVRE,LAITON,14,7)
        if v==0:
            with m.repere(-w*.26,1.00,0):pigment(m,2)
            m.taille_douce((w*.20,1.07,0),(.39,.14,.28),TERRE,ÉTOFFE,coupe=.02)
        elif v==1:
            m.bloc((-.31,1.05,0),(.31,.09,.22),LIN,BOIS);m.bloc((-.30,1.13,0),(.29,.06,.21),TERRE,BOIS)
            m.fut((.28,1.0,0),(.28,1.26,0),.09,.06,NUIT,ÉMAIL,16)
        else:
            m.boule((-.26,1.12,0),(.093,.12,.08),OLIVE,ÉMAIL,18,8);m.bloc((.26,1.06,0),(.33,.10,.24),LIN,BOIS)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.16) if v==0 else (1.24,2.03)
    m=d.lot('LitsCouleursAtelier','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.032)
        m.taille_douce((0,.49,0),(w,.16,l),PIN,BOIS,coupe=.045)
        m.taille_douce((0,.63,0),(w-.07,.15,l-.08),LIN,ÉTOFFE,coupe=.045)
        m.taille_douce((0,.719,l*.18),(w-.14,.069,l*.65),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.027)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.078,.22),LIN,ÉTOFFE,18,9)
        if v==0:
            m.taille_douce((0,.95,-l*.44),(w-.04,.40,.083),NOYER,BOIS,coupe=.056)
            for u in (-w*.28,0,w*.28):m.face([(u-.045,.94,-l*.44+.046),(u,1.07,-l*.44+.046),(u+.045,.94,-l*.44+.046),(u,.83,-l*.44+.046)],LIN,ÉTOFFE)
        elif v==1:
            for i in range(5):m.taille_douce(((i-2)*w*.17,.90,-l*.44),(.14,.28+.10*(i==2),.079),NOYER,BOIS,coupe=.027)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.24,.082),NOYER,BOIS,coupe=.028)
            m.poutre((-w*.42,.97,-l*.44),(w*.42,.97,-l*.44),.07,PIN,BOIS)

def table_repas(d,x,z,y):
    m=d.lot('TableRepasHorizons','Mobilier')
    with place(d,m,x,z,y,2.70,1.25,.84,0):
        for u in (-1.10,1.10):m.taille_douce((u,.34,0),(.22,.68,1.05),NOYER,BOIS,coupe=.04)
        m.taille_douce((0,.77,0),(2.7,.14,1.25),PIN,BOIS,coupe=.04)
        for u in (-.78,.78):
            for t in (-.36,.36):
                m.fut((u,.846,t),(u,.88,t),.153,.161,LIN,ÉMAIL,18);m.fut((u+.25,.847,t),(u+.25,1.01,t),.064,.061,TERRE,ÉMAIL,14)
        m.boule((0,.92,0),(.19,.07,.13),OCRE,ÉMAIL,18,8)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisTraitsHorizons','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for t in (-l*.35,0,l*.35):
            m.bloc((0,.031,t),(w-.16,.015,.09),LIN,ÉTOFFE)
            for u in (-w*.27,w*.27):m.face([(u-.12,.040,t),(u,.040,t-.12),(u+.12,.040,t),(u,.040,t+.12)],OCRE,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des horizons peints, E00122",ANCHOR,NORMAL,ambiance="ferme",recul=2.14)
    d.plan.update(court="Horizons peints",superpose=True,largeur_entree=1.30,largeur_sortie=1.24,portee=3.10,accueil=2.12,orientation_accueil=1.52,
        axe=[[0,0],[0,-2.12],[0,-4.75]],eclairage={"fond":"dfdbd1","ambiant":"e6e5dc","energie":.46,"brume":"d9d3dc","densite":.0022,"lueur":.33})
    architecture(d)
    chevalet(d,-7.0,-2.47,0,-pi/2,0);chevalet(d,-9.27,-4.60,0,-pi/2,1)
    table_pigments(d,-8.70,-.92,0,pi,2.60,0);rangement(d,-8.70,-7.05,0,0,2.50,1)
    banc(d,-4.66,-1.03,0,pi,1.66,1)
    table_repas(d,7.50,-2.63,0);banc(d,7.50,-1.02,0,pi,2.55,0);banc(d,7.50,-4.17,0,0,2.44,2)
    buffet(d,9.70,-5.85,0,pi/2,1.64,1);buffet(d,6.85,-7.05,0,0,2.35,2)
    peinture(d,-2.64,2.00,-.30,pi,.78,.70,2);peinture(d,2.64,2.00,-.30,pi,.75,.73,0)
    peinture(d,-10.16,1.98,-D/2,-pi/2,1.05,.86,0);peinture(d,10.16,1.98,-D/2,pi/2,1.13,.82,1)
    peinture(d,0,2.02,-D+.34,0,1.36,.88,2)
    tapis(d,0,-2.42,0,2.80,2.98,0);tapis(d,7.50,-2.63,0,3.54,2.76,1)
    # Etage intermédiaire : chambres et passage vers la seconde volée.
    lit(d,-7.4,-1.78,H,pi,0);buffet(d,-5.60,-.94,H,pi,1.63,1)
    lit(d,7.56,-1.80,H,pi,1);buffet(d,5.57,-.94,H,pi,1.60,2)
    banc(d,0,-.96,H,pi,2.44,1)
    peinture(d,-2.64,H+1.92,-.30,pi,.78,.70,2);peinture(d,2.64,H+1.92,-.30,pi,.75,.73,1)
    peinture(d,-10.16,H+1.96,-D/2,-pi/2,1.02,.82,1);peinture(d,10.16,H+1.96,-D/2,pi/2,1.07,.83,2)
    peinture(d,0,H+1.94,-D+.34,0,1.32,.82,0);peinture(d,-5.28,H+1.94,-D+.34,0,1.12,.8,1);peinture(d,5.28,H+1.94,-D+.34,0,1.12,.8,2)
    tapis(d,0,-2.10,H,2.72,2.53,2)
    # Dernier niveau : galerie de peintures amateures, petit atelier à lumière claire et chambre invitée.
    chevalet(d,-7.50,-1.93,U,0,2);table_pigments(d,-9.35,-2.01,U,-pi/2,2.27,1);banc(d,-7.85,-3.38,U,0,1.53,1)
    lit(d,7.50,-1.80,U,pi,2);buffet(d,5.58,-.94,U,pi,1.63,0)
    banc(d,0,-.96,U,pi,2.45,2);rangement(d,-7.8,-7.05,U,0,2.70,0);buffet(d,0,-7.05,U,0,2.45,2);rangement(d,7.75,-7.05,U,0,2.62,1)
    peinture(d,-2.64,U+1.92,-.30,pi,.77,.71,0);peinture(d,2.64,U+1.92,-.30,pi,.75,.73,2)
    peinture(d,-10.16,U+1.94,-D/2,-pi/2,1.10,.86,1);peinture(d,10.16,U+1.94,-D/2,pi/2,1.05,.83,0)
    for i in (-1,0,1):peinture(d,i*W*.25,U+1.94,-D+.34,0,.98 if i else 1.42,.84,i+1)
    tapis(d,0,-2.10,U,2.68,2.45,1);tapis(d,0,-5.86,U,3.60,.76,0)
    for x,z,p,t,r,e in [(0,-2.50,H,"f4e3ba",5.1,1.75),(-7.3,-2.60,H,"e6e8df",5.0,1.84),(7.3,-2.65,H,"f7dfb3",5.0,1.68),(-7.5,-5.9,H,"f4e2bf",4.6,1.55),(7.5,-5.9,H,"f6ddbc",4.6,1.52),
        (-7.35,-2.10,U,"f4dfb4",4.8,1.60),(0,-2.15,U,"e9e9d8",4.8,1.57),(7.5,-2.05,U,"f6e1ba",4.8,1.63),(-7.5,-5.05,U,"f4dfb5",4.6,1.45),(7.5,-5.05,U,"e4eadb",4.6,1.42),
        (-7.3,-2.05,U+H2,"e4ebdf",4.9,1.75),(0,-2.1,U+H2,"f1e4c3",4.8,1.60),(7.5,-2.1,U+H2,"f6debd",4.8,1.62),(-7.5,-5.8,U+H2,"e7eadd",4.6,1.55),(0,-5.8,U+H2,"f4e4b7",4.7,1.55),(7.5,-5.8,U+H2,"f4dfbb",4.6,1.53)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.12,0),("Chevalet",-5.67,-2.47,0),("Pigments",-8.7,-2.03,0),("Toiles",-8.7,-5.88,0),("Repas",5.55,-2.63,0),("Pied de volée",-6.1,ZA,0),("Palier",6.20,ZA,H),("Galerie",6.2,ZB,H),("Parents",-5.82,-1.83,H),("Enfant",5.95,-1.83,H),("Palier deux",-6.10,ZB,U),("Atelier haut",-7.5,-.83,U),("Invité",5.95,-1.83,U),("Collection",-7.8,-5.90,U),("Toiles hautes",7.75,-5.90,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.12,0,-7.0,1.31,-2.47,74),("chevalet",-5.67,-2.47,0,-7.0,1.30,-2.47,73),("pigments",-8.7,-2.03,0,-8.7,1.05,-.92,73),("toiles",-8.7,-5.88,0,-8.7,1.27,-7.05,73),("repas",5.55,-2.63,0,7.50,1.02,-2.63,73),("montee",-6.1,ZA,0,0,1.99,ZA,73),
        ("palier",6.20,ZA,H,6.20,H+1.30,-3.3,73),("parents",-5.82,-1.83,H,-7.4,H+1.08,-1.78,74),("enfant",5.95,-1.83,H,7.56,H+1.08,-1.80,74),("montee2",6.2,ZB,H,0,H+1.8,ZB,75),
        ("atelier-haut",-7.5,-.83,U,-7.5,U+1.3,-1.93,74),("invite",5.95,-1.83,U,7.5,U+1.10,-1.8,73),("collection",-7.8,-5.90,U,-7.8,U+1.27,-7.05,73),("toiles-hautes",7.75,-5.90,U,7.75,U+1.27,-7.05,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.12],[5.55,-2.63],[5.55,-5.43],[0,-5.43],[-5.67,-5.43],[-5.67,-2.47],[-5.65,-4.08],[-8.25,-4.08],[-8.25,-2.03],[-8.7,-2.03],[-8.25,-2.03],[-8.25,-4.08],[-8.25,-5.88],[-8.7,-5.88],[-6.10,-5.88],[-6.1,ZA],[A,ZA,0],[B,ZA,H],[6.2,ZA,H],[6.2,ZB,H],[6.2,-1.83,H],[5.95,-1.83,H],[0,-1.83,H],[-5.82,-1.83,H],[0,-1.83,H],[5.95,-1.83,H],[6.2,-1.83,H],[6.2,ZB,H],[B,ZB,H],[A,ZB,U],[-6.1,ZB,U],[-6.1,-2.95,U],[-5.15,-2.95,U],[-5.15,-.83,U],[-7.5,-.83,U],[-5.15,-.83,U],[-5.15,-1.83,U],[0,-1.83,U],[5.95,-1.83,U],[0,-1.83,U],[-5.15,-1.83,U],[-5.15,-2.95,U],[-6.1,-2.95,U],[-6.1,ZB,U],[-6.1,-5.9,U],[-7.8,-5.9,U],[-6.1,-5.9,U],[7.75,-5.9,U],[-6.1,-5.9,U],[-6.1,ZB,U],[A,ZB,U],[B,ZB,H],[6.2,ZB,H],[6.2,ZA,H],[B,ZA,H],[A,ZA,0],[-6.1,ZA],[-6.1,-5.43],[0,-5.43],[0,-2.12]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00122");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
