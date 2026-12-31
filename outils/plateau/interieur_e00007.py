"""E00007 — fournil de quartier des Trois Braises (invention du projet).
Blender 4.5 en arrière-plan --threads 1, avec AGENT_TOOLKIT épinglé :
  blender --background --python-exit-code 1 --python interieur_e00007.py -- RACINE
Option --reexport pour une retouche de la source .blend.
"""
from math import cos,sin,pi,tau,sqrt
from random import Random
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cadre, losange, cercle
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,suspension,place
from profils import tour,cintre
from surfaces import verifier_surfaces
from maillage import BOIS,CHAUX,BLOC,GRÈS,ÉMAIL,LAITON,CUIVRE,FER,ÉTOFFE,PLEIN,PATE,FRUIT,LAMPE,FEU,melange

CLE="e00007"
SCENE="FournilE00007"
L,D=17.462755795,12.031999660
H0,H=3.686241931,3.192484658
H2=H0+H
SEUIL=(2769.824523659,1191.824533691)
DEHORS=(-.022512846,.999746554)
DOOR_W,DOOR_H=2.371744477,2.814724415
X=L/2-.20
ZF=-.12
ZR=-D+.20
TONS_PIERRE=("d3ae7c","c59a6a","bd885d","d7b18b")
TOMMETTES=("b26d51","bd7b59","a6654b","c18b68","ad755c")
BOISOLS=("986d4b","ad805b","9b7552","896547")
CHENE="a1784d"
FUME="67462f"
INDIGO="496688"
SABLE="e7cda5"
FARINE="eee2c6"
MARMELADE="a46c3b"
TERRA="a34c3a"
FER_BRUN="51453c"
BRONZE="b89150"

def profil(m,coupe,ton,mat=ÉMAIL,n=20,boucher=True):
    tour(m,(0,0,0),coupe,ton,mat,n,boucher=boucher,nuance=.036)

def miche(m,forme,ton,e=1.):
    # Miche ovale, petit pain fendu, couronne, pain aux céréales ; toutes réellement distinctes.
    r=(.18,.13,.21,.17)[forme]
    h=(.19,.125,.11,.21)[forme]
    if forme==2:
        # Anneau de pâte rempli, raccord de section sans point dupliqué.
        chemin=[(.14*cos(tau*i/28),.087,.14*sin(tau*i/28)) for i in range(29)]
        m.courbe(chemin,.083,ton,PATE,10,cap=False,lisser=True)
        for i in range(14):
            a=i*tau/14
            m.boule((.14*sin(a),.156,.14*cos(a)),(.032,.016,.027),melange(ton,1.30),PATE,8,4)
        return
    m.boule((0,h*.47,0),(r*e,h*.60,r*(1.55 if forme==0 else .86)*e),ton,PATE,24,12)
    # Les grignes sont de fines lignes mates, légèrement plaquées dans la peau, pas un décor peint à plat.
    for i in range(2 if forme==1 else 3):
        q=(i-(1 if forme!=1 else .5))*.073
        pts=[(x*e, h*(.47+.60*sqrt(max(.02,1-(x/r)**2-(q/(r*(1.55 if forme==0 else .86)))**2)))+.009,
              q*e+.025*sin(x*18)) for x in (-r*.69,-r*.32,0,r*.32,r*.69)]
        m.courbe(pts,[.0025,.011,.014,.011,.0025],FARINE,PATE,5,lisser=True)
    if forme==3:
        for i in range(18):
            a=i*2.39
            rr=r*.8*sqrt((i+.5)/18)
            x,z=rr*cos(a),rr*sin(a)*.86
            y=h*(.47+.60*sqrt(max(0,1-(x/r)**2-(z/(r*.86))**2)))
            m.boule((x,y+.006,z),(.011,.008,.018),"d6ae6e",FRUIT,7,4)

def plateau_pain(m,forme,compact=False):
    # Claie de comptoir généreuse ; modèle de rangement plus étroit et moins
    # profond, réellement construit aux dimensions utiles d'un demi-rayon.
    sx,sz=(.79,.79) if compact else (1.,1.)
    m.taille_douce((0,.042,0),(1.43*sx,.075,.68*sz),CHENE,BOIS,coupe=.048)
    for i in range(9):
        x=(i-4)*.143*sx
        m.bloc((x,.096,0),(.106*sx,.025,.59*sz),melange(CHENE,.84+.06*((i+forme)%4)),BOIS)
    for sgn in (-1,1):
        m.bloc((0,.11,sgn*.32*sz),(1.44*sx,.08,.05),FUME,BOIS)
        m.fut((sgn*.72*sx,.16,-.18*sz),(sgn*.72*sx,.16,.18*sz),.036,.036,BRONZE,LAITON,10)
        m.bloc((sgn*.68*sx,.082,0),(.08,.15,.47*sz),FUME,BOIS)
    for i in range(3):
        with m.repere((i-1)*.43*sx,.12,.02, i*.25):
            miche(m,(forme+i)%4,("bd742e","c78638","9d5a25","c99049")[(forme+i)%4],.70 if compact else .9)
