"""E00203 Maison des histoires du soir - foyer familial original, non canonique."""
import sys,json,os,math,heapq
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,exp,atan2,hypot
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from profils import tour
from maillage import BOIS,GRÈS,BLOC,CHAUX,ROC,FEU,FER,LAITON,ÉTOFFE,ÉMAIL,PATE,FRUIT,VITRE,melange,rgb
KEY="e00203";ID=100203;SCENE="E00203";NOM="Maison des histoires du soir"
W,D=15.475200381,10.451862203;H,U=4.367356995,3.369506389
ANCHOR=(2233.970169067,1288.768359985);NORMAL=(.501359714,-.865238948)
X0,X1=-W/2+.18,W/2-.18;Z0,Z1=-.15,-D+.18
A,B,ZA,E=-4.85,4.85,-8.70,.86
IV="d9ceb7";MIEL="c09a65";NOYER="654c39";INDIGO="405e78";AZUR="8996a0";OCRE="c49c64";LIN="e0cfac";ROUIL="ab6853";VERT="829173";FERNOIR="474744";OR="a98046"
PLANCHES=("aa8f68","b9a17c","c1a982","ad9775","b99870");DALLES=("929994","a6aa9d","9da298","9a9d8e")
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"e5d6ae",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
def fenetre(n,cote,i,span,nb):
    sx,sz,sy=.930000023,1.020689668,1.083442569
    u=-span*((i+.5)/nb-.5);w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426)
    typ="clos" if (i+6*4+cote*5+n*3)%11==3 else "journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",INDIGO if n==0 else NOYER)
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    # Plafond sous-face H+U-.18, mur sommet H+U-.175, recouvrement 5 mm.
    for n,y in enumerate((0,H)):
        ht=H if n==0 else U-.175
        for c in range(4):
            span=W if c%2==0 else D;nb=(5,2,4,2)[c]
            baies=[fenetre(n,c,i,span,nb)for i in range(nb)if not(c==0 and n==0 and i==2)]
            if c==0 and n==0:baies.append(huis(0,2.101800052,2.970799524,ferme=True,modele="HistoiresSoir",couleur=INDIGO))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IV,bois=INDIGO if n==0 else NOYER,lambris=.81 if n==0 else .78,ep=.19)
    sol(d,X0,X1,Z1,-6.95,teintes=DALLES,mat=GRÈS,module=(.64,.58))
    sol(d,X0,X1,-6.95,Z0,teintes=PLANCHES,module=(.93,.26))
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):
        sol(d,x0,x1,z0,z1,y=H,teintes=PLANCHES)
    m=d.lot("GardeHistoiresFuseaux","Charpente")
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.07,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.51,z),(B-A,1.02,.105),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.07,barre=NOYER,ornes=True)
    d.bloc((A,H+.51,ZA),(.11,1.02,2*E),plan=False)
    escalier(d,A,B,ZA,1.58,H,n=23,ouvert=False,retour=None,couleur=INDIGO)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.86,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+U-.18,fermer=True,ton=NOYER,portee=1.66,aisseliers=False)
    mur(d,0,-2.16,3.92,U-.175,y=H,a=pi/2,cloison=True,ep=.18,bois=NOYER,lambris=.72)

def plaque_xy(m,poly,y0,z0,ton,ep=.018,mat=BOIS):
    """Silhouette originale extrudée : faces triangulées sans éventail concave."""
    if sum(x*y2-x2*y for (x,y),(x2,y2) in zip(poly,poly[1:]+poly[:1]))<0:poly=list(reversed(poly))
    points=[Vector((x,y+y0,z0))for x,y in poly]
    for tri in tessellate_polygon([points]):
        tri=tuple(points[i] if isinstance(i,int) else i for i in tri)
        a,b,c=tri
        if (b-a).cross(c-a).z<0:tri=(a,c,b)
        m.face([(v.x,v.y,z0+ep*.5)for v in tri],ton,mat)
        m.face([(v.x,v.y,z0-ep*.5)for v in reversed(tri)],melange(ton,.78),mat)
    for i,a in enumerate(points):
        b=points[(i+1)%len(points)]
        m.face([(a.x,a.y,z0-ep*.5),(b.x,b.y,z0-ep*.5),(b.x,b.y,z0+ep*.5),(a.x,a.y,z0+ep*.5)],melange(ton,.82),mat)
FOX=[(-.25,.04),(-.39,.17),(-.43,.30),(-.36,.32),(-.27,.20),(-.13,.14),(-.03,.22),(.12,.22),(.17,.33),(.21,.56),(.27,.40),(.37,.49),(.35,.34),(.45,.26),(.37,.20),(.20,.15),(.10,.09),(.15,-.08),(.09,-.09),(.02,.07),(-.10,.07),(-.14,-.11),(-.22,-.11),(-.20,.04)]
HARE=[(-.18,-.08),(-.27,.00),(-.31,.11),(-.25,.16),(-.17,.12),(-.14,.28),(-.05,.40),(-.09,.61),(-.03,.71),(.045,.49),(.115,.66),(.16,.62),(.13,.41),(.22,.31),(.26,.26),(.20,.19),(.11,.14),(.14,-.04),(.24,-.07),(.23,-.12),(.02,-.12),(-.04,-.05),(-.14,-.11)]
OWL=[(-.24,.0),(-.30,.16),(-.20,.30),(-.21,.41),(-.12,.33),(-.01,.37),(.11,.33),(.22,.41),(.21,.29),(.30,.16),(.23,.00),(.14,-.13),(.03,-.20),(-.04,-.20),(-.17,-.12)]
def silhouette(m,x,y,z,poly,scale,col=NOYER):
    plaque_xy(m,[(x+u*scale,v*scale) for u,v in poly],y,z,col,ep=.024)
    m.fut((x,.86,z-.015),(x,y+.12*scale,z-.015),.013,.011,NOYER,BOIS,14)
    m.fut((x-.027,y+.10*scale,z-.020),(x+.027,y+.10*scale,z-.020),.012,.012,OR,LAITON,14)
