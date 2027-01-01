"""E00070 : bains de quartier, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00070.py -- RACINE
"""
from math import cos,sin,pi,tau,exp
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange, exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie as _Baie,poutres,escalier,garde,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,melange
from mobilier_variantes import Meuble,Palette,placer
CLE="e00070"; SCENE="BainsE00070"
L,D=11.333688802,9.763310317
H0,H=4.073417097,3.142725669
SEUIL=(3397.258390656,1238.784527893)
DEHORS=(-.385422937,.922740028); DOOR_W,DOOR_H=1.539311099,2.770853307
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="49767a"; AQUA="81b3b0"; CRAIE="e0dfd1"; PIERRE="9daba6"; NOIR="465c5b"; BOIS_D="775d45"; PIN="b09c74"; LIN="d1cbb1"; OCRE="b59b68"
PAV=("9caeaa","aabbb5","c7d0c6","8da39d")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,PIN,BLEU,OCRE,AQUA,CRAIE)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def croisee_courte(m, w, h, typ, ton, ep, abaissement=0.0):
    """Laisser la vue ouverte, garder les gonds et la traverse à l'intérieur."""
    from charpente_logis import cadre, lame, rang, retombe, BOIS_NOIR, CHENE, CIDRE, NOYER, FER_NOIR, OR, BRONZE, VITRE
    r, t = w * 0.5, h * 0.5
    cadre(m, 0, 0, 0, w + 0.047, h + 0.047, 0.097, BOIS_NOIR, profondeur=ep + 0.018)
    cadre(m, 0, 0, ep * 0.5, w + 0.218, h + 0.202, 0.104, CHENE, profondeur=0.132)
    cadre(m, 0, 0, ep * 0.5 + 0.068, w + 0.255, h + 0.249, 0.029, CIDRE, profondeur=0.035)
    lame(m, (0, -t - 0.072, 0.139), (w + 0.383, 0.125, ep + 0.298), CHENE)
    m.bloc((0, -t - 0.149, 0.181), (w + 0.157, 0.036, 0.217), BOIS_NOIR, BOIS)
    if typ == "clos":
        for i in range(8):
            x = w * ((i + 0.5) / 8 - 0.5)
            m.bloc((x, 0, -0.021), (w * 0.125 - 0.004, h, 0.074), melange(ton, 0.78 + 0.19 * (i % 3)), BOIS)
        for s in (-1, 1):
            m.bloc((0, h * s * 0.321, 0.06), (w - 0.018, 0.076, 0.054), NOYER, BOIS)
            for x in (-0.37, 0.37):
                m.disque(x * w, h * s * 0.321, 0.094, 0.018, FER_NOIR, FER, 6, 0.037)
        return
    if typ == "jour":
        m.bloc((0, 0, -0.049), (w, h, 0.019), "f4d18c", VITRE)
    for s in (-1, 1):
        m.bloc((s * (r - 0.031), 0, 0), (0.044, h, 0.078), ton, BOIS)
        m.bloc((0, t * s * 0.912, 0.012), (w - 0.061, 0.036, 0.064), ton, BOIS)
        m.bloc((s * 0.449 * w, -t - 0.219, 0.151), (0.082, 0.188, 0.225), BOIS_NOIR, BOIS)
        for j in (-1, 1):
            m.bloc((s * (r - 0.014), h * j * 0.351, 0.047), (0.093, 0.126, 0.041), FER_NOIR, FER)
            m.disque(s * (r - 0.03), h * j * 0.351, 0.073, 0.014, OR, LAITON, 6, 0.017)
    if typ != "libre":
        m.bloc((0, h * 0.219, 0.029), (w, 0.041, 0.045), NOYER, BOIS)
        m.bloc((0, 0, 0.029), (0.042, h, 0.059), NOYER, BOIS)
        m.bloc((0.0, -0.101, 0.086), (0.066, 0.142, 0.052), FER_NOIR, FER)
        rang(m, (0.0, -0.077, 0.123), (0.091, -0.17, 0.142), 0.018, BRONZE, LAITON, 7)
    if typ in ("jour", "rideau", "libre"):
        rang(m, (-r - 0.374, t + 0.247 - abaissement, 0.265), (r + 0.374, t + 0.247 - abaissement, 0.265), 0.023, NOYER, BOIS, 9)
        for s in (-1, 1):
            u = s * (r + 0.069)
            m.boule((s * (r + 0.374), t + 0.247 - abaissement, 0.265), (0.058, 0.041, 0.041), OR, LAITON)
            retombe(m, u, -t + 0.110, 0.497, h + 0.070 - abaissement, ton, s, passe=0.267)
            if abaissement:
                # Fixation locale F1C: retour de tringle dans le pan, hors du vitrage.
                m.fut((s*(r + 0.374), t + 0.247 - abaissement, ep*0.5 - 0.012), (s*(r + 0.374), t + 0.247 - abaissement, 0.265), 0.018, 0.018, NOYER, BOIS, 9)

