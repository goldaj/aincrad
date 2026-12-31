"""E00137 - Maison des barques miniatures, invention non canonique."""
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
KEY="e00137";ID=100137;SCENE="E00137";NOM="Maison des barques miniatures"
W,D=15.549155085,10.284138138;H,H2=4.073592961,3.390118841
ANCHOR=(2186.333803101,1271.145204773);NORMAL=(-.567125207,.823631592)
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
    m=d.lot("BalustresBarques","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-4.0;B=4.1;ZA=-8.72;ZB=-5.45;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="527d8a";OCRE="d0b782";OLIVE="8ca1a0";LIN="e7ddc5";NOYER="735745";PIN="c1ac89";SABLE="dbe7dc";TERRE="a96c60";CUIVRE="c8a05d"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.111844381,2.988972946,ferme=True,modele="Barques",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NUIT if n==0 else NOYER,lambris=.94 if n==0 else .67,ep=.19)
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
        for xw in (-2.60,2.60):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveBarques{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseVaguesFictives","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def barque(m,v):
    # Coque miniature originale : quille, trois couples invisibles, bordage et pont.
    zs=(-.55,-.39,0,.39,.55);rs=(.024,.19,.27,.19,.028)
    rim=[[(r*cos(pi*i/8),.13-r*.40*sin(pi*i/8),z) for i in range(9)] for z,r in zip(zs,rs)]
    ton=(NOYER,TERRE,NUIT)[v%3]
    for j in range(len(rim)-1):
        for i in range(8):m.face([rim[j][i],rim[j+1][i],rim[j+1][i+1],rim[j][i+1]],ton,BOIS)
    m.face(rim[0],ton,BOIS);m.face(rim[-1],ton,BOIS)
    for j in range(len(zs)-1):m.face([(-rs[j],.13,zs[j]),(-rs[j+1],.13,zs[j+1]),(rs[j+1],.13,zs[j+1]),(rs[j],.13,zs[j])],PIN,BOIS)
    for zz,rr in zip(zs,rs):m.poutre((-rr,.143,zz),(rr,.143,zz),.023,NOYER,BOIS)
    m.poutre((0,.13,-.09),(0,.70,-.09),.043,NOYER,BOIS)
    m.poutre((-.31,.58,-.09),(.31,.58,-.09),.025,NOYER,BOIS)
    m.face([(-.27,.55,-.086),(.27,.55,-.086),(.21,.23,-.025),(-.21,.23,-.025)],LIN if v%2==0 else NUIT,ÉTOFFE)
    m.face([(.03,.54,-.055),(.03,.23,-.019),(.09,.23,-.019),(.09,.54,-.055)],TERRE,ÉTOFFE)
    for u in (-1,1):m.poutre((0,.68,-.09),(u*.20,.17,.24),.010,LIN,BOIS)

def mini_roue(m):
    for t in (-.11,.11):
        for i in range(12):
            a=i*tau/12;b=(i+1)*tau/12
            m.poutre((.32*cos(a),.34+.32*sin(a),t),(.32*cos(b),.34+.32*sin(b),t),.045,NOYER,BOIS)
            if i%2==0:m.poutre((0,.34,t),(.32*cos(a),.34+.32*sin(a),t),.032,PIN,BOIS)
    for i in range(8):
        a=i*tau/8
        m.poutre((.28*cos(a),.34+.28*sin(a),-.17),(.28*cos(a),.34+.28*sin(a),.17),.043,PIN,BOIS)
    m.fut((0,.34,-.23),(0,.34,.23),.045,.045,NOYER,BOIS,12)

def etabli(d,x,z,y,a):
    m=d.lot('EtabliMaquettesBarques','Mobilier')
    with place(d,m,x,z,y,2.50,1.20,.95,a):
        for u in (-1.01,1.01):
            m.taille_douce((u,.35,0),(.23,.70,.99),NOYER,BOIS,coupe=.047)
            m.poutre((u,.18,-.43),(u,.61,.43),.075,PIN,BOIS)
        m.taille_douce((0,.84,0),(2.50,.17,1.2),PIN,BOIS,coupe=.046)
        with m.repere(-.55,.93,0,pi/2):barque(m,0)
        with m.repere(.64,.93,-.21,pi/2):mini_roue(m)
        for i in range(4):
            u=.45+i*.08;m.poutre((u,.94,.18),(u+.08,.945,.42),.016,NOYER,BOIS)
        m.bloc((1.01,.966,.25),(.30,.06,.24),LIN,ÉTOFFE)

def vitrine(d,x,z,y,a,w=2.44,v=0):
    m=d.lot('VitrineBarquesMiniatures','Mobilier')
    with place(d,m,x,z,y,w,.77,1.98,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.98,0),(.11,1.96,.68),NOYER,BOIS,coupe=.023)
        for yy in (.16,.97,1.94):m.taille_douce((0,yy,0),(w,.11,.77),PIN,BOIS,coupe=.023)
        for yy in (.218,1.028):
            with m.repere(0,yy,0,pi/2):barque(m,(v+int(yy>.5))%3)
            for u in (-w*.35,w*.35):m.fut((u,yy,0),(u,yy+.075,0),.09,.11,TERRE,ÉMAIL,16)

def buffet(d,x,z,y,a,w=1.74,v=0):
    m=d.lot('BahutVoilesPliees','Mobilier')
    with place(d,m,x,z,y,w,.64,.98,a):
        m.taille_douce((0,.46,0),(w-.06,.82,.59),PIN,BOIS,coupe=.045)
        m.taille_douce((0,.93,0),(w,.13,.64),NOYER,BOIS,coupe=.037)
        for u in (-w*.25,w*.25):
            m.taille_douce((u,.46,.307),(w*.43,.69,.048),NUIT if v==0 else OLIVE,BOIS,coupe=.029)
            m.boule((u,.46,.34),(.047,.046,.032),CUIVRE,LAITON,14,7)
        if v==0:
            for yy,w1 in ((1.02,.37),(1.095,.32)):
                m.taille_douce((-.30,yy,0),(w1,.07,.29),LIN,ÉTOFFE,coupe=.026)
            m.taille_douce((.30,1.04,0),(.28,.11,.23),TERRE,BOIS,coupe=.02)
        elif v==1:
            m.fut((-.31,1.0,0),(-.31,1.15,0),.11,.13,NUIT,ÉMAIL,16);m.bloc((.28,1.05,0),(.33,.10,.26),LIN,BOIS)
        else:
            m.bloc((-.24,1.05,0),(.35,.10,.24),LIN,BOIS);m.bloc((-.25,1.12,0),(.30,.05,.22),TERRE,BOIS)
            m.boule((.26,1.14,0),(.09,.13,.095),OLIVE,ÉMAIL,16,8)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancDosCourbeBarques','Mobilier')
    with place(d,m,x,z,y,w,.64,.89,a):
        for u in (-w*.42,w*.42):m.taille_douce((u,.22,0),(.21,.42,.55),NOYER,BOIS,coupe=.032)
        m.taille_douce((0,.47,0),(w,.16,.64),PIN,BOIS,coupe=.043)
        m.taille_douce((0,.58,.03),(w-.11,.083,.50),NUIT if v==0 else LIN,ÉTOFFE,coupe=.03)
        for u in (-w*.4,w*.4):m.poutre((u,.54,-.23),(u,.88,-.28),.061,NOYER,BOIS)
        m.courbe([(u,.79+.10*(1-(abs(u)/(w*.47))**2),-.28) for u in (-w*.47,-w*.31,0,w*.31,w*.47)],.062,NOYER,BOIS,10)

def repas(d,x,z,y):
    m=d.lot('TableRepasBarques','Mobilier')
    with place(d,m,x,z,y,2.43,1.15,.84,0):
        for u in (-.99,.99):m.taille_douce((u,.34,0),(.20,.68,.94),NOYER,BOIS,coupe=.04)
        m.taille_douce((0,.77,0),(2.43,.14,1.15),PIN,BOIS,coupe=.04)
        for u in (-.66,.66):
            for t in (-.32,.32):
                m.fut((u,.846,t),(u,.88,t),.14,.15,LIN,ÉMAIL,16);m.fut((u+.22,.847,t),(u+.22,.99,t),.057,.06,NUIT,ÉMAIL,14)
        m.boule((0,.94,0),(.17,.09,.13),OCRE,BOIS,18,8)

def lit(d,x,z,y,a,v):
    w,l=(1.74,2.10) if v==0 else (1.19,1.95)
    m=d.lot('CouchesBarques','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04)
        m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.044)
        m.taille_douce((0,.72,l*.18),(w-.14,.07,l*.65),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.028)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.22),LIN,ÉTOFFE,18,8)
        if v==0:
            m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
            m.courbe([(u,.96+.06*(1-(abs(u)/(w*.36))**2),-l*.44+.046) for u in (-w*.36,-w*.18,0,w*.18,w*.36)],.022,LIN,BOIS,8)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)

