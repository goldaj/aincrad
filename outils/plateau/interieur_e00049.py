"""E00049 : maison collective de voyageurs, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00049.py -- RACINE
"""
from math import cos,sin,pi,tau,exp
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange, exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,melange
from mobilier_variantes import Meuble,Palette,placer
CLE="e00049"; SCENE="RefugeE00049"
L,D=21.918577805,10.849103582
H0,H=3.736567434,3.109640011; H2=H0+H
SEUIL=(2364.281477356,1217.254931946)
DEHORS=(.580987106,-.813912761); DOOR_W,DOOR_H=2.976922226,2.741682607
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="586983"; MIEL="b49361"; CUIVRE="a68555"; IVOIRE="e3d8c6"; BOIS_D="72533c"; NOIX="514136"; LIN="d6c6ab"; BRIQUE="9c7156"; PIERRE="a8aaa4"
PAV=("a7aaa8","b3aeaa","a1a49d","b9b5ad")
LAMES=("bda585","c0a885","b29a7a","c5af90")
PALETTE=Palette("765840","bda17c",BLEU,CUIVRE,BRIQUE,IVOIRE)
LOGIS=Palette("634a40","b5a08c","556984","b19b73","bca086","e4d7ba")
TEINTES=("666f8a","9a7958","a3a99b","a37265","7c8b7b","cfb99f")


def bol(m,mode):
    ton=("bcae91","c6c8bf","9eadae")[mode%3]
    tour(m,(0,0,0),[(0,.095),(.04,.15),(.11,.18),(.14,.17),(.14,.145),(.075,.12),(.04,.08)],ton,ÉMAIL,16,boucher=False,nuance=.025)
    m.boule((0,.085,0),(.090,.039,.10),"bba971",GRÈS,10,5)

def pichet(m,mode):
    ton=("b99974","b9bca9","83999f")[mode%3]
    tour(m,(0,0,0),[(0,.10),(.04,.15),(.16,.18),(.28,.11),(.34,.10),(.37,.13),(.39,.12),(.39,.09),(.32,.08)],ton,ÉMAIL,18,boucher=False,nuance=.04)
    m.courbe([(.12,.29,0),(.25,.275,0),(.28,.15,0),(.21,.08,0),(.15,.08,0)],.029,ton,ÉMAIL,7)

def table_longue(m,mode):
    for x in (-1.20,1.20):
        for z in (-.43,.43):m.poutre((x,.035,z),(x*.95,.83,z*.86),.14,BOIS_D,BOIS)
        m.taille_douce((x,.28,0),(.17,.13,.95),NOIX,BOIS,coupe=.022)
    m.taille_douce((0,.33,0),(2.43,.13,.34),NOIX,BOIS,coupe=.035)
    m.taille_douce((0,.90,0),(3.20,.14,1.21),MIEL,BOIS,coupe=.07)
    for i in range(-1,2):
        m.courbe([(-1.51,.973,i*.29),(1.51,.973,i*.29)],.007,BOIS_D,BOIS,5)
    for j in range(2):
        for i in range(3):
            x=(i-1)*.86;z=(j-.5)*.49
            with m.repere(x,.974,z):bol(m,(i+j+mode)%3)
    with m.repere(.4,.974,0):pichet(m,mode)
    m.taille_douce((-.72,1.035,-.01),(.65,.10,.41),LIN,ÉTOFFE,coupe=.05)
    for k in range(3):
        m.boule((-.93+k*.2,1.096,-.01),(.08,.035,.075),"b78c50",GRÈS,10,5)

def banc_long(m,mode):
    for x in (-1.08,1.08):
        for z in (-.19,.19):m.poutre((x,.03,z),(x*.96,.44,z*.92),.10,BOIS_D,BOIS)
    m.taille_douce((0,.26,0),(2.14,.085,.18),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.49,0),(2.73,.14,.56),MIEL,BOIS,coupe=.045)
    m.taille_douce((0,.575,0),(2.55,.058,.49),TEINTES[mode%6],ÉTOFFE,coupe=.026)

def table_ronde(m,mode):
    tour(m,(0,0,0),[(0,.43),(.09,.43),(.19,.21),(.68,.16),(.78,.28),(.86,.95),(.97,.95)],NOIX,BOIS,28,boucher=True,nuance=.045)
    m.couronne(0,.93,0,.92,.017,CUIVRE,BOIS,28)
    for i in range(4):
        a=tau*i/4+.2
        with m.repere(.57*cos(a),.975,.57*sin(a),a):bol(m,(i+mode)%3)
    with m.repere(-.11,.975,.02):pichet(m,mode)
    m.taille_douce((.30,1.002,-.16),(.27,.052,.25),LIN,ÉTOFFE,coupe=.022)

