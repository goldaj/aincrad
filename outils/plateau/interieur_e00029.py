"""E00029 — Jouetterie du théâtre de poche. Invention non canonique.
Jouets, personnages et décors de castelet sculptés et originaux. Aucune licence tierce.
Rejouer Blender -- <racine sortie>.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,asin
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
CLE="e00029";SCENE="E00029";ID=100029
H=3.959400682;U=3.215914370;B=10.63;F=-7.79;R=-.19
SEUIL=(2645.443891449,1202.334098511);DEHORS=(.294707526,-.955587502)
PIN="c6a575";NOIX="795b3f";SABLE="e1cfa6";BLEU="638795";ROUGE="b26050";VERT="849b69"
CREME="e6d9bb";OR="bd9658";PRUNE="866a75";FONCE="514735";ARDOISE="666f73"
TEINTES=(BLEU,ROUGE,VERT,OR,PRUNE)
def animal(m,style=0):
    # Silhouettes originales de jouets sculptés sur socle: renard, lapin, oie.
    if style%3==0:
        m.boule((0,.18,0),(.125,.14,.21),"bc8050",BOIS,14,7)
        m.boule((0,.30,.15),(.135,.105,.119),"bc8050",BOIS,14,7)
        m.boule((0,.273,.242),(.069,.052,.095),CREME,BOIS,12,6)
        for s in (-1,1):
            m.face([(s*.11,.36,.15),(s*.071,.49,.11),(s*.028,.37,.11)],"986342",BOIS)
            m.boule((s*.083,.326,.237),(.018,.016,.018),FONCE,BOIS,9,5)
            m.fut((s*.068,.035,.10),(s*.070,.15,.11),.033,.036,"bc8050",BOIS,10) # patte ancrée au socle haut .032
        m.courbe([(0,.16,-.16),(.03,.24,-.26),(.14,.28,-.35),(.20,.32,-.33)],.065,"bc8050",BOIS,8)
        m.boule((.20,.32,-.33),(.061,.047,.07),CREME,BOIS,10,5)
    elif style%3==1:
        m.boule((0,.16,0),(.136,.17,.13),CREME,BOIS,14,7)
        m.boule((0,.375,.035),(.11,.113,.11),CREME,BOIS,14,7)
        for s in (-1,1):
            m.courbe([(s*.046,.45,.028),(s*.067,.57,.018),(s*.096,.65,.0)],.046,PIN,BOIS,8)
            m.courbe([(s*.046,.49,.061),(s*.068,.58,.051),(s*.09,.628,.038)],.022,ROUGE,BOIS,6)
            m.boule((s*.07,.39,.131),(.017,.018,.017),FONCE,BOIS,9,5)
            m.boule((s*.067,.045,.086),(.055,.042,.09),CREME,BOIS,11,6)
        m.boule((0,.12,-.12),(.059,.061,.067),SABLE,BOIS,12,6)
    else:
        m.boule((0,.17,-.02),(.135,.13,.22),CREME,BOIS,14,7)
        m.courbe([(0,.20,.09),(0,.31,.16),(0,.43,.13),(0,.52,.17)],.067,CREME,BOIS,10)
        m.boule((0,.52,.18),(.083,.075,.091),CREME,BOIS,12,6)
        m.fut((0,.51,.23),(0,.49,.36),.043,.017,OR,BOIS,12)
        for s in (-1,1):
            m.boule((s*.069,.54,.24),(.016,.017,.016),FONCE,BOIS,9,5)
            m.boule((s*.087,.18,-.04),(.073,.071,.129),SABLE,BOIS,12,6)
            m.poutre((s*.05,.10,.01),(s*.05,.03,.05),.024,OR,BOIS)
    m.taille_douce((0,.016,0),(.37,.032,.47),TEINTES[style%5],BOIS,coupe=.014)

def poupette(m,style=0,strings=False):
    """Marionnette de bois peinte, corps/bras articulés visuellement et costume."""
    c=TEINTES[style%5]
    m.boule((0,.45,0),(.13,.21,.091),c,BOIS,14,7)
    m.boule((0,.73,.01),(.12,.115,.104),CREME,BOIS,14,7)
    m.boule((0,.705,.108),(.035,.025,.042),PIN,BOIS,10,5)
    for s in (-1,1):
        m.boule((s*.067,.763,.10),(.019,.019,.016),FONCE,BOIS,9,5)
        m.boule((s*.115,.735,.005),(.026,.023,.02),PIN,BOIS,10,5)
        m.poutre((s*.112,.56,0),(s*(.22+.025*(style%2)),.40,.035),.044,c,BOIS)
        m.boule((s*.22,.40,.035),(.043,.043,.043),NOIX,BOIS,10,5)
        m.poutre((s*.22,.40,.035),(s*.25,.27,.078),.039,CREME,BOIS)
        m.boule((s*.26,.25,.085),(.043,.039,.037),CREME,BOIS,11,6)
        m.poutre((s*.064,.31,0),(s*.077,.16,.01),.05,c,BOIS)
        m.boule((s*.077,.16,.01),(.045,.044,.043),NOIX,BOIS,10,5)
        m.poutre((s*.077,.16,.01),(s*.098,.055,.047),.041,c,BOIS)
        m.taille_douce((s*.098,.03,.091),(.108,.065,.17),FONCE,BOIS,coupe=.022)
    if style%3==0:
        m.fut((0,.84,0),(0,.87,0),.137,.135,ROUGE,BOIS,18)
        m.fut((0,.87,0),(0,1.02,0),.094,.016,ROUGE,BOIS,18)
        m.boule((0,1.03,0),(.037,.038,.037),OR,BOIS,12,6)
    elif style%3==1:
        m.boule((0,.82,-.028),(.126,.095,.105),NOIX,BOIS,14,7)
        m.bloc((0,.83,.079),(.212,.045,.07),PRUNE,BOIS)
    else:
        m.fut((0,.833,0),(0,.875,0),.155,.145,BLEU,BOIS,18)
        m.taille_douce((0,.916,0),(.19,.095,.17),BLEU,BOIS,coupe=.035)
    for j in range(3):m.disque(0,.39+j*.07,.096,.014,OR,LAITON,9,.012)
    if strings:
        # Fils purement décoratifs; chaque attache visible vers une croix de manipulation.
        for x,y,z in ((0,.91,0),(-.26,.25,.085),(.26,.25,.085),(-.098,.09,.047),(.098,.09,.047)):
            m.poutre((x,y,z),(x*.48,1.34,.0),.005,CREME,ÉTOFFE)
        m.poutre((-.19,1.35,0),(.19,1.35,0),.026,NOIX,BOIS)
        m.poutre((0,1.36,-.09),(0,1.36,.09),.025,NOIX,BOIS)

def theatre(m):
    # Petit castelet : charpente, podium, ciel/scène plat original, rideaux plissés.
    m.taille_douce((0,.24,0),(3.30,.48,1.00),NOIX,BOIS,coupe=.04)
    for x in (-1.52,1.52):
        m.taille_douce((x,1.57,-.03),(.22,2.25,.78),PIN,BOIS,coupe=.036)
        m.taille_douce((x,2.68,.04),(.35,.25,.88),NOIX,BOIS,coupe=.033)
    m.taille_douce((0,2.75,.02),(3.38,.22,.91),NOIX,BOIS,coupe=.047)
    m.taille_douce((0,.58,-.40),(2.93,.16,.12),NOIX,BOIS,coupe=.028)
    m.bloc((0,1.59,-.41),(2.91,1.94,.075),BLEU,BOIS)
    # Décor de collines stylisées. Couleurs et silhouettes propres.
    for j,(cx,w,h,c) in enumerate(((-.97,.91,.56,VERT),(-.32,1.19,.67,"91a98a"),(.48,1.18,.49,VERT),(1.00,.84,.72,"a3b18d"))):
        pts=[(cx-w*.50+w*k/16,.66+h*sin(k*pi/16),-.362-.001*j) for k in range(17)]
        for a,b in zip(pts,pts[1:]):m.face([(a[0],.64,a[2]),a,b,(b[0],.64,b[2])],c,BOIS)
    m.disque(.72,2.18,-.355,.19,CREME,BOIS,24,.008)
    for k in range(3):
        x=-1.05+k*.72
        m.boule((x,2.04,-.35),(.20,.079,.023),CREME,BOIS,14,6)
    # Rideaux du proscenium, réels plis en géométrie.
    for s in (-1,1):
        for i in range(18):
            u=i/18;v=(i+1)/18
            for j in range(11):
                a=j/11;b=(j+1)/11
                def p(t,h):
                    f=.56*(.66+.34*abs(h-.48)*2)
                    return (s*(1.16+(t-.5)*f),.68+1.79*h,.32+.045*sin(t*tau*4+.60*h))
                m.face([p(u,a),p(v,a),p(v,b),p(u,b)],ROUGE if j%5 else "9d4d47",ÉTOFFE)
        m.courbe([(s*.9,1.46,.38),(s*1.14,1.40,.41),(s*1.37,1.48,.39)],.020,OR,ÉTOFFE,6)
    for j in range(11):
        x=(j-5)*.255
        m.boule((x,2.61,.425),(.082,.055,.029),OR,BOIS,10,5)
    # Trois figures dansantes statiques sur scène, attaches au rail caché en haut.
    for j,x in enumerate((-.68,0,.68)):
        with m.repere(x,.73,-.04,.15*(j-1)):poupette(m,j,True)
        m.poutre((x,2.09,-.04),(x,2.30,-.10),.004,CREME,ÉTOFFE)
    m.poutre((-1.4,2.30,-.10),(1.4,2.30,-.10),.042,NOIX,BOIS)
def rocking_horse(m):
    # Cheval à bascule sculpté, courbes réelles des patins et montants.
    for s in (-1,1):
        pts=[(-1.04+2.08*k/30,.1065+.24*((k-15)/15)**2,s*.40) for k in range(31)]
        m.courbe(pts,.075,NOIX,BOIS,10)
        for x in (-.60,.60):m.poutre((x,.14,s*.40),(x*.72,.745,s*.08),.083,PIN,BOIS) # montant vers le volume du corps
    for x in (-.55,.55):m.poutre((x,.16,-.40),(x,.16,.40),.09,NOIX,BOIS)
    m.boule((-.10,.76,0),(.67,.23,.27),PIN,BOIS,18,8)
    m.courbe([(.37,.75,0),(.57,.98,0),(.63,1.22,0),(.74,1.29,0)],.15,PIN,BOIS,12)
    m.boule((.83,1.27,0),(.25,.135,.13),PIN,BOIS,16,7)
    m.boule((1.01,1.20,0),(.15,.093,.122),"af855a",BOIS,14,6)
    for s in (-1,1):
        m.boule((.86,1.31,s*.116),(.032,.030,.024),FONCE,BOIS,10,5)
        m.courbe([(.74,1.34,s*.074),(.75,1.52,s*.082),(.82,1.55,s*.085)],.041,NOIX,BOIS,8)
        m.courbe([(.46,1.25,s*.10),(.44,1.10,s*.11),(.34,.95,s*.12)],.045,NOIX,BOIS,8)
    m.courbe([(-.70,.79,0),(-.95,.76,0),(-1.07,.62,0),(-.96,.49,0)],.060,NOIX,BOIS,9)
    m.taille_douce((-.10,.99,0),(.58,.13,.56),ROUGE,ÉTOFFE,coupe=.045)
    m.poutre((-.34,.98,-.25),(.12,.98,-.25),.018,CREME,ÉTOFFE)
    m.poutre((.72,1.16,-.30),(.72,1.16,.30),.037,NOIX,BOIS)
def charrette(m):
    # Jouet à quatre roues, attelage et marchandises en miniature.
    debut=len(m.sommets)
    m.taille_douce((0,.26,0),(1.16,.17,.61),NOIX,BOIS,coupe=.034)
    for s in (-1,1):
        for x in (-.43,.43):
            m.fut((x,.19,s*.335),(x,.19,s*.405),.17,.17,ROUGE,BOIS,18)
            m.disque(x,.19,s*.414,.055,OR,LAITON,10,.020)
        for x in (-.53,.53):
            m.poutre((x,.30,s*.28),(x,.61,s*.28),.061,PIN,BOIS)
        m.poutre((-.54,.55,s*.28),(.54,.55,s*.28),.064,BLEU,BOIS)
    m.poutre((.55,.32,0),(1.17,.23,0),.055,NOIX,BOIS)
    m.poutre((1.17,.23,-.16),(1.17,.23,.16),.046,NOIX,BOIS)
    for j in range(3):
        x=-.35+j*.34;m.taille_douce((x,.44,0),(.29,.25,.40),TEINTES[j],BOIS,coupe=.018)
    # Le tapis .0315m supporte les roues +Z, le plancher y=0 les roues -Z.
    # Inclinaison rigide autour de X et translation verticale (4 contacts exacts).
    angle=asin(.0315/.740);cc,ss=cos(angle),sin(angle)
    delta=-.020*cc+.405*ss
    for i in range(debut,len(m.sommets)):
        x,y,z=m.sommets[i];m.sommets[i]=(x,y*cc+z*ss,z*cc-y*ss+delta)
    for i,ns in list(m.normales.items()):
        if i>=debut:m.normales[i]=[(x,y*cc+z*ss,z*cc-y*ss)for x,y,z in ns]
def plateau_blocs(m):
    # Îlot de jeux en forme de plateau plat ; tours, cubes, pont et formes géométriques.
    for x in (-1.00,1.00):
        for z in (-.40,.40):
            m.poutre((x*1.06,.02,z*1.12),(x,.70,z*.9),.094,PIN,BOIS)
        m.poutre((x,.27,-.45),(x,.27,.45),.09,NOIX)
    m.taille_douce((0,.71,0),(2.55,.15,1.10),PIN,BOIS,coupe=.055)
    m.taille_douce((0,.795,0),(2.40,.024,.98),BLEU,ÉTOFFE,coupe=.039)
    for j in range(4):
        x=-.9+j*.60
        for k in range(2+(j%2)):
            m.taille_douce((x,.851+.12*k,-.20),(.23,.115,.23),TEINTES[(j+k)%5],BOIS,coupe=.014)
        m.fut((x,.7885+.12*(2+j%2),-.20),(x,.9885+.12*(2+j%2),-.20),.15,.016,ROUGE,BOIS,4) # posé sur le dernier cube
    for x in (-.68,.32):
        m.fut((x,.81,.24),(x,.99,.24),.135,.135,VERT,BOIS,16)
        m.fut((x,.99,.24),(x,1.16,.24),.13,.027,OR,BOIS,4)
    for j in range(3):
        with m.repere(.65+j*.17,.855,.26-.075*j,.16*j):
            m.taille_douce((0,0,0),(.13,.105,.14),TEINTES[j],BOIS,coupe=.012)
def etagere_figures(m):
    for x in (-1.42,1.42):
        m.taille_douce((x,1.31,0),(.14,2.62,.65),PIN,BOIS,coupe=.033)
        m.taille_douce((x,.18,0),(.25,.36,.70),BLEU,BOIS,coupe=.027)
    m.bloc((0,1.45,-.29),(2.83,2.36,.05),CREME,BOIS)
    for y in (.22,.96,1.70,2.60):m.taille_douce((0,y,0),(3.0,.10,.70),NOIX,BOIS,coupe=.027)
    for k in range(5):
        x=-1.15+k*.58
        with m.repere(x,.27,.02,.15*(k-2)):animal(m,k%3)
        with m.repere(x,1.01,.04,.07*(k-2)):animal(m,(k+1)%3)
    for k in range(4):
        x=-1.08+k*.72
        m.taille_douce((x,1.82,.02),(.53,.19,.50),TEINTES[k],BOIS,coupe=.026)
        m.taille_douce((x,1.94,.02),(.57,.056,.54),CREME,BOIS,coupe=.025)
        m.disque(x,1.83,.286,.043,NOIX,BOIS,12,.014)
    for k in (-1,0,1):
        m.disque(k*.85,2.67,.37,.050,ROUGE,BOIS,12,.021)
def rayonnage_poupees(m):
    for x in (-1.28,1.28):
        m.taille_douce((x,1.35,0),(.15,2.70,.66),PIN,BOIS,coupe=.024)
    m.bloc((0,1.48,-.30),(2.54,2.40,.06),BLEU,BOIS)
    for y in (.22,1.43,2.68):
        m.taille_douce((0,y,0),(2.69,.105,.72),NOIX,BOIS,coupe=.023)
    for y in (.275,1.485):
        for j in range(4):
            x=-.96+j*.64
            with m.repere(x,y,.10,.05*(j-2)):poupette(m,j,False)
    for j in range(7):
        x=(j-3)*.33;m.disque(x,2.76,.39,.043,OR,BOIS,14,.019)
def etabli_peinture(m):
    for x in (-1.19,1.19):
        for z in (-.38,.38):m.taille_douce((x,.43,z),(.15,.86,.15),PIN,BOIS,coupe=.025)
        m.poutre((x,.28,-.43),(x,.28,.43),.09,NOIX)
    m.taille_douce((0,.90,0),(2.93,.15,1.10),PIN,BOIS,coupe=.036)
    m.taille_douce((0,.29,0),(2.51,.10,.78),NOIX,BOIS,coupe=.018)
    # Pots ouverts de couleurs ; brosses inégales et palette
    for j,(x,z) in enumerate(((-1.12,-.20),(-.81,-.29),(-.51,-.14),(-.25,-.28))):
        col=TEINTES[j]
        m.fut((x,.98,z),(x,1.14+.022*(j%2),z),.105,.115,ARDOISE,GRÈS,18)
        m.fut((x,1.143+.022*(j%2),z),(x,1.150+.022*(j%2),z),.095,.095,col,ÉMAIL,18)
        cercle(m,(x,1.158+.022*(j%2),z),(1,0,0),(0,0,1),.115,.012,CREME,GRÈS,20)
        m.fut((x,1.15,z),(x+.09,1.40,z+.04),.010,.012,NOIX,BOIS,8)
    with m.repere(.75,.975,-.17,-.29):animal(m,0)
    with m.repere(.26,.975,.29,.2):animal(m,1)
    m.taille_douce((-.65,.985,.30),(.65,.023,.33),CREME,ÉTOFFE,coupe=.018)
    for j in range(5):
        m.boule((-.92+j*.133,1.004,.30+.06*sin(j)),(.05,.013,.046),TEINTES[j],ÉMAIL,10,5)
    for j in range(4):
        m.taille_douce((-.97+j*.64,.43,0),(.53,.19,.61),TEINTES[j],BOIS,coupe=.020)
def sechoir_jouets(m):
    # Range-séchage à deux plateaux sur pieds; décor et matériel différenciés.
    for x in (-1.27,1.27):
        for z in (-.33,.33):m.taille_douce((x,.86,z),(.12,1.72,.12),PIN,BOIS,coupe=.026)
    for y in (.24,.92,1.69):m.taille_douce((0,y,0),(2.70,.10,.73),NOIX,BOIS,coupe=.022)
    for j in range(4):
        x=-1.02+j*.68
        with m.repere(x,.29,.06,.12*j):animal(m,j%3)
        with m.repere(x,.97,-.05,-.09*j):animal(m,(j+2)%3)
    for j in range(3):
        x=-.80+j*.8;m.taille_douce((x,1.79,0),(.56,.10,.55),TEINTES[j],BOIS,coupe=.017)
def banc_jouet(m):
    for x in (-.62,.62):
        for z in (-.28,.28):
            m.taille_douce((x,.29,z),(.13,.58,.13),NOIX,BOIS,coupe=.032)
    m.taille_douce((0,.55,0),(1.52,.14,.65),PIN,BOIS,coupe=.038)
    m.taille_douce((0,.63,0),(1.47,.10,.61),BLEU,ÉTOFFE,coupe=.035)
    for j in range(3):
        x=(j-1)*.43;m.poutre((x,.687,-.24),(x,.687,.24),.009,CREME,ÉTOFFE)
def lit_poche(m):
    for x in (-.69,.69):
        for z in (-1.0,1.0):
            m.taille_douce((x,.41,z),(.14,.82,.14),PIN,BOIS,coupe=.037)
            m.boule((x,.86,z),(.073,.073,.073),ROUGE,BOIS,12,6)
    m.taille_douce((0,.36,0),(1.56,.18,2.17),NOIX,BOIS,coupe=.035)
    m.taille_douce((0,.50,0),(1.50,.20,2.12),CREME,ÉTOFFE,coupe=.073)
    m.taille_douce((0,.66,.23),(1.54,.14,1.54),BLEU,ÉTOFFE,coupe=.051)
    for i in range(7):
        for j in range(5):
            x=(j-2)*.28;z=-.38+i*.196
            m.face([(x-.12,.734,z-.08),(x+.12,.734,z-.08),(x+.12,.734,z+.08),(x-.12,.734,z+.08)],CREME if (i+j)%3==0 else (VERT if (i+j)%3==1 else ROUGE),ÉTOFFE)
    for x in (-.32,.32):
        m.taille_douce((x,.65,-.59),(.57,.18,.40),CREME,ÉTOFFE,coupe=.073)
    m.taille_douce((0,.90,-1.035),(1.43,.65,.12),PIN,BOIS,coupe=.035)
    for k in range(3):
        x=(k-1)*.43
        m.disque(x,.95,-.967,.14,TEINTES[k],BOIS,18,.022)
    # Petit animal de bois sur table de nuit intégrée, ne touche pas oreillers.
    m.taille_douce((.99,.50,-.75),(.34,.72,.44),NOIX,BOIS,coupe=.027)
    with m.repere(.99,.88,-.75,.2):animal(m,1)
def coffres_poche(m):
    for k in range(3):
        x=(k-1)*.60
        m.taille_douce((x,.30,0),(.53,.60,.59),TEINTES[k],BOIS,coupe=.040)
        m.taille_douce((x,.65,0),(.56,.13,.62),PIN,BOIS,coupe=.034)
        m.disque(x,.36,.34,.047,OR,LAITON,12,.025)
def tapis_ludique(m,x,y,z,w,l,base):
    m.taille_douce((x,y+.016,z),(w,.031,l),base,ÉTOFFE,coupe=.012)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.036,z),(.047,.007,l-.08),CREME,ÉTOFFE)
        for j in range(18):
            u=x+(j-8.5)*w/19;m.poutre((u,y+.021,z+s*l*.5),(u+.018,y+.021,z+s*(l*.5+.082)),.007,CREME,ÉTOFFE)
    for i in range(6):
        for j in range(3):
            xx=x+(j-1)*w*.26;zz=z+(i-2.5)*l*.145
            m.face([(xx-.11,y+.039,zz),(xx,y+.039,zz-.095),(xx+.11,y+.039,zz),(xx,y+.039,zz+.095)],TEINTES[(i+j)%5],ÉTOFFE)
def vitrage_poche(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("c0d0d5","b1bdbe") if typ=="depoli_bleu" else ("dbd5c1","d1c5b0")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaiePoche(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage_poche,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Jouetterie du théâtre de poche","Porte de la jouetterie",SEUIL,DEHORS,ambiance="boutique",recul=1.78)
    d.plan.update(superpose=True,court="Jouetterie",largeur_entree=1.60,largeur_sortie=1.60,portee=3.50,accueil=1.47,
                  eclairage={"fond":"d1cbb7","ambiant":"e6dfc9","energie":.29,"brume":"c0c5ba","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dbd4bb",.82),(1,H,U-.19,"e3d8c3",.74)):
        sx=3.071088925/2.26;sz=8.509792985/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,3.071088925,2.835381737,ferme=True,couleur=BLEU,modele="PortePoche"));continue
                ferme=(i+j*5+niveau*3)%11==3
                typ="clos" if ferme else ("jour" if niveau and j in (0,2) else ("depoli_bleu" if j%2 else "depoli_miel"))
                res.append(BaiePoche(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Poche{niveau}{int(j%2)}"+typ.title().replace("_",""),BLEU))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,22.611911377,sx),ton=col,lambris=lambris,bois=PIN)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,22.611911377,sx),ton=col,lambris=lambris,bois=PIN)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,8.509792985,sz),ton=col,lambris=lambris,bois=PIN)
    # Couronne visuelle : ferme les 38mm entre couronnement ancien et toit, 5mm de recouvrement.
    cap=d.lot("Pans");bot=H+U-.195;top=H+U-.147;mid=(bot+top)/2
    for zz in (R,F):cap.bloc((0,mid,zz),(2*B,top-bot,.247),"e3d8c3",CHAUX)
    for xx in (-B,B):cap.bloc((xx,mid,(F+R)/2),(.247,top-bot,R-F),"e3d8c3",CHAUX)
    sol(d,-B,B,F,R,mat=BOIS,teintes=("bda986","c6b28d","c4ae88","bea37f"),module=(1.74,.36),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.90,3.90,-6.27,1.60),teinte=PIN,lames=("c4aa82","b79c77","c7b18b","b4a07e"))
    # Deux ailes de vente nettement distinctes : théâtre/animaux à gauche, jeux et poupées à droite.
    d.serie("CasteletPoche",(-7.35,0,-6.22),0,theatre)
    d.bloc((-7.35,1.45,-6.22),(3.43,2.9,1.02));d.repere("Théâtre",-7.35,-4.91)
    d.serie("ChevalBascule",(-6.48,0,-3.36),0,rocking_horse)
    d.bloc((-6.48,.82,-3.36),(2.23,1.64,.95));d.repere("Cheval à bascule",-4.98,-3.36)
    d.serie("RayonAnimaux",(-9.45,0,-3.15),-pi/2,etagere_figures)
    d.bloc((-9.45,1.37,-3.15),(.75,2.74,3.05));d.repere("Animaux sculptés",-8.02,-3.15)
    d.serie("TableJeux",(-1.17,0,-3.18),0,plateau_blocs)
    d.bloc((-1.17,.75,-3.18),(2.59,1.50,1.12));d.repere("Jeux de construction",-1.17,-1.94)
    d.serie("RayonPoupes",(9.40,0,-3.55),pi/2,rayonnage_poupees)
    d.bloc((9.40,1.43,-3.55),(.78,2.86,2.73));d.repere("Poupées",8.0,-3.55)
    d.serie("Charrette",(7.10,0,-4.93),.08,charrette)
    d.bloc((7.42,.34,-4.93),(1.91,.68,.84));d.repere("Charrette",7.10,-3.78)
    d.serie("TableJeux",(4.93,0,-2.98),-.12,plateau_blocs)
    d.bloc((4.93,.75,-2.98),(2.72,1.50,1.42));d.repere("Jeux de boutique",4.93,-1.70)
    d.serie("BancPoche",(1.31,0,-4.36),0,banc_jouet)
    d.bloc((1.31,.34,-4.36),(1.55,.68,.68))
    nattes=d.lot("TapisVente");tapis_ludique(nattes,-6.86,0,-3.32,2.62,2.88,BLEU);tapis_ludique(nattes,6.52,0,-3.40,2.70,2.75,ROUGE)
    tapis_ludique(d.lot("TapisAccueil"),.15,0,-1.34,1.78,1.84,VERT)
    # Étage : atelier peinture et séchage, montage central, logis droite.
    d.serie("EtabliPeinture",(-6.18,H,-3.14),0,etabli_peinture)
    d.bloc((-6.18,H+.75,-3.14),(2.99,1.50,1.15));d.repere("Peinture",-6.18,-1.86,H)
    d.serie("RayonAnimaux",(-9.40,H,-3.38),-pi/2,etagere_figures)
    d.bloc((-9.40,H+1.37,-3.38),(.75,2.74,3.05));d.repere("Bois en réserve",-8.08,-3.38,H)
    d.serie("SechoirJouets",(-6.78,H,-5.64),0,sechoir_jouets)
    d.bloc((-6.78,H+.96,-5.64),(2.75,1.92,.76));d.repere("Séchage",-6.78,-4.63,H)
    d.serie("TableJeux",(-.91,H,-3.24),0,plateau_blocs)
    d.bloc((-.91,H+.75,-3.24),(2.59,1.50,1.12));d.repere("Assemblage",-.91,-1.98,H)
    d.serie("BancPoche",(4.80,H,-3.45),0,banc_jouet)
    d.bloc((4.80,H+.34,-3.45),(1.55,.68,.68));d.repere("Repos",4.80,-2.28,H)
    d.serie("LitPoche",(7.54,H,-3.0),0,lit_poche)
    d.bloc((7.72,H+.73,-3.0),(2.26,1.46,2.20));d.repere("Chambre",6.11,-3.0,H)
    d.serie("CoffresPoche",(9.41,H,-5.25),pi/2,coffres_poche)
    d.bloc((9.41,H+.37,-5.25),(.65,.74,1.82));d.repere("Coffres",8.05,-5.25,H)
    tapis_ludique(d.lot("TapisHaut"),-.72,H,-3.67,1.48,2.85,VERT)
    tapis_ludique(d.lot("TapisChambre"),6.05,H,-3.32,1.12,2.76,BLEU)
    for y,ceil,poses in ((0,H-.28,((-7.40,-4.10,1.56),(-4.52,-2.21,1.26),(-.70,-3.01,1.47),(4.62,-2.69,1.55),(8.27,-3.59,1.25))),
                          (H,H+U-.25,((-7.0,-3.70,1.52),(-3.1,-2.90,1.21),(1.20,-3.28,1.28),(7.05,-3.48,1.12)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="ffdfad" if y==0 else "ffebc5",niveau=e,rayon=5.0)
    d.vue("entree",(0,1.67,-1.51),(-4.80,1.45,-3.89),70)
    d.vue("theatre",(-7.35,1.67,-4.31),(-7.35,1.58,-6.22),62)
    d.vue("cheval",(-4.62,1.67,-2.72),(-6.48,.88,-3.36),61)
    d.vue("animaux",(-7.91,1.67,-3.15),(-9.45,1.35,-3.15),61)
    d.vue("blocs",(-1.17,1.67,-1.74),(-1.17,.98,-3.18),63)
    d.vue("poupees",(7.67,1.67,-3.55),(9.40,1.35,-3.55),60)
    d.vue("charrette",(6.75,1.67,-3.58),(7.31,.62,-4.93),58)
    d.vue("contrechamp",(0,1.67,-4.91),(5.4,1.20,-2.92),71)
    d.vue("peinture",(-6.18,H+1.67,-1.56),(-6.18,H+1.06,-3.14),60,1)
    d.vue("sechage",(-6.78,H+1.67,-4.10),(-6.78,H+1.01,-5.64),61,1)
    d.vue("reserve",(-8.04,H+1.67,-3.38),(-9.40,H+1.35,-3.38),59,1)
    d.vue("assemblage",(-.91,H+1.67,-1.72),(-.91,H+1.01,-3.24),61,1)
    d.vue("chambre",(5.96,H+1.67,-2.98),(7.54,H+.82,-3.0),60,1)
    d.vue("coffres",(7.72,H+1.67,-5.08),(9.41,H+.49,-5.25),58,1)
    d.plan["vues"]["montee"][0]=-3.90-.936;d.plan["vues"]["descente"][0]=3.90+.966
    d.plan["parcours"]=[[0,-1.96],[-1.17,-1.94],[-3.13,-1.94],[-4.98,-3.36],[-4.98,-4.82],[-7.35,-4.91],[-8.02,-4.80],[-8.02,-3.15],[-8.02,-4.80],[-4.98,-4.82],[-3.0,-4.82],[0,-5.03],[2.65,-5.03],[6.04,-4.93],[6.04,-4.06],[7.10,-4.06],[7.10,-3.78],[8.0,-3.55],[7.31,-2.01],[4.93,-1.70],[3.32,-1.75],[2.6,-5.03],[0,-5.03],[-4.836,-4.92],[-4.836,-6.27],[-3.90,-6.27],
      [3.90,-6.27,H],[4.866,-6.27,H],[4.866,-4.77,H],[6.11,-4.77,H],[8.05,-5.25,H],[6.11,-4.77,H],[6.11,-3.0,H],[5.92,-1.62,H],[4.80,-2.28,H],[1.0,-1.91,H],[-.91,-1.98,H],[-3.02,-2.01,H],[-6.18,-1.86,H],[-8.08,-2.02,H],[-8.08,-3.38,H],[-8.08,-4.52,H],[-6.78,-4.63,H],[-4.98,-4.75,H],[-2.2,-4.75,H],[2.78,-4.75,H],[4.866,-4.77,H],[4.866,-6.27,H],[3.90,-6.27,H],[-3.90,-6.27],[-4.836,-6.27],[-4.836,-4.92],[-3.13,-4.82],[-3.13,-1.94],[-1.17,-1.94],[0,-1.47]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.6,6.0),15.2,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
