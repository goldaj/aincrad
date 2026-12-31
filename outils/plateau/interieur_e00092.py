"""E00092 - Maison des lettres d’or, invention non canonique."""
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
KEY="e00092";ID=100092;SCENE="E00092";NOM="Maison des lettres d’or"
W,D=23.064889633,10.725517328;H,H2=4.260436498,3.460422436
ANCHOR=(2463.707322388,1250.213675232);NORMAL=(-.591591097,.806238162)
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
VERT="456b56";OR="c4a66a";LIN="e3d2b1";NOYER="654638";IVOIRE="eee4ce";TERRE="b27d59";A=-3.9;B=5.1;ZA=-9.16;E=.89
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,3.132611212,3.050957659,ferme=True,modele="Negociants",couleur=VERT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=VERT if n==0 else NOYER,lambris=1.19 if n==0 else .89,ep=.19)
    sol(d,X0,-4,Z1,Z0,teintes=("b19b7b","ab8d6a","bd9d79","c8a47a"))
    sol(d,-4,4,Z1,Z0,teintes=("d0bc93","c7b38c","bea17e","ceb595"),mat=GRÈS,module=(.60,.55))
    sol(d,4,X1,Z1,Z0,teintes=("b19b7b","ab8d6a","bd9d79","c8a47a"))
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):
        sol(d,x0,x1,z0,z1,y=H,teintes=("ac875f","ae916a","bb9d76","bc9f77"))
    m=d.lot("BalustresNegoceLaiton","Charpente")
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.58,H,n=23,ouvert=False,retour=None,couleur=VERT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.90,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.78,aisseliers=False)
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for xw in (-4,4):
            mur(d,xw,-2.61,4.90,ht-.22,y=y,a=pi/2,cloison=True,ep=.18,bois=NOYER,lambris=1.06 if n==0 else .80,
                baies=[huis(.29,2.13,2.58 if n==0 else 2.45,modele=f"AlcoveNegoce{n}{int(xw>0)}")])
    m=d.lot("CartouchesEscalierNegoce","Ornement")
    for k in range(5):
        x=A+1.6+k*1.35;t=(x-A)/(B-A);yy=.24+H*t*.34
        m.taille_douce((x,yy,ZA+.888),(.81,.39,.04),VERT,BOIS,coupe=.021)
        m.face([(x-.22,yy,ZA+.915),(x,yy+.13,ZA+.915),(x+.22,yy,ZA+.915),(x,yy-.13,ZA+.915)],OR,BOIS)
def chaise(d,x,z,y,a,v):
    m=d.lot("FauteuilsNegoceTeteOvale","Mobilier")
    with place(d,m,x,z,y,.78,.77,1.20,a):
        for u in (-.26,.26):
            for zz in (-.24,.24):
                profil(m,u,.025,zz,[(0,.08),(.10,.071),(.24,.055),(.40,.078)],NOYER,BOIS,11)
            m.poutre((u,.43,-.30),(u,1.17,-.32),.072,NOYER,BOIS)
            m.poutre((u,.42,.23),(u,.72,.23),.065,NOYER,BOIS)
            m.poutre((u,.72,-.26),(u,.72,.23),.048,OR,BOIS)
        m.taille_douce((0,.48,0),(.78,.15,.77),VERT if v else LIN,ÉTOFFE,coupe=.047,k=2)
        m.boule((0,.88,-.303),(.29,.29,.047),VERT if v else LIN,ÉTOFFE,20,10)
        m.courbe([(.29*cos(k*tau/24),.88+.29*sin(k*tau/24),-.25)for k in range(25)],.022,OR,BOIS,6)
