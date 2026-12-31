"""E00077 - Maison des lanternes de papier, invention non canonique."""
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
KEY="e00077";ID=100077;SCENE="E00077";NOM="Maison des lanternes de papier"
W,D=18.969599966,10.416551966;H,H2=3.643206565,3.155213705
ANCHOR=(2945.663167572,1243.874250793);NORMAL=(-.308518975,.951218188)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="75536d";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="bd854e";FERNOIR="44413f";PIERRE="c7b49e"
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
    m=d.lot("BalustresPapier","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="75536d";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-5.0;B=4.2;ZA=-8.88;ZB=-6.04;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.576399995,2.781863659,ferme=True,modele="Papier",couleur=PRUNE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=PRUNE if n==0 else AMBRE,lambris=.65 if n==0 else .52,ep=.19)
    sol(d,X0,-3.15,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.49,.47))
    sol(d,-3.15,X1,Z1,Z0,teintes=("b49b75","ac906b","b99a73","bfa47b"))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=20,ouvert=False,retour=None,couleur=PRUNE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=17,ouvert=False,retour=None,couleur=AMBRE)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.86,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.80,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    # Une cloison latérale au rez et deux pièces indépendantes en haut.
    mur(d,-3.2,-4.075,7.85,H-.29,a=pi/2,cloison=True,ep=.18,bois=PRUNE,lambris=.65,
        baies=[huis(.895,1.88,2.37,modele="CuisinePapier"),huis(-2.855,1.75,2.35,modele="ReservePapier")])
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-2.36,4.35,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=AMBRE,lambris=.58,
                baies=[huis(.13,1.75,2.29,modele=f"AlcovePapier{int(y>H)}{int(xw>0)}")])
    # Frise de petits motifs ajourés en applique sur flanc, hors volume de marche.
    m=d.lot("FrisePliagePapier","Charpente")
    for x,z,y,hh in [(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),(A+8.1,ZA+.888,0,H),
       (B-2.0,ZB+.888,H,H2),(B-4.1,ZB+.888,H,H2),(B-6.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),PRUNE,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],PAPYRUS,BOIS)
def papier(m,x,y,z,r,h,v):
    """Lanternes originales : quatre ou six faces, montants, plis, collerettes."""
    n=6 if v%2 else 4
    for k in range(n):
        a,b=k*tau/n,(k+1)*tau/n
        q0=(x+r*.78*cos(a),y,z+r*.78*sin(a));q1=(x+r*.78*cos(b),y,z+r*.78*sin(b))
        q2=(x+r*cos(b),y+h*.49,z+r*sin(b));q3=(x+r*cos(a),y+h*.49,z+r*sin(a))
        q4=(x+r*.60*cos(a),y+h,z+r*.60*sin(a));q5=(x+r*.60*cos(b),y+h,z+r*.60*sin(b))
        m.face([q0,q1,q2,q3],PAPYRUS if k%2 else AMBRE,PLEIN)
        m.face([q3,q2,q5,q4],PAPYRUS if (k+v)%2 else LIN,PLEIN)
        m.poutre(q0,q3,.012,NOYER,BOIS);m.poutre(q3,q4,.012,NOYER,BOIS)
    for yy,rr in ((y,r*.78),(y+h*.49,r),(y+h,r*.60)):
        m.courbe([(x+rr*cos(k*tau/n),yy,z+rr*sin(k*tau/n))for k in range(n+1)],.014,PRUNE,BOIS,5)
    m.boule((x,y+h+.04,z),(.035,.035,.035),NOYER,BOIS,10,5)