def rayonnage(m):
    # Montants inclinés et rayons ajourés à petites traverses, ossature du fournil.
    for s in (-1,1):
        m.poutre((s*1.50,0,.33),(s*1.50,2.45,-.29),.14,FUME,BOIS)
        m.bloc((s*1.50,1.22,-.32),(.125,2.45,.125),CHENE,BOIS)
    for j in range(4):
        y=.29+.58*j
        for z in (-.30,.28):
            m.bloc((0,y,z),(3.16,.104,.115),CHENE,BOIS)
        for i in range(11):
            m.bloc(((i-5)*.275,y+.055,-.02),(.17,.04,.69),FUME if i%3==0 else CHENE,BOIS)
    m.poutre((-1.5,.15,-.34),(1.5,2.35,-.34),.097,FUME,BOIS)
    m.poutre((1.5,.15,-.40),(-1.5,2.35,-.40),.08,FUME,BOIS)
    for x in (-1.5,1.5):
        for j in range(4):
            m.disque(x,.29+j*.58,.40,.035,BRONZE,LAITON,8,.025)

def paillasse(m,w=3.1):
    # Établi épais, pieds obliques, tiroir unique à cheville et planche rabattable.
    for s in (-1,1):
        for t in (-1,1):
            m.poutre((s*w*.40,0,t*.43),(s*w*.34,.86,t*.38),.142,CHENE,BOIS)
        m.bloc((s*w*.37,.32,0),(.13,.15,.94),FUME,BOIS)
    m.bloc((0,.31,0),(w*.75,.16,.17),FUME,BOIS)
    m.taille_douce((0,.86,0),(w,.18,1.19),CHENE,BOIS,coupe=.043)
    m.taille_douce((0,.979,0),(w-.15,.063,1.02),FARINE,GRÈS,coupe=.03)
    m.taille_douce((-.37,.69,.50),(1.21,.23,.17),FUME,BOIS,coupe=.018)
    m.boule((-.37,.70,.615),(.067,.041,.046),BRONZE,LAITON,10,6)

def pétrin(m):
    # Auge de pétrissage trapézoïdale, pieds en X, épaisseur visible.
    for s in (-1,1):
        m.poutre((s*1.05,0,-.45),(s*.95,.68,.38),.13,FUME,BOIS)
        m.poutre((s*1.05,0,.45),(s*.95,.68,-.38),.12,CHENE,BOIS)
    m.bloc((0,.26,0),(2.0,.13,.16),FUME,BOIS)
    # Côtés inclinés de l'auge ; chaque panneau a un dos.
    for s in (-1,1):
        p=[(-1.14,.67,s*.27),(1.14,.67,s*.27),(1.33,1.04,s*.49),(-1.33,1.04,s*.49)]
        m.face(p if s>0 else p[::-1],CHENE,BOIS)
        q=[(x,y+.034,z-.05*s) for x,y,z in p]
        m.face(q[::-1] if s>0 else q,melange(CHENE,.83),BOIS)
        m.poutre((-1.33,1.04,s*.49),(1.33,1.04,s*.49),.07,FUME,BOIS)
    m.taille_douce((0,.68,0),(2.26,.075,.56),CHENE,BOIS,coupe=.024)
    for s in (-1,1):
        m.poutre((s*1.14,.67,-.27),(s*1.33,1.04,-.49),.07,CHENE,BOIS)
        m.poutre((s*1.14,.67,.27),(s*1.33,1.04,.49),.07,CHENE,BOIS)
        m.bloc((s*1.31,1.01,0),(.08,.11,.98),FUME,BOIS)
    m.boule((-.21,.79,.01),(.69,.192,.28),"e2c598",PATE,24,12)
    for x in (-.88,.8):
        m.boule((x,.78,-.05),(.25,.12,.22),FARINE,PATE,16,8)

def sac_grain(m,mode):
    ton=("bfa77c","c9b793","a99576")[mode%3]
    profil(m,[(0,.254),(.055,.302),(.235,.332),(.49,.307),(.62,.251),(.70,.151),(.755,.132)],ton,ÉTOFFE,16)
    m.couronne(0,.733,0,.151,.036,FUME,ÉTOFFE,14)
    for i in range(8):
        a=i*tau/8
        m.courbe([(.13*cos(a),.76,.13*sin(a)),(.145*cos(a),.81,.145*sin(a)),(.10*cos(a),.855,.10*sin(a))],.018,ton,ÉTOFFE,5)
    for j in range(8):
        y=.15+j*.057
        m.bloc((0,y,.31),(.056,.026,.015),INDIGO if j%2==0 else FUME,ÉTOFFE)
    m.boule((0,.805,0),(.116,.055,.116),"d5b674" if mode else FARINE, PATE,12,6)