def cloth_screen(m):
    N,M=40,30
    def p(i,j):
        u=i/N;v=j/M
        return (-1.04+2.08*u,1.10+1.12*v+.012*sin(pi*u)*sin(pi*v),-.09+.014*sin(pi*u)*sin(pi*v)+.004*sin(8*pi*u)*sin(pi*v))
    for i in range(N):
        for j in range(M):
            ids=((i,j),(i+1,j),(i+1,j+1),(i,j+1));verts=[p(*q)for q in ids]
            tones=[melange(LIN,.96+.025*sin(i*.57+j*.29))for i,j in ids]
            m.face(verts,LIN,ÉTOFFE,tons=tones)
            m.face([(x,y,z-.006)for x,y,z in reversed(verts)],melange(LIN,.88),ÉTOFFE)
    for i in range(N):
        for j in (0,M):
            a,b=p(i,j),p(i+1,j);m.face([a,b,(b[0],b[1],b[2]-.006),(a[0],a[1],a[2]-.006)],LIN,ÉTOFFE)
    for j in range(M):
        for i in (0,N):
            a,b=p(i,j),p(i,j+1);m.face([a,b,(b[0],b[1],b[2]-.006),(a[0],a[1],a[2]-.006)],LIN,ÉTOFFE)
    for j in (0,M):m.courbe([(p(i,j)[0],p(i,j)[1],p(i,j)[2]+.003)for i in range(N+1)],.005,OCRE,ÉTOFFE,7,lisser=True)
def rideau_lateral(m,side):
    N,M=20,30
    def p(i,j):
        u=i/N;v=j/M;cx=side*(1.09+.18*(1-v));w=.29+.13*(1-v)
        return (cx+(u-.5)*w,1.09+1.14*v+.028*sin(pi*u)*(1-v),.029+.037*cos(6*pi*u+.3)*(1-.26*v))
    for i in range(N):
        for j in range(M):
            q=[p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)]
            m.face(q,INDIGO,ÉTOFFE,tons=[melange(INDIGO,.84+.15*sin(i*.61)),melange(INDIGO,.87+.13*sin((i+1)*.61)),melange(INDIGO,.91+.11*sin((i+1)*.61)),melange(INDIGO,.90+.11*sin(i*.61))])
            m.face([(x,y,z-.010)for x,y,z in q[::-1]],melange(INDIGO,.77),ÉTOFFE)
    for i in range(N):
        a,b=p(i,0),p(i+1,0);m.face([a,b,(b[0],b[1],b[2]-.010),(a[0],a[1],a[2]-.010)],OR,ÉTOFFE)
    m.courbe([(p(i,0)[0],p(i,0)[1]+.005,p(i,0)[2]+.004)for i in range(N+1)],.005,OCRE,ÉTOFFE,8,lisser=True)
    for j in (0,N):
        for k in range(M):
            a,b=p(j,k),p(j,k+1);m.face([a,b,(b[0],b[1],b[2]-.010),(a[0],a[1],a[2]-.010)],INDIGO,ÉTOFFE)
    for i in (4,10,16):
        x,y,z=p(i,M);m.courbe([(x,2.229,z),(x,2.258,z-.007),(x,2.274,-.018)],.009,OR,LAITON,10,lisser=True)
def planche_table(m,w,l,y,ton=MIEL,n=5):
    for i in range(n):
        z=(i+.5-n/2)*l/n
        m.taille_douce((0,y-.045,z),(w,.09,l/n-.006),melange(ton,.92+.10*sin(i*1.52)),BOIS,k=0,coupe=.012)
        for x in (-w*.42,w*.42):m.fut((x,y-.008,z),(x,y+.002,z),.010,.010,NOYER,BOIS,12)
def theatre(d,x,z,y,a):
    m=d.lot("TheatreDomestiqueSilhouettes","Mobilier")
    with place(d,m,x,z,y,3.03,1.26,2.50,a):
        for u in (-1.19,1.19):
            for v in (-.43,.43):
                tour(m,(u,0,v),[(0,.073),(.055,.078),(.09,.056),(.22,.053),(.42,.075),(.62,.061),(.765,.066)],NOYER,BOIS,24,boucher=True)
        for v in (-.44,.44):m.taille_douce((0,.63,v),(2.64,.23,.09),NOYER,BOIS,k=0,coupe=.025)
        for u in (-1.19,1.19):m.taille_douce((u,.63,0),(.09,.22,.93),NOYER,BOIS,k=0,coupe=.025)
        planche_table(m,2.75,1.12,.86,MIEL)
        for u in (-1.20,1.20):
            m.taille_douce((u,1.60,-.12),(.17,1.47,.20),NOYER,BOIS,k=1,coupe=.027)
            m.taille_douce((u,.90,-.12),(.34,.08,.54),MIEL,BOIS,k=0,coupe=.018)
            m.fut((u,2.335,-.12),(u,2.39,-.12),.086,.058,OR,LAITON,20)
        m.taille_douce((0,2.29,-.12),(2.58,.17,.23),NOYER,BOIS,k=0,coupe=.031)
        m.taille_douce((0,1.035,-.12),(2.50,.14,.23),NOYER,BOIS,k=0,coupe=.021)
        cloth_screen(m)
        for side in (-1,1):
            for yy in (1.17,2.12):m.courbe([(side*1.04,yy,-.090),(side*1.10,yy+.018,-.097),(side*1.16,yy,-.105)],.008,LIN,ÉTOFFE,8,lisser=True)
        m.courbe([(-1.39,2.272,-.018),(-.7,2.272,-.018),(0,2.272,-.018),(.7,2.272,-.018),(1.39,2.272,-.018)],.021,OR,LAITON,12,lisser=True)
        rideau_lateral(m,-1);rideau_lateral(m,1)
        plaque_xy(m,[(-1.01,0),(-.84,.12),(-.68,.04),(-.42,.19),(-.16,.045),(.10,.14),(.36,.03),(.66,.16),(.99,.035),(.99,-.06),(-1.01,-.06)],1.13,-.033,"6f8a77",.016)
        silhouette(m,-.48,1.36,.098,FOX,.78,NOYER);silhouette(m,.56,1.31,.108,HARE,.74,ROUIL);silhouette(m,.02,1.79,.075,OWL,.62,INDIGO)
        m.fut((-.60,1.96,-.105),(-.60,1.96,-.054),.016,.016,OR,LAITON,14)
        m.fut((-.60,1.96,-.065),(-.60,1.96,-.042),.095,.095,OCRE,BOIS,36)
        for u in (-.88,.0,.88):
            m.taille_douce((u,.72,.489),(.48,.12,.028),INDIGO,BOIS,k=0,coupe=.015)
            m.fut((u,.72,.502),(u,.72,.522),.019,.019,OR,LAITON,18)
        for i in range(3):
            u=-.78+i*.33;v=.38;m.taille_douce((u,.874,v),(.24,.027,.20),LIN,BOIS,k=0,coupe=.009)
            for k in range(3):m.poutre((u-.078,.890,v-.053+.04*k),(u+.073,.890,v-.053+.04*k),.003,NOYER,BOIS)

