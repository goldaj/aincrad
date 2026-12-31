"""E00082 - Maison du jardin intérieur, invention non canonique."""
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
KEY="e00082";ID=100082;SCENE="E00082";NOM="Maison du jardin intérieur"
W,D=12.174933005,11.837793108;H,H2=3.926073636,3.400191871
ANCHOR=(2261.590820923,1246.775565491);NORMAL=(-.574291067,.818651190)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="7b8058";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="c3a271";FERNOIR="44413f";PIERRE="c7b49e"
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
    m=d.lot("BalustresJardin","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="7b8058";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-3.6;B=3.45;ZA=-10.15;ZB=-7.20;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,1.653566622,2.997854055,ferme=True,modele="Jardin",couleur=OLIVE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=OLIVE if n==0 else TERRE,lambris=.86 if n==0 else .60,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.42,.46))
    sol(d,0,X1,Z1,Z0,teintes=("b49b75","ac906b","b99a73","bfa47b"))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=21,ouvert=False,retour=None,couleur=OLIVE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=18,ouvert=False,retour=None,couleur=TERRE)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.92,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    # Trois alcôves en façade ; accès aux escaliers laissé ouvert par l'arrière.
    for y in (H,U):
        for xw in (-2.0,2.0):
            mur(d,xw,-2.36,4.35,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=OLIVE,lambris=.68,
                baies=[huis(.13,1.66,2.39,modele=f"AlcoveJardin{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseFeuillagesFlanc","Charpente")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+6.6,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.64,.35,.035),OLIVE,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],PAILLE,BOIS)
def feuillage(m,x,y,z,r,h,v):
    """Plante ornementale stylisée : tiges courbes et feuilles à nervure pliée."""
    for k in range(7):
        a=k*tau/7+.27*v;rr=r*(.48+.08*(k%3));ht=h*(.85+.11*(k%3))
        p=(x+rr*cos(a),y+ht,z+rr*sin(a))
        m.courbe([(x,y,z),(x+rr*.45*cos(a),y+ht*.54,z+rr*.45*sin(a)),p],.010,FEUILLES[4],BOIS,5)
        for j in (0,1):
            q=.53+.30*j; xx=x+(p[0]-x)*q;yy=y+ht*q;zz=z+(p[2]-z)*q
            side=(-1)**(j+k);aa=a+side*.77;ll=r*(.64+.1*j);ww=r*.23
            tip=(xx+ll*cos(aa),yy+ll*.32,zz+ll*sin(aa))
            mid=(xx+ll*.5*cos(aa),yy+ll*.15,zz+ll*.5*sin(aa))
            left=(mid[0]+ww*sin(aa),mid[1]-.06,mid[2]-ww*cos(aa));right=(mid[0]-ww*sin(aa),mid[1]-.06,mid[2]+ww*cos(aa))
            m.face([(xx,yy,zz),left,mid,tip],FEUILLES[(k+j+v)%5],ÉTOFFE)
            m.face([(xx,yy,zz),tip,mid,right],FEUILLES[(k+j+v+1)%5],ÉTOFFE)
            m.courbe([(xx,yy,zz),mid,tip],.006,FEUILLES[4],BOIS,4)
        if v==2 and k%2==0:
            for i in range(5):
                ang=i*tau/5;m.boule((p[0]+.043*cos(ang),p[1]+.041,p[2]+.043*sin(ang)),(.043,.024,.038),"e8ca85",ÉTOFFE,10,5)
            m.boule((p[0],p[1]+.053,p[2]),(.025,.027,.025),"d5a55a",ÉTOFFE,10,5)
def plante(m,r,h,v):
    profil(m,0,0,0,[(0,r*.65),(.045,r*.67),(.29,r*.82),(.32,r),(.36,r),(.39,r*.91)],TERRE if v==0 else (PIERRE if v==1 else OLIVE),GRÈS,18)
    m.face([(r*.86*cos(k*tau/18),.37,r*.86*sin(k*tau/18))for k in range(18)],BRUN,GRÈS)
    feuillage(m,0,.37,0,r*.90,h,v)