def bois_fente(m,mode):
    # Cinq bûches fendues, sections distinctes et anneaux du bois.
    for i in range(5):
        x=(i-2)*.17
        y=.10+(.15 if i%2 else 0)
        m.fut((x,y,-.46),(x+.023,y,.46),.095+.019*(i%3),.084+.014*(i%3),FUME,BOIS,9)
        m.fut((x+.023,y,.46),(x+.024,y,.468),.065,.070,"c79759",BOIS,9)
        cercle(m,(x+.024,y,.473),(1,0,0),(0,1,0),.044,.004,"a67845",BOIS,13)

def palette(m):
    for i in range(5):
        z=(i-2)*.20
        m.bloc((0,.10,z),(1.17,.085,.165),CHENE,BOIS)
    for x in (-.4,.4):
        m.bloc((x,.035,0),(.13,.07,.99),FUME,BOIS)

def four(m):
    # Double bouche, maçonnerie d'arc et niche profonde sur socle ; modèle décoratif, pas simulateur.
    m.taille_douce((0,.31,0),(4.36,.62,2.74),TONS_PIERRE[0],BLOC,coupe=.12)
    m.taille_douce((0,.68,0),(4.5,.21,2.82),TERRA,GRÈS,coupe=.08)
    m.bloc((0,1.53,-.42),(4.14,1.59,1.73),"aa7755",BLOC)
    for s in (-1,1):
        x=s*1.04
        with m.repere(x,.79,0):
            profil_arc=[(.76*cos(a),.36+.56*sin(a)) for a in (pi/2*i/16 for i in range(17))]
            cintre(m,profil_arc,2.05,1.52,1.34,.96,"aa7c54",BLOC,voute="aa6547")
            # Fond explicitement creux, pierre sombre et lueur douce de braises.
            m.bloc((0,.32,.82),(1.37,.64,.04),"342b28",BLOC)
            m.taille_douce((0,.09,1.12),(1.32,.08,.38),"65412e",BLOC,coupe=.04)
            # Amas de charbon et bûches irréguliers, petits éclats chauds
            # séparés de la masse sombre (pas une guirlande de lampes).
            m.fut((-.57,.16,.96),(.10,.18,1.19),.064,.047,"382c25",BOIS,9)
            m.fut((-.10,.16,1.24),(.48,.21,.97),.056,.038,"45302a",BOIS,9)
            for i in range(10):
                xx=(i-4.5)*.11+.034*sin(2.7*i)
                zz=1.09+.085*sin(i*1.63+s)
                yy=.143+.016*(i%3)
                with m.repere(xx,yy,zz,.63*i):
                    m.taille_douce((0,0,0),(.11+.031*(i%3),.063+.012*(i%2),.08+.02*(i%4)),("493127","65402f","56342a")[i%3],BLOC,coupe=.019)
                if i in (0,3,7):
                    m.boule((xx+.01,yy+.038,zz+.018),(.021+.005*(i%2),.014,.020),("77341d","9c4a28","af5a2b")[i%3],FEU,7,4)
            # Voussoirs modelés, joints sombres, face vue depuis l'avant.
            for i in range(13):
                a0=pi*i/13+.012
                a1=pi*(i+1)/13-.012
                r=.76
                R=.96
                P=lambda rr,a,z:(rr*cos(a),.36+rr*.74*sin(a),z)
                qq=[P(r,a0,1.355),P(R,a0,1.355),P(R,a1,1.355),P(r,a1,1.355)]
                m.face(qq,TONS_PIERRE[i%4],GRÈS)
                for i2 in range(4):
                    p0,p1=qq[i2],qq[(i2+1)%4]
                    m.face([p0,p1,(p1[0],p1[1],1.34),(p0[0],p0[1],1.34)],TONS_PIERRE[i%4],GRÈS)
            for a in (-1,1):
                m.taille_douce((a*.85,.17,1.36),(.19,.331,.13),TONS_PIERRE[(a+1)%4],GRÈS,coupe=.022)
    # Hotte basse à trois gradins et frise de trois soleils. Reste sous plafond.
    for y,w,dep in [(2.27,4.27,2.6),(2.42,3.88,2.3),(2.57,3.35,1.85),(2.73,2.9,1.49)]:
        m.taille_douce((0,y,-.20),(w,.17,dep),"bd9571",BLOC,coupe=.08)
    for x in (-1.35,0,1.35):
        cercle(m,(x,2.42,1.015),(1,0,0),(0,1,0),.12,.021,BRONZE,LAITON,18)
        for i in range(8):
            a=i*tau/8
            ca,sa=.16*cos(a),.16*sin(a)
            m.fut((x+ca,2.42+sa,1.025),(x+1.23*ca,2.42+1.23*sa,1.025),.012,.012,BRONZE,LAITON,6)
    m.bloc((0,2.89,-.4),(1.32,.32,1.25),"b69d80",BLOC)

def pelle(m):
    m.taille_douce((0,.35,0),(.53,.69,.067),CHENE,BOIS,coupe=.10)
    m.fut((0,.64,0),(0,2.1,-.04),.038,.029,FUME,BOIS,10)
    m.bloc((0,.66,.02),(.10,.12,.075),FER_BRUN,FER)
    m.disque(0,.66,.07,.021,BRONZE,LAITON,8,.02)