class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="jour":return super().poser(d,origine,a,ep)
        from charpente_logis import point
        return d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_courte,self.w,self.h,self.type,self.couleur,ep,0.150 if self.modele == "BathF1C" else 0.0)

def eau_ronde(m,y,r):
    m.fut((0,y-.012,0),(0,y,0),r,r,AQUA,ÉMAIL,28)
    # Muted concentric ripples in stone-green ceramic color; fixed decorative water.
    for i,rr in enumerate((r*.28,r*.55,r*.78)):
        # Couronne réellement annulaire : la primitive historique bouchait les disques.
        # Relief mince engagé de 1 mm dans l'eau, sans surfaces coplanaires entre anneaux.
        tour(m,(0,0,0),[(y-.001,rr),(y+.0075,rr),(y+.0075,rr-.009),(y-.001,rr-.009),(y-.001,rr)],
             ("9bbab6","8eb1ab","a1bdb5")[i],ÉMAIL,30,boucher=False)

def bain(m,mode):
    if mode==0:
        # Cylindrical stone soaking bowl with true inner wall and rounded lip.
        tour(m,(0,0,0),[(0,.64),(.08,.72),(.65,.89),(.80,.92),(.89,.88),(.91,.80),(.85,.72),(.19,.62)],PIERRE,GRÈS,32,boucher=False,nuance=.035)
        # Lèvre annulaire ouverte, contour/hauteur historiques conservés.
        tour(m,(0,0,0),[(.7975,.855),(.805,.865),(.835,.865),(.8425,.855),(.8425,.725),
             (.835,.715),(.805,.715),(.7975,.725),(.7975,.855)],CRAIE,GRÈS,32,boucher=False)
        eau_ronde(m,.715,.755)
        for i in range(10):
            a=tau*i/10
            with m.repere(.83*cos(a),.34,.83*sin(a),pi/2-a):losange(m,0,0,0,.093,.13,NOIR,GRÈS,.022)
    else:
        # Rectangular carved basin, hollow top and separate water plane.
        m.taille_douce((0,.12,0),(1.88,.24,1.56),PIERRE,GRÈS,coupe=.07)
        for x in (-.83,.83):m.taille_douce((x,.47,0),(.23,.72,1.55),PIERRE,GRÈS,coupe=.045)
        for z in (-.66,.66):m.taille_douce((0,.47,z),(1.67,.72,.24),PIERRE,GRÈS,coupe=.045)
        # Rebord continu en couronne octogonale biseautée, aucun chevauchement aux coins.
        def contour(x,z,cx,cz,y):
            return [(x-cx,y,z),(-x+cx,y,z),(-x,y,z-cz),(-x,y,-z+cz),
                    (-x+cx,y,-z),(x-cx,y,-z),(x,y,-z+cz),(x,y,z-cz)]
        ext=[contour(.97,.80,.125,.025,.80),contour(1.005,.835,.14,.025,.835),
             contour(1.005,.835,.14,.025,.905),contour(.97,.80,.125,.025,.94)]
        intr=[contour(.725,.575,.025,.025,.80),contour(.695,.545,.025,.025,.835),
              contour(.695,.545,.025,.025,.905),contour(.725,.575,.025,.025,.94)]
        for k in range(3):
            for i in range(8):
                j=(i+1)%8
                m.face([ext[k][i],ext[k+1][i],ext[k+1][j],ext[k][j]],CRAIE,GRÈS)
                m.face([intr[k][j],intr[k+1][j],intr[k+1][i],intr[k][i]],CRAIE,GRÈS)
        for i in range(8):
            j=(i+1)%8
            m.face([ext[3][i],intr[3][i],intr[3][j],ext[3][j]],CRAIE,GRÈS)
            m.face([ext[0][j],intr[0][j],intr[0][i],ext[0][i]],CRAIE,GRÈS)
        # Eau bord à bord, engagement d'environ 7 mm dans le mur intérieur.
        m.taille_douce((0,.69,0),(1.444,.022,1.094),AQUA,ÉMAIL,coupe=.035)
        for i in range(3):m.courbe([(-.48,.706,-.25+i*.23),(-.12,.707,-.27+i*.23),(.22,.706,-.24+i*.23),(.45,.706,-.25+i*.23)],.007,"9fbdb6",ÉMAIL,6)
        for u in (-.55,0,.55):losange(m,u,.49,.79,.095,.135,NOIR,GRÈS,.022)

