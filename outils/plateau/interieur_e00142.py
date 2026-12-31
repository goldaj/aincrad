"""E00142 - Maison des rubans de fête, invention non canonique."""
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
KEY="e00142";ID=100142;SCENE="E00142";NOM="Maison des rubans de fête"
W,D=18.664533420,7.715310305;H,H2=3.674167888,3.057709963
ANCHOR=(2311.097685547,1265.492757263);NORMAL=(.567125209,-.823631591)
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
    typ="clos" if (i+36+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresRubans","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-4.65;B=4.65;ZA=-6.46;ZB=-4.22;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="6d4777";OCRE="d7aa56";OLIVE="55918c";LIN="f0d7b9";NOYER="654530";PIN="c9a374";SABLE="e9d8c6";TERRE="bd5964";CUIVRE="d2a05a"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.534966678,2.695897337,ferme=True,modele="Rubans",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NUIT if n==0 else OLIVE,lambris=.74 if n==0 else .60,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=20,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=17,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveRubans{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseRubansFete","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-.95,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-8.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def anneau(m,r,ton):
    m.courbe([(r*cos(tau*j/36),r*sin(tau*j/36),0) for j in range(37)],.028,ton,BOIS,10)

def rack(d,x,z,y,a,w=2.65):
    m=d.lot('RatelierCerclesFete','Mobilier')
    with place(d,m,x,z,y,w,.73,1.98,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.98,0),(.14,1.96,.68),NOYER,BOIS,coupe=.03)
        for yy in (.16,1.77):m.taille_douce((0,yy,0),(w,.12,.73),PIN,BOIS,coupe=.026)
        for i in range(3):
            with m.repere((i-1)*w*.29,.94,.13):anneau(m,.37-.035*i,(TERRE,OCRE,OLIVE)[i])
            for k in (-1,1):m.poutre(((i-1)*w*.29+k*.20,.33,.09),((i-1)*w*.29+k*.20,.55,.09),.052,NOYER,BOIS)
        for i in range(5):
            u=(i-2)*w*.14;m.boule((u,.285,.10),(.10,.10,.10),(NUIT,TERRE,OCRE,OLIVE,LIN)[i],ÉTOFFE,20,10)

def costume(m,v):
    ton=(TERRE,NUIT,OLIVE)[v%3]
    m.taille_douce((0,.02,0),(.48,.08,.08),PIN,BOIS,coupe=.021)
    front=[(-.24,-.05,.03),(-.39,-.21,.12),(-.28,-.38,.14),(-.21,-.29,.16),(-.12,-.63,.19),(-.31,-.85,.19),(0,-.96,.22),(.29,-.85,.19),(.12,-.63,.19),(.22,-.29,.16),(.27,-.38,.14),(.39,-.21,.12),(.24,-.05,.03)]
    back=[(x,y,z-.12) for x,y,z in front]
    m.face(front,ton,ÉTOFFE);m.face(back,ton,ÉTOFFE)
    for i in range(len(front)-1):m.face([front[i],front[i+1],back[i+1],back[i]],ton,ÉTOFFE)
    m.face([front[0],back[0],back[-1],front[-1]],LIN,ÉTOFFE)
    for u in (-.11,.11):m.courbe([(u,-.12,.08),(u*.8,-.34,.16),(u*.5,-.59,.195)],.025,OCRE,ÉTOFFE,8)
    m.bloc((0,-.62,.204),(.26,.061,.025),LIN,ÉTOFFE)

def vestiaire(d,x,z,y,a,w=2.40):
    m=d.lot('PorteCostumesRubans','Mobilier')
    with place(d,m,x,z,y,w,.66,1.95,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.96,0),(.13,1.92,.60),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,1.88,0),(w,.12,.66),PIN,BOIS,coupe=.025)
        m.poutre((-w*.42,1.73,0),(w*.42,1.73,0),.052,NOYER,BOIS)
        for i in range(2):
            with m.repere((i-.5)*w*.42,1.72,.02):costume(m,i)
        m.taille_douce((0,.40,0),(w,.12,.66),PIN,BOIS,coupe=.024)
        for u in (-w*.27,w*.27):
            m.taille_douce((u,.15,.06),(.28,.14,.41),NOYER,BOIS,coupe=.043)
            m.bloc((u,.23,0),(.24,.09,.22),NUIT,ÉTOFFE)

