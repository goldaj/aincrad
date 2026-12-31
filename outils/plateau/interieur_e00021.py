"""E00021 - Logis des filets bleus ; invention non canonique."""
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
from mobilier_interieur import lame,cierge,vase
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00021";ID=100021;SCENE="E00021";NOM="Logis des filets bleus"
W,D=21.835378111,9.745655174;H,H2=4.517413885,3.485278388
ANCHOR=(3173.782192230,1203.533512573);NORMAL=(-.327877517,.944720241)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
# Cotes historiques de mobilier/cloisons conservées ; surfaces jusqu'au-delà du biseau.
XF0,XF1=-W/2+.18,W/2-.18;ZF1=-D+.18
IVOIRE="dfdaca";BLEU="527b8f";LAGON="4c898a";PIN="c3a576";NOYER="725d45";CUIVRE="b57e52";CORDE="bca679";LIN="e1d3b5";TERRE="b87554";FERNOIR="394344";PIERRE="9ca5a1"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("819d9b","9baa9c","b6baab","9da7a1","abc6ba")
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
    sx,sz,sy=W/16.64,D/10.24,H/4.031
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+8+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and ((cote,n,i) in {(0,0,0),(0,0,4),(2,0,0),(2,0,3),(3,0,0),(1,0,1),(0,1,1),(0,1,3),(2,1,0)}):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          BLEU if n==0 else LAGON)

def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.965622268,3.072872457,ferme=True,modele="Filets",couleur=BLEU))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE if n else "d5dfd6",bois=LAGON if n==0 else BLEU,lambris=1.13 if n==0 else .78,ep=.19)
    sol(d,XF0,-3.0,ZF1,Z0,teintes=DALLES,mat=GRÈS,module=(.56,.52))
    sol(d,-3.0,3.1,ZF1,Z0,teintes=PLANCHES)
    sol(d,3.1,XF1,ZF1,Z0,teintes=("b49b77","c4ae8a","bb9e7a","c7b698"))
    mid=(Z1+Z0)/2;dl=Z0-Z1
    mur(d,-3.0,mid,dl,H-.301,a=pi/2,cloison=True,ep=.19,bois=LAGON,lambris=.97,
        baies=[huis(1.60,1.90,2.61,modele="Repas"),huis(-1.88,1.74,2.60,modele="Cuisine")])
    # À l'est, une demi-cloison laisse le volume de l'entrée ouvert (pas une pièce de vente).
    mur(d,3.1,-2.58,4.76,H-.301,a=pi/2,cloison=True,ep=.18,bois=BLEU,lambris=.91,
        baies=[huis(-.45,1.85,2.58,modele="Atelier")])
    # La montée décorée laisse un axe arrière libre vers le palier.
    pied=-1.60;sommet=7.65;z=-7.55;e=.92
    sol(d,XF0,XF1,z+e,Z0,y=H,teintes=PLANCHES)
    sol(d,XF0,pied,z-e,z+e,y=H,teintes=PLANCHES);sol(d,sommet,XF1,z-e,z+e,y=H,teintes=PLANCHES)
    sol(d,XF0,XF1,ZF1,z-e,y=H,teintes=PLANCHES)
    escalier(d,pied,sommet,z,1.65,H,n=24,ouvert=False,retour=None,couleur=LAGON)
    m=d.lot("GardeCorpsCordons","Charpente")
    for bord in (z-e,z+e):
        with m.repere((pied+sommet)/2,H,bord):garde(m,sommet-pied,haut=1.04,barre=LAGON,ornes=False)
        d.bloc(((pied+sommet)/2,H+.51,bord),(sommet-pied,1.02,.09),plan=False)
    with m.repere(pied,H,z,pi/2):garde(m,2*e-.22,haut=1.04,barre=LAGON,ornes=False)
    d.bloc((pied,H+.51,z),(.11,1.02,2*e),plan=False)
    # Panneaux de décrochement sur le côté extérieur de l'escalier à hauteur du rez:
    # motif de vagues en incrustation. Ne débordent jamais dans la montée.
    m=d.lot("RampeSoubassementOndes","Charpente")
    for i in range(9):
        x=pied+1.1+i*.82
        ht=max(.32,H*(x-pied)/(sommet-pied)-.17)
        if ht>.61:
            for j in range(3):
                y=ht*.43+(j-1)*min(.18,ht*.17)
                pts=[(x-.32+k*.08,y+.065*sin(k*.95+j),z+.87) for k in range(9)]
                m.courbe(pts,.014,PIN,BOIS,5)
    poutres(d,XF0,XF1,z+e+.18,Z0,H-.34,fermer=False,ton=NOYER,portee=1.80,aisseliers=True)
    poutres(d,XF0,XF1,ZF1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.76,aisseliers=True)
    mur(d,-3.0,mid,dl,H2-.175,y=H,a=pi/2,cloison=True,ep=.18,bois=BLEU,lambris=.78,
        baies=[huis(1.56,1.72,2.36,modele="Chambre"),huis(-1.90,1.65,2.36,modele="Linge")])
    mur(d,3.2,-2.68,4.95,H2-.175,y=H,a=pi/2,cloison=True,ep=.18,bois=BLEU,lambris=.75,
        baies=[huis(.13,1.72,2.36,modele="Lecture")])