def tabouret(m,mode):
    for a in range(3):
        t=tau*a/3
        m.poutre((.235*cos(t),.03,.235*sin(t)),(.15*cos(t),.43,.15*sin(t)),.083,BOIS_D,BOIS)
    m.fut((0,.43,0),(0,.50,0),.28,.28,NOIX,BOIS,14)
    m.fut((0,.50,0),(0,.55,0),.255,.255,TEINTES[mode%6],ÉTOFFE,16)

def foyer(m,mode):
    # Foyer de pierre décoratif en véritable niche, bois et braises irréguliers.
    m.taille_douce((0,.12,0),(3.04,.24,1.52),PIERRE,GRÈS,coupe=.085)
    for x in (-1.24,1.24):
        m.taille_douce((x,.88,-.08),(.52,1.50,1.24),PIERRE,GRÈS,coupe=.055)
        for j in range(3):
            m.taille_douce((x,.39+j*.45,.57),(.49,.38,.08),("b6b2a7","999b96")[j%2],GRÈS,coupe=.022)
    m.taille_douce((0,.85,-.56),(2.05,1.55,.20),"47413a",GRÈS,coupe=.028)
    m.taille_douce((0,1.67,-.03),(3.03,.24,1.28),PIERRE,GRÈS,coupe=.06)
    m.taille_douce((0,1.87,-.08),(3.14,.19,1.38),BOIS_D,BOIS,coupe=.055)
    # Poutre de hotte et souche réduite, sans simulation de feu.
    m.taille_douce((0,2.24,-.24),(2.35,.61,.90),"b9b2a5",GRÈS,coupe=.075)
    for x,z,ang in [(-.56,.04,.18),(.33,-.10,-.34),(.60,.17,.13)]:
        with m.repere(x,.32,z,ang):
            m.fut((-.35,0,0),(.35,0,0),.09,.065,"574335",BOIS,10)
            m.boule((-.33,.025,0),(.056,.067,.067),"a98658",BOIS,10,5)
    for i in range(7):
        x=-.66+.22*i;z=.11*sin(i*1.7)
        m.boule((x,.30+.022*(i%3),z),(.075,.043,.063),("854f37","bb7540","563d31")[i%3],GRÈS,9,5)
    for x in (-.88,.86):m.poutre((x,.27,.25),(x,.82,.25),.025,NOIX,FER)
    m.fut((-.90,.79,.25),(.90,.79,.25),.025,.025,NOIX,FER,10)
    with m.repere(.10,.34,-.24):
        tour(m,(0,0,0),[(0,.18),(.06,.27),(.32,.28),(.37,.23),(.37,.20),(.10,.17)],"55504a",FER,18,boucher=False,nuance=.03)

def buffet(m,mode):
    m.taille_douce((0,.94,-.31),(2.66,1.88,.10),NOIX,BOIS,coupe=.04)
    for x in (-1.27,1.27):
        m.taille_douce((x,.94,0),(.13,1.88,.68),BLEU,BOIS,coupe=.033)
    for y in (.16,.65,1.12,1.81):
        m.taille_douce((0,y,0),(2.63,.085,.71),MIEL,BOIS,coupe=.028)
    for x in (-.82,0,.82):
        m.taille_douce((x,.40,0),(.70,.40,.65),BOIS_D,BOIS,coupe=.045)
        cadre(m,x,.39,.344,.61,.31,.042,CUIVRE,profondeur=.026)
        m.boule((x,.42,.38),(.048,.027,.02),CUIVRE,LAITON,10,5)
    for i in range(5):
        x=(i-2)*.49
        with m.repere(x,.696,.05):bol(m,i)
    for i in range(4):
        x=(i-1.5)*.61
        with m.repere(x,1.166,.015):pichet(m,i)
    m.taille_douce((0,1.91,0),(2.73,.12,.76),NOIX,BOIS,coupe=.048)