def pot(d,x,z,y,v,r=.22,h=.64):
    m=d.lot("PotsJardinInterieur","Mobilier")
    with place(d,m,x,z,y,r*3.1,r*3.1,.39+h,0):plante(m,r,h,v)
def etagere(d,x,z,y,a,w,v):
    m=d.lot("SerresDeFenetreJardin","Mobilier")
    with place(d,m,x,z,y,w,.67,1.73,a):
        for u in (-w*.5+.08,w*.5-.08):
            m.taille_douce((u,.825,0),(.14,1.63,.60),NOYER,BOIS,coupe=.025)
        for j in range(2):
            yy=.18+j*.72
            m.taille_douce((0,yy,0),(w,.115,.67),PAILLE,BOIS,coupe=.025)
            for k in range(3):
                u=(k-1)*w*.29
                # Pots vraiment séparés et hauteur contrôlée sous tablette.
                d.serie("PousseJardin"+str((j+k+v)%3),point((x,y,z),a,u,yy+.06,0),a,plante,.136,.125,(j+k+v)%3)
        m.taille_douce((0,1.65,0),(w,.13,.67),NOYER,BOIS,coupe=.025)
        for u in (-w*.26,w*.26):m.taille_douce((u,1.735,0),(.31,.09,.43),TERRE,BOIS,coupe=.023)
def table(d,x,z,y,a,w):
    m=d.lot("TableJardinPiedsTournes","Mobilier")
    with place(d,m,x,z,y,w,1.12,.96,a):
        for u in (-w*.42,w*.42):
            for zz in (-.43,.43):
                profil(m,u,.03,zz,[(0,.11),(.10,.10),(.19,.07),(.40,.08),(.57,.059),(.76,.11)],NOYER,BOIS,12)
        m.taille_douce((0,.83,0),(w,.14,1.12),PAILLE,BOIS,coupe=.041,k=2)
        m.bloc((0,.912,0),(w*.75,.021,.34),OLIVE,ÉTOFFE)
        for u in (-w*.30,w*.30):
            profil(m,u,.932,0,[(0,.12),(.04,.17),(.069,.175)],PIERRE,ÉMAIL,17)
            m.boule((u,.994,0),(.106,.038,.09),TERRE,GRÈS,13,7)
        vase(m,0,.925,0,.31,OLIVE,anse=True)
def banc(d,x,z,y,a,w,v):
    m=d.lot("BancsLattesJardin","Mobilier")
    with place(d,m,x,z,y,w,.74,1.00,a):
        for u in (-w*.40,w*.40):
            m.poutre((u,.05,-.27),(u,.40,.22),.09,NOYER,BOIS)
            m.poutre((u,.05,.27),(u,.40,-.22),.09,NOYER,BOIS)
            m.poutre((u,.43,-.25),(u,.97,-.32),.072,NOYER,BOIS)
        for j in range(4):
            m.taille_douce((0,.46,(j-1.5)*.177),(w,.115,.162),PAILLE,BOIS,coupe=.022)
        for j in range(3):m.taille_douce((0,.63+j*.15,-.31),(w,.10,.085),NOYER,BOIS,coupe=.014)
        for u in (-w*.25,w*.25):m.boule((u,.57,.03),(.22,.072,.30),LIN if v else OLIVE,ÉTOFFE,16,8)
def tabouret(d,x,z,y,v):
    m=d.lot("TabouretsPailleJardin","Mobilier")
    with place(d,m,x,z,y,.60,.60,.49,0):
        for u in (-.21,.21):
            for zz in (-.21,.21):
                m.poutre((u,.03,zz),(u*.78,.40,zz*.78),.058,NOYER,BOIS)
        profil(m,0,.39,0,[(0,.27),(.055,.30),(.10,.27)],PAILLE if v else OLIVE,BOIS,16)
