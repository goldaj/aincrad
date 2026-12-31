"""L0005 - Cabinet des loupes de cuivre. Invention non canonique."""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,hypot,sqrt,exp,atan2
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
CLE="l0005";SCENE="L0005";ID=300005
H=3.873678409;U=3.167633789;T=H+U;B=6.23;F=-8.18;R=-.19
SEUIL=(3411.352481968,4542.195580215);DEHORS=(-.209277126,-.977856372)
NOYER="493e36";BOISF="a89274";BRUN="826d56";CUIR="765f4a";OR="c9a771";OMBRE="665d51";LIN="b6bdc2";INDIGO="416a7e";CREME="d9d4c2";VERT="597775";FERF="414c53";NOIR=NOYER
MINI_CHAUX="cbb994";MINI_TUILE="9b5840";MINI_PIERRE="959088"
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


ROUGE="a05d43";POMME="a7b5a8";ROUILLE="b57b4e";FUMEE="547980";IVOIRE="d6d0b8";ENCRE="293e43";VERRE="b0d1d1";BRONZE="b98950"

ACTOR_LOD=1.0
def ell(m,p,r,c,mat=BOIS,n=28,k=16,seed=0):
    """Ellipsoïde vrai, normales analytiques, variation de surface continue."""
    n=max(14,round(n*ACTOR_LOD));k=max(8,round(k*ACTOR_LOD))
    def pt(i,j):
        a=j*tau/n;b=pi*i/k
        return Vector((p[0]+r[0]*sin(b)*cos(a),p[1]+r[1]*cos(b),p[2]+r[2]*sin(b)*sin(a)))
    def face(ids):
        poly=[pt(*idx) for idx in ids]
        normal=[Vector(((v.x-p[0])/r[0]**2,(v.y-p[1])/r[1]**2,(v.z-p[2])/r[2]**2)).normalized() for v in poly]
        if (poly[1]-poly[0]).cross(poly[2]-poly[0]).dot(sum(normal,Vector()))<0:
            poly.reverse();normal.reverse();ids=tuple(reversed(ids))
        m.face(poly,c,mat,tons=[melange(c,.98+.018*sin(idx[0]*.91+seed)*cos(idx[1]*.83)) for idx in ids],normales=normal)
    for j in range(n):
        face(((0,j),(1,j),(1,j+1)))
        for i in range(1,k-1):face(((i,j),(i+1,j),(i+1,j+1),(i,j+1)))
        face(((k-1,j),(k,j),(k-1,j+1)))


OPTIC_LOD=1.0
def lentille(m,p,r,d=.026,angle=0,col=VERRE,detail=True):
    """Verre bombé décoratif : surface biconvexe, tranche fermée.
    Pas de modèle de prescription optique ni simulation physique."""
    n=max(24,round(64*OPTIC_LOD)) if detail else 24;nr=max(5,round(9*OPTIC_LOD)) if detail else 2
    P=Vector(p);u=Vector((1,0,0));v=Vector((0,cos(angle),sin(angle)));ax=u.cross(v)
    def pt(i,j,sign):
        rho=i/nr;theta=j*tau/n
        return P+r*rho*(cos(theta)*u+sin(theta)*v)+ax*sign*(.004+d*(1-rho*rho))
    def normal(i,j,sign):
        rho=i/nr;theta=j*tau/n
        return (sign*ax+2*d*rho/r*(cos(theta)*u+sin(theta)*v)).normalized()
    def face(ids,sign):
        poly=[pt(i,j,sign) for i,j in ids];norm=[normal(i,j,sign) for i,j in ids]
        if (poly[1]-poly[0]).cross(poly[2]-poly[0]).dot(sum(norm,Vector()))<0:poly.reverse();norm.reverse()
        def tone(i,j):
            rho=i/nr;theta=j*tau/n
            # Liseret coloré du verre épais et reflet stylisé, shader historique opaque.
            k=.92-.23*rho**4+.21*exp(-((rho-.70)/.13)**2)*exp(-((cos(theta-.76)-1)/.18)**2)
            return melange(col,k)
        if detail:
            # L ordre des normales et celui des couleurs doivent rester identiques.
            nearest=list(ids)
            if (poly[0]-pt(*nearest[0],sign)).length>1e-8:nearest.reverse()
            m.face(poly,col,VITRE,normales=norm,tons=[tone(*idx) for idx in nearest])
        else:m.face(poly,col,VITRE,normales=norm)
    for sign in (-1,1):
        for j in range(n):
            face(((0,j),(1,j),(1,j+1)),sign)
            for i in range(1,nr):face(((i,j),(i+1,j),(i+1,j+1),(i,j+1)),sign)
    for j in range(n):m.face([pt(nr,j,-1),pt(nr,j+1,-1),pt(nr,j+1,1),pt(nr,j,1)],"9db7b7",VITRE)

def cercle_section(m,p,r,fil,angle=0,c=BRONZE,detail=True):
    P=Vector(p);u=Vector((1,0,0));v=Vector((0,cos(angle),sin(angle)))
    n=max(24,round(64*OPTIC_LOD)) if detail else 24
    pts=[P+r*(cos(i*tau/n)*u+sin(i*tau/n)*v) for i in range(n+1)]
    m.courbe(pts,fil,c,LAITON,max(8,round(10*OPTIC_LOD)) if detail else 6,cap=False,lisser=True)

def loupe(m,r=.13,detail=True,forme=0):
    # Posée verticalement sur socle par son manche. Pointe basse = 0.
    # Bagues, gorge, manche tourné et patine colorée suivant grain longitudinal.
    y=.32+r
    if detail:
        m.taille_douce((0,.027,0),(.23,.054,.21),NOYER,BOIS,k=0,coupe=.012)
        for s in (-1,1):
            m.disque(s*.08,.028,.115,.013,OR,LAITON,12,.008)
        m.fut((0,.054,0),(0,.105,0),.043,.038,BRONZE,LAITON,32)
        # Manche fuselé avec trois ressauts progressifs.
        pts=[(0,v,0) for v in (.105,.13,.18,.24,.28,.31)]
        m.courbe(pts,[.037,.044,.046,.039,.031,.028],NOYER,BOIS,24,lisser=True)
        for y0,w in ((.127,.044),(.275,.034)):
            m.fut((0,y0,0),(0,y0+.018,0),w,w,BRONZE,LAITON,32)
        m.fut((0,.31,0),(0,.34,0),.028,.036,BRONZE,LAITON,32)
    else:
        m.bloc((0,.16,0),(.065,.32,.065),NOYER,BOIS)
        m.bloc((0,.027,0),(.23,.054,.21),BRONZE,BOIS)
    lentille(m,(0,y,0),r,.021 if forme==0 else .013,0,VERRE,detail)
    cercle_section(m,(0,y,0),r+.004,.013,0,BRONZE,detail)
    if detail:
        cercle_section(m,(0,y,.011),r+.002,.005,0,OR,True)
        cercle_section(m,(0,y,-.011),r+.002,.005,0,OR,True)
        # Deux petites têtes de vis réelles sur le manchon.
        for s in (-1,1):
            m.disque(s*.020,.327,.035,.008,OR,LAITON,16,.007)
            m.poutre((s*.020-.004,.327,.043),(s*.020+.004,.327,.043),.0018,FERF,FER)

