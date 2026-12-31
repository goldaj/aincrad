"""E00057 - Logis du serment des voyageurs, invention non canonique."""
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
KEY="e00057";ID=100057;SCENE="E00057";NOM="Logis du serment des voyageurs"
W,D=16.889599835,8.324414009;H,H2=3.971617983,3.439635736
ANCHOR=(3321.932753448,1230.689794617);NORMAL=(-.362112696,.932134323)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e2d5c7";MAUVE="394e70";PRUNE="703b49";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b57b5f";FERNOIR="44413f";PIERRE="c4b197"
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
    m=d.lot("BalustresVoyageurs","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)


NUIT="394e70";GRENAT="703b49";AMBRE="b88c57";CUIR="956547";OR="c8a05d";SABLE="dccaab";BRUN="775139";FERNOIR="44494d"
A=-4.70;B=5.20;ZA=-6.66;ZB=-4.13;E=.89;U=H+H2
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.293899978,3.032630607,ferme=True,modele="Voyageurs",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=NUIT if n!=1 else GRENAT,lambris=1.02 if n==0 else .81,ep=.19)
    sol(d,X0,-2.85,Z1,Z0,teintes=PLANCHES)
    sol(d,-2.85,2.85,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.56,.54))
    sol(d,2.85,X1,Z1,Z0,teintes=("c3b19c","d3c4b1","cdb9a2","c6b7a4"),mat=GRÈS,module=(.54,.56))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=21,ouvert=False,retour=None,couleur=NUIT)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=18,ouvert=False,retour=None,couleur=GRENAT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=BRUN,portee=1.88,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=BRUN,portee=1.80,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=BRUN,portee=1.70,aisseliers=False)
    # Rez : arche attenante à la vestibule et salon ouvert ; étage supérieur sans cloison dans la trémie.
    mur(d,2.85,-2.54,4.69,H-.31,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.86,
        baies=[huis(.13,2.04,2.50,modele="Equipement")])
    mur(d,-2.85,-1.69,2.99,H-.32,a=pi/2,cloison=True,ep=.18,bois=GRENAT,lambris=.86,
        baies=[huis(.08,1.82,2.48,modele="Salon")])
    # Intimité de la suite, cloison avant uniquement et ouverture large de la galerie.
    mur(d,-2.83,-1.59,2.79,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=GRENAT,lambris=.70,
        baies=[huis(.04,1.77,2.35,modele="Suite")])
    # Deuxième niveau : coin lecture ouvert et exercice léger côté arrière, délimité par tapis/banquettes.
    m=d.lot("PanneauxRouteEscalier","Charpente")
    for x,z,y,hh,a in [(A+1.6,ZA+.872,0,H,0),(A+3.45,ZA+.872,0,H,0),(A+5.25,ZA+.872,0,H,0),(A+7.0,ZA+.872,0,H,0),(A+8.8,ZA+.872,0,H,0),
         (B-2.0,ZB+.872,H,H2,pi),(B-4.1,ZB+.872,H,H2,pi),(B-6.5,ZB+.872,H,H2,pi)]:
        t=abs(x-(A if y==0 else B))/(B-A)
        yy=y+.21+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT if y==0 else GRENAT,BOIS,coupe=.017)
        for k in range(5):m.bloc((x+(k-2)*.12,yy+.037*sin(k*1.1),z+.025),(.049,.052,.025),OR,BOIS)
        m.poutre((x-.27,yy-.10,z+.025),(x+.27,yy-.104,z+.025),.018,AMBRE,BOIS)
def etoile(m,x,y,z,r,ton,variant):
    pts=[(x+r*(1 if k%2==0 else .40)*cos(k*tau/10+variant*.2),y+r*(1 if k%2==0 else .40)*sin(k*tau/10+variant*.2),z)for k in range(10)]
    for k in range(10):m.face([(x,y,z),pts[k],pts[(k+1)%10]],ton,ÉTOFFE)
