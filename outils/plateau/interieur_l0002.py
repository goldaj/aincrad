"""L0002 — Logette des compagnons de halte, invention non canonique."""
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
from mobilier_interieur import cierge,vase
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="l0002";ID=300002;SCENE="L0002";NOM="Logette des compagnons de halte"
W,D=12.991978238,8.386825931;H,H2=4.296393925,3.513302120
ANCHOR=(3529.848377202,4440.910598098);NORMAL=(.963956131,-.266061230)
CX=-4.188130206
X0,X1=CX-W/2+.24,CX+W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e3ddcf";BLEUGRIS="6b7b76";VERT="92795c";BLOND="ceb37e";ERABLE="b9a286";BRUN="665044";OR="c9a767";LIN="e6dac4";FERNOIR="443f3d";PIERRE="cec9b8";MIROIR="b3c5ca"
PLANCHES=("bcad91","c6b89b","bbad94","c9bc9e","c0b29a")
DALLES=("c4c6bf","b4bdb8","d0d0c6","bfc5bf","cacfc4")
A=.04;B=-7.90;ZS=-6.95;ZT=-4.15;E=.89;U=H+H2
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"dae4dc",VITRE)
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
NUIT="587789";TERRE="b37358";OLIVE="8c9970";NOYER=BRUN;PIN=ERABLE;OCRE=BLOND;CUIVRE=OR

def tremie(d,y,z,depart,fin):
    p,q=min(depart,fin),max(depart,fin)
    sol(d,X0,X1,z+E,Z0,y=y,teintes=PLANCHES)
    sol(d,X0,p,z-E,z+E,y=y,teintes=PLANCHES);sol(d,q,X1,z-E,z+E,y=y,teintes=PLANCHES)
    sol(d,X0,X1,Z1,z-E,y=y,teintes=PLANCHES)
    m=d.lot('BalustresCompagnonsHalte','Charpente')
    for zz in (z-E,z+E):
        with m.repere((p+q)/2,y,zz):garde(m,q-p,haut=1.02,barre=BLEUGRIS,ornes=False)
        d.bloc(((p+q)/2,y+.49,zz),(q-p,.96,.095),plan=False)
    with m.repere(depart,y,z,pi/2):garde(m,2*E-.22,haut=1.02,barre=BLEUGRIS,ornes=False)
    d.bloc((depart,y+.49,z),(.11,.96,2*E),plan=False)