def console(d,x,z,y,a,w,v):
    m=d.lot("ConsolesBouturesEtArrosoirs","Mobilier")
    with place(d,m,x,z,y,w,.71,.99,a):
        for u in (-w*.4,w*.4):
            m.taille_douce((u,.42,0),(.14,.81,.65),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.85,0),(w,.14,.71),PAILLE,BOIS,coupe=.025)
        m.bloc((0,.29,0),(w-.15,.09,.62),OLIVE,BOIS)
        if v==0:
            # Vase d'eau à bec étroit et anse, sans simulation.
            u=w*.18;profil(m,u,.925,0,[(0,.13),(.035,.19),(.17,.18),(.22,.11)],CUIVRE,FER,16)
            m.courbe([(u-.08,1.06,0),(u-.26,1.15,0),(u-.32,1.25,0)],.045,CUIVRE,FER,8)
            m.courbe([(u+.09,1.08,0),(u+.24,1.15,0),(u+.20,1.25,0),(u+.04,1.17,0)],.024,CUIVRE,FER,8)
            with m.repere(-w*.26,.925,0):plante(m,.125,.23,2)
        else:
            parchemin(m,-w*.22,.925,0,.51,.36,ouvert=True,teinte=OLIVE)
            cierge(m,w*.26,.925,0,.24,allume=True)
