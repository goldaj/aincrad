"""E00062 - Maison des anciens chemins, invention non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange,flamme
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase,parchemin
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00062";ID=100062;SCENE="E00062";NOM="Maison des anciens chemins"
W,D=20.929422955,10.557792849;H,H2=4.465683585,3.445367390
ANCHOR=(2712.295853271,1235.830063782);NORMAL=(-.347426664,.937707158)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="eee4ce";COBALT="6a8291";BLEUCLAIR="a0b0b3";TERRE="b88972";PIN="c49c64";NOYER="775039";MIEL="cfad68";FEUILLE="778557";LIN="ded1b1";FERNOIR="44413f";PIERRE="c4b197"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("c2b49d","d7c6ab","cbbda3","c5af91","ceb89e")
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
    typ="clos" if (i+40+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and (cote%2==1 or n>0 or cote==0):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          COBALT if n==0 else TERRE)

COBALT="6a8291";TERRE="b88972";BRUN="77533d";MIEL="d1ae76";SABLE="e0d1b3";SAUGE="828b70";A=2.20;B=-7.55;ZS=-8.68;E=.94
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.842577877,3.037684046,ferme=True,modele="AnciensChemins",couleur=COBALT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=COBALT if n==0 else TERRE,lambris=.92 if n==0 else .75,ep=.19)
    sol(d,X0,-3.35,Z1,Z0,teintes=PLANCHES)
    sol(d,-3.35,3.7,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.61,.59))
    sol(d,3.7,X1,Z1,Z0,teintes=("c3b099","c9b9a2","cdb9a2","c6b7a4"),mat=GRÈS,module=(.57,.58))
    mid=(Z1+Z0)/2;dl=Z0-Z1
    mur(d,3.7,mid,dl,H-.30,a=pi/2,cloison=True,ep=.18,bois=TERRE,lambris=.85,
        baies=[huis(2.07,2.04,2.55,modele="Repas"),huis(-2.20,1.88,2.48,modele="Cuisine")])
    # Deux piliers à chapiteaux sculptés encadrent la pièce de vie ouverte.
    m=d.lot("PiliersAnneauxSouvenirs","Architecture")
    for z in (-1.30,-5.75):
        m.taille_douce((-3.35,H*.47,z),(.39,H*.90,.40),BRUN,BOIS,coupe=.045)
        m.taille_douce((-3.35,.20,z),(.53,.40,.53),TERRE,BOIS,coupe=.029)
        m.taille_douce((-3.35,H-.27,z),(.59,.30,.56),COBALT,BOIS,coupe=.028)
        d.bloc((-3.35,H*.45,z),(.42,H*.90,.42))
    m.bloc((-3.35,H-.44,-3.525),(.37,.32,4.95),BRUN,BOIS)
    sol(d,X0,X1,ZS+E,Z0,y=H,teintes=PLANCHES)
    sol(d,X0,B,ZS-E,ZS+E,y=H,teintes=PLANCHES);sol(d,A,X1,ZS-E,ZS+E,y=H,teintes=PLANCHES)
    sol(d,X0,X1,Z1,ZS-E,y=H,teintes=PLANCHES)
    escalier(d,A,B,ZS,1.70,H,n=23,ouvert=False,retour=None,couleur=COBALT)
    m=d.lot("BalustresAnneauxSouvenirs","Charpente")
    for bord in (ZS-E,ZS+E):
        with m.repere((A+B)/2,H,bord):garde(m,A-B,haut=1.02,barre=COBALT,ornes=False)
        d.bloc(((A+B)/2,H+.51,bord),(A-B,1.02,.09),plan=False)
    with m.repere(A,H,ZS,pi/2):garde(m,2*E-.22,haut=1.02,barre=COBALT,ornes=False)
    d.bloc((A,H+.51,ZS),(.11,1.02,2*E),plan=False)
    poutres(d,X0,X1,ZS+E+.15,Z0,H-.34,fermer=False,ton=BRUN,portee=1.90,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=BRUN,portee=1.73,aisseliers=False)
    mur(d,-3.25,-3.85,7.40,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=COBALT,lambris=.72,
        baies=[huis(.93,1.78,2.42,modele="Chambre"),huis(-2.26,1.72,2.40,modele="Linge")])
    mur(d,3.75,-2.83,5.30,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=TERRE,lambris=.72,
        baies=[huis(.13,1.72,2.40,modele="Lecture")])
    m=d.lot("PanneauxCheminsFlanc","Charpente")
    for x in (-5.85,-4.05,-2.25,-.53,1.0):
        ht=H*(A-x)/(A-B);yy=.19+ht*.34
        m.taille_douce((x,yy,ZS+.912),(.82,.43,.037),COBALT,BOIS,coupe=.026)
        m.courbe([(x-.31+i*.062,yy+.065*sin(i*.84),ZS+.935)for i in range(11)],.014,MIEL,BOIS,6)
        for u in (-.24,.24):m.boule((x+u,yy-.11,ZS+.937),(.052,.031,.019),TERRE,BOIS,10,5)
def souvenir(m,w,h,variant,ton):
    m.taille_douce((0,0,-.045),(w+.07,h+.07,.079),BRUN,BOIS,coupe=.028,k=2)
    m.bloc((0,0,.010),(w,h,.019),SABLE,ÉTOFFE)
    # Relief in situ de paysages fictifs, sans copie de vues canon.
    for j in range(3):
        v=(j-1)*h*.18
        pts=[((i/12-.5)*w*.88,v+h*.085*sin(i*.64+j+variant),.026+j*.002)for i in range(13)]
        for i in range(12):
            u,vv,z=pts[i];a,b,_=pts[i+1]
            m.face([(u,-h*.43,z),(a,-h*.43,z),(a,b,z),(u,vv,z)],(BLEUCLAIR,SAUGE,TERRE)[(j+variant)%3],ÉTOFFE)
    for k in range(2):
        u=(k-.5)*w*.30
        m.boule((u,h*.31,.030),(.045,.044,.014),MIEL,BOIS,12,6)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("ReliefsSouvenirsDeRoute","Ornement")
    with m.repere(x,y,z,a):souvenir(m,w,h,v,COBALT)
def fauteuil_bascule(d,x,z,y,a,ton,v):
    m=d.lot("FauteuilsBasculeCourbes","Mobilier")
    with place(d,m,x,z,y,1.12,1.35,1.39,a):
        for u in (-.43,.43):
            pts=[(u,.098+.18*((i-6)/6)**2,(i-6)*.102)for i in range(13)]
            m.courbe(pts,.055,BRUN,BOIS,8)
            m.poutre((u,.15,-.39),(u,.58,-.32),.072,BRUN,BOIS)
            m.poutre((u,.15,.37),(u,.58,.30),.072,BRUN,BOIS)
            m.courbe([(u,.58,.29),(u,.77,.23),(u,.81,-.29)],.063,BRUN,BOIS,8)
            m.poutre((u,.53,-.30),(u,1.34,-.53),.063,BRUN,BOIS)
        m.taille_douce((0,.53,0),(.91,.13,.86),PIN,BOIS,coupe=.032,k=2)
        m.boule((0,.66,.01),(.42,.12,.38),ton,ÉTOFFE,18,8)
        m.boule((0,1.03,-.39),(.41,.34,.15),ton,ÉTOFFE,18,8)
        for k in range(4):
            u=(k-1.5)*.16
            m.boule((u,1.04,-.24),(.023,.026,.015),MIEL,BOIS,10,5)
        if v:
            m.taille_douce((.27,.73,.02),(.26,.09,.43),SABLE,ÉTOFFE,coupe=.025)
def table_jeu(d,x,z,y):
    m=d.lot("TableJeuDesChemins","Mobilier")
    with place(d,m,x,z,y,1.42,1.34,.73,0):
        for s in (-1,1):
            for k in (-1,1):m.poutre((s*.57,.04,k*.54),(s*.50,.60,k*.47),.068,BRUN,BOIS)
        m.taille_douce((0,.653,0),(1.42,.15,1.34),PIN,BOIS,coupe=.050,k=2)
        m.bloc((0,.741,0),(.93,.025,.91),BRUN,BOIS)
        for i in range(5):
            for j in range(5):
                u=(i-2)*.166;v=(j-2)*.166
                m.bloc((u,.757,v),(.159,.019,.159),SABLE if (i+j)%2 else COBALT,BOIS)
        for u,v,ton in [(-.31,-.31,TERRE),(-.15,-.12,TERRE),(.18,.32,TERRE),(.33,-.15,TERRE),(-.33,.16,COBALT),(.0,.0,COBALT),(.17,-.31,COBALT)]:
            profil(m,u,.769,v,[(0,.043),(.022,.052),(.056,.026),(.082,.036)],ton,BOIS,12)
        cierge(m,.58,.733,.43,.20,allume=True)
def buffet(d,x,z,y,a,w,usage):
    m=d.lot("BuffetsSouvenirsTiroirs","Mobilier")
    with place(d,m,x,z,y,w,.73,.98,a):
        m.taille_douce((0,.43,0),(w-.06,.82,.69),BRUN,BOIS,coupe=.037)
        for j in range(3):
            u=((j+.5)/3-.5)*(w-.12)
            m.taille_douce((u,.44,.352),((w-.24)/3,.49,.055),COBALT if j%2 else TERRE,BOIS,coupe=.022)
            cercle(m,(u,.49,.388),(1,0,0),(0,1,0),.038,.009,MIEL,LAITON,12)
        m.taille_douce((0,.91,0),(w+.01,.15,.73),PIN,BOIS,coupe=.028,k=2)
        if usage==0:
            with m.repere(-w*.27,1.003,0):panier(m,.23,.20,anse=False,charge="pommes",n=14)
            vase(m,w*.26,.991,0,.31,TERRE,anse=True)
            cierge(m,0,.991,-.03,.22,allume=False)
        elif usage==1:
            parchemin(m,-w*.22,.991,0,.53,.39,ouvert=False,teinte=COBALT)
            with m.repere(w*.20,.991,0):linge(m,.54,.42,3)
        else:
            cierge(m,-w*.27,.991,-.03,.28,allume=True)
            with m.repere(w*.23,1.30,-.04):souvenir(m,.38,.45,1,COBALT)
def foyer(d,x,z,y,a):
    m=d.lot("FoyerPierresEtTisons","Mobilier")
    with place(d,m,x,z,y,3.05,1.41,3.13,a):
        m.taille_douce((0,.13,.03),(3.05,.26,1.41),PIERRE,GRÈS,coupe=.041)
        m.bloc((0,1.02,-.58),(2.83,1.90,.14),"5b4b42",BLOC)
        for s in (-1,1):
            for j in range(6):m.taille_douce((s*1.10,.32+j*.29,0),(.63,.286,1.17),melange(PIERRE,.91+.08*(j%3)),GRÈS,coupe=.026)
        m.taille_douce((0,2.05,0),(3.00,.20,1.32),TERRE,GRÈS,coupe=.043,k=2)
        for j in range(4):m.taille_douce((0,2.24+j*.16,-.30),(2.65-.29*j,.15,.76),PIERRE,GRÈS,coupe=.025)
        m.taille_douce((0,2.93,-.33),(1.60,.39,.67),COBALT,GRÈS,coupe=.032)
        for i in range(5):
            m.poutre((-.48+i*.22,.28,-.20+.035*i),(-.32+i*.17,.35+.025*(i%3),.12+.08*sin(i)),.076+.008*(i%2),BRUN,BOIS)
        for i in range(10):m.boule(((i-4.5)*.095,.27+.018*(i%3),.08*sin(i*1.25)),(.065,.037,.06),"955438" if i%3 else "5d4237",GRÈS,9,5)
        for u in (-.56,.54):
            m.poutre((u,.23,-.33),(u,.23,.34),.043,FERNOIR,FER)
            m.poutre((u,.23,.28),(u,.47,.28),.042,FERNOIR,FER)
        for u,v,h in ((-.28,.01,.23),(-.05,.14,.37),(.23,-.06,.21)):
            flamme(m,(u,.39,v),h,base="963f24",milieu="d88938",coeur="f7c67b",brins=5)
        vase(m,-.90,2.16,-.02,.23,COBALT,anse=False)
        with m.repere(.92,2.43,-.10):souvenir(m,.43,.52,0,COBALT)
    d.lumiere(point((x,y,z),a,0,1.11,.75),"ffc68e",4.4,1.68)
def repas(d,x,z,y):
    m=d.lot("TableRepasPiedsFuseaux","Mobilier")
    with place(d,m,x,z,y,3.13,1.36,.91,0):
        for s in (-1,1):
            for k in (-1,1):profil(m,s*1.34,.02,k*.48,[(0,.10),(.12,.11),(.26,.062),(.65,.077),(.77,.11)],BRUN,BOIS,14)
        m.taille_douce((0,.84,0),(3.13,.14,1.36),PIN,BOIS,coupe=.035,k=2)
        for u in (-1.02,0,1.02):
            m.bloc((u,.915,.18),(.66,.021,.44),TERRE,ÉTOFFE)
            profil(m,u,.935,.18,[(0,.12),(.025,.17),(.062,.185)],IVOIRE,ÉMAIL,16)
            m.boule((u,1.001,.18),(.107,.047,.09),"ba8648",GRÈS,14,7)
        vase(m,-.47,.916,-.16,.33,TERRE,anse=True)
        with m.repere(.49,.918,-.13):panier(m,.20,.19,anse=False,charge="pommes",n=14)
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BancDossierFestonne","Mobilier")
    with place(d,m,x,z,y,w,.72,1.12,a):
        for u in (-w*.5+.14,w*.5-.14):
            m.taille_douce((u,.25,0),(.17,.48,.67),BRUN,BOIS,coupe=.025)
            m.poutre((u,.49,-.28),(u,1.06,-.32),.073,BRUN,BOIS)
        m.taille_douce((0,.50,0),(w,.13,.72),PIN,BOIS,coupe=.024)
        m.taille_douce((0,.81,-.31),(w-.07,.42,.09),COBALT,BOIS,coupe=.027)
        for j in range(4):
            u=((j+.5)/4-.5)*w*.86
            m.boule((u,.63,.03),(w*.113,.077,.27),ton if j%2 else TERRE,ÉTOFFE,16,8)
            m.boule((u,.83,-.255),(w*.085,.119,.027),MIEL,BOIS,14,7)
def tabouret(d,x,z,y,ton):
    m=d.lot("TabouretsAnciensChemins","Mobilier")
    with place(d,m,x,z,y,.60,.60,.56,0):
        for i in range(3):
            a=i*tau/3
            m.poutre((.24*cos(a),.04,.24*sin(a)),(.15*cos(a),.46,.15*sin(a)),.067,BRUN,BOIS)
        profil(m,0,.46,0,[(0,.25),(.04,.29),(.09,.25)],ton,BOIS,16)
def lit(d,x,z,y,a,grand,ton):
    m=d.lot("LitDoubleSouvenirs" if grand else "LitVisiteurCoffre","Mobilier")
    w=2.02 if grand else 1.22;L=2.23 if grand else 1.98
    with place(d,m,x,z,y,w+.15,L+.15,1.34,a):
        for u in (-w*.48,w*.48):
            for v in (-L*.47,L*.47):
                ht=1.25 if v<0 else .72
                m.taille_douce((u,ht*.5,v),(.16,ht,.16),BRUN,BOIS,coupe=.034)
                m.boule((u,ht+.025,v),(.09,.09,.09),MIEL,BOIS,12,7)
            m.bloc((u,.31,0),(.16,.27,L),BRUN,BOIS)
        m.bloc((0,.46,0),(w-.14,.23,L-.18),SABLE,ÉTOFFE)
        for i in range(7 if grand else 4):
            u=((i+.5)/(7 if grand else 4)-.5)*w*.86
            m.boule((u,.62,L*.18),(w*(.075 if grand else .114),.09,L*.25),melange(ton,.90+.12*(i%3)),ÉTOFFE,16,8)
        for u in ((-w*.22,w*.22) if grand else (0,)):
            m.boule((u,.64,-L*.27),(w*(.19 if grand else .34),.12,.22),IVOIRE,ÉTOFFE,17,8)
        m.taille_douce((0,.93,-L*.47),(w-.10,.54,.12),TERRE if grand else COBALT,BOIS,coupe=.03,k=2)
        for i in range(5 if grand else 3):
            u=(i-(2 if grand else 1))*w*.16
            m.bloc((u,.94,-L*.47+.068),(.068,.27-.035*abs(i-2),.016),MIEL,BOIS)
        m.bloc((0,.60,L*.48),(w-.12,.26,.12),BRUN,BOIS)
        if not grand:
            m.bloc((0,.25,L*.22),(w-.15,.23,.76),COBALT,BOIS)
            cercle(m,(0,.27,L*.61),(1,0,0),(0,1,0),.041,.009,MIEL,LAITON,12)
def console_lecture(d,x,z,y,a,w,v):
    m=d.lot("EcritoireAlbumsAnciens","Mobilier")
    with place(d,m,x,z,y,w,.70,.96,a):
        for u in (-w*.5+.12,w*.5-.12):
            m.taille_douce((u,.44,0),(.18,.86,.62),BRUN,BOIS,coupe=.027)
        m.taille_douce((0,.88,0),(w,.15,.70),PIN,BOIS,coupe=.028,k=2)
        m.bloc((0,.27,0),(w-.22,.11,.58),COBALT,BOIS)
        for i in range(5):
            u=-w*.32+i*.13;hh=.24+.035*(i%3)
            m.taille_douce((u,.33+hh*.5,0),(.10,hh,.35),COBALT if i%2 else TERRE,BOIS,coupe=.012)
            m.bloc((u,.33+hh*.62,.187),(.070,.049,.015),MIEL,BOIS)
        parchemin(m,-w*.17,.958,.02,.78,.45,ouvert=True,teinte=COBALT)
        cierge(m,w*.31,.957,-.02,.25,allume=True)
        if v:withling=False
        else:withling=True
        if withling:
            with m.repere(w*.22,.958,0):linge(m,.38,.32,2)
        else:vase(m,w*.22,.958,.04,.20,TERRE,anse=True)
def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisSouvenirsOndes","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.07),.031,0),(.07,.013,l-.04),SABLE,ÉTOFFE)
            m.bloc((0,.031,s*(l*.5-.07)),(w-.15,.013,.07),SABLE,ÉTOFFE)
        for j in range(6):
            v=((j+.5)/6-.5)*l*.76
            pts=[((i/18-.5)*w*.72,.041,v+.055*sin(i*.93+j)) for i in range(19)]
            m.courbe(pts,.012,MIEL,ÉTOFFE,5)
def cuisson(d,x,z,y,a):
    m=d.lot("FourneauFamilialPotsCuivre","Mobilier")
    with place(d,m,x,z,y,2.25,.95,2.05,a):
        m.taille_douce((0,.43,0),(2.20,.85,.92),PIERRE,GRÈS,coupe=.036,k=2)
        for u in (-.58,.58):
            m.taille_douce((u,.45,.474),(.74,.52,.06),FERNOIR,FER,coupe=.028)
            m.poutre((u-.14,.54,.52),(u+.14,.54,.52),.024,MIEL,LAITON)
        m.taille_douce((0,.92,0),(2.25,.15,.95),FERNOIR,FER,coupe=.026)
        for i,u in enumerate((-.52,.46)):
            profil(m,u,1.005,0,[(0,.16),(.025,.24),(.22,.27),(.29,.21)],"ae855b" if i else FERNOIR,FER,17)
            m.courbe([(u-.25,1.20,0),(u-.30,1.37,0),(u,1.47,0),(u+.30,1.37,0),(u+.25,1.20,0)],.020,BRUN,BOIS,8)
        m.taille_douce((-.90,1.53,-.25),(.20,1.05,.20),COBALT,GRÈS,coupe=.025)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des anciens chemins, sortie E00062",ANCHOR,NORMAL,ambiance="ferme",recul=2.18)
    d.plan.update(court="Anciens chemins",superpose=True,largeur_entree=1.38,largeur_sortie=1.32,portee=3.14,accueil=2.16,
      axe=[[0,0],[0,-2.16],[0,-5.3]],eclairage={"fond":"dfd6c6","ambiant":"e9e2d5","energie":.45,"brume":"e3d8c8","densite":.0024,"lueur":.32})
    architecture(d)
    buffet(d,2.18,-.97,0,pi,1.68,0)
    banc(d,-2.17,-.97,0,pi,1.28,SABLE)
    banc(d,-2.58,-6.14,0,-pi/2,1.42,SAUGE)
    panneau(d,-2.07,2.22,-.295,pi,.90,.77,0)
    panneau(d,3.515,2.14,-1.10,pi/2,.83,.76,0)
    panneau(d,3.515,2.17,-5.30,pi/2,1.11,.90,1)
    fauteuil_bascule(d,-6.38,-1.80,0,pi,COBALT,0)
    fauteuil_bascule(d,-8.12,-3.45,0,-pi/2,TERRE,1)
    table_jeu(d,-6.38,-3.45,0)
    foyer(d,-9.24,-6.60,0,-pi/2)
    buffet(d,-8.46,-1.03,0,pi,1.72,2)
    panneau(d,-6.30,2.24,-.295,pi,1.15,.88,2)
    panneau(d,-10.16,2.22,-4.40,-pi/2,.83,.78,1)
    tapis(d,-6.42,-3.25,0,3.96,3.60,COBALT)
    tapis(d,0,-2.51,0,2.96,3.32,TERRE)
    repas(d,6.83,-2.66,0)
    banc(d,6.83,-.93,0,pi,3.09,SABLE)
    tabouret(d,6.05,-3.84,0,COBALT);tabouret(d,7.63,-3.84,0,TERRE)
    cuisson(d,9.21,-6.85,0,pi/2)
    buffet(d,7.36,-9.39,0,0,2.46,0)
    panneau(d,10.16,2.35,-4.16,pi/2,.92,.78,1)
    tapis(d,6.74,-2.55,0,3.74,2.84,SAUGE)
    # Etage privé : chambre du couple, chambre d'amis, écritoires et banc près du palier.
    lit(d,-6.45,-2.20,H,pi,True,COBALT)
    buffet(d,-8.89,-1.30,H,pi,1.32,1)
    buffet(d,-4.69,-.90,H,pi,1.26,2)
    console_lecture(d,-6.42,-6.10,H,0,2.13,1)
    fauteuil_bascule(d,-9.08,-5.63,H,-pi/2,SAUGE,0)
    panneau(d,-3.43,H+2.01,-1.36,pi/2,.81,.74,2)
    panneau(d,-10.16,H+2.15,-5.05,-pi/2,1.03,.83,1)
    banc(d,1.96,-.95,H,pi,2.18,SABLE)
    banc(d,2.91,-5.80,H,pi/2,1.45,SAUGE)
    panneau(d,0,H+2.10,-10.25,0,1.10,.82,1)
    console_lecture(d,-1.57,-.93,H,pi,1.76,0)
    lit(d,7.27,-2.23,H,pi,False,TERRE)
    buffet(d,9.15,-1.24,H,pi,1.23,1)
    buffet(d,5.17,-.88,H,pi,1.20,2)
    fauteuil_bascule(d,9.12,-5.63,H,pi/2,COBALT,0)
    console_lecture(d,7.02,-7.81,H,0,2.06,1)
    panneau(d,3.565,H+1.94,-4.77,pi/2,.92,.79,1)
    panneau(d,10.16,H+2.10,-4.96,pi/2,1.02,.91,0)
    tapis(d,-6.52,-3.71,H,3.13,1.22,TERRE)
    tapis(d,0,-2.85,H,3.08,3.04,COBALT)
    tapis(d,6.92,-3.62,H,3.14,1.32,SAUGE)
    for x,z,p,t,r,e in [(-6.43,-3.50,H,"f4e3bf",5.2,1.81),(0,-2.92,H,"f3e5b7",5.4,1.76),(6.64,-3.03,H,"eee3c7",5.05,1.76),(-7.73,-6.92,H,"f4debd",4.9,1.58),(7.29,-7.22,H,"f4e1b5",5.0,1.63),
       (-6.40,-2.73,H+H2,"f5e1c4",5.0,1.66),(0,-2.95,H+H2,"e6e9d8",5.2,1.66),(7.15,-2.97,H+H2,"f3e1bf",5.0,1.63),(-7.20,-6.20,H+H2,"f2e5c7",4.75,1.48),(7.10,-7.11,H+H2,"eae4cf",4.63,1.41)]:
        suspension(d,x,z,p-.80,p-.24,taille=.43,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.16,0),("Jeu",-4.84,-3.45,0),("Foyer",-7.71,-6.60,0),("Repas",4.75,-3.16,0),("Cuisine",7.80,-6.85,0),("Réserve",7.36,-8.25,0),("Pied de volée",3.04,ZS,0),
       ("Palier",-8.52,ZS,H),("Lecture ouest",-7.84,-5.63,H),("Chambre",-4.92,-2.86,H),("Galerie",0,-2.8,H),("Chambre amis",5.32,-2.70,H),("Lecture est",7.77,-5.63,H),("Ecritoire",7.02,-6.67,H)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.16,0,-1.7,1.34,-5.8,73),("jeu",-4.84,-3.45,0,-6.38,.98,-3.45,74),("foyer",-7.71,-6.60,0,-9.24,1.37,-6.60,73),
       ("repas",4.75,-3.16,0,6.83,1.07,-2.66,74),("cuisine",7.80,-6.85,0,9.21,1.19,-6.85,73),("reserve",7.36,-8.25,0,7.36,1.16,-9.39,73),("montee",3.04,ZS,0,-2.0,2.6,ZS,73),
       ("palier",-8.52,ZS,H,-5.8,H+1.08,-5.95,75),("lecture",-7.84,-5.63,H,-8.66,H+1.09,-5.76,73),("chambre",-4.92,-2.86,H,-6.45,H+1.05,-2.20,73),
       ("galerie",0,-2.8,H,0,H+1.1,-.93,73),("amis",5.32,-2.70,H,7.27,H+1.05,-2.23,73),("lecture-est",7.77,-5.63,H,9.12,H+1.03,-5.63,73),("ecritoire",7.02,-6.67,H,7.02,H+1.05,-7.81,74),
       ("sortie",0,-3.50,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.16],[-2.45,-3.25],[-4.84,-3.45],[-4.84,-5.12],[-7.71,-6.60],[-4.84,-5.12],[-2.45,-4.70],[0,-4.70],[2.75,-3.16],[4.75,-3.16],[4.75,-5.50],[4.75,-7.43],[6.3,-7.43],[7.8,-6.85],[7.36,-8.25],[5.3,-7.43],[2.75,-7.43],[3.04,-7.41],[3.04,ZS],[A,ZS,0],[B,ZS,H],[-8.52,ZS,H],[-8.52,-7.40,H],[-7.84,-7.40,H],[-7.84,-5.63,H],[-7.84,-5.24,H],[-5.28,-5.24,H],[-4.92,-2.86,H],[-2.35,-2.92,H],[0,-2.8,H],[2.85,-2.70,H],[5.32,-2.70,H],[5.32,-5.52,H],[7.77,-5.63,H],[7.02,-6.67,H],[5.32,-6.67,H],[5.32,-2.70,H],[2.85,-2.70,H],[0,-2.8,H],[-2.35,-2.92,H],[-4.92,-2.86,H],[-5.28,-5.24,H],[-7.84,-5.24,H],[-7.84,-5.63,H],[-7.84,-7.40,H],[-8.52,-7.40,H],[-8.52,ZS,H],[B,ZS,H],[A,ZS,0],[3.04,ZS],[3.04,-7.41],[0,-5.3],[0,-2.16]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00062");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