def lit_superpose(m,mode):
    # Deux vraies couches, montants, échelle figurative, textiles différents.
    for x in (-.77,.77):
        for z in (-.98,.98):m.taille_douce((x,1.10,z),(.14,2.20,.14),BOIS_D,BOIS,coupe=.022)
    for j,y in enumerate((.47,1.48)):
        m.taille_douce((0,y,0),(1.60,.14,2.10),MIEL,BOIS,coupe=.055)
        m.taille_douce((0,y+.13,0),(1.46,.13,1.97),IVOIRE,ÉTOFFE,coupe=.055)
        m.taille_douce((0,y+.235,.30),(1.44,.115,1.24),TEINTES[(j+mode)%6],ÉTOFFE,coupe=.06)
        m.taille_douce((0,y+.235,-.70),(.89,.16,.43),LIN,ÉTOFFE,coupe=.085)
        for i in range(5):
            z=-.21+i*.23
            m.courbe([(-.69,y+.30,z),(0,y+.30,z+.035),(.69,y+.30,z)],.009,IVOIRE,ÉTOFFE,5)
        for z in (-.98,.98):m.taille_douce((0,y+.28,z),(1.60,.46,.075),BOIS_D,BOIS,coupe=.028)
    # Retenues hautes et échelle latérale ; pas de gameplay d'escalade.
    for z in (-.63,.24):m.taille_douce((.78,1.89,z),(.075,.44,.60),NOIX,BOIS,coupe=.026)
    for x in (-.56,-.27):m.poutre((x,.01,1.13),(x,1.85,.99),.075,BOIS_D,BOIS)
    for y in (.26,.56,.86,1.16,1.46):m.poutre((-.56,y,1.10-.075*y),(-.27,y,1.10-.075*y),.061,MIEL,BOIS)
    m.taille_douce((0,2.18,-.99),(1.65,.10,.15),NOIX,BOIS,coupe=.035)

def casiers(m,mode):
    # Casier quatre occupants, niches et boîtes individuelles à poignées.
    m.taille_douce((0,.94,-.31),(2.50,1.88,.10),NOIX,BOIS,coupe=.035)
    for x in (-1.20,-.61,0,.61,1.20):m.taille_douce((x,.94,0),(.10,1.88,.68),MIEL,BOIS,coupe=.025)
    for y in (.10,.49,1.26,1.81):m.taille_douce((0,y,0),(2.50,.085,.70),BOIS_D,BOIS,coupe=.027)
    for i in range(4):
        x=(i-1.5)*.60
        m.taille_douce((x,.30,.015),(.50,.29,.55),TEINTES[(i+mode)%6],BOIS,coupe=.032)
        cadre(m,x,.31,.31,.41,.22,.025,CUIVRE,profondeur=.022)
        m.boule((x,.31,.34),(.055,.025,.023),NOIX,BOIS,10,5)
        for j in range(2):
            m.taille_douce((x,.56+j*.10,.04),(.45,.095,.46),(LIN,TEINTES[(i+mode)%6])[j],ÉTOFFE,coupe=.026)
        # Sac simple d'occupant, pas copie des modèles de maroquinerie.
        m.taille_douce((x,1.48,.02),(.40,.35,.37),TEINTES[(i+1+mode)%6],ÉTOFFE,coupe=.07)
        m.courbe([(x-.14,1.65,0),(x,1.75,0),(x+.14,1.65,0)],.025,NOIX,ÉTOFFE,6)
    m.taille_douce((0,1.91,0),(2.59,.12,.75),BLEU,BOIS,coupe=.035)

def cloison(m,mode):
    # Claustra bas indépendant : délimite les zones sans masquer le plafond.
    for x in (-.91,.91):
        m.taille_douce((x,.79,0),(.14,1.58,.16),BOIS_D,BOIS,coupe=.024)
        m.taille_douce((x,.05,0),(.30,.10,.43),NOIX,BOIS,coupe=.030)
    for y in (.30,1.48):m.taille_douce((0,y,0),(1.82,.12,.14),MIEL,BOIS,coupe=.026)
    for j in range(6):
        x=(j-2.5)*.29
        m.taille_douce((x,.70,0),(.25,.66,.085),BLEU if mode%2 else MIEL,BOIS,coupe=.02)
        losange(m,x,.74,.052,.081,.17,IVOIRE,BOIS,.025)
        m.poutre((x,.99,0),(x+.12,1.39,0),.027,BOIS_D,BOIS)
        m.poutre((x+.12,.99,0),(x,1.39,0),.027,BOIS_D,BOIS)

