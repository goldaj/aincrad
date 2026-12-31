"""E00087 - Maison du petit compagnon, invention non canonique."""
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
KEY="e00087";ID=100087;SCENE="E00087";NOM="Maison du petit compagnon"
W,D=10.797511569,10.231172378;H,H2=3.697369457,3.202121696
ANCHOR=(3360.878454742,1247.870924377);NORMAL=(-.365851572,.930673212)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="637b88";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="ac8054";FERNOIR="44413f";PIERRE="c7b49e"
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
    m=d.lot("BalustresCompagnon","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="637b88";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-3.25;B=3.15;ZA=-8.65;ZB=-5.95;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="667d8c";PAILLE="cead73";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,1.466488951,2.823221123,ferme=True,modele="Compagnon",couleur=OLIVE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=OLIVE if n==0 else TERRE,lambris=.86 if n==0 else .60,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.42,.46))
    sol(d,0,X1,Z1,Z0,teintes=("b49b75","ac906b","b99a73","bfa47b"))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=20,ouvert=False,retour=None,couleur=OLIVE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=18,ouvert=False,retour=None,couleur=TERRE)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.92,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    # Trois alcôves en façade ; accès aux escaliers laissé ouvert par l'arrière.
    for y in (H,U):
        for xw in (-1.65,1.65):
            mur(d,xw,-2.36,4.35,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=OLIVE,lambris=.68,
                baies=[huis(.13,1.52,2.32,modele=f"AlcoveCompagnon{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseBadgesCompagnon","Charpente")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+6.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.64,.35,.035),OLIVE,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],PAILLE,BOIS)
ARDOISE="5c7485";MIEL="ceab73";CUIR="a77958";LIN="e3c9a1";NOYER="6f4a37";IVOIRE="eee2c9";SAFRAN="c3974d";TERRE="b27d59"
def caisse_nid(d,x,z,y,a,v):
    m=d.lot("NidsCompagnonsTresses","Mobilier")
    w,l=(1.34,.98) if v==0 else (1.10,.83)
    with place(d,m,x,z,y,w,l,.59,a):
        n=22
        for k in range(5):
            yy=.12+k*.064
            m.courbe([(w*(.44+.012*k)*cos(i*tau/n),yy,l*(.44+.012*k)*sin(i*tau/n))for i in range(n+1)],.036,MIEL if k%2 else CUIR,BOIS,6)
        for i in range(n):
            an=i*tau/n
            m.courbe([(w*.42*cos(an),.10,l*.42*sin(an)),(w*.46*cos(an+.06),.24,l*.46*sin(an+.06)),(w*.48*cos(an),.40,l*.48*sin(an))],.025,NOYER,BOIS,5)
        m.boule((0,.24,0),(w*.40,.12,l*.40),ARDOISE if v==0 else SAFRAN,ÉTOFFE,20,8)
        m.taille_douce((-.19,.34,-.05),(.48,.12,.43),LIN,ÉTOFFE,coupe=.048,k=2)
def jeux(d,x,z,y):
    m=d.lot("JouetsCompagnonAnneaux","Mobilier")
    with place(d,m,x,z,y,.85,.68,.26,0):
        m.courbe([(.20*cos(i*tau/20),.07,.20*sin(i*tau/20))for i in range(21)],.043,CUIR,BOIS,7)
        m.boule((.23,.09,-.22),(.09,.09,.09),SAFRAN,ÉTOFFE,12,8)
        m.courbe([(-.32,.08,-.18),(-.19,.10,-.23),(-.05,.08,-.17),(.04,.06,-.06)],.032,LIN,ÉTOFFE,6)