def banniere(d,x,y,z,a,w,h,v):
    m=d.lot("TenturesDeuxEtoiles","Ornement")
    with m.repere(x,y,z,a):
        m.bloc((0,0,-.013),(w,h,.019),GRENAT if v else NUIT,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,0,.001),(.038,h-.08,.012),OR,ÉTOFFE)
        etoile(m,-w*.22,h*.19,.007,min(w,h)*.18,AMBRE,0)
        etoile(m,w*.22,-h*.16,.007,min(w,h)*.16,SABLE,1)
        m.courbe([(-w*.27,-h*.21,.008),(-w*.02,-h*.04,.008),(w*.23,h*.17,.008)],.012,OR,BOIS,5)
        m.poutre((-w*.58,h*.50,.018),(w*.58,h*.50,.018),.039,BRUN,BOIS)
        for i in range(7):
            u=(i-3)*w*.13
            m.poutre((u,-h*.50,.004),(u,-h*.57,.004),.015,OR,ÉTOFFE)
def sac(m,w,h,d,ton,v):
    # Sac d'aventurier décoratif, souple et non fonctionnel, deux silhouettes distinctes.
    m.taille_douce((0,h*.39,-.025),(w,h*.74,d),ton,ÉTOFFE,coupe=min(w,d)*.13,k=2)
    m.boule((0,h*.68,-d*.10),(w*.44,h*.19,d*.43),CUIR,ÉTOFFE,16,8)
    for u in (-w*.28,w*.28):
        m.courbe([(u,h*.74,d*.44),(u,h*.50,d*.52),(u,h*.24,d*.48)],.027,CUIR,BOIS,7)
        m.taille_douce((u,h*.42,d*.48),(.10,.066,.028),OR,LAITON,coupe=.012)
    m.bloc((0,h*.28,d*.48),(w*.53,h*.24,.046),AMBRE if v else NUIT,ÉTOFFE)
    m.courbe([(-w*.16,h*.80,0),(-w*.10,h*.91,0),(w*.10,h*.91,0),(w*.16,h*.80,0)],.020,BRUN,BOIS,6)
def botte(m,ton,forme):
    m.taille_douce((0,.10,.079),(.20,.17,.35),ton,BOIS,coupe=.034,k=2)
    m.taille_douce((0,.28,-.04),(.19,.28,.19),melange(ton,.85),BOIS,coupe=.025,k=2)
    for y in (.22,.34):m.bloc((0,y,.065),(.20,.036,.03),OR if forme else AMBRE,BOIS)
def bouclier(m,w,h,ton,v):
    # Bouclier figuratif : forme arrondie ou écusson non fonctionnel.
    contour=[(-w*.50,h*.34),(-w*.40,h*.48),(w*.40,h*.48),(w*.50,h*.34),(w*.44,-h*.09),(w*.23,-h*.32),(0,-h*.50),(-w*.23,-h*.32),(-w*.44,-h*.09)] if v else [(w*.5*cos(k*tau/24),h*.5*sin(k*tau/24))for k in range(24)]
    n=len(contour);inner=[(u*.84,v0*.84)for u,v0 in contour]
    for k in range(n):
        j=(k+1)%n;u,v0=contour[k];a,b=contour[j];iu,iv=inner[k];ju,jv=inner[j]
        m.face([(u,v0,-.049),(a,b,-.049),(a,b,.052),(u,v0,.052)],BRUN,BOIS)
        m.face([(u,v0,.052),(a,b,.052),(ju,jv,.077),(iu,iv,.077)],OR,BOIS)
        m.face([(0,0,.082),(iu,iv,.077),(ju,jv,.077)],melange(ton,.92+.09*(k%3)),BOIS)
    etoile(m,-w*.17,h*.12,.085,w*.13,OR,0);etoile(m,w*.17,-h*.10,.085,w*.12,SABLE,1)
