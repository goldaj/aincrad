"""E00074 : maison d’étude et apprentissage, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00074.py -- RACINE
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
CLE="e00074"; SCENE="EtudeE00074"
L,D=12.036266727,10.390068782
H0,H=4.028448232,3.271996344
SEUIL=(3345.868699341,1241.782243958)
DEHORS=(-.408330475,.912834171); DOOR_W,DOOR_H=1.634733342,2.884827645
X=L/2-.18; ZF=-.125; ZR=-D+.18
VERT="657456"; ROUGE="934d48"; NOIX="513b32"; CREME="e3d3a9"; BOIS_D="795541"; MIEL="b49663"; LIN="d1b695"; OCRE="b79c62"; ARDOISE="53636b"; PIERRE="b3a58e"
PAV=("b1a58d","c6b7a0","b6a48b","cbbba5")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,VERT,OCRE,ROUGE,CREME)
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
        return d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_courte,self.w,self.h,self.type,self.couleur,ep,0.020 if self.modele == "EtudeF1C" else 0.0)


def livre(m,mode):
    col=(VERT,ROUGE,ARDOISE,BOIS_D)[mode%4]
    m.taille_douce((0,.027,0),(.62,.054,.43),col,BOIS,coupe=.016)
    for x in (-.145,.145):
        m.taille_douce((x,.065,0),(.271,.025,.398),CREME,ÉTOFFE,coupe=.009)
        for k in range(6):m.bloc((x,.081,-.143+k*.049),(.20,.004,.008),NOIX,BOIS)
    m.courbe([(0,.08,-.20),(0,.105,0),(0,.08,.20)],.009,OCRE,ÉTOFFE,6)

def tablette(m,mode):
    m.taille_douce((0,.038,0),(.62,.076,.45),BOIS_D,BOIS,coupe=.027)
    m.taille_douce((0,.083,0),(.54,.018,.37),ARDOISE,GRÈS,coupe=.013)
    for k in range(3):m.courbe([(-.18,.096,-.11+k*.10),(-.08,.096,-.14+k*.10),(.04,.096,-.10+k*.10),(.18,.096,-.13+k*.10)],.008,CREME,GRÈS,5)
    m.taille_douce((.22,.103,.15),(.07,.022,.035),CREME,GRÈS,coupe=.007)

def pupitre(m,mode):
    # Writing table and integrated seat, sculptural silhouette; no UI interaction.
    for x in (-.53,.53):
        for z in (-.27,.23):m.poutre((x,-.006,z),(x*.95,.74,z),.11,BOIS_D,BOIS)
    m.taille_douce((0,.79,0),(1.24,.13,.69),MIEL,BOIS,coupe=.045)
    m.taille_douce((0,.875,-.26),(1.19,.06,.10),NOIX,BOIS,coupe=.022)
    with m.repere(-.23,.854,.025,pi*.06):tablette(m,mode)
    if mode%2==0:
        m.taille_douce((.34,.88,.13),(.23,.05,.22),LIN,ÉTOFFE,coupe=.02)
    else:
        with m.repere(.31,.856,.03):
            tour(m,(0,0,0),[(0,.071),(.035,.095),(.14,.08),(.175,.05),(.175,.043),(.04,.033)],NOIX,ÉMAIL,12,boucher=False,nuance=.025)
            m.courbe([(.0,.11,0),(.05,.29,-.03),(.13,.35,-.06)],.012,MIEL,BOIS,5)
    for x in (-.39,.39):
        for z in (.47,.74):m.poutre((x,-.006,z),(x,.45,z),.08,BOIS_D,BOIS)
    m.taille_douce((0,.48,.60),(.98,.11,.44),MIEL,BOIS,coupe=.042)
    m.taille_douce((0,.55,.60),(.87,.07,.37),(VERT,ROUGE,LIN)[mode%3],ÉTOFFE,coupe=.035)

def rang_livre(m,mode):
    # Narrow bookcase with mixed folio formats and irregular stacks.
    for x in (-.93,.93):m.taille_douce((x,1.10,0),(.125,2.2,.60),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.10,-.27),(1.97,2.2,.09),BOIS_D,BOIS,coupe=.025)
    for y in (.16,.75,1.34,1.97):m.taille_douce((0,y,0),(1.97,.085,.65),MIEL,BOIS,coupe=.025)
    cols=(VERT,ROUGE,ARDOISE,MIEL,BOIS_D,LIN)
    for j,y in enumerate((.2015,.7915,1.3815)):
        for i in range(9):
            if (i+j+mode)%6==0:continue
            x=(i-4)*.198;h=.32+.04*((i+3*j+mode)%4);w=.110+.013*((i+j)%3);c=cols[(i*3+j+mode)%6]
            m.taille_douce((x,y+h*.5,0),(w,h,.37),c,BOIS,coupe=.015)
            m.taille_douce((x,y+h*.5,.187),(w*.66,h*.86,.021),CREME,ÉTOFFE,coupe=.008)
            for k in range(2):m.bloc((x,y+.07+k*.07,.203),(w*.64,.012,.014),OCRE,BOIS)
    m.taille_douce((0,2.14,0),(2.05,.14,.67),VERT,BOIS,coupe=.035)

def lutrin(m,mode):
    # Wide sloped lectern with faceted support and open book.
    m.taille_douce((0,.095,0),(.99,.19,.81),NOIX,BOIS,coupe=.05)
    tour(m,(0,.19,0),[(0,.19),(.20,.18),(.66,.13),(.81,.24)],BOIS_D,BOIS,10,boucher=True,nuance=.035)
    m.taille_douce((0,.99,0),(1.13,.14,.77),MIEL,BOIS,coupe=.06)
    m.taille_douce((0,1.10,-.25),(1.03,.095,.15),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.105,.003),(.92,.10,.65),LIN,ÉTOFFE,coupe=.025)
    with m.repere(0,1.154,0):livre(m,mode)
    losange(m,0,.68,.26,.12,.19,OCRE,BOIS,.035)

def planche(m,mode):
    # Board with geometric marks, neutral instructional icons only.
    m.taille_douce((0,0,-.045),(1.82,1.18,.12),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.72,1.08,.045,MIEL,profondeur=.033)
    m.taille_douce((0,0,.053),(1.57,.95,.05),ARDOISE,GRÈS,coupe=.013)
    for i in range(3):
        x=(i-1)*.48;h=.18+i*.06
        m.courbe([(x-.14,-.27,.087),(x-.14,-.27+h,.087),(x+.14,-.27+h,.087),(x+.14,-.27,.087)],.013,CREME,GRÈS,6)
        m.courbe([(x-.17,.13,.087),(x,.35,.087),(x+.17,.13,.087)],.012,LIN,GRÈS,6)
    m.taille_douce((0,-.56,.10),(1.48,.08,.15),MIEL,BOIS,coupe=.02)
    for x in (-.36,.19):m.taille_douce((x,-.50,.14),(.22,.038,.045),CREME,GRÈS,coupe=.01)

def coffre_livre(m,mode):
    m.taille_douce((0,.035,0),(.73,.07,.48),ROUGE,BOIS,coupe=.03)
    for i in range(3):m.taille_douce((.02*i,.10+.07*i,0),(.60-.05*i,.065,.42-.02*i),(VERT,ARDOISE,CREME)[i],BOIS,coupe=.013)
    m.taille_douce((.17,.35,0),(.11,.18,.13),LIN,ÉTOFFE,coupe=.024)

def construit():
    d=Interieur(100074,"Maison des premiers savoirs","Porte des premiers savoirs",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Premiers savoirs",superpose=True,largeur_entree=.65,largeur_sortie=.65,portee=3.5,accueil=1.71,regard=-.19,orientation_accueil=-1.52,
        eclairage={"fond":"dec7aa","ambiant":"e9d8bd","energie":.34,"brume":"d2bda5","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-5.20,-3.15],[-5.20,-7.00]],
        parcours=[[0,-3.15,0],[-5.20,-3.15,0],[-5.20,-7.00,0],[-4.25,-7.00,0],[2.95,-7.00,H0],[3.86,-7.00,H0],[3.86,-4.65,H0],
           [0,-4.65,H0],[-3.4,-4.65,H0],[0,-4.65,H0],[3.86,-4.65,H0],[3.86,-7.00,H0],[2.95,-7.00,H0],[-4.25,-7.00,0],[-5.20,-7.00,0],[-5.20,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.65,.55),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-3.7,1.75,1.55,1.58,"jour","EtudeF"+str(niveau)+"A",VERT),Baie(3.7,1.75,1.55,1.58,"jour","EtudeF"+str(niveau)+"B",VERT)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=VERT))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","EtudeF"+str(niveau)+"C",VERT))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e7d8b8","e0d1b6")[niveau],bois=VERT,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("ddc7a6","d7cdb5")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("dfd2b2","e4d7bc")[niveau],bois=VERT,lambris=.80)
    hx0,hx1,hz0,hz1=-4.95,2.95,-8.25,-5.75
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.7,.32),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-4.25,hx1,-7.00,1.56,H0,n=26,ouvert=False,retour=None,couleur=VERT)
    g=d.lot("GardeEtude","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=VERT,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=VERT,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)






    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Two groups of writing places, one small lectern, and book shelving.
    serie("PupitreEtude0",pupitre,0,-3.58,-1.38,0,1.27,1.45,1.18)
    serie("PupitreEtude1",pupitre,1,-1.92,-1.38,0,1.27,1.45,1.18)
    serie("PupitreEtude2",pupitre,2,2.10,-1.38,0,1.27,1.45,1.18)
    serie("PupitreEtude0",pupitre,0,3.76,-1.38,0,1.27,1.45,1.18)
    serie("PupitreEtude1",pupitre,1,3.76,-3.90,0,1.27,1.45,1.18)
    serie("LutrinEtude",lutrin,0,1.75,-5.18,0,1.15,.84,1.30,pi)
    serie("RangLivreEtude0",rang_livre,0,5.08,-6.27,0,2.08,.68,2.22,pi/2)
    serie("RangLivreEtude1",rang_livre,1,-2.60,-9.43,0,2.08,.68,2.22)
    serie("RangLivreEtude2",rang_livre,2,4.2,-9.43,0,2.08,.68,2.22)
    meuble(Meuble("table","treteaux",1.74,.81,.93,74001,PALETTE),.50,-9.43,0)
    d.serie("LivreEtude",(.50,.929,-9.43),.2,livre,1)
    meuble(Meuble("banc","coffre_siege",1.50,.58,.55,74002,PALETTE),-3.2,-4.28,0)
    # Upper room: teacher's household, study and private shelves.
    lit_nom,_=meuble(Meuble("lit","montants",1.40,2.08,1.26,74003,LOGIS),-3.72,-1.50,H0,pi/2)
    assert lit_nom=="SerieMVf4c53dbf0f23126715b9_0"
    # Sommier en quatre lattes discrètes : rails locaux haut .474447, matelas bas .4914.
    sommier=d.lots[lit_nom[:-2]]
    for z_latte in (-.63,-.21,.21,.63):
        sommier.bloc((0,.4805,z_latte),(1.32,.025,.13),LOGIS.ossature,BOIS)
    meuble(Meuble("rangement","coffre",1.37,.68,.70,74004,LOGIS),-1.60,-1.18,H0)
    d.serie("CoffreLivreEtude",(-1.60,H0+.699,-1.18),0,coffre_livre,0)
    serie("RangLivreEtude2",rang_livre,2,-5.07,-3.61,H0,2.08,.68,2.22,-pi/2)
    meuble(Meuble("table","pied_central",1.50,1.13,.89,74005,LOGIS),1.31,-1.58,H0)
    d.serie("LivreEtude",(1.31,H0+.889,-1.58),0,livre,0)
    meuble(Meuble("banc","dossier",1.5,.58,1.03,74006,LOGIS),1.31,-2.74,H0)
    serie("PupitreEtude2",pupitre,2,4.1,-1.65,H0,1.27,1.45,1.18)
    serie("RangLivreEtude1",rang_livre,1,4.15,-9.43,H0,2.08,.68,2.22)
    meuble(Meuble("rangement","commode",1.51,.64,1.03,74007,LOGIS),5.03,-4.12,H0,pi/2)
    d.serie("CoffreLivreEtude",(5.03,H0+1.029,-4.12),pi/2,coffre_livre,0)
    meuble(Meuble("banc","coffre_siege",1.60,.60,.56,74008,LOGIS),.70,-9.40,H0)
    for y,x,z,a,k,hy in [(0,-.24,-5.90,0,0,1.4),(0,-5.53,-1.65,-pi/2,1,1.63),(0,5.53,-2.65,pi/2,2,1.64),(0,-4.65,-9.90,0,2,1.65),
              (H0,-5.53,-1.55,-pi/2,1,1.61),(H0,-5.53,-5.35,-pi/2,2,1.58),(H0,5.53,-3.0,pi/2,1,1.62),(H0,-2.85,-9.90,0,0,1.62)]:
        d.serie("PlancheEtude"+str(k),(x,y+hy,z),a,planche,k)
        # Quatre entretoises derrière chaque panneau, portées mesurées du dos -.105
        # aux vrais parements; pas d'emprise hors panneau ni de modification Appuis.
        mur_dos=-.355 if z==-5.90 else (-.190068817 if z==-9.90 else -.188133449)
        dos_avant=-.102;dos_arriere=mur_dos-.004
        with d.lot("Boiseries").repere(x,y+hy,z,a):
            for bx in (-.48,.48):
                for by in (-.30,.30):
                    d.lots["Boiseries"].bloc((bx,by,(dos_avant+dos_arriere)*.5),(.10,.10,dos_avant-dos_arriere),NOIX,BOIS)
    t=d.lot("DecorEtude","Ornements")
    for j in range(9):
        for e in (-1,1):
            with t.repere(e*.65,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),VERT if j%2 else ROUGE,GRÈS)
    t.taille_douce((-3.05,H0+.015,-3.68),(1.46,.026,.64),VERT,ÉTOFFE,coupe=.015)
    for x in (-3.61,-3.36,-3.11,-2.86,-2.61):t.bloc((x,H0+.034,-3.90),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-3.58,-1.38),(3.76,-1.38),(3.76,-3.90),(1.75,-5.18),(-2.60,-9.43),(4.20,-9.43)]),
             (H0,H,[(-3.72,-1.50),(1.31,-1.58),(4.1,-1.65),(4.15,-9.43),(-3.8,-9.2)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneEtudeH" if y else "LanterneEtudeB",(x,h0,z),0,lanterne,.38,.47 if y else .46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-3.7,3.7):d.lumiere((x,y+2.10,-.62),"f5e2be",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Pupitres gauche",-3.0,-2.64,0),("Pupitres droite",2.10,-2.52,0),("Démonstration",1.75,-4.32,0),("Pupitre isolé",2.55,-3.90,0),("Bibliothèque",3.60,-5.30,0),("Archives",3.80,-7.70,0),("Volée",-5.20,-7.00,0),
        ("Palier",3.86,-7.0,H0),("Logis",-3.72,-2.73,H0),("Table",1.31,-3.59,H0),("Lecteur",4.10,-2.87,H0),("Réserve",3.82,-7.65,H0),("Coffre",-1.60,-2.05,H0)]
    targets=[(3.2,1.05,-1.38),(-3.58,.95,-1.38),(2.10,.95,-1.38),(1.75,1.1,-5.18),(3.76,.94,-3.90),(5.08,1.2,-6.27),(4.2,1.2,-9.43),(-1.0,2.2,-7.00),(1.31,H0+1.04,-1.58),(-3.72,H0+.87,-1.50),(1.31,H0+.98,-1.58),(4.10,H0+.95,-1.65),(4.15,H0+1.2,-9.43),(-1.60,H0+.55,-1.18)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","pupitres-g","pupitres-d","lutrin","pupitre","bibliotheque","archives","escalier","palier","logis","table","lecteur","reserve","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100074 and len(p["volees"])==1 and len(p["vues"])==14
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