def table_papier(d,x,z,y,a,w):
    m=d.lot("TablePliagePapierPiedsCroises","Mobilier")
    with place(d,m,x,z,y,w,1.18,1.02,a):
        for u in (-w*.38,w*.38):
            m.poutre((u,.07,-.44),(u,.78,.39),.11,NOYER,BOIS)
            m.poutre((u,.07,.44),(u,.78,-.39),.11,NOYER,BOIS)
        m.taille_douce((0,.83,0),(w,.14,1.18),PIN,BOIS,coupe=.027)
        m.bloc((0,.907,0),(w*.60,.018,.76),LIN,ÉTOFFE)
        for k in range(5):m.face([(-.51+k*.035,.927+k*.004,-.22),(.19+k*.035,.927+k*.004,-.22),(.19+k*.035,.927+k*.004,.26),(-.51+k*.035,.927+k*.004,.26)],PAPYRUS if k%2 else TERRE,ÉTOFFE)
        for u in (-.70,.57):
            m.poutre((u,.92,-.34),(u+.30,.92,-.11),.014,NOYER,BOIS)
        papier(m,w*.36,.906,-.06,.22,.46,1)
        carton=PRUNE
        m.taille_douce((-w*.37,.955,.13),(.44,.10,.41),carton,BOIS,coupe=.015)
def armoire(d,x,z,y,a,w,v):
    m=d.lot("VaisselierPapierOuvert" if v==0 else "RayonnageLanternesDomestiques","Mobilier")
    with place(d,m,x,z,y,w,.66,1.89,a):
        for u in (-w*.5+.065,w*.5-.065):m.taille_douce((u,.92,0),(.13,1.83,.64),NOYER,BOIS,coupe=.022)
        m.bloc((0,1.00,-.29),(w-.15,1.73,.06),PRUNE,BOIS)
        for j in range(3):
            yy=.24+j*.56
            m.taille_douce((0,yy,0),(w,.09,.66),PIN,BOIS,coupe=.028)
            for k in range(3):
                u=(k-1)*w*.27
                if v:papier(m,u,yy+.048,-.02,.16+.012*(k%2),.34+.08*(j%2),j+k)
                else:vase(m,u,yy+.047,0,.26+(.07*(k%2)),(TERRE,SAUGE,IVOIRE)[k],anse=k==1)
        m.taille_douce((0,1.84,0),(w+.06,.14,.66),AMBRE,BOIS,coupe=.025)
def tabouret(d,x,z,y,v):
    m=d.lot("TabouretPapierPietement","Mobilier")
    with place(d,m,x,z,y,.60,.60,.50,0):
        for u in (-.20,.20):
            for zz in (-.20,.20):
                m.taille_douce((u,.21,zz),(.075,.40,.075),NOYER,BOIS,coupe=.017)
        m.taille_douce((0,.45,0),(.60,.105,.60),PRUNE if v else AMBRE,BOIS,coupe=.052,k=2)
def table(d,x,z,y,a,w):
    m=d.lot("TableFamilialeRondePapier","Mobilier")
    with place(d,m,x,z,y,w,w,.94,a):
        profil(m,0,.03,0,[(0,.50),(.12,.43),(.20,.20),(.71,.16),(.78,.28)],NOYER,BOIS,20)
        profil(m,0,.78,0,[(0,w*.5-.055),(.06,w*.5),(.12,w*.5-.03)],PIN,BOIS,32)
        for i in range(4):
            an=i*tau/4;u,v=.65*cos(an),.65*sin(an)
            profil(m,u,.905,v,[(0,.112),(.036,.16),(.061,.18)],TERRE if i%2 else IVOIRE,ÉMAIL,17)
            m.boule((u,.98,v),(.096,.045,.095),AMBRE,GRÈS,14,7)
        papier(m,0,.90,0,.19,.40,0)
def divan(d,x,z,y,a,w,v):
    m=d.lot("DivansCoffrePapier","Mobilier")
    ton=(PRUNE,SAUGE,TERRE)[v]
    with place(d,m,x,z,y,w,.84,1.05,a):
        m.taille_douce((0,.26,0),(w,.44,.77),NOYER,BOIS,coupe=.045,k=2)
        m.taille_douce((0,.54,0),(w-.08,.15,.76),ton,ÉTOFFE,coupe=.050,k=2)
        m.taille_douce((0,.79,-.32),(w,.45,.17),NOYER,BOIS,coupe=.034)
        for u in (-w*.32,0,w*.32):
            m.boule((u,.81,-.19),(.20,.21,.070),LIN if u==0 else ton,ÉTOFFE,17,8)
        m.bloc((0,.31,.392),(w*.77,.16,.025),AMBRE,BOIS)
        for u in (-w*.20,w*.20):m.boule((u,.32,.414),(.035,.028,.017),NOYER,BOIS,10,5)
