"""L0003 - Gainerie des écrins de velours. Invention non canonique.
Écrins originaux et gainerie, atelier et logis sur deux niveaux.
Rejouer Blender -- <racine sortie>. Geometrie et plan editables.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,hypot,sqrt,exp
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
from maillage import CUIVRE,melange,rgb
from profils import tour
from mathutils import Vector
from charpente_logis import poutres,escalier,garde
from boutiques import applique
CLE="l0003";SCENE="L0003";ID=300003
H=4.242946944;U=3.469596772;CX=-4.180440499;W=12.968124034;D=8.374558099
X0=CX-W/2+.12;X1=CX+W/2-.12;F=-D+.12;R=-.10
SEUIL=(2223.892209667,4545.220171194);DEHORS=(.038911483,.999242661)
NOYER="514039";BOISF="886748";BRUN="77583f";CUIR="813e46";OMBRE="69404c";OR="bd995a";LIN="d3c7b3";INDIGO="58617d";CREME="e5d7bc";VERT="5a786b";FERF="3c4548";NOIR=NOYER
VEL=(CUIR,VERT,INDIGO)
# Écrin creux articulé non interactif. Les formes sont des créations
# propres, noyer, cuir gainé, velvet et attaches métal.
def ecrin(m,w=.62,l=.39,h=.16,k=0,angle=1.28,detail=True):
    c=VEL[k%3];t=.025
    # Caisse : vrai volume creux, côtés et doublure, pas de boîte pleine.
    m.taille_douce((0,.027,0),(w,.054,l),NOYER,BOIS,k=0,coupe=.012)
    for s in (-1,1):
        m.taille_douce((s*(w*.5-t*.5),h*.5,0),(t,h,l-.005),c,ÉTOFFE,k=2,coupe=.006)
        m.taille_douce((0,h*.5,s*(l*.5-t*.5)),(w-2*t,h,t),c,ÉTOFFE,k=0,coupe=.006)
    m.taille_douce((0,.063,0),(w-2*t-.014,.045,l-2*t-.014),melange(c,.68),ÉTOFFE,k=0,coupe=.009)
    # Compartiments différenciés : rouleaux de bagues, coussin de pendentif,
    # logement long d'un bracelet ou d'une parure, selon l'écrin.
    if angle>.5:
        if k%3==0:
            for i in range(4):
                z=(i-1.5)*l*.145
                m.courbe([(-w*.38,.112,z),(0,.145,z),(w*.38,.112,z)],.033,c,ÉTOFFE,12,lisser=True)
            for s in (-1,1):
                m.taille_douce((s*w*.43,.105,0),(.024,.043,l*.69),melange(c,.75),ÉTOFFE,k=2,coupe=.006)
        elif k%3==1:
            for i in range(2):
                x=(i-.5)*w*.46
                coussin(m,x,.110,0,w*.40,.067,l*.68,melange(c,.85),i)
            # Fine boucle de ruban cousue au coussin droit.
            m.courbe([(w*.17,.145,-l*.18),(w*.26,.164,0),(w*.17,.145,l*.18)],.009,LIN,ÉTOFFE,8)
        else:
            coussin(m,0,.112,0,w*.85,.062,l*.68,melange(c,.84),k)
            for x in (-w*.28,w*.28):
                m.courbe([(x,.14,-l*.31),(x+.008,.152,0),(x,.14,l*.31)],.012,LIN,ÉTOFFE,8)
    # Couvercle à charnière et léger bombé réel, extérieur gainé.
    A=angle
    def P(u,v,n):
        return (u,h+v*sin(A)+n*cos(A),-l*.5+v*cos(A)-n*sin(A))
    def dome(u):return .021+.022*(1-(2*u/w)**2)
    n=16 if detail else 4
    for i in range(n):
        a,b=-w*.5+w*i/n,-w*.5+w*(i+1)/n
        poly=[P(a,0,dome(a)),P(b,0,dome(b)),P(b,l,dome(b)),P(a,l,dome(a))]
        m.face(poly[::-1],c,ÉTOFFE,tons=[melange(c,.98+.04*cos(i*.51)),melange(c,.98+.04*cos((i+1)*.51)),melange(c,.98+.04*cos((i+1)*.51)),melange(c,.98+.04*cos(i*.51))][::-1])
        m.face([P(a,0,.001),P(b,0,.001),P(b,l,.001),P(a,l,.001)],melange(c,.72),ÉTOFFE)
        for v in (0,l):m.face([P(a,v,.001),P(b,v,.001),P(b,v,dome(b)),P(a,v,dome(a))],NOYER,BOIS)
    for u in (-w*.5,w*.5):m.face([P(u,0,.001),P(u,l,.001),P(u,l,dome(u)),P(u,0,dome(u))],NOYER,BOIS)
    # Passepoil et points de couture métriques <1 cm. Les angles métalliques
    # encadrent des chants, aucune ligne ne flotte au-dessus de l'étui.
    for u in (-w*.455,w*.455):
        m.courbe([P(u,v,dome(u)+.002) for v in (.015,l*.50,l-.015)],.004,OR,LAITON,6)
    if detail:
        # Trois ornements de couvercle différents même à dimensions égales :
        # rosette, ovale gravé, ou sangle de transport. Les signatures hors
        # couleurs doivent donc rester distinctes, même lorsque fermé.
        if k%3==0:
            r=min(w,l)*.14;u0=0;v0=l*.50
            points=[P(u0+r*cos(i*tau/32),v0+r*sin(i*tau/32),dome(u0+r*cos(i*tau/32))+.006) for i in range(33)]
            m.courbe(points,.006,OR,LAITON,8,cap=False,lisser=True)
            for i in range(4):
                a=i*tau/4
                pts=[P(r*.72*t*cos(a),v0+r*.72*t*sin(a),dome(r*.72*t*cos(a))+.008) for t in (0,.5,1)]
                m.courbe(pts,.004,OR,LAITON,6)
        elif k%3==1:
            for u in (-w*.29,w*.29):
                m.courbe([P(u,v,dome(u)+.004) for v in (.04,l*.44,l*.86)],.006,OR,LAITON,8,lisser=True)
                for v in (.05,l*.85):m.boule(P(u,v,dome(u)+.006),(.010,.010,.010),OR,LAITON,12,6)
        else:
            for u in (-w*.24,w*.24):
                for v in (.04,l*.94):
                    m.courbe([P(u-.019,v,dome(u)+.006),P(u+.019,v,dome(u)+.006)],.008,OR,LAITON,8)
                for t in range(8):
                    v=.05+t*(l-.10)/8
                    m.face([P(u-.019,v,dome(u)+.005),P(u+.019,v,dome(u)+.005),P(u+.019,v+(l-.10)/8,dome(u)+.005),P(u-.019,v+(l-.10)/8,dome(u)+.005)],OMBRE,ÉTOFFE)
            m.courbe([P(w*.12*cos(j*tau/16),l*.50,dome(w*.12*cos(j*tau/16))+.041*sin(j*tau/16)) for j in range(9)],.012,OR,LAITON,10,lisser=True)
        # Bord intérieur recouvert et petite glace ovale sur un seul type ;
        # la surface est derrière l'axe du couvercle, côté accessible.
        if angle>.5:
            for u in (-w*.433,w*.433):
                m.courbe([P(u,.018,-.003),P(u,l-.018,-.003)],.007,melange(c,1.15),ÉTOFFE,8)
            for v in (.018,l-.018):
                m.courbe([P(-w*.433,v,-.003),P(w*.433,v,-.003)],.007,melange(c,1.15),ÉTOFFE,8)
            if k%3==1:
                contour=[P(w*.26*sin(j*tau/32),l*.50+l*.32*cos(j*tau/32),-.009) for j in range(32)]
                m.face(contour,"b4bfbb",FER)
                m.courbe(contour+[contour[0]],.009,OR,LAITON,8,cap=False,lisser=True)
                m.face([P(-w*.19,l*.33,-.011),P(-w*.11,l*.30,-.011),P(w*.21,l*.63,-.011),P(w*.14,l*.68,-.011)],"c8d3cf",FER)
            else:
                for i in range(4):
                    u=(i-1.5)*w*.18
                    m.courbe([P(u-w*.05,l*.22,-.003),P(u,l*.50,-.006),P(u+w*.05,l*.78,-.003)],.005,LIN,ÉTOFFE,7)
        # Attaches et usure localisée aux angles, filets sur la face de caisse.
        for u in (-w*.43,w*.43):
            m.taille_douce((u,h*.52,l*.507),(.040,h*.70,.013),OR,LAITON,k=1,coupe=.007)
            for y in (h*.24,h*.78):m.disque(u,y,l*.516,.010,OMBRE,FER,10,.004)
        for y in (.040,h-.026):
            m.courbe([(-w*.43,y,l*.509),(0,y,l*.509),(w*.43,y,l*.509)],.0038,melange(c,1.26),ÉTOFFE,6)
        for i in range(9):
            u=(i-4)*w*.092
            for v in (.016,l-.016):
                m.courbe([P(u-.007,v,dome(u)+.003),P(u+.007,v,dome(u)+.003)],.0024,LIN,ÉTOFFE,5)
        for s in (-1,1):
            # Barrel hinge horizontal, screw heads and attachment contact.
            m.fut((s*w*.29-.038,h,-l*.5),(s*w*.29+.038,h,-l*.5),.012,.012,OR,LAITON,12)
            m.taille_douce((s*w*.29,h-.03,-l*.505),(.07,.052,.013),OR,LAITON,k=0,coupe=.007)
            for x in (s*w*.29-.018,s*w*.29+.018):
                m.disque(x,h-.03,-l*.512,.008,NOYER,FER,10,.004)
        m.taille_douce((0,h*.66,l*.507),(.092,.066,.015),OR,LAITON,k=0,coupe=.012)
        m.disque(0,h*.67,l*.520,.019,NOYER,FER,14,.010)
    if angle<.2:
        for s in (-1,1):
            m.courbe([P(s*w*.42,v,dome(s*w*.42)+.003) for v in (.02,l-.02)],.005,OR,LAITON,8)

def planche(m,centre,w,l,t=.080,c=BOISF):
    x,y,z=centre
    for j in range(4):
        zz=z+(j-1.5)*l/4
        m.taille_douce((x,y,zz),(w,t,l/4-.004),melange(c,.95+.05*sin(j*1.9)),BOIS,k=0,coupe=.013)
        for s in (-1,1):m.fut((x+s*w*.42,y+t*.5-.004,zz),(x+s*w*.42,y+t*.5+.002,zz),.013,.013,NOYER,BOIS,10)
def table(m,w,l,y=.89):
    for x in (-w*.43,w*.43):
        for z in (-l*.34,l*.34):
            m.taille_douce((x,y*.46,z),(.15,y*.91,.15),NOYER,BOIS,k=1,coupe=.020)
            m.taille_douce((x,.14,z),(.183,.08,.183),BRUN,BOIS,k=1,coupe=.018)
    planche(m,(0,y,0),w,l,.13)
    for x in (-w*.43,w*.43):
        m.poutre((x,.23,-l*.34),(x,.23,l*.34),.09,BOISF,BOIS)
def presentoir(m):
    # Deux niveaux de vente : écrins de forme/usage différents, creux et articulations visibles.
    table(m,2.50,1.10)
    m.taille_douce((0,.9705,0),(2.28,.031,.91),INDIGO,ÉTOFFE,k=0,coupe=.012)
    for x,k,ang in ((-.77,0,1.18),(0,1,1.32),(.77,2,0)):
        with m.repere(x,.986,0,.12*sin(k)):ecrin(m,.58,.41,.17,k,ang)
    planche(m,(0,.32,0),2.12,.84,.09)
    for x,k in ((-.52,1),(.52,0)):
        with m.repere(x,.365,0,0):ecrin(m,.81,.49,.21,k,0)
def armoire(m):
    for x in (-1.18,1.18):m.taille_douce((x,1.08,0),(.15,2.16,.71),NOYER,BOIS,k=1,coupe=.023)
    m.bloc((0,1.08,-.32),(2.35,2.16,.055),VERT,BOIS)
    for y in (.22,.88,1.51,2.16):planche(m,(0,y,0),2.54,.76,.10)
    for j,y in enumerate((.27,.93,1.56)):
        for i,x in enumerate((-.77,0,.77)):
            with m.repere(x,y,0,.05*(i-1)):ecrin(m,.57,.36,.15,i+j,1.13 if j==2 else .0)
    m.taille_douce((0,2.25,0),(2.63,.13,.81),NOYER,BOIS,k=0,coupe=.024)
def etabli(m):
    table(m,2.65,1.23)
    m.taille_douce((0,.9695,0),(2.40,.029,1.00),LIN,ÉTOFFE,k=0,coupe=.012)
    with m.repere(-.60,.984,-.02,.15):ecrin(m,.78,.48,.21,1,1.19)
    # Outils de finition non fonctionnels, spatule lisse et pierre de polissage.
    for i in range(4):
        x=.30+i*.18
        m.courbe([(x,1.003,.36),(x+.014,1.007,.17),(x+.022,1.008,-.08)],.019,BOISF,BOIS,9,lisser=True)
        m.taille_douce((x+.022,1.012,-.13),(.044,.018,.12),OR,LAITON,k=2,coupe=.006)
    m.taille_douce((.72,1.044,-.32),(.38,.12,.32),BRUN,BOIS,k=0,coupe=.026)
    for j in range(4):
        m.taille_douce((1.02,.9905+j*.013,.06),(.33,.013,.43),VEL[j%3],ÉTOFFE,k=2,coupe=.004)
    planche(m,(0,.33,0),2.29,.90,.09)
    for x in (-.6,.6):m.taille_douce((x,.46,0),(.96,.21,.70),NOYER,BOIS,k=0,coupe=.026)
def comptoir(m):
    m.taille_douce((0,.43,0),(1.90,.84,.80),NOYER,BOIS,k=0,coupe=.035)
    for x in (-.61,0,.61):
        m.taille_douce((x,.43,.415),(.54,.55,.036),VERT,BOIS,k=1,coupe=.019)
        m.disque(x,.43,.438,.032,OR,LAITON,12,.012)
    planche(m,(0,.90,0),2.04,.94,.13)
    with m.repere(-.50,.965,.05,.11):ecrin(m,.63,.40,.17,2,1.2)
    m.taille_douce((.39,.978,.05),(.52,.026,.37),CUIR,BOIS,k=0,coupe=.006)
    for i in range(5):m.taille_douce((.39,.994+i*.007,.05),(.49,.006,.34),CREME,ÉTOFFE,k=0,coupe=.003)
def tiroirs(m):
    for x in (-1.06,1.06):
        m.taille_douce((x,.85,0),(.14,1.70,.73),NOYER,BOIS,k=1,coupe=.022)
    m.bloc((0,.86,-.33),(2.12,1.70,.06),NOYER,BOIS)
    for i in range(4):
        y=.26+i*.37
        for x in (-.54,.54):
            m.taille_douce((x,y,0),(1.00,.31,.64),BOISF,BOIS,k=0,coupe=.026)
            m.taille_douce((x,y,.336),(.94,.27,.030),VEL[i%3],BOIS,k=0,coupe=.017)
            m.courbe([(x-.14,y,.353),(x-.08,y+.02,.385),(x+.08,y+.02,.385),(x+.14,y,.353)],.020,OR,LAITON,8)
    planche(m,(0,1.77,0),2.32,.81,.11)
    for x,k in ((-.62,1),(.62,2)):
        with m.repere(x,1.825,0,0):ecrin(m,.68,.39,.18,k,0)

def coussin(m,x,y,z,w,h,l,c,seed=0):
    # Coussin cousu : section super-elliptique, silhouette gonflée, plis
    # localisés près de la couture, normales continues.
    n=40;nr=10
    def signed(v,e):return (1 if v>=0 else -1)*abs(v)**e
    def pt(i,j):
        t=(i+1)*pi/(nr+1);a=j*tau/n
        rr=sin(t)**.54
        wx=w*.5*signed(sin(a),.58)*rr
        wz=l*.5*signed(cos(a),.58)*rr
        yy=-h*.5*cos(t)+.008*sin(j*.81+seed)*sin(t)**4
        return Vector((x+wx,y+yy,z+wz))
    def normal(i,j):
        du=pt(i,j+1)-pt(i,j-1);dv=pt(min(nr-1,i+1),j)-pt(max(0,i-1),j)
        return du.cross(dv).normalized()
    for i in range(nr-1):
        for j in range(n):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            m.face([pt(*q) for q in ids],c,ÉTOFFE,tons=[melange(c,.98+.025*sin(q[1]*.8+seed+q[0])) for q in ids],normales=[normal(*q) for q in ids])
    m.face([pt(0,j) for j in range(n-1,-1,-1)],c,ÉTOFFE)
    m.face([pt(nr-1,j) for j in range(n)],c,ÉTOFFE)
    m.courbe([pt(nr//2,j) for j in range(n+1)],.005,melange(c,.82),ÉTOFFE,6,cap=False,lisser=True)

def couvre_lit(m):
    # Une nappe souple et non des plaques collées : plis, retombées,
    # surpiqûres peu saillantes. Quatre bords fermés sur l'envers.
    nx=20;nz=22;w=1.64;l=1.68;x0=0;z0=.19
    def pt(i,j):
        u=i/nx;v=j/nz
        x=(u-.5)*w;z=z0+(v-.5)*l
        edge=min(u,1-u,v,1-v)
        drape=.078*max(0,1-edge/.12)**2
        y=.735-drape + .011*sin(7*pi*u+.35*sin(5*pi*v))*sin(pi*v)*sin(pi*u)
        y+=.008*sin(12*pi*v+.6*u)*sin(pi*u)*sin(pi*v)
        return Vector((x,y,z))
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            poly=[pt(*a) for a in ids]
            if (poly[1]-poly[0]).cross(poly[2]-poly[0]).y<0:poly.reverse()
            m.face(poly,INDIGO,ÉTOFFE)
    contour=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i in range(len(contour)):
        a,b=pt(*contour[i]),pt(*contour[(i+1)%len(contour)])
        m.face([a,b,b-Vector((0,.026,0)),a-Vector((0,.026,0))],INDIGO,ÉTOFFE)
    for i in (3,7,11,15,18):
        pts=[pt(i,j)+Vector((0,.003,0)) for j in range(1,nz)]
        m.courbe(pts,.0035,melange(INDIGO,1.15),ÉTOFFE,5,lisser=True)
    for j in (3,7,11,15,19):
        pts=[pt(i,j)+Vector((0,.003,0)) for i in range(1,nx)]
        m.courbe(pts,.0035,melange(INDIGO,1.15),ÉTOFFE,5,lisser=True)


def lit(m):
    for x in (-.79,.79):
        for z in (-1.07,1.07):
            m.taille_douce((x,.32,z),(.14,.64,.14),NOYER,BOIS,k=1,coupe=.022)
            m.taille_douce((x,.065,z),(.18,.11,.18),OMBRE,BOIS,k=1,coupe=.020)
            m.boule((x,.68,z),(.088,.064,.088),BOISF,BOIS,20,10)
    planche(m,(0,.33,0),1.69,2.14,.12)
    m.taille_douce((0,.51,0),(1.59,.22,2.07),CREME,ÉTOFFE,k=2,coupe=.057)
    couvre_lit(m)
    for i,x in enumerate((-.35,.35)):coussin(m,x,.69,-.65,.64,.18,.41,LIN,i)
    for x in (-.80,.80):
        m.taille_douce((x,1.03,-1.08),(.17,.61,.18),NOYER,BOIS,k=1,coupe=.024)
        m.boule((x,1.36,-1.08),(.12,.10,.12),BOISF,BOIS,22,10)
    m.taille_douce((0,1.30,-1.08),(1.60,.14,.18),NOYER,BOIS,k=0,coupe=.024)
    for x in (-.52,0,.52):
        m.taille_douce((x,1.01,-1.08),(.44,.49,.10),BOISF,BOIS,k=1,coupe=.025)
        with m.repere(x,.77,-1.014,0):
            m.bloc((0,.22,0),(.31,.38,.026),VERT,BOIS)
            for s in (-1,1):m.disque(s*.13,.09,.028,.018,OR,LAITON,12,.009)
def chevet(m):
    for x in (-.32,.32):
        for z in (-.25,.25):m.taille_douce((x,.31,z),(.10,.59,.10),NOYER,BOIS,k=1,coupe=.015)
    m.taille_douce((0,.49,0),(.71,.32,.61),NOYER,BOIS,k=0,coupe=.024)
    m.taille_douce((0,.49,.32),(.62,.25,.037),VERT,BOIS,k=0,coupe=.018)
    m.courbe([(-.11,.47,.35),(0,.48,.38),(.11,.47,.35)],.016,OR,LAITON,8)
    planche(m,(0,.70,0),.78,.68,.09)
    with m.repere(-.15,.745,-.10,.10):ecrin(m,.32,.23,.12,2,0)
    m.fut((.20,.745,-.05),(.20,.87,-.05),.063,.045,NOYER,BOIS,16)
    m.fut((.20,.87,-.05),(.20,1.10,-.05),.092,.075,CREME,VITRE,24)
def banc_repas(m):
    table(m,1.40,.89,.84)
    m.taille_douce((0,.92,0),(1.23,.020,.31),LIN,ÉTOFFE,k=0,coupe=.009)
    for x in (-.42,.42):
        m.fut((x,.935,.10),(x,.974,.10),.137,.142,CREME,GRÈS,24)
        m.fut((x,.939,-.20),(x,1.14,-.20),.073,.092,VERT,GRÈS,18)
        for dx in (-.17,.17):
            for dz in (-.17,.17):m.taille_douce((x+dx,.23,.69+dz),(.068,.43,.068),NOYER,BOIS,k=1,coupe=.013)
        coussin(m,x,.47,.69,.45,.13,.42,CUIR,1)
        for dx in (-.18,.18):m.poutre((x+dx,.49,.84),(x+dx,.88,.84),.065,BOISF,BOIS)
        m.taille_douce((x,.87,.84),(.46,.13,.085),NOYER,BOIS,k=0,coupe=.021)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),VERT,ÉTOFFE,k=0,coupe=.016)
    for s in (-1,1):
        m.bloc((x+s*w*.42,y+.034,z),(.032,.006,l*.85),OR,ÉTOFFE)
    for i in range(8):
        zz=z+(i-3.5)*l*.10
        m.courbe([(x-w*.22,y+.037,zz),(x,y+.040,zz+.05),(x+w*.22,y+.037,zz)],.008,LIN,ÉTOFFE,6)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieGaine(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def panneau_gaines(m):
    # Nuancier fixé au flanc de la volée : matières en bandes plissées,
    # échantillons de cuir et rangée de boucles, pas de simple tableau vide.
    m.taille_douce((0,.35,0),(1.24,.70,.065),NOYER,BOIS,k=0,coupe=.019)
    for x in (-.43,.43):m.bloc((x,.26,-.055),(.12,.17,.045),NOYER,BOIS)
    for x in (-.54,.54):
        for y in (.075,.625):m.disque(x,y,.039,.028,OR,LAITON,14,.014)
    for i,x in enumerate((-.42,-.14,.14,.42)):
        c=VEL[i%3]
        pts=[(x-.104,.54,.041),(x+.104,.54,.041),(x+.104,.18,.061),(x-.104,.18,.061)]
        m.face(pts,c,ÉTOFFE)
        for k in range(6):
            yy=.22+k*.052
            m.courbe([(x-.086,yy,.061),(x+.086,yy,.061)],.0035,LIN,ÉTOFFE,5)
        m.poutre((x-.095,.56,.052),(x+.095,.56,.052),.025,OR,LAITON)
def panneau_attaches(m):
    m.taille_douce((0,.34,0),(1.25,.68,.069),BOISF,BOIS,k=0,coupe=.018)
    for x in (-.43,.43):m.bloc((x,.26,-.055),(.12,.17,.045),NOYER,BOIS)
    for j,x in enumerate((-.41,0,.41)):
        m.taille_douce((x,.31,.043),(.32,.43,.032),VEL[j],ÉTOFFE,k=1,coupe=.015)
        m.courbe([(x-.11,.47,.072),(x-.11,.17,.072),(x+.11,.17,.072),(x+.11,.47,.072),(x-.11,.47,.072)],.013,OR,LAITON,8,cap=False,lisser=True)
        for s in (-1,1):
            m.disque(x+s*.11,.32,.081,.017,NOYER,FER,10,.006)
def construire():
    d=Interieur(ID,"Gainerie des écrins de velours","Logette L0003, porte de la gainerie",SEUIL,DEHORS,ambiance="boutique",recul=1.58)
    d.plan.update(superpose=True,court="Écrins",largeur_entree=1.47,largeur_sortie=1.47,portee=3.0,accueil=1.40,eclairage={"fond":"b7bdc2","ambiant":"e2d5bf","energie":.29,"brume":"c1bdb7","densite":.002,"lueur":.32})
    sx,sy,sz=1.390236282,1.047899961,1.328451475
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"d9c2ad",.86),(1,H,U-.19,"d4c7b9",.71)):
        for cote in range(4):
            cols=(-3.007,0,3.007) if cote%2==0 else (-1.566,1.566)
            baies=[]
            for i,u in enumerate(cols):
                if cote==0 and niveau==0 and i==2:continue
                xx=-u*(sx if cote%2==0 else sz);wy=2.013*sy if niveau==0 else (2.31+3.287)*sy-H
                typ="depoli" if (niveau+5+cote+i)%3 else "clos"
                baies.append(BaieGaine(xx,1.235*(sx if cote%2==0 else sz),wy,1.59*sy,typ,f"Gaine{niveau}{int(cote%2)}"+typ.title(),BRUN))
            if cote==0 and niveau==0:baies.append(huis(CX,2.566376176,3.014808189,ferme=True,modele="Gainerie",couleur=BRUN))
            ox,oz,largeur,a=((CX,R,W-.24,pi),(X1,(R+F)/2,D-.43,pi/2),(CX,F,W-.24,0),(X0,(R+F)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=a,baies=baies,ton=col,bois=NOYER,lambris=lambris,ep=.18)
    sol(d,X0,X1,F,R,mat=GRÈS,teintes=("b3a68f","ada38f","c3ae99","a9a797"),module=(.64,.59),joindre=.009)
    # Trémie décalée dans le repère du seuil, sans centrer artificiellement une maison
    # dont la porte est à +4.18044m. Les mêmes fonctions de charpente sont réutilisées.
    A=-8.82;B=-1.24;ZS=-6.66;E=.78
    surfaces=((X0,X1,F,ZS-E),(X0,A,ZS-E,ZS+E),(B,X1,ZS-E,ZS+E),(X0,X1,ZS+E,R))
    for xa,xb,za,zb in surfaces:
        sol(d,xa,xb,za,zb,y=H,teintes=("a58d70","b49a7e","b6a387","967b60"),module=(2.891,.278))
        poutres(d,xa,xb,za,zb,H-.282,fermer=False,portee=1.644,aisseliers=False)
    escalier(d,A,B,ZS,2*E,H,bas=0,ouvert=False,retour=0,couleur=BOISF)
    poutres(d,X0,X1,F,R,H+U-.152,portee=1.783,aisseliers=False)
    for k in (.197,.712):
        x=A+(B-A)*k;y=k*H
        d.serie("AppliqueEscalier",(x,2.273+y,F+.131),0,applique)
        d.lumiere((x,2.114+y,F+.896),"ffd193",4.213,1.951,.71)
    d.repere("Escalier",A-.936,ZS,0);d.repere("Palier",B+.966,ZS,H)
    d.vue("montee",(A-.936,1.67,ZS),(B,H+.707,ZS),62)
    d.vue("descente",(B+.966,H+1.67,ZS),(A,1.097,ZS),62,1)
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("PresentoirEcrins",(-3.30,0,-2.62),0,presentoir,(2.55,1.64,1.15),("Écrins",-3.30,-1.26))
    meuble("ArmoireEcrins",(-9.13,0,-3.15),-pi/2,armoire,(2.67,2.34,.85),("Modèles",-8.22,-3.15))
    meuble("EtabliGainerie",(-6.40,0,-3.74),0,etabli,(2.70,1.68,1.28),("Gainerie",-6.40,-2.35))
    meuble("ComptoirGainerie",(-.15,0,-3.43),0,comptoir,(2.09,1.55,.98),("Commande",-.15,-2.22))
    meuble("TiroirsGainerie",(-6.49,0,-.96),pi,tiroirs,(2.36,2.09,.86),("Peausseries",-6.49,-2.10))
    d.serie("PanneauGaines",(-5.20,.72,-5.80),0,panneau_gaines)
    d.serie("PanneauAttaches",(-3.25,1.50,-5.80),0,panneau_attaches)
    tapis(d.lot("TapisVente"),0,0,-1.42,1.63,1.63)
    meuble("LitGainerie",(-8.04,H,-3.67),0,lit,(1.86,1.49,2.30),("Logis",-6.57,-3.67))
    meuble("ChevetGainerie",(-9.47,H,-5.04),0,chevet,(.83,1.15,.72),("Chevet",-9.47,-3.89))
    meuble("TiroirsGainerie",(-5.65,H,-1.12),pi,tiroirs,(2.36,2.09,.86),("Linges",-5.65,-2.31))
    meuble("EtabliGainerie",(-3.72,H,-3.75),0,etabli,(2.70,1.68,1.28),("Finition",-3.72,-2.45))
    meuble("BancRepasGainerie",(.10,H,-3.30),0,banc_repas,(1.45,1.25,1.80),("Repas",.10,-1.85))
    meuble("ComptoirGainerie",(-1.85,H,-.97),pi,comptoir,(2.09,1.55,.98),("Carnet",-1.85,-2.13))
    tapis(d.lot("TapisHaut"),-6.57,H,-3.67,1.20,2.25)
    for y,ceil,poses in ((0,H-.26,((-3.30,-2.62,1.50),(-8.22,-3.15,1.30),(-6.40,-3.74,1.50),(-.15,-3.43,1.42),(-6.49,-.96,1.19))),(H,H+U-.25,((-7.70,-3.67,1.20),(-5.65,-1.12,1.22),(-3.72,-3.75,1.54),(.10,-3.30,1.35),(-1.85,-.97,1.18)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("arrivee",(0,1.67,-1.4),(-3.30,1.21,-2.62),65,0),("ecrins",(-3.30,1.67,-1.26),(-3.30,1.18,-2.62),60,0),("modeles",(-8.10,1.67,-3.15),(-9.13,1.36,-3.15),61,0),("gainerie",(-6.40,1.67,-2.35),(-7.00,1.19,-3.76),60,0),("commande",(-.15,1.67,-2.22),(-.65,1.20,-3.38),61,0),("peausseries",(-6.49,1.67,-2.10),(-6.49,1.44,-.96),61,0),("logis",(-6.57,H+1.67,-3.67),(-8.04,H+.79,-3.67),61,1),("chevet",(-9.47,H+1.67,-3.89),(-9.47,H+.86,-5.04),61,1),("linges",(-5.65,H+1.67,-2.31),(-5.65,H+1.33,-1.12),61,1),("finition",(-3.72,H+1.67,-2.45),(-4.32,H+1.19,-3.76),61,1),("repas",(.10,H+1.67,-1.85),(.10,H+1.01,-3.30),61,1),("carnet",(-1.85,H+1.67,-2.13),(-1.35,H+1.20,-1.02),60,1),("coffret_detail",(-3.30,1.67,-1.26),(-4.07,1.21,-2.62),38,0),("outil_detail",(-6.40,1.67,-2.35),(-5.82,1.09,-3.61),40,0),("finition_detail",(-3.72,H+1.67,-2.45),(-4.32,H+1.20,-3.76),39,1),("chevet_detail",(-9.47,H+1.67,-3.89),(-9.62,H+.90,-5.14),40,1)):d.vue(nom,pos,target,fov,level)
    d.vue("contrechamp",(-5.62,1.67,-5.10),(-1.5,1.20,-2.62),72,0)
    d.vue("echantillons",(-5.20,1.67,-4.88),(-5.20,1.07,-5.8),52,0)
    d.vue("logis_general",(-5.50,H+1.67,-2.20),(-8.04,H+.98,-3.67),72,1)
    d.plan["parcours"]=[[0,-2.22],[-3.30,-1.26],[-6.40,-2.35],[-8.22,-2.35],[-8.22,-3.15],[-8.22,-4.98],[-9.756,-4.98],[-9.756,-6.66],[-8.82,-6.66],[-1.24,-6.66,H],[-.274,-6.66,H],[-.274,-4.70,H],[1.30,-4.70,H],[1.30,-1.85,H],[.10,-1.85,H],[-.98,-1.85,H],[-1.85,-2.13,H],[-3.72,-2.45,H],[-5.65,-2.31,H],[-6.57,-2.31,H],[-6.57,-3.67,H],[-6.57,-1.96,H],[-9.47,-1.96,H],[-9.47,-3.89,H],[-9.47,-1.96,H],[-6.57,-1.96,H],[-6.57,-5.16,H],[-.274,-5.16,H],[-.274,-6.66,H],[-1.24,-6.66,H],[-8.82,-6.66],[-9.756,-6.66],[-9.756,-4.98],[-7.67,-4.98],[-6.40,-5.16],[-3.30,-5.16],[-.15,-5.16],[1.37,-5.16],[1.37,-2.22],[-.15,-2.22],[0,-1.40]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(-4.18,4.7,4.9),10.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