def coffre(d,x,z,y,a,w=1.8,v=0):
    m=d.lot('CoffresRubansFete','Mobilier')
    with place(d,m,x,z,y,w,.68,.85,a):
        m.taille_douce((0,.37,0),(w,.62,.68),NOYER,BOIS,coupe=.06)
        m.taille_douce((0,.73,0),(w+.035,.18,.70),NUIT if v==0 else OLIVE if v==1 else TERRE,BOIS,coupe=.055)
        for u in (-w*.31,w*.31):
            m.bloc((u,.73,0),(.11,.185,.71),CUIVRE,BOIS);m.bloc((u,.39,.353),(.11,.46,.025),CUIVRE,BOIS)
        m.boule((0,.59,.36),(.055,.057,.032),CUIVRE,LAITON,14,7)
        m.taille_douce((-.30,.88,.05),(.39,.075,.28),LIN,ÉTOFFE,coupe=.025)
        for i in range(3):m.boule((.15+i*.13,.92,.05),(.056,.056,.056),(TERRE,OCRE,OLIVE)[i],ÉTOFFE,14,8)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancFeteDemiLune','Mobilier')
    with place(d,m,x,z,y,w,.69,.89,a):
        for u in (-w*.42,w*.42):m.taille_douce((u,.24,0),(.19,.46,.58),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.48,0),(w,.16,.69),PIN,BOIS,coupe=.043)
        m.taille_douce((0,.59,.036),(w-.11,.085,.53),TERRE if v==0 else OLIVE if v==1 else LIN,ÉTOFFE,coupe=.034)
        for u in (-w*.4,w*.4):m.poutre((u,.55,-.26),(u,.93,-.30),.071,NOYER,BOIS)
        m.courbe([(u,.79+.14*(1-(abs(u)/(w*.47))**2),-.30) for u in (-w*.47,-w*.31,0,w*.31,w*.47)],.062,NOYER,BOIS,10)

def repas(d,x,z,y):
    m=d.lot('TableFeteRepas','Mobilier')
    with place(d,m,x,z,y,2.77,1.22,.84,0):
        for u in (-1.12,1.12):m.taille_douce((u,.34,0),(.21,.68,1.05),NOYER,BOIS,coupe=.043)
        m.taille_douce((0,.77,0),(2.77,.14,1.22),PIN,BOIS,coupe=.04)
        m.bloc((0,.848,0),(.48,.022,1.12),NUIT,ÉTOFFE)
        for u in (-.76,.76):
            for t in (-.35,.35):m.fut((u,.847,t),(u,.88,t),.14,.15,LIN,ÉMAIL,16);m.fut((u+.22,.847,t),(u+.22,.99,t),.057,.06,TERRE,ÉMAIL,14)
        m.boule((0,.95,0),(.18,.10,.14),OCRE,ÉMAIL,18,8)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.15) if v==0 else (1.24,2.02)
    m=d.lot('CouchesFeteRubans','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.042);m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.043)
        m.taille_douce((0,.72,l*.18),(w-.14,.07,l*.65),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.027)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.22),LIN,ÉTOFFE,18,8)
        if v==0:
            m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
            for u in (-w*.28,0,w*.28):m.face([(u-.045,.92,-l*.44+.046),(u,1.03,-l*.44+.046),(u+.045,.92,-l*.44+.046),(u,.82,-l*.44+.046)],LIN,BOIS)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)