def lit(d,x,z,y,a,grand,v):
    m=d.lot("LitTeteAjourneePapier" if grand else "LitNichePapier","Mobilier")
    w,l=(2.0,2.30) if grand else (1.42,2.15)
    with place(d,m,x,z,y,w,l,1.29,a):
        for u in (-w*.46,w*.46):
            for zz in (-l*.45,l*.45):
                h=1.25 if zz<0 else .75
                m.taille_douce((u,h/2,zz),(.12,h,.13),NOYER,BOIS,coupe=.023)
        m.taille_douce((0,.37,0),(w,.26,l),NOYER,BOIS,coupe=.034)
        m.taille_douce((0,.58,0),(w-.17,.18,l-.16),IVOIRE,ÉTOFFE,coupe=.044,k=2)
        m.taille_douce((0,.706,.23),(w-.21,.086,l*.65),PRUNE if v==0 else SAUGE,ÉTOFFE,coupe=.034)
        for u in (-w*.22,w*.22) if grand else (0,):
            m.boule((u,.77,-l*.28),(w*.20,.09,.26),PAPYRUS,ÉTOFFE,18,8)
        for u in (-w*.30,0,w*.30):
            m.poutre((u-.13,.76,-l*.45),(u+.13,1.10,-l*.45),.026,AMBRE,BOIS)
            m.poutre((u-.13,1.10,-l*.45),(u+.13,.76,-l*.45),.026,AMBRE,BOIS)