def rations(d,x,z,y,a,w):
    m=d.lot("ArmoireRationsCompagnons","Mobilier")
    with place(d,m,x,z,y,w,.62,1.76,a):
        for u in (-w*.5+.07,w*.5-.07):
            m.taille_douce((u,.88,0),(.14,1.76,.60),NOYER,BOIS,coupe=.023)
        m.bloc((0,.88,-.277),(w-.16,1.60,.07),ARDOISE,BOIS)
        for j in range(3):
            yy=.15+j*.53
            m.taille_douce((0,yy,0),(w,.11,.62),MIEL,BOIS,coupe=.028)
            for k in (-1,0,1):
                u=k*w*.26
                if j==0:
                    m.taille_douce((u,yy+.226,0),(w*.22,.34,.41),CUIR if k else SAFRAN,ÉTOFFE,coupe=.045,k=2)
                    m.courbe([(u-.10,yy+.387,.06),(u+.10,yy+.387,.06)],.017,LIN,ÉTOFFE,5)
                else:
                    profil(m,u,yy+.056,0,[(0,.11),(.035,.13),(.23,.13),(.29,.105)],IVOIRE if k==0 else TERRE,ÉMAIL,16)
                    m.taille_douce((u,yy+.371,0),(.25,.05,.25),NOYER,BOIS,coupe=.015)
        m.taille_douce((0,1.71,0),(w,.13,.62),NOYER,BOIS,coupe=.026)
def mangeoire(d,x,z,y,a):
    m=d.lot("SupportGamellesCompagnons","Mobilier")
    with place(d,m,x,z,y,1.09,.62,.44,a):
        for u in (-.43,.43):
            m.taille_douce((u,.12,0),(.16,.23,.57),NOYER,BOIS,coupe=.024)
        m.taille_douce((0,.25,0),(1.09,.12,.62),MIEL,BOIS,coupe=.028)
        for u in (-.27,.27):
            profil(m,u,.312,0,[(0,.13),(.03,.20),(.10,.23),(.13,.21)],TERRE if u<0 else ARDOISE,ÉMAIL,18)
            m.face([(u+.186*cos(k*tau/20),.409,.186*sin(k*tau/20))for k in range(20)],"b7cbd3" if u>0 else "bc985e",ÉMAIL)
def perchoir(d,x,z,y,a):
    m=d.lot("PerchoirVideCompagnon","Mobilier")
    with place(d,m,x,z,y,.96,.96,2.0,a):
        profil(m,0,0,0,[(0,.45),(.08,.47),(.16,.33),(.21,.17)],NOYER,BOIS,20)
        m.poutre((0,.18,0),(0,1.85,0),.09,NOYER,BOIS)
        m.poutre((-.44,1.45,0),(.44,1.45,0),.046,MIEL,BOIS)
        m.poutre((-.30,.88,-.17),(.35,.88,-.17),.042,MIEL,BOIS)
        m.courbe([(.31*cos(k*tau/20),1.81+.31*sin(k*tau/20),0)for k in range(21)],.026,CUIR,BOIS,7)
        profil(m,-.30,1.46,0,[(0,.075),(.02,.11),(.085,.12)],TERRE,ÉMAIL,13)
def table(d,x,z,y,a,w):
    m=d.lot("TableCompagnonChataigne","Mobilier")
    with place(d,m,x,z,y,w,1.07,.95,a):
        for u in (-w*.40,w*.40):
            for zz in (-.40,.40):
                m.taille_douce((u,.40,zz),(.15,.80,.15),NOYER,BOIS,coupe=.028)
        m.taille_douce((0,.84,0),(w,.14,1.07),MIEL,BOIS,coupe=.035,k=2)
        m.bloc((0,.916,0),(w*.72,.025,.32),ARDOISE,ÉTOFFE)
        for u in (-w*.28,w*.28):
            profil(m,u,.938,0,[(0,.11),(.04,.15),(.067,.17)],IVOIRE,ÉMAIL,15)
            m.boule((u,.995,0),(.103,.04,.09),SAFRAN,GRÈS,14,7)
        vase(m,0,.936,-.12,.29,TERRE,anse=True)
def banc(d,x,z,y,a,w,v):
    m=d.lot("BancCompagnonDossierCorde","Mobilier")
    with place(d,m,x,z,y,w,.73,.96,a):
        for u in (-w*.4,w*.4):
            m.taille_douce((u,.21,0),(.18,.42,.67),NOYER,BOIS,coupe=.024)
            m.poutre((u,.42,-.27),(u,.93,-.33),.069,NOYER,BOIS)
        m.taille_douce((0,.46,0),(w,.13,.73),MIEL,BOIS,coupe=.025)
        for j in range(3):
            m.courbe([(-w*.45+i*w*.90/12,.64+j*.12+.012*sin(i*1.1),-.29)for i in range(13)],.024,CUIR,BOIS,5)
        for u in (-w*.25,w*.25):m.boule((u,.57,.03),(.22,.072,.28),ARDOISE if v else LIN,ÉTOFFE,16,8)