def architecture(d):
    sx,sy,sz=1.392793550,1.061100006,1.330397515
    xlo=CX-W/2+.12;xhi=CX+W/2-.12;a=-.10;b=-D+.12
    for n,y in ((0,0),(1,H),(2,U)):
        ht=H if n==0 else H2
        for cote in range(4):
            cols=(-3.007,0,3.007) if cote%2==0 else (-1.566,1.566)
            baies=[]
            for k,u in enumerate(cols):
                if cote==0 and n==0 and k==2:continue
                xx=-u*(sx if cote%2==0 else sz);wy=2.013*sy if n==0 else (2.31+n*3.287)*sy-y
                typ='journu' if n or cote in (0,1,3) else 'jour'
                baies.append(Baie(xx,1.235*(sx if cote%2==0 else sz),wy,1.59*sy,typ,f"{'Avant' if cote%2==0 else 'Pignon'}{n}{typ}",VERT))
            if cote==0 and n==0:baies.append(huis(CX,2.571096894,3.052784718,ferme=True,modele="CompagnonsHalte",couleur=VERT))
            ox,oz,largeur,angle=((CX,a,W-.24,pi),(xhi,(a+b)/2,D-.43,pi/2),(CX,b,W-.24,0),(xlo,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=VERT if n==0 else BLEUGRIS,lambris=.86 if n==0 else .70,ep=.18)
    sol(d,X0,-4.05,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.46,.51));sol(d,-4.05,X1,Z1,Z0,teintes=PLANCHES)
    tremie(d,H,ZS,A,B);escalier(d,A,B,ZS,1.57,H,n=23,ouvert=False,retour=None,couleur=VERT)
    tremie(d,U,ZT,B,A);escalier(d,B,A,ZT,1.57,U,bas=H,n=19,ouvert=False,retour=None,couleur=BLEUGRIS)
    poutres(d,X0,X1,ZS+E+.15,Z0,H-.30,fermer=False,ton=ERABLE,portee=1.64,aisseliers=True)
    poutres(d,X0,X1,ZT+E+.15,Z0,U-.30,fermer=False,ton=ERABLE,portee=1.64,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=ERABLE,portee=1.58,aisseliers=False)
    for y in (H,U):mur(d,-4.05,-1.62,2.90,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=BLEUGRIS,lambris=.70,baies=[huis(.13,1.70,2.30,modele="NuitHalte"+str(int(y==U)))])
    m=d.lot('FriseCompagnonsHalte','Ornement')
    for x,z,y,ht,dep,fin in [(x,ZS+.90,0,H,A,B) for x in (-1.22,-3.15,-5,-6.8)]+[(x,ZT+.90,H,H2,B,A) for x in (-1.55,-3,-5.7,-6.8)]:
        t=abs(x-dep)/abs(fin-dep);yy=y+.20+ht*t*.30
        m.taille_douce((x,yy,z),(.65,.34,.038),BLEUGRIS,BOIS,coupe=.022)
        for k in (-1,0,1):m.face([(x+k*.15-.04,yy,z+.022),(x+k*.15,yy+.075,z+.022),(x+k*.15+.04,yy,z+.022),(x+k*.15,yy-.075,z+.022)],BLOND,BOIS)
def besace(m,v):
    m.taille_douce((0,.24,0),(.52,.46,.32),TERRE if v==0 else OLIVE,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.43,.045),(.50,.13,.31),NOYER,BOIS,coupe=.034)
    for u in (-.16,.16):
        m.courbe([(u,.045,.155),(u,.24,.185),(u,.47,.14)],.021,NOYER,BOIS,8)
        m.bloc((u,.26,.185),(.066,.06,.025),OR,LAITON)
    m.courbe([(-.18,.44,0),(-.13,.61,0),(.13,.61,0),(.18,.44,0)],.027,NOYER,BOIS,8)

def rangement(d,x,z,y,a,w=2.2,v=0):
    m=d.lot('RangementPliantsCompagnons','Mobilier')
    with place(d,m,x,z,y,w,.66,1.94,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.96,0),(.13,1.92,.62),NOYER,BOIS,coupe=.026)
        for yy in (.16,.89,1.88):m.taille_douce((0,yy,0),(w,.11,.66),PIN,BOIS,coupe=.025)
        for i in range(2):
            with m.repere((i-.5)*w*.45,.951,.035):besace(m,(v+i)%2)
        for i in range(2):
            u=(i-.5)*w*.45
            m.fut((u-.24,.34,0),(u+.24,.34,0),.128,.128,NUIT if i else LIN,ÉTOFFE,20)
            for k in (-1,1):m.fut((u+k*.18-.024,.34,0),(u+k*.18+.024,.34,0),.132,.132,NOYER,BOIS,20)

def table_prepa(d,x,z,y,a):
    m=d.lot('TablePliantsCompagnons','Mobilier')
    with place(d,m,x,z,y,2.13,1.04,.92,a):
        for u in (-.85,.85):
            m.poutre((u,.07,-.41),(u,.74,.41),.083,NOYER,BOIS);m.poutre((u,.07,.41),(u,.74,-.41),.083,PIN,BOIS)
        m.taille_douce((0,.83,0),(2.13,.15,1.04),PIN,BOIS,coupe=.041)
        m.taille_douce((-.37,.92,.05),(.71,.035,.43),LIN,ÉTOFFE,coupe=.022)
        for i in range(5):
            u=-.60+i*.11;m.bloc((u,.943,.05),(.069,.008,.17),NUIT if i%2 else OLIVE,ÉTOFFE)
        with m.repere(.51,.91,-.14):besace(m,1)
        m.poutre((.32,.914,.21),(.68,.918,.35),.014,CUIVRE,BOIS)