def lunettes(m,style=0,r=.047):
    # Montrées sur un support plat, sans articulation fonctionnelle.
    sep=r*1.25;y=.205
    m.taille_douce((0,.031,0),(.32,.062,.28),NOYER,BOIS,k=0,coupe=.018)
    # Tiges de maintien latérales en bois, réellement ancrées au socle.
    for s in (-1,1):
        m.courbe([(s*sep,.062,-.06),(s*sep,.133,-.06),(s*sep,.160,-.035)],[.016,.016,.012],BOISF,BOIS,16,lisser=True)
        m.courbe([(s*sep-r*.6,.150,-.030),(s*sep,.148,-.020),(s*sep+r*.6,.150,-.030)],.010,NOYER,BOIS,12,lisser=True)
    for s in (-1,1):
        cx=s*sep
        lentille(m,(cx,y,.00),r,.006 if style==0 else .009,0,"c0d8d6",True)
        cercle_section(m,(cx,y,0),r+.002,.0058,0,OR if style==0 else BRONZE,True)
        # Charnière et branche à extrémité recourbée reposant sur support.
        x=cx+s*(r+.003)
        m.fut((x,y+.003,-.006),(x+s*.015,y+.003,-.006),.008,.008,BRONZE,LAITON,16)
        m.disque(x,y+.003,.005,.005,OR,LAITON,12,.003)
        m.courbe([(x+s*.013,y,-.005),(x+s*.018,y,-.055),(x+s*.012,y-.006,-.107),(x+s*.006,y-.023,-.145)],[.006,.006,.005,.007],NOYER if style else OR,BOIS if style else LAITON,12,lisser=True)
        m.courbe([(cx+s*r*.20,y-r*.60,-.002),(cx+s*r*.07,y-r*.86,-.009),(cx+s*r*.00,y-r*.97,-.012)],.006,BRONZE,LAITON,10,lisser=True)
    # Pont cintré, pas une traverse traversant les verres.
    m.courbe([(-sep+r*.94,y+.005,0),(-sep*.25,y+.031,0),(0,y+.034,0),(sep*.25,y+.031,0),(sep-r*.94,y+.005,0)],.006,OR,LAITON,12,lisser=True)

def loupe_pose(m,r=.115,style=0):
    # Modèle incliné sur dossier de bois et feutre, centre y .19.
    a=pi*.37;P=(0,.192,.032)
    m.taille_douce((0,.034,0),(.31,.068,.34),NOYER,BOIS,k=0,coupe=.018)
    m.taille_douce((0,.074,0),(.28,.012,.29),INDIGO,ÉTOFFE,k=0,coupe=.009)
    for s in (-1,1):
        m.poutre((s*r*.65,.080,-.070),(s*r*.65,.177,.007),.021,BOISF,BOIS)
        m.courbe([(s*r*.8,.16,-.006),(s*r*.60,.194,-.026),(s*r*.43,.18,-.037)],.012,NOYER,BOIS,12,lisser=True)
    lentille(m,P,r,.020,a,VERRE,True)
    cercle_section(m,P,r+.003,.012,a,BRONZE,True)
    # Manche suit le plan incliné du cercle; bas posé sur le support.
    v=Vector((0,cos(a),sin(a)));p=Vector(P)
    end=p-v*(r+.18)
    start=p-v*(r+.01)
    m.courbe([start,start.lerp(end,.15),start.lerp(end,.72),end],[.018,.027,.026,.018],NOYER,BOIS,24,lisser=True)
    m.fut(start,start.lerp(end,.12),.026,.028,BRONZE,LAITON,24)

def tissu(m,x,y,z,w,l,c,seed=0):
    n=28;k=24
    def pt(i,j):
        u=i/n;v=j/k
        xx=x+(u-.5)*w+.010*sin(v*9+seed)*sin(pi*u)
        zz=z+(v-.5)*l+.011*sin(u*8+seed)*sin(pi*v)
        yy=y+.015+.012*sin(6*pi*u+.3*sin(pi*v)+seed)*sin(pi*u)*sin(pi*v)
        return Vector((xx,yy,zz))
    for i in range(n):
        for j in range(k):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            m.face([pt(*a) for a in ids],c,ÉTOFFE)
    border=[(i,0) for i in range(n+1)]+[(n,j) for j in range(1,k+1)]+[(i,k) for i in range(n-1,-1,-1)]+[(0,j) for j in range(k-1,0,-1)]
    for i,a in enumerate(border):
        b=border[(i+1)%len(border)];p,q=pt(*a),pt(*b)
        m.face([p,q,q-Vector((0,.012,0)),p-Vector((0,.012,0))],c,ÉTOFFE)
    m.courbe([pt(*a)+Vector((0,.002,0)) for a in border+[border[0]]],.004,OR,ÉTOFFE,7,cap=False,lisser=True)

def table_show(m):
    # Coque d'opticien : table légèrement inclinée en panneau, pieds tournés,
    # tiroirs individualisés avec véritables poignées et ferrures.
    for x in (-1.12,1.12):
        for z in (-.39,.39):
            pts=[(x,y,z) for y in (.00,.09,.16,.34,.62,.85,.96)]
            m.courbe(pts,[.091,.10,.060,.074,.061,.075,.075],NOYER,BOIS,20,lisser=True)
    planche(m,(0,.99,0),2.52,1.12,.14)
    for s in (-1,1):
        m.taille_douce((s*.61,.70,.38),(1.14,.36,.15),BRUN,BOIS,k=0,coupe=.026)
        m.taille_douce((s*.61,.70,.472),(.99,.28,.038),INDIGO,BOIS,k=0,coupe=.018)
        m.courbe([(s*.61-.15,.72,.502),(s*.61-.13,.67,.55),(s*.61+.13,.67,.55),(s*.61+.15,.72,.502)],.022,OR,LAITON,12,lisser=True)
    pose_sur(m,-.80,1.06,-.12,.0,loupe,(.14,True,0),1.06)
    pose_sur(m,0,1.06,-.045,.0,lunettes,(0,.051),1.06)
    pose_sur(m,.82,1.06,-.03,.22,loupe_pose,(.125,1),1.06)
    tissu(m,-.05,1.06,.31,.83,.31,LIN,1)
    # Boîtier pour lentille : couvercle et charnières, posé au côté du tissu.
    m.taille_douce((.72,1.128,.33),(.39,.136,.25),CUIR,BOIS,k=0,coupe=.031)
    m.taille_douce((.72,1.209,.33),(.41,.026,.27),NOYER,BOIS,k=0,coupe=.012)
    for x in (.58,.86):m.fut((x,1.187,.188),(x+.035,1.187,.188),.012,.012,OR,LAITON,12)

