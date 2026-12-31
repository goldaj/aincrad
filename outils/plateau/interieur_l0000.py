"""L0000 — Logette des cadres clairs, invention non canonique."""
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
KEY="l0000";ID=300000;SCENE="L0000";NOM="Logette des cadres clairs"
W,D=13.056486794,8.383678488;H,H2=3.899186998,3.188492998
ANCHOR=(3263.298530105,4584.735005299);NORMAL=(.216099026,.976371451)
CX=-4.208925363
X0,X1=CX-W/2+.24,CX+W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6e1d4";BLEUGRIS="708998";VERT="55766c";BLOND="ceae76";ERABLE="bca17c";BRUN="775e49";OR="c99d56";LIN="e5d8c3";FERNOIR="414a4c";PIERRE="d0c8b7";MIROIR="b3c5ca"
PLANCHES=("bcad91","c6b89b","bbad94","c9bc9e","c0b29a")
DALLES=("c4c6bf","b4bdb8","d0d0c6","bfc5bf","cacfc4")
A=.30;B=-7.55;ZS=-6.66;E=.88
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
def architecture(d):
    # Base véritable Logette5 : 9.328 × 6.304, échelles et position de seuil exactes.
    sx,sy,sz=1.399709133,.963,1.329898237
    xlo=CX-W/2+.12;xhi=CX+W/2-.12;a=-.10;b=-D+.12
    for n,y in ((0,0),(1,H)):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D
            cols=(-3.007,0,3.007) if cote%2==0 else (-1.566,1.566)
            baies=[]
            for k,u in enumerate(cols):
                if cote==0 and n==0 and k==2:continue
                xx=-u*(sx if cote%2==0 else sz)
                wy=(2.013*sy if n==0 else (2.31+3.287)*sy-H)
                baies.append(Baie(xx,1.235*(sx if cote%2==0 else sz),wy,1.59*sy,"journu",f"{'Avant' if cote%2==0 else 'Pignon'}{n}",VERT))
            if cote==0 and n==0:baies.append(huis(CX,2.583863060,2.770550999,ferme=True,modele="Cadres",couleur=VERT))
            ox,oz,largeur,angle=((CX,a,W-.24,pi),(xhi,(a+b)/2,D-.43,pi/2),(CX,b,W-.24,0),(xlo,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=VERT if n==0 else BLEUGRIS,lambris=.86 if n==0 else .70,ep=.18)
    sol(d,X0,-4.05,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.46,.51))
    sol(d,-4.05,X1,Z1,Z0,teintes=PLANCHES)
    # Dégagement continu du seuil à la grande table, coin travail sur le côté gauche.
    mur(d,-4.05,-2.16,4.0,H-.31,a=pi/2,cloison=True,ep=.17,bois=VERT,lambris=.81,
        baies=[huis(.13,1.82,2.45,modele="AtelierCadres")])
    sol(d,X0,X1,ZS+E,Z0,y=H,teintes=PLANCHES)
    sol(d,X0,B,ZS-E,ZS+E,y=H,teintes=PLANCHES);sol(d,A,X1,ZS-E,ZS+E,y=H,teintes=PLANCHES)
    sol(d,X0,X1,Z1,ZS-E,y=H,teintes=PLANCHES)
    escalier(d,A,B,ZS,1.57,H,n=21,ouvert=False,retour=None,couleur=VERT)
    m=d.lot("BalustresCadresClairs","Charpente")
    for bord in (ZS-E,ZS+E):
        with m.repere((A+B)/2,H,bord):garde(m,A-B,haut=1.02,barre=BLEUGRIS,ornes=False)
        d.bloc(((A+B)/2,H+.51,bord),(A-B,1.02,.09),plan=False)
    with m.repere(A,H,ZS,pi/2):garde(m,2*E-.22,haut=1.02,barre=BLEUGRIS,ornes=False)
    d.bloc((A,H+.51,ZS),(.11,1.02,2*E),plan=False)
    poutres(d,X0,X1,ZS+E+.15,Z0,H-.30,fermer=False,ton=ERABLE,portee=1.64,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=ERABLE,portee=1.58,aisseliers=False)
    mur(d,-4.05,-2.13,3.98,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=BLEUGRIS,lambris=.70,
        baies=[huis(.14,1.70,2.30,modele="Nuit")])
    m=d.lot("FregesCadreEscalier","Charpente")
    for u in (1.7,3.4,5.1,6.6):
        x=A-u;h=H*u/(A-B)
        yy=.20+h*.34
        m.taille_douce((x,yy,ZS+.90),(.71,.34,.038),BLEUGRIS,BOIS,coupe=.022)
        for k in (-1,0,1):m.bloc((x+k*.15,yy,ZS+.925),(.03,.24-.04*abs(k),.015),BLOND,BOIS)
