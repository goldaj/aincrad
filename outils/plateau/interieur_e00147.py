"""E00147 - Maison des faïences ravaudées, invention non canonique."""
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
KEY="e00147";ID=100147;SCENE="E00147";NOM="Maison des faïences ravaudées"
W,D=12.822044384,10.063448119;H,H2=3.922957070,3.264756887
ANCHOR=(3427.877535706,1273.916319580);NORMAL=(-.374121090,.927379863)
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
    typ="clos" if (i+4+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresRavaudages","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-3.10;B=3.10;ZA=-8.55;ZB=-5.35;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="5b6969";OCRE="d0ab71";OLIVE="829b84";LIN="ede4c9";NOYER="745446";PIN="c6ad8a";SABLE="e4dfd0";TERRE="b07b70";CUIVRE="d8b15d"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,1.741455547,2.878444818,ferme=True,modele="Ravaudages",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NOYER if n==0 else OLIVE,lambris=.86 if n==0 else .64,ep=.19)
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
        for xw in (-2.15,2.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveRavaudages{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseAssemblagesFictifs","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+4.4,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-4.4,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def vase_mendu(m,v=0):
    ton=(LIN,OLIVE,TERRE)[v%3]
    profil(m,0,0,0,[(0,.077),(.035,.12),(.15,.16),(.27,.12),(.34,.08),(.39,.085)],ton,ÉMAIL,n=20)
    m.fut((0,.388,0),(0,.401,0),.09,.092,NOYER,ÉMAIL,20)
    # Traits dorés fictifs en surface, sans procéder à une réparation réelle.
    a=.6+v*.74
    m.courbe([(.12*cos(a),.04,.12*sin(a)),(.162*cos(a+.1),.15,.162*sin(a+.1)),(.132*cos(a-.34),.24,.132*sin(a-.34)),(.087*cos(a-.46),.36,.087*sin(a-.46))],.012,CUIVRE,BOIS,8)
    m.courbe([(.162*cos(a+.1),.15,.162*sin(a+.1)),(.148*cos(a+.50),.20,.148*sin(a+.50)),(.126*cos(a+.74),.265,.126*sin(a+.74))],.010,CUIVRE,BOIS,8)

def bol_mendu(m,v=0):
    ton=(OLIVE,LIN,TERRE)[v%3]
    profil(m,0,0,0,[(0,.086),(.025,.12),(.10,.19),(.17,.205)],ton,ÉMAIL,n=20)
    m.fut((0,.167,0),(0,.18,0),.205,.207,NOYER,ÉMAIL,20)
    a=.6+v*.8
    m.courbe([(.12*cos(a),.03,.12*sin(a)),(.18*cos(a+.26),.086,.18*sin(a+.26)),(.208*cos(a-.12),.16,.208*sin(a-.12))],.010,CUIVRE,BOIS,8)

def table_reparation(d,x,z,y,a):
    m=d.lot('TableFragmentsVaisselles','Mobilier')
    with place(d,m,x,z,y,2.16,1.05,.94,a):
        for u in (-.87,.87):m.taille_douce((u,.36,0),(.20,.72,.90),NOYER,BOIS,coupe=.042)
        m.taille_douce((0,.83,0),(2.16,.16,1.05),PIN,BOIS,coupe=.045)
        with m.repere(-.63,.911,-.11):vase_mendu(m,1)
        with m.repere(.50,.911,-.08):bol_mendu(m,2)
        m.taille_douce((-.04,.927,.14),(.61,.034,.36),NUIT,ÉTOFFE,coupe=.024)
        for i in range(5):
            u=(i-2)*.102;zz=.11+.06*sin(i)
            m.face([(u-.04,.951,zz-.025),(u+.041,.951,zz-.04),(u+.032,.951,zz+.038),(u-.034,.951,zz+.029)],(LIN,OLIVE,TERRE)[i%3],ÉMAIL)
        m.poutre((.4,.92,.17),(.69,1.00,.31),.015,NOYER,BOIS)

def etagere(d,x,z,y,a,w=1.92,v=0):
    m=d.lot('EtagereVaisselleMendue','Mobilier')
    with place(d,m,x,z,y,w,.67,1.92,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.96,0),(.11,1.92,.62),NOYER,BOIS,coupe=.024)
        for yy in (.16,.73,1.29,1.88):m.taille_douce((0,yy,0),(w,.11,.67),PIN,BOIS,coupe=.025)
    for i in range(3):
        for j,yy in enumerate((.216,.786,1.346)):
            u=(i-1)*w*.27;xx=x+u*cos(a);zz=z+u*sin(a)
            var=(i+j+v)%3
            if j%2:d.serie('BolMendu'+str(var),(xx,y+yy,zz),a,bol_mendu,var)
            else:d.serie('VaseMendu'+str(var),(xx,y+yy,zz),a,vase_mendu,var)

def buffet(d,x,z,y,a,w=1.48,v=0):
    m=d.lot('BuffetFragments','Mobilier')
    with place(d,m,x,z,y,w,.63,.96,a):
        m.taille_douce((0,.44,0),(w-.06,.82,.59),PIN,BOIS,coupe=.045);m.taille_douce((0,.92,0),(w,.12,.63),NOYER,BOIS,coupe=.04)
        for u in (-w*.25,w*.25):
            m.taille_douce((u,.46,.305),(w*.43,.69,.048),NUIT if v==0 else OLIVE,BOIS,coupe=.03)
            m.boule((u,.46,.34),(.047,.046,.032),CUIVRE,LAITON,14,7)
        with m.repere(-w*.24,.981,0):bol_mendu(m,v)
        with m.repere(w*.24,.981,0):vase_mendu(m,(v+1)%3)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancRavaude','Mobilier')
    with place(d,m,x,z,y,w,.61,.86,a):
        for u in (-w*.42,w*.42):m.taille_douce((u,.22,0),(.19,.42,.53),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.47,0),(w,.16,.61),PIN,BOIS,coupe=.042);m.taille_douce((0,.58,.03),(w-.11,.083,.46),LIN if v==0 else OLIVE,ÉTOFFE,coupe=.031)
        for u in (-w*.4,w*.4):m.poutre((u,.54,-.22),(u,.89,-.27),.06,NOYER,BOIS)
        m.taille_douce((0,.85,-.26),(w-.11,.12,.085),NOYER,BOIS,coupe=.024)