def optique_vitrine(m,f,*args):
    global OPTIC_LOD
    prev=OPTIC_LOD;OPTIC_LOD=.70
    try:f(m,*args)
    finally:OPTIC_LOD=prev

def armoire_loupes(m):
    for x in (-1.04,1.04):m.taille_douce((x,1.18,0),(.17,2.36,.71),NOYER,BOIS,k=1,coupe=.029)
    m.bloc((0,1.15,-.34),(2.14,2.30,.07),VERT,BOIS)
    for y in (.22,.96,1.63,2.29):planche(m,(0,y,0),2.25,.78,.10)
    for j,x in enumerate((-.68,0,.68)):
        pose_sur(m,x,.27,0,0,optique_vitrine,(loupe,.11+.015*j,True,j%2),.27,.91)
        pose_sur(m,x,1.01,0,0,optique_vitrine,(lunettes,j%2,.043+.004*j),1.01,1.58)
        pose_sur(m,x,1.68,0,0,optique_vitrine,(loupe_pose,.09+.012*j,j%2),1.68,2.24)
    m.taille_douce((0,2.38,0),(2.31,.16,.85),NOYER,BOIS,k=0,coupe=.034)

def comptoir_loupes(m):
    m.taille_douce((0,.51,0),(2.10,.96,.96),NOYER,BOIS,k=0,coupe=.036)
    for x in (-.66,0,.66):
        m.taille_douce((x,.51,.51),(.61,.75,.05),VERT,BOIS,k=1,coupe=.025)
        m.taille_douce((x,.51,.546),(.48,.60,.031),BOISF,BOIS,k=1,coupe=.019)
        for s in (-1,1):m.disque(x+s*.18,.51,.571,.019,BRONZE,LAITON,16,.008)
    planche(m,(0,1.015,0),2.25,1.08,.14)
    pose_sur(m,-.65,1.085,-.04,0,lunettes,(1,.045),1.085)
    # Carnet à deux pages ouvertes, ligne gravée et ruban.
    for s in (-1,1):
        m.taille_douce((.30+s*.18,1.111,-.07),(.34,.052,.47),CREME,BOIS,k=0,coupe=.014)
        for j in range(7):
            m.poutre((.30+s*.18-.128,1.139,-.255+j*.052),(.30+s*.18+.127,1.139,-.255+j*.052),.005,BRUN,BOIS)
    m.courbe([(.30,1.137,-.21),(.31,1.144,-.02),(.34,1.139,.25),(.39,1.087,.31)],.011,ROUGE,ÉTOFFE,9,lisser=True)
    # Étui de lecture et crayon, objets distincts.
    m.taille_douce((.91,1.113,-.09),(.18,.056,.42),CUIR,BOIS,k=2,coupe=.017)
    m.poutre((.02,1.102,.40),(.46,1.102,.40),.016,OR,BOIS)

def disque_polish(m,p,r=.24):
    # Disque de polissage décoratif à arbre monté sur chevalet et bac.
    x,y,z=p
    m.taille_douce((x,y+.052,z),(.64,.104,.52),NOYER,BOIS,k=0,coupe=.018)
    for s in (-1,1):
        m.taille_douce((x+s*.225,y+.24,z),(.14,.37,.24),BOISF,BOIS,k=1,coupe=.030)
        m.fut((x+s*.225,y+.375,z),(x+s*.225,y+.435,z),.075,.075,BRONZE,LAITON,28)
    # Grand volant avec six rayons et bord annulaire réel.
    center=(x,y+.405,z+.13)
    cercle_section(m,center,r,.026,0,BRONZE,True)
    for i in range(6):
        a=i*tau/6
        m.poutre(center,(x+r*cos(a),y+.405+r*sin(a),z+.13),.027,BOISF,BOIS)
    m.fut((x,y+.405,z-.23),(x,y+.405,z+.178),.043,.043,FERF,FER,30)
    m.fut((x,y+.405,z-.102),(x,y+.405,z+.06),.145,.145,"817f75",GRÈS,48)
    m.disque(x,y+.405,z+.188,.055,OR,LAITON,28,.041)

def cuvette(m,p,r=.22,h=.15):
    # Vasque tournée, double profil creux et lèvre.
    x,y,z=p
    tour(m,(x,y,z),[(0,r*.58),(.015,r*.62),(h*.36,r*.82),(h*.86,r),(h,r*.96),(h,r*.87),(h*.83,r*.82),(h*.24,r*.54),(.025,r*.49)],"9b8c76",GRÈS,48,boucher=True,nuance=.03)

def etabli_polissage(m):
    for x in (-1.20,1.20):
        for z in (-.43,.43):m.taille_douce((x,.45,z),(.19,.90,.19),NOYER,BOIS,k=1,coupe=.027)
    planche(m,(0,.94,0),2.65,1.21,.14)
    planche(m,(0,.18,0),2.45,1.04,.10)
    m.taille_douce((0,.61,-.40),(2.46,.52,.19),BRUN,BOIS,k=0,coupe=.034)
    for x in (-.81,0,.81):
        m.taille_douce((x,.63,-.291),(.76,.38,.042),INDIGO,BOIS,k=0,coupe=.025)
        m.disque(x,.63,-.264,.038,OR,LAITON,18,.015)
    disque_polish(m,(-.74,1.01,-.05))
    cuvette(m,(.74,1.01,-.10),.26,.14)
    tissu(m,(.04),1.01,.31,.67,.34,LIN,2)
    # Lentilles brutes empilées à plat, rayon et épaisseur distincts.
    for j,r in enumerate((.063,.078,.099)):
        lentille(m,(.06+j*.19,1.035,-.15),r,.009,pi/2,"b8caca",True)
    # Deux outils de manipulation non interactifs et patinés.
    for s in (-1,1):
        m.poutre((.52+s*.08,1.04,.28),(.84+s*.065,1.04,.34),.025,NOYER,BOIS)
        m.fut((.84+s*.065,1.04,.34),(1.0+s*.05,1.04,.38),.012,.009,OR,LAITON,16)