def coffre(m,w=1.62,ton=INDIGO):
    m.taille_douce((0,.31,0),(w,.63,.74),CHENE,BOIS,coupe=.046)
    m.taille_douce((0,.67,0),(w+.07,.11,.82),FUME,BOIS,coupe=.047)
    for x in (-w*.32,w*.32):
        m.bloc((x,.35,.377),(.09,.64,.052),FER_BRUN,FER)
        m.bloc((x,.692,0),(.095,.037,.81),FER_BRUN,FER)
        for y in (.16,.48):m.disque(x,y,.41,.026,BRONZE,LAITON,8,.025)
    cadre(m,0,.355,.405,.42,.25,.055,ton,profondeur=.03)
    losange(m,0,.355,.435,.06,.07,BRONZE,LAITON,.03)

def lit(m,un=1.32):
    # Lit double du fournier, chevet en menuiserie à tenons et couette indigo.
    l=2.16;w=un
    for x in (-w*.5,w*.5):
        for z in (-l*.5,l*.5):
            m.taille_douce((x,.33,z),(.12,.66,.12),FUME,BOIS,coupe=.025)
            if z<0:
                m.taille_douce((x,1.10,z),(.14,.91,.14),CHENE,BOIS,coupe=.025)
                m.boule((x,1.57,z),(.086,.08,.086),BRONZE,LAITON,10,6)
    for s in (-1,1):
        m.bloc((s*w*.5,.35,0),(.125,.22,l),CHENE,BOIS)
        m.bloc((0,.36,s*l*.5),(w,.22,.11),FUME,BOIS)
    m.taille_douce((0,.99,-l*.5),(w,.76,.105),CHENE,BOIS,coupe=.04)
    for x in (-w*.25,0,w*.25):
        losange(m,x,1.03,-l*.5+.068,.105,.23,INDIGO,BOIS,.035)
    m.taille_douce((0,.53,0),(w+.02,.21,l+.02),FARINE,ÉTOFFE,coupe=.09)
    m.taille_douce((0,.69,.18),(w+.03,.17,l*.72),INDIGO,ÉTOFFE,coupe=.065)
    # Coutures sculptées sur couverture, rayons obliques indigo et lin.
    for i in range(12):
        z=-.45+i*.12
        m.courbe([(-w*.5,.735,z),(-w*.24,.778,z+.034),(0,.788,z+.048),(w*.25,.776,z+.034),(w*.5,.731,z)],.011,melange(INDIGO,1.30 if i%3 else .82),ÉTOFFE,5)
    for x in (-.30,.30):
        m.taille_douce((x,.75,-.69),(.50,.19,.39),FARINE,ÉTOFFE,coupe=.078)
    m.bloc((0,.67,.95),(w+.04,.07,.075),"c4b38f",ÉTOFFE)

def table_famille(m):
    # Plateau octogonal à traverses et banc, petits bols et pichet de terre.
    for x in (-.85,.85):
        for z in (-.43,.43):
            m.poutre((x,0,z),(x*.95,.76,z*.83),.105,FUME,BOIS)
    m.taille_douce((0,.77,0),(2.24,.13,1.36),CHENE,BOIS,coupe=.16)
    m.taille_douce((0,.854,0),(2.08,.04,.48),INDIGO,ÉTOFFE,coupe=.06)
    for i in range(3):
        x=(i-1)*.58
        with m.repere(x,.88,.17):
            profil(m,[(0,.10),(.03,.13),(.13,.17),(.14,.15),(.055,.094)],"b58b62",ÉMAIL,20)
            cercle(m,(0,.14,0),(1,0,0),(0,0,1),.16,.009,INDIGO,ÉMAIL,24)
    with m.repere(-.82,.88,-.25):
        profil(m,[(0,.13),(.05,.18),(.22,.19),(.35,.15),(.42,.091),(.48,.1)],TERRA,ÉMAIL,20)
        m.courbe([(.09,.41,0),(.22,.37,0),(.23,.22,0),(.14,.11,0)],.027,TERRA,ÉMAIL,10,lisser=True)

def banc(m,w=2.0):
    m.taille_douce((0,.43,0),(w,.12,.40),CHENE,BOIS,coupe=.04)
    for s in (-1,1):
        m.taille_douce((s*w*.36,.21,0),(.16,.42,.37),FUME,BOIS,coupe=.02)

def meuble_vie(m,w=2.2):
    # Soubassement et étagère ouverte, linge et jarres.
    m.taille_douce((0,.39,0),(w,.78,.70),CHENE,BOIS,coupe=.047)
    for i in (-1,1):
        cadre(m,i*w*.25,.41,.365,w*.43,.56,.052,INDIGO,profondeur=.04)
        m.boule((i*.12,.42,.41),(.041,.032,.029),BRONZE,LAITON,8,5)
    for s in (-1,1):m.bloc((s*(w*.5-.05),1.43,-.02),(.10,1.23,.57),FUME,BOIS)
    for h in (.84,1.29,1.78,2.03):m.bloc((0,h,-.025),(w,.08,.59),CHENE,BOIS)
    for i in range(6):
        x=(i-2.5)*.31
        if i%2:
            with m.repere(x,1.33,0):profil(m,[(0,.09),(.03,.12),(.25,.13),(.28,.11)],TERRA,ÉMAIL,14)
        else:
            for j in range(3):
                m.taille_douce((x,1.35+.034*j,0),(.28,.035,.38),FARINE if j%2 else INDIGO,ÉTOFFE,coupe=.011)