def grande_table(d,x,z,y,a,w):
    m=d.lot("TableNegoceTournageLaque","Mobilier")
    with place(d,m,x,z,y,w,1.43,.97,a):
        for u in (-w*.38,w*.38):
            for zz in (-.52,.52):
                profil(m,u,.03,zz,[(0,.12),(.08,.14),(.15,.09),(.30,.11),(.37,.08),(.55,.085),(.67,.13),(.77,.09)],NOYER,BOIS,15)
        m.taille_douce((0,.84,0),(w,.16,1.43),NOYER,BOIS,coupe=.045,k=2)
        m.bloc((0,.929,0),(w*.87,.022,.38),VERT,ÉTOFFE)
        for u in (-w*.32,0,w*.32):
            for zz in (-.43,.43):
                profil(m,u,.929,zz,[(0,.13),(.036,.17),(.058,.184)],IVOIRE,ÉMAIL,17)
                m.boule((u,.99,zz),(.097,.037,.091),OR,GRÈS,14,7)
        for u in (-w*.26,w*.26):cierge(m,u,.932,0,.37,allume=True)
        vase(m,0,.929,0,.42,VERT,anse=True)
def enfilade(d,x,z,y,a,w,v):
    m=d.lot("EnfiladeNegoceMarqueterie","Mobilier")
    with place(d,m,x,z,y,w,.77,1.03,a):
        m.taille_douce((0,.45,0),(w,.85,.73),NOYER,BOIS,coupe=.045,k=2)
        m.taille_douce((0,.94,0),(w,.16,.77),NOYER,BOIS,coupe=.037)
        for k in range(4):
            u=((k+.5)/4-.5)*w*.88
            m.taille_douce((u,.49,.374),(w*.20,.65,.062),VERT,BOIS,coupe=.025)
            for s in (-1,1):
                m.poutre((u-w*.078,.49+s*.23,.411),(u+w*.078,.49-s*.23,.411),.017,OR,BOIS)
            m.boule((u,.49,.42),(.039,.032,.024),OR,LAITON,10,5)
        if v:
            cierge(m,-w*.31,1.024,0,.29,allume=True)
            parchemin(m,w*.18,1.024,0,.60,.44,ouvert=True,teinte=VERT)
        else:
            for u in (-w*.29,w*.29):vase(m,u,1.024,0,.36,IVOIRE,anse=True)
            with m.repere(0,1.024,0):panier(m,.23,.18,anse=False,charge="pommes",n=15)
def bureau(d,x,z,y,a,w):
    m=d.lot("BureauNegocePupitreCourrier","Mobilier")
    with place(d,m,x,z,y,w,.88,1.05,a):
        for u in (-w*.41,w*.41):
            m.taille_douce((u,.43,0),(.16,.81,.76),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.84,0),(w,.17,.88),NOYER,BOIS,coupe=.04)
        m.bloc((0,.932,0),(w*.73,.025,.66),VERT,ÉTOFFE)
        parchemin(m,-w*.19,.949,.10,.82,.52,ouvert=True,teinte=OR)
        for k in range(4):
            u=w*.20+k*.04
            m.taille_douce((u,.96+k*.018,-.16),(.38,.022,.31),LIN if k%2 else TERRE,ÉTOFFE,coupe=.008)
        m.boule((w*.29,1.06,.22),(.08,.065,.08),OR,LAITON,12,6)
        cierge(m,w*.38,.934,-.18,.27,allume=True)
def etagere(d,x,z,y,a,w,v):
    m=d.lot("CabinetsNegoceLettres" if v==0 else "VaisseliersNegoceFins","Mobilier")
    with place(d,m,x,z,y,w,.69,2.04,a):
        for u in (-w*.5+.075,w*.5-.075):
            m.taille_douce((u,1.0,0),(.15,1.99,.65),NOYER,BOIS,coupe=.028)
        m.bloc((0,1.00,-.302),(w-.15,1.85,.07),VERT,BOIS)
        for j in range(3):
            yy=.21+j*.59
            m.taille_douce((0,yy,0),(w,.12,.69),NOYER,BOIS,coupe=.028)
            for k in range(4):
                u=((k+.5)/4-.5)*w*.78
                if v:vase(m,u,yy+.064,0,.28+.045*(k%2),LIN if k%2 else TERRE,anse=k%2==0)
                else:
                    for q in range(3):
                        uu=u+(q-1)*.12;hh=.32+.025*((q+j)%3)
                        m.taille_douce((uu,yy+.064+hh/2,0),(.11,hh,.40),(VERT,TERRE,LIN)[(k+q)%3],BOIS,coupe=.014)
        m.taille_douce((0,1.98,0),(w+.04,.14,.69),OR,BOIS,coupe=.026)