def linge(m,mode):
    m.taille_douce((0,.88,-.27),(1.60,1.76,.10),NOIX,BOIS,coupe=.04)
    for x in (-.75,.75):m.taille_douce((x,.88,0),(.13,1.76,.60),MIEL,BOIS,coupe=.025)
    for y in (.13,.57,1.03,1.44,1.70):
        m.taille_douce((0,y,0),(1.58,.09,.65),MIEL,BOIS,coupe=.026)
        if y>=1.44:continue
        for i in range(2):
            x=(i-.5)*.63
            for j in range(3):m.taille_douce((x,y+.10+j*.095,.025),(.54,.090,.49),(LIN,TEINTES[(i+mode)%6],IVOIRE)[j],ÉTOFFE,coupe=.026)
    m.taille_douce((0,1.76,0),(1.69,.13,.71),NOIX,BOIS,coupe=.037)

def lavage(m,mode):
    for x in (-.52,.52):
        for z in (-.25,.25):m.poutre((x,.035,z),(x,.84,z),.095,BOIS_D,BOIS)
    m.taille_douce((0,.83,0),(1.24,.13,.76),MIEL,BOIS,coupe=.048)
    m.taille_douce((0,.37,0),(1.08,.085,.63),NOIX,BOIS,coupe=.028)
    with m.repere(-.19,.90,0):
        tour(m,(0,0,0),[(0,.15),(.03,.20),(.14,.25),(.17,.24),(.17,.20),(.08,.16),(.03,.11)],"c6c5b7",ÉMAIL,18,boucher=False,nuance=.025)
    with m.repere(.36,.90,-.10):pichet(m,mode)
    m.taille_douce((.1,.435,0),(.46,.065,.43),LIN,ÉTOFFE,coupe=.028)

def tenture(m,mode):
    # Linge décoratif d'auberge, motif géométrique inventé et non emblème de guilde.
    m.fut((-.83,.43,0),(.83,.43,0),.029,.029,NOIX,BOIS,10)
    for x in (-.84,.84):m.boule((x,.43,0),(.048,.032,.035),CUIVRE,BOIS,8,4)
    pts=[(-.70,.40,.025),(.70,.40,.025),(.69,-.38,.06),(.02,-.48,.07),(-.69,-.38,.06)]
    m.face(pts,TEINTES[mode%6],ÉTOFFE)
    m.face(list(reversed([(x,y,z-.012) for x,y,z in pts])),TEINTES[mode%6],ÉTOFFE)
    for i in range(5):
        x=(i-2)*.24
        losange(m,x,0,.075,.08,.15,IVOIRE,ÉTOFFE,.02)
    for i in range(11):
        x=-.62+i*.124
        m.poutre((x,-.39-abs(.1*(1-abs(x))),.055),(x,-.48,.06),.015,CUIVRE,ÉTOFFE)