def bahut(d,x,z,y,a,w):
    m=d.lot("BahutsEtPapiersPersonnels","Mobilier")
    with place(d,m,x,z,y,w,.68,.85,a):
        m.taille_douce((0,.40,0),(w,.75,.66),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.80,0),(w,.12,.68),PIN,BOIS,coupe=.027)
        for i in range(3):
            u=(i-1)*w*.27
            m.taille_douce((u,.44,.333),(w*.25,.44,.046),PRUNE,BOIS,coupe=.024)
            m.boule((u,.44,.369),(.035,.025,.02),AMBRE,BOIS,10,5)
        parchemin(m,-w*.22,.864,0,.41,.31,ouvert=True,teinte=TERRE)
        papier(m,w*.23,.865,0,.16,.29,1)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("CadresPapiersPlies","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.026)
        m.bloc((0,0,.007),(w-.08,h-.08,.02),PAPYRUS,ÉTOFFE)
        for k in range(3):
            u=(k-1)*w*.24
            m.face([(u-w*.10,-h*.23,.023),(u,-h*.06,.023),(u+w*.10,-h*.23,.023),(u,h*.27,.023)],(PRUNE,TERRE,SAUGE)[(k+v)%3],ÉTOFFE)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisPliagesPapier","Textiles")
    ton=(PRUNE,TERRE,SAUGE)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for u in (-w*.43,w*.43):m.bloc((u,.031,0),(.06,.013,l-.05),PAPYRUS,ÉTOFFE)
        for i in range(6):
            zz=((i+.5)/6-.5)*l*.88
            for u in (-w*.23,0,w*.23):
                m.face([(u-w*.085,.039,zz),(u,.039,zz-l*.043),(u+w*.085,.039,zz),(u,.039,zz+l*.043)],PAPYRUS,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des lanternes de papier, E00077",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Lanternes de papier",superpose=True,largeur_entree=1.10,largeur_sortie=1.05,portee=2.90,accueil=2.08,
        axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"dfd2c1","ambiant":"e9d8c6","energie":.46,"brume":"e4d8c9","densite":.0024,"lueur":.39})
    architecture(d)
    table(d,-6.40,-2.64,0,0,2.18)
    tabouret(d,-6.4,-1.02,0,0);tabouret(d,-7.95,-2.64,0,1);tabouret(d,-6.4,-4.25,0,0)
    armoire(d,-8.70,-5.24,0,-pi/2,2.01,0)
    bahut(d,-7.91,-9.41,0,0,1.8)
    table_papier(d,6.45,-2.55,0,0,2.74)
    tabouret(d,6.45,-3.65,0,1)
    armoire(d,8.52,-5.43,0,pi/2,2.08,1)
    divan(d,6.60,-1.13,0,pi,2.54,0)
    bahut(d,6.54,-9.46,0,0,2.54)
    divan(d,2.25,-1.13,0,pi,1.14,1)
    panneau(d,-2.26,1.91,-.30,pi,.64,.65,0);panneau(d,2.26,1.91,-.30,pi,.64,.65,1)
    panneau(d,-9.18,1.85,-5.24,-pi/2,.83,.68,2);panneau(d,9.18,2.12,-5.24,pi/2,.83,.68,1)
    tapis(d,0,-2.4,0,2.5,3.10,0)
    lit(d,-6.65,-1.84,H,pi,True,0)
    bahut(d,-4.45,-.84,H,pi,1.58)
    divan(d,-7.0,-3.97,H,0,2.65,1)
    lit(d,6.45,-1.84,H,pi,False,1)
    bahut(d,4.52,-.84,H,pi,1.52)
    armoire(d,7.40,-4.15,H,0,2.4,1)
    divan(d,0,-1.13,H,pi,2.20,0)
    tapis(d,0,-2.5,H,2.7,2.7,1)
    panneau(d,-2.23,H+1.79,-.30,pi,.69,.66,0);panneau(d,2.23,H+1.79,-.30,pi,.69,.66,1)
    panneau(d,-9.18,H+1.89,-5.24,-pi/2,.83,.68,2);panneau(d,9.18,H+1.89,-5.24,pi/2,.83,.68,1)
    # Troisième niveau privé : petit cabinet de souvenirs, salon, réserve familiale.
    table_papier(d,-6.6,-1.5,U,pi,2.36)
    tabouret(d,-6.6,-2.63,U,0)
    armoire(d,-7.32,-3.99,U,0,2.43,1)
    divan(d,6.72,-1.13,U,pi,2.66,2)
    bahut(d,7.15,-3.92,U,0,2.50)
    divan(d,0,-1.13,U,pi,2.26,1)
    armoire(d,-7.15,-9.40,U,0,2.64,0)
    divan(d,-7.85,-7.86,U,pi,1.99,0)
    bahut(d,6.6,-9.42,U,0,2.59)
    bahut(d,2.22,-9.42,U,0,2.21)
    tapis(d,0,-2.4,U,2.70,2.65,2);tapis(d,.12,-8.45,U,3.60,1.43,0)
    panneau(d,-2.23,U+1.79,-.30,pi,.69,.66,0);panneau(d,2.23,U+1.79,-.30,pi,.69,.66,1)
    panneau(d,-9.18,U+1.89,-5.24,-pi/2,.83,.68,2);panneau(d,9.18,U+1.89,-5.24,pi/2,.83,.68,1)
    panneau(d,0,U+1.84,-D+.30,0,1.35,.90,0)
    # Suspensions personnalisées en papiers facettés : noyer et papier diffuseur opaque.
    m=d.lot("SuspensionsPapierFacettes","Ornement")
    for x,z,p,t,r,e,v in [(-6.40,-2.60,H,"f5d6a5",5.2,1.85,0),(0,-2.6,H,"f9dbab",5.4,1.82,1),(6.45,-2.55,H,"fce0b6",5.4,1.85,2),
         (-7.15,-6.4,H,"f5d5a5",4.8,1.64,2),(6.6,-7.4,H,"f2d5a1",5,1.61,1),
         (-6.5,-2.1,U,"ffe4bf",4.8,1.7,1),(0,-2.0,U,"f6ddbb",4.8,1.67,0),(6.4,-2.1,U,"ffe6cc",4.8,1.7,2),
         (-6.6,-2.15,U+H2,"f9e3c3",5,1.67,2),(0,-2.1,U+H2,"f5ddc0",4.8,1.65,1),(6.6,-2.1,U+H2,"f8d7ac",5,1.70,0),
         (-6.8,-8.27,U+H2,"f7ddb7",4.7,1.6,2),(1.6,-8.38,U+H2,"f8e0bc",4.8,1.58,1),(6.4,-8.32,U+H2,"f7d9a8",4.7,1.60,0)]:
        with m.repere(x,p-.99,z):
            papier(m,0,0,0,.27,.54,v)
            m.poutre((0,.56,0),(0,.80,0),.014,NOYER,BOIS)
        d.lumiere((x,p-1.10,z),t,r,e,.25)
    stations=[("Entrée",0,-2.08,0),("Table familiale",-4.82,-2.64,0),("Vaisselier",-7.20,-5.24,0),("Pliage",4.62,-2.55,0),("Lanternes",7.0,-5.43,0),
       ("Pied de volée",-6.15,ZA,0),("Palier",5.20,ZA,H),("Galerie",5.20,ZB,H),("Chambre prune",-4.45,-2.23,H),("Chambre sauge",4.45,-2.23,H),
       ("Palier deux",-6.15,ZB,U),("Cabinet",-4.62,-1.5,U),("Salon",6.64,-2.30,U),("Réserve",0,-8.38,U),("Souvenirs",6.6,-8.05,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,0,1.34,-5.08,73),("repas",-4.82,-2.64,0,-6.40,1.06,-2.64,74),("vaisselier",-7.2,-5.24,0,-8.7,1.35,-5.24,73),("pliage",4.62,-2.55,0,6.45,1.08,-2.55,74),
      ("lanternes",7,-5.43,0,8.52,1.32,-5.43,74),("montee",-6.15,ZA,0,0,1.92,ZA,74),("palier",5.2,ZA,H,5.2,H+1.2,-4.4,73),
      ("chambre-prune",-4.45,-2.23,H,-6.65,H+1.05,-1.84,75),("chambre-sauge",4.45,-2.23,H,6.45,H+1.05,-1.84,74),("montee2",5.2,ZB,H,0,H+1.75,ZB,75),
      ("cabinet",-4.62,-1.5,U,-6.6,U+1.1,-1.5,73),("salon",6.64,-2.30,U,6.72,U+.95,-1.13,73),("reserve",0,-8.38,U,-7.15,U+1.12,-7.86,74),("souvenirs",6.6,-8.05,U,6.6,U+1.08,-9.42,74),("sortie",0,-4.3,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[0,-3.18],[-4.82,-3.18],[-4.82,-2.64],[-4.82,-3.18],[-4.82,-5.24],[-7.2,-5.24],[-4.82,-5.24],[-4.82,-6.93],[0,-6.93],[2.5,-6.93],[2.5,-2.55],[4.62,-2.55],[4.62,-5.43],[7,-5.43],[4.62,-5.43],[4.62,-6.93],[0,-6.93],[-6.15,-6.93],[-6.15,ZA],[A,ZA,0],[B,ZA,H],[5.2,ZA,H],[5.2,ZB,H],[5.2,-4.95,H],[4.45,-4.95,H],[4.45,-2.23,H],[0,-2.23,H],[-4.45,-2.23,H],[0,-2.23,H],[4.45,-2.23,H],[4.45,-4.95,H],[5.2,-4.95,H],[5.2,ZB,H],[B,ZB,H],[A,ZB,U],[-6.15,ZB,U],[-6.15,-4.65,U],[-4.62,-4.65,U],[-4.62,-1.5,U],[-4.62,-2.23,U],[0,-2.23,U],[6.64,-2.30,U],[4.45,-2.23,U],[0,-2.23,U],[-4.62,-2.23,U],[-4.62,-4.65,U],[-6.15,-4.65,U],[-6.15,ZB,U],[-6.15,-8.38,U],[0,-8.38,U],[6.6,-8.05,U],[0,-8.38,U],[-6.15,-8.38,U],[-6.15,ZB,U],[A,ZB,U],[B,ZB,H],[5.2,ZB,H],[5.2,ZA,H],[B,ZA,H],[A,ZA,0],[-6.15,ZA],[-6.15,-6.93],[0,-6.93],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00077");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