def vaisselier_garni(m,w=2.2):
    meuble_vie(m,w)
    # Piles de linge plié, corbeilles de cuisson et petite vaisselle.
    for i in range(3):
        x=(i-1)*.56
        for j in range(3):
            m.taille_douce((x,.905+j*.049,-.025),(.43,.046,.36),INDIGO if (i+j)%2 else FARINE,ÉTOFFE,coupe=.016)
        if i%2==0:
            with m.repere(x,1.823,.00):
                profil(m,[(0,.095),(.02,.13),(.13,.15),(.14,.125),(.035,.087)],"bd905b",ÉMAIL,16)
        else:
            m.taille_douce((x,1.891,-.01),(.40,.134,.33),CHENE,BOIS,coupe=.026)
            m.taille_douce((x,1.966,-.01),(.42,.030,.35),FUME,BOIS,coupe=.01)

def coin_toilette(m):
    # Meuble bas, cuvette, pichet et textile plié, sans mécanique interactive.
    for x in (-.72,.72):
        for z in (-.31,.31):
            m.poutre((x,.02,z),(x*.95,.83,z*.86),.105,FUME,BOIS)
    m.taille_douce((0,.83,0),(1.70,.14,.82),CHENE,BOIS,coupe=.055)
    m.bloc((0,.35,0),(1.42,.09,.55),INDIGO,BOIS)
    for j in range(3):
        m.taille_douce((.45,.42+j*.05,0),(.46,.045,.36),FARINE if j%2 else INDIGO,ÉTOFFE,coupe=.02)
    with m.repere(-.30,.90,.05):
        profil(m,[(0,.12),(.04,.19),(.17,.24),(.19,.21),(.055,.105)],"b29368",ÉMAIL,24)
        cercle(m,(0,.184,0),(1,0,0),(0,0,1),.23,.013,INDIGO,ÉMAIL,24)
    with m.repere(.47,.90,-.12):
        profil(m,[(0,.10),(.045,.15),(.23,.18),(.33,.10),(.40,.09)],TERRA,ÉMAIL,20)
        m.courbe([(.09,.34,0),(.20,.29,0),(.21,.17,0),(.13,.105,0)],.027,TERRA,ÉMAIL,9,lisser=True)

def panneau_ble(m,mode):
    # Blé stylisé sculpté sur panneau de bois, référence métier inventée.
    m.taille_douce((0,0,-.045),(1.04,.78,.11),FUME,BOIS,coupe=.044)
    cadre(m,0,0,.03,.95,.69,.048,CHENE,profondeur=.033)
    for i in range(3):
        x=(i-1)*.22
        m.courbe([(x,-.27,.065),(x+.045,.03,.065),(x+.02,.25,.065)],.011,BRONZE,LAITON,6)
        for k in range(4):
            q=-.013+.059*k;sgn=(-1)**k
            m.taille_douce((x+.036*sgn,q,.072),(.055,.078,.025),MARMELADE if mode%2 else SABLE,BOIS,coupe=.013)

def nav(d,nom,x,z,y):
    d.repere(nom,x,z,y)