def paravent(m,mode):
    # Privacy screen: wooden lattice above washed linen backdrop, open sides.
    for x in (-.67,.67):
        m.taille_douce((x,1.06,0),(.13,2.12,.13),BOIS_D,BOIS,coupe=.028)
        m.taille_douce((x,.055,0),(.26,.11,.44),BOIS_D,BOIS,coupe=.025)
    m.taille_douce((0,.85,0),(1.28,1.30,.07),LIN,ÉTOFFE,coupe=.035)
    for j in range(7):m.taille_douce((-.55+j*.18,.85,.047),(.038,1.25,.04),CRAIE,ÉTOFFE,coupe=.012)
    for x in (-.44,-.15,.15,.44):
        m.poutre((x,1.57,0),(x+.10,2.02,0),.035,BOIS_D,BOIS)
        m.poutre((x+.10,1.57,0),(x,2.02,0),.035,PIN,BOIS)
    m.taille_douce((0,2.06,0),(1.41,.10,.15),BLEU,BOIS,coupe=.03)

def verseuse(m,mode):
    col=(PIERRE,CRAIE,BLEU)[mode%3]
    tour(m,(0,0,0),[(0,.10),(.035,.14),(.24,.18),(.39,.10),(.45,.12),(.45,.09),(.06,.07)],col,ÉMAIL,20,boucher=False,nuance=.025)
    m.courbe([(-.11,.34,0),(-.23,.36,0),(-.29,.22,0),(-.16,.13,0)],.029,col,ÉMAIL,7)

def lavabo(m,mode):
    m.taille_douce((0,.075,0),(1.00,.15,.74),PIERRE,GRÈS,coupe=.045)
    tour(m,(0,.15,0),[(0,.24),(.48,.20),(.60,.34)],PIERRE,GRÈS,20,boucher=True,nuance=.025)
    tour(m,(0,.72,0),[(0,.28),(.10,.48),(.18,.50),(.20,.43),(.05,.27)],CRAIE,GRÈS,24,boucher=False,nuance=.02)
    eau_ronde(m,.805,.385)
    # Plateau de rinçage sur les deux lèvres opposées : assise de la verseuse.
    m.taille_douce((0,.933,-.13),(.96,.030,.24),PIN,BOIS,coupe=.008)
    with m.repere(.28,.947,-.13):verseuse(m,mode)

def banc_lattes(m,mode):
    for x in (-.65,.65):
        for z in (-.22,.22):m.poutre((x,-.001,z),(x,.49,z),.12,BOIS_D,BOIS)
    for j in range(5):m.taille_douce((0,.53,(j-2)*.10),(1.48,.105,.085),PIN,BOIS,coupe=.025)
    for x in (-.46,.46):m.taille_douce((x,.618,0),(.32,.08,.42),(CRAIE,LIN)[mode%2],ÉTOFFE,coupe=.026)

def casiers(m,mode):
    # Hooks, folded towels and shelves for guests, not lockers with actual controls.
    m.taille_douce((0,1.04,-.29),(1.58,2.08,.12),NOIR,BOIS,coupe=.035)
    for x in (-.73,.73):m.taille_douce((x,1.04,0),(.12,2.08,.61),BOIS_D,BOIS,coupe=.025)
    for y in (.16,.65,1.65,2.03):m.taille_douce((0,y,0),(1.57,.09,.63),PIN,BOIS,coupe=.025)
    for i in range(3):
        x=(i-1)*.43;m.courbe([(x,1.43,-.235),(x,1.43,.04),(x,1.49,.10)],.026,OCRE,BOIS,6)
        for j in range(3):m.taille_douce((x,.225+j*.075,0),(.34-j*.015,.075,.43-j*.03),(LIN,CRAIE,AQUA)[(i+j)%3],ÉTOFFE,coupe=.027)
        if i!=1:
            with m.repere(x,.694,.03):verseuse(m,i)