def cordon(m,r=.15,ton=CORDE):
    # Anneaux torsadés autour d'une réservation, tous réellement tridimensionnels.
    for j in range(4):
        pts=[((r*(1-.14*j))*cos(i*tau/24),.029+j*.019+.009*sin(i*tau/8),(r*(1-.14*j))*sin(i*tau/24)) for i in range(25)]
        m.courbe(pts,.015,melange(ton,.85+.09*j),ÉTOFFE,6,cap=False)
    m.courbe([(r*.78,.058,0),(r*1.1,.10,-.08),(r*1.21,.06,-.18)],.012,ton,ÉTOFFE,6)
def flotteur(m,ton,variant):
    m.boule((0,.14,0),(.08,.14,.08),ton,BOIS,12,8)
    m.boule((0,.13,0),(.086,.033,.086),LIN,BOIS,12,6)
    m.poutre((0,-.015,0),(0,.31,0),.012,CORDE,ÉTOFFE)
def cadre_filet(d,x,y,z,a,w,h):
    m=d.lot("FiletMailleNoueeAuMur","Décors")
    with m.repere(x,y,z,a):
        # Maille en losange, bords arrimés, plis et cailloux factices.
        # Relief max 15 cm sur une paroi intérieure, ne traverse aucun cadre.
        m.poutre((-w*.5,h*.5+.03,.045),(w*.5,h*.5+.03,.045),.039,NOYER,BOIS)
        # Deux consoles bois du rail, sans déplacement du filet ni de ses cordes.
        fond=-.05 if y<H else -.07;arriere=fond-.008;avant=.048
        for u in (-w*.38,w*.38):
            m.taille_douce((u,h*.5+.03,(arriere+avant)*.5),(.068,.068,avant-arriere),NOYER,BOIS,k=0,coupe=.004)
        for k in (-1,1):
            m.poutre((k*w*.47,h*.50,.044),(k*w*.37,-h*.5,.13),.024,CORDE,ÉTOFFE)
        def p(i,j):
            u=(i/8-.5)*w*.83
            v=(j/8-.5)*h
            return (u+.044*sin(j*.92+i*.7),v-.038*sin(i*.52),.08+.06*sin(j*.5+i*.53)**2)
        for j in range(8):
            for i in range(8):
                if (i+j)%2==0:
                    m.poutre(p(i,j),p(i+1,j+1),.012,CORDE,ÉTOFFE)
                else:
                    m.poutre(p(i+1,j),p(i,j+1),.012,CORDE,ÉTOFFE)
                if i%2==0 and j%2==0:m.boule(p(i,j),(.018,.021,.018),CORDE,ÉTOFFE,8,5)
        for i in range(6):
            u=(i-2.5)*w*.143
            with m.repere(u,h*.48,.10):flotteur(m,TERRE if i%2 else BLEU,i)
        for k in (-1,1):
            m.courbe([(k*w*.3,-h*.48,.1),(k*w*.39,-h*.56,.11),(k*w*.46,-h*.62,.08)],.019,CORDE,ÉTOFFE,7)