def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('CadresFlotsMiniatures','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for t in (-h*.25,0,h*.25):m.courbe([((i/8-.5)*w*.78,t+.035*sin(i*pi/2),.025) for i in range(9)],.012,NUIT if v%2 else TERRE,BOIS,8)
        m.face([(-w*.1,.01,.044),(w*.13,.01,.044),(0,h*.24,.044)],OLIVE,ÉTOFFE)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisOndesBarques','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):m.courbe([((i/12-.5)*w*.76,.039,t+.05*sin(i*pi/2)) for i in range(13)],.014,LIN,ÉTOFFE,8)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des barques miniatures, E00137",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Barques miniatures",superpose=True,largeur_entree=1.0,largeur_sortie=.96,portee=2.89,accueil=2.06,orientation_accueil=1.48,
        axe=[[0,0],[0,-2.06],[0,-4.75]],eclairage={"fond":"d1e2df","ambiant":"e1e9e3","energie":.46,"brume":"d2dedc","densite":.0024,"lueur":.33})
    architecture(d)
    etabli(d,-5.58,-2.65,0,0);banc(d,-5.58,-1.06,0,pi,2.1,0);vitrine(d,-6.76,-4.97,0,-pi/2,1.98,1);buffet(d,-6.76,-7.42,0,-pi/2,1.7,0)
    repas(d,5.55,-2.66,0);banc(d,5.55,-1.06,0,pi,2.15,0);banc(d,5.55,-4.11,0,0,2.10,1);vitrine(d,6.76,-6.35,0,pi/2,2.10,0)
    panneau(d,-1.94,2.10,-.30,pi,.64,.65,0);panneau(d,1.94,2.10,-.30,pi,.64,.65,1)
    panneau(d,-7.38,2.09,-D/2,-pi/2,.83,.68,2);panneau(d,7.38,2.09,-D/2,pi/2,.83,.69,1)
    panneau(d,0,2.02,-D+.33,0,1.2,.77,0);tapis(d,0,-2.42,0,2.42,3.04,0);tapis(d,5.55,-2.65,0,2.95,2.66,1)
    lit(d,-5.53,-1.78,H,pi,0);buffet(d,-3.78,-.94,H,pi,1.36,2)
    lit(d,5.50,-1.77,H,pi,1);buffet(d,3.75,-.94,H,pi,1.36,1);banc(d,0,-.96,H,pi,1.91,1)
    buffet(d,-6.76,-5.1,H,-pi/2,1.99,0);banc(d,6.76,-5.1,H,pi/2,1.9,0)
    panneau(d,-1.94,H+1.91,-.30,pi,.64,.65,1);panneau(d,1.94,H+1.91,-.30,pi,.64,.65,2)
    panneau(d,-7.38,H+1.9,-D/2,-pi/2,.83,.68,0);panneau(d,7.38,H+1.9,-D/2,pi/2,.83,.69,2)
    for i in (-1,0,1):panneau(d,i*W*.25,H+1.90,-D+.33,0,.93,.74,i+1)
    tapis(d,0,-2.11,H,2.22,2.44,2)
    vitrine(d,-5.45,-.94,U,pi,2.45,0);banc(d,-5.45,-3.05,U,0,1.82,1);lit(d,5.47,-1.76,U,pi,2);buffet(d,3.75,-.94,U,pi,1.35,0)
    banc(d,0,-.96,U,pi,1.89,0);vitrine(d,-5.42,-9.16,U,0,2.40,2);buffet(d,0,-9.16,U,0,2.28,1);vitrine(d,5.46,-9.16,U,0,2.37,1)
    panneau(d,-1.94,U+1.91,-.30,pi,.64,.65,2);panneau(d,1.94,U+1.91,-.30,pi,.64,.65,0)
    panneau(d,-7.38,U+1.9,-D/2,-pi/2,.83,.68,1);panneau(d,7.38,U+1.9,-D/2,pi/2,.83,.69,2)
    for i in (-1,0,1):panneau(d,i*W*.25,U+1.9,-D+.33,0,.93,.74,i+1)
    tapis(d,0,-2.10,U,2.20,2.45,1);tapis(d,0,-7.88,U,3.32,1.22,0)
    for x,z,p,t,r,e in [(0,-2.52,H,"e6efe6",5.0,1.73),(-5.4,-2.66,H,"e4ece7",4.8,1.75),(5.4,-2.66,H,"f6e1ba",4.8,1.72),(-5.4,-6.5,H,"e8eadc",4.6,1.52),(5.4,-6.5,H,"f6e0bf",4.6,1.52),
        (-5.35,-2,U,"f4e3ba",4.7,1.63),(0,-2,U,"e1e9e5",4.6,1.57),(5.35,-2.05,U,"f4ddb3",4.7,1.63),(-5.35,-6.5,U,"f4dfb5",4.3,1.44),(5.35,-6.5,U,"e9e9d8",4.4,1.45),
        (-5.35,-2.05,U+H2,"e8ead7",4.7,1.65),(0,-2,U+H2,"f4e1b9",4.6,1.58),(5.35,-2.05,U+H2,"f4ddb2",4.7,1.60),(-5.35,-8.4,U+H2,"e4e9e1",4.4,1.45),(0,-8.4,U+H2,"eee7c6",4.5,1.47),(5.35,-8.4,U+H2,"f4dbaf",4.4,1.44)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.06,0),("Etabli",3.90*-1,-2.65,0),("Vitrine",-5.50,-4.97,0),("Repas",3.87,-2.66,0),("Voiles",5.55,-6.35,0),("Pied de volée",-5.05,ZA,0),("Palier",5.15,ZA,H),("Galerie",5.15,ZB,H),("Parents",-4.01,-1.80,H),("Enfant",4.01,-1.80,H),("Palier deux",-5.05,ZB,U),("Vitrine haute",-5.45,-2.0,U),("Invité",4.01,-1.80,U),("Maquettes réserve",-5.42,-8.25,U),("Voiles hautes",5.46,-8.25,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.06,0,-5.58,1.27,-2.65,74),("etabli",-3.90,-2.65,0,-5.58,1.25,-2.65,73),("vitrine",-5.50,-4.97,0,-6.76,1.25,-4.97,73),("repas",3.87,-2.66,0,5.55,1.07,-2.66,73),("voiles",5.55,-6.35,0,6.76,1.25,-6.35,73),("montee",-5.05,ZA,0,0,1.80,ZA,73),
        ("palier",5.15,ZA,H,5.15,H+1.30,-3.4,73),("parents",-4.01,-1.80,H,-5.53,H+1.08,-1.78,73),("enfant",4.01,-1.80,H,5.50,H+1.08,-1.77,73),("montee2",5.15,ZB,H,0,H+1.69,ZB,75),
        ("vitrine-haute",-5.45,-2,U,-5.45,U+1.25,-.94,73),("invite",4.01,-1.80,U,5.47,U+1.08,-1.76,73),("maquettes",-5.42,-8.25,U,-5.42,U+1.25,-9.41,73),("voiles-hautes",5.46,-8.25,U,5.46,U+1.25,-9.41,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.06],[3.87,-2.66],[3.87,-5.43],[5.55,-5.43],[5.55,-6.35],[5.15,-7.28],[0,-7.28],[-3.9,-5.43],[-3.9,-2.65],[-3.9,-5.43],[-5.5,-4.97],[-5.05,-7.28],[-5.05,ZA],[A,ZA,0],[B,ZA,H],[5.15,ZA,H],[5.15,ZB,H],[5.15,-4.22,H],[4.01,-1.80,H],[0,-1.80,H],[-4.01,-1.80,H],[0,-1.80,H],[4.01,-1.80,H],[5.15,-4.22,H],[5.15,ZB,H],[B,ZB,H],[A,ZB,U],[-5.05,ZB,U],[-5.05,-4.10,U],[-3.75,-4.10,U],[-3.75,-2.0,U],[-5.45,-2.0,U],[0,-1.80,U],[4.01,-1.80,U],[0,-1.80,U],[-3.75,-2.0,U],[-3.75,-4.10,U],[-5.05,-4.10,U],[-5.05,ZB,U],[-5.05,-8.25,U],[-5.42,-8.25,U],[-5.05,-8.25,U],[5.46,-8.25,U],[-5.05,-8.25,U],[-5.05,ZB,U],[A,ZB,U],[B,ZB,H],[5.15,ZB,H],[5.15,ZA,H],[B,ZA,H],[A,ZA,0],[-5.05,ZA],[-5.05,-7.28],[0,-7.28],[0,-2.06]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00137");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