def coussin(m,x,y,z,w,l,h,col,seed=0):
    # Rounded stuffed volume and smooth normals.
    N,M=32,18
    def p(t,a):
        rr=sin(t);c=cos(a);v=sin(a)
        return Vector((x+w*.5*(1 if c>=0 else -1)*abs(c)**.68*rr**.76,y+h*.5*cos(t)*(1-.08*cos(4*a)*rr**2)+.003*sin(5*a+seed)*rr,z+l*.5*(1 if v>=0 else -1)*abs(v)**.70*rr**.76))
    rows=[[p(pi*j/M,tau*i/N)for i in range(N)]for j in range(1,M)]
    for j in range(M-2):
        for i in range(N):
            k=(i+1)%N;pts=[rows[j][i],rows[j+1][i],rows[j+1][k],rows[j][k]]
            a,b,c=pts[:3];n=(b-a).cross(c-a);cen=sum(pts,Vector())/4-Vector((x,y,z))
            if n.dot(cen)<0:pts.reverse()
            norms=[Vector(((q.x-x)/(w*w),(q.y-y)/(h*h),(q.z-z)/(l*l))).normalized()for q in pts]
            m.face(pts,col,ÉTOFFE,normales=norms,tons=[melange(col,.95+.045*sin(i*.51+j*.39+seed))]*4)
    for i in range(N):
        k=(i+1)%N
        for top in (True,False):
            q=[p(0 if top else pi,0),rows[0 if top else -1][i],rows[0 if top else -1][k]]
            if (q[1]-q[0]).cross(q[2]-q[0]).dot(sum(q,Vector())/3-Vector((x,y,z)))<0:q.reverse()
            m.face(q,col,ÉTOFFE)
    m.courbe([tuple(p(pi*.5,tau*i/N))for i in range(N+1)],.004,melange(col,.65),ÉTOFFE,7,cap=False,lisser=True)
def assise_contes(d,x,z,y,a):
    m=d.lot("BancEcouteFamille","Mobilier")
    with place(d,m,x,z,y,2.20,.78,1.10,a):
        for u in (-.97,.97):
            m.taille_douce((u,.24,0),(.20,.48,.62),NOYER,BOIS,k=1,coupe=.036)
            m.taille_douce((u,.13,0),(.25,.15,.68),MIEL,BOIS,k=1,coupe=.023)
        m.taille_douce((0,.49,0),(2.16,.14,.67),MIEL,BOIS,k=1,coupe=.042)
        for u in (-.94,.94):m.poutre((u,.44,-.28),(u,1.01,-.32),.091,NOYER,BOIS)
        for i in range(5):m.taille_douce(((i-2)*.36,.79,-.29),(.25,.37,.075),INDIGO,BOIS,k=1,coupe=.023)
        m.taille_douce((0,1.02,-.32),(2.13,.12,.11),MIEL,BOIS,k=1,coupe=.031)
        coussin(m,-.64,.62,0,.62,.49,.136,ROUIL,1);coussin(m,0,.63,0,.58,.47,.14,AZUR,2);coussin(m,.64,.62,0,.55,.49,.135,VERT,3)
def carte_livre(m,x,y,z,w,l,col,ouvert=False):
    m.taille_douce((x,y+.012,z),(w,.024,l),col,BOIS,k=0,coupe=.008)
    if ouvert:
        for s in (-1,1):
            cx=x+s*w*.245
            m.taille_douce((cx,y+.033,z),(w*.48,.032,l*.94),LIN,BOIS,k=0,coupe=.006)
            for j in range(6):
                zz=z-l*.33+j*l*.105
                m.poutre((cx-w*.16,y+.050,zz),(cx+w*(.15-.025*(j%3)),y+.050,zz),.0025,NOYER,BOIS)
        m.courbe([(x,y+.054,z-l*.38),(x+.016,y+.054,z),(x+.024,y+.051,z+l*.48),(x+.03,y+.019,z+l*.52)],.006,ROUIL,ÉTOFFE,8,lisser=True)
    else:
        m.taille_douce((x,y+.031,z),(w*.90,.019,l*.90),LIN,BOIS,k=0,coupe=.004)
        m.taille_douce((x,y+.047,z),(w,.014,l),col,BOIS,k=0,coupe=.005)
        for s in (-1,1):m.poutre((x-w*.44,y+.055,z+s*l*.34),(x+w*.44,y+.055,z+s*l*.34),.005,OR,LAITON)
def malle_cartes(d,x,z,y,a):
    m=d.lot("CoffreRecitsFamiliaux","Mobilier")
    with place(d,m,x,z,y,1.74,.90,1.14,a):
        for u in (-.67,.67):
            for v in (-.26,.26):m.taille_douce((u,.085,v),(.18,.17,.17),NOYER,BOIS,k=1,coupe=.029)
        m.taille_douce((0,.40,0),(1.66,.53,.73),INDIGO,BOIS,k=0,coupe=.035)
        planche_table(m,1.70,.79,.80,MIEL,4)
        for u in (-.48,.48):
            m.taille_douce((u,.40,.366),(.39,.36,.041),NOYER,BOIS,k=1,coupe=.026)
            m.courbe([(u-.07,.42,.394),(u,.36,.425),(u+.07,.42,.394)],.016,OR,LAITON,12,lisser=True)
        carte_livre(m,-.36,.80,0,.57,.44,INDIGO,True)
        m.taille_douce((.40,.824,.02),(.58,.048,.42),NOYER,BOIS,k=0,coupe=.016)
        for u in (.115,.685):m.taille_douce((u,.874,.02),(.035,.095,.42),MIEL,BOIS,k=0,coupe=.009)
        for v in (-.185,.225):m.taille_douce((.40,.874,v),(.54,.095,.035),MIEL,BOIS,k=0,coupe=.009)
        for i,u in enumerate((.20,.39,.57)):
            m.taille_douce((u,.866,.02),(.135,.035,.23),(VERT,ROUIL,LIN)[i],BOIS,k=0,coupe=.013)
            m.fut((u,.884,.02),(u,.897,.02),.041,.039,OR,LAITON,20)
def vase(m,x,y,z,r,h,c,anse=False):
    tour(m,(x,y,z),[(0,r*.68),(.009,r*.73),(h*.23,r*.90),(h*.85,r),(h,r*.96),(h,r*.78),(h*.90,r*.78),(h*.30,r*.58),(.014,r*.50)],c,ÉMAIL,40,boucher=True,nuance=.015)
    if anse:m.courbe([(x+r*.86,y+h*.76,z),(x+r*1.35,y+h*.73,z),(x+r*1.47,y+h*.53,z),(x+r*1.30,y+h*.30,z),(x+r*.79,y+h*.24,z)],.011,c,ÉMAIL,12,lisser=True)
