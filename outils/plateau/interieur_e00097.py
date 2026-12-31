"""E00097 - Maison des verres colorés, invention non canonique."""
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
KEY="e00097";ID=100097;SCENE="E00097";NOM="Maison des verres colorés"
W,D=22.907733040,9.983999649;H,H2=3.870570851,3.352123461
ANCHOR=(3083.435645142,1243.267042542);NORMAL=(-.583824645,-.811879784)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="397e83";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b8955f";FERNOIR="44413f";PIERRE="c7b49e"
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
    m=d.lot("BalustresVerre","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="397e83";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-4.6;B=5.1;ZA=-8.40;ZB=-5.70;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,3.111266627,2.955473482,ferme=True,modele="VerresColores",couleur=AZUR))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=EMERAUDE if n==0 else AZUR,lambris=.86 if n==0 else .60,ep=.19)
    sol(d,X0,-4,Z1,Z0,teintes=("c1ab84","bda381","c9ac85","bfa47b"))
    sol(d,-4,4,Z1,Z0,teintes=("bfcac3","adbbb7","c7d0c4","bac6c2"),mat=GRÈS,module=(.49,.47))
    sol(d,4,X1,Z1,Z0,teintes=("b49b75","ac906b","b99a73","bfa47b"))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=20,ouvert=False,retour=None,couleur=EMERAUDE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=18,ouvert=False,retour=None,couleur=AZUR)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.92,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.95,3.95):
            mur(d,xw,-2.36,4.35,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=AZUR,lambris=.68,
                baies=[huis(.13,1.82,2.40,modele=f"AlcoveVerre{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseCabochonsEscalier","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),(A+8.8,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NOYER,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.boule((u,yy,z+.022),(.067,.10,.018),VERRES[(k+int(t*4))%4],ÉMAIL,12,7)
def verre(m,genre,ton):
    """Quatre silhouettes facettées originales (sept ou neuf côtés), teinte dans la masse."""
    if genre==0:points=[(0,.095),(.04,.12),(.13,.185),(.27,.145),(.33,.055),(.35,.055),(.38,.066)]
    elif genre==1:points=[(0,.12),(.05,.17),(.11,.20),(.31,.17),(.39,.17)]
    elif genre==2:points=[(0,.092),(.04,.09),(.15,.047),(.22,.08),(.30,.14),(.34,.15)]
    else:points=[(0,.105),(.06,.13),(.23,.146),(.29,.10),(.36,.10),(.39,.12)]
    profil(m,0,0,0,points,ton,VITRE,7 if genre%2 else 9)
    # Anneau de col et pied opaque pour une silhouette nette même en faible luminosité.
    yy,r=points[-1]
    m.courbe([(r*cos(k*tau/18),yy+.008,r*sin(k*tau/18))for k in range(19)],.010,ton,ÉMAIL,5)
    profil(m,0,0,0,[(0,points[0][1]),(.018,points[0][1])],ton,ÉMAIL,15)
def vitrail(d,x,y,z,a,w,h,v):
    """Panneau de collection indépendant des ouvertures réelles."""
    m=d.lot("VitrauxCollectionFacettes","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.038),(w,h,.075),NOYER,BOIS,coupe=.028)
        m.bloc((0,0,.007),(w-.095,h-.095,.023),LIN,BOIS)
        for j in range(4):
            yy=(j-1.5)*h*.18
            for i in range(3):
                u=(i-1)*w*.26;ww=w*.115;hh=h*.075
                m.face([(u-ww,yy,.023),(u,yy-hh,.023),(u+ww,yy,.023),(u,yy+hh,.023)],VERRES[(i+j+v)%4],VITRE)
                segments=[(u-ww,yy,.030),(u,yy-hh,.030),(u+ww,yy,.030),(u,yy+hh,.030),(u-ww,yy,.030)]
                for pa,pb in zip(segments,segments[1:]):m.poutre(pa,pb,.013,NOYER,BOIS)
        for u in (-w*.34,w*.34):m.boule((u,h*.37,.026),(.035,.035,.017),CUIVRE,LAITON,10,5)
def collection(d,x,z,y,a,w,v):
    m=d.lot("VitrinesVerresCollection","Mobilier")
    with place(d,m,x,z,y,w,.76,1.98,a):
        for u in (-w*.5+.08,w*.5-.08):
            m.taille_douce((u,.96,0),(.16,1.90,.72),NOYER,BOIS,coupe=.027)
        m.bloc((0,.95,-.33),(w-.15,1.79,.07),CIEL,BOIS)
        for j in range(3):
            yy=.19+j*.56
            m.taille_douce((0,yy,0),(w,.12,.76),NOYER,BOIS,coupe=.028)
            for k in range(4):
                u=((k+.5)/4-.5)*w*.80;g=(k+j+v)%4
                d.serie("VerreCollection"+str(g),(point((x,y,z),a,u,yy+.065,0)),a,verre,g,VERRES[g])
        m.taille_douce((0,1.89,0),(w+.04,.16,.76),NOYER,BOIS,coupe=.037)
        for u in (-w*.26,w*.26):m.boule((u,1.98,0),(.065,.058,.065),AMBRE,ÉMAIL,14,7)
def table(d,x,z,y,a,w):
    m=d.lot("TablesVerresPiedsBalustres","Mobilier")
    with place(d,m,x,z,y,w,1.24,.96,a):
        for u in (-w*.39,w*.39):
            for zz in (-.43,.43):
                profil(m,u,.03,zz,[(0,.11),(.10,.12),(.18,.075),(.42,.10),(.54,.075),(.73,.09),(.78,.13)],NOYER,BOIS,14)
        m.taille_douce((0,.84,0),(w,.14,1.24),PIN,BOIS,coupe=.036,k=2)
        m.bloc((0,.916,0),(w*.76,.024,.35),EMERAUDE,ÉTOFFE)
        for u in (-w*.31,.0,w*.31):
            profil(m,u,.935,.28,[(0,.12),(.04,.17),(.065,.182)],SABLE,ÉMAIL,16)
            m.boule((u,.998,.28),(.10,.039,.096),AMBRE,GRÈS,14,7)
        with m.repere(-w*.26,.933,-.22):verre(m,0,AZUR)
        with m.repere(w*.26,.933,-.22):verre(m,2,AMBRE)
        cierge(m,0,.933,-.22,.31,allume=True)
def banc(d,x,z,y,a,w,v):
    m=d.lot("BanquettesVerresMoulures","Mobilier")
    with place(d,m,x,z,y,w,.83,1.11,a):
        for u in (-w*.40,w*.40):
            m.taille_douce((u,.22,0),(.18,.43,.75),NOYER,BOIS,coupe=.022)
            m.poutre((u,.45,-.30),(u,1.08,-.32),.072,NOYER,BOIS)
        m.taille_douce((0,.49,0),(w,.17,.83),PIN,BOIS,coupe=.032)
        m.taille_douce((0,.82,-.32),(w-.05,.45,.11),NOYER,BOIS,coupe=.037)
        for i in range(4):
            u=((i+.5)/4-.5)*w*.84
            m.boule((u,.63,.03),(w*.104,.085,.29),(AZUR,LIN,EMERAUDE,AMBRE)[(i+v)%4],ÉTOFFE,17,8)
            m.boule((u,.83,-.25),(w*.08,.14,.026),LIN if i%2 else EMERAUDE,ÉTOFFE,16,8)
def console(d,x,z,y,a,w,v):
    m=d.lot("ConsolesSouvenirsVerres","Mobilier")
    with place(d,m,x,z,y,w,.68,.94,a):
        m.taille_douce((0,.41,0),(w,.79,.64),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.85,0),(w,.15,.68),PIN,BOIS,coupe=.028)
        for i in range(3):
            u=(i-1)*w*.28
            m.taille_douce((u,.45,.328),(w*.25,.50,.044),EMERAUDE if i%2 else AZUR,BOIS,coupe=.027)
            m.boule((u,.46,.36),(.032,.024,.016),AMBRE,LAITON,12,5)
        if v==0:
            with m.repere(-w*.26,.928,0):verre(m,1,EMERAUDE)
            with m.repere(w*.26,.928,0):verre(m,2,AMBRE)
        else:
            parchemin(m,-w*.22,.928,0,.49,.33,ouvert=True,teinte=AZUR)
            with m.repere(w*.27,.928,0):verre(m,3,AZUR)
def coffre(d,x,z,y,a,w):
    m=d.lot("CoffresCollectionCabochons","Mobilier")
    with place(d,m,x,z,y,w,.70,.74,a):
        m.taille_douce((0,.32,0),(w,.60,.68),NOYER,BOIS,coupe=.035,k=2)
        m.taille_douce((0,.66,0),(w,.15,.70),PIN,BOIS,coupe=.041,k=2)
        for u in (-w*.32,w*.32):
            m.bloc((u,.33,.346),(.072,.55,.036),CUIVRE,LAITON)
        m.taille_douce((0,.43,.354),(.25,.23,.041),NOYER,BOIS,coupe=.026)
        m.boule((0,.43,.388),(.069,.085,.026),EMERAUDE,ÉMAIL,14,7)
def lit(d,x,z,y,a,grand,v):
    m=d.lot("LitsCabochonsEmeraude" if grand else "LitsCabochonsAzur","Mobilier")
    w,l=(2.01,2.27) if grand else (1.47,2.13)
    with place(d,m,x,z,y,w,l,1.28,a):
        for u in (-w*.45,w*.45):
            for zz in (-l*.44,l*.44):
                h=1.23 if zz<0 else .73
                profil(m,u,.01,zz,[(0,.07),(.16,.075),(.33,.061),(h-.12,.071),(h,.058)],NOYER,BOIS,12)
        m.taille_douce((0,.39,0),(w,.28,l),NOYER,BOIS,coupe=.035,k=2)
        m.taille_douce((0,.60,0),(w-.18,.18,l-.16),SABLE,ÉTOFFE,coupe=.044,k=2)
        m.taille_douce((0,.73,.23),(w-.21,.086,l*.65),EMERAUDE if v==0 else AZUR,ÉTOFFE,coupe=.034)
        for u in (-w*.22,w*.22) if grand else (0,):
            m.boule((u,.80,-l*.28),(w*.20,.09,.26),LIN,ÉTOFFE,18,8)
        m.taille_douce((0,1.01,-l*.44),(w-.13,.40,.085),NOYER,BOIS,coupe=.029)
        for k in range(5):
            u=(k-2)*w*.16
            m.boule((u,1.04,-l*.44+.046),(.065,.092,.022),VERRES[(k+v)%4],ÉMAIL,12,6)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisVerresLosanges","Textiles")
    ton=(EMERAUDE,AZUR,AMBRE)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for u in (-w*.46,w*.46):m.bloc((u,.031,0),(.05,.013,l-.05),LIN,ÉTOFFE)
        for k in range(6):
            zz=((k+.5)/6-.5)*l*.82
            for u in (-w*.25,w*.25):
                m.face([(u-.095,.039,zz),(u,.039,zz-.095),(u+.095,.039,zz),(u,.039,zz+.095)],LIN,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des verres colorés, E00097",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Verres colorés",superpose=True,largeur_entree=1.30,largeur_sortie=1.22,portee=2.90,accueil=2.08,orientation_accueil=-1.52,
        axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"d8e6e1","ambiant":"e1eadc","energie":.47,"brume":"cbdcd4","densite":.0024,"lueur":.37})
    architecture(d)
    table(d,7.44,-2.52,0,0,3.55)
    banc(d,7.44,-.90,0,pi,3.24,0)
    banc(d,7.44,-4.13,0,0,3.24,1)
    collection(d,10.35,-4.96,0,pi/2,2.88,0)
    console(d,8.0,-9.10,0,0,2.95,0)
    # Salon de collection privé à gauche, avec silhouettes distinctes de verre.
    collection(d,-10.35,-4.86,0,-pi/2,3.14,1)
    console(d,-7.77,-.90,0,pi,3.03,1)
    banc(d,-7.5,-2.82,0,0,2.75,2)
    console(d,-8.60,-8.90,0,0,2.90,0)
    coffre(d,-2.78,-.89,0,pi,1.65)
    console(d,2.90,-.88,0,pi,1.70,0)
    console(d,-2.70,-4.35,0,0,1.80,0)
    vitrail(d,-2.73,2.19,-.30,pi,.73,.97,0);vitrail(d,2.73,2.19,-.30,pi,.73,.97,1)
    vitrail(d,-6.85,2.28,-.30,pi,.93,1.13,2);vitrail(d,6.85,2.28,-.30,pi,.93,1.13,3)
    vitrail(d,-10.95,2.31,-4.98,-pi/2,.83,.50,0);vitrail(d,10.95,2.31,-4.98,pi/2,.83,.50,2)
    tapis(d,0,-2.8,0,3.22,3.72,0)
    tapis(d,-7.43,-3.75,0,3.33,2.20,2)
    tapis(d,7.44,-2.52,0,4.52,2.20,1)
    # Chambres différentes, objets et souvenirs près des lits.
    lit(d,-7.48,-1.89,H,pi,True,0)
    coffre(d,-5.62,-.89,H,pi,1.64)
    console(d,-9.38,-1.1,H,pi,1.55,1)
    banc(d,-8.6,-4.03,H,0,2.65,2)
    lit(d,7.36,-1.88,H,pi,False,1)
    console(d,5.75,-.89,H,pi,1.57,1)
    collection(d,9.12,-4.00,H,0,2.20,3)
    banc(d,0,-.87,H,pi,2.32,0)
    console(d,-2.62,-.90,H,pi,1.90,0)
    vitrail(d,-2.71,H+1.93,-.30,pi,.67,.91,0);vitrail(d,2.71,H+1.93,-.30,pi,.67,.91,1)
    vitrail(d,-6.85,H+2.10,-.30,pi,.89,.91,2);vitrail(d,6.85,H+2.10,-.30,pi,.89,.91,3)
    vitrail(d,0,H+2.01,-D+.30,0,1.35,.96,2);vitrail(d,-5.72,H+2.01,-D+.30,0,1.34,.83,2);vitrail(d,5.72,H+2.01,-D+.30,0,1.34,.83,3)
    vitrail(d,-11.05,H+2.0,-4.98,-pi/2,.84,.83,1);vitrail(d,11.05,H+2.0,-4.98,pi/2,.84,.83,0)
    tapis(d,0,-2.65,H,3.0,2.6,1)
    tapis(d,-7.49,-2.6,H,3.28,3.28,0)
    # Salon de lecture, collection ancienne et inventaire familial secondaire.
    collection(d,-7.74,-.87,U,pi,3.32,2)
    banc(d,-8.8,-3.94,U,0,2.80,1)
    console(d,7.64,-.88,U,pi,3.23,1)
    banc(d,8.9,-3.95,U,0,2.80,2)
    banc(d,0,-.86,U,pi,2.32,1)
    coffre(d,-2.82,-.91,U,pi,1.78)
    collection(d,-8.02,-8.85,U,0,3.12,3)
    console(d,7.55,-8.94,U,0,3.11,0)
    console(d,1.85,-8.97,U,0,2.28,0)
    vitrail(d,-2.71,U+1.93,-.30,pi,.67,.91,2);vitrail(d,2.71,U+1.93,-.30,pi,.67,.91,3)
    vitrail(d,-11.05,U+2.05,-4.98,-pi/2,.83,.90,0);vitrail(d,11.05,U+2.05,-4.98,pi/2,.83,.90,1)
    vitrail(d,0,U+2.01,-D+.30,0,1.35,.96,2)
    vitrail(d,-5.72,U+2.01,-D+.30,0,1.34,.83,0);vitrail(d,5.72,U+2.01,-D+.30,0,1.34,.83,1)
    tapis(d,0,-2.6,U,3.0,2.60,2)
    tapis(d,0,-7.75,U,3.6,1.25,0)
    for x,z,p,t,r,e in [(0,-2.8,H,"f3ddbb",5.5,1.8),(-7.74,-2.36,H,"f1e4c4",5.4,1.80),(7.44,-2.52,H,"e8e8d2",5.5,1.82),
       (-8.2,-6.80,H,"f4e3ba",5.4,1.66),(0,-5.3,H,"e4e9d8",5.25,1.68),(8.2,-6.8,H,"f2dbad",5.4,1.67),
       (-7.48,-2.3,U,"f5e1b4",5.4,1.68),(0,-2.3,U,"f3dfb2",5.3,1.69),(7.36,-2.3,U,"f7e3be",5.4,1.70),
       (-8.2,-6.2,U,"f5e1b9",5.4,1.66),(7.8,-6.6,U,"e3eddd",5.0,1.66),
       (-7.76,-2.3,U+H2,"f5e4bd",5.4,1.68),(0,-2.3,U+H2,"e6eddd",5.0,1.64),(7.64,-2.3,U+H2,"e6eedc",5.4,1.70),
       (-8.0,-8.1,U+H2,"f2deb6",5.2,1.65),(1.6,-8.0,U+H2,"e7eddd",5.1,1.60),(7.9,-8.15,U+H2,"f3e1b8",5.2,1.61)]:
        suspension(d,x,z,p-.83,p-.25,taille=.43,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.08,0),("Repas",5.19,-2.52,0),("Collection est",9.22,-4.96,0),("Salon",-5.62,-2.82,0),("Collection ouest",-9.25,-4.86,0),
       ("Pied de volée",-5.66,ZA,0),("Palier",6.16,ZA,H),("Galerie",6.16,ZB,H),("Chambre verte",-5.82,-2.23,H),("Chambre azur",5.78,-2.23,H),
       ("Palier deux",-5.66,ZB,U),("Collection haute",-7.74,-2.15,U),("Lecture",7.64,-2.23,U),("Souvenirs",-7.99,-7.45,U),("Inventaire",7.55,-7.58,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,7.44,1.35,-2.52,74),("repas",5.19,-2.52,0,7.44,1.07,-2.52,73),("collection-est",9.22,-4.96,0,10.64,1.32,-4.96,74),("salon",-5.62,-2.82,0,-7.5,1.09,-2.82,73),("collection-ouest",-9.25,-4.86,0,-10.65,1.38,-4.86,74),
      ("montee",-5.66,ZA,0,1,1.95,ZA,74),("palier",6.16,ZA,H,6.16,H+1.34,-5.4,74),("chambre-verte",-5.82,-2.23,H,-7.48,H+1.06,-1.89,74),("chambre-azur",5.78,-2.23,H,7.36,H+1.06,-1.88,74),("montee2",6.16,ZB,H,0,H+1.8,ZB,75),
      ("collection-haute",-7.74,-2.15,U,-7.74,U+1.25,-.87,73),("lecture",7.64,-2.23,U,7.64,U+1.10,-.88,73),("souvenirs",-7.99,-7.45,U,-8.02,U+1.28,-8.85,73),("inventaire",7.55,-7.58,U,7.55,U+1.10,-8.94,73),("sortie",0,-4.3,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[5.19,-2.52],[5.19,-5.4],[9.22,-5.4],[9.22,-4.96],[9.22,-5.4],[5.19,-5.4],[0,-5.4],[-5.62,-5.4],[-5.62,-2.82],[-5.62,-4.86],[-9.25,-4.86],[-5.62,-4.86],[-5.66,-6.65],[-5.66,ZA],[A,ZA,0],[B,ZA,H],[6.16,ZA,H],[6.16,ZB,H],[6.16,-2.23,H],[5.78,-2.23,H],[0,-2.23,H],[-5.82,-2.23,H],[0,-2.23,H],[5.78,-2.23,H],[6.16,-2.23,H],[6.16,ZB,H],[B,ZB,H],[A,ZB,U],[-5.66,ZB,U],[-5.66,-2.23,U],[-7.74,-2.15,U],[-5.66,-2.23,U],[0,-2.23,U],[7.64,-2.23,U],[0,-2.23,U],[-5.66,-2.23,U],[-5.66,ZB,U],[-5.66,-7.45,U],[-7.99,-7.45,U],[-5.66,-7.45,U],[7.55,-7.58,U],[-5.66,-7.45,U],[-5.66,ZB,U],[A,ZB,U],[B,ZB,H],[6.16,ZB,H],[6.16,ZA,H],[B,ZA,H],[A,ZA,0],[-5.66,ZA],[-5.66,-6.65],[0,-6.65],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00097");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