def construit():
    d=Interieur(100049,"Maison du Relais des pas","Porte du relais des voyageurs",SEUIL,DEHORS,ambiance="auberge",recul=2.65)
    d.plan.update(court="Relais",superpose=True,largeur_entree=1.28,largeur_sortie=1.28,portee=3.5,accueil=1.71,regard=-.02,
        eclairage={"fond":"b7b7b4","ambiant":"e7dece","energie":.33,"brume":"b8b5ae","densite":.0024,"lueur":.35},
        axe=[[0,0],[0,-1.71],[0,-1.97],[-9.65,-1.97],[-9.65,-8.35]],
        parcours=[[0,-1.97,0],[-9.65,-1.97,0],[-9.65,-8.35,0],[-8.35,-8.35,0],[.35,-8.35,H0],[1.35,-8.35,H0],
          [1.35,-6.0,H0],[4.0,-6.0,H0],[8.65,-6.0,H0],[8.65,-3.20,H0],[6.88,-3.20,H0],[-2.55,-3.20,H2],[-3.60,-3.20,H2],
          [-3.60,-5.75,H2],[-6.3,-5.75,H2],[-3.60,-5.75,H2],[2.25,-5.75,H2],[7.1,-5.75,H2],[2.25,-5.75,H2],[-3.60,-5.75,H2],[-3.60,-3.20,H2],
          [-2.55,-3.20,H2],[6.88,-3.20,H0],[8.65,-3.20,H0],[8.65,-6.0,H0],[4.0,-6.0,H0],[1.35,-6.0,H0],[1.35,-8.35,H0],[.35,-8.35,H0],
          [-8.35,-8.35,0],[-9.65,-8.35,0],[-9.65,-1.97,0],[0,-1.97,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.64,.72),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15),(2,H2,H-.12)]:
        baies=[Baie(-6.0,1.78,1.66,1.58,"jour","RefF"+str(niveau)+"A",BLEU),Baie(6.0,1.78,1.66,1.58,"jour","RefF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","RefF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e0d9ce","ded9d1","e0d2c0")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("cac8c0","d9d5ce","ded2bf")[niveau],bois=NOIX,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d4d7d2","d7d6d3","ded2c3")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-8.95,.35,-9.60,-7.10
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=NOIX,portee=2.10,aisseliers=False)
    escalier(d,-8.35,hx1,-8.35,1.70,H0,n=24,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeRefuge","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    fx0,fx1,fz0,fz1=-2.55,7.50,-4.45,-1.95
    for x0,x1,z0,z1 in [(-f,f,r,fz0),(-f,f,fz1,.025),(-f,fx0,fz0,fz1),(fx1,f,fz0,fz1)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=("a68b7c","bda58e","ad9781","c5b099"),mat=BOIS,module=(3.05,.33),joindre=.005)
        poutres(d,x0,x1,z0,z1,H2-.26,ton=NOIX,portee=2.10,aisseliers=False)
    escalier(d,6.88,fx0,-3.20,1.67,H2,bas=H0,n=20,ouvert=False,retour=None,couleur=BLEU)
    for z in (fz0+.09,fz1-.09):
        with g.repere((fx0+fx1)/2,H2,z):garde(g,fx1-fx0,barre=BLEU,ornes=False)
        d.bloc(((fx0+fx1)/2,H2+.53,z),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz0+fz1)/2,pi/2):garde(g,fz1-fz0,barre=BLEU,ornes=False)
    d.bloc((fx1,H2+.53,(fz0+fz1)/2),(.12,1.06,fz1-fz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=NOIX,portee=2.105,aisseliers=True)




    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Repas du rez, deux tables de formes différentes et bancs partagés.
    serie("TableRepasLongue",table_longue,0,-5.0,-3.9,0,3.23,1.25,1.38)
    for z,k in [(-2.87,0),(-4.93,1)]:serie("BancRepas"+str(k),banc_long,k,-5.0,z,0,2.78,.61,.61)
    serie("TableRepasRonde",table_ronde,1,4.6,-3.9,0,1.94,1.94,1.37)
    for x,z,k in [(3.1,-3.9,0),(6.1,-3.9,1),(4.6,-2.4,2),(4.6,-5.4,1)]:
        serie("TabouretRefuge"+str(k),tabouret,k,x,z,0,.58,.58,.56)
    serie("FoyerRelais",foyer,0,7.4,-9.1,0,3.18,1.65,2.55)
    d.lumiere((7.4,.53,-8.75),"c78546",2.5,.57)
    serie("BuffetRelais0",buffet,0,9.78,-3.6,0,2.76,.8,1.98,pi/2)
    serie("BuffetRelais1",buffet,1,3.7,-9.10,0,2.76,.8,1.98,0)
    meuble(Meuble("table","etabli",2.20,1.05,.94,49001,PALETTE),8.0,-6.65,0)
    d.serie("PichetRefuge0",(8.0,.946,-6.65),0,pichet,0)
    meuble(Meuble("rangement","commode",2.10,.72,1.18,49002,PALETTE),-8.3,-.87,0,pi)
    serie("CasiersRefuge0",casiers,0,6.6,-1.05,0,2.64,.77,2.0,pi)
    serie("ClaustraRefuge0",cloison,0,1.15,-5.3,0,1.99,.45,1.58,pi/2)
    meuble(Meuble("rangement","coffre",1.86,.75,.68,49014,PALETTE),-3.2,-1.00,0,pi)
    meuble(Meuble("banc","coffre_siege",2.0,.62,.56,49015,PALETTE),-2.0,-6.05,0)
    # Dortoir partagé : dix couches haut/bas, paniers et casiers personnels.
    for x,z,a,k in [(-8.1,-1.58,pi/2,0),(-5.4,-1.58,pi/2,1),(-7.74,-5.15,-pi/2,2),(-4.65,-5.68,0,3),(8.86,-1.27,pi/2,4)]:
        serie("LitSuperpose"+str(k),lit_superpose,k,x,z,H0,1.68,2.36,2.28,a)
    serie("CasiersRefuge1",casiers,1,-9.80,-6.45,H0,2.64,.77,2.0,-pi/2)
    serie("CasiersRefuge2",casiers,2,9.80,-8.5,H0,2.64,.77,2.0,pi/2)
    serie("LingeRelais0",linge,0,5.75,-9.80,H0,1.70,.75,1.85)
    serie("LavageRelais0",lavage,0,-9.80,-3.85,H0,1.28,.80,1.32,-pi/2)
    serie("ClaustraRefuge1",cloison,1,-2.90,-5.10,H0,1.99,.45,1.58,pi/2)
    meuble(Meuble("table","treteaux",2.10,.98,.90,49003,PALETTE),4.40,-7.55,H0)
    d.serie("PichetRefuge1",(4.40,H0+.906,-7.55),0,pichet,1)
    meuble(Meuble("banc","coffre_siege",2.10,.63,.59,49004,PALETTE),4.40,-8.63,H0)
    serie("CasiersRefuge0",casiers,0,9.78,-5.10,H0,2.64,.77,2.0,pi/2)
    # Haut : gardien du relais, deux couchettes séparées, réserve de linge et détente.
    meuble(Meuble("lit","alcove",1.70,2.14,1.50,49006,LOGIS),-8.1,-1.50,H2,pi/2)
    meuble(Meuble("lit","montants",1.48,2.10,1.40,49007,LOGIS),8.65,-1.20,H2,-pi/2)
    serie("LavageRelais1",lavage,1,-9.67,-4.40,H2,1.28,.80,1.32,-pi/2)
    serie("LingeRelais1",linge,1,9.75,-5.3,H2,1.70,.75,1.85,pi/2)
    serie("CasiersRefuge1",casiers,1,-7.0,-9.70,H2,2.64,.77,2.0,0)
    meuble(Meuble("table","pied_central",1.72,1.26,.90,49008,LOGIS),2.40,-7.9,H2)
    d.serie("BolRefuge0",(2.22,H2+.906,-7.90),0,bol,0)
    d.serie("PichetRefuge0",(2.68,H2+.906,-7.90),0,pichet,0)
    meuble(Meuble("banc","treteaux_banc",1.61,.53,.49,49009,LOGIS),2.40,-9.0,H2)
    meuble(Meuble("rangement","coffre",1.82,.73,.68,49010,LOGIS),8.3,-9.15,H2)
    meuble(Meuble("rangement","commode",1.94,.66,1.12,49011,LOGIS),-8.26,-6.8,H2,-pi/2)
    serie("ClaustraRefuge0",cloison,0,-6.6,-4.0,H2,1.99,.45,1.58)
    meuble(Meuble("table","treteaux",1.82,.99,.89,49012,LOGIS),7.6,-7.15,H2)
    d.serie("BolRefuge1",(7.6,H2+.896,-7.15),0,bol,1)
    meuble(Meuble("banc","dossier",1.65,.60,1.02,49013,LOGIS),7.6,-8.00,H2)
    meuble(Meuble("banc","coffre_siege",2.00,.64,.58,49016,LOGIS),-4.95,-8.12,H2)
    meuble(Meuble("table","treteaux",1.84,.93,.89,49017,LOGIS),-1.0,-7.50,H2)
    d.serie("PichetRefuge1",(-1.0,H2+.896,-7.50),0,pichet,1)
    meuble(Meuble("rangement","commode",1.84,.70,1.10,49018,LOGIS),-.65,-9.60,H2)
    # Motifs textiles (pas de bannière de guilde) et flancs des deux volées vivants.
    for y,x,z,a,k in [(0,-4.2,-7.42,0,0),(0,-1.9,-7.42,0,1),(0,10.48,-6.0,pi/2,2),(0,-10.48,-5.5,-pi/2,1),(0,1.2,-10.30,0,0),
         (H0,-10.48,-1.6,-pi/2,1),(H0,-2.8,-10.30,0,2),(H0,2.0,-10.30,0,0),(H0,10.48,-6.4,pi/2,2),
         (H2,-10.48,-2.7,-pi/2,0),(H2,-2.4,-10.30,0,1),(H2,4.5,-10.30,0,2),(H2,10.48,-7.8,pi/2,1)]:
        d.serie("TentureRefuge"+str(k),(x,y+(1.35 if y else 1.50),z),a,tenture,k)
    t=d.lot("TapisRelais","Ornements")
    # Motifs en dalles sur le seuil ; tapis dans les zones de détente sans obstruer.
    for i in range(12):
        with t.repere(0,.016,-1.42-i*.16):t.bloc((0,0,0),(.90,.014,.12),BLEU if i%2 else CUIVRE,GRÈS)
    t.taille_douce((-5.7,H2+.016,-6.20),(2.35,.028,2.52),BLEU,ÉTOFFE,coupe=.016)
    for x in (-6.7,-6.4,-6.1,-5.8,-5.5,-5.2,-4.9,-4.6):
        t.bloc((x,H2+.034,-5.16),(.16,.012,.14),IVOIRE,ÉTOFFE)
        t.bloc((x,H2+.034,-7.25),(.16,.012,.14),IVOIRE,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-5.0,-3.9),(4.6,-3.9),(7.4,-8.6),(-8.3,-.9),(9.7,-3.6),(3.7,-9.1),(0,-5.1)]),
      (H0,H,[(-8.1,-1.58),(-5.4,-1.58),(-7.74,-5.15),(4.4,-7.55),(9.8,-8.5),(-4.62,-6.0),(2.2,-5.4)]),
      (H2,H,[(-8.1,-1.5),(8.65,-1.2),(-9.67,-4.4),(2.4,-7.9),(7.6,-7.15),(-5.7,-6.2),(9.75,-5.3)])]:
        for x,z in locs:
            haut=y+h-.66
            d.serie("LanterneRelaisH" if y>=H2 else "LanterneRelaisB",(x,haut,z),0,lanterne,.38,.46,teinte="f5dfb9")
            d.lumiere((x,haut-.239,z),"f5dfb9",5.5,2.40,.17)
    for y in (0,H0,H2):
        for x in (-6.0,6.0):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.83)
    stations=[("Seuil",0,-1.71,0),("Repas commun",-5.0,-2.0,0),("Table ronde",4.6,-1.5,0),("Foyer",7.4,-7.65,0),("Cuisine",6.4,-6.65,0),("Buffet",8.6,-3.6,0),("Volée basse",-9.65,-8.35,0),
        ("Palier bas",1.35,-8.35,H0),("Dortoir",-5.4,-3.18,H0),("Couches",-7.74,-3.65,H0),("Casiers",8.6,-8.5,H0),("Pause",4.4,-6.55,H0),("Volée haute",8.65,-3.2,H0),
        ("Palier haut",-3.6,-3.20,H2),("Gardien",-8.1,-2.95,H2),("Linge",8.7,-5.3,H2),("Repas privé",2.4,-6.70,H2),("Repos",7.6,-6.15,H2)]
    targets=[(0,1.35,-4.2),(-5.0,1.18,-3.9),(4.6,1.2,-3.9),(7.4,1.15,-9.1),(8.0,1.05,-6.65),(9.78,1.2,-3.6),(-3.0,2.0,-8.35),
        (4.4,H0+1.25,-7.55),(-5.4,H0+1.5,-1.58),(-7.74,H0+1.35,-5.15),(9.8,H0+1.4,-8.5),(4.4,H0+1.05,-7.55),(3.0,H0+2.2,-3.2),(-8.1,H2+1.2,-1.5),(-8.1,H2+.85,-1.5),(9.75,H2+1.2,-5.3),(2.4,H2+1.05,-7.9),(7.6,H2+1.05,-7.15)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y)
        d.vue(("arrivee","repas","ronde","foyer","cuisine","buffet","escalier1","palier1","dortoir","couches","casiers","pause","escalier2","palier2","gardien","linge","repas_prive","repos")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100049 and len(p["volees"])==2 and len(p["vues"])==18
    assert abs(sum(v*v for v in p["dehors"])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= L/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -D
    assert max(y for x,z,w,dep,y in p["pieces"])==H2

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    SCENES[SCENE]="interieurs_001"
    if "--reexport" in sys.argv[sys.argv.index("--")+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/"sources/plateau"/f"{SCENE}.blend").resolve()),load_ui=False,use_scripts=False)
        exporter(sortie)
        verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
        return
    mats=preparer();d=construit();verifier(d)
    objets=[o.finir(mats) for o in d.lots.values()]
    exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan["volees"]),"sondes sur volée")
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,D/2,4.2),20,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
    fichier=sortie/"jeu/monde/interieurs_001_additions"/f"{CLE}.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