def bols(m,x,y,z,r,h,c,portion=True):
    tour(m,(x,y,z),[(0,r*.46),(.012,r*.56),(h*.48,r*.83),(h,r),(h+.006,r*.93),(h-.009,r*.83),(.023,r*.55),(.012,r*.05)],c,GRÈS,40,boucher=True)
    if portion:
        m.fut((x,y+.029,z),(x,y+h*.61,z),r*.48,r*.65,"947759",GRÈS,38)
        for i in range(5):
            a=i*tau/5+.33;rx=r*.34*cos(a);rz=r*.34*sin(a)
            m.boule((x+rx,y+h*.61+.006,z+rz),(.017,.010,.015),("c1a078","a98351","81936a","c3ab80","a77a57")[i],BOIS,14,9)
def vaisselle_jug(m,x,y,z):
    tour(m,(x,y,z),[(0,.09),(.025,.11),(.11,.155),(.18,.166),(.26,.11),(.31,.062),(.335,.068),(.335,.050),(.310,.047),(.19,.132),(.028,.07)],"a4ab91",ÉMAIL,44,boucher=True)
    m.courbe([(x+.11,y+.25,z),(x+.22,y+.26,z),(x+.24,y+.17,z),(x+.15,y+.09,z)],.019,"a4ab91",ÉMAIL,14,lisser=True)
def repas_famille(d,x,z,y):
    m=d.lot("TableRepasHistoires","Mobilier")
    with place(d,m,x,z,y,2.10,2.70,1.30,0):
        for u in (-.85,.85):
            for v in (-.43,.43):
                tour(m,(u,0,v),[(0,.068),(.046,.078),(.09,.057),(.39,.070),(.72,.058),(.78,.069)],NOYER,BOIS,22,boucher=True)
        for v in (-.44,.44):m.taille_douce((0,.69,v),(1.74,.19,.09),NOYER,BOIS,k=0,coupe=.026)
        planche_table(m,1.96,1.10,.88,MIEL,6)
        for u,v,col in ((-.54,.93,ROUIL),(.54,.93,INDIGO),(0,-.93,VERT)):
            for uu in (-.22,.22):
                for vv in (-.18,.18):m.taille_douce((u+uu,.22,v+vv),(.106,.44,.10),NOYER,BOIS,k=1,coupe=.018)
            m.taille_douce((u,.465,v),(.61,.11,.44),MIEL,BOIS,k=0,coupe=.026);coussin(m,u,.57,v,.49,.34,.11,col,1)
            if v>0:
                for uu in (-.22,.22):m.poutre((u+uu,.48,v+.17),(u+uu,1.14,v+.20),.075,NOYER,BOIS)
                m.taille_douce((u,.98,v+.20),(.48,.25,.085),INDIGO,BOIS,k=0,coupe=.03)
            else:m.taille_douce((u,.24,v-.17),(.48,.075,.09),MIEL,BOIS,k=0,coupe=.016)
        for u,v,i in ((-.56,.25,0),(.54,.25,1),(0,-.27,2)):
            bols(m,u,.88,v,.128 if i==2 else .15,.078,("bcaa83","9ca98d","c4ab93")[i])
            vase(m,u+( .24 if i!=1 else -.25),.88,v-(.15 if i!=2 else -.15),.066,.15,("b29e81","879b9b","d0be99")[i],True)
            m.poutre((u-.17,.887,v-.08),(u-.18,.888,v+.073),.012,NOYER,BOIS)
        vaisselle_jug(m,0,.88,.12)
        m.taille_douce((.79,.892,-.19),(.24,.024,.37),NOYER,BOIS,k=0,coupe=.012)
        for j in range(3):
            v=-.31+j*.108
            m.taille_douce((.79,.921,v),(.165,.042,.078),"b78953",BOIS,k=1,coupe=.02)
            m.taille_douce((.79,.944,v),(.14,.007,.060),"d7bb8c",BOIS,k=0,coupe=.011)
def buffet_soir(d,x,z,y,a):
    m=d.lot("BuffetVaisselleVeillee","Mobilier")
    with place(d,m,x,z,y,1.92,.82,1.96,a):
        for u in (-.89,.89):m.taille_douce((u,.91,0),(.13,1.82,.72),NOYER,BOIS,k=1,coupe=.025)
        m.taille_douce((0,.91,-.33),(1.78,1.82,.07),INDIGO,BOIS,k=0,coupe=.014)
        for yy in (.18,.82,1.39,1.83):m.taille_douce((0,yy-.045,0),(1.86,.09,.75),MIEL,BOIS,k=0,coupe=.018)
        for u in (-.59,0,.59):
            m.taille_douce((u,.45,0),(.54,.47,.64),NOYER,BOIS,k=0,coupe=.025)
            m.taille_douce((u,.47,.338),(.43,.34,.045),INDIGO,BOIS,k=1,coupe=.022)
            m.courbe([(u-.065,.47,.365),(u,.42,.396),(u+.065,.47,.365)],.017,OR,LAITON,10,lisser=True)
        for u,col in ((-.60,"b9a481"),(.51,"9caf9e")):vase(m,u,.82,0,.12,.32,col,False)
        bols(m,0,.82,0,.18,.10,"c3b088",False)
        for i in range(3):bols(m,-.58+i*.54,1.39,0,.139,.066,("aabcac","c9b797","9cafa7")[i],False)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TextilesHistoiresQuadrillage","Décor")
    with m.repere(x,y,z):
        col=(INDIGO,ROUIL,VERT)[v];m.bloc((0,.017,0),(w,.034,l),col,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.07),.038,0),(.032,.009,l-.11),OCRE,ÉTOFFE)
            m.bloc((0,.038,s*(l*.5-.07)),(w-.11,.009,.032),OCRE,ÉTOFFE)
        for i in range(4):
            for j in range(3):
                u=(i-1.5)*w*.17;v0=(j-1)*l*.24;rx=.055 if v==0 else .09
                m.face([(u-rx,.045,v0),(u,.045,v0-.088),(u+rx,.045,v0),(u,.045,v0+.088)],LIN,ÉTOFFE)
        for s in (-1,1):
            for i in range(max(1,int(w/.11))):
                u=(i+.5-int(w/.11)/2)*w/max(1,int(w/.11))
                m.poutre((u,.021,s*l*.5),(u+.006*sin(i),.012,s*(l*.5+.074)),.008,LIN,ÉTOFFE)