def construit():
    d=Interieur(100007,"Fournil des trois braises","Porte du fournil",SEUIL,DEHORS,ambiance="boutique",recul=2.58)
    d.plan.update(court="Fournil",superpose=True,largeur_entree=1.04,largeur_sortie=1.04,portee=3.5,accueil=1.65,regard=-.02,
        eclairage={"fond":"c9ac85","ambiant":"e3c9a9","energie":.33,"brume":"b49875","densite":.0024,"lueur":.44},
        axe=[[0,0],[0,-1.65],[1.0,-3.6],[2.65,-5.7],[2.65,-9.0],[-6.3,-9.0],[-6.3,-10.54]],
        parcours=[[0,-2.62,0],[1.95,-3.30,0],[2.7,-5.65,0],[2.7,-9.0,0],[-6.30,-9.0,0],[-6.30,-10.48,0],[-5.46,-10.48,0],[1.4,-10.48,H0],[2.2,-10.48,H0],[3.25,-8.70,H0],[3.25,-6.30,H0],[3.25,-3.55,H0],[3.15,-1.45,H0],[1.89,-1.45,H0],[-4.48,-1.45,H2],[-5.35,-1.45,H2],[-5.35,-3.72,H2],[-3.40,-4.75,H2],[3.8,-4.75,H2],[3.8,-7.12,H2],[3.8,-4.75,H2],[-3.40,-4.75,H2],[-5.35,-3.72,H2],[-5.35,-1.45,H2],[-4.48,-1.45,H2],[1.89,-1.45,H0],[3.15,-1.45,H0],[3.25,-3.55,H0],[3.25,-8.70,H0],[2.2,-10.48,H0],[1.4,-10.48,H0],[-5.46,-10.48,0],[-6.30,-10.48,0],[-6.30,-9,0],[2.7,-9,0],[2.7,-5.65,0],[1.95,-3.30,0],[0,-2.62,0],[0,-1.42,0]])
    f=X-.145
    r=ZR+.12
    mid=(ZR+ZF)/2
    dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=TOMMETTES,mat=GRÈS,module=(.49,.49),joindre=.008)
    for niveau,y,h in [(0,0,H0-.15),(1,H0,H-.14),(2,H2,H-.12)]:
        baies=[Baie(-4.75,1.55,1.83,1.46,"jour","PainF"+str(niveau)+"A",INDIGO),Baie(4.75,1.55,1.83,1.46,"jour","PainF"+str(niveau)+"B",INDIGO)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=FUME))
        else:baies.insert(1,Baie(0,1.32,1.83,1.39,"jour","PainF"+str(niveau)+"C",INDIGO))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5bb8c","d9bf9f","e0d9c6")[niveau],bois=FUME,lambris=.79 if niveau<2 else .93)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("dfb889","dbc5a0","ded6bf")[niveau],bois=CHENE,lambris=.72)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d6b38d","dbceb2","e0d2b5")[niveau],bois=FUME,lambris=.73)
    # Trémie 1 à l'arrière, trémie 2 à l'avant : les deux volées ne se superposent pas.
    hx0,hx1,hz=-6.05,1.40,-9.30
    for x0,x1,z0,z1 in [(-f,f,hz,.025),(-f,hx0,r,hz),(hx1,f,r,hz)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=BOISOLS,mat=BOIS,module=(2.01,.22))
        poutres(d,x0,x1,z0,z1,H0-.26,ton=FUME,portee=1.86,aisseliers=False)
    escalier(d,-5.46,hx1,-10.48,1.62,H0,n=21,ouvert=False,retour=None,couleur=CHENE)
    g=d.lot("GardeFournil","Charpente")
    with g.repere((hx0+hx1)/2,H0,hz-.09):garde(g,hx1-hx0,barre=FUME,ornes=False)
    d.bloc(((hx0+hx1)/2,H0+.53,hz-.09),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(r+hz)/2,pi/2):garde(g,hz-r,barre=FUME,ornes=False)
    d.bloc((hx0,H0+.53,(r+hz)/2),(.12,1.06,hz-r),plan=False)
    fx0,fx1,fz=-4.48,2.45,-2.78
    for x0,x1,z0,z1 in [(-f,f,r,fz),(-f,fx0,fz,.025),(fx1,f,fz,.025)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=("b58f68","a87f57","b88d61","9a7957"),mat=BOIS,module=(2.40,.19))
        poutres(d,x0,x1,z0,z1,H2-.26,ton=CHENE,portee=1.69,aisseliers=False)
    escalier(d,1.89,fx0,-1.45,1.61,H2,bas=H0,n=18,ouvert=False,retour=None,couleur=FUME)
    with g.repere((fx0+fx1)/2,H2,fz+.09):garde(g,fx1-fx0,barre=INDIGO,ornes=False)
    d.bloc(((fx0+fx1)/2,H2+.53,fz+.09),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz+.025)/2,pi/2):garde(g,.025-fz,barre=INDIGO,ornes=False)
    d.bloc((fx1,H2+.53,(fz+.025)/2),(.12,1.06,.025-fz),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=FUME,portee=1.89,aisseliers=True)

    # Rez : four, pétrin, façonnage et fournées. Les meubles primaires sont uniques.
    m=d.lot("FourTroisBraises","Métier")
    with place(d,m,5.51,-8.18,0,4.52,2.85,3.05):four(m)
    for x in (-1.04,1.04):d.lumiere((5.51+x,1.35,-6.68),"eaa25b",2.5,1.15,.22)
    o=d.lot("PetrinEtPaillasses","Métier")
    with place(d,o,-3.96,-5.02,0,2.74,1.05,1.04):pétrin(o)
    with place(d,o,.10,-5.10,0,3.12,1.20,1.03):
        paillasse(o)
        for j in range(3):
            with o.repere((j-1)*.69,1.02,-.20,j*.12):miche(o,j,"d7b078",1.)
        o.fut((-.64,1.09,.27),(.46,1.09,.27),.075,.075,CHENE,BOIS,15)
        for s in (-1,1):o.fut((s*.54,1.09,.27),(s*.72,1.09,.27),.024,.024,FUME,BOIS,9)
    with place(d,o,-4.52,-2.27,0,3.36,1.20,1.0):
        paillasse(o,3.32)
        with o.repere(-.82,1.02,0):plateau_pain(o,0)
        with o.repere(.82,1.02,.02):plateau_pain(o,2)
    with place(d,o,7.62,-4.15,0,3.22,.84,2.6,pi/2):rayonnage(o)
    with place(d,o,-7.60,-4.39,0,3.22,.84,2.6,-pi/2):rayonnage(o)
    # Chaque claie de pain est une série originale instanciée, pas une duplication de géométrie.
    for x,z,a in [(7.62,-4.15,pi/2),(-7.60,-4.39,-pi/2)]:
        for i in range(4):
            for j in range(2):
                u=(j-.5)*1.42
                d.serie("PainClaie"+str((i+j)%3),(x+cos(a)*u-.035*sin(a),.362+.58*i,z+sin(a)*u+.035*cos(a)),a,plateau_pain,(i+j)%3,True)
    for i,(x,z) in enumerate([(-7.88,-7.22),(-7.86,-8.0),(-7.83,-8.75),(6.65,-10.37),(7.35,-10.34)]):
        d.serie("SacDuFournil"+str(i%3),(x,0,z),.25*i,sac_grain,i%3)
        d.bloc((x,.425,z),(.69,.85,.69))
    with place(d,o,7.45,-11.27,0,1.26,1.03,.22):
        palette(o)
        with o.repere(0,.18,0):bois_fente(o,1)
    for i in range(3):
        with o.repere(7.85-i*.50,0,-6.15,.09*i):pelle(o)
    # Étage intermédiaire : réserve, bacs, plateau de farinage, banc de pétrissage complémentaire.
    a=d.lot("ReserveTroisBraises","Métier")
    with place(d,a,6.26,-7.83,H0,3.22,1.20,1.03):
        paillasse(a,3.12)
        with a.repere(-.72,1.02,0):plateau_pain(a,1)
        with a.repere(.74,1.02,-.02):plateau_pain(a,2)
    with place(d,a,-2.75,-5.65,H0,2.74,1.05,1.04):pétrin(a)
    for x,z,angle in [(-7.62,-6.9,-pi/2),(7.62,-4.55,pi/2),(-6.31,-.80,pi)]:
        with place(d,a,x,z,H0,3.23,.84,2.6,angle):rayonnage(a)
        for j in range(4):
            for i in range(2):
                u=(i-.5)*1.42
                d.serie("PainClaie"+str((i+j+1)%3),(x+u*cos(angle)-.035*sin(angle),H0+.362+.58*j,z+u*sin(angle)+.035*cos(angle)),angle,plateau_pain,(i+j+1)%3,True)
    for i,(x,z) in enumerate([(-7.0,-1.62),(-7.8,-1.62),(-7.8,-2.36),(7.85,-9.66),(7.85,-10.40),(6.9,-10.43)]):
        d.serie("SacDuFournil"+str(i%3),(x,H0,z),.20*i,sac_grain,i%3)
        d.bloc((x,H0+.425,z),(.68,.85,.68))
    with place(d,a,-5.92,-3.45,H0,1.61,.80,.76):coffre(a,1.56,TERRA)

    # Niveau supérieur : une famille du quartier, pas un salon de thé.
    h=d.lot("LogisDuFournier","Mobilier domestique")
    with place(d,h,-6.46,-7.91,H2,1.69,2.26,1.66):lit(h,1.56)
    with place(d,h,-4.18,-8.2,H2,1.60,.82,.76):coffre(h,1.53,INDIGO)
    with place(d,h,-7.94,-4.88,H2,2.23,.74,2.08,-pi/2):vaisselier_garni(h,2.18)
    with place(d,h,1.26,-6.46,H2,2.26,1.40,.92):table_famille(h)
    for z in (-5.28,-7.63):
        with place(d,h,1.26,z,H2,1.99,.43,.50):banc(h,1.95)
    with place(d,h,7.86,-7.25,H2,2.94,.76,2.11,pi/2):vaisselier_garni(h,2.88)
    with place(d,h,6.47,-2.18,H2,1.6,.82,.76):coffre(h,1.56,INDIGO)
    with place(d,h,-4.95,-11.14,H2,2.62,.76,2.10):vaisselier_garni(h,2.55)
    with place(d,h,-2.05,-10.98,H2,1.60,.82,.76):coffre(h,1.55,INDIGO)
    with place(d,h,4.90,-9.20,H2,1.72,.86,1.35):coin_toilette(h)
    with place(d,h,-1.80,-3.65,H2,1.78,.44,.50):banc(h,1.74)
    # Draps devant le lit et coussins distincts sur coffre.
    with h.repere(-4.18,H2+.676,-8.2):
        for j in range(3):
            h.taille_douce((0,.07+j*.043,0),(1.10,.040,.53),SABLE if j%2 else INDIGO,ÉTOFFE,coupe=.016)
    # Décor mural sous hauteur de charpente ; ne pas superposer à une baie.
    dec=d.lot("PanneauxBleEtLinge","Ornements")
    for x,z,y,ang,mode in [(-4.65,-11.606,1.76,0,0),(-2.2,-11.606,2.48,0,1),(-1.35,-11.606,H0+1.55,0,0),(2.0,-11.606,H0+1.55,0,1),(-6.6,-11.606,H2+1.66,0,0),(1.0,-11.606,H2+1.66,0,1),(8.12,-4.85,H2+1.66,pi/2,1),(-8.12,-6.9,H2+1.45,-pi/2,0)]:
        with dec.repere(x,y,z,ang):panneau_ble(dec,mode)
    # Tapis tissé original, motifs de petits carreaux indigo et tons de miel.
    tapis=d.lot("TissageFournier","Ornements")
    x,z,y=1.24,-6.45,H2+.014
    tapis.bloc((x,y,z),(3.12,.019,3.35),INDIGO,ÉTOFFE)
    for s in (-1,1):
        tapis.bloc((x+s*1.46,y+.014,z),(.11,.011,3.32),SABLE,ÉTOFFE)
        for i in range(15):
            q=z-1.62+i*.215
            tapis.bloc((x+s*1.31,y+.019,q),(.20,.012,.08),MARMELADE,ÉTOFFE)
    # Deux tentures à coutures en diagonale, sans reproduire une illustration officielle.
    for x,z,a in [(-4.30,-11.58,0),(6.2,-.31,pi)]:
        with tapis.repere(x,H2+1.54,z,a):
            tapis.bloc((0,0,0),(1.47,1.55,.055),INDIGO,ÉTOFFE)
            cadre(tapis,0,0,.039,1.42,1.45,.056,SABLE,ÉTOFFE,profondeur=.024)
            for i in range(3):
                losange(tapis,0,(i-1)*.393,.057,.43,.155,MARMELADE,ÉTOFFE,.007)
            tapis.fut((-.79,.81,.005),(.79,.81,.005),.025,.025,FUME,BOIS,10)

    for y,h,locs in [(0,H0,[(-4,-2.4),(.1,-3.4),(-4,-6.2),(3.5,-5.4),(-6.9,-9.3),(6.1,-10.2)]),
        (H0,H,[(-5.5,-2.9),(3.4,-3.7),(-3.3,-6.1),(4.4,-7.2),(2.7,-9.4)]),
        (H2,H,[(-5.5,-6.4),(1.4,-5.2),(5.4,-4.4),(2.9,-9.2)])]:
        for x,z in locs:
            suspension(d,x,z,y+h-.70,y+h-.25,taille=.38,teinte="ffdc9b" if y<H2 else "f5d6ae",niveau=2.4,rayon=5.5,mouvement=.21)
    # Cadrages de pied ; ne placer aucune caméra dans un meuble ni dans une trémie.
    stations=[("Seuil",0,-1.65,0),("Fournées",-4.52,-.96,0),("Pétrin",-3.95,-6.2,0),("Paillasse",.1,-3.80,0),("Four",5.5,-5.85,0),
              ("Volée basse",-6.3,-10.48,0),("Palier bas",2.16,-10.48,H0),("Réserve",4.15,-7.77,H0),("Auge",-2.75,-6.87,H0),
              ("Volée haute",3.15,-1.45,H0),("Palier haut",-5.35,-1.45,H2),("Lit",-6.35,-6.25,H2),("Table",3.1,-6.45,H2),("Linge",5.53,-7.30,H2)]
    for nom,x,z,y in stations:nav(d,nom,x,z,y)
    for n,p,q,fov in [
        ("arrivee",(0,1.67,-1.65),(1.5,1.3,-6.1),69),
        ("fournees",(-4.52,1.67,-.96),(-4.52,.98,-2.27),65),
        ("petrissage",(-3.95,1.67,-6.2),(-3.96,.89,-5.02),58),
        ("four",(5.5,1.67,-5.85),(5.51,1.5,-8.02),65),
        ("retour",(0,1.67,-3.8),(0,1.6,-.12),66),
        ("escalier1",(-6.3,1.67,-10.48),(-1,2.1,-10.48),58),
        ("reserve",(4.15,H0+1.67,-7.77),(6.26,H0+1.18,-7.83),63),
        ("auge",(-2.75,H0+1.67,-6.87),(-2.75,H0+.97,-5.65),63),
        ("escalier2",(3.15,H0+1.67,-1.45),(-1.7,H0+1.8,-1.45),62),
        ("haut",(-5.35,H2+1.67,-1.45),(-2.5,H2+1.5,-5.8),66),
        ("lit",(-6.35,H2+1.67,-6.25),(-6.46,H2+.82,-7.91),61),
        ("table",(3.1,H2+1.67,-6.45),(1.26,H2+1.12,-6.46),64),
        ("linge",(5.53,H2+1.67,-7.30),(7.86,H2+1.24,-7.25),58)]:
        d.vue(n,p,q,fov)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100007 and len(p["volees"])==2 and len(p["vues"])>=12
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
    mats=preparer()
    d=construit();verifier(d)
    objets=[o.finir(mats) for o in d.lots.values()]
    from interieurs_001_blender import exemplaires
    exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan["volees"]),"sondes sur les deux volées")
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,D/2,H0),20,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
    fichier=sortie/"jeu/monde/interieurs_001_additions"/f"{CLE}.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)

if __name__=="__main__":main()
