"""E00132 - Maison des vergers en bocaux, invention non canonique."""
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
KEY="e00132";ID=100132;SCENE="E00132";NOM="Maison des vergers en bocaux"
W,D=15.281066928,8.244965659;H,H2=3.346073922,2.897880785
ANCHOR=(2223.760100098,1261.135699158);NORMAL=(.545809502,-.837909296)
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
    typ="clos" if (i+28+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresVergers","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-3.9;B=3.9;ZA=-6.93;ZB=-4.65;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="915b58";OCRE="cead5e";OLIVE="839568";LIN="eddbc2";NOYER="74523f";PIN="caaa70";SABLE="f1e4cc";TERRE="b96d4d";CUIVRE="c49f54"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.075433369,2.554980422,ferme=True,modele="Vergers",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=OLIVE if n==0 else NOYER,lambris=.85 if n==0 else .61,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=18,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=16,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-2.62,2.62):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveVergers{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseFruitsRondes","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def fruit(m,v=0):
    ton=("bd6351","d5a45c","8aaf62","b98f52")[v%4]
    m.boule((0,.062,0),(.068,.063,.065),ton,ÉMAIL,16,8)
    m.poutre((0,.12,0),(.015,.153,0),.012,NOYER,BOIS)
    m.face([(.01,.14,0),(.044,.17,.011),(.070,.155,.018),(.04,.137,.005)],OLIVE,ÉTOFFE)

def bocal(m,v=0):
    ton=("a75048","cf8a54","b6a354","986778")[v%4]
    profil(m,0,0,0,[(0,.079),(.025,.092),(.15,.092),(.194,.068),(.211,.068)],ton,ÉMAIL,n=16)
    m.fut((0,.211,0),(0,.245,0),.079,.079,LIN,ÉTOFFE,16)
    for i in range(8):
        a=i*tau/8;m.poutre((.078*cos(a),.218,.078*sin(a)),(.085*cos(a),.184,.085*sin(a)),.009,LIN,ÉTOFFE)
    m.bloc((0,.106,.091),(.10,.097,.012),LIN,ÉTOFFE)
    m.bloc((0,.106,.101),(.063,.015,.006),NOYER,BOIS)

def caisse_fruit(d,x,z,y,a,w=1.36,v=0):
    m=d.lot('CaissesVergers','Mobilier')
    with place(d,m,x,z,y,w,.67,.57,a):
        m.taille_douce((0,.06,0),(w,.12,.67),NOYER,BOIS,coupe=.022)
        for yy in (.16,.29):
            for t in (-.30,.30):m.bloc((0,yy,t),(w,.105,.068),PIN,BOIS)
            for u in (-w*.47,w*.47):m.bloc((u,yy,0),(.068,.105,.67),PIN,BOIS)
        for u in (-w*.46,w*.46):
            for t in (-.28,.28):m.taille_douce((u,.23,t),(.09,.45,.09),NOYER,BOIS,coupe=.014)
        for i in range(5):
            for j in range(3):
                u=(i-2)*w*.16;zz=(j-1)*.16
                with m.repere(u,.31+.025*((i+j)%2),zz):fruit(m,v+i+j)

def pressoir(d,x,z,y,a):
    m=d.lot('PressoirDomestiqueVergers','Mobilier')
    with place(d,m,x,z,y,1.52,1.32,2.25,a):
        m.taille_douce((0,.18,0),(1.52,.36,1.32),NOYER,BOIS,coupe=.065)
        for u in (-.58,.58):m.taille_douce((u,1.17,0),(.18,1.98,.27),PIN,BOIS,coupe=.04)
        m.taille_douce((0,2.16,0),(1.48,.18,.55),NOYER,BOIS,coupe=.045)
        for i in range(14):
            a2=i*tau/14
            with m.repere(.41*cos(a2),.73,.41*sin(a2),-a2):m.taille_douce((0,0,0),(.17,.70,.075),PIN,BOIS,coupe=.019)
        for yy in (.43,.99):m.fut((0,yy,0),(0,yy+.065,0),.46,.46,NOYER,BOIS,24)
        m.fut((0,1.03,0),(0,1.13,0),.34,.34,NOYER,BOIS,24)
        m.poutre((0,1.12,0),(0,2.11,0),.072,CUIVRE,BOIS)
        m.poutre((-.48,1.76,0),(.48,1.76,0),.083,NOYER,BOIS)
        m.fut((0,.37,.45),(0,.39,.61),.051,.045,NOYER,BOIS,12)
        m.fut((0,.36,.53),(0,.49,.53),.14,.18,TERRE,ÉMAIL,18)

def etagere(d,x,z,y,a,w=2.4,v=0):
    m=d.lot('EtagereConfituresVergers','Mobilier')
    with place(d,m,x,z,y,w,.63,1.95,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.96,0),(.12,1.92,.58),NOYER,BOIS,coupe=.027)
        for yy in (.16,.71,1.25,1.90):m.taille_douce((0,yy,0),(w,.11,.63),PIN,BOIS,coupe=.025)
    for i in range(6):
        for j,yy in enumerate((.216,.766,1.306)):
            u=(i-2.5)*w*.13
            xx=x+u*cos(a)-.035*sin(a);zz=z+u*sin(a)+.035*cos(a)
            variant=(i+j+v)%4;d.serie('BocalFruit'+str(variant),(xx,y+yy,zz),a,bocal,variant)