def couverture(m,w,l,top,col,k):
    N,M=44,52;over=.09 if k==0 else .077;rx=w*.5+over;rz=l*.5-.15;z0=-.32 if k==0 else -.26;rows=[]
    for j in range(M+1):
        v=j/M;row=[]
        for i in range(N+1):
            u=-1+2*i/N;x=rx*u*(1-.028*(max(0,(v-.84)/.16)**2));z=z0+(rz-z0)*v+.010*sin(3*pi*u)*v**5
            rr=max(0.,abs(x)-w*.5);dr=(.108 if k==0 else .097)*min(1.,rr/over)**1.45
            height=top+.026+.060*sin(pi*v)**.72*(.78+.22*sin(pi*i/N))*(.50+.50*sin((8.6 if k==0 else 6.2)*u+v*(10.3+k)))**2+.010*sin(pi*v)*(1+sin(7*pi*v+3*u))
            row.append((x,height-dr,z))
        rows.append(row)
    def normale(j,i):
        dv=Vector(rows[min(M,j+1)][i])-Vector(rows[max(0,j-1)][i]);du=Vector(rows[j][min(N,i+1)])-Vector(rows[j][max(0,i-1)])
        n=dv.cross(du).normalized();return n if n.y>0 else -n
    for j in range(M):
        for i in range(N):
            ids=[(j,i),(j+1,i),(j+1,i+1),(j,i+1)];q=[rows[jj][ii] for jj,ii in ids]
            if (Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[0])).y<0:q.reverse();ids.reverse()
            norm=[normale(jj,ii) for jj,ii in ids]
            m.face(q,melange(col,.93+.07*sin(i*.51+j*.22)+(.10 if k and (j in (6,7,24,25,42,43)) else .0)),ÉTOFFE,normales=norm)
            m.face([(x,y-.014,z)for x,y,z in reversed(q)],melange(col,.78),ÉTOFFE,normales=[-n for n in reversed(norm)])
    border=[(0,i)for i in range(N+1)]+[(j,N)for j in range(1,M+1)]+[(M,i)for i in range(N-1,-1,-1)]+[(j,0)for j in range(M-1,0,-1)]
    for n,(j,i)in enumerate(border):
        jj,ii=border[(n+1)%len(border)];a,b=rows[j][i],rows[jj][ii];m.face([a,b,(b[0],b[1]-.014,b[2]),(a[0],a[1]-.014,a[2])],melange(col,.81),ÉTOFFE)
    m.courbe([(rows[j][i][0],rows[j][i][1]+.002,rows[j][i][2])for j,i in border+[border[0]]],.005,OCRE,ÉTOFFE,7,cap=False,lisser=True)
    if k==0:
        for i in (9,19,29,39):m.courbe([(rows[j][i][0],rows[j][i][1]+.0018,rows[j][i][2])for j in range(2,M-1)],.0024,melange(col,1.14),ÉTOFFE,7,lisser=True)
    else:
        for j in (7,25,43):m.courbe([(rows[j][i][0],rows[j][i][1]+.0018,rows[j][i][2])for i in range(1,N)],.0024,melange(OCRE,.79),ÉTOFFE,7,lisser=True)
def lit_parent(d,x,z,y,a):
    m=d.lot("LitParentsHistoires","Mobilier")
    with place(d,m,x,z,y,1.80,2.44,1.43,a):
        for u in (-.78,.78):
            for v in (-1.07,1.07):
                tour(m,(u,0,v),[(0,.068),(.08,.084),(.14,.059),(.35,.064),(.53,.073),(.62,.068)],NOYER,BOIS,26,boucher=True)
            m.taille_douce((u,.43,0),(.124,.22,2.21),MIEL,BOIS,k=2,coupe=.028)
        m.taille_douce((0,.51,0),(1.69,.13,2.30),NOYER,BOIS,k=0,coupe=.028)
        m.taille_douce((0,.648,0),(1.63,.196,2.20),LIN,ÉTOFFE,k=1,coupe=.070)
        for u in (-.77,.77):m.taille_douce((u,1.0,-1.1),(.14,.80,.15),NOYER,BOIS,k=1,coupe=.033)
        m.taille_douce((0,1.08,-1.10),(1.51,.49,.11),INDIGO,BOIS,k=0,coupe=.036)
        for i,u in enumerate((-.48,0,.48)):
            m.taille_douce((u,1.08,-1.032),(.40,.35,.035),MIEL,BOIS,k=0,coupe=.020)
            m.face([(u-.09,1.08,-1.008),(u,1.20,-1.008),(u+.09,1.08,-1.008),(u,.96,-1.008)],OR,BOIS)
        coussin(m,-.40,.826,-.76,.66,.42,.16,LIN,1);coussin(m,.40,.826,-.76,.65,.42,.16,AZUR,2)
        couverture(m,1.63,2.20,.746,INDIGO,0)
def lit_enfant(d,x,z,y,a):
    m=d.lot("LitEnfantPetitTiroir","Mobilier")
    with place(d,m,x,z,y,1.20,2.25,1.24,a):
        m.taille_douce((0,.24,0),(1.10,.48,2.12),NOYER,BOIS,k=0,coupe=.048)
        for v in (-.51,.50):
            m.taille_douce((.54,.26,v),(.08,.32,.88),INDIGO,BOIS,k=0,coupe=.022)
            m.courbe([(.586,.29,v-.08),(.608,.24,v),(.586,.29,v+.08)],.015,OR,LAITON,10,lisser=True)
        m.taille_douce((0,.572,0),(1.03,.185,2.06),LIN,ÉTOFFE,k=1,coupe=.056)
        for u in (-.47,.47):m.taille_douce((u,.91,-1.03),(.13,.62,.15),MIEL,BOIS,k=1,coupe=.023)
        m.courbe([(-.48,1.03,-1.03),(-.22,1.15,-1.03),(0,1.17,-1.03),(.22,1.15,-1.03),(.48,1.03,-1.03)],.071,INDIGO,BOIS,12,lisser=True)
        for u in (-.31,0,.31):m.taille_douce((u,.89,-1.03),(.15,.43,.075),MIEL,BOIS,k=1,coupe=.023)
        coussin(m,0,.735,-.72,.79,.42,.14,LIN,4);couverture(m,1.03,2.06,.6645,ROUIL,2)

