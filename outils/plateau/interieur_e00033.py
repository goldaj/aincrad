"""E00033 — Confiserie des nuages. Invention non canonique.
Friandises, pots, présentoirs et mobilier original sculptés; aucun actif importé.
Rejouer Blender -- <racine sortie>. Géométrie et plan éditables.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau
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
CLE="e00033";SCENE="E00033";ID=100033
H=4.624214188;U=3.567677034;B=10.12;F=-8.28;R=-.19
SEUIL=(2772.398881836,1204.664051819);DEHORS=(.351188075,-.936304937)
PIN="c8a474";NOIX="886245";MIEL="ceab6c";CREME="e9dfc5";IVOIRE="f1e5c7"
ROSE="d5a5a8";ROUGE="b86a70";SAUGE="91afa0";VERT="668c76";BLEU="9ab2c5"
CUIVRE="ba835d";PRUNE="986f85";CHOC="77523a";FONCE="69574a";FERNOIR="495451"
TEINTES=(ROUGE,ROSE,SAUGE,MIEL,PRUNE,CREME)
def bonbon(m,style=0,r=.055):
    """Quatre silhouettes distinctes : enveloppé, pastille spiralée, goutte ou nougat."""
    c=TEINTES[style%6]
    k=style%4
    if k==0:
        m.boule((0,r,0),(r*1.35,r*.70,r*.86),c,ÉTOFFE,10,5)
        for s in (-1,1):
            rings=[(s*r*.96,r*.32),(s*r*1.38,r*.20),(s*r*2.03,r*.52)]
            for (x,a),(xx,b) in zip(rings,rings[1:]):
                for i in range(7):
                    p=lambda x,r,i:(x,r*sin(i*tau/7)+r*.45+.035,r*cos(i*tau/7))
                    m.face([p(x,a,i),p(x,a,i+1),p(xx,b,i+1),p(xx,b,i)],c if i%2 else CREME,ÉTOFFE)
    elif k==1:
        m.fut((0,.005,0),(0,r*.75,0),r,r, c,ÉMAIL,16)
        pts=[(r*(.13+.84*j/30)*cos(j*tau/11),r*.77,r*(.13+.84*j/30)*sin(j*tau/11)) for j in range(31)]
        m.courbe(pts,r*.09,CREME,ÉTOFFE,5)
    elif k==2:
        m.boule((0,r*.51,0),(r*.86,r*.62,r*.86),c,ÉMAIL,10,5)
        m.boule((0,r*.88,0),(r*.46,r*.44,r*.46),c,ÉMAIL,10,5)
        for j in range(3):
            a=j*tau/3
            m.boule((r*.55*cos(a),r*.82,r*.55*sin(a)),(r*.065,r*.045,r*.065),IVOIRE,ÉMAIL,6,3)
    else:
        m.taille_douce((0,r*.47,0),(r*1.83,r*.94,r*1.65),CREME,ÉMAIL,coupe=r*.13)
        for j in range(5):
            a=j*2.399963
            m.boule((r*.60*cos(a),r*.94,r*.53*sin(a)),(.012,.008,.009),CHOC if j%2 else MIEL,ÉMAIL,6,3)
def fruit(m,r=.075,style=0):
    """Tranche confite avec segments radiaux distincts, bordure de sucre."""
    col=(MIEL,ROUGE,SAUGE)[style%3]
    m.fut((0,.004,0),(0,.021,0),r,r,col,ÉMAIL,16)
    for k in range(9):
        a=k*tau/9+.025;b=(k+1)*tau/9-.025
        m.face([(0,.023,0),(r*.82*cos(a),.023,r*.82*sin(a)),(r*.82*cos(b),.023,r*.82*sin(b))],(CREME,col)[k%2],ÉMAIL)
    cercle(m,(0,.024,0),(1,0,0),(0,0,1),r*.95,.006,CREME,ÉMAIL,16)
def assiette(m,r=.29,c=CREME):
    # Assiette épaisse, bords arrondis et cavité visible.
    m.fut((0,.005,0),(0,.026,0),r*.84,r*.84,c,GRÈS,24)
    cercle(m,(0,.042,0),(1,0,0),(0,0,1),r*.88,.026,c,GRÈS,24)
    cercle(m,(0,.049,0),(1,0,0),(0,0,1),r*.88,.009,CUIVRE,ÉMAIL,24)
def plat_confiserie(m,style=0):
    assiette(m,.30,CREME)
    for j in range(9):
        a=j*2.399963;r=.21*(j/9)**.5
        # Seuls les cinq bonbons mesurés sans contact sur ces deux plateaux.
        y=.055
        if (style==1 and j in (2,4)) or (style==3 and j in (0,4,6)):
            y=.021 if (style+j)%4==1 else .026
        # Sept tranches du disque central ; les deux du rebord restent intactes.
        if style%3==2 and j<7:y=.022
        with m.repere(r*cos(a),y,r*sin(a),.23*j):
            if style%3==2:fruit(m,.061,style+j)
            else:bonbon(m,(style+j)%8,.059)
def bocal(m,r=.16,h=.43,style=0,lid=False):
    """Pot de grès émaillé, creux avec confiseries réellement au-dessus du rim."""
    n=18;c=(SAUGE,ROSE,BLEU,CREME)[style%4]
    rings=[(.015,r*.70),(.10,r*.95),(h*.61,r),(h*.86,r*.81),(h,r*.74)]
    def p(i,y,t):return (t*cos(i*tau/n),y,t*sin(i*tau/n))
    for (y,r0),(yy,r1) in zip(rings,rings[1:]):
        for i in range(n):
            m.face([p(i,y,r0),p(i+1,y,r0),p(i+1,yy,r1),p(i,yy,r1)],c,ÉMAIL)
            m.face([p(i,yy,r1-.029),p(i+1,yy,r1-.029),p(i+1,y,r0-.029),p(i,y,r0-.029)],CREME,ÉMAIL)
    for i in range(n):
        m.face([p(i,h,r*.74),p(i+1,h,r*.74),p(i+1,h,r*.74-.029),p(i,h,r*.74-.029)],c,ÉMAIL)
    cercle(m,(0,h,0),(1,0,0),(0,0,1),r*.74,.018,c,ÉMAIL,18)
    m.taille_douce((0,h*.45,r*.97),(.14,h*.27,.018),CREME,ÉTOFFE,coupe=.012)
    m.disque(0,h*.44,r*.995,.028,TEINTES[style%6],ÉMAIL,12,.006)
    if lid:
        m.fut((0,h+.006,0),(0,h+.049,0),r*.78,r*.78,NOIX,BOIS,24)
        m.boule((0,h+.077,0),(.047,.040,.047),MIEL,BOIS,12,6)
    else:
        m.fut((0,h*.78,0),(0,h*.84,0),r*.61,r*.61,CHOC,ÉMAIL,18)
        for j in range(3):
            a=j*tau/3
            # Trois nougats identifiés dans les seuls bocaux ouverts concernés.
            base=h*.84 if (style,j) in ((1,2),(2,1),(5,2)) else h*.87
            with m.repere(r*.37*cos(a),base,r*.37*sin(a),a):
                bonbon(m,style+j,.038)
def boite_ruban(m,w=.34,d=.30,h=.18,style=0):
    c=TEINTES[style%6]
    m.taille_douce((0,h*.5,0),(w,h,d),c,BOIS,coupe=.019)
    m.taille_douce((0,h+.027,0),(w+.024,.054,d+.024),CREME if style%2 else c,BOIS,coupe=.013)
    m.bloc((0,h+.058,0),(.045,.012,d+.018),ROUGE,ÉTOFFE)
    m.bloc((0,h+.058,0),(w+.018,.012,.042),ROUGE,ÉTOFFE)
    for s in (-1,1):
        m.bloc((0,h*.5,s*(d*.5+.011)),(.045,h,.009),ROUGE,ÉTOFFE)
        m.courbe([(0,h+.065,0),(s*.07,h+.125,.018),(s*.11,h+.113,0),(s*.08,h+.071,0),(0,h+.065,0)],.010,ROUGE,ÉTOFFE,6)
    m.boule((0,h+.082,0),(.022,.019,.022),ROUGE,ÉTOFFE,10,5)
def rayonnage_bocaux(m):
    # Rayonnage à niches, bocaux de formes et hauteurs différentes, rubans et paquets.
    for x in (-1.43,1.43):
        m.taille_douce((x,1.44,0),(.16,2.88,.70),PIN,BOIS,coupe=.029)
        m.taille_douce((x,.26,0),(.25,.42,.76),NOIX,BOIS,coupe=.024)
    m.bloc((0,1.55,-.33),(2.89,2.49,.052),SAUGE,BOIS)
    for y in (.22,.94,1.68,2.46,2.80):
        m.taille_douce((0,y,0),(3.04,.10,.73),NOIX,BOIS,coupe=.025)
        m.bloc((0,y-.045,.372),(3.02,.04,.034),ROSE,BOIS)
    for row,y in enumerate((.28,1.00,1.74)):
        for j in range(5):
            x=-1.16+j*.58
            if row==1 and j in (1,3):
                with m.repere(x,y-.010,0,.12*(j-2)):boite_ruban(m,.44,.40,.22,j)
            else:
                r=.17+.022*((j+row)%2);h=.33+.08*((j+row)%3)
                with m.repere(x,y-.025,.035,.16*(j-2)):bocal(m,r,h,(row+j)%6,lid=(j%3==0 or row==2 and j%2))
    for j in range(7):
        x=(j-3)*.40
        m.disque(x,2.88,.395,.035,CUIVRE,LAITON,12,.018)
def ilot_douceurs(m):
    # Présentoir double face, paniers bas et trois plateaux de friandises.
    for x in (-1.35,1.35):
        for z in (-.43,.43):
            m.taille_douce((x,.44,z),(.16,.88,.17),PIN,BOIS,coupe=.031)
        m.poutre((x,.28,-.48),(x,.28,.48),.094,NOIX)
    m.taille_douce((0,.88,0),(3.35,.17,1.20),NOIX,BOIS,coupe=.060)
    m.taille_douce((0,.974,0),(3.18,.025,1.06),ROSE,ÉTOFFE,coupe=.037)
    for i,x in enumerate((-1.02,0,1.02)):
        with m.repere(x,.9815,-.13,.14*(i-1)):plat_confiserie(m,i+1)
        m.taille_douce((x,1.008,.34),(.29,.067,.135),CREME,BOIS,coupe=.016)
        m.disque(x,1.045,.355,.020,CUIVRE,LAITON,10,.010)
    m.taille_douce((0,.33,0),(2.89,.12,.87),NOIX,BOIS,coupe=.020)
    for i,x in enumerate((-1.0,0,1.0)):
        with m.repere(x,.39,.05,.1*(i-1)):boite_ruban(m,.76,.61,.23,i+1)
def vitrine_confit(m):
    # Présentoir de vitrines ouvertes : marches, coupelles et feuilles de sucre.
    for x in (-1.1,1.1):
        for z in (-.39,.39):
            m.taille_douce((x,.45,z),(.16,.90,.16),PIN,BOIS,coupe=.031)
    m.taille_douce((0,.88,0),(2.75,.16,1.11),NOIX,BOIS,coupe=.054)
    m.taille_douce((0,.9825,0),(2.57,.045,1.02),CREME,ÉTOFFE,coupe=.024)
    for row,y in enumerate((1.04,1.22)):
        z=.26-.53*row
        m.taille_douce((0,y-.041,z),(2.46,.082,.45),PIN,BOIS,coupe=.025)
        for j in range(4):
            x=-.90+j*.60
            with m.repere(x,y-.005,z,.13*(j-1)):
                assiette(m,.21,CREME)
                for k in range(6):
                    a=k*tau/6
                    with m.repere(.115*cos(a),.061,.115*sin(a),a):
                        fruit(m,.064,(j+k+row)%3) if j%2==0 else bonbon(m,j+k+row,.049)
    # Trois grosses jarres de conserve derrière l'étal, non alignées.
    for j,x in enumerate((-.71,.21,.79)):
        with m.repere(x,1.205,-.37,.13*j):bocal(m,.16,.28+.06*j,j+1,True)
def caisse_cadeaux(m):
    # Table à paquets, rubans et paniers, coin de vente distinct.
    for x in (-.91,.91):
        for z in (-.33,.33):
            m.taille_douce((x,.39,z),(.15,.78,.15),PIN,BOIS,coupe=.030)
        m.poutre((x,.27,-.39),(x,.27,.39),.085,NOIX)
    m.taille_douce((0,.80,0),(2.27,.14,.97),PIN,BOIS,coupe=.041)
    for i,(x,z) in enumerate(((-.73,-.17),(-.21,.23),(.48,-.17),(.83,.23))):
        with m.repere(x,.87,z,.17*(i-1.5)):boite_ruban(m,.37+.05*(i%2),.34,.16+.06*(i%2),i)
    m.taille_douce((0,.37,0),(1.89,.10,.75),NOIX,BOIS,coupe=.018)
    with m.repere(-.48,.42,.01):boite_ruban(m,.71,.58,.30,2)
    with m.repere(.48,.42,.02):boite_ruban(m,.64,.58,.25,3)
def banquette_tasse(m):
    for x in (-.80,.80):
        for z in (-.28,.28):
            m.poutre((x,.02,z),(x*.95,.52,z),.096,PIN,BOIS)
    m.taille_douce((0,.50,0),(1.88,.14,.68),NOIX,BOIS,coupe=.038)
    m.taille_douce((0,.59,0),(1.83,.12,.63),ROSE,ÉTOFFE,coupe=.043)
    m.taille_douce((0,.88,-.25),(1.75,.46,.17),SAUGE,ÉTOFFE,coupe=.048)
    for x in (-.65,-.22,.22,.65):
        m.poutre((x,.689,-.17),(x,1.05,-.164),.012,CREME,ÉTOFFE)
    for x in (-.89,.89):
        m.poutre((x,.58,.30),(x,.83,-.18),.055,NOIX,BOIS)
def table_tasse(m):
    # Petite table ronde, deux tasses et un plat de confiseries.
    for j in range(4):
        a=j*tau/4;m.courbe([(0,.35,0),(.29*cos(a),.12,.29*sin(a)),(.46*cos(a),.045,.46*sin(a))],.059,NOIX,BOIS,8)
    m.fut((0,.12,0),(0,.68,0),.10,.14,PIN,BOIS,16)
    m.fut((0,.68,0),(0,.77,0),.55,.56,NOIX,BOIS,24)
    with m.repere(0,.765,-.10,.14):plat_confiserie(m,2)
    for x,z in ((-.28,.24),(.29,.18)):
        m.fut((x,.77,z),(x,.88,z),.065,.086,CREME,GRÈS,18)
        cercle(m,(x,.881,z),(1,0,0),(0,0,1),.084,.009,CREME,GRÈS,20)
        m.fut((x,.872,z),(x,.876,z),.073,.073,CHOC,ÉMAIL,18)
        cercle(m,(x+.090,.825,z),(1,0,0),(0,1,0),.035,.010,CREME,GRÈS,16)
def panneau_nuages(m):
    # Panneau sans texte, motifs de confiseries et nuages, tracés propres.
    m.taille_douce((0,0,0),(2.32,1.12,.064),NOIX,BOIS,coupe=.04)
    m.taille_douce((0,0,.040),(2.12,.92,.026),SAUGE,BOIS,coupe=.029)
    for j in range(3):
        x=(j-1)*.70
        for k in range(3):m.boule((x-.12+.11*k,.21,.072),(.13,.11,.025),CREME,BOIS,12,6)
        m.disque(x,-.15,.082,.20,TEINTES[j],BOIS,22,.020)
        pts=[(x+.16*(.12+.88*i/30)*cos(i*tau/11),-.15+.16*(.12+.88*i/30)*sin(i*tau/11),.102) for i in range(31)]
        m.courbe(pts,.012,CREME,BOIS,6)
def bassine(m,r=.37,h=.24):
    n=28
    def p(i,y,r):return (r*cos(i*tau/n),y,r*sin(i*tau/n))
    rings=[(.025,r*.49),(.095,r*.78),(h*.76,r*.96),(h,r)]
    for (y,r0),(yy,r1) in zip(rings,rings[1:]):
        for i in range(n):
            m.face([p(i,y,r0),p(i+1,y,r0),p(i+1,yy,r1),p(i,yy,r1)],CUIVRE,FER)
            m.face([p(i,yy,r1-.024),p(i+1,yy,r1-.024),p(i+1,y,r0-.024),p(i,y,r0-.024)],MIEL,LAITON)
    for i in range(n):m.face([p(i,h,r),p(i+1,h,r),p(i+1,h,r-.024),p(i,h,r-.024)],CUIVRE,FER)
    m.fut((0,.031,0),(0,.047,0),r*.47,r*.47,CUIVRE,FER,24)
    cercle(m,(0,h,0),(1,0,0),(0,0,1),r,.019,CUIVRE,FER,28)
    for s in (-1,1):
        m.courbe([(s*r,h,.0),(s*(r+.09),h+.025,0),(s*(r+.12),h-.025,0),(s*(r+.02),h-.07,0)],.024,CUIVRE,FER,8)
def etabli_confiserie(m):
    # Plan de travail, bassines / moules décoratifs et spatules, pas de procédé opérationnel.
    for x in (-1.38,1.38):
        for z in (-.43,.43):
            m.taille_douce((x,.43,z),(.16,.86,.16),PIN,BOIS,coupe=.033)
        m.poutre((x,.29,-.47),(x,.29,.47),.10,NOIX,BOIS)
    m.taille_douce((0,.90,0),(3.38,.16,1.24),CREME,GRÈS,coupe=.046)
    m.taille_douce((0,.32,0),(2.91,.10,.86),NOIX,BOIS,coupe=.02)
    with m.repere(-.98,.955,-.04,.09):bassine(m,.39,.27)
    with m.repere(-.10,.955,-.22,-.13):bassine(m,.25,.19)
    for j in range(2):
        x=.54+j*.58
        m.taille_douce((x,1.0075,.15),(.47,.055,.60),NOIX,BOIS,coupe=.023)
        for row in range(3):
            for k in range(3):
                with m.repere(x+(k-1)*.12,1.0415,.15+(row-1)*.16):bonbon(m,j+row+k,.046)
    for i,(x,z,a) in enumerate(((-1.37,.39,.56),(-.45,.32,-.4),(.02,.36,-.17))):
        with m.repere(x,.997,z,a):
            m.fut((0,0,-.15),(0,0,.08),.018,.015,NOIX,BOIS,10)
            m.taille_douce((0,.013,.13),(.082,.036,.13),PIN,BOIS,coupe=.016)
    for i,x in enumerate((-.99,0,.99)):
        with m.repere(x,.355,.04,.06*i):bocal(m,.23,.31,i,True)
def sechoir_sucre(m):
    for x in (-1.35,1.35):
        for z in (-.32,.32):
            m.taille_douce((x,1.00,z),(.13,2.0,.13),PIN,BOIS,coupe=.024)
    for y in (.22,.82,1.40,1.98):m.taille_douce((0,y,0),(2.85,.10,.78),NOIX,BOIS,coupe=.024)
    for row,y in enumerate((.27,.87,1.45)):
        for j in range(4):
            x=-1.03+j*.69
            m.taille_douce((x,y+.025,0),(.52,.05,.50),CREME,GRÈS,coupe=.022)
            for k in range(5):
                a=k*tau/5
                with m.repere(x+.15*cos(a),y+.046,.15*sin(a),a):fruit(m,.066,row+j+k)
def table_conditionnement(m):
    # Plateau de conditionnement des bonbons, papier, rubans et deux boîtes ouvertes.
    for x in (-1.15,1.15):
        for z in (-.36,.36):
            m.poutre((x,.025,z*.95),(x,.78,z),.107,PIN,BOIS)
        m.poutre((x,.28,-.42),(x,.28,.42),.095,NOIX,BOIS)
    m.taille_douce((0,.79,0),(2.83,.15,1.10),PIN,BOIS,coupe=.041)
    m.taille_douce((-.37,.878,.05),(1.06,.023,.82),CREME,ÉTOFFE,coupe=.018)
    for j in range(3):
        x=-.65+.25*j
        for k in range(2):
            y=.8845 if (j,k) in ((0,1),(1,0)) else (.8895 if (j,k)==(2,1) else .9)
            with m.repere(x,y,-.08+.25*k,.2*j):bonbon(m,j+k,.075)
    for j,x in enumerate((.43,.98)):
        m.taille_douce((x,.940,-.18),(.43,.15,.39),ROSE if j else SAUGE,BOIS,coupe=.025)
        m.taille_douce((x,1.064,-.34),(.43,.28,.045),CREME,BOIS,coupe=.020)
        for k in range(3):
            y=1.015 if (j,k)==(1,2) else 1.029
            with m.repere(x-.13+.13*k,y,-.13,.22*k):bonbon(m,k+j,.042)
    for i,x in enumerate((-.92,.04,.49)):
        with m.repere(x,.878,.37):
            cercle(m,(0,.05,0),(1,0,0),(0,0,1),.073,.018,ROUGE if i%2 else SAUGE,ÉTOFFE,24)
            m.courbe([(.05,.05,0),(.15,.025,.02),(.26,.021,.05)],.009,ROUGE,ÉTOFFE,6)
def lit_nuage(m):
    for x in (-.66,.66):
        for z in (-1.01,1.01):
            m.taille_douce((x,.41,z),(.14,.82,.14),PIN,BOIS,coupe=.033)
            m.boule((x,.85,z),(.072,.072,.072),MIEL,BOIS,12,6)
    m.taille_douce((0,.36,0),(1.53,.18,2.17),NOIX,BOIS,coupe=.038)
    m.taille_douce((0,.50,0),(1.48,.20,2.12),CREME,ÉTOFFE,coupe=.073)
    m.taille_douce((0,.65,.25),(1.51,.14,1.49),ROSE,ÉTOFFE,coupe=.050)
    for j in range(7):
        z=-.40+j*.21
        for k in (-1,0,1):
            x=k*.30
            m.face([(x-.12,.724,z),(x,.724,z+.079),(x+.12,.724,z),(x,.724,z-.079)],CREME if j%2 else SAUGE,ÉTOFFE)
    for x in (-.32,.32):
        m.taille_douce((x,.65,-.59),(.57,.18,.40),CREME,ÉTOFFE,coupe=.073)
        m.poutre((x-.21,.745,-.60),(x+.21,.745,-.60),.010,ROSE,ÉTOFFE)
    m.taille_douce((0,.95,-1.035),(1.42,.66,.11),PIN,BOIS,coupe=.033)
    for k in range(5):m.boule(((k-2)*.23,1.10,-.965),(.142,.095,.028),CREME,BOIS,14,6)
def coffres_lin(m):
    for k in range(3):
        x=(k-1)*.66
        m.taille_douce((x,.30,0),(.59,.60,.59),NOIX,BOIS,coupe=.04)
        m.taille_douce((x,.65,0),(.63,.13,.62),SAUGE if k%2 else ROSE,BOIS,coupe=.035)
        m.disque(x,.36,.34,.047,CUIVRE,LAITON,12,.025)
def tapis_nuage(m,x,y,z,w,l,base):
    m.taille_douce((x,y+.016,z),(w,.031,l),base,ÉTOFFE,coupe=.012)
    for sign in (-1,1):
        m.bloc((x+sign*(w*.5-.07),y+.036,z),(.044,.007,l-.08),CREME,ÉTOFFE)
        for j in range(18):
            u=x+(j-8.5)*w/19;m.poutre((u,y+.021,z+sign*l*.5),(u+.018,y+.021,z+sign*(l*.5+.083)),.007,CREME,ÉTOFFE)
    for i in range(7):
        zz=z+(i-3)*l*.13
        for k in range(3):
            xx=x+(k-1)*w*.23
            m.face([(xx-.11,y+.039,zz),(xx,y+.039,zz-.07),(xx+.11,y+.039,zz),(xx,y+.039,zz+.07)],CREME if i%2 else ROSE,ÉTOFFE)
def vitrage_nuage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("c7d6d3","b2c8bc") if typ=="depoli_sauge" else ("dbd5c1","d1c5b0")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaieNuage(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage_nuage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Confiserie des nuages","Porte de la confiserie",SEUIL,DEHORS,ambiance="boutique",recul=1.80)
    d.plan.update(superpose=True,court="Confiserie",largeur_entree=1.56,largeur_sortie=1.56,portee=3.48,accueil=1.43,
                  eclairage={"fond":"d9cdbf","ambiant":"e9e0ca","energie":.29,"brume":"c8caba","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"e5d6cd",.94),(1,H,U-.19,"e3d8c3",.76)):
        sx=2.941766636/2.26;sz=9.048275664/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.941766636,3.145521038,ferme=True,couleur="a13d39",modele="PorteNuages"));continue
                ferme=(i+10*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else ("jour" if niveau and j in (0,2) else ("depoli_sauge" if j%2 else "depoli_miel"))
                res.append(BaieNuage(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Nuages{niveau}{int(j%2)}"+typ.title().replace("_",""),SAUGE))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,21.659733106,sx),ton=col,lambris=lambris,bois=PIN)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,21.659733106,sx),ton=col,lambris=lambris,bois=PIN)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,9.048275664,sz),ton=col,lambris=lambris,bois=PIN)
    # Couronne visuelle : fermeture des 38mm de jour, recouvrement local 5mm.
    cap=d.lot("Pans");bot=H+U-.195;top=H+U-.147;mid=(bot+top)/2
    for zz in (R,F):cap.bloc((0,mid,zz),(2*B,top-bot,.247),"e3d8c3",CHAUX)
    for xx in (-B,B):cap.bloc((xx,mid,(F+R)/2),(.247,top-bot,R-F),"e3d8c3",CHAUX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("c6b8aa","b9c9b8","d0c4b4","c5c6b5"),module=(.67,.67),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.42,4.42,-6.75,1.64),teinte=PIN,lames=("c4aa82","b79c77","c7b18b","b4a07e"))
    # Boutique ouverte, deux ailes thématiques avec mobiliers et îlot central.
    d.serie("RayonsBocaux",(-8.98,0,-3.18),-pi/2,rayonnage_bocaux)
    d.bloc((-8.98,1.46,-3.18),(.77,2.92,3.09));d.repere("Bocaux",-7.51,-3.18)
    d.serie("CaisseCadeaux",(-5.96,0,-3.40),0,caisse_cadeaux)
    d.bloc((-5.96,.68,-3.40),(2.31,1.36,1.06));d.repere("Paquets cadeaux",-5.96,-2.16)
    d.serie("IlotDouceurs",(0,0,-3.24),0,ilot_douceurs)
    d.bloc((0,.67,-3.24),(3.38,1.34,1.24));d.repere("Confiseries",0,-1.97)
    d.serie("VitrineFruits",(5.70,0,-3.35),0,vitrine_confit)
    d.bloc((5.70,.79,-3.35),(2.79,1.58,1.16));d.repere("Fruits confits",5.70,-2.32)
    d.serie("RayonsBocaux",(9.01,0,-3.18),pi/2,rayonnage_bocaux)
    d.bloc((9.01,1.46,-3.18),(.77,2.92,3.09));d.repere("Pots de réserve",7.68,-3.18)
    d.serie("BanquetteTasse",(-7.3,0,-6.53),0,banquette_tasse)
    d.bloc((-7.30,.58,-6.53),(1.94,1.16,.74))
    d.serie("TableTasse",(-7.30,0,-5.30),0,table_tasse)
    d.bloc((-7.30,.49,-5.30),(1.16,.98,1.16));d.repere("Dégustation",-5.96,-5.3)
    d.serie("BanquetteTasse",(7.3,0,-6.53),0,banquette_tasse)
    d.bloc((7.30,.58,-6.53),(1.94,1.16,.74))
    d.serie("TableTasse",(7.30,0,-5.30),0,table_tasse)
    d.bloc((7.30,.49,-5.30),(1.16,.98,1.16));d.repere("Salon",5.96,-5.30)
    d.serie("PanneauNuages",(1.52,1.77,-5.84),0,panneau_nuages)
    m=d.lot("TapisVente")
    tapis_nuage(m,-6.5,0,-3.22,2.92,3.10,SAUGE);tapis_nuage(m,6.45,0,-3.52,2.92,3.10,ROSE)
    tapis_nuage(d.lot("TapisAccueil"),0,0,-1.35,1.75,1.84,SAUGE)
    # Cuisine froide et conditionnement haut, réserves et petit logis.
    d.serie("EtabliConfiserie",(-5.40,H,-3.29),0,etabli_confiserie)
    d.bloc((-5.40,H+.76,-3.29),(3.43,1.52,1.30));d.repere("Bassines et moules",-5.40,-1.94,H)
    d.serie("RayonsBocaux",(-8.95,H,-3.65),-pi/2,rayonnage_bocaux)
    d.bloc((-8.95,H+1.46,-3.65),(.77,2.92,3.09));d.repere("Réserves",-7.49,-3.65,H)
    d.serie("SechoirSucre",(-6.83,H,-5.84),0,sechoir_sucre)
    d.bloc((-6.83,H+1.02,-5.84),(2.88,2.04,.82));d.repere("Fruits en préparation",-6.83,-4.75,H)
    d.serie("TableConditionnement",(-.83,H,-3.61),0,table_conditionnement)
    d.bloc((-.83,H+.74,-3.61),(2.86,1.48,1.14));d.repere("Conditionnement",-.83,-2.37,H)
    d.serie("BanquetteTasse",(4.65,H,-3.14),0,banquette_tasse)
    d.bloc((4.65,H+.58,-3.14),(1.94,1.16,.74));d.repere("Repos",4.65,-1.92,H)
    d.serie("LitNuage",(7.42,H,-3.14),0,lit_nuage)
    d.bloc((7.42,H+.68,-3.14),(1.56,1.36,2.19));d.repere("Chambre",6.01,-3.14,H)
    d.serie("CoffresLin",(9.04,H,-5.24),pi/2,coffres_lin)
    d.bloc((9.04,H+.38,-5.24),(.65,.76,1.94));d.repere("Coffres",7.67,-5.24,H)
    tapis_nuage(d.lot("TapisHaut"),-.87,H,-3.40,2.14,2.78,SAUGE)
    tapis_nuage(d.lot("TapisChambre"),6.05,H,-3.32,1.13,2.68,ROSE)
    for y,ceil,poses in ((0,H-.27,((-7.27,-3.60,1.52),(-4.94,-4.66,1.25),(0,-3.21,1.66),(5.85,-3.16,1.48),(8.05,-5.24,1.20),(-7.3,-5.36,1.18))),
                          (H,H+U-.25,((-6.57,-3.08,1.62),(-3.06,-3.34,1.14),(.31,-3.19,1.51),(5.68,-3.45,1.09),(8.1,-4.6,1.14)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.60,ceil,taille=.43,teinte="fbe1b8" if y==0 else "ffebc5",niveau=e,rayon=5.0)
    d.vue("entree",(0,1.67,-1.56),(-4.36,1.2,-3.44),69)
    d.vue("bocaux",(-7.51,1.67,-3.18),(-8.98,1.50,-3.18),62)
    d.vue("cadeaux",(-5.96,1.67,-1.86),(-5.96,1.04,-3.40),62)
    d.vue("ilot",(0,1.67,-1.62),(0,1.02,-3.24),64)
    d.vue("fruits",(5.70,1.67,-1.97),(5.70,1.18,-3.35),61)
    d.vue("pots",(7.50,1.67,-3.18),(9.01,1.53,-3.18),61)
    d.vue("degustation",(-5.46,1.67,-4.74),(-7.30,.83,-5.30),61)
    d.vue("salon",(5.46,1.67,-4.84),(7.30,.86,-5.30),61)
    d.vue("contrechamp",(0,1.67,-4.91),(5.5,1.2,-3.13),69)
    d.vue("bassines",(-5.40,H+1.67,-1.73),(-5.40,H+1.08,-3.29),61,1)
    d.vue("reserve",(-7.68,H+1.67,-3.65),(-8.95,H+1.45,-3.65),58,1)
    d.vue("sechage",(-6.83,H+1.67,-4.32),(-6.83,H+1.04,-5.84),59,1)
    d.vue("conditionnement",(-.83,H+1.67,-2.00),(-.83,H+1.02,-3.61),63,1)
    d.vue("chambre",(6.02,H+1.67,-3.14),(7.42,H+.85,-3.14),61,1)
    d.vue("coffres",(7.43,H+1.67,-5.17),(9.04,H+.48,-5.24),58,1)
    d.plan["vues"]["montee"][0]=-4.42-.936;d.plan["vues"]["descente"][0]=4.42+.966
    d.plan["parcours"]=[[0,-1.97],[-3.4,-1.97],[-5.96,-2.16],[-7.47,-2.16],[-7.51,-3.18],[-7.51,-4.38],[-5.96,-4.38],[-5.96,-5.30],[-5.36,-4.9],[-3.1,-4.90],[0,-4.90],[3.1,-4.90],[5.96,-5.30],[3.85,-4.65],[3.85,-2.32],[5.70,-2.32],[7.68,-2.32],[7.68,-3.18],[7.85,-4.33],[6.00,-4.33],[6.00,-4.90],[3.1,-4.90],[0,-4.90],[-5.356,-4.90],[-5.356,-6.75],[-4.42,-6.75],
      [4.42,-6.75,H],[5.386,-6.75,H],[5.386,-5.0,H],[6.01,-4.9,H],[7.67,-5.24,H],[6.01,-4.9,H],[6.01,-3.14,H],[6.01,-1.92,H],[4.65,-1.92,H],[1.0,-2.13,H],[-.83,-2.37,H],[-3.13,-2.13,H],[-5.40,-1.94,H],[-7.49,-1.94,H],[-7.49,-3.65,H],[-7.49,-4.65,H],[-6.83,-4.75,H],[-5.13,-4.75,H],[-2.65,-4.83,H],[2.65,-4.83,H],[5.386,-5.0,H],[5.386,-6.75,H],[4.42,-6.75,H],
      [-4.42,-6.75],[-5.356,-6.75],[-5.356,-4.90],[-3.1,-4.90],[-2.21,-4.90],[-2.21,-1.97],[0,-1.43]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.1,6.0),14.7,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
