"""E00152 - Maison des lettres d’or, invention non canonique."""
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
KEY="e00152";ID=100152;SCENE="E00152";NOM="Maison des lettres d’or"
W,D=19.080534056,8.315585899;H,H2=4.471284628,3.631678034
ANCHOR=(2768.755447845,1267.560391541);NORMAL=(.359671116,-.933079144)
ETAGES=(0,H)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="466855";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="83603f";FERNOIR="44413f";PIERRE="c7b49e"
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
    sx,sz,sy=W/16.64,D/10.24,H/3.829
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+16+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and (cote in (0,1,3) or n>0):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          MAUVE if n==0 else TERRE)
VERT="778ba4";OR="c9a76b";LIN="f0dfc7";NOYER="67463d";IVOIRE="e8d8c6";TERRE="bd7373";A=-4.4;B=4.8;ZA=-7.02;E=.89
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.591466765,3.201948929,ferme=True,modele="Couvertures",couleur=VERT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=VERT if n==0 else NOYER,lambris=1.19 if n==0 else .89,ep=.19)
    sol(d,X0,-4,Z1,Z0,teintes=("b19b7b","ab8d6a","bd9d79","c8a47a"))
    sol(d,-4,4,Z1,Z0,teintes=("d0bc93","c7b38c","bea17e","ceb595"),mat=GRÈS,module=(.60,.55))
    sol(d,4,X1,Z1,Z0,teintes=("b19b7b","ab8d6a","bd9d79","c8a47a"))
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):
        sol(d,x0,x1,z0,z1,y=H,teintes=("ac875f","ae916a","bb9d76","bc9f77"))
    m=d.lot("BalustresCourtepointesLaiton","Charpente")
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.58,H,n=23,ouvert=False,retour=None,couleur=VERT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.90,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.78,aisseliers=False)
    for n,y in enumerate(ETAGES):
        if n==0:continue
        ht=H if n==0 else H2
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,ht-.22,y=y,a=pi/2,cloison=True,ep=.18,bois=NOYER,lambris=1.06 if n==0 else .80,
                baies=[huis(-.03,1.74,2.58 if n==0 else 2.45,modele=f"AlcoveCourtepointes{n}{int(xw>0)}")])
    m=d.lot("CartouchesEscalierCourtepointes","Ornement")
    for k in range(5):
        x=A+1.6+k*1.35;t=(x-A)/(B-A);yy=.24+H*t*.34
        m.taille_douce((x,yy,ZA+.888),(.81,.39,.04),VERT,BOIS,coupe=.021)
        m.face([(x-.22,yy,ZA+.915),(x,yy+.13,ZA+.915),(x+.22,yy,ZA+.915),(x,yy-.13,ZA+.915)],OR,BOIS)
SAUGE="879e83";BERRY="9f5367";BLEU="526e98";OCRE="d3ab64";PIN="c3a176"
TONS=(BERRY,BLEU,SAUGE,OCRE,LIN)
def motif_patch(m,w,l,y,v=0):
    m.bloc((0,y,0),(w,.045,l),LIN,ÉTOFFE)
    n=5;k=4
    for i in range(n):
        for j in range(k):
            x=(i+.5-n/2)*w/n;z=(j+.5-k/2)*l/k;dx=w/n*.48;dz=l/k*.48
            m.face([(x-dx,y+.025,z-dz),(x+dx,y+.025,z-dz),(x+dx,y+.025,z+dz),(x-dx,y+.025,z+dz)],TONS[(i+2*j+v)%5],ÉTOFFE)
            m.face([(x-dx,y+.026,z+dz),(x+dx,y+.026,z-dz),(x+dx,y+.026,z+dz)],TONS[(i+j+v+2)%5],ÉTOFFE)
    for i in (-1,1):m.bloc((i*w*.48,y+.030,0),(.026,.013,l),NOYER,ÉTOFFE)

