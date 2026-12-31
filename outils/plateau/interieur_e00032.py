"""E00032 — Mosaïsterie des ondes. Invention graphique non canonique.
Tesselles individuelles, motifs géométriques propres et mobilier de préparation.
Rejouer Blender -- <racine sortie>. Aucun actif importé.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,sqrt,atan2
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):
    sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
from profils import tour
CLE="e00032";SCENE="E00032";ID=100032
H=3.749982846;U=3.045820488;B=7.15;F=-11.80;R=-.19
SEUIL=(3046.603776703,1202.386791992);DEHORS=(.268079203,-.963396876)
NOIX="715b42";CHENE="ac8960";IVOIRE="e3d6b7";ARDOISE="5e7779";FERNOIR="444e4b"
BLEU="466b87";TURQ="659e9b";VERT="547d73";OCRE="c69f58";TERRACOTTA="ac7260";OR="bd965d";PRUNE="806775"
TEINTES=(BLEU,TURQ,VERT,OCRE,TERRACOTTA,IVOIRE)
PALETTES=(("e0d3b5","d9c9ad","d5c9b0"),("5f8c8a","70a19d","6b9998"),("496e83","567c90","456c80"),("bf985b","cea768","c29b5d"),("9c6654","aa7360","b48166"),("637d71","759184","69887c"))
def couleur_motif(u,v,i,j,nx,ny,style):
    # Motifs calculés uniquement sur coordonnées normalisées, pas de copie d'une image.
    border=min(i,j,nx-1-i,ny-1-j)
    if border==0:idx=2
    elif border==1:idx=3
    elif style%3==0:
        # Deux ondes concentriques légèrement dissymétriques et bande à vagues.
        f=sqrt((u*.87)**2+(v*1.08)**2)
        band=int((f+.085*sin(9*atan2(v,u)))*7)
        idx=(0,1,2,1,3,0,5)[band%7]
        if abs(v-.22*sin(u*pi*2.7))<.055:idx=3
    elif style%3==1:
        # Étoile radiale à huit branches et liserés.
        r=sqrt(u*u+v*v);a=atan2(v,u)
        lim=.48+.22*cos(a*8)
        if r<.19:idx=3
        elif r<lim:idx=2 if cos(a*8)>0 else 1
        elif r<lim+.09:idx=3
        elif .77<r<.88:idx=4
        else:idx=0
    else:
        # Arabesques de losanges et petits arcs, palette terre.
        q=abs((u*2.1)%1-.5)+abs((v*2.1)%1-.5)
        idx=3 if q<.24 else (4 if q<.40 else (5 if q<.48 else 0))
    return PALETTES[idx][(i*7+j*11+(i*j)%3)%3]
def mosa_xy(m,w,h,style=0,cell=.094,z=.068):
    """Tesselles à joints réels sur panneau XY, face +Z."""
    nx=max(5,round(w/cell));ny=max(5,round(h/cell));dx=w/nx;dy=h/ny
    for i in range(nx):
        u=(i+.5)/nx*2-1
        for j in range(ny):
            v=(j+.5)/ny*2-1
            color=couleur_motif(u,v,i,j,nx,ny,style)
            m.bloc((u*w*.5,v*h*.5,z),(dx-.008,dy-.008,.020),color,GRÈS)
def mosa_xz(m,x,y,z,w,l,style=0,cell=.135):
    nx=max(5,round(w/cell));nz=max(5,round(l/cell));dx=w/nx;dz=l/nz
    for i in range(nx):
        u=(i+.5)/nx*2-1
        for j in range(nz):
            v=(j+.5)/nz*2-1
            col=couleur_motif(u,v,i,j,nx,nz,style)
            m.bloc((x+u*w*.5,y+.012,z+v*l*.5),(dx-.008,.020,dz-.008),col,GRÈS)
def panneau_mosaique(m,w,h,style=0):
    m.taille_douce((0,0,0),(w+.20,h+.20,.095),NOIX,BOIS,coupe=.035)
    m.taille_douce((0,0,.053),(w+.08,h+.08,.025),CHENE,BOIS,coupe=.019)
    mosa_xy(m,w,h,style,.089,.073)
    for x in (-w*.5-.065,w*.5+.065):
        for y in (-h*.5-.064,h*.5+.064):m.disque(x,y,.080,.027,OR,LAITON,10,.014)
def chevalet(m,style=0):
    """Chevalet de panneau, base et traverse réglée au gabarit visuel."""
    for x in (-.81,.81):
        m.poutre((x,.035,.43),(x*.84,2.38,-.20),.105,NOIX,BOIS)
        m.poutre((x,.035,-.46),(x*.84,2.38,-.20),.085,CHENE,BOIS)
        m.poutre((x,.19,.40),(x,.19,-.45),.073,NOIX,BOIS)
    m.taille_douce((0,.63,.17),(2.03,.15,.65),NOIX,BOIS,coupe=.026)
    m.poutre((-.81,2.20,-.13),(.81,2.20,-.13),.085,CHENE,BOIS)
    with m.repere(0,1.51,.19):panneau_mosaique(m,1.80,1.56,style)
    m.poutre((-.85,.66,.46),(.85,.66,.46),.055,CHENE,BOIS)
def caissette(m,style=0,w=.55,d=.46):
    m.taille_douce((0,.07,0),(w,.14,d),NOIX,BOIS,coupe=.017)
    for x in (-w*.5,w*.5):
        m.bloc((x,.16,0),(.045,.17,d),CHENE,BOIS)
    for z in (-d*.5,d*.5):
        m.bloc((0,.16,z),(w,.17,.045),CHENE,BOIS)
    for i in range(5):
        for j in range(4):
            x=(i-2)*w*.15;z=(j-1.5)*d*.19
            with m.repere(x,.19+.011*((i+j)%3),z,.09*((i+2*j)%5-2)):
                m.taille_douce((0,0,0),(w*.13,.066,d*.158),PALETTES[(style+i//4)%6][(i+j)%3],GRÈS,coupe=.006)
    m.disque(0,.15,d*.5+.028,.025,OR,LAITON,10,.013)
def rayon_tesselles(m):
    # Bacs à tesselles par nuance ; petits panneaux à accrocher et boîtes d'échantillons.
    for x in (-1.43,1.43):
        m.taille_douce((x,1.19,0),(.16,2.38,.67),NOIX,BOIS,coupe=.029)
    m.bloc((0,1.32,-.33),(2.91,2.12,.05),ARDOISE,BOIS)
    for y in (.22,.84,1.48,2.37):m.taille_douce((0,y,0),(3.04,.10,.74),CHENE,BOIS,coupe=.025)
    for row,y in enumerate((.29,.91)):
        for j in range(5):
            with m.repere(-1.16+j*.58,y,.04):caissette(m,(row*3+j)%6,.46,.54)
    for j in range(4):
        x=-1.05+j*.70
        with m.repere(x,1.94,.04,.05*(j-1)):panneau_mosaique(m,.50,.65,j%3)
    m.taille_douce((0,2.46,.0),(3.11,.12,.79),NOIX,BOIS,coupe=.031)
def table_temoins(m):
    # Étal bas avec trois compositions séparées, sur supports inclinés feints par épaisseur.
    for x in (-.98,.98):
        for z in (-.40,.40):
            m.taille_douce((x,.40,z),(.15,.80,.15),CHENE,BOIS,coupe=.028)
        m.poutre((x,.27,-.45),(x,.27,.45),.09,NOIX)
    m.taille_douce((0,.82,0),(2.48,.15,1.07),NOIX,BOIS,coupe=.045)
    for j in range(3):
        x=(j-1)*.81
        m.taille_douce((x,.92,.05),(.73,.064,.83),CHENE,BOIS,coupe=.022)
        mosa_xz(m,x,.938,.05,.64,.74,j,.079)
    m.poutre((-.96,.94,-.44),(.96,.94,-.44),.030,OR,LAITON)
def table_assemblage(m):
    # Table monobloc : plateau, panneau inachevé, outils d'atelier, bacs distincts.
    for x in (-1.35,1.35):
        for z in (-.46,.46):
            m.poutre((x*1.04,.025,z*1.03),(x,.89,z*.88),.119,CHENE,BOIS)
        m.poutre((x,.30,-.47),(x,.30,.47),.10,NOIX)
    m.taille_douce((0,.89,0),(3.35,.17,1.27),CHENE,BOIS,coupe=.041)
    m.bloc((0,.34,0),(2.92,.12,.87),NOIX,BOIS)
    m.taille_douce((-.72,1.003,0),(1.54,.065,.98),NOIX,BOIS,coupe=.022)
    # Panneau à mi-parcours : le support reste apparent sur la moitié gauche.
    for i in range(15):
        for j in range(10):
            if i<5 and j>4:continue
            u=(i+.5)/15*2-1;v=(j+.5)/10*2-1
            color=couleur_motif(u,v,i,j,15,10,1)
            m.bloc((-.72+u*.73,1.046,v*.44),(.089,.019,.079),color,GRÈS)
    for j in range(3):
        with m.repere(.38+j*.41,1.0,-.32,.08*j):caissette(m,j+1,.32,.38)
    for i,(x,z,a) in enumerate(((.30,.40,.45),(.67,.27,-.37),(1.11,.36,.78))):
        with m.repere(x,1.016,z,a):
            m.fut((0,0,-.13),(0,0,.01),.026,.018,NOIX,BOIS,10)
            m.fut((0,0,.01),(0,0,.18),.010,.004,FERNOIR,FER,8)
    with m.repere(1.33,1.01,-.02,.16):
        m.taille_douce((0,.022,0),(.31,.07,.17),ARDOISE,GRÈS,coupe=.018)
        m.fut((0,.06,0),(0,.17,0),.026,.020,NOIX,BOIS,12)
    for j in range(4):
        m.taille_douce((-1.02+j*.68,.48,0),(.50,.20,.63),CHENE,BOIS,coupe=.027)
        m.disque(-1.02+j*.68,.48,.325,.035,OR,LAITON,12,.019)
def panneau_ondes(m):
    panneau_mosaique(m,2.04,.91,0)
def commode_plans(m):
    # Petit meuble de plans à tiroirs, rouleaux et règles.
    for x in (-1.04,1.04):
        for z in (-.30,.30):
            m.taille_douce((x,.22,z),(.15,.44,.15),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.81,0),(2.27,.99,.73),CHENE,BOIS,coupe=.039)
    for j in range(4):
        y=.46+j*.24
        m.taille_douce((0,y,.38),(2.07,.19,.052),NOIX if j%2 else CHENE,BOIS,coupe=.018)
        for x in (-.68,.68):m.disque(x,y,.417,.027,OR,LAITON,10,.018)
    m.taille_douce((0,1.34,0),(2.39,.10,.82),NOIX,BOIS,coupe=.035)
    for j in range(3):
        with m.repere(-.63+j*.49,1.40,.04,.37*(j-1)):
            m.fut((0,0,-.21),(0,0,.21),.075,.074,IVOIRE,ÉTOFFE,20)
            cercle(m,(0,0,.211),(1,0,0),(0,1,0),.053,.010,OCRE,ÉTOFFE,16)
    m.taille_douce((.73,1.42,.25),(.52,.044,.27),IVOIRE,ÉTOFFE,coupe=.014)
    for j in range(6):m.poutre((.52+j*.071,1.447,.20),(.52+j*.071,1.447,.29),.005,NOIX,BOIS)
def table_dessin(m):
    # Table de dessin plus fine que l'établi: patrons composés de lignes, pas d'écriture.
    for x in (-.97,.97):
        for z in (-.40,.40):m.taille_douce((x,.43,z),(.15,.86,.15),NOIX,BOIS,coupe=.027)
    m.taille_douce((0,.87,0),(2.45,.14,1.18),CHENE,BOIS,coupe=.034)
    m.taille_douce((-.30,.954,.05),(1.38,.021,.88),IVOIRE,ÉTOFFE,coupe=.012)
    for j in range(15):
        x=-.94+j*.092
        m.poutre((x,.969,-.34),(x,.969,.44),.004,ARDOISE,ÉTOFFE)
    for j in range(9):m.poutre((-.94,.969,-.34+j*.098),(.35,.969,-.34+j*.098),.004,ARDOISE,ÉTOFFE)
    for k in range(3):
        r=.16+.093*k
        pts=[(-.30+r*cos(j*tau/32),.974,.045+r*sin(j*tau/32)) for j in range(32)]
        m.courbe(pts+[pts[0]],.006,OCRE,ÉTOFFE,5,cap=False)
    m.poutre((.64,.971,-.30),(1.04,.971,.26),.018,NOIX,BOIS)
    for j in range(6):m.bloc((.63+j*.06,.974,-.24+j*.075),(.020,.007,.013),IVOIRE,ÉTOFFE)
    with m.repere(.75,.955,.30,.22):caissette(m,1,.36,.40)
def lit_mosaique(m):
    for x in (-.66,.66):
        for z in (-1.01,1.01):
            m.taille_douce((x,.42,z),(.15,.84,.15),NOIX,BOIS,coupe=.030)
            m.boule((x,.88,z),(.075,.067,.075),OR,BOIS,12,6)
    m.taille_douce((0,.37,0),(1.53,.17,2.18),NOIX,BOIS,coupe=.035)
    m.taille_douce((0,.51,0),(1.48,.20,2.12),IVOIRE,ÉTOFFE,coupe=.074)
    m.taille_douce((0,.66,.23),(1.52,.14,1.54),TURQ,ÉTOFFE,coupe=.055)
    for i in range(8):
        for j in range(5):
            x=(j-2)*.28;z=-.38+i*.177
            m.face([(x-.12,.737,z-.067),(x+.12,.737,z-.067),(x+.12,.737,z+.067),(x-.12,.737,z+.067)],(IVOIRE,VERT,OCRE)[(i+j)%3],ÉTOFFE)
    for x in (-.31,.31):
        m.taille_douce((x,.66,-.59),(.56,.18,.40),IVOIRE,ÉTOFFE,coupe=.073)
        m.poutre((x-.20,.754,-.58),(x+.20,.754,-.58),.009,TURQ,ÉTOFFE)
    m.taille_douce((0,.94,-1.035),(1.43,.68,.11),NOIX,BOIS,coupe=.037)
    # Headboard inset inlaid stone; not a copied furniture design.
    with m.repere(0,.95,-.967):mosa_xy(m,1.23,.48,2,.083,.000)
def tapis_losanges(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),OCRE,ÉTOFFE,coupe=.012)
    for sign in (-1,1):
        m.bloc((x+sign*(w*.5-.067),y+.036,z),(.039,.007,l-.08),IVOIRE,ÉTOFFE)
        for j in range(16):
            u=x+(j-7.5)*w/17;m.poutre((u,y+.021,z+sign*l*.5),(u+.018,y+.021,z+sign*(l*.5+.083)),.007,IVOIRE,ÉTOFFE)
    for i in range(6):
        for k in range(3):
            xx=x+(k-1)*w*.27;zz=z+(i-2.5)*l*.145
            m.face([(xx-.12,y+.039,zz),(xx,y+.039,zz-.095),(xx+.12,y+.039,zz),(xx,y+.039,zz+.095)],(BLEU,IVOIRE,TURQ)[(i+k)%3],ÉTOFFE)
def vitrage_ondes(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("b7cfd0","aabebd") if typ=="depoli_mer" else ("dbd5c1","d1c5b0")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaieOndes(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage_ondes,self.w,self.h,self.type,self.couleur,ep)
def casier_tesselles_reserve(m):
    # Essences/minéraux à classer, six grands tiroirs et bacs distincts du rayon de vente.
    for x in (-1.43,1.43):m.taille_douce((x,1.19,0),(.16,2.38,.67),NOIX,BOIS,coupe=.029)
    m.bloc((0,1.32,-.33),(2.91,2.12,.05),ARDOISE,BOIS)
    m.taille_douce((0,.20,0),(3.04,.18,.79),NOIX,BOIS,coupe=.028)
    for row in range(2):
        for i in range(3):
            x=(i-1)*.92;y=.42+row*.36
            m.taille_douce((x,y,.35),(.86,.31,.06),CHENE if row else ARDOISE,BOIS,coupe=.021)
            m.taille_douce((x,y,.388),(.23,.08,.019),TEINTES[(i+row*3)%6],GRÈS,coupe=.008)
            m.disque(x,y-.07,.402,.036,OR,LAITON,10,.017)
    for y in (1.13,1.77,2.42):m.taille_douce((0,y,0),(3.04,.10,.74),CHENE,BOIS,coupe=.025)
    for i in range(5):
        with m.repere((i-2)*.55,1.20,.04):caissette(m,(i+2)%6,.46,.54)
    for j in range(3):
        x=(j-1)*.91
        m.taille_douce((x,1.86,.02),(.80,.12,.58),NOIX,BOIS,coupe=.019)
        for i in range(7):
            m.taille_douce((x-.30+i*.10,1.95,.01),(.075,.075,.46),TEINTES[(i+j)%6],GRÈS,coupe=.012)
def plateau_archive(m):
    # Porteplans haut : casiers horizontaux et rouleaux, pas clone de commode basse.
    for x in (-1.04,1.04):
        for z in (-.30,.30):m.taille_douce((x,.22,z),(.15,.44,.15),NOIX,BOIS,coupe=.025)
    m.bloc((0,.82,-.34),(2.24,.98,.08),ARDOISE,BOIS)
    for y in (.40,.70,1.0,1.33):m.taille_douce((0,y,0),(2.39,.10,.82),CHENE,BOIS,coupe=.035)
    for j in range(3):
        for i,x in enumerate((-.71,0,.71)):
            m.taille_douce((x,.48+j*.3,0),(.59,.05,.60),NOIX if i%2 else CHENE,BOIS,coupe=.012)
            m.taille_douce((x,.52+j*.3,.03),(.53,.027,.51),IVOIRE,ÉTOFFE,coupe=.011)
            m.bloc((x,.54+j*.30,.23),(.40,.007,.012),TEINTES[(i+j)%6],GRÈS)
    for i in range(5):
        x=(i-2)*.41
        m.fut((x,1.39,-.07),(x,1.39,.25),.074,.074,IVOIRE,ÉTOFFE,16)
        cercle(m,(x,1.39,.251),(1,0,0),(0,1,0),.052,.010,OCRE,ÉTOFFE,14)
def chevalet_fini(m):
    # Un support large et plus bas à traverses horizontales, motif original ondulé.
    for x in (-.88,.88):
        m.poutre((x,.02,.43),(x,1.88,-.15),.13,CHENE,BOIS)
        m.poutre((x,.02,-.40),(x,1.88,-.15),.09,NOIX,BOIS)
    m.taille_douce((0,.46,.13),(2.11,.14,.67),NOIX,BOIS,coupe=.033)
    m.poutre((-.88,1.85,-.13),(.88,1.85,-.13),.10,NOIX,BOIS)
    with m.repere(0,1.23,.18):panneau_mosaique(m,1.94,1.36,0)
    m.poutre((-.96,.49,.42),(.96,.49,.42),.07,CHENE,BOIS)
def chevet_ondes(m):
    for x in (-.33,.33):
        for z in (-.25,.25):m.taille_douce((x,.28,z),(.13,.56,.13),NOIX,BOIS,coupe=.028)
    m.taille_douce((0,.47,0),(.87,.26,.68),CHENE,BOIS,coupe=.036)
    m.taille_douce((0,.65,0),(.93,.12,.74),NOIX,BOIS,coupe=.041)
    for i in range(5):m.bloc(((i-2)*.14,.47,.353),(.11,.12,.027),TEINTES[i],GRÈS)
    m.disque(0,.47,.373,.03,OR,LAITON,10,.018)
    m.fut((-.18,.715,0),(-.18,.78,0),.13,.13,ARDOISE,ÉMAIL,16)
    m.poutre((-.18,.78,0),(-.18,1.04,0),.038,OR,LAITON)
    m.fut((-.18,1.04,0),(-.18,1.30,0),.16,.11,IVOIRE,ÉTOFFE,18)
    cercle(m,(-.18,1.04,0),(1,0,0),(0,0,1),.16,.014,OCRE,ÉTOFFE,18)
    m.taille_douce((.19,.74,.08),(.30,.055,.22),TURQ,BOIS,coupe=.015)
def coffre_linge_ondes(m):
    m.taille_douce((0,.3475,0),(1.35,.695,.76),CHENE,BOIS,coupe=.04)
    m.taille_douce((0,.73,0),(1.39,.10,.80),NOIX,BOIS,coupe=.03)
    for i in range(7):m.bloc(((i-3)*.17,.35,.393),(.14,.20,.030),TEINTES[i%6],GRÈS)
    for j in range(4):m.taille_douce((-.06,.808+j*.057,.03),(.72,.058,.47),IVOIRE if j%2 else TURQ,ÉTOFFE,coupe=.025)
def table_tasse(m):
    for x in (-.46,.46):
        for z in (-.30,.30):m.poutre((x,.0015,z),(x*.95,.69,z),.088,NOIX,BOIS)
    m.taille_douce((0,.75,0),(1.17,.16,.85),CHENE,BOIS,coupe=.040)
    for i in range(6):
        for j in range(4):m.bloc(((i-2.5)*.11,.836,(j-1.5)*.12),(.101,.016,.111),TEINTES[(i+j)%6],GRÈS)
    m.fut((-.28,.843,.05),(-.28,.877,.05),.14,.16,IVOIRE,ÉMAIL,16)
    tour(m,(.20,.843,-.16),[(0,.054),(.014,.057),(.146,.078),(.16,.078),(.16,.066),(.144,.066),(.022,.043)],TURQ,ÉMAIL,32,boucher=True)
    m.courbe([(.255,.869,-.16),(.32,.893,-.16),(.31,.963,-.16),(.275,.973,-.16)],.012,IVOIRE,ÉMAIL,6)
def tabouret_tesselles(m):
    for x in (-.27,.27):
        for z in (-.26,.26):m.poutre((x,.025 if z<0 else 0,z),(x,.45,z),.072,NOIX,BOIS)
    m.taille_douce((0,.49,0),(.75,.14,.72),TURQ,ÉTOFFE,coupe=.054)
    for j in range(5):m.bloc(((j-2)*.13,.563,0),(.08,.013,.50),IVOIRE,ÉTOFFE)
def construire():
    d=Interieur(ID,"Mosaïsterie des ondes","Porte de la mosaïsterie",SEUIL,DEHORS,ambiance="boutique",recul=1.56)
    d.plan.update(superpose=True,court="Mosaïsterie",largeur_entree=1.15,largeur_sortie=1.15,portee=2.88,accueil=1.27,
                  eclairage={"fond":"bfcecc","ambiant":"e1ded1","energie":.275,"brume":"b2bfc0","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"d2dad6",.80),(1,H,U-.147,"e3d8c3",.66)):
        sx=2.119377722/2.26;sz=12.711724310/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.119377722,2.685414720,ferme=True,couleur=VERT,modele="PorteOndes"));continue
                ferme=(i+8*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else ("jour" if niveau and j in (0,2) else ("depoli_mer" if j%2 else "depoli_miel"))
                res.append(BaieOndes(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Ondes{niveau}{int(j%2)}"+typ.title().replace("_",""),TURQ))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,15.604621813,sx),ton=col,lambris=lambris,bois=CHENE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,15.604621813,sx),ton=col,lambris=lambris,bois=CHENE)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,12.711724310,sz),ton=col,lambris=lambris,bois=CHENE)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("b0b6b0","c3c0b5","bac2bd","aeb7b4"),module=(.81,.58),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.80,3.80,-10.08,1.62),teinte=CHENE,lames=("b2a183","c2af8d","af9e82","c3b294"))
    # Relief mural conservé; première applique abaissée sous la solive.
    assert len(d.plan['series']['SerieAppliqueEscalier_0'])==2
    assert abs(d.plan['series']['SerieAppliqueEscalier_0'][0][1]-3.011746620662)<1e-5
    d.plan['series']['SerieAppliqueEscalier_0'][0][0]=-3.90
    d.plan['series']['SerieAppliqueEscalier_0'][0][1]-=.35
    assert abs(d.plan['lumieres'][0][1]-2.852746620662)<1e-5
    d.plan['lumieres'][0][0]=-3.90
    d.plan['lumieres'][0][1]-=.35
    # Pavement démonstrateur à joints réels, deux motifs différents et bande d'accueil.
    m=d.lot("PavementOndes")
    mosa_xz(m,0,0,-3.85,4.35,4.62,0,.137)
    mosa_xz(m,0,0,-1.12,1.42,.57,2,.099)
    mosa_xz(m,3.54,0,-3.78,1.04,2.72,1,.115)
    d.serie("ChevaletEtoile",(-5.43,0,-3.20),-pi/2,chevalet,1)
    d.bloc((-5.43,1.22,-3.20),(.99,2.44,2.10));d.repere("Étoile minérale",-4.04,-3.20)
    d.serie("ChevaletTerre",(5.50,0,-3.20),pi/2,chevalet,2)
    d.bloc((5.50,1.22,-3.20),(.99,2.44,2.10));d.repere("Mosaïque terre",4.10,-3.20)
    d.serie("RayonTesselles",(-5.65,0,-6.76),-pi/2,rayon_tesselles)
    d.bloc((-5.65,1.27,-6.76),(.83,2.54,3.15));d.repere("Tesselles",-4.24,-6.76)
    d.serie("TableTemoins",(5.40,0,-6.68),pi/2,table_temoins)
    d.bloc((5.40,.56,-6.68),(1.15,1.12,2.52));d.repere("Échantillons",3.97,-6.68)
    d.serie("EtabliAssemblage",(0,0,-7.12),0,table_assemblage)
    d.bloc((0,.66,-7.12),(3.39,1.32,1.30));d.repere("Assemblage",0,-5.91)
    d.serie("PanneauOndes",(1.41,1.70,-9.12),0,panneau_ondes)
    # Petite corniche d'échantillons minéraux face entrée, différente du panneau étoile.
    d.serie("CommodePlans",(-5.50,0,-9.76),-pi/2,commode_plans)
    d.bloc((-5.50,.79,-9.76),(.88,1.58,2.43));d.repere("Plans",-4.31,-9.65)
    # Étage plus doux : table de dessin, réserve, panneau mural et chambre.
    d.serie("TableDessin",(-3.94,H,-3.81),0,table_dessin)
    d.bloc((-3.94,H+.60,-3.81),(2.50,1.20,1.24));d.repere("Dessins",-3.94,-2.52,H)
    d.serie("CasierTessellesReserve",(-5.61,H,-7.00),-pi/2,casier_tesselles_reserve)
    d.bloc((-5.61,H+1.27,-7.00),(.83,2.54,3.15));d.repere("Réserves",-4.19,-7.00,H)
    d.serie("PlateauArchive",(0,H,-5.63),0,plateau_archive)
    d.bloc((0,H+.79,-5.63),(2.43,1.58,.88));d.repere("Plans d'atelier",0,-4.59,H)
    d.serie("LitMosaique",(4.93,H,-3.35),0,lit_mosaique)
    d.bloc((4.93,H+.67,-3.35),(1.57,1.34,2.21));d.repere("Logis",3.44,-3.35,H)
    d.serie("ChevaletFini",(5.45,H,-7.07),pi/2,chevalet_fini)
    d.bloc((5.45,H+1.22,-7.07),(.99,2.44,2.10));d.repere("Ouvrage fini",4.02,-7.07,H)
    d.serie("ChevetOndes",(6.19,H,-3.85),0,chevet_ondes)
    d.bloc((6.19,H+.66,-3.85),(.97,1.32,.78));d.repere("Chevet",6.19,-2.62,H)
    d.serie("CoffreLingeOndes",(-5.21,H,-1.15),0,coffre_linge_ondes)
    d.bloc((-5.21,H+.54,-1.15),(1.42,1.10,.84));d.repere("Linge",-4.04,-1.15,H)
    d.serie("TableTasse",(1.52,H,-1.20),0,table_tasse)
    d.bloc((1.52,H+.51,-1.20),(1.20,1.02,.87));d.repere("Repas",1.52,-2.19,H)
    d.serie("TabouretTesselles",(.37,H,-1.20),0,tabouret_tesselles)
    d.bloc((.37,H+.29,-1.20),(.78,.58,.75))
    tapis_losanges(d.lot("TapisHaut"),-.07,H,-2.92,1.68,3.04)
    tapis_losanges(d.lot("TapisLogis"),3.45,H,-3.30,1.01,2.42)
    # Lampes réparties sur les zones de travail et les panneaux, angles à l'œil.
    for y,ceil,poses in ((0,H-.27,((-4.03,-3.58,1.48),(4.13,-3.54,1.57),(-2.87,-6.58,1.38),(2.85,-6.82,1.54),(.0,-8.32,1.05))),
                          (H,H+U-.25,((-3.42,-3.67,1.40),(1.64,-5.10,1.21),(4.56,-4.17,1.08)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.45,ceil+(.102 if y>0 else 0),taille=.38,teinte="fbe5c2" if y==0 else "ffebbb",niveau=e,rayon=4.8)
    d.vue("entree",(0,1.67,-1.43),(0,1.0,-5.05),69)
    d.vue("pavement",(0,1.67,-1.90),(0,.10,-4.45),67)
    d.vue("etoile",(-3.67,1.67,-3.20),(-5.43,1.37,-3.20),58)
    d.vue("terre",(3.73,1.67,-3.20),(5.50,1.36,-3.20),58)
    d.vue("tesselles",(-3.92,1.67,-6.76),(-5.65,1.21,-6.76),59)
    d.vue("temoins",(3.72,1.67,-6.68),(5.40,.93,-6.68),61)
    d.vue("assemblage",(0,1.67,-5.48),(0,1.00,-7.12),64)
    d.vue("plans",(-4.27,1.67,-9.65),(-5.50,1.24,-9.76),60)
    d.vue("contrechamp",(0,1.67,-5.4),(0,.88,-1.92),69)
    d.vue("dessins",(-3.94,H+1.67,-2.08),(-3.94,H+.95,-3.81),61,1)
    d.vue("reserve",(-3.85,H+1.67,-7.0),(-5.61,H+1.20,-7.0),61,1)
    d.vue("plans_haut",(0,H+1.67,-3.75),(0,H+1.20,-5.63),60,1)
    d.vue("logis",(2.69,H+1.67,-3.41),(4.93,H+.88,-3.35),60,1)
    d.vue("ouvrage",(3.75,H+1.67,-7.07),(5.45,H+1.36,-7.07),59,1)
    d.vue("chevet",(6.19,H+1.67,-2.62),(6.19,H+.65,-3.50),63,1)
    d.vue("linge",(-4.04,H+1.67,-1.15),(-5.21,H+.86,-1.15),63,1)
    d.vue("repas",(1.52,H+1.67,-2.19),(1.52,H+.85,-1.20),63,1)
    d.plan["vues"]["montee"][0]=-3.80-.936;d.plan["vues"]["descente"][0]=3.80+.966
    d.plan["parcours"]=[[0,-2.27],[-4.04,-3.20],[-4.24,-6.76],[-4.31,-9.65],[-4.31,-8.70],[-3.13,-8.05],[-2.2,-5.91],[0,-5.91],[2.25,-5.91],[3.97,-6.68],[4.10,-3.20],[2.77,-2.01],[0,-4.85],[-2.25,-5.91],[-3.13,-8.05],[-4.736,-8.44],[-4.736,-10.08],[-3.80,-10.08],
        [3.80,-10.08,H],[4.766,-10.08,H],[4.766,-8.53,H],[4.02,-7.07,H],[3.44,-3.35,H],[1.68,-3.02,H],[0,-4.59,H],[-2.02,-3.02,H],[-3.94,-2.52,H],[-2.20,-2.52,H],[-2.20,-4.93,H],[-4.19,-4.93,H],[-4.19,-7.00,H],[-4.19,-8.57,H],[0,-8.57,H],[4.766,-8.57,H],[4.766,-10.08,H],[3.80,-10.08,H],
        [-3.80,-10.08],[-4.736,-10.08],[-4.736,-8.44],[-3.13,-8.05],[-2.25,-5.91],[0,-5.91],[0,-1.27]]
    return d
def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.8,5.3),12.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