def reserve_disques(m):
    for x in (-1.03,1.03):m.taille_douce((x,1.07,0),(.16,2.14,.77),NOYER,BOIS,k=1,coupe=.027)
    m.bloc((0,1.07,-.35),(2.04,2.14,.067),VERT,BOIS)
    for y in (.23,.91,1.52,2.12):planche(m,(0,y,0),2.21,.81,.10)
    for j,x in enumerate((-.67,0,.67)):
        # Cartons compartimentés et rouleaux de feutre.
        m.taille_douce((x,.525,0),(.61,.49,.65),BRUN,BOIS,k=0,coupe=.030)
        m.taille_douce((x,.53,.344),(.51,.36,.038),INDIGO,BOIS,k=0,coupe=.021)
        m.courbe([(x-.12,.53,.379),(x-.094,.49,.411),(x+.094,.49,.411),(x+.12,.53,.379)],.024,BRONZE,LAITON,12,lisser=True)
        # Pièces de verre verticales sur rainure porte-disques.
        m.taille_douce((x,1.005,0),(.57,.09,.59),NOYER,BOIS,k=0,coupe=.018)
        for i in range(4):
            zz=-.21+i*.14;r=.12+.013*((j+i)%3)
            center=(x,1.050+r,zz)
            optique_vitrine(m,lentille,center,r,.004,0,"aebfc2",True)
            optique_vitrine(m,cercle_section,center,r+.003,.008,0,BRONZE,True)
        for i in range(3):
            m.fut((x-.20+i*.20,1.636,-.19),(x-.20+i*.20,1.636,.18),.066,.066,(LIN,INDIGO,CREME)[i],ÉTOFFE,28)
    m.taille_douce((0,2.21,0),(2.29,.15,.86),NOYER,BOIS,k=0,coupe=.029)

def panneaux_loupe(m):
    # Échantillons de montures en relief ancrés au panneau et essais de verre.
    m.taille_douce((0,.43,0),(1.46,.86,.075),NOYER,BOIS,k=0,coupe=.028)
    for x in (-.56,.56):m.bloc((x,.28,-.095),(.12,.22,.14),NOYER,BOIS)
    for j,x in enumerate((-.45,0,.45)):
        r=.11+.016*j;center=(x,.51,.063)
        cercle_section(m,center,r,.018,0,BRONZE)
        lentille(m,center,r-.013,.012,0,"b7cbcb",True)
        # Attache de panneau, visible et fixée au fond.
        m.taille_douce((x,.33,.06),(.08,.14,.08),BOISF,BOIS,k=1,coupe=.010)
        m.fut((x,.37,.097),(x,.37,.121),.013,.013,OR,LAITON,12)

def panneau_essais(m):
    # Outils et échantillons de polissage accrochés à une vraie planche.
    m.taille_douce((0,.43,0),(1.72,.86,.075),NOYER,BOIS,k=0,coupe=.030)
    for x in (-.68,.68):m.bloc((x,.28,-.095),(.13,.22,.14),NOYER,BOIS)
    for j,x in enumerate((-.54,-.22,.10)):
        r=.095+.012*j
        center=(x,.51,.069)
        cercle_section(m,center,r,.013,0,BRONZE,True)
        m.taille_douce((x,.35,.061),(.07,.14,.08),BOISF,BOIS,k=1,coupe=.009)
        m.fut((x,.36,.10),(x,.36,.125),.012,.012,OR,LAITON,14)
    # Trois manches sur traverses rivetées, retenus par leurs pattes.
    m.taille_douce((.48,.68,.054),(.40,.078,.052),BRONZE,BOIS,k=0,coupe=.012)
    for i,x in enumerate((.34,.48,.62)):
        m.courbe([(x,.68,.09),(x,.56,.11),(x,.42,.13),(x,.29,.12)],[.018,.028,.025,.018],NOYER,BOIS,24,lisser=True)
        m.fut((x,.69,.077),(x,.70,.115),.018,.014,OR,LAITON,14)
        m.fut((x,.29,.12),(x,.21,.12),.018,.011,OR,LAITON,18)

def lit_simple(m,k=0):
    # Deux lits de logis partagé, même famille de menuiserie mais panneaux,
    # couvertures et disposition des coffrets distincts.
    couleur=INDIGO if k==0 else POMME
    for x in (-.58,.58):
        for z in (-1.04,1.04):
            m.courbe([(x,y,z) for y in (0,.05,.16,.29,.46,.53)],[.086,.096,.073,.060,.074,.070],NOYER,BOIS,22,lisser=True)
            m.disque(x,.36,z+.080,.028,OR,LAITON,14,.010)
    for s in (-1,1):
        m.taille_douce((s*.58,.40,0),(.13,.25,2.09),BRUN,BOIS,k=2,coupe=.027)
    planche(m,(0,.44,0),1.25,2.13,.12)
    m.taille_douce((0,.594,0),(1.17,.23,2.01),LIN,ÉTOFFE,k=2,coupe=.095)
    # Couverture ajustée au haut .709, tombée latérale au-delà du bord.
    nx=32;nz=28
    def pt(i,j):
        u=i/nx;v=j/nz;x=(u-.5)*1.32;z=.14+(v-.5)*1.56
        dr=.096*max(0,1-min(u,1-u)/.15)**2
        y=.744-dr+.010*sin(7*pi*u+.42*sin(tau*v))*sin(pi*u)*sin(pi*v)
        return Vector((x,y,z))
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            poly=[pt(*a) for a in ids]
            if (poly[1]-poly[0]).cross(poly[2]-poly[0]).y<0:ids=tuple(reversed(ids));poly.reverse()
            norms=[]
            for a,b in ids:
                du=pt(min(nx,a+1),b)-pt(max(0,a-1),b);dv=pt(a,min(nz,b+1))-pt(a,max(0,b-1))
                n=dv.cross(du).normalized();norms.append(n if n.y>0 else -n)
            m.face(poly,couleur,ÉTOFFE,normales=norms)
    contour=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i,a in enumerate(contour):
        b=contour[(i+1)%len(contour)];p,q=pt(*a),pt(*b)
        m.face([p,q,q-Vector((0,.026,0)),p-Vector((0,.026,0))],couleur,ÉTOFFE)
    for i in (4,8,12,16,20,24,28):
        m.courbe([pt(i,j)+Vector((0,.003,0)) for j in range(1,nz)],.004,OR,ÉTOFFE,6,lisser=True)
    ell(m,(0,.789,-.66),(.45,.095,.25),CREME,ÉTOFFE,n=40,k=20)
    m.courbe([(.428*cos(i*tau/44),.789,-.66+.235*sin(i*tau/44)) for i in range(45)],.009,OR,ÉTOFFE,8,cap=False,lisser=True)
    for x in (-.61,.61):
        m.taille_douce((x,1.04,-1.05),(.13,1.04,.15),NOYER,BOIS,k=1,coupe=.024)
        ell(m,(x,1.58,-1.05),(.078,.074,.078),OR,BOIS,n=20,k=12)
    m.taille_douce((0,1.35,-1.05),(1.22,.19,.15),BOISF,BOIS,k=0,coupe=.030)
    for i,x in enumerate((-.42,0,.42)):
        m.taille_douce((x,1.02,-1.05),(.37,.48,.108),couleur,BOIS,k=1,coupe=.025)
        if k==0:
            m.disque(x,1.02,-.986,.081,OR,LAITON,24,.013)
        else:
            for j in (-1,1):m.poutre((x-.10,1.02+j*.07,-.981),(x+.10,1.02+j*.07,-.981),.018,BRUN,BOIS)