def frame_shape(m,w,h,kind,ton,mirror):
    # Quatre baguettes en biseau avec chant sculpté ; formes rectangulaires et ovales distinctes.
    if kind==2:
        n=32;outer=[(w*.50*cos(k*tau/n),h*.50*sin(k*tau/n))for k in range(n)]
        inner=[(w*.39*cos(k*tau/n),h*.39*sin(k*tau/n))for k in range(n)]
    else:
        cut=.055 if kind==0 else .12
        outer=[(-w/2+cut,-h/2),(w/2-cut,-h/2),(w/2,-h/2+cut),(w/2,h/2-cut),(w/2-cut,h/2),(-w/2+cut,h/2),(-w/2,h/2-cut),(-w/2,-h/2+cut)]
        n=len(outer);inner=[(u*.76,v*.75)for u,v in outer]
    for k in range(n):
        j=(k+1)%n;u,v=outer[k];a,b=outer[j];iu,iv=inner[k];ju,jv=inner[j]
        m.face([(u,v,-.035),(a,b,-.035),(a,b,.025),(u,v,.025)],BRUN,BOIS)
        m.face([(u,v,.025),(a,b,.025),(ju,jv,.062),(iu,iv,.062)],melange(ton,.92+.09*(k%3)),BOIS)
        m.face([(iu,iv,.062),(ju,jv,.062),(ju,jv,.025),(iu,iv,.025)],OR if kind==1 else BRUN,BOIS)
    if mirror:
        # Verre/métal statique stylisé, pas de simulation de réflexion.
        for k in range(n):
            j=(k+1)%n;u,v=inner[k];a,b=inner[j]
            m.face([(0,0,.026),(u,v,.027),(a,b,.027)],melange(MIROIR,.91+.045*(k%5)),FER)
        m.face([(-w*.24,-h*.15,.029),(-w*.13,-h*.18,.029),(w*.24,h*.23,.029),(w*.16,h*.26,.029)],"dbe9e6",FER)
    if kind!=0:
        for i in range(8):
            a=i*tau/8;u=w*.445*cos(a);v=h*.445*sin(a)
            m.boule((u,v,.064),(.033,.035,.017),OR,LAITON,10,5)
def cadre_mur(d,x,y,z,a,w,h,kind,mirror):
    m=d.lot("CadresSculptesMurs","Ornement")
    with m.repere(x,y,z,a):
        frame_shape(m,w,h,kind,BLOND if kind else VERT,mirror)
def presentoir(d,x,z,y,a,w):
    m=d.lot("PresentoirCadresInclines","Mobilier")
    with place(d,m,x,z,y,w,.76,2.14,a):
        for u in (-w*.5+.09,w*.5-.09):
            m.taille_douce((u,1.02,-.26),(.15,2.04,.17),ERABLE,BOIS,coupe=.026)
            m.bloc((u,.15,0),(.20,.17,.72),VERT,BOIS)
        for k in (.16,.90,1.93):
            m.taille_douce((0,k,0),(w,.10,.76 if k<1 else .27),ERABLE,BOIS,coupe=.022)
        m.bloc((0,.24,.31),(w,.14,.12),VERT,BOIS)
        m.bloc((0,1.00,.31),(w,.14,.12),BLEUGRIS,BOIS)
        for i in range(3):
            u=(i-1)*w*.29
            with m.repere(u,.58,-.06):frame_shape(m,w*.26,.62,i%3,BLOND if i else VERT,i!=1)
            with m.repere(u,1.45,-.06):frame_shape(m,w*.25,.74,(i+1)%3,ERABLE if i%2 else BLEUGRIS,i!=0)