def rame(m,L,ton):
    m.poutre((0,0,0),(0,L*.86,0),.028,PIN,BOIS)
    m.taille_douce((0,L*.905,0),(.19,L*.21,.055),ton,BOIS,coupe=.025,k=2)
    m.boule((0,.025,0),(.035,.045,.035),NOYER,BOIS,10,6)
    m.bloc((0,L*.82,.033),(.13,.05,.021),CUIVRE,BOIS)
def patere_rames(d,x,y,z,a):
    m=d.lot("RamesSuspenduesSupport","Décors")
    with m.repere(x,y,z,a):
        m.taille_douce((0,.04,-.012),(1.54,.18,.114),NOYER,BOIS,coupe=.023)
        for i in range(3):
            u=(i-1)*.49
            m.courbe([(u,.03,.044),(u,-.02,.16),(u,.1,.20)],.025,CUIVRE,LAITON,7)
            with m.repere(u,-.91,.145):rame(m,1.25+.13*i,(LAGON,TERRE,BLEU)[i])
def bande_flots(d,x,y,z,a,w,ton,dos=.0275):
    m=d.lot("FriseVaguesCarreaux","Décors")
    with m.repere(x,y,z,a):
        for j in range(7):
            u=((j+.5)/7-.5)*w
            m.taille_douce((u,0,(.0275-dos)*.5),(w/7-.014,.26,.0275+dos),LIN,BOIS,coupe=.013)
            pts=[(u+(k/10-.5)*w/7*.86,.062*sin(k*.8+j*.9),.041) for k in range(11)]
            m.courbe(pts,.013,ton,BOIS,6)
            m.boule((u,.086,.04),(.022,.022,.01),CUIVRE,BOIS,8,5)

def banc_coffre(d,x,z,y,a,w=2.62):
    m=d.lot("BancCoffreVagues","Mobilier")
    with place(d,m,x,z,y,w,.84,1.14,a):
        m.taille_douce((0,.26,0),(w-.06,.50,.77),PIN,BOIS,coupe=.033,k=2)
        m.taille_douce((0,.55,0),(w,.14,.83),NOYER,BOIS,coupe=.026)
        for j in range(6):
            u=((j+.5)/6-.5)*w*.90
            m.boule((u,.67,.02),(w*.07,.095,.35),LAGON,ÉTOFFE,15,7)
            m.bloc((u,.29,.394),(w/6-.035,.31,.045),BLEU,BOIS)
            m.courbe([(u-.12+k*.042,.28+.06*sin(k*.88+j),.43) for k in range(7)],.009,CUIVRE,LAITON,5)
        for s in (-1,1):
            m.poutre((s*(w*.5-.13),.49,-.30),(s*(w*.5-.13),1.10,-.35),.088,NOYER,BOIS)
        m.taille_douce((0,.91,-.382),(w-.07,.42,.09),BLEU,BOIS,coupe=.028)
        for s in (-1,1):
            m.boule((s*w*.27,.88,-.20),(.35,.25,.115),LIN if s<0 else TERRE,ÉTOFFE,18,8)