def buffet(d,x,z,y,a,w=2.08,v=0):
    m=d.lot('BuffetFruitsPeints','Mobilier')
    with place(d,m,x,z,y,w,.63,1.0,a):
        m.taille_douce((0,.44,0),(w-.06,.82,.59),PIN,BOIS,coupe=.047)
        m.taille_douce((0,.93,0),(w,.13,.63),NOYER,BOIS,coupe=.04)
        for u in (-w*.26,w*.26):
            m.taille_douce((u,.47,.304),(w*.43,.69,.048),NUIT if v==0 else OLIVE,BOIS,coupe=.029)
            m.boule((u,.48,.34),(.047,.046,.032),CUIVRE,LAITON,14,7)
        for i in range(3):
            with m.repere((i-1)*.27,1.001,0):bocal(m,v+i)

def repas(d,x,z,y):
    m=d.lot('TableRepasVergers','Mobilier')
    with place(d,m,x,z,y,2.44,1.12,.84,0):
        for u in (-.99,.99):m.taille_douce((u,.34,0),(.20,.68,.94),NOYER,BOIS,coupe=.042)
        m.taille_douce((0,.77,0),(2.44,.14,1.12),PIN,BOIS,coupe=.042)
        for u in (-.65,.65):
            for t in (-.31,.31):m.fut((u,.847,t),(u,.88,t),.14,.15,LIN,ÉMAIL,18)
        m.fut((0,.844,0),(0,.91,0),.19,.25,TERRE,ÉMAIL,20)
        for i in range(5):
            with m.repere(.13*cos(i*tau/5),.91,.13*sin(i*tau/5)):fruit(m,i)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancPailleCerisee','Mobilier')
    with place(d,m,x,z,y,w,.62,.86,a):
        for u in (-w*.42,w*.42):m.taille_douce((u,.22,0),(.20,.43,.54),NOYER,BOIS,coupe=.034)
        m.taille_douce((0,.47,0),(w,.15,.62),PIN,BOIS,coupe=.043)
        m.taille_douce((0,.57,.03),(w-.14,.085,.47),LIN if v==0 else OLIVE,ÉTOFFE,coupe=.032)
        for u in (-w*.40,w*.40):m.poutre((u,.54,-.22),(u,.89,-.28),.061,NOYER,BOIS)
        m.taille_douce((0,.85,-.27),(w-.12,.13,.085),NUIT,BOIS,coupe=.024)

def lit(d,x,z,y,a,v):
    w,l=(1.74,2.10) if v==0 else (1.18,1.94)
    m=d.lot('CouchesVergers','Mobilier')
    with place(d,m,x,z,y,w,l,.91,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.22,t),(.13,.45,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04)
        m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.045)
        m.taille_douce((0,.72,l*.18),(w-.14,.07,l*.65),NUIT if v==0 else OLIVE if v==1 else OCRE,ÉTOFFE,coupe=.027)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.22),LIN,ÉTOFFE,18,8)
        if v==0:m.taille_douce((0,.94,-l*.44),(w-.06,.37,.087),NOYER,BOIS,coupe=.046)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.24,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,.99,-l*.44),(w*.41,.99,-l*.44),.07,PIN,BOIS)

