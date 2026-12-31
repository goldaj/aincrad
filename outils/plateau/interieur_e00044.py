"""E00044 : atelier d’automates original, sans attribution canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00044.py -- RACINE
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
from mobilier_variantes import Meuble,Palette,placer,structure
CLE="e00044"; SCENE="AutomatesE00044"
L,D=19.237688217,12.190896613
H0,H=3.821095652,2.948054447
SEUIL=(3299.834156494,1223.503395386)
DEHORS=(-.389766976,.920913516); DOOR_W,DOOR_H=2.612811020,2.599217136
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="3a6176"; LAQUE="425055"; CUIVRE="bd9357"; IVOIRE="decba6"; BOIS_D="5a4538"; NOIX="453832"; LIN="b6a48a"; SAUGE="77887d"; PIERRE="a9a49a"
PAV=("afa7a1","c2b5a2","c4bcb0","baa795")
LAMES=("b79673","bda381","ad8e75","b9a187")
PALETTE=Palette("695246","bd9d73",LAQUE,CUIVRE,BLEU,IVOIRE)
LOGIS=Palette("674e42","b59c81","344b50","bd9764","839c93","dfd4b8")
TEINTES=("385a83","be7250","bda158","718565","8b657b","e0d0b1")


# E44: raccourcir seulement les retombées jour de 346 mm, haut et tringle préservés.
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
        if self.type != "jour":
            return super().poser(d,origine,a,ep)
        from charpente_logis import point
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_courte,self.w,self.h,self.type,self.couleur,ep,0.340 if self.modele == "HorF1C" else 0.0)


def oiseau(m,mode):
    # Figurine de laiton et bois, articulation purement ornementale.
    ton=(BLEU,SAUGE,IVOIRE)[mode%3]
    m.fut((0,0,0),(0,.065,0),.21,.21,NOIX,BOIS,14)
    m.fut((0,.065,0),(0,.127,0),.15,.17,CUIVRE,LAITON,14)
    for x in (-.10,.10):m.fut((x,.13,0),(x,.32,0),.024,.023,CUIVRE,LAITON,8)
    m.boule((0,.39,0),(.18,.20,.245),ton,BOIS,14,8)
    m.boule((0,.56,.16),(.12,.13,.12),ton,BOIS,12,7)
    m.fut((0,.56,.26),(0,.52,.39),.057,.008,CUIVRE,LAITON,8)
    for side in (-1,1):
        m.boule((side*.101,.59,.22),(.021,.022,.021),NOIX,BOIS,8,4)
        base=[(side*.13,.47,.12),(side*.40,.63,-.04),(side*.51,.51,-.14),(side*.26,.30,-.24),(side*.14,.28,-.04)]
        m.face(base,ton,BOIS)
        m.face(list(reversed([(x,y-.025,z) for x,y,z in base])),NOIX,BOIS)
        for i in range(5):
            m.courbe([(side*.17,.40,-.01),(side*(.27+i*.041),.43+i*.028,-.16)],.009,CUIVRE,LAITON,5)
        m.boule((side*.16,.41,.035),(.030,.042,.042),CUIVRE,LAITON,10,5)
    for i in range(3):
        m.poutre((0,.34,-.16),((i-1)*.12,.28,-.43),.055,ton,BOIS)

def oiseau_etal(m,mode):
    # Figurine de laiton et bois, articulation purement ornementale.
    ton=(BLEU,SAUGE,IVOIRE)[mode%3]
    m.fut((0,0,0),(0,.065,0),.21,.21,NOIX,BOIS,14)
    m.fut((0,.065,0),(0,.127,0),.15,.17,CUIVRE,LAITON,14)
    for x in (-.10,.10):m.fut((x,.13,0),(x,.32,0),.024,.023,CUIVRE,LAITON,8)
    m.boule((0,.39,0),(.18,.20,.245),ton,BOIS,14,8)
    m.boule((0,.52,.16),(.12,.13,.12),ton,BOIS,12,7)
    m.fut((0,.52,.26),(0,.48,.32),.057,.008,CUIVRE,LAITON,8)
    for side in (-1,1):
        m.boule((side*.101,.55,.22),(.021,.022,.021),NOIX,BOIS,8,4)
        base=[(side*.13,.47,.12),(side*.30,.63,-.04),(side*.35,.51,-.14),(side*.23,.30,-.22),(side*.14,.28,-.04)]
        m.face(base,ton,BOIS)
        m.face(list(reversed([(x,y-.025,z) for x,y,z in base])),NOIX,BOIS)
        for i in range(5):
            m.courbe([(side*.17,.40,-.01),(side*(.22+i*.025),.43+i*.028,-.16)],.009,CUIVRE,LAITON,5)
        m.boule((side*.16,.41,.035),(.030,.042,.042),CUIVRE,LAITON,10,5)
    for i in range(3):
        m.poutre((0,.34,-.16),((i-1)*.12,.28,-.23),.055,ton,BOIS)

def bateau(m,mode):
    # Vague et coque de jouet miniature, pose figée.
    m.taille_douce((0,.075,0),(1.2,.15,.68),NOIX,BOIS,coupe=.055)
    for j in range(3):
        m.courbe([(-.52+i*.104,.145+.035*sin(i*1.1+j),-.21+j*.2) for i in range(11)],.045,(BLEU,SAUGE,"94a9a9")[j],BOIS,6)
    # coque sculptée en profil facetté.
    coque=[(-.47,.24,-.14),(.32,.24,-.15),(.47,.33,0),(.32,.24,.14),(-.47,.24,.14),(-.53,.31,0)]
    m.face(coque,BOIS_D,BOIS)
    for i in range(len(coque)):
        a,b=coque[i],coque[(i+1)%len(coque)]
        m.face([a,b,(b[0]*.78,.16,b[2]*.59),(a[0]*.78,.16,a[2]*.59)],NOIX,BOIS)
    m.fut((.0,.24,0),(.0,.91,0),.026,.022,CUIVRE,LAITON,8)
    m.face([(.035,.82,.0),(.035,.38,.0),(.34,.38,.055)],IVOIRE,ÉTOFFE)
    m.face([(.035,.82,-.008),(.34,.38,.047),(.035,.38,-.008)],IVOIRE,ÉTOFFE)
    m.face([(-.04,.74,0),(-.36,.40,-.05),(-.04,.40,0)],TEINTES[mode%6],ÉTOFFE)
    m.face([(-.04,.74,-.008),(-.04,.40,-.008),(-.36,.40,-.058)],TEINTES[mode%6],ÉTOFFE)
    m.boule((0,.92,0),(.042,.035,.042),CUIVRE,LAITON,8,4)

def cheval(m,mode):
    # Petite silhouette de manège en bois, pose décorative.
    ton=(IVOIRE,"b89366",SAUGE)[mode%3]
    m.boule((0,.42,0),(.24,.14,.12),ton,BOIS,12,6)
    m.poutre((.14,.42,0),(.23,.66,0),.13,ton,BOIS)
    m.boule((.26,.66,0),(.13,.095,.08),ton,BOIS,10,5)
    for s in (-1,1):
        m.poutre((.26,.70,s*.04),(.24,.82,s*.05),.037,ton,BOIS)
        for x in (-.15,.15):
            m.poutre((x,.35,s*.075),(x+s*.035,.14,s*.09),.058,ton,BOIS)
            m.taille_douce((x+s*.035,.13,s*.09),(.085,.04,.075),NOIX,BOIS,coupe=.012)
    m.courbe([(-.22,.45,0),(-.33,.39,0),(-.37,.27,0)],.034,NOIX,BOIS,7)
    m.boule((0,.52,0),(.11,.04,.11),BLEU,BOIS,10,5)

def socle(m,mode):
    tour(m,(0,0,0),[(0,.82),(.10,.82),(.15,.55),(.60,.44),(.68,.55),(.73,1.05),(.80,1.05)],LAQUE if mode else NOIX,BOIS,24,boucher=True,nuance=.04)
    m.couronne(0,.115,0,.68,.028,CUIVRE,BOIS,24)
    m.couronne(0,.758,0,1.04,.018,CUIVRE,LAITON,28)
    for i in range(8):
        a=tau*i/8
        m.boule((.52*cos(a),.38,.52*sin(a)),(.045,.07,.045),CUIVRE,BOIS,8,4)

def carrousel(m,mode):
    # Manège miniature fixe et sans musique, pièces stylisées.
    m.fut((0,0,0),(0,.16,0),.91,.91,NOIX,BOIS,16)
    m.fut((0,.16,0),(0,.23,0),.86,.86,CUIVRE,BOIS,16)
    m.fut((0,.23,0),(0,.29,0),.81,.81,LAQUE,BOIS,16)
    m.fut((0,.29,0),(0,1.557,0),.105,.105,CUIVRE,LAITON,12) # cap engage la sous-face sans dépasser
    for i in range(4):
        a=tau*i/4+.2*mode;x=.58*cos(a);z=.58*sin(a)
        m.fut((x,.29,z),(x,1.370 if mode==0 else 1.365,z),.023,.023,CUIVRE,LAITON,6)
        with m.repere(x,.17,z,a+pi/2):cheval(m,i+mode)
    for i in range(16):
        a=tau*i/16;b=tau*(i+1)/16
        pts=[(0,1.62,0),(.91*cos(a),1.25,.91*sin(a)),(.91*cos(b),1.25,.91*sin(b))]
        m.face(pts,BLEU if i%2 else IVOIRE,ÉTOFFE)
        m.face(list(reversed([(x,y-.025,z) for x,y,z in pts])),NOIX,BOIS)
    m.couronne(0,1.25,0,.91,.036,CUIVRE,LAITON,24)
    m.boule((0,1.64,0),(.08,.09,.08),CUIVRE,LAITON,10,5)

def engrenage(m,r,mode,ton):
    # Denture décorative à faible détail, pas de calcul de transmission.
    n=10+2*(mode%3)
    m.couronne(0,0,0,r*.76,r*.13,ton,LAITON,n*2)
    for i in range(n):
        a=tau*i/n
        with m.repere(r*.87*cos(a),0,r*.87*sin(a),-a):
            m.taille_douce((0,0,0),(.20*r,.09,.23*r),ton,LAITON,coupe=.01)
    m.fut((0,-.045,0),(0,.045,0),r*.18,r*.18,ton,LAITON,10)
    for i in range(4):
        a=tau*i/4
        m.poutre((0,0,0),(r*.72*cos(a),0,r*.72*sin(a)),r*.10,ton,LAITON)

def panneau_bas(m,mode):
    # Plaque légère au format horizontal, distincte du grand panneau.
    m.taille_douce((0,0,-.045),(1.72,.72,.11),NOIX,BOIS,coupe=.035)
    cadre(m,0,0,.03,1.64,.64,.06,CUIVRE,profondeur=.035)
    for k,x in enumerate((-.52,0,.52)):
        rr=.21+.028*((k+mode)%2)
        cercle(m,(x,0,.10),(1,0,0),(0,1,0),rr,.024,CUIVRE,LAITON,18)
        for i in range(10):
            a=tau*i/10
            m.bloc((x+rr*cos(a),rr*sin(a),.12),(.042,.042,.053),IVOIRE,BOIS)
        for i in range(3):
            a=tau*i/3+.2*mode
            m.poutre((x,0,.11),(x+rr*.76*cos(a),rr*.76*sin(a),.11),.030,CUIVRE,LAITON)
        m.boule((x,0,.145),(.049,.049,.021),BLEU,BOIS,8,4)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.82,1.16,.13),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.035,1.72,1.06,.07,CUIVRE,profondeur=.04)
    for x,y,r,k in [(-.47,.08,.28,0),(.03,-.21,.22,1),(.48,.16,.29,2)]:
        # roue dans le plan vertical : transformer les simples brins visibles.
        n=12+2*((mode+k)%3)
        cercle(m,(x,y,.11),(1,0,0),(0,1,0),r*.75,.033,CUIVRE,LAITON,n*2)
        for i in range(n):
            a=tau*i/n;xx=x+r*.83*cos(a);yy=y+r*.83*sin(a)
            m.bloc((xx,yy,.12),(.053,.053,.065),CUIVRE,LAITON)
        for i in range(4):
            a=tau*i/4
            m.poutre((x,y,.11),(x+r*.69*cos(a),y+r*.69*sin(a),.11),.038,IVOIRE,BOIS)
        m.boule((x,y,.15),(.05,.05,.024),LAQUE,BOIS,8,4)

def etal(m,mode):
    # Vitrine en étagères ouvertes, pas de verre gênant la vue.
    m.taille_douce((0,1.08,-.32),(2.73,2.16,.11),NOIX,BOIS,coupe=.042)
    for x in (-1.30,1.30):m.taille_douce((x,1.08,0),(.14,2.16,.69),BLEU,BOIS,coupe=.028)
    for y in (.12,.90,1.67,2.14):
        m.taille_douce((0,y,0),(2.72,.085,.73),BOIS_D,BOIS,coupe=.028)
        if y>=1.6:
            for x in (-.85,0,.85):
                m.taille_douce((x,y+.12,.02),(.48,.155,.48),CUIVRE,BOIS,coupe=.035)
            continue
    m.taille_douce((0,2.17,0),(2.80,.11,.80),LAQUE,BOIS,coupe=.036)
    for x in (-1.25,1.25):m.boule((x,2.22,.39),(.05,.035,.036),CUIVRE,LAITON,8,4)

def établi(m,mode):
    for x in (-1.0,1.0):
        for z in (-.45,.45):m.poutre((x,0,z),(x,.89,z),.145,BOIS_D,BOIS)
    m.taille_douce((0,.93,0),(2.50,.14,1.24),NOIX,BOIS,coupe=.06)
    m.taille_douce((-.72,1.035,-.15),(.80,.07,.63),LAQUE,BOIS,coupe=.045)
    for x,z,r in [(-.91,-.17,.16),(-.60,-.16,.12),(-.77,.06,.085)]:
        with m.repere(x,1.10,z):engrenage(m,r,mode,CUIVRE)
    with m.repere(.58,1.0,.06):oiseau(m,mode)
    for x in (-.78,.78):
        m.taille_douce((x,.41,0),(.77,.12,.87),BOIS_D,BOIS,coupe=.032)
        m.taille_douce((x,.59,0),(.60,.24,.55),LAQUE,BOIS,coupe=.035)
        m.taille_douce((x,.59,.30),(.20,.04,.045),CUIVRE,LAITON,coupe=.012)

def construit():
    d=Interieur(100044,"Atelier des oiseaux de cuivre","Porte des automates",SEUIL,DEHORS,ambiance="boutique",recul=2.65)
    d.plan.update(court="Automates",superpose=True,largeur_entree=1.12,largeur_sortie=1.12,portee=3.5,accueil=1.71,regard=-.02,
        eclairage={"fond":"a4b8be","ambiant":"e1d9c6","energie":.33,"brume":"a6b0af","densite":.0024,"lueur":.35},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-7.72,-3.15],[-7.72,-8.2]],
        parcours=[[0,-3.15,0],[-7.72,-3.15,0],[-7.72,-8.2,0],[-6.1,-8.2,0],[2.5,-8.2,H0],[3.5,-8.2,H0],
          [3.5,-5.75,H0],[0,-5.75,H0],[-6.1,-5.75,H0],[0,-5.75,H0],[3.5,-5.75,H0],[6.4,-5.75,H0],[3.5,-5.75,H0],
          [3.5,-8.2,H0],[3.5,-10.65,H0],[3.5,-8.2,H0],[2.5,-8.2,H0],[-6.1,-8.2,0],[-7.72,-8.2,0],[-7.72,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(1.15,.98),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-5.65,1.78,1.72,1.58,"jour","HorF"+str(niveau)+"A",BLEU),Baie(5.65,1.78,1.72,1.58,"jour","HorF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","HorF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("dcd9ce","ded3c6")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c6cbc8","d8d1c5")[niveau],bois=NOIX,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("ccd2cd","d2d7d0")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-6.75,2.5,-9.45,-6.95
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=NOIX,portee=2.2,aisseliers=False)
    escalier(d,-6.1,hx1,-8.2,1.66,H0,n=24,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeAutomates","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=NOIX,portee=1.8,aisseliers=True)


    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):
        nom,emprise=placer(d,s,x,z,y,a)
        if s.famille=="lit":
            # Appuis du matelas générique historique : huit lattes joignent
            # les deux rails sans changer ni matelas ni couverture.
            lot=d.lots[nom[:-2]];w,p,h=s.largeur,s.profondeur,s.hauteur
            t=max(.026,min(.105,min(w,p)*structure(s)["section"]))
            haut=min(.51,h*.39);ep=min(.12,haut*.23)
            for i in range(8):
                z0=(i-3.5)*(p-4*t)/8
                lot.taille_douce((0,haut-.021,z0),(w-.8*t,.046,.12),s.palette.ossature,BOIS,coupe=.008)
        return nom,emprise
    def etal_pose(x,z,y,a,mode):
        # Carcasse commune et trois prototypes d'oiseau, transformation native.
        serie("EtalAutomates",etal,0,x,z,y,2.84,.85,2.25,a)
        c,s=cos(a),sin(a)
        for hy in (.12,.90):
            for i in range(3):
                u=(i-1)*.84;v=.02;k=(i+mode)%3
                d.serie("OiseauEtalCuivre"+str(k),(x+c*u-s*v,y+hy+.0425,z+s*u+c*v),a,oiseau_etal,k)
    # Au seuil, socles de démonstration et jouets miniatures immobiles.
    for x,z,a,k in [(-5.65,-1.30,pi,0),(5.65,-1.30,pi,1),(-7.05,-11.15,0,2),(6.9,-11.12,0,1)]:
        etal_pose(x,z,0,a,k)
    for x,z,k,seed in [(-4.3,-4.95,0,44001),(4.5,-4.8,1,44002)]:
        serie("SocleCuivre"+str(k),socle,k,x,z,0,2.10,2.10,.80)
        d.serie("CarrouselCuivre"+str(k),(x,.80,z),.4*k,carrousel,k)
    meuble(Meuble("table","treteaux",2.40,1.20,.94,44003,PALETTE),2.2,-1.15,0)
    d.serie("BateauVagues0",(2.2,.94,-1.15),.2,bateau,0)
    meuble(Meuble("rangement","commode",2.20,.72,1.05,44004,PALETTE),8.43,-3.5,0,pi/2)
    serie("EtabliCuivre0",établi,0,6.45,-8.0,0,2.58,1.29,1.72)
    serie("EtabliCuivre1",établi,1,-1.08,-10.77,0,2.58,1.29,1.72)
    meuble(Meuble("banc","coffre_siege",2.0,.61,.56,44005,PALETTE),-8.65,-5.8,0,-pi/2)
    # L'atelier de finition et le logis partagent l'étage sans cloison fictive.
    serie("EtabliCuivre2",établi,2,4.7,-1.48,H0,2.58,1.29,1.72)
    meuble(Meuble("table","etabli",2.35,.95,.94,44006,PALETTE),7.4,-3.30,H0,pi/2)
    d.serie("BateauVagues1",(7.4,H0+.94,-3.30),pi/2,bateau,1)
    meuble(Meuble("banc","dossier",1.82,.57,1.10,44007,LOGIS),4.7,-2.81,H0)
    etal_pose(6.93,-10.94,H0,0,0)
    meuble(Meuble("rangement","coffre",1.64,.75,.70,44008,LOGIS),-7.57,-10.97,H0)
    meuble(Meuble("lit","alcove",1.62,2.16,1.50,44009,LOGIS),-6.75,-1.62,H0,pi/2)
    meuble(Meuble("lit","montants",1.48,2.06,1.35,44010,LOGIS),-2.85,-1.51,H0)
    meuble(Meuble("rangement","commode",2.0,.70,1.12,44011,LOGIS),-8.5,-3.75,H0,-pi/2)
    meuble(Meuble("table","treteaux",1.8,.93,.91,44012,LOGIS),.85,-3.30,H0)
    d.serie("OiseauCuivre0",(.85,H0+.91,-3.30),.1,oiseau,0)
    meuble(Meuble("banc","treteaux_banc",1.5,.57,.53,44013,LOGIS),.85,-4.31,H0)
    # Consoles et stockage bas : densité du fond, sous la charpente basse.
    meuble(Meuble("rangement","commode",1.77,.67,1.02,44014,PALETTE),-4.1,-11.2,0)
    d.serie("BateauVagues0",(-4.1,1.02,-11.2),.2,bateau,0)
    meuble(Meuble("rangement","commode",1.97,.70,1.07,44015,LOGIS),-4.31,-11.0,H0)
    meuble(Meuble("rangement","coffre",1.70,.69,.74,44016,LOGIS),-.80,-11.0,H0)
    meuble(Meuble("banc","coffre_siege",1.89,.63,.57,44017,LOGIS),-8.5,-6.35,H0,-pi/2)
    meuble(Meuble("table","treteaux",2.0,1.0,.90,44018,PALETTE),7.0,-7.72,H0,pi/2)
    d.serie("OiseauCuivre0",(7.0,H0+.90,-7.72),.1,oiseau,0)
    meuble(Meuble("rangement","coffre",1.84,.68,.77,44019,LOGIS),8.48,-9.6,H0,pi/2)
    # Panneaux de mécanismes : de vraies silhouettes, pas de texture répétée.
    for y,x,z,a,k in [(0,0,-11.75,0,0),(0,-9.20,-2.6,-pi/2,1),(0,9.20,-6.0,pi/2,2),(0,-9.20,-9.75,-pi/2,2),(0,9.20,-10.3,pi/2,1),(0,-3.3,-11.75,0,1),(0,3.8,-11.75,0,2),
        (H0,-9.20,-5.9,-pi/2,0),(H0,2.55,-.37,pi,1),(H0,9.20,-5.65,pi/2,2),(H0,-3.8,-11.75,0,2),(H0,1.3,-11.75,0,0)]:
        # Mesures locales des plaques : dos sur pan réel, ancrage 2 mm.
        appui=(.043 if y else .033) if a==0 else (.027 if a==pi else (.021 if y else .011))
        d.serie(("TableauBasCuivre" if y else "TableauCuivre")+str(k),(x+sin(a)*appui,y+(1.40 if y else 1.65),z-cos(a)*appui),a,panneau_bas if y else panneau,k)
    t=d.lot("CheminAtelierCuivre","Ornements")
    for j in range(12):
        for side in (-1,1):
            with t.repere(side*.95,.018,-1.25-j*.15,side*pi/4):
                t.bloc((0,0,0),(.10,.017,.24),BLEU if j%3 else CUIVRE,GRÈS)
    for y,h,locs in [(0,H0,[(-5.65,-1.5),(5.65,-1.5),(-4.3,-4.95),(4.5,-4.8),(6.45,-8),(-1.08,-10.77),(-6.9,-11),(6.9,-11.1)]),
          (H0,H,[(-6.6,-1.6),(-2.85,-1.6),(4.7,-1.5),(7.4,-3.3),(.85,-3.3),(-7.5,-10.9),(6.9,-10.35),(0,-6.0)])]:
        for x,z in locs:
            haut=y+h-.66+(.011 if y and (x,z)!=(.85,-3.3) else 0) # 7 caps hautes +9mm de jeu; la solive témoin reste intacte
            d.serie("LanterneCuivreH" if y else "LanterneCuivreB",(x,haut,z),0,lanterne,.38,.46,teinte="f3dfb9")
            d.lumiere((x,haut-.239,z),"f3dfb9",5.2,2.45,.16)
    for y in (0,H0):
        for x in (-5.7,5.7):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.83)
    stations=[("Seuil",0,-1.71,0),("Etal",-5.65,-2.15,0),("Manège bleu",-4.3,-3.42,0),("Manège crème",4.5,-3.3,0),("Vagues",2.2,-2.09,0),("Etabli",4.75,-8.0,0),("Mécanisme",-1.08,-9.78,0),("Volée",-7.72,-8.2,0),("Palier",3.5,-8.2,H0),("Finition",4.7,-3.8,H0),("Bateau",6.4,-3.30,H0),("Logis",-6.75,-3.05,H0),("Repos",-2.85,-3.0,H0),("Table",.85,-2.3,H0),("Réserve",6.9,-9.92,H0)]
    targets=[(0,1.4,-4.0),(-5.65,1.5,-1.30),(-4.3,1.50,-4.95),(4.5,1.50,-4.8),(2.2,1.5,-1.15),(6.45,1.2,-8),(-1.08,1.2,-10.77),(-1.0,2.2,-8.2),(4.7,H0+1.35,-1.48),(4.7,H0+1.2,-1.48),(7.4,H0+1.4,-3.3),(-6.75,H0+1.2,-1.62),(-2.85,H0+.85,-1.51),(.85,H0+1.2,-3.3),(6.93,H0+1.4,-10.94)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y)
        d.vue(("arrivee","etal","manege1","manege2","vagues","etabli","mecanisme","escalier","palier","finition","bateau","logis","repos","table","reserve")[k],(x,y+1.67,z),targets[k],64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100044 and len(p["volees"])==1 and len(p["vues"])==15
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