def lit(d,x,z,y,a,grand,v):
    m=d.lot("GrandLitNegoceRaisSculptes" if grand else "LitNegoceColonnesBasses","Mobilier")
    w,l=(2.18,2.39) if grand else (1.55,2.11)
    with place(d,m,x,z,y,w,l,1.48,a):
        for u in (-w*.45,w*.45):
            for zz in (-l*.44,l*.44):
                h=1.43 if zz<0 else .81
                profil(m,u,.015,zz,[(0,.079),(.15,.075),(h*.40,.058),(h*.73,.07),(h-.10,.076),(h,.06)],NOYER,BOIS,14)
                m.boule((u,h+.02,zz),(.085,.075,.085),OR,BOIS,12,7)
        m.taille_douce((0,.39,0),(w,.28,l),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.60,0),(w-.18,.18,l-.16),IVOIRE,ÉTOFFE,coupe=.044,k=2)
        m.taille_douce((0,.73,.23),(w-.21,.086,l*.65),VERT if v==0 else TERRE,ÉTOFFE,coupe=.034)
        for u in (-w*.22,w*.22) if grand else (0,):
            m.boule((u,.80,-l*.28),(w*.20,.09,.26),LIN,ÉTOFFE,18,8)
        m.taille_douce((0,1.10,-l*.44),(w-.13,.46,.085),NOYER,BOIS,coupe=.029)
        for k in range(6):
            u=((k+.5)/6-.5)*w*.79
            m.face([(u-.045,1.10,-l*.44+.046),(u,1.27,-l*.44+.046),(u+.045,1.10,-l*.44+.046),(u,.93,-l*.44+.046)],OR,BOIS)