def equipement(d,x,z,y,a):
    m=d.lot("RangementDeuxPaquets","Mobilier")
    with place(d,m,x,z,y,3.06,.87,2.12,a):
        for u in (-1.43,1.43):
            m.taille_douce((u,1.03,-.05),(.18,2.06,.78),BRUN,BOIS,coupe=.027)
        m.bloc((0,1.11,-.36),(2.80,1.78,.09),NUIT,BOIS)
        for q in (.14,.64,2.02):m.taille_douce((0,q,0),(3.06,.12,.87),PIN,BOIS,coupe=.025)
        for j,u in enumerate((-.86,.86)):
            with m.repere(u,.708,.02):sac(m,.63,.79,.53,GRENAT if j else NUIT,j)
            for k in (-1,1):
                with m.repere(u+k*.14,.205,.08):botte(m,CUIR,j)
        with m.repere(-1.04,1.67,-.23):bouclier(m,.74,.72,NUIT,0)
        with m.repere(1.02,1.65,-.23):bouclier(m,.64,.79,GRENAT,1)
def coffre(d,x,z,y,a,w,ton,usage):
    m=d.lot("CoffresSanglesVoyage","Mobilier")
    with place(d,m,x,z,y,w,.76,.83,a):
        m.taille_douce((0,.34,0),(w-.04,.67,.73),ton,BOIS,coupe=.044,k=2)
        m.taille_douce((0,.71,0),(w,.18,.76),BRUN,BOIS,coupe=.046,k=2)
        for u in (-w*.30,w*.30):
            m.bloc((u,.35,.374),(.105,.61,.043),CUIR,BOIS)
            m.taille_douce((u,.48,.41),(.145,.10,.03),OR,LAITON,coupe=.018)
            m.bloc((u,.817,0),(.108,.025,.66),CUIR,BOIS)
        m.boule((0,.49,.413),(.052,.031,.023),OR,LAITON,10,5)
        if usage:
            with m.repere(-w*.20,.805,.01):linge(m,.48,.38,3)
def carte_table(m,w,h,variant):
    # Carte imaginaire des routes, sans texte canonique et sans duplication du mobilier cartographique.
    m.bloc((0,0,0),(w,.017,h),SABLE,ÉTOFFE)
    for i in range(3):
        v=(i-1)*h*.21
        m.courbe([((k/14-.5)*w*.86,.019,v+.05*sin(k*.60+i+variant))for k in range(15)],.012,GRENAT if i==1 else NUIT,BOIS,5)
    for i in range(5):
        u=(i-2)*w*.16
        m.boule((u,.028,.10*sin(i*.80+variant)),(.027,.018,.027),OR,BOIS,10,5)
def table_plan(d,x,z,y,a):
    m=d.lot("TablePlanificationVoyage","Mobilier")
    with place(d,m,x,z,y,2.78,1.31,1.03,a):
        for u in (-1.19,1.19):
            for v in (-.48,.48):
                m.taille_douce((u,.44,v),(.18,.88,.18),BRUN,BOIS,coupe=.028)
        m.bloc((0,.37,0),(2.43,.10,1.08),NUIT,BOIS)
        m.taille_douce((0,.91,0),(2.78,.16,1.31),PIN,BOIS,coupe=.033,k=2)
        with m.repere(-.15,1.002,0,.05):carte_table(m,1.39,.94,1)
        m.courbe([(.78,1.035,-.44),(.94,1.043,-.19),(1.18,1.03,-.03)],.023,BRUN,BOIS,6)
        for v in (-.26,.05,.37):
            m.poutre((.83,1.04,v),(1.17,1.04,v+.10),.020,OR,LAITON)
        with m.repere(-1.03,1.003,.14):sac(m,.32,.28,.28,CUIR,0)