def lit(d,x,z,y,a,grand,v):
    m=d.lot("LitTeteFeuilleJardin" if grand else "LitPailleJardin","Mobilier")
    w,l=(1.87,2.21) if grand else (1.38,2.10)
    with place(d,m,x,z,y,w,l,1.18,a):
        for u in (-w*.45,w*.45):
            for zz in (-l*.44,l*.44):
                h=1.18 if zz<0 else .69
                m.taille_douce((u,h/2,zz),(.12,h,.13),NOYER,BOIS,coupe=.023)
        m.taille_douce((0,.37,0),(w,.26,l),NOYER,BOIS,coupe=.034)
        m.taille_douce((0,.58,0),(w-.17,.18,l-.16),IVOIRE,ÉTOFFE,coupe=.044,k=2)
        m.taille_douce((0,.706,.23),(w-.21,.086,l*.65),OLIVE if v==0 else PAILLE,ÉTOFFE,coupe=.034)
        for u in (-w*.22,w*.22) if grand else (0,):
            m.boule((u,.77,-l*.28),(w*.20,.09,.26),LIN,ÉTOFFE,18,8)
        m.taille_douce((0,.96,-l*.44),(w-.10,.35,.075),OLIVE,BOIS,coupe=.034)
        for u in (-w*.28,0,w*.28):
            m.face([(u-.055,.96,-l*.44+.046),(u,1.10,-l*.44+.046),(u+.055,.96,-l*.44+.046),(u,.81,-l*.44+.046)],PAILLE,BOIS)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("CadresJardinStylise","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.026)
        m.bloc((0,0,.007),(w-.08,h-.08,.02),PAILLE,ÉTOFFE)
        for k in range(5):
            u=(k-2)*w*.14;hh=(.37+.08*(k%3))*h
            m.courbe([(0,-h*.35,.023),(u*.52,-.03,.024),(u,hh-h*.22,.024)],.012,OLIVE,BOIS,4)
            m.face([(u-w*.05,hh-h*.22,.025),(u,hh-h*.06,.025),(u+w*.05,hh-h*.22,.025),(u,hh-h*.31,.025)],FEUILLES[(k+v)%5],ÉTOFFE)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisFeuillesJardin","Textiles")
    ton=(OLIVE,TERRE,PAILLE)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for j in range(6):
            zz=((j+.5)/6-.5)*l*.87
            for u in (-w*.28,w*.28):
                m.face([(u-w*.08,.039,zz),(u,.039,zz-l*.044),(u+w*.08,.039,zz),(u,.039,zz+l*.044)],LIN if v!=2 else OLIVE,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison du jardin intérieur, E00082",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Jardin intérieur",superpose=True,largeur_entree=.94,largeur_sortie=.90,portee=2.90,accueil=2.08,
        axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"d8e0c3","ambiant":"e6e8d3","energie":.47,"brume":"d0d6bb","densite":.0024,"lueur":.32})
    architecture(d)
    table(d,-3.78,-2.55,0,0,2.24)
    banc(d,-3.78,-.84,0,pi,2.26,0)
    tabouret(d,-3.78,-3.68,0,1)
    etagere(d,4.92,-2.60,0,pi/2,2.15,0)
    console(d,3.8,-5.80,0,0,2.30,0)
    etagere(d,-4.97,-6.27,0,-pi/2,2.15,2)
    pot(d,-2.25,-8.70,0,2,.29,.80)
    pot(d,5.08,-7.35,0,1,.28,.74)
    panneau(d,-1.47,2.04,-.30,pi,.48,.68,0);panneau(d,1.47,2.04,-.30,pi,.48,.68,1)
    panneau(d,-5.68,2.15,-5.92,-pi/2,.83,.68,2);panneau(d,5.68,2.15,-5.92,pi/2,.83,.68,1)
    tapis(d,0,-2.5,0,2.05,3.20,0)
    lit(d,-4.14,-1.84,H,pi,True,0)
    console(d,-4.35,-4.0,H,0,1.95,1)
    lit(d,4.18,-1.84,H,pi,False,1)
    console(d,4.24,-3.96,H,0,1.76,1)
    banc(d,0,-.84,H,pi,1.65,1)
    etagere(d,-4.93,-6.07,H,-pi/2,1.75,1)
    pot(d,5.2,-4.94,H,2,.24,.71)
    panneau(d,-1.24,H+1.90,-.30,pi,.45,.67,0);panneau(d,1.24,H+1.90,-.30,pi,.45,.67,1)
    panneau(d,-5.68,H+1.98,-5.92,-pi/2,.83,.68,2);panneau(d,5.68,H+1.98,-5.92,pi/2,.83,.68,1)
    tapis(d,0,-2.6,H,1.64,2.70,1)
    # Niveau haut : pousses, lecture, réserve et table de rempotage, aucune mécanique.
    console(d,-4.18,-.87,U,pi,2.12,0)
    etagere(d,-4.18,-3.97,U,0,2.12,2)
    banc(d,4.25,-1.00,U,pi,2.15,0)
    console(d,4.22,-3.95,U,0,2.06,1)
    banc(d,0,-.84,U,pi,1.65,1)
    etagere(d,-3.25,-10.80,U,0,2.26,0)
    etagere(d,3.7,-10.8,U,0,2.26,1)
    table(d,0,-9.6,U,0,2.14)
    pot(d,-5.05,-10.25,U,2,.29,.75)
    pot(d,5.05,-9.62,U,1,.27,.68)
    panneau(d,-1.24,U+1.90,-.30,pi,.45,.67,0);panneau(d,1.24,U+1.90,-.30,pi,.45,.67,1)
    panneau(d,-5.68,U+1.98,-5.92,-pi/2,.83,.68,2);panneau(d,5.68,U+1.98,-5.92,pi/2,.83,.68,1)
    panneau(d,0,U+2.03,-D+.30,0,1.20,.83,2)
    tapis(d,0,-2.6,U,1.64,2.70,2)
    for x,z,p,t,r,e in [(-3.78,-2.55,H,"f7e3bb",4.9,1.74),(0,-2.5,H,"f4e3bf",4.7,1.70),(4.1,-3.1,H,"e8edcc",4.8,1.75),
         (-4.2,-6.65,H,"e8edcc",4.65,1.52),(4.2,-6.8,H,"f2d9a8",4.7,1.58),
         (-4.0,-2.1,U,"ffe7bd",4.6,1.66),(0,-2.0,U,"f6ddbb",4.4,1.60),(4.1,-2.1,U,"f5e8c3",4.7,1.65),
         (-4.1,-2.15,U+H2,"f9e3c3",4.7,1.65),(0,-2.1,U+H2,"e6edc8",4.6,1.60),(4.2,-2.1,U+H2,"f1e4b7",4.7,1.65),
         (-3.5,-9.3,U+H2,"e7edcc",4.65,1.58),(2.8,-9.75,U+H2,"f8e4ba",4.7,1.60)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.28)
    stations=[("Entrée",0,-2.08,0),("Repas",-2.30,-2.55,0),("Pousses",3.70,-2.60,0),("Arrosoir",3.80,-4.70,0),("Rayonnage",-3.7,-6.27,0),
       ("Pied de volée",-4.75,ZA,0),("Palier",4.57,ZA,H),("Galerie",4.57,ZB,H),("Chambre feuille",-2.8,-2.23,H),("Chambre paille",2.93,-2.23,H),
       ("Palier deux",-4.75,ZB,U),("Boutures",-4.18,-2.20,U),("Lecture",3.4,-2.23,U),("Rempotage",0,-8.55,U),("Réserve",2.6,-9.62,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,0,1.34,-5.08,73),("repas",-2.30,-2.55,0,-3.78,1.06,-2.55,74),("pousses",3.70,-2.60,0,4.92,1.1,-2.60,73),("arrosoir",3.80,-4.70,0,3.8,1.08,-5.8,74),
      ("rayonnage",-3.70,-6.27,0,-4.97,1.14,-6.27,74),("montee",-4.75,ZA,0,0,1.92,ZA,74),("palier",4.57,ZA,H,4.57,H+1.2,-4.4,73),
      ("chambre-feuille",-2.8,-2.23,H,-4.14,H+1.05,-1.84,75),("chambre-paille",2.93,-2.23,H,4.18,H+1.05,-1.84,74),("montee2",4.57,ZB,H,0,H+1.75,ZB,75),
      ("boutures",-4.18,-2.20,U,-4.18,U+1.1,-.87,73),("lecture",3.4,-2.23,U,4.25,U+.95,-1.0,73),("rempotage",0,-8.55,U,0,U+1.12,-9.6,74),("reserve",2.6,-9.62,U,3.7,U+1.08,-10.8,74),("sortie",0,-4.3,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[-2.3,-2.55],[0,-2.55],[3.7,-2.6],[3.8,-4.7],[1.8,-4.7],[0,-6.27],[-3.7,-6.27],[-3.7,-7.9],[-4.75,-7.9],[-4.75,-10.15],[-3.6,-10.15,0],[3.45,-10.15,3.926073636],[4.57,-10.15,3.926073636],[4.57,-7.2,3.926073636],[4.57,-6.0,3.926073636],[2.93,-6.0,3.926073636],[2.93,-2.23,3.926073636],[0,-2.23,3.926073636],[-2.8,-2.23,3.926073636],[0,-2.23,3.926073636],[2.93,-2.23,3.926073636],[2.93,-6.0,3.926073636],[4.57,-6.0,3.926073636],[4.57,-7.2,3.926073636],[3.45,-7.2,3.926073636],[-3.6,-7.2,7.3262655070000005],[-4.75,-7.2,7.3262655070000005],[-4.75,-5.8,7.3262655070000005],[-2.7,-5.8,7.3262655070000005],[-2.7,-2.23,7.3262655070000005],[-4.18,-2.2,7.3262655070000005],[0,-2.23,7.3262655070000005],[3.4,-2.23,7.3262655070000005],[0,-2.23,7.3262655070000005],[-2.7,-2.23,7.3262655070000005],[-2.7,-5.8,7.3262655070000005],[-4.75,-5.8,7.3262655070000005],[-4.75,-7.2,7.3262655070000005],[-4.75,-8.55,7.3262655070000005],[0,-8.55,7.3262655070000005],[2.6,-8.55,7.3262655070000005],[2.6,-9.62,7.3262655070000005],[2.6,-8.55,7.3262655070000005],[0,-8.55,7.3262655070000005],[-4.75,-8.55,7.3262655070000005],[-4.75,-7.2,7.3262655070000005],[-3.6,-7.2,7.3262655070000005],[3.45,-7.2,3.926073636],[4.57,-7.2,3.926073636],[4.57,-10.15,3.926073636],[3.45,-10.15,3.926073636],[-3.6,-10.15,0],[-4.75,-10.15],[-4.75,-7.9],[0,-7.9],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00082");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