def chevet_parent(d,x,z,y,a):
    m=d.lot("ChevetParentsLecture","Mobilier")
    with place(d,m,x,z,y,.88,.62,1.24,a):
        for u in (-.34,.34):
            for v in (-.22,.22):m.taille_douce((u,.26,v),(.08,.52,.085),NOYER,BOIS,k=1,coupe=.016)
        m.taille_douce((0,.48,0),(.79,.20,.56),NOYER,BOIS,k=0,coupe=.022)
        m.taille_douce((0,.48,.29),(.69,.15,.043),INDIGO,BOIS,k=0,coupe=.017)
        m.courbe([(-.08,.48,.319),(0,.44,.34),(.08,.48,.319)],.016,OR,LAITON,10,lisser=True)
        planche_table(m,.85,.61,.66,MIEL,3)
        carte_livre(m,.16,.66,.035,.38,.38,INDIGO,True)
        tour(m,(-.27,.66,-.045),[(0,.095),(.03,.092),(.043,.061),(.16,.041),(.18,.072)],OR,LAITON,26,boucher=True)
        m.fut((-.27,.84,-.045),(-.27,1.08,-.045),.024,.018,NOYER,BOIS,20)
        for i in range(4):
            a=i*tau/4;m.poutre((-.27+.092*cos(a),.84,-.045+.092*sin(a)),(-.27+.092*cos(a),1.08,-.045+.092*sin(a)),.009,OR,LAITON)
        tour(m,(-.27,.84,-.045),[(0,.082),(.023,.077),(.192,.077),(.205,.083)],"d5c1a0",VITRE,32,boucher=True)
        tour(m,(-.27,1.047,-.045),[(0,.097),(.04,.081),(.06,.046)],OR,LAITON,28,boucher=True)
def jouet_oiseau(m,x,y,z):
    m.taille_douce((x,y+.012,z),(.20,.024,.17),NOYER,BOIS,k=0,coupe=.012)
    for u in (-.04,.04):m.fut((x+u,y+.024,z),(x+u,y+.072,z),.013,.012,OR,LAITON,16)
    m.boule((x,y+.114,z),(.066,.065,.092),VERT,BOIS,22,12)
    m.boule((x,y+.178,z+.060),(.047,.046,.048),OCRE,BOIS,22,12)
    for sign in (-1,1):
        m.boule((x+sign*.043,y+.117,z-.009),(.036,.043,.058),INDIGO,BOIS,18,10)
        m.boule((x+sign*.041,y+.184,z+.075),(.009,.009,.009),NOYER,BOIS,14,8)
    m.fut((x,y+.175,z+.101),(x,y+.173,z+.144),.022,.004,OR,LAITON,16)
    m.courbe([(x,y+.100,z-.070),(x,y+.126,z-.118),(x,y+.140,z-.133)],.021,NOYER,BOIS,10,lisser=True)
def chevet_enfant(d,x,z,y,a):
    m=d.lot("ChevetEnfantSouvenir","Mobilier")
    with place(d,m,x,z,y,.85,.63,1.04,a):
        for u in (-.31,.31):m.taille_douce((u,.30,0),(.14,.60,.48),INDIGO,BOIS,k=1,coupe=.027)
        m.taille_douce((0,.31,0),(.60,.055,.47),MIEL,BOIS,k=0,coupe=.018)
        planche_table(m,.83,.60,.67,MIEL,4)
        jouet_oiseau(m,-.20,.67,-.035);carte_livre(m,.15,.67,.045,.30,.34,ROUIL,False)
        for i in range(3):
            u=-.16+i*.14;m.taille_douce((u,.360,0),(.10,.045,.15),(LIN,VERT,ROUIL)[i],BOIS,k=0,coupe=.012)
def coffre_linge(d,x,z,y,a,v):
    m=d.lot("MallesHistoiresParentsEnfant","Mobilier")
    with place(d,m,x,z,y,1.55,.88,1.18,a):
        for u in (-.61,.61):
            for t in (-.27,.27):m.taille_douce((u,.09,t),(.15,.18,.15),NOYER,BOIS,k=1,coupe=.025)
        m.taille_douce((0,.42,0),(1.49,.62,.70),NOYER,BOIS,k=0,coupe=.036)
        m.taille_douce((0,.76,0),(1.55,.16,.76),MIEL,BOIS,k=0,coupe=.032)
        if v==0:
            for u in (-.43,.43):m.taille_douce((u,.41,.359),(.32,.44,.043),INDIGO,BOIS,k=1,coupe=.02)
            m.courbe([(-.09,.45,.391),(0,.38,.438),(.09,.45,.391)],.017,OR,LAITON,12,lisser=True)
            for i in range(3):
                yy=.84+.026+i*.046;w=.53-.024*i;l=.40-.018*i
                m.taille_douce((-.37,yy,-.024),(w,.052,l),melange(LIN,1-.08*i),ÉTOFFE,k=1,coupe=.017)
                for sg in (-1,1):m.courbe([(-.37-w*.42+j*w*.84/16,yy+.024+.003*sin(j*.7+i),-.024+sg*l*.43)for j in range(17)],.0035,VERT,ÉTOFFE,6,lisser=True)
            carte_livre(m,.35,.84,.025,.40,.43,NOYER,False)
        else:
            for u in (-.48,0,.48):m.taille_douce((u,.41,.359),(.26,.35,.043),ROUIL,BOIS,k=1,coupe=.019)
            m.fut((0,.42,.383),(0,.42,.408),.028,.028,OR,LAITON,24)
            m.taille_douce((-.32,.865,.015),(.57,.05,.42),NOYER,BOIS,k=0,coupe=.015)
            for u in (-.602,-.038):m.taille_douce((u,.922,.015),(.036,.096,.42),MIEL,BOIS,k=0,coupe=.01)
            for t in (-.19,.22):m.taille_douce((-.32,.922,t),(.52,.096,.038),MIEL,BOIS,k=0,coupe=.009)
            for i,u in enumerate((-.49,-.32,-.15)):m.taille_douce((u,.912,.015),(.12,.045,.23),(INDIGO,ROUIL,VERT)[i],BOIS,k=0,coupe=.014)
            coussin(m,.38,.91,.01,.46,.39,.14,AZUR,7)