def gobelet_creux(m,p,r=.064,h=.156,c="b9a784",anse=True):
    """Culot fermé séparément, bord arrondi, vraie cavité jusqu'à 14 mm du pied."""
    x,y,z=p
    tour(m,p,[(0,r*.73),(.009,r*.75),(h*.15,r*.81),(h*.60,r*.94),
              (h*.94,r),(h,r*.98),(h,r*.83),(h*.92,r*.81),
              (h*.54,r*.76),(.018,r*.64),(.014,r*.59)],c,GRÈS,40,
         boucher=True,nuance=.012)
    if anse:
        pts=[(x+r*.86,y+h*.76,z),(x+r*1.35,y+h*.74,z),
             (x+r*1.52,y+h*.53,z),(x+r*1.35,y+h*.30,z),(x+r*.79,y+h*.25,z)]
        m.courbe(pts,.012,c,GRÈS,12,lisser=True)
    # Anneau de cuisson appliqué à l'extérieur, pas de disque de surface.
    tour(m,p,[(h*.115,r*.785),(h*.135,r*.795),(h*.16,r*.814)],
         melange(c,.73),GRÈS,40,nuance=.008)


def carnet_prive(m,p,w,l,ouvert=False,c=CUIR,diagramme=False):
    x,y,z=p
    m.taille_douce((x,y+.012,z),(w,.024,l),c,BOIS,k=0,coupe=.008)
    if not ouvert:
        m.taille_douce((x,y+.030,z),(w*.89,.020,l*.91),CREME,BOIS,k=0,coupe=.005)
        m.taille_douce((x,y+.047,z),(w,.014,l),c,BOIS,k=0,coupe=.006)
        for t in (-1,1):
            m.poutre((x-w*.46,y+.055,z+t*l*.34),(x+w*.46,y+.055,z+t*l*.34),.006,OR,LAITON)
        m.bloc((x,y+.058,z),(w*.38,.006,l*.20),BOISF,BOIS)
        for j in range(2):
            m.poutre((x-w*.14,y+.062,z+(j-.5)*.021),(x+w*.14,y+.062,z+(j-.5)*.021),.0025,ENCRE,BOIS)
        return
    for side in (-1,1):
        cx=x+side*w*.245
        m.taille_douce((cx,y+.036,z),(w*.48,.035,l*.95),IVOIRE,BOIS,k=0,coupe=.008)
        for j in range(6):
            zz=z-l*.35+j*l*.105
            if side==1 and diagramme and j in (1,2,3,4):continue
            u=w*(.16+.027*sin(j*2.7+side))
            m.poutre((cx-u,y+.0545,zz),(cx+u,y+.0545,zz),.0026,ENCRE,BOIS)
    if diagramme:
        # Croquis fictif de monture sur page droite, sans prescription.
        for u in (-1,1):
            cx=x+w*.245+u*w*.090
            m.courbe([(cx+w*.073*cos(i*tau/32),y+.055,z+w*.073*sin(i*tau/32))
                      for i in range(33)],.0025,ENCRE,BOIS,6,cap=False,lisser=True)
        m.courbe([(x+w*.245-w*.016,y+.055,z),(x+w*.245,y+.055,z-.017),
                  (x+w*.245+w*.016,y+.055,z)],.0025,ENCRE,BOIS,6,lisser=True)
    m.courbe([(x,y+.058,z-l*.38),(x+.018,y+.057,z),(x+.027,y+.057,z+l*.47),
              (x+.033,y+.019,z+l*.53)],.006,ROUGE,ÉTOFFE,8,lisser=True)


def rouleau_linge(m,p,length,r,c,angle=0):
    """Nappe roulée : véritable spirale ouverte à ses deux extrémités, tranche cousue."""
    # Axe dans le plan du plateau; bas du rouleau = y.
    x,y,z=p
    u=Vector((cos(angle),0,sin(angle)));v=Vector((-sin(angle),0,cos(angle)))
    center=Vector((x,y+r,z))
    def q(t,qax,thick=0):
        rr=r*(.19+.81*t/(tau*2.25))+thick
        return center+u*qax+Vector((0,rr*sin(t+pi),0))+v*rr*cos(t+pi)
    n=104
    for i in range(n):
        t=tau*2.25*i/n;tt=tau*2.25*(i+1)/n
        m.face([q(t,-length*.5),q(tt,-length*.5),q(tt,length*.5),q(t,length*.5)],c,ÉTOFFE)
        for side in (-1,1):
            a=side*length*.5
            m.face([q(t,a),q(t,a,-.004),q(tt,a,-.004),q(tt,a)] if side==1 else
                   [q(tt,a),q(tt,a,-.004),q(t,a,-.004),q(t,a)],melange(c,.82),ÉTOFFE)
    for side in (-1,1):
        m.courbe([q(tau*2.25*i/n,side*length*.485,.001) for i in range(n+1)],
                 .0029,melange(c,.68),ÉTOFFE,6,lisser=True)


def pli_linge(m,p,w,l,c,seed):
    """Pile d'étoffes distinctes, surface légèrement cintrée, ourlet non chargé."""
    x,y,z=p
    for i in range(2):
        wi=w*(1-.07*i);li=l*(1-.05*i);cx=x+.008*i;cz=z-.01*i
        m.taille_douce((cx,y+.023+.039*i,cz),(wi,.046,li),melange(c,1-.10*i),
                      ÉTOFFE,k=1,coupe=.014)
        for sg in (-1,1):
            m.courbe([(cx-wi*.41+j*wi*.82/16,y+.043+.039*i+.003*sin(j*.8+seed),
                       cz+sg*(li*.43+.003*sin(j*.8))) for j in range(17)],.0035,
                      melange(c,.68),ÉTOFFE,6,lisser=True)


def affaire_fermee(m,p,w,l,c):
    x,y,z=p
    m.taille_douce((x,y+.049,z),(w,.098,l),c,BOIS,k=0,coupe=.023)
    m.taille_douce((x,y+.107,z),(w+.009,.020,l+.006),melange(c,1.08),BOIS,k=0,coupe=.010)
    for a in (-1,1):
        m.taille_douce((x+a*w*.31,y+.117,z),(w*.09,.009,l*.97),NOYER,BOIS,k=0,coupe=.004)
    m.taille_douce((x,y+.080,z+l*.50),(w*.18,.050,.014),OR,LAITON,k=0,coupe=.004)