def coffre(d,x,z,y,a,w=1.44,v=0):
    m=d.lot('CoffreHalteCompagnons','Mobilier')
    with place(d,m,x,z,y,w,.67,.83,a):
        m.taille_douce((0,.36,0),(w,.60,.65),NOYER,BOIS,coupe=.046)
        m.taille_douce((0,.71,0),(w+.03,.17,.67),NUIT if v==0 else OLIVE if v==1 else TERRE,BOIS,coupe=.043)
        for u in (-w*.30,w*.30):m.bloc((u,.71,0),(.102,.175,.68),OR,BOIS);m.bloc((u,.39,.344),(.102,.43,.025),OR,BOIS)
        m.boule((0,.56,.356),(.048,.051,.030),OR,LAITON,14,7)
        m.taille_douce((-.23,.84,0),(.34,.069,.28),LIN,ÉTOFFE,coupe=.022)
        m.taille_douce((.23,.86,0),(.32,.11,.23),TERRE,ÉTOFFE,coupe=.027)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancPliantHalte','Mobilier')
    with place(d,m,x,z,y,w,.62,.84,a):
        for u in (-w*.40,w*.40):
            m.poutre((u,.045,-.26),(u,.43,.25),.071,NOYER,BOIS);m.poutre((u,.045,.26),(u,.43,-.25),.071,PIN,BOIS)
        m.taille_douce((0,.47,0),(w,.15,.62),PIN,BOIS,coupe=.042);m.taille_douce((0,.57,.03),(w-.11,.083,.46),NUIT if v==0 else LIN,ÉTOFFE,coupe=.031)
        for u in (-w*.40,w*.40):m.poutre((u,.54,-.22),(u,.86,-.27),.06,NOYER,BOIS)
        m.taille_douce((0,.82,-.26),(w-.11,.12,.085),NOYER,BOIS,coupe=.024)

def repas(d,x,z,y):
    m=d.lot('TableRepasHalte','Mobilier')
    with place(d,m,x,z,y,2.12,1.07,.84,0):
        for u in (-.85,.85):m.taille_douce((u,.34,0),(.20,.68,.89),NOYER,BOIS,coupe=.04)
        m.taille_douce((0,.77,0),(2.12,.14,1.07),PIN,BOIS,coupe=.04)
        for u in (-.60,.60):
            for t in (-.28,.28):m.fut((u,.847,t),(u,.88,t),.12,.13,LIN,ÉMAIL,16);m.fut((u+.19,.847,t),(u+.19,.98,t),.053,.06,TERRE,ÉMAIL,14)
        m.boule((0,.94,0),(.15,.09,.11),OCRE,BOIS,18,8)

def lit(d,x,z,y,a,v):
    w,l=(1.34,2.03) if v==0 else (1.14,1.97)
    m=d.lot('CouchesCompagnonsHalte','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04);m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.04)
        m.taille_douce((0,.72,l*.18),(w-.14,.07,l*.65),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE,coupe=.028)
        m.boule((0,.78,-l*.28),(w*.35,.079,.22),LIN,ÉTOFFE,18,8)
        if v==0:m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)