def coffre(d,x,z,y,a,w):
    m=d.lot("CoffresNegoceFerruresFeuilles","Mobilier")
    with place(d,m,x,z,y,w,.75,.73,a):
        m.taille_douce((0,.31,0),(w,.59,.73),NOYER,BOIS,coupe=.035,k=2)
        m.taille_douce((0,.65,0),(w,.15,.75),VERT,BOIS,coupe=.045,k=2)
        for u in (-w*.30,w*.30):
            m.bloc((u,.32,.373),(.11,.59,.04),OR,LAITON)
        m.taille_douce((0,.42,.382),(.19,.21,.05),OR,LAITON,coupe=.024)
        m.boule((0,.42,.421),(.028,.037,.016),NOYER,BOIS,10,6)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("CartouchesArmoiriesFictives","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.026)
        m.bloc((0,0,.007),(w-.08,h-.08,.02),VERT if v%2==0 else TERRE,ÉTOFFE)
        m.face([(0,h*.36,.025),(-w*.26,h*.14,.025),(-w*.22,-h*.19,.025),(0,-h*.34,.025),(w*.22,-h*.19,.025),(w*.26,h*.14,.025)],OR,BOIS)
        for k in (-1,0,1):
            u=k*w*.11
            m.face([(u-w*.038,.02,.031),(u,h*.13,.031),(u+w*.038,.02,.031),(u,-h*.15,.031)],LIN,BOIS)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisNegoceCartouches","Textiles")
    ton=(VERT,TERRE,LIN)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for u in (-w*.46,w*.46):m.bloc((u,.031,0),(.05,.013,l-.05),OR,ÉTOFFE)
        for k in range(7):
            zz=((k+.5)/7-.5)*l*.82
            for u in (-w*.25,w*.25):
                m.face([(u-.095,.039,zz),(u,.039,zz-.095),(u+.095,.039,zz),(u,.039,zz+.095)],OR,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des lettres d’or, E00092",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Lettres d'or",superpose=True,largeur_entree=1.35,largeur_sortie=1.27,portee=2.90,accueil=2.08,
        axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"dfd6bf","ambiant":"e8e2d0","energie":.45,"brume":"d6d4bd","densite":.0024,"lueur":.35})
    architecture(d)
    # À droite, réception et repas privés.
    grande_table(d,7.63,-2.78,0,0,4.22)
    for x in (6.28,7.63,8.98):
        chaise(d,x,-1.44,0,pi,1)
        chaise(d,x,-4.10,0,0,1)
    etagere(d,10.72,-5.24,0,pi/2,2.54,1)
    enfilade(d,8.08,-9.78,0,0,3.54,0)
    # À gauche, cabinet de correspondance et salon calme.
    bureau(d,-7.72,-1.25,0,pi,3.10)
    chaise(d,-7.72,-2.42,0,0,0)
    etagere(d,-10.65,-4.04,0,-pi/2,2.55,0)
    enfilade(d,-7.70,-5.36,0,0,3.23,1)
    chaise(d,-9.29,-7.31,0,-pi/2,1);chaise(d,-6.75,-7.31,0,pi/2,0)
    coffre(d,-8.70,-9.79,0,0,2.60)
    enfilade(d,-2.70,-1.02,0,pi,1.67,1)
    enfilade(d,2.70,-1.02,0,pi,1.67,0)
    enfilade(d,-2.55,-6.10,0,0,2.02,1)
    panneau(d,-5.76,2.19,-D+.30,0,1.40,.89,0);panneau(d,5.76,2.19,-D+.30,0,1.40,.89,1)
    panneau(d,-2.74,2.18,-.30,pi,.60,.91,0);panneau(d,2.74,2.18,-.30,pi,.60,.91,1)
    panneau(d,-11.08,2.19,-5.30,-pi/2,.84,.91,0);panneau(d,11.08,2.62,-5.30,pi/2,.84,.91,1)
    panneau(d,3.83,2.21,-4.31,pi/2,.64,.91,0)
    tapis(d,0,-3.0,0,3.50,3.60,0)
    tapis(d,-8.0,-7.3,0,2.50,1.56,1)
    tapis(d,7.65,-2.78,0,5.25,2.64,0)
    # Chambres et cabinet central de nuit ; les coutumes n'impliquent pas de gameplay.
    lit(d,-7.74,-1.94,H,pi,True,0)
    coffre(d,-5.55,-.98,H,pi,1.48)
    meuble_x=-9.85
    enfilade(d,meuble_x,-4.35,H,0,2.15,1)
    chaise(d,-7.74,-4.58,H,0,1)
    lit(d,7.62,-1.94,H,pi,False,1)
    coffre(d,5.70,-.96,H,pi,1.54)
    bureau(d,9.96,-4.20,H,0,2.08)
    chaise(d,9.96,-3.08,H,pi,0)
    etagere(d,10.65,-7.36,H,pi/2,2.62,0)
    enfilade(d,-9.80,-9.66,H,0,2.70,0)
    bureau(d,0,-.96,H,pi,2.95)
    chaise(d,0,-2.14,H,0,0)
    etagere(d,-2.65,-5.30,H,0,1.92,0)
    enfilade(d,2.45,-6.18,H,0,2.82,1)
    chaise(d,0,-6.80,H,pi,1)
    panneau(d,-2.86,H+2.01,-.30,pi,.64,.91,0);panneau(d,2.86,H+2.01,-.30,pi,.64,.91,1)
    panneau(d,-11.08,H+2.05,-5.3,-pi/2,.84,.91,0);panneau(d,11.08,H+2.05,-5.3,pi/2,.84,.91,1)
    panneau(d,0,H+2.03,-D+.30,0,1.36,.98,0)
    panneau(d,-5.76,H+2.03,-D+.30,0,1.40,.89,0);panneau(d,5.76,H+2.03,-D+.30,0,1.40,.89,1)
    tapis(d,-7.70,-2.9,H,3.45,3.75,0);tapis(d,7.60,-2.9,H,2.42,3.45,1);tapis(d,0,-4.36,H,3.0,2.8,2)
    for x,z,p,t,r,e in [(0,-2.6,H,"f8e3b4",5.5,1.8),(-7.72,-2.3,H,"f6dfa9",5.3,1.80),(7.63,-2.9,H,"f8dfaf",5.5,1.82),
       (-8,-6.92,H,"f4ddb1",5.4,1.66),(0,-6.0,H,"f6e2bf",5.25,1.68),(8.2,-6.7,H,"f4e3b9",5.4,1.67),
       (-7.72,-2.3,H+H2,"f5e1b4",5.4,1.68),(0,-2.3,H+H2,"f3dfb2",5.3,1.69),(7.6,-2.3,H+H2,"f7e3be",5.4,1.70),
       (-8.2,-6.94,H+H2,"f5e1b9",5.4,1.66),(0,-6.3,H+H2,"f5dfb1",5.3,1.67),(8.2,-7.2,H+H2,"f4deaf",5.0,1.66)]:
        suspension(d,x,z,p-.83,p-.25,taille=.43,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.08,0),("Réception",4.99,-2.78,0),("Vaisselier",9.45,-5.24,0),("Cabinet",-6.12,-2.32,0),("Correspondance",-7.7,-3.57,0),("Salon",-7.95,-7.31,0),
       ("Pied de volée",-5.05,ZA,0),("Palier",6.16,ZA,H),("Galerie",6.16,-6.8,H),("Chambre verte",-6.10,-2.32,H),("Chambre terre",5.89,-2.32,H),
       ("Bureau",0,-3.38,H),("Cabinet de nuit",2.45,-4.8,H),("Archives",9.5,-7.36,H)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,0,1.35,-5.45,73),("reception",4.99,-2.78,0,7.63,1.07,-2.78,72),("vaisselier",9.45,-5.24,0,10.72,1.30,-5.24,74),("cabinet",-6.12,-2.32,0,-7.72,1.07,-1.25,72),("courrier",-7.7,-3.57,0,-7.72,1.08,-1.25,73),("salon",-7.95,-7.31,0,-9.29,1.08,-7.31,73),
      ("montee",-5.05,ZA,0,1,1.95,ZA,74),("palier",6.16,ZA,H,6.16,H+1.34,-5.4,74),("chambre-verte",-6.10,-2.32,H,-7.74,H+1.06,-1.94,74),("chambre-terre",5.89,-2.32,H,7.62,H+1.06,-1.94,74),
      ("bureau",0,-3.38,H,0,H+1.08,-.96,73),("nuit",2.45,-4.8,H,2.45,H+1.10,-6.18,73),("archives",9.5,-7.36,H,10.65,H+1.25,-7.36,73),("sortie",0,-4.3,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[4.99,-2.32],[4.99,-2.78],[4.99,-4.95],[9.45,-4.95],[9.45,-5.24],[4.99,-5.24],[4.99,-2.32],[0,-2.32],[-6.12,-2.32],[-6.12,-3.57],[-7.7,-3.57],[-6.12,-3.57],[-5.45,-3.57],[-5.45,-6.5],[-7.95,-6.5],[-7.95,-7.31],[-7.95,-6.50],[-5.45,-6.50],[-5.05,ZA],[A,ZA,0],[B,ZA,H],[6.16,ZA,H],[6.16,-6.8,H],[9.5,-6.8,H],[9.5,-7.36,H],[9.5,-6.8,H],[6.16,-6.8,H],[5.89,-2.32,H],[5.89,-2.96,H],[0,-2.96,H],[0,-3.38,H],[0,-2.96,H],[-6.10,-2.96,H],[-6.10,-2.32,H],[-6.10,-2.96,H],[0,-2.96,H],[2.45,-4.8,H],[2.45,-2.96,H],[5.89,-2.96,H],[5.89,-4.8,H],[6.16,-6.8,H],[6.16,ZA,H],[B,ZA,H],[A,ZA,0],[-5.05,ZA],[-5.65,-7.31],[0,-7.31],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00092");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