def etabli(d,x,z,y,a):
    m=d.lot("EtabliSculptureCadres","Mobilier")
    with place(d,m,x,z,y,2.61,1.28,1.04,a):
        for u in (-1.10,1.10):
            for v in (-.45,.45):
                m.taille_douce((u,.46,v),(.19,.91,.19),ERABLE,BOIS,coupe=.035)
        m.bloc((0,.38,0),(2.35,.105,1.08),VERT,BOIS)
        m.taille_douce((0,.94,0),(2.61,.14,1.28),BLOND,BOIS,coupe=.034,k=2)
        # Angles biseautés et baguettes démontées, disposition irrégulière sur surface.
        for v in (-.37,-.13,.14):
            m.taille_douce((-.72,1.036,v),(.85,.040,.085),BRUN,BOIS,coupe=.014)
            for i in range(5):m.bloc((-.72+(i-2)*.14,1.063,v),(.025,.013,.055),OR,BOIS)
        for u in (-.32,.19):
            m.taille_douce((u,1.036,.36),(.16,.055,.47),ERABLE,BOIS,coupe=.022)
        for v in (-.30,-.04,.22):
            m.poutre((.43,1.044,v),(.86,1.044,v+.07),.034,BRUN,BOIS)
            m.poutre((.86,1.044,v+.07),(1.04,1.044,v+.10),.021,OR,LAITON)
        m.bloc((.91,1.015,.43),(.52,.018,.32),LIN,ÉTOFFE)
        for i in range(5):m.bloc((.91,1.037,.43+(i-2)*.045),(.36,.008,.01),FERNOIR,BOIS)
def chaise(d,x,z,y,a,ton):
    m=d.lot("ChaisesCadreCreuse","Mobilier")
    with place(d,m,x,z,y,.67,.67,1.08,a):
        for u in (-.26,.26):
            for v in (-.27,.27):m.poutre((u,.04,v),(u*.83,.48,v*.83),.071,ERABLE,BOIS)
            m.poutre((u,.48,-.25),(u,.99,-.29),.058,BRUN,BOIS)
        m.taille_douce((0,.49,0),(.65,.12,.65),BLEUGRIS,BOIS,coupe=.024)
        m.boule((0,.59,.02),(.29,.067,.29),ton,ÉTOFFE,17,7)
        with m.repere(0,.84,-.27):frame_shape(m,.48,.32,0,BLOND,False)
def console(d,x,z,y,a,w,usage):
    m=d.lot("ConsolesPiedsFacettes","Mobilier")
    with place(d,m,x,z,y,w,.63,.94,a):
        for u in (-w*.5+.09,w*.5-.09):
            for v in (-.24,.24):
                profil(m,u,.02,v,[(0,.068),(.10,.091),(.22,.047),(.64,.063),(.75,.085)],ERABLE,BOIS,14)
        m.taille_douce((0,.855,0),(w,.143,.63),BLOND,BOIS,coupe=.022,k=2)
        m.bloc((0,.70,-.035),(w-.12,.155,.48),BLEUGRIS,BOIS)
        for u in (-w*.23,w*.23):m.boule((u,.72,.217),(.039,.025,.02),OR,LAITON,10,5)
        if usage==0:
            with m.repere(-w*.19,1.28,-.04):frame_shape(m,.52,.57,1,BLOND,True)
            vase(m,w*.22,.928,.05,.22,VERT,anse=True)
        elif usage==1:
            with m.repere(-w*.25,.928,.02):linge(m,.54,.42,3)
            cierge(m,w*.22,.928,.02,.28,allume=True)
        else:
            cierge(m,-w*.22,.928,.02,.25,allume=True)
            with m.repere(w*.22,1.16,-.05):frame_shape(m,.38,.42,2,VERT,True)