def cuisiniere(d):
    m=d.lot("CuisiniereContrefortsBleus","Mobilier")
    with place(d,m,-8.92,-6.53,0,3.28,1.50,3.85,-pi/2):
        m.taille_douce((0,.17,0),(3.25,.33,1.47),PIERRE,GRÈS,coupe=.035)
        m.bloc((0,1.03,-.53),(2.89,1.91,.22),"696459",BLOC)
        for s in (-1,1):
            for i in range(6):
                m.taille_douce((s*1.20,.36+i*.31,0),(.68,.30,1.31),melange(PIERRE,.91+.11*(i%3)),GRÈS,coupe=.029)
        m.taille_douce((0,2.23,-.03),(3.18,.27,1.41),PIERRE,GRÈS,coupe=.041)
        for j in range(5):
            m.taille_douce((0,2.46+j*.25,-.28),(2.72-j*.25,.24,.89),melange(PIERRE,.90+.12*(j%3)),GRÈS,coupe=.031)
        m.taille_douce((0,3.72,-.39),(1.31,.45,.73),PIERRE,GRÈS,coupe=.03)
        for j in range(5):
            m.poutre((-.55+j*.25,.41,-.16),(-.49+j*.25,.45,.30),.068,NOYER,BOIS)
        flamme(m,(0,.47,.02),.58,base="c15527",milieu="ffc15d",coeur="fff3bd")
        m.poutre((-1.03,1.77,.04),(1.02,1.77,.04),.035,FERNOIR,FER)
        m.poutre((.32,1.77,.04),(.32,1.29,.04),.022,FERNOIR,FER)
        m.courbe([(-.10,1.13,.04),(.0,1.33,.04),(.32,1.39,.04),(.64,1.33,.04),(.74,1.13,.04)],.027,FERNOIR,FER,8)
        profil(m,.32,.72,.04,[(0,.17),(.11,.35),(.34,.36),(.43,.34),(.45,.37)],FERNOIR,FER,24)
        # étagère de petites coupelles, flammes sous le chaudron.
        for s in (-1,1):
            vase(m,s*1.13,2.39,.16,.28,TERRE if s<0 else BLEU,anse=True)
    d.lumiere((-7.78,1.24,-6.53),"ffd2a1",4.55,1.55)
def planche_poisson(m):
    # Poisson décoratif stylisé en bois et émail alimentaire : volume de tête,
    # nageoires et queue, détail de table, pas arme ni créature vivante.
    m.boule((0,.045,0),(.24,.065,.09),"8d9f9e",ÉMAIL,18,9)
    m.boule((.19,.052,0),(.075,.049,.075),"788e8d",ÉMAIL,13,7)
    for k in (-1,1):
        m.face([(-.18,.04,0),(-.34,.04,k*.11),(-.31,.061,k*.07),(-.24,.053,0)],BLEU,ÉMAIL)
        m.boule((.212,.068,k*.060),(.017,.015,.010),FERNOIR,ÉMAIL,8,5)
    for j in range(5):
        u=(j-2)*.063
        m.poutre((u,.109,-.035),(u-.02,.101,.031),.005,LIN,ÉMAIL)
def table_cuisine(d):
    m=d.lot("TablePreparationMarqueterie","Mobilier")
    with place(d,m,-5.62,-6.45,0,2.57,1.21,.94,0):
        for s in (-1,1):
            for k in (-1,1):
                m.taille_douce((s*1.09,.425,k*.47),(.20,.84,.18),NOYER,BOIS,coupe=.031)
        m.bloc((0,.30,0),(2.35,.10,.95),PIN,BOIS)
        for j in range(5):
            z=(j-2)*.239
            m.taille_douce((0,.87,z),(2.57,.14,.234),melange(PIN,.93+.1*sin(j)),BOIS,coupe=.013)
        m.bloc((.35,.963,0),(.92,.065,.56),NOYER,BOIS)
        with m.repere(.35,1.008,0):planche_poisson(m)
        for j in range(3):
            u=-.95+j*.36
            profil(m,u,.946,.1,[(0,.10),(.036,.16),(.07,.18),(.083,.16)],LIN if j%2 else TERRE,ÉMAIL,18)
        vase(m,.99,.946,-.20,.23,BLEU,anse=True)
        for s in (-1,1):
            with m.repere(s*.70,.36,0):panier(m,.32,.26,anse=True,charge="pommes",teinte=CORDE)