def banc_entree(d,x,z,y,a):
    m=d.lot("BancRetourHistoires","Mobilier")
    with place(d,m,x,z,y,1.67,.68,.94,a):
        for u in (-.69,.69):m.taille_douce((u,.28,0),(.17,.56,.59),NOYER,BOIS,k=1,coupe=.022)
        planche_table(m,1.64,.64,.63,MIEL,4)
        for u in (-.42,.41):
            m.taille_douce((u,.20,0),(.62,.31,.52),INDIGO,BOIS,k=0,coupe=.027)
            m.courbe([(u-.08,.21,.272),(u,.16,.32),(u+.08,.21,.272)],.016,OR,LAITON,12,lisser=True)
        coussin(m,-.41,.70,0,.57,.45,.124,ROUIL,3);carte_livre(m,.41,.63,0,.32,.28,VERT,False)
def panneau(d,x,z,y,a,v):
    m=d.lot("CadresHistoiresAbstraites","Décor")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,.01),(.69,.47,.037),NOYER,BOIS,k=0,coupe=.017)
        m.taille_douce((0,0,.035),(.60,.38,.018),LIN,BOIS,k=0,coupe=.012)
        if v==0:
            m.face([(-.25,-.11,.046),(-.09,.12,.046),(.04,-.11,.046)],INDIGO,BOIS)
            m.face([(-.05,-.11,.047),(.12,.07,.047),(.25,-.11,.047)],VERT,BOIS)
            m.fut((.20,.10,.043),(.20,.10,.055),.047,.047,OCRE,BOIS,24)
        else:
            for i in range(3):
                u=(i-1)*.15;m.poutre((u,-.12,.045),(u,.11,.045),.012,NOYER,BOIS)
                for s in (-1,1):m.face([(u,.01,.046),(u+s*.071,.071,.046),(u,.09,.046)],VERT,BOIS)
        for u in (-.24,.24):m.fut((u,.185,.029),(u,.185,.042),.009,.009,OR,LAITON,12)

def coupe_rectangle_ouvert(a,b,xlo,xhi,zlo,zhi):
    t0,t1=0.,1.
    for u,v,lo,hi in ((a[0],b[0],xlo,xhi),(a[1],b[1],zlo,zhi)):
        delta=v-u
        if delta==0:
            if not lo<u<hi:return False
            continue
        r,s=sorted(((lo-u)/delta,(hi-u)/delta));t0=max(t0,r);t1=min(t1,s)
        if t0>=t1:return False
    return t0<t1

def chemin(d,entries):
    """Same conservative AABB+flight routing strategy as tested ordinary E rooms."""
    radius=.395;step=.13
    from functools import lru_cache
    @lru_cache(maxsize=120000)
    def libre(x,z,y):
        if A-.53<x<B+.53 and ZA-.79-.53<z<ZA+.79+.53:return False
        if not any(abs(yy-y)<.02 and abs(x-cx)<=w/2+.001 and abs(z-cz)<=dep/2+.001 for cx,cz,w,dep,yy in d.plan["pieces"]):return False
        for cx,cz,w,dep,lo,h in d.plan["murs"]:
            if lo+h>=y+.025 and lo<y+1.79 and max(abs(x-cx)-w/2,0)**2+max(abs(z-cz)-dep/2,0)**2<radius**2:return False
        return True
    def segment(a,b,y):
        if coupe_rectangle_ouvert(a,b,A-.53,B+.53,ZA-.79-.53,ZA+.79+.53):return False
        n=max(1,math.ceil(math.dist(a,b)/.08))
        return all(libre(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,y)for i in range(n+1))
    def chercher(a,b,y):
        if not libre(*a,y) or not libre(*b,y):raise ValueError(f"Station bloquée {a} -> {b} au niveau {y}")
        if segment(a,b,y):return [b]
        def tokey(q):return tuple(round(v/step)for v in q)
        def xy(k):return (k[0]*step,k[1]*step)
        def near(q):
            ix,iz=tokey(q);cand=[(ix+i,iz+j)for i in range(-2,3)for j in range(-2,3)]
            ok=[k for k in cand if segment(q,xy(k),y)]
            if not ok:raise ValueError("Grille inaccessible "+str(q))
            return min(ok,key=lambda k:math.dist(q,xy(k)))
        start,goal=near(a),near(b); costs={start:0};prev={};queue=[(0,start)]
        while queue:
            _,k=heapq.heappop(queue)
            if k==goal:break
            for i,j in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)):
                q=k[0]+i,k[1]+j
                if not segment(xy(k),xy(q),y):continue
                g=costs[k]+math.hypot(i,j)
                if g<costs.get(q,math.inf):
                    costs[q]=g;prev[q]=k;heapq.heappush(queue,(g+math.dist(q,goal),q))
        if goal not in costs:raise ValueError(f"Trajet impossible {a} {b}")
        kk=[goal]
        while kk[-1]!=start:kk.append(prev[kk[-1]])
        pts=[a]+[xy(k)for k in kk[::-1]]+[b]
        out=[];curr=pts[0];i=1
        while i<len(pts):
            j=i
            while j+1<len(pts) and segment(curr,pts[j+1],y):j+=1
            out.append(pts[j]);curr=pts[j];i=j+1
        return out
    route=[];lower=[(x,z)for _,x,z,y in entries if abs(y)<.01];upper=[(x,z)for _,x,z,y in entries if abs(y-H)<.01]
    lower.append((A-.72,ZA));upper.insert(0,(B+.72,ZA))
    route.append([*lower[0],0])
    for a,b in zip(lower,lower[1:]):route.extend([[x,z,0]for x,z in chercher(a,b,0)])
    route.extend([[A,ZA,0],[B,ZA,H],[B+.72,ZA,H]])
    for a,b in zip(upper,upper[1:]):route.extend([[x,z,H]for x,z in chercher(a,b,H)])
    route.extend([[x,z,H]for x,z in chercher(upper[-1],upper[0],H)])
    route.extend([[B,ZA,H],[A,ZA,0],[A-.72,ZA,0]])
    route.extend([[x,z,0]for x,z in chercher(lower[-1],lower[0],0)])
    d.plan["parcours"]=route
    print(KEY,"route",len(route),"points; AABB",flush=True)