def repas(d,x,z,y):
    m=d.lot("TableRepasSerment","Mobilier")
    with place(d,m,x,z,y,2.37,1.24,.91,0):
        for u in (-.96,.96):
            for v in (-.43,.43):profil(m,u,.03,v,[(0,.09),(.12,.10),(.25,.061),(.62,.074),(.77,.11)],BRUN,BOIS,14)
        m.taille_douce((0,.84,0),(2.37,.14,1.24),PIN,BOIS,coupe=.028,k=2)
        m.bloc((0,.915,0),(1.98,.024,.38),GRENAT,ÉTOFFE)
        for u in (-.75,.75):
            profil(m,u,.93,.12,[(0,.12),(.025,.17),(.062,.185)],IVOIRE,ÉMAIL,16)
            m.boule((u,.997,.12),(.116,.046,.10),"ba8648",GRÈS,14,7)
        vase(m,0,.927,-.14,.33,NUIT,anse=True)
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BancDeuxEtoiles","Mobilier")
    with place(d,m,x,z,y,w,.73,1.08,a):
        for u in (-w*.5+.15,w*.5-.15):
            m.taille_douce((u,.25,0),(.17,.48,.67),BRUN,BOIS,coupe=.025)
            m.poutre((u,.49,-.28),(u,1.05,-.32),.072,BRUN,BOIS)
        m.taille_douce((0,.5,0),(w,.13,.73),PIN,BOIS,coupe=.024)
        m.taille_douce((0,.80,-.31),(w-.07,.42,.09),NUIT,BOIS,coupe=.026)
        for j in range(3):
            u=(j-1)*w*.28
            m.boule((u,.63,.025),(w*.131,.078,.28),ton if j%2 else SABLE,ÉTOFFE,17,8)
            etoile(m,u,.81,-.258,.075,OR,j)
def tabouret(d,x,z,y,ton):
    m=d.lot("TabouretsSerment","Mobilier")
    with place(d,m,x,z,y,.57,.57,.56,0):
        for k in range(3):
            a=k*tau/3
            m.poutre((.23*cos(a),.04,.23*sin(a)),(.15*cos(a),.46,.15*sin(a)),.067,BRUN,BOIS)
        profil(m,0,.46,0,[(0,.24),(.04,.28),(.09,.24)],ton,BOIS,16)
def console(d,x,z,y,a,w,usage):
    m=d.lot("ConsolesSouvenirsDepart","Mobilier")
    with place(d,m,x,z,y,w,.70,.95,a):
        for u in (-w*.5+.10,w*.5-.10):
            m.taille_douce((u,.44,0),(.17,.86,.61),BRUN,BOIS,coupe=.026)
        m.taille_douce((0,.88,0),(w,.14,.70),PIN,BOIS,coupe=.025,k=2)
        m.bloc((0,.27,0),(w-.20,.10,.58),NUIT,BOIS)
        if usage==0:
            with m.repere(-w*.23,.946,0):sac(m,.37,.45,.37,CUIR,0)
            vase(m,w*.24,.946,.01,.28,NUIT,anse=True)
        elif usage==1:
            cierge(m,-w*.23,.946,.02,.28,allume=True)
            with m.repere(w*.20,.959,0):carte_table(m,.59,.42,2)
            with m.repere(0,.325,-.02):linge(m,.62,.44,2)
        else:
            cierge(m,w*.23,.946,.02,.28,allume=True)
            with m.repere(-w*.18,.946,0):linge(m,.52,.43,3)
def lit_double(d,x,z,y,a):
    m=d.lot("LitDoubleSermentTraverse","Mobilier")
    w,L=2.12,2.27
    with place(d,m,x,z,y,w+.15,L+.15,1.52,a):
        for u in (-w*.48,w*.48):
            for v in (-L*.47,L*.47):
                ht=1.45 if v<0 else .84
                m.taille_douce((u,ht*.5,v),(.17,ht,.17),BRUN,BOIS,coupe=.033)
                m.boule((u,ht+.025,v),(.099,.097,.097),AMBRE,BOIS,12,7)
            m.bloc((u,.34,0),(.17,.28,L),BRUN,BOIS)
        m.bloc((0,.50,0),(w-.15,.25,L-.17),SABLE,ÉTOFFE)
        for j in range(8):
            u=((j+.5)/8-.5)*w*.86
            m.boule((u,.68,L*.18),(w*.065,.096,L*.27),NUIT if j%2 else "53647c",ÉTOFFE,17,9)
        for u in (-w*.23,w*.23):m.boule((u,.70,-L*.27),(w*.20,.14,.245),IVOIRE,ÉTOFFE,18,8)
        m.taille_douce((0,1.01,-L*.47),(w-.08,.68,.14),GRENAT,BOIS,coupe=.048,k=2)
        for u in (-.34,.34):etoile(m,u,1.04,-L*.47+.077,.15,OR,int(u>0))
        m.bloc((0,.67,L*.47),(w-.10,.29,.12),BRUN,BOIS)
        # Deux bandes de textile, une couverture repliée.
        m.taille_douce((0,.74,L*.28),(w*.87,.085,.36),GRENAT,ÉTOFFE,coupe=.025,k=2)