def repas(d,x,z,y):
    m=d.lot('TableVaisselleFamille','Mobilier')
    with place(d,m,x,z,y,1.95,1.01,.84,0):
        for u in (-.77,.77):m.taille_douce((u,.34,0),(.18,.68,.84),NOYER,BOIS,coupe=.04)
        m.taille_douce((0,.77,0),(1.95,.14,1.01),PIN,BOIS,coupe=.04)
        for u in (-.57,.57):
            for t in (-.27,.27):m.fut((u,.847,t),(u,.88,t),.12,.13,LIN,ÉMAIL,16)
        with m.repere(0,.847,0):bol_mendu(m,1)

def lit(d,x,z,y,a,v):
    w,l=(1.61,2.0) if v==0 else (1.13,1.94)
    m=d.lot('CouchesFaiencesRavaudees','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04);m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.04)
        m.taille_douce((0,.72,l*.18),(w-.14,.07,l*.65),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.028)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.22),LIN,ÉTOFFE,18,8)
        if v==0:m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)

def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('CadresAssemblagesFictifs','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for i in range(3):
            u=(i-1)*w*.21;m.face([(u-w*.1,-h*.23,.025),(u,h*.27,.025),(u+w*.1,-h*.12,.025),(u+w*.07,-h*.27,.025)],(NUIT,OLIVE,TERRE)[(i+v)%3],ÉTOFFE)
        m.courbe([(-w*.36,-h*.25,.029),(-w*.12,h*.02,.029),(w*.06,-h*.09,.029),(w*.32,h*.27,.029)],.012,CUIVRE,BOIS,8)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisFragmentsFictifs','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.1,.039,t-.09),(u+.1,.039,t-.09),(u,.039,t+.11)],OCRE,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des faïences ravaudées, E00147",ANCHOR,NORMAL,ambiance="ferme",recul=2.06)
    d.plan.update(court="Faïences ravaudées",superpose=True,largeur_entree=.80,largeur_sortie=.76,portee=2.78,accueil=2.03,orientation_accueil=1.44,
        axe=[[0,0],[0,-2.03],[0,-4.75]],eclairage={"fond":"dfdfd1","ambiant":"e8e7d8","energie":.45,"brume":"d6d8cf","densite":.0024,"lueur":.33})
    architecture(d)
    table_reparation(d,-4.42,-2.65,0,0);banc(d,-4.42,-1.03,0,pi,1.82,1);etagere(d,-5.45,-5.04,0,-pi/2,1.72,1);buffet(d,-5.45,-7.42,0,-pi/2,1.59,0)
    repas(d,4.42,-2.65,0);banc(d,4.42,-1.03,0,pi,1.86,0);banc(d,4.42,-4.01,0,0,1.76,1);etagere(d,5.45,-6.20,0,pi/2,1.79,0)
    panneau(d,-1.60,2.1,-.30,pi,.48,.58,0);panneau(d,1.60,2.1,-.30,pi,.48,.58,1)
    panneau(d,-5.99,2.09,-D/2,-pi/2,.67,.68,2);panneau(d,5.99,2.09,-D/2,pi/2,.67,.68,1)
    panneau(d,0,2.0,-D+.33,0,1.03,.72,0);tapis(d,0,-2.42,0,1.92,2.88,0);tapis(d,4.42,-2.65,0,2.25,2.50,1)
    lit(d,-4.55,-1.77,H,pi,0);buffet(d,-3.25,-.94,H,pi,.96,2);lit(d,4.55,-1.77,H,pi,1);buffet(d,3.25,-.94,H,pi,.96,1);banc(d,0,-.96,H,pi,1.46,0)
    buffet(d,-5.45,-5.10,H,-pi/2,1.64,1);banc(d,5.45,-5.10,H,pi/2,1.61,1)
    panneau(d,-1.60,H+1.91,-.30,pi,.48,.58,1);panneau(d,1.60,H+1.91,-.30,pi,.48,.58,2)
    panneau(d,-5.99,H+1.91,-D/2,-pi/2,.67,.68,1);panneau(d,5.99,H+1.91,-D/2,pi/2,.67,.68,0)
    for i in (-1,0,1):panneau(d,i*W*.25,H+1.9,-D+.33,0,.81,.71,i+1)
    tapis(d,0,-2.1,H,1.88,2.42,2)
    etagere(d,-4.55,-.94,U,pi,1.93,2);banc(d,-5.45,-3.12,U,-pi/2,1.61,0);lit(d,4.55,-1.77,U,pi,2);buffet(d,3.25,-.94,U,pi,.96,0)
    banc(d,0,-.96,U,pi,1.47,1);etagere(d,-4.45,-9.18,U,0,1.89,0);buffet(d,0,-9.18,U,0,1.98,2);etagere(d,4.45,-9.18,U,0,1.90,1)
    panneau(d,-1.60,U+1.91,-.30,pi,.48,.58,2);panneau(d,1.60,U+1.91,-.30,pi,.48,.58,0)
    panneau(d,-5.99,U+1.91,-D/2,-pi/2,.67,.68,1);panneau(d,5.99,U+1.91,-D/2,pi/2,.67,.68,2)
    for i in (-1,0,1):panneau(d,i*W*.25,U+1.9,-D+.33,0,.81,.71,i+1)
    tapis(d,0,-2.10,U,1.88,2.42,1);tapis(d,0,-7.80,U,2.62,1.23,0)
    for x,z,p,t,r,e in [(0,-2.52,H,"f4e3bf",4.7,1.71),(-4.42,-2.65,H,"f2e7cb",4.6,1.75),(4.42,-2.65,H,"f4dfbb",4.6,1.69),(-4.42,-6.6,H,"f4dfb6",4.5,1.52),(4.42,-6.6,H,"e6e9d8",4.5,1.52),
        (-4.55,-2,U,"f4e3ba",4.5,1.63),(0,-2,U,"e9e8d8",4.5,1.57),(4.55,-2.05,U,"f4ddb3",4.5,1.63),(-4.55,-6.5,U,"f4dfb5",4.2,1.44),(4.55,-6.5,U,"e9e9d8",4.3,1.45),
        (-4.55,-2.05,U+H2,"e8ead7",4.4,1.65),(0,-2,U+H2,"f4e1b9",4.4,1.58),(4.55,-2.05,U+H2,"f4ddb2",4.4,1.60),(-4.55,-8.2,U+H2,"f4e1b6",4.3,1.45),(0,-8.2,U+H2,"eee7c6",4.4,1.47),(4.55,-8.2,U+H2,"f4dbaf",4.3,1.44)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.03,0),("Réparation",-2.85,-2.65,0),("Vaisselle",-4.25,-5.04,0),("Repas",2.98,-2.65,0),("Vaisselle familiale",4.25,-6.20,0),("Pied de volée",-4.12,ZA,0),("Palier",4.12,ZA,H),("Galerie",4.12,ZB,H),("Parents",-3.18,-1.8,H),("Enfant",3.18,-1.8,H),("Palier deux",-4.12,ZB,U),("Vaisselle haute",-4.55,-2.05,U),("Invité",3.18,-1.8,U),("Réserve ouest",-4.45,-8.05,U),("Réserve est",4.45,-8.05,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.03,0,-4.42,1.19,-2.65,74),("reparation",-2.85,-2.65,0,-4.42,1.15,-2.65,73),("vaisselle",-4.25,-5.04,0,-5.45,1.25,-5.04,73),("repas",2.98,-2.65,0,4.42,1.07,-2.65,73),("reserve",4.25,-6.20,0,5.45,1.25,-6.20,73),("montee",-4.12,ZA,0,0,1.80,ZA,73),
        ("palier",4.12,ZA,H,4.12,H+1.3,-3.4,73),("parents",-3.18,-1.8,H,-4.55,H+1.08,-1.77,73),("enfant",3.18,-1.8,H,4.55,H+1.08,-1.77,73),("montee2",4.12,ZB,H,0,H+1.69,ZB,75),
        ("vaisselle-haute",-4.55,-2.05,U,-4.55,U+1.25,-.94,73),("invite",3.18,-1.8,U,4.55,U+1.08,-1.77,73),("reserve-ouest",-4.45,-8.05,U,-4.45,U+1.25,-9.18,73),("reserve-est",4.45,-8.05,U,4.45,U+1.25,-9.18,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.03],[2.98,-2.65],[2.98,-5.2],[4.25,-5.2],[4.25,-6.2],[4.12,-7.4],[0,-7.4],[-2.85,-5.2],[-2.85,-2.65],[-2.85,-5.2],[-4.25,-5.04],[-4.12,-7.4],[-4.12,ZA],[A,ZA,0],[B,ZA,H],[4.12,ZA,H],[4.12,ZB,H],[4.12,-3.98,H],[3.18,-1.8,H],[0,-1.8,H],[-3.18,-1.8,H],[0,-1.8,H],[3.18,-1.8,H],[4.12,-3.98,H],[4.12,ZB,H],[B,ZB,H],[A,ZB,U],[-4.12,ZB,U],[-4.12,-3.98,U],[-3.18,-3.98,U],[-3.18,-2.05,U],[-4.55,-2.05,U],[0,-1.8,U],[3.18,-1.8,U],[0,-1.8,U],[-3.18,-2.05,U],[-3.18,-3.98,U],[-4.12,-3.98,U],[-4.12,ZB,U],[-4.12,-8.05,U],[-4.45,-8.05,U],[-4.12,-8.05,U],[4.45,-8.05,U],[-4.12,-8.05,U],[-4.12,ZB,U],[A,ZB,U],[B,ZB,H],[4.12,ZB,H],[4.12,ZA,H],[B,ZA,H],[A,ZA,0],[-4.12,ZA],[-4.12,-7.4],[0,-7.4],[0,-2.03]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00147");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