def coffre_logis(m,k=0):
    for x in (-.59,.59):
        for z in (-.31,.31):m.taille_douce((x,.065,z),(.14,.13,.14),NOYER,BOIS,k=1,coupe=.025)
    m.taille_douce((0,.43,0),(1.42,.60,.77),BRUN,BOIS,k=0,coupe=.033)
    m.taille_douce((0,.74,0),(1.47,.14,.82),BOISF,BOIS,k=0,coupe=.038)
    for s in (-1,1):
        m.taille_douce((s*.42,.43,.400),(.15,.55,.045),INDIGO if k==0 else POMME,BOIS,k=1,coupe=.026)
        m.disque(s*.42,.44,.426,.037,OR,LAITON,20,.014)
    m.taille_douce((0,.58,.421),(.18,.22,.057),OR,BOIS,k=1,coupe=.024)
    m.courbe([(-.08,.54,.456),(-.07,.46,.48),(0,.43,.49),(.07,.46,.48),(.08,.54,.456)],.021,BRONZE,LAITON,12,lisser=True)
    if k==0:
        # Maître : linge roulé de travail mis de côté, journal fermé,
        # étui personnel en cuir et petite lettre cachetée.
        rouleau_linge(m,(-.43,.81,-.08),.45,.086,INDIGO,.11)
        carnet_prive(m,(.06,.81,-.065),.32,.37,False,NOYER)
        affaire_fermee(m,(.46,.81,.065),.31,.38,CUIR)
        m.taille_douce((-.37,.816,.235),(.28,.011,.16),CREME,BOIS,k=0,coupe=.004)
        m.poutre((-.48,.823,.195),(-.37,.823,.242),.0035,BRUN,BOIS)
        m.poutre((-.26,.823,.195),(-.37,.823,.242),.0035,BRUN,BOIS)
        m.fut((-.37,.822,.242),(-.37,.833,.242),.024,.027,ROUGE,BOIS,20)
    else:
        # Apprenti : linge plié et carnet d'étude ouvert sur croquis
        # de monture. Objet d'entraînement distinct : lunettes non garnies.
        pli_linge(m,(-.43,.81,-.043),.43,.48,LIN,2)
        carnet_prive(m,(.12,.81,-.045),.52,.40,True,INDIGO,True)
        a=.49;z=.14;r=.043;sep=.056
        for sign in (-1,1):
            cercle_section(m,(a+sign*sep,.82,z),r,.006,pi/2,BRONZE,True)
        m.courbe([(a-sep+r,.82,z),(a,.825,z-.013),(a+sep-r,.82,z)],.005,OR,LAITON,10,lisser=True)
        m.poutre((a-sep-r,.820,z),(a-sep-r-.012,.822,z+.10),.004,NOYER,BOIS)
        m.poutre((a+sep+r,.820,z),(a+sep+r+.012,.822,z+.10),.004,NOYER,BOIS)

def chevet_logis(m,k=0):
    # Deux petites consoles personnelles : table de chevet à tiroir ou
    # table basse ronde pour l'apprenti, objets usuels distincts.
    if k==0:
        for x in (-.22,.22):
            for z in (-.20,.20):m.courbe([(x,y,z) for y in (0,.12,.32,.49)],[.060,.047,.061,.061],NOYER,BOIS,18,lisser=True)
        m.taille_douce((0,.48,0),(.57,.30,.54),BRUN,BOIS,k=0,coupe=.027)
        m.taille_douce((0,.49,.282),(.48,.22,.038),INDIGO,BOIS,k=1,coupe=.021)
        m.courbe([(-.085,.50,.307),(-.07,.46,.344),(.07,.46,.344),(.085,.50,.307)],.021,OR,LAITON,10,lisser=True)
        planche(m,(0,.68,0),.66,.61,.09)
        m.fut((-.14,.725,-.05),(-.14,.77,-.05),.10,.069,OR,LAITON,26)
        m.fut((-.14,.77,-.05),(-.14,.94,-.05),.022,.025,NOYER,BOIS,20)
        ell(m,(-.14,1.05,-.05),(.105,.12,.105),"f2d8af",VITRE,n=32,k=18)
        m.fut((-.14,1.16,-.05),(-.14,1.20,-.05),.093,.040,OR,LAITON,24)
        carnet_prive(m,(.15,.725,.076),.24,.32,True,CUIR)
        m.poutre((.057,.784,-.085),(.22,.785,-.090),.007,NOYER,BOIS)
    else:
        for i in range(3):
            a=i*tau/3;x=.22*cos(a);z=.22*sin(a)
            m.poutre((x,0,z),(.14*cos(a),.53,.14*sin(a)),.068,NOYER,BOIS)
        m.fut((0,.52,0),(0,.60,0),.31,.31,BOISF,BOIS,46)
        pli_linge(m,(-.117,.60,.065),.205,.228,LIN,1)
        cuvette(m,(.13,.60,-.055),.105,.075)
        gobelet_creux(m,(.13,.625,-.055),.056,.144,"a3b8b2",False)

def table_partage(m):
    for x in (-.53,.53):
        m.taille_douce((x,.44,0),(.16,.88,.74),NOYER,BOIS,k=1,coupe=.032)
        m.taille_douce((x,.095,0),(.22,.15,.93),BOISF,BOIS,k=2,coupe=.032)
    planche(m,(0,.90,0),1.38,1.04,.13)
    for s in (-1,1):
        z=s*.86
        for x in (-.23,.23):
            for dz in (-.18,.18):m.taille_douce((x,.22,z+dz),(.10,.44,.10),NOYER,BOIS,k=1,coupe=.017)
        m.taille_douce((0,.455,z),(.62,.10,.46),BRUN,BOIS,k=0,coupe=.027)
        ell(m,(0,.55,z),(.28,.044,.19),INDIGO if s<0 else POMME,ÉTOFFE,n=28,k=16)
    cuvette(m,(-.30,.965,-.12),.15,.10)
    cuvette(m,(.27,.965,-.07),.13,.095)
    # Deux bols partagés : ragoût sous lèvre et petits légumes visibles.
    for cx,cz,r in ((-.30,-.12,.15),(.27,-.07,.13)):
        # Rayon de liquide inférieur à la paroi interne à la cote.
        m.fut((cx,1.014,cz),(cx,1.026,cz),r*.63,r*.70,"94734d",GRÈS,40)
        for i,col in enumerate(("be8952","b8a47a","9c793c","6c8856","c19961")):
            a=i*tau/5+.33;rx=r*.39*cos(a);rz=r*.37*sin(a)
            ell(m,(cx+rx,1.030+.005*sin(i),cz+rz),(.019+.005*(i%2),.010,.018),
                col,BOIS,n=18,k=10,seed=i)
    gobelet_creux(m,(.20,.965,.32),.065,.156,"b8b29a",True)
    m.taille_douce((-.30,.984,.28),(.30,.038,.30),NOYER,BOIS,k=0,coupe=.015)
    # Pain individuel coupé, croûte et mie distinctes.
    ell(m,(-.34,1.052,.28),(.084,.049,.104),"ab7846",BOIS,n=30,k=18,seed=3)
    for i in range(2):
        m.taille_douce((-.235+i*.008,1.026+.014*i,.265+i*.035),
                      (.095,.024,.122),"d3ba83",BOIS,k=1,coupe=.010)
    # Cuillères creusées en petite ellipse par véritable profil tourné.
    for x,z,a in ((-.495,.13,-.28),(.485,.10,.26)):
        m.poutre((x, .978,z-.08),(x+.075*sin(a),.978,z+.085),.011,BOISF,BOIS)
        tour(m,(x,.969,z-.113),[(0,.018),(.004,.032),(.018,.031),
               (.020,.027),(.011,.022),(.006,.011)],BOISF,BOIS,26,boucher=True)