def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('FanionsRubansFete','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for i in range(3):
            u=(i-1)*w*.23;m.face([(u-w*.10,h*.27,.025),(u+w*.10,h*.27,.025),(u,-h*.23,.025)],(NUIT,OLIVE,TERRE)[(i+v)%3],ÉTOFFE)
        m.courbe([((i/12-.5)*w*.78,-h*.30+.025*sin(i*pi/2),.027) for i in range(13)],.013,OCRE,BOIS,8)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisRepetitionRubans','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.12,.039,t-.09),(u+.12,.039,t-.09),(u,.039,t+.11)],OCRE,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des rubans de fête, E00142",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Rubans de fête",superpose=True,largeur_entree=1.16,largeur_sortie=1.11,portee=2.98,accueil=2.08,orientation_accueil=1.50,
        axe=[[0,0],[0,-2.08],[0,-4.75]],eclairage={"fond":"dfd4d7","ambiant":"e9e0db","energie":.46,"brume":"d8d1d1","densite":.0024,"lueur":.34})
    architecture(d)
    rack(d,-8.22,-2.52,0,-pi/2,2.52);vestiaire(d,-6.12,-.93,0,pi,2.68)
    coffre(d,-8.22,-5.30,0,-pi/2,1.88,1);banc(d,-7.48,-6.70,0,0,1.42,2)
    repas(d,6.42,-2.68,0);banc(d,6.42,-1.06,0,pi,2.50,0);banc(d,6.42,-4.18,0,0,2.36,1)
    coffre(d,8.20,-5.80,0,pi/2,1.72,0);coffre(d,6.48,-6.82,0,0,2.0,2)
    panneau(d,-2.32,2.02,-.30,pi,.64,.65,0);panneau(d,2.32,2.02,-.30,pi,.64,.65,1)
    panneau(d,-8.93,2.01,-D/2,-pi/2,.83,.72,2);panneau(d,8.93,2.01,-D/2,pi/2,.83,.72,1)
    panneau(d,0,1.97,-D+.33,0,1.25,.78,0);tapis(d,0,-2.4,0,2.58,2.88,1);tapis(d,-5.82,-2.83,0,3.37,2.58,0);tapis(d,6.42,-2.68,0,3.31,2.64,2)
    lit(d,-6.46,-1.78,H,pi,0);coffre(d,-4.61,-.95,H,pi,1.45,2);lit(d,6.45,-1.77,H,pi,1);coffre(d,4.59,-.95,H,pi,1.44,1);banc(d,0,-.96,H,pi,2.20,2)
    panneau(d,-2.32,H+1.83,-.30,pi,.64,.65,1);panneau(d,2.32,H+1.83,-.30,pi,.64,.65,2)
    panneau(d,-8.93,H+1.83,-D/2,-pi/2,.83,.72,2);panneau(d,8.93,H+1.83,-D/2,pi/2,.83,.72,0)
    for i in (-1,0,1):panneau(d,i*W*.25,H+1.82,-D+.33,0,.94,.75,i+1)
    tapis(d,0,-2.10,H,2.56,2.38,0)
    vestiaire(d,-6.45,-.92,U,pi,2.72);banc(d,-8.22,-4.40,U,-pi/2,1.83,1);lit(d,6.45,-1.77,U,pi,2);coffre(d,4.59,-.95,U,pi,1.44,0)
    banc(d,0,-.96,U,pi,2.20,2);rack(d,-6.45,-6.67,U,0,2.48);coffre(d,0,-6.87,U,0,2.35,1);vestiaire(d,6.45,-6.67,U,0,2.62)
    panneau(d,-2.32,U+1.83,-.30,pi,.64,.65,2);panneau(d,2.32,U+1.83,-.30,pi,.64,.65,0)
    panneau(d,-8.93,U+1.83,-D/2,-pi/2,.83,.72,1);panneau(d,8.93,U+1.83,-D/2,pi/2,.83,.72,2)
    for i in (-1,0,1):panneau(d,i*W*.25,U+1.82,-D+.33,0,.94,.75,i+1)
    tapis(d,0,-1.96,U,2.56,2.35,1);tapis(d,0,-5.71,U,3.4,.74,2)
    for x,z,p,t,r,e in [(0,-2.52,H,"f4e1b5",5.0,1.73),(-6.43,-2.68,H,"f4dccc",4.8,1.76),(6.45,-2.68,H,"f5dfb9",4.8,1.72),(-6.5,-5.4,H,"f5dfb1",4.5,1.52),(6.5,-5.4,H,"e6e9d8",4.5,1.52),
        (-6.45,-2,U,"f4e3ba",4.7,1.63),(0,-2,U,"e9e8d8",4.6,1.57),(6.45,-2.05,U,"f4ddb3",4.7,1.63),(-6.45,-5.0,U,"f4dfb5",4.3,1.44),(6.45,-5.0,U,"e9e9d8",4.4,1.45),
        (-6.45,-2.05,U+H2,"e8ead7",4.7,1.65),(0,-2,U+H2,"f4e1b9",4.6,1.58),(6.45,-2.05,U+H2,"f4ddb2",4.7,1.60),(-6.45,-5.8,U+H2,"f4e1b6",4.4,1.45),(0,-5.8,U+H2,"eee7c6",4.5,1.47),(6.45,-5.8,U+H2,"f4dbaf",4.4,1.44)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.08,0),("Cercles",-6.92,-2.52,0),("Costumes",-6.12,-2.04,0),("Répétition",-4.75,-3.52,0),("Repas",4.47,-2.68,0),("Pied de volée",-5.73,ZA,0),("Palier",5.73,ZA,H),("Galerie",5.73,ZB,H),("Parents",-4.84,-1.83,H),("Enfant",4.84,-1.83,H),("Palier deux",-5.73,ZB,U),("Costumes hauts",-6.45,-2.04,U),("Invité",4.84,-1.83,U),("Cercles hauts",-6.45,-5.72,U),("Costumes réserve",6.45,-5.72,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,-8.22,1.18,-2.52,74),("cercles",-6.92,-2.52,0,-8.22,1.10,-2.52,73),("costumes",-6.12,-2.04,0,-6.12,1.20,-.93,73),("repetition",-4.75,-3.52,0,-7.3,1.12,-2.7,74),("repas",4.47,-2.68,0,6.42,1.07,-2.68,73),("montee",-5.73,ZA,0,0,1.80,ZA,73),
        ("palier",5.73,ZA,H,5.73,H+1.30,-3.4,73),("parents",-4.84,-1.83,H,-6.46,H+1.08,-1.78,73),("enfant",4.84,-1.83,H,6.45,H+1.08,-1.77,73),("montee2",5.73,ZB,H,0,H+1.69,ZB,75),
        ("costumes-hauts",-6.45,-2.04,U,-6.45,U+1.25,-.92,73),("invite",4.84,-1.83,U,6.45,U+1.08,-1.77,73),("cercles-hauts",-6.45,-5.72,U,-6.45,U+1.25,-6.87,73),("costumes-reserve",6.45,-5.72,U,6.45,U+1.25,-6.82,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[4.47,-2.68],[4.47,-5.15],[0,-5.15],[-4.75,-5.15],[-4.75,-3.52],[-6.12,-3.52],[-6.12,-2.04],[-6.92,-2.52],[-6.12,-3.52],[-5.73,-5.15],[-5.73,ZA],[A,ZA,0],[B,ZA,H],[5.73,ZA,H],[5.73,ZB,H],[5.73,-3.47,H],[4.84,-1.83,H],[0,-1.83,H],[-4.84,-1.83,H],[0,-1.83,H],[4.84,-1.83,H],[5.73,-3.47,H],[5.73,ZB,H],[B,ZB,H],[A,ZB,U],[-5.73,ZB,U],[-5.73,-2.72,U],[-4.76,-2.72,U],[-4.76,-2.04,U],[-6.45,-2.04,U],[0,-1.83,U],[4.84,-1.83,U],[0,-1.83,U],[-4.76,-2.04,U],[-4.76,-2.72,U],[-5.73,-2.72,U],[-5.73,ZB,U],[-5.73,-5.72,U],[-6.45,-5.72,U],[-5.73,-5.72,U],[6.45,-5.72,U],[-5.73,-5.72,U],[-5.73,ZB,U],[A,ZB,U],[B,ZB,H],[5.73,ZB,H],[5.73,ZA,H],[B,ZA,H],[A,ZA,0],[-5.73,ZA],[-5.73,-5.15],[0,-5.15],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00142");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