def construire(cle=KEY):
    d=Maison(ID,NOM,"Maison des histoires du soir, E00203",ANCHOR,NORMAL,ambiance="logis",recul=2.10)
    d.plan.update(court=NOM,superpose=True,largeur_entree=1.34,largeur_sortie=1.34,portee=3.0,accueil=1.88,
        orientation_accueil=atan2(5.18,3.20-1.88),regard=atan2(1.52-1.67,hypot(5.18,3.20-1.88)),
        eclairage={"fond":"d8c9ae","ambiant":"e4d7be","energie":.34,"brume":"d8c8b0","densite":.0021,"lueur":.38})
    architecture(d)
    theatre(d,-5.18,-3.20,0,-pi/2);assise_contes(d,-2.50,-3.20,0,pi/2);malle_cartes(d,-6.40,-5.67,0,-pi/2)
    repas_famille(d,3.72,-3.45,0);buffet_soir(d,6.60,-5.02,0,pi/2);banc_entree(d,3.72,-.78,0,pi)
    panneau(d,-4.64,-.20,1.45,pi,0);panneau(d,4.64,-.20,1.45,pi,1)
    panneau(d,-7.526,-.95,1.40,-pi/2,1);panneau(d,7.526,-.95,1.40,pi/2,0)
    tapis(d,-3.64,-3.20,0,1.0,2.45,0);tapis(d,.90,-3.45,0,1.40,2.82,1)
    lit_parent(d,-4.18,-2.36,H,pi);chevet_parent(d,-6.05,-2.58,H,-pi/2)
    lit_enfant(d,4.36,-2.37,H,pi);chevet_enfant(d,6.02,-2.48,H,pi/2)
    coffre_linge(d,-6.03,-5.54,H,-pi/2,0);coffre_linge(d,6.00,-5.49,H,pi/2,1)
    panneau(d,-4.64,-.20,H+1.95,pi,1);panneau(d,4.64,-.20,H+1.95,pi,0)
    panneau(d,-7.526,-.92,H+1.58,-pi/2,0);panneau(d,7.526,-.92,H+1.58,pi/2,1)
    tapis(d,-2.35,-2.32,H,1.30,2.20,2);tapis(d,2.91,-2.32,H,1.32,2.18,0);tapis(d,0,-5.81,H,2.48,1.72,1)
    for x,z,p,t,r,e in [(0,-2.08,H,"eee3c5",4.4,1.14),(-4.65,-3.20,H,"ffd6a2",4.3,1.92),(-5.20,-5.67,H,"f4e3be",3.9,1.30),(3.72,-3.45,H,"f7d8b4",4.5,1.55),(5.80,-5.10,H,"ecdcc4",3.8,1.18),(0,-6.0,H,"ead7aa",4.2,1.22),(-4.18,-2.36,H+U,"f2dcbc",4.2,1.36),(4.36,-2.37,H+U,"e4e6d3",4.2,1.29),(-5.70,-5.40,H+U,"e5d8c0",3.8,1.15),(5.70,-5.40,H+U,"e7dfc3",3.8,1.22),(0,-5.82,H+U,"edd8b8",4.1,1.19)]:
        bas=p-(.44 if p==H else .288);haut=p-(.301 if p==H else .175)
        # Socle bois véritable, relié au plancher/plafond et capuchon engagé 5 mm.
        d.lot("Solives","Charpente").taille_douce((x,(bas+haut)*.5,z),(.32,haut-bas,.32),NOYER,BOIS,k=0,coupe=.004)
        suspension(d,x,z,p-.83,bas+.004,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    entries=[("Arrivée",0,-1.88,0),("Théâtre", -3.63,-3.20,0),("Coffret histoires",-4.89,-5.67,0),("Banc écoute",-1.36,-3.20,0),("Repas",2.05,-3.45,0),("Buffet",5.24,-5.02,0),("Retour",2.04,-1.40,0),
         ("Chambre enfant",2.80,-2.37,H),("Chevet enfant",5.35,-3.93,H),("Linge enfant",4.73,-5.49,H),("Galerie",0,-5.81,H),("Chambre parents",-2.70,-2.36,H),("Chevet parents",-4.90,-4.04,H),("Linge parents",-4.64,-5.54,H)]
    for n,x,z,y in entries:d.repere(n,x,z,y)
    vues=[("entree",(0,1.67,-1.88),(-5.18,1.52,-3.20),73),("theatre",(-3.63,1.67,-3.20),(-5.18,1.50,-3.20),72),
          ("coffret",(-4.89,1.67,-5.67),(-6.40,.90,-5.67),68),("banc",(-1.36,1.67,-3.20),(-2.50,.65,-3.20),68),
          ("repas",(2.05,1.67,-3.45),(3.72,.98,-3.45),70),("buffet",(5.24,1.67,-5.02),(6.60,1.10,-5.02),68),("retour",(2.04,1.67,-1.40),(3.72,.70,-.78),69),
          ("montee",(A-.72,1.67,ZA),(0,2.1,ZA),70),("galerie",(0,H+1.67,-5.81),(3.6,H+1.00,-2.4),75),
          ("enfant",(2.80,H+1.67,-2.37),(4.36,H+.83,-2.37),68),("chevet-enfant",(5.35,H+1.67,-3.93),(6.02,H+.83,-2.48),62),
          ("linge-enfant",(4.73,H+1.67,-5.49),(6.00,H+.98,-5.49),67),("parents",(-2.70,H+1.67,-2.36),(-4.18,H+.93,-2.36),69),("chevet-parents",(-4.90,H+1.67,-4.04),(-6.05,H+.87,-2.58),64),("linge-parents",(-4.64,H+1.67,-5.54),(-6.03,H+.98,-5.54),68),
          ("detail-silhouettes",(-3.63,1.67,-3.20),(-5.08,1.60,-3.20),50),("detail-rideau",(-3.63,1.67,-2.62),(-5.08,1.95,-2.26),48),
          ("detail-cartes",(-4.89,1.67,-5.67),(-6.25,.87,-5.45),46),("detail-banc",(-1.36,1.67,-3.20),(-2.50,.62,-3.20),47),
          ("detail-repas",(2.05,1.67,-3.45),(3.56,.94,-3.45),46),("detail-buffet",(5.24,1.67,-5.02),(6.50,1.25,-5.02),48),
          ("detail-lits-enfant",(2.80,H+1.67,-2.37),(4.36,H+.74,-2.37),46),("detail-jouet",(5.35,H+1.67,-3.93),(6.01,H+.78,-2.48),44),
          ("detail-linge-enfant",(4.73,H+1.67,-5.49),(5.95,H+.96,-5.49),46),
          ("detail-lit-parents",(-2.70,H+1.67,-2.36),(-4.18,H+.78,-2.36),48),("detail-carnet",(-4.90,H+1.67,-4.04),(-5.95,H+.78,-2.58),48),
          ("detail-souvenirs",(-4.64,H+1.67,-5.54),(-5.98,H+.96,-5.54),47)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    chemin(d,entries);return d
def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00203");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie);q=sortie/"jeu/monde/interieurs_001_additions";q.mkdir(parents=True,exist_ok=True)
    (q/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
