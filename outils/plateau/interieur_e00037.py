"""E00037 - Logis du gardien des heures, invention non canonique."""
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
from mobilier_interieur import lame,cierge,vase
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00037";ID=100037;SCENE="E00037";NOM="Logis du gardien des heures"
W,D=10.723555916,10.072275626;H,H2=3.717627085,3.219665897
ANCHOR=(2602.116377258,1207.862675781);NORMAL=(.344806744,-.938673697)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.18,W/2-.18;Z0,Z1=-.15,-D+.18 # raccord 35 mm dans le mur interieur, sans deplacer les baies
IVOIRE="e7ddc4";MAUVE="315d60";PRUNE="3c454c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b57b5f";FERNOIR="44413f";PIERRE="c4b197"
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
    m=d.lot("BalustresHeures","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)

PETROLE="315d60";MIEL="d7b16b";CUIR="a16f4b";CLAIR="dfbf86";OR="c99d56"
A=-3.30;B=3.30;ZA=-8.40;ZB=-5.82;E=.85
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,1.456444493,2.838689353,ferme=True,modele="Heures",couleur=PETROLE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=PETROLE if n<2 else CUIR,lambris=.96 if n==0 else .75,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.49,.51))
    sol(d,0,X1,Z1,Z0,teintes=PLANCHES)
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.48,H,n=20,ouvert=False,retour=None,couleur=PETROLE)
    tremie(d,H+H2,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.48,H+H2,bas=H,n=17,ouvert=False,retour=None,couleur=CUIR)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.29,fermer=False,ton=NOYER,portee=1.77,aisseliers=False)
    poutres(d,X0,X1,ZB+E+.15,Z0,H+H2-.30,fermer=False,ton=NOYER,portee=1.73,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,H+2*H2-.18,fermer=True,ton=NOYER,portee=1.69,aisseliers=False)
    # Plaques teintées fixées au flanc, hors volume de la marche.
    m=d.lot("PlaquesPenduleEscalier","Charpente")
    for x,z,y,hh in [(A+1.5,ZA+.81,0,H),(A+3.0,ZA+.81,0,H),(A+4.5,ZA+.81,0,H),(B-2.0,ZB+.81,H,H2),(B-4.1,ZB+.81,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A)
        yy=y+.18+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),CUIR if y else PETROLE,BOIS,coupe=.015)
        # Entretoise bois reelle, face ancienne strictement conservee.
        ep=.1105 if y==0 and abs(x-(A+1.5))<.001 else .0875
        m.bloc((x,yy,z-.0175-ep/2),(.42,.23,ep+.010),NOYER,BOIS)
        for k in (-1,0,1):
            m.bloc((x+k*.17,yy,z+.022),(.085,.18-.04*abs(k),.015),MIEL,BOIS)

def sablier(m,h,ton,forme):
    r=.18 if forme==0 else .15
    for y in (.045,h-.045):
        profil(m,0,y-.045,0,[(0,r*1.12),(.025,r*1.19),(.06,r*1.10),(.09,r*.98)],ton,BOIS,18)
    for k in range(4):
        a=k*tau/4+pi/4
        m.poutre((r*cos(a),.09,r*sin(a)),(r*cos(a),h-.09,r*sin(a)),.026,ton,BOIS)
    # Verre teinté opaque stylisé, silhouette à pans et col pincé. Pas d'animation.
    g=h-.18;profil(m,0,.088,0,[(0,r*.64),(g*.105,r*.74),(g*.28,r*.70),(g*.45,r*.22),(g*.50,.022),(g*.55,r*.22),(g*.77,r*.70),(g,r*.64)],"9bad9a",VITRE,20)
    profil(m,0,.102,0,[(0,r*.51),(g*.09,r*.62),(g*.24,r*.25),(g*.31,.012)],"d8b57d",GRÈS,15)