def quilting(d,x,z,y,a):
    m=d.lot('CadreCourtepointeMaison','Mobilier')
    with place(d,m,x,z,y,2.50,1.56,1.13,a):
        for u in (-1.02,1.02):
            m.taille_douce((u,.13,0),(.25,.26,1.30),NOYER,BOIS,coupe=.047)
            m.poutre((u,.23,-.52),(u,.93,.49),.088,PIN,BOIS)
            m.poutre((u,.23,.52),(u,.93,-.49),.088,PIN,BOIS)
        for t in (-.70,.70):m.taille_douce((0,.96,t),(2.50,.12,.16),NOYER,BOIS,coupe=.029)
        for u in (-1.15,1.15):m.taille_douce((u,.96,0),(.15,.12,1.40),NOYER,BOIS,coupe=.029)
        motif_patch(m,2.14,1.26,.98,0)
        for u in (-.67,.67):m.fut((u,1.02,.58),(u,1.12,.58),.075,.075,OCRE,BOIS,14)

def coffre(d,x,z,y,a,w=1.99,v=0):
    m=d.lot('CoffresSouvenirsLinge','Mobilier')
    with place(d,m,x,z,y,w,.71,.86,a):
        m.taille_douce((0,.37,0),(w,.62,.68),NOYER,BOIS,coupe=.057)
        m.taille_douce((0,.74,0),(w+.035,.18,.71),VERT if v==0 else SAUGE,BOIS,coupe=.053)
        for u in (-w*.31,w*.31):
            m.bloc((u,.74,0),(.109,.185,.72),OR,BOIS);m.bloc((u,.39,.353),(.109,.46,.025),OR,BOIS)
        m.boule((0,.58,.36),(.055,.058,.032),OR,LAITON,14,7)
        for i in range(2):
            u=(i-.5)*w*.40;m.taille_douce((u,.89,.02),(w*.34,.075,.49),TONS[(i+v)%5],ÉTOFFE,coupe=.033)
            for k in (-1,1):m.bloc((u+k*w*.12,.934,.02),(.023,.011,.44),LIN,ÉTOFFE)

def rayonnage(d,x,z,y,a,w=2.4,v=0):
    m=d.lot('RayonnageCouponsMaison','Mobilier')
    with place(d,m,x,z,y,w,.68,1.90,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.94,0),(.12,1.88,.62),NOYER,BOIS,coupe=.023)
        for yy in (.16,.73,1.29,1.88):m.taille_douce((0,yy,0),(w,.11,.68),PIN,BOIS,coupe=.025)
        for yy in (.216,.786,1.346):
            for i in range(3):
                u=(i-1)*w*.28
                for j in range(3):
                    m.taille_douce((u,yy+.045+j*.082,0),(w*.23-.035*j,.078,.49-.03*j),TONS[(v+i+j)%5],ÉTOFFE,coupe=.027)
                    m.bloc((u,yy+.085+j*.082,.20),(.13,.009,.08),LIN,ÉTOFFE)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancCoussinsSouvenirs','Mobilier')
    with place(d,m,x,z,y,w,.70,.90,a):
        for u in (-w*.42,w*.42):m.taille_douce((u,.23,0),(.19,.46,.58),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.48,0),(w,.16,.70),PIN,BOIS,coupe=.044)
        for i in range(3):
            u=(i-1)*w*.30;m.taille_douce((u,.59,.04),(w*.29,.10,.53),TONS[(i+v)%5],ÉTOFFE,coupe=.038)
            m.face([(u-.045,.644,-.03),(u,.644,-.10),(u+.045,.644,-.03),(u,.644,.04)],LIN,ÉTOFFE)
        for u in (-w*.4,w*.4):m.poutre((u,.55,-.26),(u,.94,-.30),.071,NOYER,BOIS)
        m.taille_douce((0,.89,-.29),(w-.13,.15,.09),NOYER,BOIS,coupe=.031)