def table_repas(d):
    m=d.lot("TableRepasGalets","Mobilier")
    with place(d,m,-6.40,-2.44,0,3.05,1.32,.89,0):
        for s in (-1,1):
            m.taille_douce((s*1.26,.39,0),(.26,.76,1.03),NOYER,BOIS,coupe=.049)
            m.bloc((s*1.26,.065,0),(.39,.13,1.24),PIN,BOIS)
        m.bloc((0,.37,0),(2.37,.13,.23),NOYER,BOIS)
        m.taille_douce((0,.81,0),(3.04,.16,1.33),PIN,BOIS,coupe=.038,k=2)
        m.bloc((0,.90,0),(2.31,.018,.49),LAGON,ÉTOFFE)
        for s in (-1,1):
            for u in (-.87,.87):
                profil(m,u,.91,s*.42,[(0,.105),(.036,.18),(.06,.18),(.075,.161)],LIN,ÉMAIL,19)
                m.bloc((u+.22,.915,s*.42),(.039,.031,.18),NOYER,BOIS)
        with m.repere(0,.91,0):panier(m,.32,.40,anse=True,charge="pommes",teinte=CORDE)
    for z,a in ((-3.66,0),(-1.22,pi)):banc_coffre(d,-6.40,z,0,a,2.62)

def atelier_filets(d):
    m=d.lot("EtabliReparationFilets","Mobilier")
    with place(d,m,6.20,-3.35,0,3.20,1.38,1.04,0):
        for s in (-1,1):
            m.taille_douce((s*1.39,.43,0),(.24,.84,1.09),NOYER,BOIS,coupe=.041)
            m.bloc((s*1.39,.09,0),(.35,.18,1.29),PIN,BOIS)
        m.bloc((0,.30,0),(2.90,.12,1.19),NOYER,BOIS)
        m.taille_douce((0,.95,0),(3.19,.18,1.37),PIN,BOIS,coupe=.027)
        with m.repere(-.86,1.047,-.19):cordon(m,.23)
        with m.repere(.90,1.047,.18):cordon(m,.19)
        for j in range(5):
            u=(j-2)*.17
            m.boule((u,1.098,-.14),(.067,.041,.046),BLEU if j%2 else TERRE,BOIS,12,7)
            m.bloc((u,1.10,-.14),(.037,.022,.077),LIN,BOIS)
        for j in range(3):
            u=-.31+j*.29
            m.poutre((u,1.066,.28),(u-.1,1.066,.47),.019,NOYER,BOIS)
            m.boule((u-.1,1.066,.47),(.027,.018,.021),CUIVRE,LAITON,8,5)
    m=d.lot("TabouretCordeTendue","Mobilier")
    with place(d,m,6.20,-5.01,0,.61,.61,.63,0):
        for i in range(4):
            a=i*tau/4+.48
            m.poutre((.25*cos(a),.02,.25*sin(a)),(.22*cos(a),.48,.22*sin(a)),.068,NOYER,BOIS)
        profil(m,0,.48,0,[(0,.25),(.068,.31),(.10,.29)],PIN,BOIS,15)
        with m.repere(0,.585,0):cordon(m,.23,CORDE)
    m=d.lot("EtagereFlotteursRames","Mobilier")
    with place(d,m,9.63,-6.23,0,3.15,.88,2.44,pi/2):
        for s in (-1,1):
            m.taille_douce((s*1.40,1.16,-.32),(.18,2.30,.18),NOYER,BOIS,coupe=.028)
            m.taille_douce((s*1.40,1.16,.33),(.18,2.30,.18),NOYER,BOIS,coupe=.028)
        for h in (.18,.82,1.50,2.38):
            m.taille_douce((0,h,0),(3.08,.14,.85),PIN,BOIS,coupe=.024)
        for j in range(4):
            u=(j-1.5)*.64
            with m.repere(u,.25,0):cordon(m,.22,CORDE if j%2 else LIN)
            with m.repere(u,.89,0):panier(m,.22,.20,anse=True,charge="pommes",teinte=CORDE)
            for i in range(3):
                with m.repere(u+(i-1)*.16,1.58,.04):flotteur(m,LAGON if i%2 else TERRE,i)
    # Rangement décoratif haut mais pas de traversée du plan de fenêtre.
    cadre_filet(d,3.24,2.52,-1.40,-pi/2,1.18,1.16)
    patere_rames(d,10.64,2.28,-4.58,pi/2)