def armoire_logis(m):
    for x in (-.79,.79):m.taille_douce((x,.97,0),(.15,1.94,.76),NOYER,BOIS,k=1,coupe=.029)
    m.bloc((0,.97,-.34),(1.53,1.94,.065),VERT,BOIS)
    for y in (.22,.84,1.39,1.91):planche(m,(0,y,0),1.72,.80,.10)
    for s in (-1,1):
        m.taille_douce((s*.40,.48,0),(.69,.42,.66),BRUN,BOIS,k=0,coupe=.032)
        m.taille_douce((s*.40,.49,.35),(.57,.30,.043),INDIGO,BOIS,k=0,coupe=.021)
        m.disque(s*.40,.49,.378,.037,OR,LAITON,18,.015)
        for j in range(3):ell(m,(s*.40,.89+.064+j*.120,0),(.29,.064,.26),(LIN,INDIGO,CREME)[j],ÉTOFFE,n=28,k=14)
    cuvette(m,(-.4,1.44,0),.21,.17)
    m.fut((.40,1.44,0),(.40,1.81,0),.10,.085,"a9c2c1",GRÈS,40)
    m.taille_douce((0,2.01,0),(1.80,.15,.86),NOYER,BOIS,k=0,coupe=.021)

def tapis(m,x,y,z,w,l,colour=INDIGO):
    m.bloc((x,y+.018,z),(w,.036,l),colour,ÉTOFFE)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.039,z),(.035,.013,l-.12),OR,ÉTOFFE)
        m.bloc((x,y+.039,z+s*(l*.5-.07)),(w-.12,.013,.035),OR,ÉTOFFE)
        n=max(1,int(w/.11))
        for i in range(n):
            xx=x+(i+.5-n/2)*w/n
            m.poutre((xx,y+.019,z+s*l*.5),(xx+.009*sin(i),y+.013,z+s*(l*.5+.09)),.010,LIN,ÉTOFFE)
    for i in range(7):
        x1=x+(i-3)*w/9
        m.bloc((x1,y+.041,z),(w/18,.008,l*.44),melange(colour,.89+.07*sin(i)),ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c3d6d6",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"a4b9b8",VITRE)

class BaieLoupe(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Cabinet des loupes de cuivre","Logette L0005, porte des loupes",SEUIL,DEHORS,ambiance="boutique",recul=1.48)
    d.plan.update(superpose=True,court="Loupes",largeur_entree=1.43,largeur_sortie=1.43,portee=2.90,accueil=1.38,
                    eclairage={"fond":"a7babe","ambiant":"e2d9c6","energie":.28,"brume":"b0beb9","densite":.002,"lueur":.32},
                    orientation_accueil=atan2(3.24,.47))
    sx,sy,sz=1.384944106,.956700027,1.331746275
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"cfcebd",.84),(1,H,U-.22,"b9c9c4",.71),(2,T,U-.147,"d5d0ba",.68)):
        for cote in range(4):
            cols=(-3.007,0,3.007) if cote%2==0 else (-1.566,1.566)
            baies=[]
            for i,u in enumerate(cols):
                if cote==0 and niveau==0 and i==1:continue
                xx=-u*(sx if cote%2==0 else sz);wy=2.013*sy if niveau==0 else (2.31+niveau*3.287)*sy-y
                typ="depoli" if (niveau+cote+i)%3 else "clos"
                baies.append(BaieLoupe(xx,1.235*(sx if cote%2==0 else sz),wy,1.59*sy,typ,f"Loupes{niveau}{int(cote%2)}"+typ.title(),VERT))
            if cote==0 and niveau==0:baies.append(huis(0,2.556606819,2.752425978,ferme=True,modele="PorteLoupes",couleur=VERT))
            ox,oz,largeur,a=((0,R,2*B,pi),(B,(R+F)/2,R-F,pi/2),(0,F,2*B,0),(-B,(R+F)/2,R-F,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=a,baies=baies,ton=col,bois=NOYER,lambris=lambris,ep=.18)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a5aaa4","b7b9ac","a5b1aa","bab5a7"),module=(.64,.58),joindre=.009)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.52,3.52,-6.69,1.48),teinte=BOISF,lames=("9d917e","b0a18a","a49681","9d927f"),couvrir=False)
    galerie(d,adr,(3.25,-3.25,-1.44,1.42),teinte=BOISF,lames=("9d917e","b0a18a","a49681","9d927f"),bas_sol=H,face_rue=True)
    for nom,x in (("montee",-4.456),("descente",4.486),("monteeHaut",4.186),("descenteHaut",-4.216)):d.plan["vues"][nom][0]=x
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("TableLoupes",(-3.12,0,-2.65),-pi/2,table_show,(2.57,1.68,1.16),("Loupes",-1.75,-2.65))
    meuble("ArmoireLoupes",(-5.30,0,-4.18),-pi/2,armoire_loupes,(2.32,2.47,.86),("Montures",-4.08,-4.18))
    meuble("ComptoirLoupes",(3.15,0,-2.47),0,comptoir_loupes,(2.27,1.46,1.12),("Accueil",3.15,-1.08))
    meuble("ReserveDisques",(5.23,0,-4.36),pi/2,reserve_disques,(2.30,2.31,.87),("Verres bruts",4.02,-4.36))
    # Petit écran de spécimens sur le flanc, hors circulation.
    d.serie("PanneauLoupes",(.42,.55,-5.819),0,panneaux_loupe)
    tapis(d.lot("TapisVente"),0,0,-2.10,1.87,2.20,INDIGO)
    meuble("EtabliOptique",(-4.84,H,-4.13),-pi/2,etabli_polissage,(2.70,1.69,1.30),("Polissage",-3.36,-4.13))
    meuble("ReserveDisques",(5.10,H,-4.22),pi/2,reserve_disques,(2.30,2.31,.87),("Pièces",3.87,-4.22))
    d.serie("PanneauEssais",(-5.974,H+1.58,-4.13),-pi/2,panneau_essais)
    meuble("TableLoupes",(0,H,-4.34),0,table_show,(2.57,1.68,1.16),("Finition",0,-3.24))
    tapis(d.lot("TapisAtelier"),0,H,-2.90,1.80,1.01,VERT)
    meuble("LitMaitre",(-4.35,T,-4.92),0,lit_simple,(1.35,1.67,2.25),("Maître",-3.06,-4.92),0)
    meuble("LitApprenti",(4.30,T,-4.92),0,lit_simple,(1.35,1.67,2.25),("Apprenti",3.01,-4.92),1)
    meuble("CoffreMaitre",(-5.26,T,-2.73),-pi/2,coffre_logis,(1.48,.89,.86),("Linge maître",-4.15,-2.73),0)
    meuble("CoffreApprenti",(5.22,T,-2.73),pi/2,coffre_logis,(1.48,.89,.86),("Linge apprenti",4.11,-2.73),1)
    meuble("ChevetMaitre",(-4.83,T,-7.00),0,chevet_logis,(.68,1.20,.63),("Chevet maître",-3.82,-7.00),0)
    meuble("ChevetApprenti",(4.83,T,-7.00),0,chevet_logis,(.64,.80,.64),("Chevet apprenti",3.82,-7.00),1)
    meuble("TablePartage",(0,T,-4.80),0,table_partage,(1.42,1.15,2.27),("Repas",0,-3.20))
    meuble("ArmoireCommune",(0,T,-7.30),0,armoire_logis,(1.82,2.11,.88),("Réserve",0,-6.46))
    tapis(d.lot("TapisLogis"),0,T,-4.80,2.32,2.74,VERT)
    for y,ceil,poses in ((0,H-.26,((-3.12,-2.36,1.45),(-4.08,-4.18,1.28),(3.15,-2.47,1.32),(4.02,-4.36,1.22),(0,-3.20,1.10))),(H,T-.26,((-3.36,-4.13,1.56),(3.87,-4.22,1.28),(0,-4.34,1.54))),(T,T+U-.25,((-4.35,-4.92,1.22),(4.30,-4.92,1.18),(0,-4.80,1.40),(0,-6.90,1.14),(-4.15,-2.73,1.15),(4.11,-2.73,1.15)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.44,ceil,taille=.35,teinte="f4dfbf",niveau=e,rayon=4.5)
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.39),(-3.24,1.50,-1.85),66,0),
        ("loupes",(-1.75,1.67,-2.65),(-3.12,1.36,-2.65),62,0),
        ("loupe_detail",(-1.75,1.67,-2.65),(-3.24,1.50,-1.85),34,0),
        ("lunettes_detail",(-1.75,1.67,-2.65),(-3.165,1.265,-2.58625),28,0),
        ("montures",(-4.08,1.67,-4.18),(-5.30,1.47,-4.18),63,0),
        ("accueil",(3.15,1.67,-1.08),(2.44375,1.29,-2.51),61,0),
        ("verres",(4.02,1.67,-4.36),(5.23,1.40,-4.36),61,0),
        ("flanc",(.42,1.67,-4.72),(.42,1.05,-5.84),56,0),
        ("polissage",(-2.50,H+1.67,-4.13),(-4.84,H+1.39,-4.13),65,1),
        ("volant_detail",(-3.36,H+1.67,-4.13),(-4.76,H+1.415,-3.39),38,1),
        ("panneau_essais",(-3.36,H+1.67,-4.13),(-5.974,H+2.06,-4.13),48,1),
        ("pieces",(3.87,H+1.67,-4.22),(5.10,H+1.38,-4.22),62,1),
        ("finition",(0,H+1.67,-3.24),(-.80,H+1.48,-4.46),58,1),
        ("maitre",(-3.06,T+1.67,-4.92),(-4.35,T+.94,-4.92),62,2),
        ("apprenti",(3.01,T+1.67,-4.92),(4.30,T+.94,-4.92),62,2),
        ("linge_maitre",(-4.15,T+1.67,-2.73),(-5.26,T+.79,-2.73),57,2),
        ("linge_apprenti",(4.11,T+1.67,-2.73),(5.22,T+.79,-2.73),57,2),
        ("repas",(0,T+1.67,-3.20),(0,T+1.0,-4.80),62,2),
        ("reserve",(1.15,T+1.67,-6.22),(0,T+1.33,-7.30),59,2),
        ("chevet_maitre",(-3.82,T+1.67,-7.00),(-4.83,T+1.02,-7.00),52,2),
        ("chevet_apprenti",(3.82,T+1.67,-7.00),(4.83,T+.68,-7.00),52,2),
        ("logis_general",(0,T+1.67,-2.87),(0,T+.90,-4.80),76,2)
    ):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.38],[-1.75,-2.65],[-1.75,-4.28],[-4.08,-4.28],[-4.08,-4.18],[-4.456,-5.58],[-4.456,-6.69],[-3.52,-6.69],[3.52,-6.69,H],[4.486,-6.69,H],[4.486,-5.65,H],[3.87,-5.65,H],[3.87,-4.22,H],[3.87,-2.54,H],[4.186,-2.54,H],[4.186,-1.44,H],[3.25,-1.44,H],[-3.25,-1.44,T],[-4.216,-1.44,T],[-4.216,-2.73,T],[-3.06,-2.73,T],[-3.06,-4.92,T],[-3.06,-6.20,T],[-3.06,-7.00,T],[-3.82,-7.00,T],[-3.06,-7.00,T],[-3.06,-6.20,T],[-1.50,-6.20,T],[-1.50,-6.46,T],[0,-6.46,T],[1.50,-6.46,T],[3.01,-6.46,T],[3.01,-7.00,T],[3.82,-7.00,T],[3.01,-7.00,T],[3.01,-4.92,T],[3.01,-2.73,T],[4.11,-2.73,T],[3.01,-2.73,T],[0,-2.73,T],[0,-3.20,T],[0,-2.73,T],[-4.15,-2.73,T],[-4.216,-1.44,T],[-3.25,-1.44,T],[3.25,-1.44,H],[4.186,-1.44,H],[4.186,-2.54,H],[0,-2.54,H],[0,-3.24,H],[-3.36,-3.24,H],[-3.36,-4.13,H],[-3.36,-5.55,H],[1.65,-5.55,H],[4.486,-5.65,H],[4.486,-6.69,H],[3.52,-6.69,H],[-3.52,-6.69],[-4.456,-6.69],[-4.456,-5.58],[-2.15,-5.58],[.42,-4.72],[4.02,-4.72],[4.02,-4.36],[1.38,-4.36],[1.38,-1.08],[3.15,-1.08],[0,-1.38]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,7.0),15.0,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS,ensure_ascii=False),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