def cadran(m,r,ton,forme):
    # Plan local vertical +Z, cadran sculpté à repères non fonctionnels.
    cercle(m,(0,0,0),(1,0,0),(0,1,0),r,.05,ton,BOIS,32)
    cercle(m,(0,0,.057),(1,0,0),(0,1,0),r*.84,.015,MIEL,BOIS,32)
    for k in range(12):
        a=k*tau/12
        u=r*.67*sin(a);v=r*.67*cos(a)
        m.boule((u,v,.080),(.022,.022,.012),PETROLE,BOIS,10,5)
    for a,l in ((.8+forme*.15,r*.54),(2.3-forme*.3,r*.38)):
        m.poutre((0,0,.087),(l*sin(a),l*cos(a),.087),.020,NOYER,BOIS)
    m.boule((0,0,.106),(.035,.035,.012),OR,LAITON,10,5)
def pendule(d,x,y,z,a,r,forme):
    m=d.lot("CadransDecoratifsHeures","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.045),(r*2.35,r*2.55,.09),PETROLE,BOIS,coupe=.046,k=2)
        cadran(m,r,CUIR,forme)
        # Fixation derriere le boitier, sans changer cadran ni relief visible.
        gap=(W/2-.215-abs(x)-.09) if abs(x)>4 else (-.195-z-.09)
        if gap>0:m.bloc((0,0,-.09-gap/2),(.27,.34,gap+.010),NOYER,BOIS)
def buffet(d,x,z,y,a,w,ton,usage):
    m=d.lot("BuffetsHeuresTiroirs","Mobilier")
    with place(d,m,x,z,y,w,.62,1.08,a):
        for s in (-1,1):
            m.taille_douce((s*(w*.5-.09),.48,0),(.15,.95,.56),NOYER,BOIS,coupe=.022)
        m.bloc((0,.48,-.05),(w-.29,.68,.48),CLAIR,BOIS)
        for i in range(3):
            u=((i+.5)/3-.5)*(w-.30)
            m.taille_douce((u,.51,.245),((w-.40)/3,.42,.045),ton,BOIS,coupe=.022)
            m.boule((u,.56,.28),(.038,.027,.02),OR,LAITON,10,5)
        m.taille_douce((0,.934,0),(w,.14,.62),CLAIR,BOIS,coupe=.024)
        if usage==0:
            with m.repere(-w*.26,1.009,0):sablier(m,.43,NOYER,1)
            cierge(m,0,1.009,-.04,.24,allume=False)
            with m.repere(w*.24,1.009,.01):vase(m,0,0,0,.26,CUIR,anse=True)
        elif usage==1:
            with m.repere(-w*.23,1.009,0):linge(m,.54,.42,3)
            with m.repere(w*.24,1.009,-.03):panier(m,.37,.31)
        else:
            cierge(m,-w*.25,1.009,0,.29,allume=True)
            with m.repere(w*.15,1.009,0):sablier(m,.48,NOYER,0)
def table_repas(d,x,z,y):
    m=d.lot("TableHeuresRepas","Mobilier")
    with place(d,m,x,z,y,2.04,1.02,.86,0):
        for u in (-.81,.81):
            for v in (-.35,.35):profil(m,u,.02,v,[(0,.085),(.1,.09),(.22,.055),(.57,.064),(.71,.086)],NOYER,BOIS,12)
        m.bloc((0,.72,0),(1.83,.12,.87),NOYER,BOIS)
        m.taille_douce((0,.80,0),(2.04,.11,1.02),CLAIR,BOIS,coupe=.032)
        m.bloc((0,.86,0),(1.76,.017,.32),PETROLE,ÉTOFFE)
        for u in (-.67,.67):
            profil(m,u,.874,0,[(0,.12),(.023,.16),(.049,.17)],"e2c99e",ÉMAIL,16)
        vase(m,0,.875,-.10,.28,CUIR,anse=True)
        for u in (-.36,.40):m.boule((u,.937,.07),(.11,.065,.09),"bb8146",GRÈS,14,7)
def tabouret(d,x,z,y,ton,w=.58):
    m=d.lot("TabouretsPiedsCourbes","Mobilier")
    with place(d,m,x,z,y,w,w,.52,0):
        for i in range(3):
            a=i*tau/3
            m.poutre((w*.38*cos(a),.04,w*.38*sin(a)),(w*.22*cos(a),.46,w*.22*sin(a)),.055,NOYER,BOIS)
        profil(m,0,.46,0,[(0,w*.45),(.045,w*.52),(.095,w*.45)],ton,BOIS,18)
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BanquetteCapitonsHeures","Mobilier")
    with place(d,m,x,z,y,w,.64,1.05,a):
        for s in (-1,1):
            m.taille_douce((s*(w*.5-.09),.24,0),(.14,.47,.59),NOYER,BOIS,coupe=.027)
            m.poutre((s*(w*.5-.08),.46,-.25),(s*(w*.5-.08),1.02,-.27),.065,NOYER,BOIS)
        m.taille_douce((0,.47,0),(w,.13,.64),CLAIR,BOIS,coupe=.024)
        m.taille_douce((0,.82,-.26),(w-.06,.41,.095),PETROLE,BOIS,coupe=.025)
        for j in range(4):
            u=((j+.5)/4-.5)*w*.82
            m.boule((u,.602,.025),(w*.113,.080,.255),ton if j%2 else CUIR,ÉTOFFE,16,8)
            m.boule((u,.825,-.200),(w*.095,.135,.034),LIN if j%2 else ton,ÉTOFFE,16,8)
def etabli(d):
    m=d.lot("EtabliMesuresEtOutils","Mobilier")
    with place(d,m,-3.39,-2.14,H,1.30,2.52,1.02,-pi/2):
        for u in (-.48,.48):
            for v in (-1.02,1.02):m.taille_douce((u,.46,v),(.15,.92,.17),NOYER,BOIS,coupe=.023)
        m.taille_douce((0,.91,0),(1.30,.16,2.52),CLAIR,BOIS,coupe=.03,k=2)
        m.bloc((0,.37,0),(.98,.11,2.31),PETROLE,BOIS)
        # L'orientation du lot est traitée explicitement : chaque objet repose sur le plateau.
        for i,v in enumerate((-.91,-.52)):
            with m.repere(-.22,1.002,v):sablier(m,.58-.13*i,NOYER,i)
        with m.repere(.25,1.005,-.59):profil(m,0,0,0,[(0,.095),(.04,.126),(.09,.112)],OR,LAITON,12)
        for v in (.04,.37,.63):
            m.poutre((-.35,1.039,v),(.30,1.039,v+.10),.027,NOYER,BOIS)
            m.poutre((.30,1.039,v+.10),(.46,1.039,v+.136),.020,OR,LAITON)
        m.bloc((-.14,1.008,.91),(.52,.018,.37),LIN,ÉTOFFE)
        for j in range(3):
            m.bloc((-.14+j*.13-.13,1.027,.91),(.02,.015,.29),CUIR,BOIS)
def vitrine(d,x,z,y,a):
    m=d.lot("GalerieSabliersSocles","Mobilier")
    with place(d,m,x,z,y,2.30,.53,2.06,a):
        for u in (-1.09,1.09):m.taille_douce((u,.99,0),(.12,1.98,.51),PETROLE,BOIS,coupe=.020)
        for v in (.18,.82,1.48,1.99):m.taille_douce((0,v,0),(2.30,.10,.53),CLAIR,BOIS,coupe=.017)
        for row,y0 in enumerate((.232,.872,1.532)):
            for i,u in enumerate((-.70,0,.70)):
                with m.repere(u,y0,-.015):sablier(m,min(.46,.29+.055*((row+i)%3)),CUIR if i%2 else NOYER,i%2)
def lit(d,x,z,y,a):
    m=d.lot("LitTetePendule","Mobilier")
    with place(d,m,x,z,y,1.64,2.08,1.27,a):
        for s in (-1,1):
            for k in (-1,1):
                ht=1.20 if k<0 else .65
                m.taille_douce((s*.74,ht*.5,k*.95),(.14,ht,.14),NOYER,BOIS,coupe=.035)
                m.boule((s*.74,ht+.025,k*.95),(.082,.091,.082),CLAIR,BOIS,12,7)
            m.bloc((s*.74,.30,0),(.15,.27,1.98),NOYER,BOIS)
        m.bloc((0,.45,0),(1.39,.23,1.85),LIN,ÉTOFFE)
        for j in range(7):
            u=((j+.5)/7-.5)*1.37
            m.boule((u,.61,.27),(.106,.09,.49),PETROLE if j%2 else "477579",ÉTOFFE,14,7)
        for s in (-1,1):m.boule((s*.34,.62,-.51),(.29,.125,.23),IVOIRE,ÉTOFFE,16,8)
        m.taille_douce((0,.93,-.95),(1.35,.50,.12),CUIR,BOIS,coupe=.025)
        for k in range(5):m.bloc(((k-2)*.24,.94,-.879),(.062,.29-.04*abs(k),.019),MIEL,BOIS)
        m.bloc((0,.59,.96),(1.36,.24,.12),PETROLE,BOIS)
def tapis(d,x,z,y,w,l):
    m=d.lot("TapisMesuresLignees","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.013,0),(w,.026,l),PETROLE,ÉTOFFE)
        for s in (-1,1):m.bloc((s*(w*.5-.065),.031,0),(.07,.012,l-.05),MIEL,ÉTOFFE)
        for j in range(8):
            v=((j+.5)/8-.5)*l*.88
            m.bloc((0,.034,v),(w*.70 if j%2==0 else w*.40,.014,.025),CLAIR,ÉTOFFE)
            if j%2==0:
                for s in (-1,1):m.bloc((s*w*.21,.034,v+.07),(.036,.014,.11),CUIR,ÉTOFFE)
def poele(d):
    m=d.lot("PoelePierreMielEtBouilloire","Mobilier")
    with place(d,m,-4.57,-4.55,0,.92,.72,1.98,-pi/2):
        m.taille_douce((0,.15,0),(.92,.30,.71),"b7a58b",GRÈS,coupe=.035)
        m.taille_douce((0,.61,0),(.80,.68,.62),"a68d72",GRÈS,coupe=.055,k=2)
        m.taille_douce((0,.96,0),(.91,.12,.70),"514a40",FER,coupe=.017)
        m.bloc((0,.53,.317),(.46,.41,.035),"3d3c37",FER)
        m.taille_douce((0,.54,.345),(.34,.30,.027),"5c5144",FER,coupe=.025)
        m.poutre((-.07,.60,.370),(.07,.60,.370),.025,OR,LAITON)
        for k in (-1,0,1):m.bloc((k*.12,.43,.364),(.038,.085,.014),"272b28",FER)
        with m.repere(.17,1.025,.06):
            profil(m,0,0,0,[(0,.11),(.025,.15),(.10,.18),(.20,.15),(.24,.09)],"73634a",FER,16)
            m.courbe([(-.13,.14,0),(-.21,.25,0),(-.14,.36,0),(0,.39,0),(.14,.36,0),(.20,.25,0),(.13,.14,0)],.017,NOYER,BOIS,8)
            m.poutre((.13,.145,.05),(.26,.26,.06),.039,FERNOIR,FER)
        # Cheminée courte gainée, évite solives et fenêtre ; poêle éteint.
        profil(m,-.25,1.03,-.20,[(0,.10),(.1,.085),(.83,.085),(.93,.105)],FERNOIR,FER,16)
def chevet_lecture(d,x,z,y,a):
    m=d.lot("TabletteLectureHeures","Mobilier")
    with place(d,m,x,z,y,1.58,.65,.76,a):
        for s in (-1,1):
            m.taille_douce((s*.65,.34,0),(.14,.68,.53),PETROLE,BOIS,coupe=.027)
        m.taille_douce((0,.70,0),(1.58,.12,.65),CLAIR,BOIS,coupe=.03)
        m.bloc((-.35,.772,0),(.42,.055,.33),CUIR,BOIS)
        m.bloc((-.35,.806,0),(.38,.022,.30),LIN,ÉTOFFE)
        for i in range(5):m.bloc((-.35,.821,(i-2)*.045),(.26,.006,.008),NOYER,BOIS)
        cierge(m,.28,.762,-.10,.29,allume=True)
        with m.repere(.50,.762,.11):vase(m,0,0,0,.19,MIEL,anse=False)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Logis du gardien des heures, E00037",ANCHOR,NORMAL,ambiance="ferme",recul=2.1)
    d.plan.update(court="Heures de bois",superpose=True,largeur_entree=.95,largeur_sortie=.90,portee=2.85,accueil=2.05,orientation_accueil=-1.2478438499001046,
        axe=[[0,0],[0,-2.05],[0,-4.75]],eclairage={"fond":"d8cdb8","ambiant":"e7e2cc","energie":.45,"brume":"c9c4aa","densite":.0024,"lueur":.32})
    architecture(d)
    table_repas(d,-2.94,-2.51,0);poele(d)
    tabouret(d,-3.56,-3.46,0,CUIR);tabouret(d,-2.13,-3.46,0,PETROLE)
    buffet(d,3.98,-1.05,0,pi,1.98,PETROLE,0)
    banc(d,4.52,-3.84,0,pi/2,2.3,LIN)
    buffet(d,-4.52,-6.18,0,-pi/2,1.75,CUIR,1)
    pendule(d,4.99,2.15,-3.72,pi/2,.27,0)
    pendule(d,-4.99,2.13,-6.23,-pi/2,.32,1)
    tapis(d,.18,-2.42,0,2.06,3.10)
    # Étage atelier : vitrine à neuf sabliers distinctement proportionnés, table d'essai et tiroirs.
    etabli(d);vitrine(d,4.43,-2.88,H,pi/2)
    buffet(d,-.82,-.86,H,pi,1.65,PETROLE,0)
    tabouret(d,-1.96,-3.30,H,CUIR)
    pendule(d,-4.94,H+1.91,-4.95,-pi/2,.31,1)
    pendule(d,1.07,H+1.98,-.35,pi,.21,0)
    tapis(d,.45,-2.57,H,1.43,2.48)
    U=H+H2
    lit(d,-3.64,-2.12,U,pi)
    buffet(d,3.98,-1.02,U,pi,1.98,PETROLE,2)
    banc(d,4.49,-3.32,U,pi/2,2.04,LIN)
    buffet(d,-3.92,-9.20,U,0,1.48,CUIR,1);chevet_lecture(d,3.8,-9.20,U,0)
    pendule(d,4.94,U+1.87,-4.96,pi/2,.30,0)
    tapis(d,-.75,-2.66,U,2.03,2.76)
    tapis(d,1.32,-8.02,U,2.4,1.35)
    for x,z,y,t,ray,e in [(0,-2.40,H-.72,"f5e4bd",5.2,1.65),(-3.5,-5.24,H-.83,"f3ddae",4.35,1.42),(3.1,-3.8,H-.74,"e4ecdd",4.5,1.49),
        (0,-2.80,H+H2-.68,"dcf1e4",4.8,1.61),(-3.15,-4.10,H+H2-.74,"f4e3b8",4.3,1.40),
        (0,-2.78,U+H2-.75,"ffe4ba",4.8,1.55),(2.65,-7.95,U+H2-.79,"f4ddb5",4.1,1.33)]:
        suspension(d,x,z,y,y+.49,taille=.38,rayon=ray,niveau=e,teinte=t,mouvement=.38)
        # Socles bois : capuchon visible inchange, traverse le joint calcule.
        if (x,z) in ((-3.5,-5.24),(0,-2.78),(2.65,-7.95)):
            bas=y+.49+.001-.005
            sommet=(H-.306 if y<H else U+H2-.18)+.005
            d.lot("Solives","Charpente").bloc((x,(bas+sommet)/2,z),(.32,sommet-bas,.32),NOYER,BOIS)
    stations=[("Entrée",0,-2.05,0),("Repas",-1.38,-2.53,0),("Salon",3.40,-3.80,0),("Réserve",-3.63,-6.18,0),("Poêle",-3.36,-4.55,0),("Pied de volée",-4.17,ZA,0),
      ("Palier premier",4.17,ZA,H),("Galerie",4.16,-5.82,H),("Atelier",-1.62,-2.12,H),("Sabliers",3.56,-2.88,H),("Palier deuxième",-4.17,ZB,U),("Chambre",-2.22,-2.17,U),("Repos haut",3.32,-3.33,U),("Lecture haute",3.58,-7.76,U)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    vues=[("entree",0,-2.05,0,4.99,1.96,-3.72,73),("repas",-1.38,-2.53,0,-2.94,1.05,-2.51,72),("salon",3.4,-3.80,0,4.52,1.12,-3.84,70),
      ("reserve",-3.63,-6.18,0,-4.52,1.45,-6.18,71),("poele",-3.36,-4.55,0,-4.57,1.18,-4.55,72),("montee",-4.17,ZA,0,0,1.8,ZA,72),("palier",4.17,ZA,H,4.17,H+1.14,-4.2,72),
      ("atelier",-1.62,-2.12,H,-3.39,H+1.17,-2.14,73),("sabliers",3.56,-2.88,H,4.43,H+1.22,-2.88,72),("montee2",4.16,ZB,H,0,H+1.8,ZB,74),
      ("chambre",-2.22,-2.17,U,-3.64,U+1.03,-2.12,75),("repos",3.32,-3.33,U,4.49,U+1.1,-3.32,73),("palier2",-4.17,ZB,U,-2.30,U+1.1,-2.9,74),
      ("lecture",3.58,-7.76,U,3.8,U+.95,-9.2,72),("sortie",0,-3.75,0,0,1.3,-.10,72)]
    for name,x,z,y,tx,ty,tz,f in vues:d.vue(name,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.05],[-1.38,-2.53],[0,-3.65],[3.4,-3.8],[2.65,-4.6],[0,-5.5],[-3.36,-4.55],[-3.36,-5.35],[-3.63,-6.18],[-3.34,-6.84],[-3.72,-6.84],[-3.72,-7.48],[-4.17,-7.48],[-4.17,-8.4],[-3.3,-8.4,0],[3.3,-8.4,3.717627085],[4.17,-8.4,3.717627085],[4.17,-4.48,3.717627085],[3.56,-4.48,3.717627085],[3.56,-2.88,3.717627085],[2.15,-2.6,3.717627085],[-1.62,-2.12,3.717627085],[2.15,-2.6,3.717627085],[3.56,-4.48,3.717627085],[4.16,-4.48,3.717627085],[4.16,-5.82,3.717627085],[3.3,-5.82,3.717627085],[-3.3,-5.82,6.937292982000001],[-4.17,-5.82,6.937292982000001],[-4.17,-4.5,6.937292982000001],[-2.22,-4.5,6.937292982000001],[-2.22,-2.17,6.937292982000001],[-1.64,-2.17,6.937292982000001],[2.2,-2.8,6.937292982000001],[3.32,-3.33,6.937292982000001],[3.32,-4.5,6.937292982000001],[3.76,-4.5,6.937292982000001],[3.76,-7.76,6.937292982000001],[3.58,-7.76,6.937292982000001],[3.76,-7.76,6.937292982000001],[3.76,-4.5,6.937292982000001],[3.32,-4.5,6.937292982000001],[2.2,-4.5,6.937292982000001],[-4.17,-4.5,6.937292982000001],[-4.17,-5.82,6.937292982000001],[-3.3,-5.82,6.937292982000001],[3.3,-5.82,3.717627085],[4.16,-5.82,3.717627085],[4.17,-7.0,3.717627085],[4.17,-8.4,3.717627085],[3.3,-8.4,3.717627085],[-3.3,-8.4,0],[-4.17,-8.4],[-4.17,-7.48],[-3.72,-7.48],[-3.72,-6.84],[-3.34,-6.84],[0,-5.5],[0,-2.05]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00037");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