def coffre(d,x,z,y,a,w,ton):
    m=d.lot("CoffreMouluresCadre","Mobilier")
    with place(d,m,x,z,y,w,.65,.79,a):
        m.taille_douce((0,.34,0),(w,.67,.63),ton,BOIS,coupe=.037)
        m.taille_douce((0,.705,0),(w+.02,.14,.65),ERABLE,BOIS,coupe=.028,k=2)
        for u in (-w*.24,w*.24):
            with m.repere(u,.40,.340):frame_shape(m,w*.40,.37,0,BLOND,False)
        m.boule((0,.546,.349),(.046,.032,.026),OR,LAITON,10,5)
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BanquetteEncadreBleugris","Mobilier")
    with place(d,m,x,z,y,w,.73,1.12,a):
        for u in (-w*.5+.13,w*.5-.13):
            m.taille_douce((u,.25,0),(.15,.48,.68),ERABLE,BOIS,coupe=.027)
            m.poutre((u,.47,-.28),(u,1.08,-.32),.072,BRUN,BOIS)
        m.taille_douce((0,.49,0),(w,.14,.73),BLOND,BOIS,coupe=.028)
        m.taille_douce((0,.83,-.31),(w-.08,.41,.085),BLEUGRIS,BOIS,coupe=.027)
        for i in range(3):
            u=(i-1)*w*.28
            with m.repere(u,.83,-.262):frame_shape(m,w*.25,.28,0,BLOND,False)
            m.boule((u,.635,.03),(w*.136,.086,.28),ton if i%2 else LIN,ÉTOFFE,16,8)
def table_basse(d,x,z,y):
    m=d.lot("TableRepasOvalesClairs","Mobilier")
    with place(d,m,x,z,y,1.80,1.10,.83,0):
        for u in (-.68,.68):
            for v in (-.36,.36):profil(m,u,.03,v,[(0,.09),(.12,.10),(.26,.061),(.62,.073),(.71,.09)],ERABLE,BOIS,14)
        m.taille_douce((0,.766,0),(1.80,.13,1.10),BLOND,BOIS,coupe=.09,k=2)
        m.bloc((0,.838,0),(1.38,.023,.34),BLEUGRIS,ÉTOFFE)
        for u in (-.55,.55):
            profil(m,u,.854,.10,[(0,.12),(.025,.16),(.055,.175)],IVOIRE,ÉMAIL,16)
            m.boule((u,.914,.10),(.103,.047,.09),"bb8b55",GRÈS,14,7)
        vase(m,0,.853,-.17,.30,VERT,anse=True)
def poele(d,x,z,y,a):
    m=d.lot("PoeleCadreIvoire","Mobilier")
    with place(d,m,x,z,y,1.05,.82,2.10,a):
        m.taille_douce((0,.19,0),(1.05,.36,.82),PIERRE,GRÈS,coupe=.042)
        m.taille_douce((0,.72,0),(.90,.72,.73),IVOIRE,GRÈS,coupe=.041,k=2)
        m.taille_douce((0,1.12,0),(1.00,.11,.80),FERNOIR,FER,coupe=.023)
        m.taille_douce((0,.70,.377),(.52,.46,.048),FERNOIR,FER,coupe=.026)
        m.poutre((-.12,.76,.411),(.12,.76,.411),.027,OR,LAITON)
        for u in (-.13,0,.13):m.bloc((u,.59,.406),(.047,.063,.012),BRUN,FER)
        profil(m,.21,1.18,.03,[(0,.13),(.035,.18),(.20,.18),(.25,.13)],FERNOIR,FER,16)
        m.courbe([(.05,1.34,.03),(.0,1.48,.03),(.16,1.53,.03),(.31,1.53,.03),(.43,1.48,.03),(.37,1.34,.03)],.021,BRUN,BOIS,8)
        profil(m,-.25,1.18,-.21,[(0,.10),(.10,.084),(.84,.084),(.92,.10)],FERNOIR,FER,16)