def tabouret(d,x,z,y,v):
    m=d.lot("TabouretsCompagnon","Mobilier")
    with place(d,m,x,z,y,.56,.56,.49,0):
        for u in (-.19,.19):
            for zz in (-.19,.19):
                m.poutre((u,.03,zz),(u*.78,.40,zz*.78),.061,NOYER,BOIS)
        m.taille_douce((0,.43,0),(.56,.13,.56),ARDOISE if v else SAFRAN,BOIS,coupe=.055,k=2)
def meuble(d,x,z,y,a,w,v):
    m=d.lot("MeublesSoinCompagnon","Mobilier")
    with place(d,m,x,z,y,w,.64,.92,a):
        m.taille_douce((0,.40,0),(w,.75,.62),NOYER,BOIS,coupe=.034)
        m.taille_douce((0,.84,0),(w,.14,.64),MIEL,BOIS,coupe=.025)
        for k in (-1,1):
            m.taille_douce((k*w*.23,.43,.315),(w*.41,.48,.055),ARDOISE if k<0 else CUIR,BOIS,coupe=.027)
            m.boule((k*w*.23,.43,.358),(.033,.023,.016),MIEL,BOIS,10,5)
        if v:
            parchemin(m,-w*.22,.915,0,.47,.31,ouvert=True,teinte=ARDOISE)
            cierge(m,w*.26,.915,0,.23,allume=True)
        else:
            profil(m,w*.23,.915,0,[(0,.09),(.025,.12),(.25,.10)],TERRE,ÉMAIL,13)
            for i in range(3):m.courbe([(-w*.23-i*.02,.922,-.19),(-w*.23-i*.02,.94,.13)],.017,MIEL,BOIS,6)
            m.taille_douce((-w*.21,.98,.14),(.40,.12,.32),LIN,ÉTOFFE,coupe=.026)
