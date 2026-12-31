"""E00433 - Dinanderie des reflets rouges. Invention non canonique.
Cuivre martelé, vaisselle et luminaires, atelier et logis sur trois niveaux.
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
CLE="e00433";SCENE="E00433";ID=100433
H=4.037064785;U=3.354333818;T=H+U;B=7.37;F=-11.94;R=-.19
SEUIL=(2863.871994019,1368.576178284);DEHORS=(-.549606176,-.835423875)
NOYER="4b3b32";BOISF="806347";BRUN="826045";CUIR="654038";CUIV="b66c43";OR="c99d5c";OMBRE="805138";PATINE="65766b";LIN="d3c5a5";INDIGO="455866";FERF="3c4548";CREME="e5d7b8";VERT="608075";NOIR=NOYER;PRUNE=CUIR;ROSE="946853";BLEU=INDIGO
# Métal repoussé : coupe réelle à épaisseur conservée, variation des normales
# par petites bosses/creux, patine limitée aux creux et aux zones de contact.
# Variante témoin sans relief ni patine pour comparaison A/B sur même gabarit.
def marteler(m,w=.34,h=.53,k=0,detail=True):
    # w rayon maximal, h hauteur totale. Haut de la cruche déformé seulement
    # sur l'axe +Z (bec), corps et pied restent de révolution.
    if not (.08<=w<=.40 and .08<=h<=.70):raise ValueError("gabarit vaisselle")
    profil=[(.015,.47),(.036,.58),(.075,.59),(.11,.70),(.17,.855),(.25,.95),(.36,1),(.48,.98),(.59,.87),(.69,.67),(.77,.51),(.90,.53),(.96,.62),(.985,.66),(1,.65)]
    if k==1:profil=[(.015,.47),(.055,.54),(.14,.66),(.28,.80),(.44,.90),(.64,.97),(.80,1),(.94,.99),(.98,1),(1,.985)]
    elif k==2:profil=[(.015,.57),(.045,.65),(.12,.67),(.28,.88),(.42,.91),(.57,.84),(.68,.78),(.80,.86),(.94,.89),(.98,.87),(1,.86)]
    n=48 if detail else 24
    # Refine curve: actual micro-relief spacing 15–36 mm, not uniform faceting.
    rings=[]
    for j in range(len(profil)-1):
        ya,ra=profil[j];yb,rb=profil[j+1]
        sub=max(1,round((yb-ya)*h/.027))
        for t in range(sub):
            f=t/sub;rings.append((ya+(yb-ya)*f,ra+(rb-ra)*f))
    rings.append(profil[-1])
    ep=min(.008,w*.045)
    def pt(i,j,inside=False):
        y,r=rings[i];a=j*tau/n
        # Relief amplitude <=1.4mm; lip and bottom kept exact.
        d=(.0009*sin(j*2.7+i*2.3)+.0005*cos(j*4.9-i*1.1))*sin(pi*y) if detail else 0
        beak=.19*w*max(0,cos(a))**12*max(0,(y-.91)/.09) if k==0 else 0
        rr=w*r+d+beak-(ep if inside else 0)
        yy=h*y + (.035*h*max(0,cos(a))**12*max(0,(y-.91)/.09) if k==0 else 0)
        return (rr*sin(a),yy,rr*cos(a))
    def normale(i,j,inside):
        du=Vector(pt(i,j+1,inside))-Vector(pt(i,j-1,inside))
        dv=Vector(pt(min(len(rings)-1,i+1),j,inside))-Vector(pt(max(0,i-1),j,inside))
        v=du.cross(dv).normalized()
        return -v if inside else v
    def tonalite(i,j,inside):
        y=rings[i][0];a=j*tau/n
        if not detail:return rgb(OMBRE if inside else CUIV)
        # Continuous vertex color gradients: no cell-sized painted squares.
        pat=.55*exp(-((y-.075)/.093)**2)*(max(0,sin(a*2.7+.8))**3)
        pat+=.32*exp(-((y-.48)/.12)**2)*exp(-((a-2.12)/.40)**2)
        b=rgb(OMBRE if inside else CUIV);t=rgb(PATINE)
        shade=.98+.023*sin(i*1.83+j*1.29)
        return tuple(shade*((1-pat)*u+pat*v) for u,v in zip(b,t))
    for inside in (False,True):
        low=2 if inside else 0
        for i in range(low,len(rings)-1):
            for j in range(n):
                poly=[pt(i,j,inside),pt(i,j+1,inside),pt(i+1,j+1,inside),pt(i+1,j,inside)]
                ns=[normale(i,j,inside),normale(i,j+1,inside),normale(i+1,j+1,inside),normale(i+1,j,inside)]
                cs=[tonalite(i,j,inside),tonalite(i,j+1,inside),tonalite(i+1,j+1,inside),tonalite(i+1,j,inside)]
                m.face(poly[::-1] if inside else poly,CUIV,CUIVRE,tons=cs[::-1] if inside else cs,normales=(ns[::-1] if inside else ns) if detail else None)
    for j in range(n):
        m.face([pt(len(rings)-1,j),pt(len(rings)-1,j+1),pt(len(rings)-1,j+1,True),pt(len(rings)-1,j,True)],OR,LAITON)
    m.face([pt(0,j) for j in range(n-1,-1,-1)],OMBRE,CUIVRE)
    m.face([pt(2,j,True) for j in range(n)],OMBRE,CUIVRE)
    # Rolled base ring and gently raised fillet.
    tour(m,(0,0,0),[(h*.033,w*.58),(h*.045,w*.62),(h*.06,w*.62),(h*.076,w*.59)],OMBRE,CUIVRE,40)
    if k==0:
        pts=[(0,h*(.42+.41*sin(t*pi/16)),-w*(.76+.55*cos(t*pi/16))) for t in range(17)]
        # Arched handle starts and ends on the body; deliberately visible joins.
        pts=[(0,h*.79,-w*.53),(0,h*.82,-w*.79),(0,h*.76,-w*1.08),(0,h*.62,-w*1.16),(0,h*.48,-w*1.05),(0,h*.37,-w*.94)]
        if detail:
            cs=[Vector(v) for v in pts];dense=[]
            for i in range(len(cs)-1):
                q0,q1,q2,q3=cs[max(0,i-1)],cs[i],cs[i+1],cs[min(len(cs)-1,i+2)]
                for j in range(5):
                    t=j/5
                    dense.append(tuple(.5*((2*q1)+(-q0+q2)*t+(2*q0-5*q1+4*q2-q3)*t*t+(-q0+3*q1-3*q2+q3)*t*t*t)))
            pts=dense+[tuple(cs[-1])]
        m.courbe(pts,.022 if w>.19 else .013,OMBRE,CUIVRE,10,lisser=True)
        for y,z in ((h*.79,-w*.53),(h*.37,-w*.94)):
            m.boule((-.021,y,z),(.018,.012,.008),OR,LAITON,10,5);m.boule((.021,y,z),(.018,.012,.008),OR,LAITON,10,5)
    elif k==1 and detail:
        for u,rr in ((.64,.971),(.80,1.001)):
            tour(m,(0,0,0),[(h*u-.004,w*rr),(h*u,w*rr+.003),(h*u+.004,w*rr)],OMBRE,CUIVRE,48,doux=.5)
    elif k==2:
        for s in (-1,1):
            pts=[(s*w*.86,h*.77,0),(s*w*1.20,h*.86,0),(s*w*1.25,h*.68,0),(s*w*.81,h*.56,0)]
            m.courbe(pts,.016,OMBRE,CUIVRE,10,lisser=True)
            for y,r in ((h*.77,.86),(h*.56,.81)):
                m.boule((s*w*r,y,0),(.014,.019,.018),OR,LAITON,10,5)

def lampe(m,r=.22,h=.55,k=0):
    # Lanterne ajourée à 12 panneaux : les vides sont géométriques.
    tour(m,(0,0,0),[(.014,r*.62),(.034,r*.88),(.057,r),(.092,r),(.112,r*.92)],OMBRE,CUIVRE,36,boucher=True)
    for j in range(12):
        a=j*tau/12; b=a+tau/12
        def p(a,y,s=1):return (s*r*sin(a),y,s*r*cos(a))
        # Angles épaissis, bandeaux pleins, losange ajouré.
        c=(a+b)*.5
        lo=h*.24;hi=h*.71
        for low,high in ((.105,lo),(hi,h*.81)):
            for fac in (1,.967):
                q=[p(a,low,fac),p(b,low,fac),p(b,high,fac),p(a,high,fac)]
                m.face(q if fac==1 else q[::-1],CUIV if fac==1 else OMBRE,CUIVRE)
            for yy in (low,high):
                m.face([p(a,yy),p(b,yy),p(b,yy,.967),p(a,yy,.967)],OR,LAITON)
        m.poutre(p(a,.109),p(a,h*.82),.019,OMBRE,CUIVRE)
        m.courbe([p(a,lo),p(c,h*.47),p(b,lo)],.010,OR,LAITON,6)
        m.courbe([p(a,hi),p(c,h*.47),p(b,hi)],.010,OR,LAITON,6)
    tour(m,(0,0,0),[(h*.82,r),(h*.86,r*.99),(h*.90,r*.85),(h*.97,r*.39),(h,r*.22)],OMBRE,CUIVRE,36,boucher=True)
    m.courbe([(r*.19*sin(a*pi/12),h+.06*sin(a*pi/12),r*.19*cos(a*pi/12)) for a in range(13)],.013,OR,LAITON,8)
    # Non interactive opaque glass/light indication within pierced shade.
    m.fut((0,.112,0),(0,h*.76,0),r*.53,r*.53,"edbf77",VITRE,24)

CONTACTS=[]
def pose_sur(m,x,y,z,a,f,args,appui,plafond=None):
    """Aligner la face du pied généré sur le haut mesuré du support.
    y est la pose ancienne, conservée pour chiffrer avant/après. La
    translation verticale ne modifie ni empreinte xz, ni normales, ni pose
    du meuble, ni collision. Un rayon haut trop serré échoue explicitement.
    """
    debut=len(m.sommets)
    with m.repere(x,y,z,a):f(m,*args)
    coords=m.sommets[debut:]
    assert coords,"objet vide"
    bas=min(q[2] for q in coords);haut=max(q[2] for q in coords)
    delta=appui-bas
    for i in range(debut,len(m.sommets)):
        q=m.sommets[i]
        m.sommets[i]=(q[0],q[1],q[2]+delta)
    nouveau=min(q[2] for q in m.sommets[debut:])
    nouveau_haut=max(q[2] for q in m.sommets[debut:])
    if abs(nouveau-appui)>1e-6:raise ValueError("appui")
    marge=plafond-nouveau_haut if plafond is not None else None
    if marge is not None and marge<.015:raise ValueError(f"{m.nom} {f.__name__} marge rayon {marge:.5f}")
    CONTACTS.append(dict(mesh=m.nom,objet=f.__name__,x=x,z=z,appui=appui,gap_avant=bas-appui,gap_apres=nouveau-appui,haut=nouveau_haut,jeu_superieur=marge))
def planche(m,centre,w,l,t=.08,c=BOISF):
    x,y,z=centre
    for j in range(5):
        zz=z+(j-2)*l/5
        m.taille_douce((x,y,zz),(w,t,l/5-.004),melange(c,.94+.08*sin(j*1.9)),BOIS,k=0,coupe=.012)
        for s in (-1,1):
            m.fut((x+s*(w*.42),y+t*.5-.004,zz),(x+s*(w*.42),y+t*.5+.002,zz),.014,.014,NOYER,BOIS,10)

def table_vitrine(m):
    # Three distinct products share furniture, not identical geometry.
    for x in (-1.24,1.24):
        for z in (-.43,.43):
            m.taille_douce((x,.45,z),(.15,.87,.15),NOYER,BOIS,coupe=.018)
            m.taille_douce((x,.16,z),(.19,.10,.19),OMBRE,BOIS,coupe=.014)
    planche(m,(0,.92,0),2.82,1.20,.12)
    planche(m,(0,.31,0),2.42,.90,.09)
    m.taille_douce((0,.994,0),(2.58,.025,1.03),INDIGO,ÉTOFFE,coupe=.012)
    pose_sur(m,-.83,1.02,0,.20,marteler,(.28,.59,0),1.0065)
    pose_sur(m,.03,1.02,.04,.05,marteler,(.32,.25,1),1.0065)
    pose_sur(m,.91,1.02,-.04,-.10,lampe,(.24,.63),1.0065)
    pose_sur(m,-.65,.365,0,0,marteler,(.30,.23,1),.355,.86)
    pose_sur(m,.62,.365,0,.15,marteler,(.27,.39,2),.355,.86)

def buffet(m):
    for x in (-1.42,1.42):
        m.taille_douce((x,1.18,0),(.17,2.36,.79),NOYER,BOIS,coupe=.03)
        m.taille_douce((x,2.26,.16),(.23,.18,.84),BOISF,BOIS,coupe=.019)
    m.bloc((0,1.19,-.36),(2.89,2.35,.055),VERT,BOIS)
    for y in (.22,.94,1.65,2.31):planche(m,(0,y,0),3.03,.82,.10)
    for i,x in enumerate((-.98,0,.98)):
        pose_sur(m,x,.28,.01,.35*i,marteler,(.26,.38,2),.27,.89)
        pose_sur(m,x,1.00,0,.2*i,marteler,(.29,.22,1),.99,1.60)
        pose_sur(m,x,1.71,.03,.35*i,lampe,((.21,.19,.23)[i],(.45,.475,.42)[i],i),1.70,2.26)
    m.taille_douce((0,2.40,0),(3.10,.13,.86),NOYER,BOIS,coupe=.025)

def maillet(m,x,y,z,a=0):
    with m.repere(x,y,z,a):
        pts=[(0,.035,-.32),(.008,.04,-.23),(.011,.041,-.13),(.006,.041,-.04),(0,.045,.09)]
        m.courbe(pts,[.037,.033,.027,.027,.029],BOISF,BOIS,14,lisser=True)
        for k in range(3):
            m.fut((.008,.04,-.30+k*.022),(.008,.04,-.293+k*.022),.038-.002*k,.038-.002*k,NOYER,BOIS,12)
        m.taille_douce((0,.091,.115),(.25,.15,.166),OMBRE,BOIS,k=0,coupe=.035)
        for i in (-1,1):
            m.taille_douce((i*.112,.091,.115),(.052,.13,.151),FERF,FER,k=0,coupe=.018)
            m.taille_douce((i*.137,.091,.115),(.014,.093,.122),"877c67",FER,k=0,coupe=.012)
            for z in (.063,.165):m.disque(i*.100,.114,z,.015,OR,LAITON,10,.008)
        m.fut((0,.165,.115),(0,.174,.115),.030,.029,OR,LAITON,16)

def echantillons_mur(m):
    # Présentation de reliefs et deux petits outils suspendus : planche
    # verticale originale, assemblages et attaches visibles, sans pouvoir.
    m.taille_douce((0,.57,0),(1.86,1.14,.085),NOYER,BOIS,k=0,coupe=.027)
    for x in (-.63,.63):
        m.taille_douce((x,.40,-.148),(.09,.17,.216),NOYER,BOIS,k=2,coupe=.012)
    for x in (-.86,.86):
        for y in (.08,1.06):m.disque(x,y,.049,.036,OR,LAITON,14,.019)
    for x,r in ((-.52,.25),(.13,.28)):
        tour(m,(x,.63,.055),[(.004,r*.86),(.017,r),(.028,r*.975),(.044,r*.75),(.055,r*.20)],CUIV,CUIVRE,44,frontal=True,boucher=True,nuance=.025)
        for j in range(10):
            a=j*tau/10
            m.boule((x+r*.62*cos(a),.63+r*.62*sin(a),.102),(.026,.026,.008),OR,LAITON,10,5)
        m.disque(x,.63,.106,.067,OMBRE,CUIVRE,24,.024)
    for i,x in enumerate((.59,.77)):
        m.courbe([(x,1.04,.061),(x,.91,.095),(x,.80,.095)],.016,OR,LAITON,8)
        m.courbe([(x,.81,.106),(x,.47,.105),(x,.28,.105)],.024,BOISF,BOIS,10)
        m.taille_douce((x,.26,.105),(.13,.15,.057),FERF,FER,k=1,coupe=.016)
def etabli(m):
    for x in (-1.33,1.33):
        for z in (-.46,.46):m.taille_douce((x,.42,z),(.19,.82,.18),NOYER,BOIS,coupe=.021)
    planche(m,(0,.89,0),3.04,1.31,.15)
    for x in (-1.33,1.33):
        m.poutre((x,.20,-.44),(x,.66,.42),.11,BOISF,BOIS)
    # Marteau sur cale cintrée, ébauche formée, repoussé et coupons.
    m.taille_douce((-.72,1.05,-.10),(.62,.16,.50),NOYER,BOIS,coupe=.044)
    pose_sur(m,-.72,1.13,-.10,.0,marteler,(.26,.20,1),1.13)
    maillet(m,-1.12,.97,.32,.85);maillet(m,-.25,.97,.30,-.9)
    pose_sur(m,.37,.97,.04,.35,marteler,(.20,.38,0),.965)
    for j in range(3):
        m.taille_douce((1.03,.98+j*.012,-.11),(.46,.011,.52),melange(CUIV,.87+.08*j),CUIVRE,coupe=.008)
    # Petits copeaux/ébauches de métal déposés sur la droite de l'établi.
    for j in range(4):
        x=.55+j*.12;zz=.39+.035*sin(j)
        m.face([(x,.970,zz),(x+.11,.972,zz-.025),(x+.105,.981,zz+.012),(x+.018,.974,zz+.050)],melange(CUIV,.88+.04*j),CUIVRE)
    planche(m,(0,.29,0),2.62,.92,.11)
    for x in (-.76,.64):
        m.taille_douce((x,.45,0),(.93,.22,.71),NOYER,BOIS,coupe=.03)
        for s in (-1,1):m.bloc((x+s*.33,.56,0),(.04,.021,.67),OR,LAITON)

def rangement(m):
    for x in (-1.42,1.42):
        m.taille_douce((x,1.02,0),(.18,2.04,.78),NOYER,BOIS,coupe=.025)
    m.bloc((0,1.02,-.34),(2.88,2.03,.055),NOYER,BOIS)
    for y in (.21,.95,1.99):planche(m,(0,y,0),3.02,.81,.11)
    for i,x in enumerate((-.92,0,.92)):
        m.taille_douce((x,.55,0),(.82,.56,.67),BOISF,BOIS,coupe=.029)
        m.taille_douce((x,.55,.346),(.73,.45,.039),VERT,BOIS,coupe=.019)
        m.poutre((x-.13,.56,.38),(x+.13,.56,.38),.035,OR,LAITON)
        for j in range(3):m.taille_douce((x,1.0255+j*.041,0),(.78,.041,.65),melange(CUIV,.80+.10*j),CUIVRE,coupe=.007)
        pose_sur(m,x,1.22,0,.10*i,marteler,((.23,.25,.20)[i],(.39,.24,.46)[i],(2,1,0)[i]),1.128,1.94)

def comptoir(m):
    m.taille_douce((0,.45,0),(2.38,.88,.86),NOYER,BOIS,coupe=.053)
    for x in (-.77,0,.77):
        m.taille_douce((x,.45,.449),(.68,.65,.046),INDIGO,BOIS,coupe=.024)
        for k in (-1,1):m.poutre((x+k*.22,.20,.485),(x+k*.22,.70,.485),.029,OR,LAITON)
        m.disque(x,.46,.484,.038,OR,LAITON,14,.019)
    planche(m,(0,.97,0),2.52,1.04,.13)
    pose_sur(m,-.64,1.04,.12,.19,marteler,(.19,.26,2),1.035)
    pose_sur(m,.52,1.04,-.04,.03,lampe,(.18,.52),1.035)
    # Grand carnet à onglets, porte-plumes.
    m.taille_douce((-.19,1.057,.05),(.39,.025,.32),CUIR,BOIS,coupe=.009)
    for j in range(5):m.taille_douce((-.19,1.075+j*.007,.05),(.365,.006,.298),CREME,ÉTOFFE,coupe=.002)
    m.poutre((-.37,1.12,-.08),(-.39,1.14,.19),.012,NOYER,BOIS)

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
    nx=20;nz=22;w=1.76;l=1.62;x0=0;z0=.19
    def pt(i,j):
        u=i/nx;v=j/nz
        x=(u-.5)*w;z=z0+(v-.5)*l
        edge=min(u,1-u,v,1-v)
        drape=.145*max(0,1-edge/.12)**2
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
    for x in (-.77,.77):
        for z in (-1.09,1.09):
            m.taille_douce((x,.34,z),(.14,.66,.14),NOYER,BOIS,coupe=.024)
            m.boule((x,.71,z),(.09,.078,.09),BOISF,BOIS,14,7)
    planche(m,(0,.34,0),1.68,2.16,.13)
    m.taille_douce((0,.51,0),(1.58,.22,2.06),CREME,ÉTOFFE,coupe=.07)
    couvre_lit(m)
    for k,x in enumerate((-.35,.35)):coussin(m,x,.69,-.65,.64,.18,.41,LIN,k)
    m.taille_douce((0,.93,-1.03),(1.69,.67,.13),NOYER,BOIS,coupe=.041)
    for x in (-.48,0,.48):
        m.taille_douce((x,.91,-.948),(.37,.45,.04),BOISF,BOIS,coupe=.025)
        m.disque(x,.95,-.918,.07,OR,LAITON,20,.02)
def chevet(m):
    for x in (-.32,.32):
        for z in (-.25,.25):m.taille_douce((x,.31,z),(.10,.59,.10),NOYER,BOIS,coupe=.015)
    m.taille_douce((0,.49,0),(.71,.32,.61),NOYER,BOIS,coupe=.024)
    m.taille_douce((0,.49,.32),(.62,.25,.037),VERT,BOIS,coupe=.018)
    m.poutre((-.11,.47,.35),(.11,.47,.35),.03,OR,LAITON)
    planche(m,(0,.70,0),.78,.68,.09)
    pose_sur(m,-.15,.75,-.10,.10,lampe,(.14,.37),.745)
    m.taille_douce((.19,.758,.09),(.22,.024,.28),CUIR,BOIS,coupe=.009)
def table_repas(m):
    for x in (-.58,.58):
        for z in (-.35,.35):m.taille_douce((x,.41,z),(.13,.80,.13),NOYER,BOIS,coupe=.028)
    planche(m,(0,.87,0),1.43,.93,.12)
    m.taille_douce((0,.942,0),(1.27,.022,.38),LIN,ÉTOFFE,coupe=.012)
    pose_sur(m,0,.958,-.10,.10,marteler,(.16,.32,0),.953)
    for x in (-.46,.46):
        pose_sur(m,x,.958,.09,.0,marteler,(.17,.10,1),.953)
        for dx in (-.17,.17):
            for dz in (-.17,.17):m.taille_douce((x+dx,.23,.70+dz),(.065,.43,.065),NOYER,BOIS,coupe=.011)
        m.taille_douce((x,.47,.70),(.46,.13,.43),CUIR,ÉTOFFE,coupe=.036)
        for dx in (-.18,.18):m.poutre((x+dx,.49,.84),(x+dx,.86,.84),.065,BOISF,BOIS)
        m.taille_douce((x,.87,.84),(.46,.12,.08),NOYER,BOIS,coupe=.020)
def linge_plie(m,x,y,z,w,l,h,c,seed=0):
    # Étoffe pliée en accordéon doux, un bord roulé et plis asymétriques.
    # Le dessous commence exactement à y, les retombées suivent le contour.
    nx=13;nz=11
    def pt(i,j,f=True):
        u=i/nx;v=j/nz
        xx=x+(u-.5)*w;zz=z+(v-.5)*l
        edge=min(u,1-u,v,1-v)
        curve=.013*sin(5*pi*u+seed)*sin(pi*v)+.007*cos(6*pi*v+seed)
        yy=y+(h*.80+curve-h*.25*max(0,1-edge/.13)**2 if f else .001)
        return Vector((xx,yy,zz))
    def normale(i,j):
        du=pt(min(nx,i+1),j)-pt(max(0,i-1),j)
        dv=pt(i,min(nz,j+1))-pt(i,max(0,j-1))
        return dv.cross(du).normalized()
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            m.face([pt(*q) for q in ids],c,ÉTOFFE,normales=[normale(*q) for q in ids])
    contour=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i in range(len(contour)):
        a,b=contour[i],contour[(i+1)%len(contour)]
        m.face([pt(*a),pt(*b),pt(*b,False),pt(*a,False)],c,ÉTOFFE)
    for i in (2,nx-2):
        pts=[pt(i,j)+Vector((0,.003,0)) for j in range(nz+1)]
        m.courbe(pts,.0035,melange(c,.82),ÉTOFFE,6,lisser=True)
    m.courbe([pt(i,nz)+Vector((0,.002,0)) for i in range(nx+1)],.006,c,ÉTOFFE,8,lisser=True)
def coffre(m):
    m.taille_douce((0,.30,0),(1.36,.55,.72),NOYER,BOIS,coupe=.035)
    planche(m,(0,.62,0),1.44,.78,.12)
    for x in (-.46,.46):
        m.bloc((x,.28,.372),(.075,.52,.021),OMBRE,CUIVRE)
        m.bloc((x,.681,0),(.075,.021,.78),OMBRE,CUIVRE)
        for y in (.11,.48):m.disque(x,y,.385,.018,OR,LAITON,10,.006)
    m.taille_douce((0,.42,.377),(.14,.14,.035),OR,LAITON,coupe=.013)
    linge_plie(m,-.27,.68,.01,.60,.63,.090,LIN,1)
    linge_plie(m,.27,.68,.015,.50,.53,.071,CUIR,3)
    linge_plie(m,-.22,.753,.02,.45,.48,.074,INDIGO,4)
def vaisselier_foyer(m):
    # Le buffet du couple n'est pas le présentoir de vente.
    for x in (-1.20,1.20):
        m.taille_douce((x,1.10,0),(.17,2.20,.77),NOYER,BOIS,coupe=.023)
        m.taille_douce((x,.13,0),(.22,.16,.82),BOISF,BOIS,coupe=.019)
    m.bloc((0,1.10,-.34),(2.41,2.19,.06),BOISF,BOIS)
    m.taille_douce((0,.49,0),(2.54,.87,.79),NOYER,BOIS,coupe=.03)
    for x in (-.57,.57):
        m.taille_douce((x,.49,.413),(1.06,.70,.065),VERT,BOIS,coupe=.030)
        for k in (-1,1):
            m.poutre((x+k*.47,.21,.451),(x+k*.47,.78,.451),.025,OR,LAITON)
        m.disque(x,.51,.451,.04,OR,LAITON,14,.019)
    for y in (.98,1.58,2.17):planche(m,(0,y,0),2.58,.85,.10)
    pose_sur(m,-.70,1.045,.0,-.17,marteler,(.28,.22,1),1.03,1.53)
    pose_sur(m,.63,1.045,.02,.15,marteler,(.24,.43,0),1.03,1.53)
    for i in range(3):linge_plie(m,-.72,1.63+i*.041,.02,.69-.04*i,.57-.03*i,.052,melange(LIN,.92+.04*i),i)
    pose_sur(m,.59,1.635,.03,.18,lampe,(.16,.40),1.63,2.12)
def polissage(m):
    # Planche de travail rembourrée, linge, produit unique plutôt que rayon.
    for x in (-1.16,1.16):
        for z in (-.42,.42):m.taille_douce((x,.43,z),(.14,.83,.14),NOYER,BOIS,coupe=.023)
    planche(m,(0,.90,0),2.71,1.16,.14)
    m.taille_douce((-.29,.995,0),(1.28,.071,.86),LIN,ÉTOFFE,coupe=.025)
    pose_sur(m,-.31,1.035,-.03,.60,marteler,(.31,.59,0),1.0305)
    for j in range(3):
        linge_plie(m,.67,.97+j*.035,.02,.71-.04*j,.49-.02*j,.045,melange(CREME,.92+.06*j),j)
    m.taille_douce((1.05,1.03,-.33),(.37,.11,.21),NOYER,BOIS,coupe=.022)
    m.taille_douce((1.05,1.09,-.33),(.29,.012,.16),LIN,ÉTOFFE,coupe=.005)
    planche(m,(0,.31,0),2.20,.89,.09)
    m.taille_douce((0,.47,0),(1.89,.23,.69),VERT,BOIS,coupe=.028)
def banc_repos(m):
    for x in (-.92,.92):
        for z in (-.33,.33):
            m.taille_douce((x,.26,z),(.13,.51,.13),NOYER,BOIS,coupe=.02)
    planche(m,(0,.52,0),2.12,.84,.12)
    m.taille_douce((0,.63,.02),(1.98,.14,.76),CUIR,ÉTOFFE,coupe=.052)
    for x in (-.94,.94):
        for z in (-.33,.33):m.taille_douce((x,.83,z),(.12,.48,.12),NOYER,BOIS,coupe=.016)
        m.taille_douce((x,1.08,0),(.24,.09,.81),BOISF,BOIS,coupe=.025)
    for i in range(7):
        x=(i-3)*.28
        m.taille_douce((x,1.00,-.37),(.25,.68,.11),BOISF,BOIS,coupe=.026)
        m.taille_douce((x,1.00,-.302),(.16,.42,.015),VERT,BOIS,coupe=.014)
    m.taille_douce((0,1.36,-.37),(2.15,.12,.19),NOYER,BOIS,coupe=.028)
    for k,x in enumerate((-.56,.54)):coussin(m,x,.81,-.19,.69,.19,.38,LIN,k)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),INDIGO,ÉTOFFE,coupe=.016)
    for s in (-1,1):
        m.bloc((x+s*w*.42,y+.034,z),(.035,.006,l*.85),OR,ÉTOFFE)
        for i in range(8):
            zz=z+(i-3.5)*l*.1
            m.taille_douce((x+s*w*.30,y+.036,zz),(.18,.010,.08),LIN,ÉTOFFE,coupe=.004)
    for j in range(12):
        xx=x+(j-5.5)*w*.065
        for sign in (-1,1):
            m.courbe([(xx,y+.019,z+sign*l*.50),(xx+.014*sin(j),y+.015,z+sign*(l*.5+.075))],.009,LIN,ÉTOFFE,5)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieDinanderie(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def panneau_escalier(m):
    # Échantillons repoussé : deux petites plaques fixées sur planche,
    # motif abstrait distinct du panneau de droite.
    m.taille_douce((0,.34,0),(1.32,.68,.067),NOYER,BOIS,k=0,coupe=.020)
    for x in (-.48,.48):m.bloc((x,.26,-.09),(.12,.17,.110),NOYER,BOIS)
    for j,x in enumerate((-.37,.37)):
        r=.23 if j==0 else .19
        tour(m,(x,.34,.037),[(.002,r*.84),(.013,r),(.028,r*.93),(.048,r*.73),(.073,r*.16)],CUIV,CUIVRE,40,frontal=True,boucher=True,nuance=.025)
        for k in range(8):
            a=k*tau/8
            m.boule((x+r*.62*cos(a),.34+r*.62*sin(a),.076),(.023,.023,.009),OR,LAITON,10,5)
def construire():
    d=Interieur(ID,"Dinanderie des reflets rouges","Porte de la dinanderie",SEUIL,DEHORS,ambiance="boutique",recul=1.48)
    d.plan.update(superpose=True,court="Dinanderie",largeur_entree=1.31,largeur_sortie=1.31,portee=2.84,accueil=1.38,eclairage={"fond":"a0a9a9","ambiant":"e6d3bc","energie":.25,"brume":"b9b8a9","densite":.002,"lueur":.32})
    sx=.911666657;sy=1.078563929;sz=1.186206920
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"cfbf9f",.77),(1,H,U-.22,"c1c6b8",.72),(2,T,U-.20,"d8c8ad",.66)):
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.966464978,2.878687125,ferme=True,couleur=NOYER,modele="PorteDinanderie"));continue
                if j==0 and niveau==0 and i>=n-2:continue
                typ="clos" if (i+6*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieDinanderie(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*sy,(1.376 if niveau else 1.481)*sy,typ,f"Dinanderie{niveau}{int(j%2)}"+typ.title(),VERT))
            if j==0 and niveau==0:
                pas=15.170133167/n
                res.append(BaieDinanderie(-1.5*pas,2*pas-.498*sx,2.03*sy,1.76*sy,"depoli","VenteDinanderie",VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,15.170133167,sx),ton=col,lambris=lambris,bois=NOYER)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,15.170133167,sx),ton=col,lambris=lambris,bois=NOYER)
        for side,j in ((-1,3),(1,1)):mur(d,side*B,(F+R)/2,R-F,ht,y=y,a=side*pi/2,baies=baies(j,2,12.146758861,sz),ton=col,lambris=lambris,bois=NOYER)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("8c948d","a1a395","92968a","9a9f90"),module=(.67,.66),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.85,3.85,-9.54,1.56),teinte=BOISF,lames=("96836d","a08a70","ae9679","917f68"),couvrir=False)
    galerie(d,adr,(3.65,-3.65,-2.14,1.48),teinte=BOISF,lames=("96836d","a08a70","ae9679","917f68"),bas_sol=H,face_rue=True)
    for nom,x in (("montee",-4.786),("descente",4.816),("monteeHaut",4.586),("descenteHaut",-4.616)):d.plan["vues"][nom][0]=x
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("VitrineCuivre",(-3.3,0,-2.8),0,table_vitrine,(2.86,1.73,1.24),("Vaisselle",-3.3,-1.4))
    meuble("BuffetCuivre",(-5.96,0,-4.75),-pi/2,buffet,(3.14,2.49,.89),("Luminaires",-4.64,-4.75))
    meuble("ComptoirCuivre",(0,0,-3.50),0,comptoir,(2.55,1.63,1.09),("Commande",0,-2.18))
    meuble("EtabliDinandier",(5.67,0,-4.56),pi/2,etabli,(3.09,1.48,1.35),("Martelage",4.17,-4.56))
    meuble("ReserveCuivre",(5.85,0,-7.64),pi/2,rangement,(3.06,2.08,.85),("Métal",4.44,-7.64))
    meuble("VitrineCuivre",(-5.88,0,-7.82),-pi/2,table_vitrine,(2.86,1.73,1.24),("Cuivre",-4.24,-7.82))
    d.serie("PanneauRepousse",(6.99,1.82,-6.18),pi/2,echantillons_mur)
    d.serie("PanneauEscalierCuivre",(-.80,.45,-8.65),0,panneau_escalier)
    tapis(d.lot("TapisVente"),0,0,-1.37,1.78,1.54)
    meuble("EtabliDinandier",(-2.51,H,-4.68),0,etabli,(3.09,1.48,1.35),("Repoussé",-2.51,-3.22))
    meuble("ReserveCuivre",(-5.85,H,-4.8),-pi/2,rangement,(3.06,2.08,.85),("Coupons",-4.43,-4.8))
    meuble("TablePolissage",(2.75,H,-4.68),0,polissage,(2.76,1.70,1.20),("Finition",2.75,-3.23))
    meuble("BuffetCuivre",(5.85,H,-6.8),pi/2,buffet,(3.14,2.49,.89),("Séchage",4.42,-6.8))
    meuble("ComptoirCuivre",(-.10,H,-7.7),0,comptoir,(2.55,1.63,1.09),("Inventaire",-.10,-6.42))
    tapis(d.lot("TapisAtelier"),0,H,-5.55,1.76,2.04)
    meuble("LitDinanderie",(-4.68,T,-5.45),0,lit,(1.78,1.33,2.3),("Logis",-3.27,-5.45))
    meuble("ChevetDinanderie",(-6.07,T,-6.91),0,chevet,(.83,1.19,.72),("Chevet",-5.90,-5.66))
    meuble("TableRepasDinanderie",(0,T,-5.57),0,table_repas,(1.47,1.35,1.80),("Repas",0,-4.10))
    meuble("CoffreDinanderie",(-4.62,T,-8.44),0,coffre,(1.49,.94,.82),("Linge",-4.62,-7.34))
    meuble("VaisselierFoyer",(5.85,T,-7.48),pi/2,vaisselier_foyer,(2.64,2.26,.89),("Vaisselle du foyer",4.42,-7.48))
    meuble("ComptoirCuivre",(4.93,T,-4.40),0,comptoir,(2.55,1.63,1.09),("Carnet",4.93,-2.8))
    meuble("BancRepos",(-.2,T,-8.60),0,banc_repos,(2.21,1.44,.88),("Repos",-.2,-7.60))
    tapis(d.lot("TapisLogis"),0,T,-5.57,2.14,2.35)
    for y,ceil,poses in ((0,H-.26,((-3.3,-2.8,1.49),(-4.64,-4.75,1.30),(0,-3.5,1.37),(4.17,-4.56,1.50),(4.44,-7.64,1.10),(-4.24,-7.82,1.14))),(H,T-.26,((-2.51,-4.68,1.55),(-4.43,-4.8,1.26),(2.75,-4.68,1.50),(4.42,-6.8,1.20),(-.1,-7.7,1.20))),(T,T+U-.25,((-4.68,-5.45,1.16),(0,-5.57,1.35),(-4.62,-8.44,1.11),(4.42,-7.48,1.12),(4.93,-4.4,1.36)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("arrivee",(0,1.67,-1.39),(-3.3,1.34,-2.8),68,0),("vaisselle",(-3.3,1.67,-1.40),(-3.3,1.20,-2.80),59,0),("lanternes",(-4.64,1.67,-4.75),(-5.96,1.55,-4.75),60,0),("commande",(0,1.67,-2.18),(.52,1.31,-3.54),61,0),("martelage",(4.17,1.67,-4.56),(5.67,1.12,-4.56),61,0),("metal",(4.44,1.67,-7.64),(5.85,1.20,-7.64),62,0),("cuivre",(-4.24,1.67,-7.82),(-5.88,1.25,-7.82),61,0),("repousse",(-2.51,H+1.67,-3.22),(-2.51,H+1.10,-4.68),60,1),("coupons",(-4.43,H+1.67,-4.8),(-5.85,H+1.22,-4.8),61,1),("finition",(2.75,H+1.67,-3.23),(2.44,H+1.31,-4.71),60,1),("sechage",(4.42,H+1.67,-6.8),(5.85,H+1.41,-6.8),61,1),("inventaire",(-.10,H+1.67,-6.42),(-.10,H+1.20,-7.70),60,1),("logis",(-3.27,T+1.67,-5.45),(-4.68,T+.80,-5.45),61,1),("chevet",(-5.90,T+1.67,-5.66),(-6.07,T+.85,-6.91),60,1),("repas",(0,T+1.67,-4.10),(0,T+.98,-5.57),61,1),("linge",(-4.62,T+1.67,-7.34),(-4.62,T+.65,-8.44),60,1),("foyer",(4.42,T+1.67,-7.48),(5.85,T+1.38,-7.48),61,1),("carnet",(4.93,T+1.67,-2.80),(5.45,T+1.31,-4.44),61,1),("repos",(-.2,T+1.67,-7.60),(-.2,T+.92,-8.60),59,1)):d.vue(nom,pos,target,fov,level)
    # Gros plans à hauteur réelle du personnage, aucune caméra à travers un meuble.
    for nom,pos,target,fov,level in (("cuivre_detail",(-3.3,1.67,-1.40),(-4.13,1.30,-2.80),38,0),("lampe_detail",(-3.3,1.67,-1.40),(-2.39,1.36,-2.84),38,0),("martelage_detail",(4.17,1.67,-4.56),(5.77,1.24,-5.28),41,0),("polissage_detail",(2.75,H+1.67,-3.23),(2.44,H+1.32,-4.71),39,1),("linge_detail",(-4.62,T+1.67,-7.34),(-4.62,T+.78,-8.44),42,1),("chevet_detail",(-5.90,T+1.67,-5.66),(-6.07,T+.90,-6.91),40,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-2.18],[-3.3,-1.4],[-5.10,-1.4],[-5.10,-3.87],[-4.64,-3.87],[-4.64,-4.75],[-4.24,-7.82],[-4.786,-8.80],[-4.786,-9.54],[-3.85,-9.54],[3.85,-9.54,H],[4.816,-9.54,H],[4.816,-8.80,H],[4.42,-6.8,H],[4.66,-5.8,H],[4.66,-3.5,H],[4.586,-2.14,H],[3.65,-2.14,H],[-3.65,-2.14,T],[-4.616,-2.14,T],[-4.616,-3.4,T],[-6.16,-3.4,T],[-6.16,-5.66,T],[-5.90,-5.66,T],[-6.16,-5.66,T],[-6.16,-3.4,T],[-3.27,-3.4,T],[-3.27,-5.45,T],[-3.27,-7.34,T],[-4.62,-7.34,T],[-3.27,-7.34,T],[-3.27,-9.65,T],[1.35,-9.65,T],[1.35,-7.60,T],[-.2,-7.60,T],[1.35,-7.60,T],[1.35,-4.10,T],[0,-4.10,T],[1.35,-4.10,T],[3.1,-4.10,T],[3.1,-7.48,T],[4.42,-7.48,T],[3.1,-7.48,T],[3.1,-3.36,T],[4.93,-3.36,T],[4.93,-2.8,T],[4.93,-3.36,T],[-3.27,-3.4,T],[-4.616,-3.4,T],[-4.616,-2.14,T],[-3.65,-2.14,T],[3.65,-2.14,H],[4.586,-2.14,H],[4.586,-3.5,H],[2.75,-3.23,H],[-2.51,-3.22,H],[-4.43,-3.22,H],[-4.43,-4.8,H],[-4.43,-6.42,H],[-.10,-6.42,H],[3.2,-6.42,H],[4.42,-6.8,H],[4.816,-8.8,H],[4.816,-9.54,H],[3.85,-9.54,H],[-3.85,-9.54],[-4.786,-9.54],[-4.786,-8.8],[-4.24,-7.82],[-3.0,-6.80],[4.44,-6.8],[4.44,-7.64],[4.17,-7.64],[4.17,-4.56],[4.17,-2.18],[0,-1.38]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,6.3,7.0),16.0,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS,ensure_ascii=False),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