def lit(d,x,z,y,a,grand=True):
    m=d.lot("LitTetePignonVagues","Mobilier")
    w=1.84 if grand else 1.15;L=2.18 if grand else 1.94
    with place(d,m,x,z,y,w+.18,L+.17,1.42,a):
        for s in (-1,1):
            for k in (-1,1):
                h=1.37 if k<0 else .72
                m.taille_douce((s*w*.49,h*.5,k*L*.47),(.153,h,.15),NOYER,BOIS,coupe=.035)
                m.boule((s*w*.49,h+.04,k*L*.47),(.105,.12,.10),PIN,BOIS,11,7)
            m.taille_douce((s*w*.49,.32,0),(.15,.26,L),NOYER,BOIS,coupe=.03)
        m.bloc((0,.45,0),(w-.10,.22,L-.15),LIN,ÉTOFFE)
        for j in range(7):
            u=((j+.5)/7-.5)*w*.92
            m.boule((u,.60,L*.21),(w*.072,.087,L*.245),melange(BLEU if grand else LAGON,.90+.12*sin(j*1.3)),ÉTOFFE,16,8)
        for s in (-1,1):
            m.boule((s*w*.22,.625,-L*.27),(w*.205,.135,.26),IVOIRE,ÉTOFFE,18,9)
        m.taille_douce((0,.89,-L*.47),(w+.07,.74,.12),NOYER,BOIS,coupe=.036,k=2)
        for j in range(7):
            u=((j+.5)/7-.5)*w*.9
            pts=[(u-.10+k*.033,.92+.09*sin(k*.93+j),-L*.47+.076) for k in range(7)]
            m.courbe(pts,.013,CUIVRE,LAITON,6)
        m.bloc((0,.59,L*.48),(w+.07,.28,.13),BLEU,BOIS)

def commode(d,x,z,y,a):
    m=d.lot("CommodePoigneesAnneaux","Mobilier")
    with place(d,m,x,z,y,2.15,.70,1.13,a):
        m.taille_douce((0,.51,0),(2.10,.95,.66),PIN,BOIS,coupe=.043,k=2)
        m.taille_douce((0,1.035,0),(2.16,.185,.70),NOYER,BOIS,coupe=.025)
        for j in range(3):
            h=.30+j*.28
            for s in (-1,1):
                m.taille_douce((s*.49,h,.347),(.94,.24,.06),LAGON,BOIS,coupe=.028)
                cercle(m,(s*.49,h,.393),(1,0,0),(0,1,0),.042,.009,CUIVRE,LAITON,12)
        with m.repere(-.48,1.13,0):linge(m,.72,.41,3)
        vase(m,.59,1.13,-.09,.28,BLEU,anse=True)
def table_lecture(d,x,z,y):
    m=d.lot("TableLectureRondeCordons","Mobilier")
    with place(d,m,x,z,y,1.32,1.32,.79,0):
        for i in range(3):
            a=i*tau/3+.26
            m.courbe([(.45*cos(a),.035,.45*sin(a)),(.26*cos(a),.28,.26*sin(a)),(.45*cos(a),.65,.45*sin(a))],.079,NOYER,BOIS,8)
        profil(m,0,.65,0,[(0,.60),(.083,.65),(.13,.61)],PIN,BOIS,16)
        m.bloc((-.14,.799,.15),(.39,.04,.48),BLEU,BOIS)
        m.bloc((-.14,.824,.15),(.35,.014,.43),LIN,ÉTOFFE)
        m.bloc((-.14,.83,.15),(.015,.016,.43),NOYER,BOIS)
        for j in range(7):
            z0=j*.048
            for s in (-1,1):m.poutre((s*.025-.14,.844,-.025+z0),(s*.14-.14,.844,-.025+z0),.003,NOYER,BOIS)
        cierge(m,.32,.795,-.17,.23,.028)
        with m.repere(-.34,.80,-.31):cordon(m,.105)