def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('CadresHalteCompagnons','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for i in range(3):
            u=(i-1)*w*.23;m.face([(u-w*.10,-h*.23,.025),(u,h*.27,.025),(u+w*.10,-h*.23,.025)],(NUIT,OLIVE,TERRE)[(i+v)%3],ÉTOFFE)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisCompagnonsHalte','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.10,.039,t-.09),(u+.10,.039,t-.09),(u,.039,t+.11)],LIN,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Logette des compagnons de halte, L0002",ANCHOR,NORMAL,ambiance="ferme",recul=2.10)
    d.plan.update(court="Compagnons de halte",superpose=True,largeur_entree=1.17,largeur_sortie=1.12,portee=3.0,accueil=2.08,orientation_accueil=1.45,
        axe=[[0,0],[0,-2.08],[0,-4.75]],eclairage={"fond":"dfd9cf","ambiant":"e6e5d9","energie":.45,"brume":"d6d5cb","densite":.0024,"lueur":.34})
    architecture(d)
    table_prepa(d,-4.52,-2.65,0,0);banc(d,-4.52,-1.03,0,pi,1.96,1);rangement(d,-9.6,-2.72,0,-pi/2,2.1,0);coffre(d,-9.6,-5.38,0,-pi/2,1.67,1)
    repas(d,-7.80,-4.12,0);banc(d,-7.80,-5.49,0,0,1.96,0);coffre(d,-.98,-.95,0,pi,1.38,2);rangement(d,1.34,-3.78,0,pi/2,1.93,1)
    panneau(d,-2.10,2.05,-.30,pi,.69,.66,0);panneau(d,-6.28,2.05,-.30,pi,.69,.66,1)
    panneau(d,-10.27,2.05,-D/2,-pi/2,.83,.68,2);panneau(d,1.88,2.05,-D/2,pi/2,.83,.68,1)
    panneau(d,-6.28,1.98,-D+.33,0,1.02,.76,0);tapis(d,0,-2.38,0,1.95,2.58,0);tapis(d,-4.52,-2.65,0,2.54,2.30,1)
    lit(d,-7.55,-1.60,H,pi,0);coffre(d,-5.75,-.95,H,pi,1.48,2);lit(d,-1.27,-1.60,H,pi,1);coffre(d,-2.82,-.95,H,pi,1.27,1);banc(d,-9.27,-.98,H,pi,1.65,0)
    panneau(d,-2.1,H+1.91,-.30,pi,.69,.66,1);panneau(d,-6.28,H+1.91,-.30,pi,.69,.66,2)
    panneau(d,-10.27,H+1.91,-D/2,-pi/2,.83,.68,1);panneau(d,1.88,H+1.91,-D/2,pi/2,.83,.68,0)
    panneau(d,-6.28,H+1.91,-D+.33,0,1.02,.76,2);tapis(d,-4.04,-1.82,H,1.70,2.14,2)
    lit(d,-7.55,-1.75,U,pi,2);coffre(d,-5.75,-.95,U,pi,1.48,0);rangement(d,-1.4,-.92,U,pi,2.04,0);banc(d,-1.4,-2.62,U,0,1.94,1)
    rangement(d,-7.7,-7.46,U,0,2.35,1);coffre(d,-4.15,-7.45,U,0,1.85,2);rangement(d,-1.10,-7.46,U,0,2.20,0)
    panneau(d,-2.1,U+1.91,-.30,pi,.69,.66,2);panneau(d,-6.28,U+1.91,-.30,pi,.69,.66,0)
    panneau(d,-10.27,U+1.91,-D/2,-pi/2,.83,.68,1);panneau(d,1.88,U+1.91,-D/2,pi/2,.83,.68,2)
    panneau(d,-6.28,U+1.91,-D+.33,0,1.02,.76,0);tapis(d,-4.04,-1.82,U,1.70,2.14,1);tapis(d,-4.15,-5.92,U,2.60,.91,0)
    for x,z,p,t,r,e in [(0,-2.4,H,"f4e3bf",4.6,1.68),(-4.52,-2.65,H,"f1e4ce",4.7,1.73),(-7.65,-4.25,H,"f5dfb9",4.5,1.60),(-1.35,-4.75,H,"e6e9d8",4.4,1.52),
        (-7.55,-2,U,"f4e3ba",4.6,1.63),(-1.4,-2,U,"e9e8d8",4.6,1.57),(-6.5,-5.0,U,"f4dfb5",4.3,1.44),(-1.4,-5.0,U,"e9e9d8",4.4,1.45),
        (-7.55,-2.05,U+H2,"e8ead7",4.6,1.65),(-1.4,-2,U+H2,"f4e1b9",4.6,1.58),(-7.55,-6.4,U+H2,"f4e1b6",4.3,1.45),(-1.4,-6.4,U+H2,"eee7c6",4.5,1.47)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.08,0),("Préparation",-2.95,-2.65,0),("Sacs",-8.40,-2.72,0),("Repas",-5.50,-4.12,0),("Pied de volée",1.15,ZS,0),("Palier premier",-9.03,ZS,H),("Galerie",-9.20,ZT,H),("Couche ouest",-6.02,-1.8,H),("Couche est",-2.42,-1.8,H),("Palier deux",1.10,ZT,U),("Couche haute",-6.02,-1.8,U),("Sacs haut",-1.4,-1.93,U),("Réserve ouest",-7.7,-6.32,U),("Réserve est",-1.10,-6.32,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,-4.52,1.10,-2.65,74),("preparation",-2.95,-2.65,0,-4.52,1.12,-2.65,73),("sacs",-8.4,-2.72,0,-9.6,1.22,-2.72,73),("repas",-5.5,-4.12,0,-7.8,1.07,-4.12,73),("montee",1.15,ZS,0,-3.5,1.75,ZS,73),
        ("palier1",-9.03,ZS,H,-9.03,H+1.30,-3.48,73),("couche-ouest",-6.02,-1.8,H,-7.55,H+1.08,-1.60,73),("couche-est",-2.42,-1.8,H,-1.27,H+1.08,-1.60,73),("montee2",-9.03,ZT,H,-3.9,H+1.69,ZT,75),
        ("couche-haute",-6.02,-1.8,U,-7.55,U+1.08,-1.75,73),("sacs-haut",-1.4,-1.93,U,-1.4,U+1.24,-.92,73),("reserve-ouest",-7.7,-6.32,U,-7.7,U+1.25,-7.46,73),("reserve-est",-1.1,-6.32,U,-1.1,U+1.25,-7.46,73),("sortie",0,-4.4,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[-2.95,-2.65],[-2.95,-4.12],[-5.5,-4.12],[-6.17,-4.12],[-6.17,-2.74],[-8.40,-2.72],[-6.17,-2.74],[-6.17,-4.12],[-5.5,-4.12],[-2.95,-4.12],[0,-4.12],[0,-5.40],[1.15,-5.40],[1.15,ZS],[A,ZS,0],[B,ZS,H],[-9.03,ZS,H],[-9.20,ZT,H],[-9.20,-2.98,H],[-6.02,-2.98,H],[-6.02,-1.8,H],[-4.05,-1.8,H],[-2.42,-1.8,H],[-4.05,-1.8,H],[-6.02,-1.8,H],[-6.02,-2.98,H],[-9.20,-2.98,H],[-9.20,ZT,H],[B,ZT,H],[A,ZT,U],[1.10,ZT,U],[1.10,-1.93,U],[-1.4,-1.93,U],[-4.05,-1.8,U],[-6.02,-1.8,U],[-4.05,-1.8,U],[-1.4,-1.93,U],[1.10,-1.93,U],[1.10,ZT,U],[1.10,-6.32,U],[-1.10,-6.32,U],[-7.7,-6.32,U],[1.10,-6.32,U],[1.10,ZT,U],[A,ZT,U],[B,ZT,H],[-9.20,ZT,H],[-9.03,ZS,H],[B,ZS,H],[A,ZS,0],[1.15,ZS],[1.15,-5.40],[0,-5.40],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_l0002");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