def lecture(d,x,z,y,a):
    m=d.lot("PupitreLectureVoyage","Mobilier")
    with place(d,m,x,z,y,1.80,.70,.91,a):
        for u in (-.78,.78):m.taille_douce((u,.40,0),(.16,.78,.62),BRUN,BOIS,coupe=.025)
        m.taille_douce((0,.84,0),(1.80,.14,.70),PIN,BOIS,coupe=.024)
        with m.repere(-.20,.916,0):carte_table(m,.90,.48,2)
        cierge(m,.58,.915,.05,.25,allume=True)
        m.bloc((0,.30,0),(1.59,.10,.58),NUIT,BOIS)
        for u in (-.61,-.43,-.25):
            hh=.26+.03*(int(abs(u)*100)%3)
            m.taille_douce((u,.355+hh*.5,0),(.13,hh,.41),GRENAT if u<-.4 else MAUVE,BOIS,coupe=.012)
def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisDeuxChemins","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for s in (-1,1):m.bloc((s*(w*.5-.07),.031,0),(.08,.013,l-.04),SABLE,ÉTOFFE)
        for j in range(9):
            v=((j+.5)/9-.5)*l*.87
            for s in (-1,1):
                u=s*w*(.12+.04*sin(j*.8))
                m.bloc((u,.035,v),(.09,.014,.14),OR,ÉTOFFE)
        for s in (-1,1):
            u=s*w*.27;v=s*l*.28
            m.face([(u-.12,.039,v),(u,.039,v-.17),(u+.12,.039,v),(u,.039,v+.17)],SABLE,ÉTOFFE)

def mannequin(d,x,z,y):
    # Accessoire de jeu statique, aucune logique de combat ni mécanisme.
    m=d.lot("MannequinEntrainementSouple","Mobilier")
    with place(d,m,x,z,y,.84,.73,1.81,0):
        m.taille_douce((0,.12,0),(.84,.24,.71),BRUN,BOIS,coupe=.065,k=2)
        m.poutre((0,.24,0),(0,1.70,0),.106,BRUN,BOIS)
        m.boule((0,1.16,0),(.32,.43,.20),SABLE,ÉTOFFE,17,8)
        m.boule((0,1.67,0),(.18,.21,.17),CUIR,ÉTOFFE,17,8)
        for u in (-.17,.17):
            m.courbe([(u,.92,.16),(u,1.12,.20),(u,1.38,.13)],.024,CUIR,BOIS,6)
        for k in range(3):m.bloc((0,1.03+k*.11,.199),(.38,.022,.018),NUIT if k%2 else GRENAT,ÉTOFFE)