def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisCourantBrode","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.013,0),(w,.026,l),LIN,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.06),.033,0),(.048,.014,l-.05),ton,ÉTOFFE)
            m.bloc((0,.033,s*(l*.5-.06)),(w-.15,.014,.067),ton,ÉTOFFE)
        for i in range(4):
            for j in range(5):
                u=(i-1.5)*w*.18;v=(j-2)*l*.17
                pts=[(u+(.1*k-.25)*w*.24,.041,v+.065*sin(k*.88+i*.8+j)) for k in range(6)]
                m.courbe(pts,.012,ton,ÉTOFFE,5)
                m.boule((u,.043,v+.14),(.028,.01,.028),TERRE,ÉTOFFE,8,5)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Logis des filets bleus, E00021",ANCHOR,NORMAL,ambiance="ferme",recul=2.18)
    d.plan.update(court="Filets bleus",superpose=True,largeur_entree=1.23,largeur_sortie=1.19,portee=3.10,accueil=2.12,orientation_accueil=-1.374952115374697,
        axe=[[0,0],[0,-2.12],[0,-5.3]],eclairage={"fond":"c0d0cc","ambiant":"e2ebe2","energie":.45,"brume":"c6d6d0","densite":.0024,"lueur":.35})
    architecture(d)
    table_repas(d);cuisiniere(d);table_cuisine(d);atelier_filets(d)
    # Hall : frise, accessoires et motifs, aucun placage sur une fenêtre.
    bande_flots(d,-2.87,2.08,-1.32,-pi/2,1.40,LAGON,dos=.04)
    bande_flots(d,-2.87,2.10,-4.98,-pi/2,1.00,LAGON,dos=.04)
    bande_flots(d,2.98,2.02,-1.14,pi/2,1.22,BLEU,dos=.035)
    tapis(d,0,-3.16,0,2.30,4.18,LAGON)
    tapis(d,6.2,-3.33,0,3.62,3.35,BLEU)
    # Haut : chambres à l'ouest, lecture à l'est sur le palier clair.
    lit(d,-7.42,-2.12,H,pi,True)
    lit(d,-7.80,-6.42,H,0,False)
    commode(d,-9.61,-4.75,H,-pi/2)
    tapis(d,-5.62,-4.12,H,2.95,2.14,LAGON)
    banc_coffre(d,6.58,-1.25,H,pi,2.98)
    table_lecture(d,6.48,-3.25,H)
    commode(d,9.60,-5.14,H,pi/2)
    cadre_filet(d,3.36,H+2.05,-1.17,-pi/2,1.35,1.05)
    bande_flots(d,-3.13,H+2.15,-4.99,pi/2,1.05,BLEU,dos=.045)
    tapis(d,0,-3.6,H,2.62,4.14,BLEU)
    tapis(d,6.6,-3.12,H,3.55,3.02,LAGON)
    # Éclairage zoné suffisamment lisible : lumière de travail diffuse et chaleur du foyer.
    for x,z,y,plafond,ton,r,energie in [(-6.43,-2.48,0,H,"f7edc9",5.65,1.95),(-6.29,-6.53,0,H,"ffddb1",5.3,1.82),
        (0,-2.6,0,H,"e1efe7",5.52,1.86),(0,-5.33,0,H,"e6eddf",4.70,1.65),
        (6.2,-3.34,0,H,"ddf1eb",5.8,1.86),(9.05,-6.0,0,H,"f3e5bf",4.50,1.72),
        (-7.36,-3.22,H,H+H2,"f5e4c4",5.12,1.76),(-7.82,-6.22,H,H+H2,"e7ede2",4.65,1.68),
        (0,-3.52,H,H+H2,"e5eee5",5.5,1.68),(6.48,-3.24,H,H+H2,"f3e6c6",5.52,1.76),(8.85,-5.57,H,H+H2,"d9edea",4.25,1.60)]:
        cap=plafond-.22
        if y==H:
            if x==-7.36:
                bas=plafond-.288;haut=plafond-.175
                d.lot("Solives","Charpente").taille_douce((x,(bas+haut)*.5,z),(.32,haut-bas,.32),NOYER,BOIS,k=0,coupe=.004)
                cap=bas+.004
            else:
                cap=plafond-.176
        suspension(d,x,z,plafond-1.02,cap,taille=.49,rayon=r,niveau=energie,teinte=ton,mouvement=.42)
    stations=[("Entrée",0,-2.12,0),("Repas",-4.37,-2.44,0),("Cuisine",-3.95,-6.6,0),("Foyer",-7.40,-6.53,0),
      ("Atelier",4.05,-3.60,0),("Flotteurs",8.13,-6.2,0),("Départ volée",-2.30,-7.55,0),
      ("Palier",8.37,-7.55,H),("Lecture",4.75,-3.24,H),("Chambre",-5.25,-3.95,H),("Chambre arrière",-5.13,-6.53,H)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    vues=[("entree",0,-2.12,0,6.2,1.28,-3.35,73),("repas",-4.37,-2.44,0,-6.4,1.14,-2.44,73),
      ("preparation",-3.95,-6.6,0,-5.62,1.3,-6.45,70),("foyer",-7.40,-6.53,0,-8.92,1.65,-6.53,74),
      ("atelier",4.05,-3.60,0,6.20,1.25,-3.35,75),("flotteurs",8.13,-6.2,0,9.63,1.43,-6.23,71),
      ("montee",-2.30,-7.55,0,3.0,2.9,-7.55,73),("palier",8.37,-7.55,H,3.3,H+1.10,-4.65,74),
      ("lecture",4.75,-3.24,H,6.48,H+1.03,-3.25,72),("chambre",-5.25,-3.95,H,-7.42,H+1.15,-2.12,74),
      ("chambre-arriere",-5.13,-6.53,H,-7.80,H+1.12,-6.42,73),("sortie",0,-3.5,0,0,1.35,-.1,70)]
    for nom,x,z,y,tx,ty,tz,f in vues:d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.12],[-2.15,-3.25],[-4.37,-3.25],[-4.37,-2.44],[-4.37,-3.25],[-3.88,-3.25],[-3.88,-6.6],[-3.95,-6.6],[-3.95,-6.6],[-3.95,-5.17],[-7.4,-5.17],[-7.4,-6.53],[-7.4,-5.17],[-3.95,-5.17],[-3.95,-6.6],[-2.15,-6.6],[0,-5.15],[2.25,-2.95],[4.05,-3.0],[4.05,-3.6],[4.05,-5.7],[8.13,-6.2],[4.05,-5.7],[2.25,-5.7],[0,-5.3],[-2.3,-5.3],[-2.3,-7.55],[-1.6,-7.55,0],[7.65,-7.55,4.517413885],[8.37,-7.55,4.517413885],[8.37,-4.4,4.517413885],[4.75,-4.4,4.517413885],[4.75,-3.24,4.517413885],[2.2,-2.55,4.517413885],[-2.15,-3.25,4.517413885],[-5.25,-3.95,4.517413885],[-2.15,-3.25,4.517413885],[-2.15,-6.6,4.517413885],[-5.13,-6.53,4.517413885],[-2.15,-6.6,4.517413885],[-2.15,-3.25,4.517413885],[2.2,-2.55,4.517413885],[4.75,-3.24,4.517413885],[4.75,-4.4,4.517413885],[8.37,-4.4,4.517413885],[8.37,-7.55,4.517413885],[7.65,-7.55,4.517413885],[-1.6,-7.55,0],[-2.3,-7.55],[-2.3,-5.3],[0,-5.3],[0,-2.12]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00021");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