def plaque(m,mode):
    # Mosaic pattern echoes waves instead of textual signage.
    m.taille_douce((0,0,-.045),(1.50,.86,.12),NOIR,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.43,.78,.045,PIN,profondeur=.033)
    for i in range(6):
        for j in range(3):
            x=(i-2.5)*.216;y=(j-1)*.226
            m.taille_douce((x,y,.054),(.205,.214,.06),(AQUA,CRAIE,BLEU,PIERRE)[(i+j+mode)%4],GRÈS,coupe=.012)
    for j in range(2):m.courbe([(-.55,.085+j*.21,.099),(-.20,.12+j*.21,.099),(.18,.045+j*.21,.099),(.54,.085+j*.21,.099)],.016,CRAIE,GRÈS,6)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CRAIE,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.0275,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)
    with m.repere(0,0,-.20):verseuse(m,2)

def construit():
    d=Interieur(100070,"Bains des pierres douces","Porte des bains de quartier",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Pierres douces",superpose=True,largeur_entree=.65,largeur_sortie=.65,portee=3.5,accueil=1.71,regard=-.365,orientation_accueil=-1.5745,
        eclairage={"fond":"c8d6d2","ambiant":"e1e9df","energie":.34,"brume":"d0d9d3","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-4.92,-3.15],[-4.92,-6.40]],
        parcours=[[0,-3.15,0],[-4.92,-3.15,0],[-4.92,-6.40,0],[-3.95,-6.40,0],[2.95,-6.40,H0],[3.86,-6.40,H0],[3.86,-4.40,H0],
           [0,-4.40,H0],[-3.3,-4.40,H0],[0,-4.40,H0],[3.86,-4.40,H0],[3.86,-6.40,H0],[2.95,-6.40,H0],[-3.95,-6.40,0],[-4.92,-6.40,0],[-4.92,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.56,.42),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-3.2,1.55,1.48,1.58,"jour","BathF"+str(niveau)+"A",BLEU),Baie(3.2,1.55,1.48,1.58,"jour","BathF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","BathF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("d7e3de","e4dece")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c2d5d0","dedbc9")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d2dfd8","e2dccf")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-4.60,2.95,-7.65,-5.15
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.65,.31),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-3.95,hx1,-6.40,1.56,H0,n=25,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeBains","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)





    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Two distinct private tubs, clear central aisle, screens on outer corners.
    serie("BainRond",bain,0,-2.60,-1.70,0,1.90,1.90,.94)
    serie("BainCarre",bain,1,2.67,-1.70,0,2.03,1.67,.95)
    serie("ParaventBains",paravent,0,-4.02,-1.45,0,1.47,.45,2.12,pi/2)
    serie("ParaventBains",paravent,0,4.12,-1.45,0,1.47,.45,2.12,pi/2)
    serie("ParaventBains",paravent,0,-2.55,-4.02,0,1.47,.45,2.12)
    serie("ParaventBains",paravent,0,2.55,-4.02,0,1.47,.45,2.12)
    serie("BancBains0",banc_lattes,0,0,-4.15,0,1.50,.58,.70)
    serie("LavaboBains0",lavabo,0,4.36,-5.80,0,1.10,.99,1.42)
    serie("CasiersBains",casiers,0,4.25,-8.70,0,1.64,.66,2.08)
    serie("BancBains1",banc_lattes,1,1.20,-8.80,0,1.50,.58,.70)
    serie("LavaboBains1",lavabo,1,-1.70,-8.72,0,1.10,.99,1.42)
    # Gardien, logis et repos. Smaller furniture silhouettes for compact shell.
    nom_lit,_=meuble(Meuble("lit","montants",1.37,2.04,1.17,70001,LOGIS),-3.75,-1.45,H0,pi/2)
    # Lattes sous le matelas, appui vertical discret sur les rails historiques.
    lot_lit=d.lots[nom_lit[:-2]]
    for zlit in (-.78,-.47,-.16,.16,.47,.78):
        lot_lit.taille_douce((0,.4485,zlit),(1.30,.020,.15),LOGIS.ossature,BOIS,coupe=.004)
    meuble(Meuble("rangement","coffre",1.20,.68,.66,70002,LOGIS),-1.72,-1.15,H0)
    serie("CasiersBains",casiers,0,-4.80,-3.35,H0,1.64,.66,2.08,-pi/2)
    meuble(Meuble("table","pied_central",1.47,1.07,.87,70003,LOGIS),1.25,-1.60,H0)
    d.serie("RepasBains",(1.25,H0+.869,-1.60),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.48,.58,.56,70004,LOGIS),1.25,-2.74,H0)
    meuble(Meuble("rangement","commode",1.51,.64,1.09,70005,LOGIS),4.45,-1.50,H0,pi/2)
    serie("LavaboBains2",lavabo,2,4.27,-8.70,H0,1.10,.99,1.42)
    serie("BancBains1",banc_lattes,1,1.20,-8.80,H0,1.50,.58,.70)
    for y,x,z,a,k,hy in [(0,-.25,-9.35931,0,0,1.30),(0,-5.262845,-1.65,-pi/2,1,1.63),(0,5.262845,-3.35,pi/2,2,1.64),(0,-2.95,-9.35931,0,2,1.60),
              (H0,-5.262845,-1.60,-pi/2,1,1.59),(H0,-5.262845,-6.25,-pi/2,2,1.60),(H0,5.262845,-3.85,pi/2,1,1.62),(H0,-1.85,-9.35931,0,0,1.62)]:
        d.serie("PlaqueBains"+str(k),(x,y+hy,z),a,plaque,k)
    t=d.lot("DecorBains","Ornements")
    for j in range(10):
        for e in (-1,1):
            with t.repere(e*.66,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),AQUA if j%2 else BLEU,GRÈS)
    t.taille_douce((-3.05,H0+.015,-3.60),(1.40,.026,.55),BLEU,ÉTOFFE,coupe=.015)
    for x in (-3.61,-3.36,-3.11,-2.86,-2.61):t.bloc((x,H0+.034,-3.82),(.14,.012,.12),CRAIE,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-2.60,-1.70),(2.67,-1.70),(0,-4.15),(4.36,-5.80),(-1.70,-8.72),(4.25,-8.70)]),
              (H0,H,[(-3.75,-1.45),(1.25,-1.60),(4.45,-1.50),(4.27,-8.7),(-1.8,-8.7)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneBainsH" if y else "LanterneBainsB",(x,h0,z),0,lanterne,.38,.471 if y else .46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-3.2,3.2):d.lumiere((x,y+2.10,-.62),"e5f0e2",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Bain rond",-2.6,-3.08,0),("Bain carré",2.67,-3.08,0),("Banc",0,-3.40,0),("Rinçage",4.36,-4.78,0),("Vestiaire",3.80,-7.30,0),("Deuxième rinçage",-1.70,-7.74,0),("Volée",-4.92,-6.40,0),
        ("Palier",3.86,-6.4,H0),("Logis",-3.75,-2.70,H0),("Repas",1.25,-3.60,H0),("Linge",3.44,-1.50,H0),("Repos",4.27,-7.72,H0),("Coffre",-1.72,-2.20,H0)]
    targets=[(2.67,.65,-1.70),(-2.60,.70,-1.70),(2.67,.68,-1.70),(0,.7,-4.15),(4.36,.90,-5.80),(4.25,1.23,-8.70),(-1.70,.9,-8.72),(-1.0,2.2,-6.40),(1.25,H0+1.04,-1.60),(-3.75,H0+.9,-1.45),(1.25,H0+.98,-1.60),(4.45,H0+1.14,-1.50),(4.27,H0+.90,-8.70),(-1.72,H0+.55,-1.15)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","bain-rond","bain-carre","banc","rincage","vestiaire","rincage2","escalier","palier","logis","repas","linge","repos","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100070 and len(p["volees"])==1 and len(p["vues"])==14
    assert abs(sum(v*v for v in p["dehors"])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= L/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -D
    assert max(y for x,z,w,dep,y in p["pieces"])==H0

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