def lit(d,x,z,y,a,grand,v):
    m=d.lot("LitsCompagnonTetePetale" if grand else "LitsCompagnonTeteArdoise","Mobilier")
    w,l=(1.77,2.20) if grand else (1.32,2.02)
    with place(d,m,x,z,y,w,l,1.18,a):
        for u in (-w*.45,w*.45):
            for zz in (-l*.44,l*.44):
                h=1.18 if zz<0 else .69
                m.taille_douce((u,h/2,zz),(.12,h,.13),NOYER,BOIS,coupe=.023)
        m.taille_douce((0,.37,0),(w,.26,l),NOYER,BOIS,coupe=.034)
        m.taille_douce((0,.58,0),(w-.17,.18,l-.16),IVOIRE,ÉTOFFE,coupe=.044,k=2)
        m.taille_douce((0,.706,.23),(w-.21,.086,l*.65),ARDOISE if v==0 else SAFRAN,ÉTOFFE,coupe=.034)
        for u in (-w*.22,w*.22) if grand else (0,):
            m.boule((u,.77,-l*.28),(w*.20,.09,.26),LIN,ÉTOFFE,18,8)
        for u in (-w*.28,0,w*.28):
            m.taille_douce((u,.95,-l*.44),(.22,.34,.095),CUIR,BOIS,coupe=.033,k=2)
            m.boule((u,1.115,-l*.44),(.117,.09,.051),MIEL,BOIS,12,6)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("CadresCompagnonsFictifs","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.026)
        m.bloc((0,0,.007),(w-.08,h-.08,.02),ARDOISE if v==0 else TERRE,ÉTOFFE)
        if v==0:
            m.boule((0,-h*.12,.028),(w*.21,h*.18,.015),LIN,BOIS,14,8)
            for k in range(4):
                an=k*.43-.65;m.boule((w*.29*sin(an*1.7),h*.27*cos(an*1.7),.028),(.054,.065,.018),LIN,BOIS,12,6)
        else:
            for k in range(4):
                u=(k-1.5)*w*.17
                m.face([(u-w*.05,-h*.23,.025),(u,h*.27,.025),(u+w*.065,-h*.23,.025)],MIEL,ÉTOFFE)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisCompagnonEmpreintes","Textiles")
    ton=(ARDOISE,TERRE,SAFRAN)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for u in (-w*.46,w*.46):m.bloc((u,.031,0),(.05,.013,l-.05),LIN,ÉTOFFE)
        for k in range(5):
            zz=((k+.5)/5-.5)*l*.82
            for u in (-w*.25,w*.25):
                m.face([(u-.065,.039,zz),(u,.039,zz-.095),(u+.065,.039,zz),(u,.039,zz+.095)],LIN,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison du petit compagnon, E00087",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Petit compagnon",superpose=True,largeur_entree=.83,largeur_sortie=.82,portee=2.90,accueil=2.08,
        axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"dfd6bf","ambiant":"e7e5d6","energie":.45,"brume":"d6d4bd","densite":.0024,"lueur":.35})
    architecture(d)
    table(d,-3.35,-2.43,0,0,2.14)
    banc(d,-3.35,-1.03,0,pi,2.15,0)
    tabouret(d,-3.35,-3.58,0,1)
    rations(d,4.52,-2.28,0,pi/2,1.96)
    caisse_nid(d,3.54,-4.20,0,0,0)
    mangeoire(d,4.02,-5.65,0,pi/2)
    meuble(d,-4.49,-5.26,0,-pi/2,1.82,0)
    perchoir(d,4.03,-7.03,0,0)
    jeux(d,2.10,-4.80,0)
    panneau(d,-1.23,1.94,-.30,pi,.45,.65,0);panneau(d,1.23,1.94,-.30,pi,.45,.65,1)
    panneau(d,-4.94,1.94,-5.10,-pi/2,.72,.68,0);panneau(d,4.94,1.94,-5.10,pi/2,.72,.68,1)
    tapis(d,0,-2.50,0,1.9,3.10,0)
    lit(d,-3.75,-1.84,H,pi,True,0)
    meuble(d,-3.76,-4.02,H,0,1.80,1)
    lit(d,3.72,-1.84,H,pi,False,1)
    meuble(d,3.73,-3.98,H,0,1.80,1)
    banc(d,0,-1.04,H,pi,1.50,1)
    caisse_nid(d,-4.26,-5.11,H,pi/2,1)
    panneau(d,-.98,H+1.79,-.30,pi,.42,.66,0);panneau(d,.98,H+1.79,-.30,pi,.42,.66,1)
    panneau(d,-4.94,H+1.83,-5.10,-pi/2,.71,.67,0);panneau(d,4.94,H+1.83,-5.10,pi/2,.71,.67,1)
    tapis(d,0,-2.5,H,1.44,2.72,1)
    meuble(d,-3.65,-.84,U,pi,1.88,1)
    caisse_nid(d,-3.86,-3.75,U,0,1)
    banc(d,3.78,-1.04,U,pi,1.95,0)
    meuble(d,3.76,-3.84,U,0,1.92,0)
    banc(d,0,-1.04,U,pi,1.50,1)
    rations(d,-2.62,-9.20,U,0,1.91)
    caisse_nid(d,0,-8.92,U,0,0)
    perchoir(d,3.68,-8.90,U,0)
    mangeoire(d,1.89,-9.14,U,0)
    panneau(d,-.98,U+1.79,-.30,pi,.42,.66,0);panneau(d,.98,U+1.79,-.30,pi,.42,.66,1)
    panneau(d,-4.94,U+1.83,-5.1,-pi/2,.71,.67,0);panneau(d,4.94,U+1.83,-5.1,pi/2,.71,.67,1)
    panneau(d,0,U+1.98,-D+.30,0,1.05,.74,0)
    tapis(d,0,-2.5,U,1.44,2.70,2)
    tapis(d,0,-7.95,U,2.35,.90,0)
    for x,z,p,t,r,e in [(-3.35,-2.43,H,"f4e3bf",4.55,1.74),(0,-2.5,H,"f4e4b7",4.6,1.70),(3.75,-2.6,H,"e8e9d8",4.55,1.66),
         (-3.81,-5.4,H,"f3ddbb",4.25,1.52),(3.77,-6.0,H,"f4dcb2",4.4,1.58),
         (-3.72,-2.1,U,"f3e5b7",4.5,1.66),(0,-2.0,U,"e5e9d8",4.5,1.62),(3.72,-2.10,U,"f5deb9",4.5,1.66),
         (-3.66,-2.0,U+H2,"f4e3bd",4.5,1.63),(0,-2.0,U+H2,"e6e9dc",4.5,1.58),(3.78,-1.95,U+H2,"f4e1b9",4.5,1.65),
         (-2.70,-8.2,U+H2,"e6e9db",4.5,1.55),(3.1,-8.2,U+H2,"f3e0c3",4.4,1.46)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.28)
    stations=[("Entrée",0,-2.08,0),("Repas",-1.92,-2.43,0),("Rations",3.42,-2.28,0),("Nid",2.5,-4.05,0),("Soin",-3.22,-5.26,0),
       ("Pied de volée",-4.28,ZA,0),("Palier",4.20,ZA,H),("Galerie",4.20,ZB,H),("Chambre ardoise",-2.48,-2.23,H),("Chambre safran",2.48,-2.23,H),
       ("Palier deux",-4.28,ZB,U),("Lecture",-3.65,-2.15,U),("Salon",3.55,-2.3,U),("Coin des familiers",0,-7.94,U),("Perchoir",3.68,-7.5,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,0,1.34,-5.08,73),("repas",-1.92,-2.43,0,-3.35,1.06,-2.43,74),("rations",3.42,-2.28,0,4.52,1.1,-2.28,73),("nid",2.5,-4.05,0,3.54,.8,-4.20,74),
      ("soin",-3.22,-5.26,0,-4.49,1.1,-5.26,74),("montee",-4.28,ZA,0,0,1.92,ZA,74),("palier",4.20,ZA,H,4.20,H+1.2,-4.4,73),
      ("chambre-ardoise",-2.48,-2.23,H,-3.75,H+1.05,-1.84,75),("chambre-safran",2.48,-2.23,H,3.72,H+1.05,-1.84,74),("montee2",4.20,ZB,H,0,H+1.75,ZB,75),
      ("lecture",-3.65,-2.15,U,-3.65,U+1.1,-.84,73),("salon",3.55,-2.3,U,3.78,U+.95,-1.04,73),("familiers",0,-7.94,U,0,U+.84,-8.92,74),("perchoir",3.68,-7.5,U,3.68,U+1.18,-8.90,74),("sortie",0,-4.3,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[-1.92,-2.43],[0,-2.43],[3.42,-2.28],[2.5,-3.05],[2.5,-4.05],[1.35,-4.05],[0,-5.26],[-3.22,-5.26],[-3.22,-6.65],[-4.28,-6.65],[-4.28,-8.65],[-3.25,-8.65,0],[3.15,-8.65,3.697369457],[4.2,-8.65,3.697369457],[4.2,-5.95,3.697369457],[4.2,-4.78,3.697369457],[2.48,-4.78,3.697369457],[2.48,-2.23,3.697369457],[0,-2.23,3.697369457],[-2.48,-2.23,3.697369457],[0,-2.23,3.697369457],[2.48,-2.23,3.697369457],[2.48,-4.78,3.697369457],[4.2,-4.78,3.697369457],[4.2,-5.95,3.697369457],[3.15,-5.95,3.697369457],[-3.25,-5.95,6.899491153],[-4.28,-5.95,6.899491153],[-4.28,-4.6,6.899491153],[-2.48,-4.6,6.899491153],[-2.48,-2.23,6.899491153],[-3.65,-2.15,6.899491153],[0,-2.23,6.899491153],[3.55,-2.3,6.899491153],[0,-2.23,6.899491153],[-2.48,-2.23,6.899491153],[-2.48,-4.6,6.899491153],[-4.28,-4.6,6.899491153],[-4.28,-5.95,6.899491153],[-4.28,-7.94,6.899491153],[0,-7.94,6.899491153],[3.68,-7.5,6.899491153],[0,-7.94,6.899491153],[-4.28,-7.94,6.899491153],[-4.28,-5.95,6.899491153],[-3.25,-5.95,6.899491153],[3.15,-5.95,3.697369457],[4.2,-5.95,3.697369457],[4.2,-8.65,3.697369457],[3.15,-8.65,3.697369457],[-3.25,-8.65,0],[-4.28,-8.65],[-4.28,-6.65],[0,-6.65],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00087");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