def cadre_fruit(d,x,y,z,a,w,h,v=0):
    m=d.lot('CadresFruitsVergers','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for i in range(3):
            u=(i-1)*w*.23;rr=h*.14
            m.boule((u,-.02,.027),(rr,rr,.014),(NUIT,OCRE,OLIVE)[(i+v)%3],ÉTOFFE,18,8)
            m.face([(u,rr-.01,.029),(u+.05,rr+.053,.029),(u+.09,rr+.025,.029)],OLIVE,ÉTOFFE)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisFruitsVergers','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else OCRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.10,.039,t),(u,.039,t-.11),(u+.10,.039,t),(u,.039,t+.11)],LIN,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des vergers en bocaux, E00132",ANCHOR,NORMAL,ambiance="ferme",recul=2.08)
    d.plan.update(court="Vergers en bocaux",superpose=True,largeur_entree=.98,largeur_sortie=.94,portee=2.88,accueil=2.06,orientation_accueil=1.48,
        axe=[[0,0],[0,-2.06],[0,-4.75]],eclairage={"fond":"e5d7ba","ambiant":"ede6d3","energie":.46,"brume":"dcd6bc","densite":.0024,"lueur":.33})
    architecture(d)
    pressoir(d,-5.75,-2.58,0,-pi/2);caisse_fruit(d,-6.07,-.92,0,pi,1.66,1)
    etagere(d,-6.70,-4.60,0,-pi/2,1.94,1);buffet(d,-6.70,-6.75,0,-pi/2,1.37,0)
    repas(d,5.55,-2.58,0);banc(d,5.55,-1.06,0,pi,2.22,0);banc(d,5.55,-4.05,0,0,2.20,1)
    etagere(d,6.65,-5.75,0,pi/2,1.92,0);buffet(d,5.50,-7.40,0,0,1.70,2)
    cadre_fruit(d,-1.91,1.89,-.30,pi,.60,.66,0);cadre_fruit(d,1.91,1.89,-.30,pi,.60,.66,1)
    cadre_fruit(d,-7.23,1.88,-D/2,-pi/2,.83,.68,2);cadre_fruit(d,7.23,1.88,-D/2,pi/2,.83,.69,1)
    cadre_fruit(d,0,1.90,-D+.33,0,1.20,.76,0)
    tapis(d,0,-2.42,0,2.42,2.91,0);tapis(d,5.55,-2.58,0,2.94,2.62,1)
    lit(d,-5.45,-1.76,H,pi,0);buffet(d,-3.76,-.94,H,pi,1.37,1)
    lit(d,5.42,-1.70,H,pi,1);buffet(d,3.72,-.94,H,pi,1.37,2)
    banc(d,0,-.96,H,pi,1.88,1)
    cadre_fruit(d,-1.91,H+1.79,-.30,pi,.60,.66,1);cadre_fruit(d,1.91,H+1.79,-.30,pi,.60,.66,2)
    cadre_fruit(d,-7.23,H+1.80,-D/2,-pi/2,.83,.68,1);cadre_fruit(d,7.23,H+1.80,-D/2,pi/2,.83,.69,0)
    cadre_fruit(d,0,H+1.80,-D+.33,0,1.15,.75,2)
    tapis(d,0,-2.1,H,2.20,2.45,2)
    # Conservation saisonnière et couchage visiteur ; altimétrie isolée.
    etagere(d,-5.35,-.91,U,pi,2.35,1);banc(d,-6.70,-2.70,U,-pi/2,1.65,0)
    lit(d,5.39,-1.71,U,pi,2);buffet(d,3.71,-.94,U,pi,1.36,0)
    banc(d,0,-.96,U,pi,2.0,1)
    etagere(d,-5.40,-7.35,U,0,2.38,2);buffet(d,0,-7.35,U,0,2.48,1);caisse_fruit(d,5.60,-7.22,U,0,2.14,0)
    cadre_fruit(d,-1.91,U+1.79,-.30,pi,.60,.66,1);cadre_fruit(d,1.91,U+1.79,-.30,pi,.60,.66,2)
    cadre_fruit(d,-7.23,U+1.8,-D/2,-pi/2,.83,.68,1);cadre_fruit(d,7.23,U+1.8,-D/2,pi/2,.83,.69,0)
    for i in (-1,0,1):cadre_fruit(d,i*W*.25,U+1.8,-D+.33,0,.92,.72,i+1)
    tapis(d,0,-2.11,U,2.20,2.42,1);tapis(d,0,-6.18,U,2.90,.75,0)
    for x,z,p,t,r,e in [(0,-2.52,H,"f5e1b4",4.8,1.72),(-5.3,-2.65,H,"f5e4bd",4.7,1.76),(5.4,-2.65,H,"f6ddad",4.7,1.72),(-5.4,-5.4,H,"f5daac",4.6,1.5),(5.4,-5.4,H,"e7e8d2",4.6,1.52),
        (-5.35,-2,U,"f4e3ba",4.6,1.63),(0,-2,U,"ebe8ce",4.5,1.57),(5.35,-2.05,U,"f4ddb3",4.6,1.63),(-5.35,-5.05,U,"f4dfb5",4.2,1.44),(5.35,-5.05,U,"e9e9d8",4.3,1.45),
        (-5.35,-2.05,U+H2,"e8ead7",4.5,1.65),(0,-2,U+H2,"f4e1b9",4.6,1.58),(5.35,-2.05,U+H2,"f4ddb2",4.5,1.60),(-5.35,-6.4,U+H2,"f4e1b6",4.3,1.45),(0,-6.4,U+H2,"eee7c6",4.5,1.47),(5.35,-6.4,U+H2,"f4dbaf",4.4,1.44)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.06,0),("Pressoir",-4.50,-2.58,0),("Bocaux",-5.50,-4.60,0),("Dîner",3.85,-2.58,0),("Fruits",5.48,-5.75,0),("Pied de volée",-4.90,ZA,0),("Palier",4.9,ZA,H),("Galerie",4.9,ZB,H),("Parents",-3.98,-1.80,H),("Enfant",3.98,-1.80,H),("Palier deux",-4.9,ZB,U),("Bocaux hauts",-5.35,-2.0,U),("Invité",3.98,-1.80,U),("Conservation",-5.40,-6.18,U),("Fruits hauts",5.60,-6.18,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.06,0,-5.75,1.23,-2.58,74),("pressoir",-4.50,-2.58,0,-5.75,1.26,-2.58,73),("bocaux",-5.50,-4.60,0,-6.70,1.21,-4.60,73),("diner",3.85,-2.58,0,5.55,1.07,-2.58,73),("fruits",5.48,-5.75,0,6.65,1.18,-5.75,73),("montee",-4.9,ZA,0,0,1.80,ZA,73),
        ("palier",4.9,ZA,H,4.90,H+1.30,-3.4,73),("parents",-3.98,-1.80,H,-5.45,H+1.08,-1.76,73),("enfant",3.98,-1.80,H,5.42,H+1.08,-1.70,73),("montee2",4.90,ZB,H,0,H+1.69,ZB,75),
        ("bocaux-hauts",-5.35,-2,U,-5.35,U+1.21,-.91,73),("invite",3.98,-1.80,U,5.39,U+1.08,-1.71,73),("conservation",-5.4,-6.18,U,-5.4,U+1.25,-7.35,73),("fruits-hauts",5.6,-6.18,U,5.6,U+.60,-7.22,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.06],[3.85,-2.58],[3.85,-4.92],[5.48,-4.92],[5.48,-5.75],[4.9,-5.75],[4.9,-4.92],[3.85,-4.92],[0,-4.92],[-4.5,-4.07],[-4.5,-2.58],[-4.5,-4.07],[-4.5,-4.60],[-5.5,-4.60],[-4.9,-5.75],[-4.9,ZA],[A,ZA,0],[B,ZA,H],[4.9,ZA,H],[4.9,ZB,H],[4.9,-3.79,H],[3.98,-1.80,H],[0,-1.80,H],[-3.98,-1.80,H],[0,-1.80,H],[3.98,-1.80,H],[4.9,-3.79,H],[4.9,ZB,H],[B,ZB,H],[A,ZB,U],[-4.9,ZB,U],[-4.9,-3.18,U],[-3.70,-3.18,U],[-3.70,-2.0,U],[-5.35,-2.0,U],[0,-1.80,U],[3.98,-1.80,U],[0,-1.80,U],[-3.70,-2.0,U],[-3.70,-3.18,U],[-4.9,-3.18,U],[-4.9,ZB,U],[-4.9,-6.18,U],[-5.4,-6.18,U],[-4.9,-6.18,U],[5.6,-6.18,U],[-4.9,-6.18,U],[-4.9,ZB,U],[A,ZB,U],[B,ZB,H],[4.9,ZB,H],[4.9,ZA,H],[B,ZA,H],[A,ZA,0],[-4.9,ZA],[-4.9,-5.75],[0,-5.75],[0,-2.06]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00132");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