def repas(d,x,z,y):
    m=d.lot('TableRepasCourtepointes','Mobilier')
    with place(d,m,x,z,y,2.73,1.22,.84,0):
        for u in (-1.10,1.10):m.taille_douce((u,.34,0),(.21,.68,1.05),NOYER,BOIS,coupe=.044)
        m.taille_douce((0,.77,0),(2.73,.14,1.22),PIN,BOIS,coupe=.042)
        m.bloc((0,.849,0),(.48,.022,1.12),BERRY,ÉTOFFE)
        for u in (-.75,.75):
            for t in (-.35,.35):m.fut((u,.847,t),(u,.88,t),.14,.15,LIN,ÉMAIL,16);m.fut((u+.22,.847,t),(u+.22,.99,t),.057,.06,TERRE,ÉMAIL,14)
        m.boule((0,.94,0),(.17,.09,.13),OCRE,BOIS,18,8)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.15) if v==0 else (1.24,2.02)
    m=d.lot('LitsCourtepointesDistinctes','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04);m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.04)
        with m.repere(0,0,l*.18):motif_patch(m,w-.14,l*.65,.72,v)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.22),LIN,ÉTOFFE,18,8)
        if v==0:
            m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
            for u in (-w*.28,0,w*.28):m.face([(u-.045,.92,-l*.44+.046),(u,1.03,-l*.44+.046),(u+.045,.92,-l*.44+.046),(u,.82,-l*.44+.046)],LIN,BOIS)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)