def rangement_mats(d,x,z,y):
    m=d.lot("RangementTapisEtEtoffes","Mobilier")
    with place(d,m,x,z,y,1.46,.65,.72,0):
        for u in (-.60,.60):m.taille_douce((u,.32,0),(.16,.62,.56),BRUN,BOIS,coupe=.025)
        m.taille_douce((0,.65,0),(1.46,.12,.65),PIN,BOIS,coupe=.024)
        for i in range(2):
            u=(i-.5)*.62
            m.fut((u-.24,.80,0),(u+.24,.80,0),.117,.117,GRENAT if i else NUIT,ÉTOFFE,16)
            for k in (-1,1):
                m.fut((u+k*.18-.02,.80,0),(u+k*.18+.02,.80,0),.122,.122,CUIR,BOIS,16)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison du serment des voyageurs, E00057",ANCHOR,NORMAL,ambiance="ferme",recul=2.15)
    d.plan.update(court="Serment des voyageurs",superpose=True,largeur_entree=1.28,largeur_sortie=1.22,portee=3.10,accueil=2.10,
      axe=[[0,0],[0,-2.10],[0,-4.70]],eclairage={"fond":"dfd2c5","ambiant":"e7e1d7","energie":.45,"brume":"d0c3bc","densite":.0024,"lueur":.32})
    architecture(d)
    console(d,1.98,-.84,0,pi,1.30,0)
    banc(d,-1.78,-.92,0,pi,1.03,SABLE)
    banniere(d,-1.69,2.18,-.28,pi,.67,.91,0)
    banniere(d,2.67,2.23,-4.20,pi/2,1.01,1.13,1)
    repas(d,-5.62,-2.18,0);banc(d,-5.62,-.91,0,pi,2.60,SABLE)
    tabouret(d,-5.98,-3.36,0,GRENAT);tabouret(d,-4.83,-3.36,0,NUIT)
    coffre(d,-7.64,-4.40,0,-pi/2,1.60,NUIT,0)
    banniere(d,-8.10,2.12,-4.20,-pi/2,.92,.95,0)
    equipement(d,7.36,-2.16,0,pi/2)
    table_plan(d,5.81,-4.84,0,0)
    tabouret(d,3.98,-4.84,0,GRENAT)
    coffre(d,5.10,-.87,0,pi,1.56,GRENAT,0)
    banniere(d,1.72,2.24,-.28,pi,.60,.81,0)
    tapis(d,0,-2.40,0,2.73,3.42,NUIT)
    tapis(d,-5.63,-2.19,0,2.95,2.56,GRENAT)
    # Etage 1 : la suite double à gauche et une galerie intime. Le chemin avant reste ouvert.
    lit_double(d,-5.84,-1.69,H,pi)
    coffre(d,-7.45,-1.40,H,pi,.79,NUIT,1)
    console(d,-3.85,-.97,H,pi,1.03,2)
    banniere(d,-5.06,H+1.93,-.28,pi,.63,.74,1)
    console(d,4.42,-.84,H,pi,1.80,1)
    banc(d,7.32,-1.35,H,pi/2,1.66,SABLE)
    coffre(d,7.29,-6.70,H,pi/2,1.34,GRENAT,0)
    banniere(d,8.13,H+2.10,-4.16,pi/2,.95,.77,0)
    tapis(d,.18,-1.66,H,2.84,2.16,NUIT)
    # Etage 2 : petite salle d'exercice/étirement (vide volontaire), coin lecture et cartes.
    lecture(d,-5.93,-.88,U,pi)
    banc(d,0,-.96,U,pi,2.14,SABLE)
    banc(d,-7.33,-2.71,U,-pi/2,1.75,SABLE)
    console(d,5.25,-.87,U,pi,1.76,1)
    banc(d,7.28,-2.25,U,pi/2,1.73,SABLE)
    coffre(d,-7.35,-6.74,U,-pi/2,1.46,NUIT,1)
    mannequin(d,2.50,-7.48,U);rangement_mats(d,-2.62,-7.48,U)
    banc(d,6.83,-6.69,U,pi/2,1.71,SABLE)
    banniere(d,-8.13,U+2.11,-4.14,-pi/2,.94,.88,1)
    banniere(d,8.13,U+2.12,-4.18,pi/2,.95,.89,0)
    banniere(d,-.05,U+1.94,-8.04,0,1.45,.95,1)
    tapis(d,-.15,-6.54,U,3.70,2.34,GRENAT)
    tapis(d,0,-1.67,U,2.68,2.02,NUIT)
    for x,z,p,t,r,e in [(-5.60,-2.66,H,"f4e2bf",4.9,1.77),(0,-2.72,H,"f3e5b7",5.2,1.76),(5.5,-2.90,H,"ede3c8",4.9,1.68),(-7.12,-5.05,H,"f3dfb9",4.18,1.42),
       (-5.60,-2.15,U,"f4e1b4",4.75,1.65),(0,-1.92,U,"f3e4bc",4.95,1.64),(6.20,-2.14,U,"e2e8df",4.55,1.55),(6.57,-6.56,U,"f6ddbc",4.40,1.40),
       (-6.14,-2.02,U+H2,"f4e3bf",4.75,1.66),(0,-1.82,U+H2,"e4e6d9",4.85,1.60),(6.11,-2.12,U+H2,"f3e0c3",4.5,1.60),
       (-.05,-6.49,U+H2,"e5e8dc",5.05,1.50)]:
        suspension(d,x,z,p-.80,p-.24,taille=.43,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.10,0),("Repas",-3.91,-2.18,0),("Equipement",6.13,-2.16,0),("Planification",3.55,-4.10,0),("Pied de volée",-5.72,ZA,0),
       ("Palier premier",6.22,ZA,H),("Galerie",6.22,ZB,H),("Suite",-3.9,-1.8,H),("Console",4.42,-1.91,H),
       ("Palier second",-5.72,ZB,U),("Lecture",-5.65,-2.04,U),("Salon",5.97,-2.24,U),("Entraînement",0,-6.44,U),("Repos haut",5.56,-6.69,U),("Mannequin",2.50,-6.31,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.10,0,0,1.38,-4.75,73),("repas",-3.91,-2.18,0,-5.62,1.13,-2.18,73),("equipement",6.13,-2.16,0,7.36,1.43,-2.16,74),
       ("planification",3.55,-4.10,0,5.81,1.02,-4.84,75),("montee",-5.72,ZA,0,.7,2.0,ZA,73),("palier",6.22,ZA,H,6.22,H+1.22,-3.5,73),("suite",-3.9,-1.8,H,-5.84,H+1.03,-1.69,75),
       ("console",4.42,-1.91,H,4.42,H+1.19,-.84,72),("montee2",6.22,ZB,H,.0,H+1.67,ZB,75),("palier2",-5.72,ZB,U,-2.7,U+1.12,-1.7,73),("lecture",-5.65,-2.04,U,-5.93,U+1.06,-.88,73),
       ("salon",5.97,-2.24,U,7.28,U+1.05,-2.25,73),("entrainement",0,-6.44,U,.70,U+1.15,-7.48,74),("mannequin",2.50,-6.31,U,2.50,U+1.18,-7.48,72),("repos",5.56,-6.69,U,6.83,U+1.05,-6.69,73),("sortie",0,-3.9,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.1],[-2.15,-1.72],[-3.91,-1.72],[-3.91,-2.18],[-3.91,-3.8],[-3.91,-4.67],[0,-4.67],[2.12,-2.41],[3.85,-2.41],[6.13,-2.16],[3.85,-2.41],[3.55,-4.1],[3.32,-4.1],[3.32,-5.50],[0,-5.50],[-5.72,-5.50],[-5.72,-6.66],[-4.7,-6.66,0],[5.2,-6.66,3.971617983],[6.22,-6.66,3.971617983],[6.22,-4.13,3.971617983],[6.22,-2.22,3.971617983],[4.42,-1.91,3.971617983],[2.15,-1.73,3.971617983],[-2.12,-1.73,3.971617983],[-3.9,-1.8,3.971617983],[-2.12,-1.73,3.971617983],[2.15,-1.73,3.971617983],[4.42,-1.91,3.971617983],[6.22,-2.22,3.971617983],[6.22,-4.13,3.971617983],[5.2,-4.13,3.971617983],[-4.7,-4.13,7.411253718999999],[-5.72,-4.13,7.411253718999999],[-5.72,-2.04,7.411253718999999],[-5.65,-2.04,7.411253718999999],[-3.3,-1.96,7.411253718999999],[3.38,-1.96,7.411253718999999],[5.97,-2.24,7.411253718999999],[6.03,-3.32,7.411253718999999],[6.03,-6.35,7.411253718999999],[5.56,-6.69,7.411253718999999],[0,-6.44,7.411253718999999],[-5.72,-6.44,7.411253718999999],[-5.72,-4.13,7.411253718999999],[-4.7,-4.13,7.411253718999999],[5.2,-4.13,3.971617983],[6.22,-4.13,3.971617983],[6.22,-6.66,3.971617983],[5.2,-6.66,3.971617983],[-4.7,-6.66,0],[-5.72,-6.66],[-5.72,-5.50],[0,-5.50],[0,-2.1]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00057");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