def lit(d,x,z,y,a):
    m=d.lot("LitTeteCadreRayonne","Mobilier")
    with place(d,m,x,z,y,1.72,2.19,1.34,a):
        for u in (-.79,.79):
            for k in (-1,1):
                ht=1.27 if k<0 else .73
                m.taille_douce((u,ht*.5,k*1.01),(.16,ht,.16),ERABLE,BOIS,coupe=.036)
                m.boule((u,ht+.025,k*1.01),(.090,.091,.09),BLOND,BOIS,12,7)
            m.bloc((u,.31,0),(.16,.27,2.06),BRUN,BOIS)
        m.bloc((0,.46,0),(1.47,.23,1.90),LIN,ÉTOFFE)
        for i in range(7):
            u=((i+.5)/7-.5)*1.44
            m.boule((u,.63,.29),(.113,.09,.50),melange(BLEUGRIS,.90+.12*(i%3)),ÉTOFFE,16,8)
        for u in (-.35,.35):m.boule((u,.65,-.56),(.30,.12,.22),IVOIRE,ÉTOFFE,18,8)
        m.taille_douce((0,.96,-1.02),(1.41,.57,.13),VERT,BOIS,coupe=.035)
        with m.repere(0,.96,-.948):frame_shape(m,1.25,.43,0,BLOND,False)
        for i in range(6):m.bloc(((i-2.5)*.17,.96,-.883),(.045,.31-.025*abs(i-2.5),.016),BLOND,BOIS)
        m.bloc((0,.61,1.02),(1.42,.28,.13),BLEUGRIS,BOIS)