def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('PanneauxCourtepointesMaison','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for i in range(3):
            for j in range(3):
                u=(i-1)*w*.26;t=(j-1)*h*.26
                m.face([(u-w*.10,t-h*.1,.025),(u+w*.1,t-h*.1,.025),(u+w*.1,t+h*.1,.025),(u-w*.1,t+h*.1,.025)],TONS[(v+i+j)%5],ÉTOFFE)
                m.face([(u-w*.10,t+h*.1,.026),(u+w*.1,t-h*.1,.026),(u+w*.1,t+h*.1,.026)],TONS[(v+i+2*j+2)%5],ÉTOFFE)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisCourtepointesMaison','Textiles')
    with m.repere(x,y+.008,z):motif_patch(m,w,l,.025,v)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des couvertures de souvenirs, E00152",ANCHOR,NORMAL,ambiance="ferme",recul=2.12)
    d.plan.update(court="Couvertures de souvenirs",superpose=True,largeur_entree=1.19,largeur_sortie=1.14,portee=3.0,accueil=2.10,orientation_accueil=1.48,
        axe=[[0,0],[0,-2.10],[0,-4.75]],eclairage={"fond":"dfd4d7","ambiant":"e9e0db","energie":.46,"brume":"d8d1d1","densite":.0024,"lueur":.34})
    architecture(d)
    quilting(d,-6.55,-2.80,0,0);banc(d,-6.55,-1.04,0,pi,2.50,0);rayonnage(d,-8.35,-4.33,0,-pi/2,2.29,1);coffre(d,-7.42,-7.34,0,0,2.14,2)
    repas(d,6.65,-2.70,0);banc(d,6.65,-1.06,0,pi,2.50,0);banc(d,6.65,-4.21,0,0,2.36,1);rayonnage(d,8.35,-5.80,0,pi/2,2.10,0);coffre(d,6.95,-7.35,0,0,1.98,1)
    panneau(d,-2.37,2.25,-.30,pi,.78,.70,0);panneau(d,2.37,2.25,-.30,pi,.78,.70,1)
    panneau(d,-9.12,2.24,-D/2,-pi/2,.86,.75,2);panneau(d,9.12,2.24,-D/2,pi/2,.86,.75,0)
    for i in (-1,0,1):panneau(d,i*W*.25,2.18,-D+.33,0,1.08,.82,i+1)
    tapis(d,0,-2.5,0,2.65,3.04,1);tapis(d,-6.55,-2.8,0,3.34,2.77,0);tapis(d,6.65,-2.7,0,3.20,2.65,2)
    lit(d,-6.50,-1.80,H,pi,0);coffre(d,-4.57,-.95,H,pi,1.40,2);lit(d,6.50,-1.80,H,pi,1);coffre(d,4.57,-.95,H,pi,1.40,1)
    banc(d,0,-.96,H,pi,2.25,2);rayonnage(d,-8.35,-5.38,H,-pi/2,2.54,0);lit(d,-6.8,-6.50,H,0,2);rayonnage(d,8.35,-5.45,H,pi/2,2.53,1);coffre(d,7.88,-7.48,H,0,1.72,0)
    panneau(d,-2.37,H+2.10,-.30,pi,.78,.70,2);panneau(d,2.37,H+2.10,-.30,pi,.78,.70,0)
    panneau(d,-9.12,H+2.12,-D/2,-pi/2,.86,.75,1);panneau(d,9.12,H+2.12,-D/2,pi/2,.86,.75,2)
    for i in (-1,0,1):panneau(d,i*W*.25,H+2.10,-D+.33,0,1.08,.82,i+1)
    tapis(d,0,-2.10,H,2.56,2.45,0);tapis(d,-6.70,-3.80,H,2.40,1.08,1);tapis(d,6.70,-3.80,H,2.40,1.08,2)
    for x,z,p,t,r,e in [(0,-2.52,H,"f4e1b5",5.0,1.73),(-6.43,-2.7,H,"f4dccc",4.8,1.76),(6.45,-2.7,H,"f5dfb9",4.8,1.72),(-6.5,-5.4,H,"f5dfb1",4.5,1.52),(6.5,-5.4,H,"e6e9d8",4.5,1.52),
        (-6.45,-2,H+H2,"f4e3ba",4.7,1.63),(0,-2,H+H2,"e9e8d8",4.6,1.57),(6.45,-2.05,H+H2,"f4ddb3",4.7,1.63),(-6.45,-5.8,H+H2,"f4dfb5",4.3,1.44),(6.45,-5.8,H+H2,"e9e9d8",4.4,1.45)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.10,0),("Courtepointe",-4.72,-2.8,0),("Coupons",-7.12,-4.33,0),("Repas",4.68,-2.70,0),("Linge",7.12,-5.80,0),("Pied de volée",-5.48,ZA,0),("Palier",5.87,ZA,H),("Parents",-4.83,-1.83,H),("Enfant",4.83,-1.83,H),("Chambre secondaire",-6.8,-4.97,H),("Coupons hauts",7.1,-5.45,H)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.10,0,-6.55,1.21,-2.80,74),("courtepointe",-4.72,-2.8,0,-6.55,1.12,-2.8,73),("coupons",-7.12,-4.33,0,-8.35,1.22,-4.33,73),("repas",4.68,-2.70,0,6.65,1.07,-2.7,73),("linge",7.12,-5.80,0,8.35,1.21,-5.8,73),("montee",-5.48,ZA,0,0,2.0,ZA,73),
        ("palier",5.87,ZA,H,5.87,H+1.3,-3.4,73),("parents",-4.83,-1.83,H,-6.5,H+1.08,-1.8,73),("enfant",4.83,-1.83,H,6.50,H+1.08,-1.8,73),("chambre-secondaire",-6.8,-4.97,H,-6.8,H+1.08,-6.5,73),("coupons-hauts",7.1,-5.45,H,8.35,H+1.24,-5.45,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.10],[4.68,-2.7],[4.68,-5.38],[7.12,-5.38],[7.12,-5.8],[5.87,-5.8],[5.87,-5.38],[0,-5.38],[-4.72,-4.63],[-4.72,-2.8],[-4.72,-4.63],[-7.12,-4.33],[-5.48,-5.55],[-5.48,ZA],[A,ZA,0],[B,ZA,H],[5.87,ZA,H],[5.87,-5.45,H],[7.1,-5.45,H],[5.87,-5.45,H],[4.83,-3.88,H],[4.83,-1.83,H],[0,-1.83,H],[-4.83,-1.83,H],[-4.83,-4.97,H],[-6.8,-4.97,H],[-4.83,-4.97,H],[-4.83,-1.83,H],[0,-1.83,H],[4.83,-1.83,H],[4.83,-3.88,H],[5.87,-5.45,H],[5.87,ZA,H],[B,ZA,H],[A,ZA,0],[-5.48,ZA],[-5.48,-5.55],[0,-5.55],[0,-2.10]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00152");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