def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisCadresEmboites","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for k in (0,1):
            ww=w-(.15+k*.20);ll=l-(.15+k*.20)
            for s in (-1,1):
                m.bloc((s*ww*.5,.035,0),(.048,.014,ll),BLOND if k else LIN,ÉTOFFE)
                m.bloc((0,.035,s*ll*.5),(ww-.07,.014,.048),BLOND if k else LIN,ÉTOFFE)
        for i in range(3):
            u=(i-1)*w*.24
            for j in range(4):
                v=(j-1.5)*l*.18
                m.face([(u-.07,.044,v),(u,.044,v-.11),(u+.07,.044,v),(u,.044,v+.11)],LIN,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Logette d'atelier, L0000",ANCHOR,NORMAL,ambiance="ferme",recul=2.14)
    d.plan.update(court="Cadres clairs",superpose=True,largeur_entree=1.32,largeur_sortie=1.25,portee=3.12,accueil=2.10,
      axe=[[0,0],[0,-2.10],[0,-4.40]],eclairage={"fond":"d8e1de","ambiant":"e1e9e4","energie":.45,"brume":"cbd8d5","densite":.0024,"lueur":.32})
    architecture(d)
    # Entrée décalée, à droite. Banc bas et table à proximité du foyer.
    banc(d,-2.15,-.88,0,pi,2.38,LIN)
    table_basse(d,-2.26,-3.39,0)
    chaise(d,-2.20,-4.53,0,0,VERT)
    cadre_mur(d,-2.16,2.20,-.26,pi,.78,.73,2,True)
    cadre_mur(d,2.06,2.20,-4.19,pi/2,1.12,.91,1,True)
    poele(d,-9.60,-5.20,0,-pi/2)
    etabli(d,-6.78,-2.80,0,0)
    chaise(d,-7.18,-4.03,0,0,LIN)
    presentoir(d,-9.55,-2.04,0,-pi/2,2.29)
    coffre(d,-7.30,-.78,0,pi,1.48,BLEUGRIS)
    console(d,-5.20,-.81,0,pi,1.47,0)
    cadre_mur(d,-6.32,2.29,-.28,pi,1.14,.91,0,True)
    cadre_mur(d,-9.95,2.40,-4.20,-pi/2,.86,.75,2,True)
    cadre_mur(d,-4.26,2.26,-3.60,pi/2,.80,.62,0,False)
    tapis(d,-.14,-2.30,0,1.70,2.65,VERT)
    tapis(d,-7.02,-4.76,0,2.78,1.18,BLEUGRIS)
    # Étage privé : chambre en alcôve et salon à droite.
    lit(d,-7.17,-2.26,H,pi)
    coffre(d,-9.72,-2.52,H,-pi/2,1.35,VERT)
    console(d,-5.48,-.88,H,pi,1.38,1)
    banc(d,-8.84,-4.67,H,0,2.15,LIN)
    cadre_mur(d,-6.34,H+1.94,-.30,pi,.94,.85,1,True)
    cadre_mur(d,-10.48,H+1.92,-4.19,-pi/2,.91,.86,2,True)
    console(d,-2.00,-.88,H,pi,1.80,2)
    banc(d,1.37,-3.22,H,pi/2,2.35,LIN)
    table_basse(d,-.72,-3.15,H)
    chaise(d,-2.14,-3.22,H,-pi/2,VERT)
    cadre_mur(d,2.06,H+1.94,-4.50,pi/2,.87,.75,1,True)
    cadre_mur(d,-2.15,H+1.93,-.26,pi,.78,.65,2,False)
    cadre_mur(d,-4.22,H+1.82,-3.59,pi/2,.71,.64,0,True)
    tapis(d,-6.93,-3.93,H,2.50,1.24,BLEUGRIS)
    tapis(d,-1.20,-2.36,H,3.10,2.97,VERT)
    for x,z,p,t,r,e in [(-7.20,-2.62,H,"e5ecdf",4.9,1.82),(-1.66,-2.72,H,"f4e3bf",4.75,1.79),(-7.70,-4.80,H,"e8e4d8",4.20,1.48),
       (-7.15,-2.83,H+H2,"f5e1c4",4.75,1.68),(-1.12,-2.84,H+H2,"deece4",4.80,1.74),(-8.90,-5.08,H+H2,"e9e1d3",4.30,1.47)]:
        suspension(d,x,z,p-.76,p-.23,taille=.42,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.10,0),("Repas",-.72,-3.39,0),("Atelier",-4.82,-2.03,0),("Présentoir",-8.52,-2.04,0),("Foyer",-8.52,-5.20,0),("Console",-5.20,-1.62,0),("Pied de volée",1.24,ZS,0),
       ("Palier",-8.52,ZS,H),("Chambre",-5.75,-2.26,H),("Repos haut",-7.40,-4.27,H),("Salon",.60,-3.15,H),("Console haute",-1.96,-2.05,H)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.10,0,-1.60,1.30,-3.45,73),("repas",-.72,-3.39,0,-2.26,1.08,-3.39,73),("atelier",-4.82,-2.03,0,-6.78,1.13,-2.80,74),
       ("presentoir",-8.52,-2.04,0,-9.55,1.39,-2.04,73),("foyer",-8.52,-5.20,0,-9.60,1.24,-5.20,73),("console",-5.20,-1.62,0,-5.2,1.17,-.81,73),
       ("montee",1.24,ZS,0,-3.45,2.18,ZS,73),("palier",-8.52,ZS,H,-7.0,H+1.13,-3.8,73),("chambre",-5.75,-2.26,H,-7.17,H+1.09,-2.26,74),
       ("repos",-7.40,-4.27,H,-8.84,H+1.01,-4.67,73),("salon",.60,-3.15,H,-.72,H+1.08,-3.15,73),("console-haute",-1.96,-2.05,H,-2,H+1.26,-.88,73),("sortie",0,-3.8,0,0,1.35,-.10,73)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.10],[-.72,-3.39],[-.72,-2.15],[-3.20,-2.03],[-4.82,-2.03],[-5.20,-1.62],[-4.82,-2.03],[-5.03,-4.27],[-6.34,-5.16],[-8.52,-5.20],[-8.52,-2.04],
      [-8.52,-5.20],[-6.34,-5.16],[-4.72,-5.24],[-2.90,-5.24],[0,-5.24],[1.24,-5.24],[1.24,ZS],[A,ZS,0],[B,ZS,H],[-8.52,ZS,H],[-8.52,-5.54,H],
      [-7.40,-5.54,H],[-7.40,-4.27,H],[-6.12,-4.34,H],[-5.75,-2.26,H],[-4.82,-2.00,H],[-3.24,-1.99,H],[-2.55,-2.05,H],[-1.96,-2.05,H],[-1.10,-2.06,H],[.60,-2.15,H],[.60,-3.15,H],
      [.60,-4.45,H],[-.22,-4.67,H],[-3.11,-4.76,H],[-6.12,-4.76,H],[-7.40,-5.54,H],[-8.52,-5.54,H],[-8.52,ZS,H],[B,ZS,H],[A,ZS,0],[1.24,ZS],[1.24,-5.24],[0,-5.24],[0,-2.10]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_l0000");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
