"""Galeries d'eau du 004. Les maçonneries suivent les contours du plan.
Le dessin de chaque étage varie avec l'usage des pièces et des canaux.
Exécution sous Blender, après granit_plan.py.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fabrique_blender import *
from ascension_blender import chiffre

OCRE="c68752"
GIVRE="81d5ff"
PIERRE="8e9ba8"
FOND="273749"
ACIER="426078"
CHUTE="80bace"
DORURE="e8b465"
OPALE="cad6d5"
NOIR="13232c"


def q(p,h=0.):
    return point(p[0],h,p[1])


def cap(u):
    return atan2(u.z,u.x)


def roue(o,p,u,v,r,metal,cristal,nb=8,moyeu=True):
    for facteur,ep,ton,mat in [(1.,.049,metal,CUIVRE),(.872,.017,cristal,LAMPE),
                               (.788,.022,metal,LAITON),(.25,.041,metal,LAITON)]:
        anneau(o,p,u,v,r*facteur,r*ep,ton,mat,32)
    w=u.cross(v)
    for k in range(nb):
        a=tau*k/nb
        e=u*cos(a)+v*sin(a)
        o.poutre(p+e*r*.24,p+e*r*.948,.052*r,metal,FER)
        o.fut(p+e*r,p+e*r+w*.071*r,.045*r,.022*r,cristal,ÉMAIL,6)
    if moyeu:
        disque(o,p,w,.224*r,.185*r,ACIER,FER)
        disque(o,p+.076*r*w,w,.133*r,.134*r,cristal,LAMPE,8)


def gemme(o,p,axe,r,h,c=GIVRE,taille=6):
    o.fut(p-axe*h*.433,p-axe*h*.204,r*.037,r,c,LAMPE,taille,nuance=.14)
    o.fut(p-axe*h*.204,p+axe*h*.251,r,r*.936,c,LAMPE,taille,nuance=.24)
    o.fut(p+axe*h*.251,p+axe*h*.567,r*.936,r*.053,c,LAMPE,taille,nuance=.35)


def chapiteau(o,p,u,r,ton,metal):
    for dep,largeur,hauteur,c,m in [
        (0.,1.31,.123,ton,BLOC),(.113,1.08,.105,metal,LAITON),(.19,.984,.115,ton,BLOC)]:
        o.bloc(p+Y*dep,(r*largeur,hauteur,r*largeur),c,m,equerre(u))


def applique(o,var):
    teinte=[GIVRE,"ffd092","f49d7a","b4fff3","d5a5ff"][var]
    m=[ACIER,"905034","696472",JADE,"86644c"][var]
    o.taille_douce(point(0,0,.053),(.253,.99,.126),m,FER)
    imb=point(0,-.18,.324)
    for s in (-1,1):
        o.poutre(point(.04*s,-.41,.039),imb+X*.102*s,.047,m,FER)
        o.fut(imb+X*(s*.148),imb+Y*.464+X*(s*.148),.015,.009,DORURE,LAITON,6)
    o.poutre(imb-X*.12,imb+X*.12,.028,OR,CUIVRE)
    for t in (0.,.42):
        o.fut(imb+Y*t,imb+Y*(t+.094),.181 if not t else .13,.135 if not t else .185,m,FER,8)
        disque(o,imb+Y*(t+.062),Y,.178,.018,OR,LAITON)
    gemme(o,imb+Y*.27,Y,.118,.472,teinte)
    o.fut(imb+Y*.48,imb+Y*.673,.192,.019,m,LAITON,8)
    o.fut(imb,imb-Y*.113,.133,.042,OR,LAITON,7)
    for x in (-.058,.058):
        disque(o,point(x,.417,.112),Z,.022,.053,OR,LAITON,6)


def support(o):
    # Le long d'une droite de parement, +Z pointe vers la pièce.
    for y,h,d,c,mat in [(.114,.228,.181,FOND,BLOC),(.312,.169,.115,ACIER,GRÈS),
                         (.412,.044,.127,OR,CUIVRE),(.452,.026,.097,FOND,FER),
                         (3.008,.06,.062,ACIER,FER),(3.088,.027,.063,OR,CUIVRE),
                         (3.812,.397,.156,ACIER,GRÈS),(4.07,.126,.225,PIERRE,BLOC),
                         (4.208,.176,.283,FOND,BLOC)]:
        o.bloc(point(0,y,d*.41),(1.,h,d),c,mat)


def pilastre(o):
    o.taille_douce(point(0,2.088,.039),(.378,3.669,.309),PIERRE,BLOC)
    for x in [-.101,0.,.101]:
        o.fut(point(x,.713,.188),point(x,3.39,.188),.045,.038,ACIER,GRÈS,8)
    for y,l,e,d,c,m in [(.208,.575,.416,.449,FOND,BLOC),(.474,.528,.116,.398,ACIER,GRÈS),
                       (.577,.416,.089,.323,OR,LAITON),(3.423,.473,.101,.368,OR,CUIVRE),
                       (3.56,.551,.173,.458,PIERRE,BLOC),(3.751,.708,.15,.517,FOND,BLOC)]:
        o.bloc(point(0,y,.077),(l,e,d),c,m)
    for s in [-1,1]:
        o.poutre(point(s*.087,3.631,.164),point(s*.431,4.16,.22),.117,ACIER,BLOC)


def panneau(o,j):
    # Les reliefs sont lisibles sur les deux courbes du labyrinthe.
    # Pour les sculptures en creux, le joint sombre est une feuillure.
    m=[ACIER,OCRE,JADE,"71576f","657670",FOND][j%6]
    c=[GIVRE,"ffd092","a9fff1","ee97a6","96dbef","a295ef"][j%6]
    o.taille_douce(point(0,1.471,.013),(1.691,1.852,.073),FOND,GRÈS)
    o.taille_douce(point(0,1.523,.062),(1.47,1.78,.057),NOIR,BLOC)
    o.bloc(point(0,.558,.107),(1.937,.137,.258),ACIER,BLOC)
    centre=point(0,2.329,.082)
    for i in range(12):
        a,b=i*pi/12,(i+1)*pi/12
        o.face([centre,centre+X*(.791*cos(a))+Y*(.527*sin(a)),centre+X*(.791*cos(b))+Y*(.527*sin(b))],NOIR,GRÈS)
    cintre(o,centre+Z*.013,X,Z,.78,.529,.136,.146,PIERRE,BLOC,13,claveaux=True,cle=.046)
    for s in (-1,1):
        o.bloc(point(.852*s,1.432,.085),(.133,1.802,.153),PIERRE,BLOC)
        o.bloc(point(.856*s,2.288,.114),(.213,.118,.194),m,LAITON)
    if j in (0,5):
        roue(o,point(0,1.713,.148),X,Y,.6,m,c,10 if not j else 5)
        for i in range(-2,3):
            o.fut(point(i*.193,.689,.111),point(i*.193,1.008,.111),.023,.024,m,FER,5)
    elif j in (1,4):
        for i in range(-4,5):
            p=point(.15*i,.632,.123)
            h=1.978-.017*i*i
            o.fut(p,p+Y*h,.024,.021,m,FER,5)
            if j==4: gemme(o,p+Y*(.989+.361*sin(3.41*i)),Y,.066,.671+.112*sin(i),c)
        for y in [1.01,2.227]:
            o.bloc(point(0,y,.151),(1.49,.051,.056),OR,LAITON)
        if j==1:
            anneau(o,point(0,1.694,.132),X,Y,.328,.04,DORURE,CUIVRE,24)
            gemme(o,point(0,1.67,.183),Y,.127,.477,c)
    elif j==2:
        for i in range(7):
            a=pi*(i+1)/8
            p=point(0,.88,.14)
            t=p+X*(.824*cos(a))+Y*(1.71*sin(a))
            o.fut(p,t,.031,.053,m,CUIVRE,7)
            o.boule(t,(.073,.089,.078),c,LAMPE)
        rosace(o,point(0,1.03,.174),X,Y,.261,OPALE,ÉMAIL)
    else:
        for k in (-1,1):
            for i in (0,1,2):
                u=point(0,.593,.113)
                a=u+X*(k*.252)+Y*(.473+i*.21)
                b=a+X*(k*.306)+Y*(.392+i*.115)
                o.courbe([u,a,b,b+Y*.417],[.061,.042,.023,.012],OCRE,ROC,6)
                o.boule(b+Y*.417,(.058,.064,.061),c,LAMPE)
        anneau(o,point(0,2.052,.129),X,Y,.251,.042,m,FER,18)
        gemme(o,point(0,2.04,.158),Y,.11,.327,c)


def doubleau(o,j):
    # Demi-portée de deux mètres, mise à l'échelle sur la largeur relevée.
    pierre=[PIERRE,"aa9683","899792","a48278","847393"][j]
    fond=[FOND,"774736","3b7475","653148","514157"][j]
    for s in [-1,1]:
        a=point(s*1.908,0,0)
        o.bloc(a+Y*1.33,(.28,2.66,.541),pierre,BLOC)
        for h,x,y,z,c,m in [(.173,.458,.346,.69,fond,BLOC),(.406,.381,.13,.61,OR,CUIVRE),
            (2.31,.329,.082,.574,fond,FER),(2.47,.456,.215,.732,pierre,BLOC)]:
            o.bloc(a+Y*h,(x,y,z),c,m)
        for x in (-.067,.067):
            o.fut(a+X*x+Y*.44-Z*.28,a+X*x+Y*2.35-Z*.28,.033,.031,fond,FER,6)
    p=Y*2.534
    for s in (-1,1):
        cintre(o,p+Z*(s*.212),X,Z,1.754,1.14,.242,.126,pierre,BLOC,17,claveaux=True,cle=.052)
        anneau(o,p+Z*(s*.278),X,Y,1.825,.022,OR,LAITON,24,0.,pi,1.211)
    cintre(o,p,X,Z,1.762,1.152,.174,.365,fond,GRÈS,17)
    for s in (-1,1):
        o.poutre(Y*3.84+X*(s*.183),Y*4.156+X*(s*1.802),.226,fond,GRÈS,.395)
    o.bloc(Y*4.184,(4.081,.241,.624),pierre,BLOC)
    if j in [0,2]:
        for xi in (-1.,1.):
            for x in (1.32,1.54,1.77):
                o.fut(point(xi*x,4.16,.0),point(xi*x,2.91+(1.77-x),0.),.048,.042,OR,LAITON,8)
    elif j==1:
        for x in (-1.,1.):
            anneau(o,point(x*1.31,3.821,0.),X,Y,.282,.041,OR,CUIVRE,12)
    elif j==3:
        for s in (-1.,1.):
            roue(o,point(s*1.52,3.833,.0),X,Y,.339,OCRE,"ffada5",6)
    elif j==4:
        for x in [-1.742,-1.424,1.424,1.742]:
            gemme(o,point(x,3.743,0.),Y,.166,.594,"cebcff")


def lustre(o,j):
    m=[ACIER,OCRE,JADE,"904651","806085"][j]
    c=[GIVRE,"ffcd82","afeedd","ff876b","d1b3ff"][j]
    disque(o,Y*(-.017),Y,.93,.144,m,FER,12)
    for r in (.362,.784,.91):
        anneau(o,Y*(-.107),X,Z,r,.042,OR,LAITON,24)
    for k in range(8):
        u=radial(tau*k/8)
        p=.697*u
        h=.414+.144*(k%2)
        o.fut(p,p-Y*h,.026,.017,OR,LAITON,6)
        o.fut(p-Y*h,p-Y*(h+.17),.042,.118,m,CUIVRE,6)
        gemme(o,p-Y*(h+.25),-Y,.089,.264,c)
        o.poutre(p-Y*h,-Y*.368,.043,m,FER)
    gemme(o,-Y*.688,-Y,.206,.721,c,8)
    anneau(o,Y*(-.477),X,Z,.709,.032,m,CUIVRE,24)


def rose(o):
    for r,teinte in ((.987,FOND),(.876,OR),(.286,OR)):
        anneau(o,Y*.009,X,Z,r,.01,teinte,CUIVRE,48)
    for k in range(12):
        u,_,v=rotation(k*tau/12)
        a,b,c=u*.193,u*.514,u*(.971 if k%3==0 else .831)
        for s in (-1,1):
            # Le demi-losange s’arrête sur a-c. Le point b est sur cette même arête.
            o.face([p+Y*.008 for p in (a,b+v*(.111*s),c)],ACIER if s<0 else OPALE,ÉMAIL)


def guide(o):
    for s in (-1,1):
        a=point(s*.361,.012,.208)
        b=point(0,.012,-.184)
        o.poutre(a,b,.032,OR,LAITON,.087)
        o.poutre(a+Z*.099,b+Z*.099,.018,"b9fcff",LAMPE,.028)
        o.poutre(a+Z*.196,b+Z*.196,.012,ACIER,FER,.046)


def banque(mat):
    objets=[]
    def faire(nom,fonction,*args):
        o=Lot(nom,groupe="Ornements")
        fonction(o,*args)
        objets.append(o.finir(mat))
    faire("Corniche",support)
    faire("Colonnette",pilastre)
    faire("Vent",rose)
    faire("Amont",guide)
    for i in range(5):
        faire("Verre%d"%i,applique,i)
        faire("Arc%d"%i,doubleau,i)
        faire("Opaline%d"%i,lustre,i)
    for i in range(6): faire("Niche%d"%i,panneau,i)
    return objets

def ligne_pleine(o,a,b,h,epaisseur,ton,mat=GRÈS):
    u=(b-a).normalized()
    o.bloc((a+b)*.5+Y*(h*.5),((b-a).length+.015,h,epaisseur),ton,mat,equerre(u))


def arrondi(liste):
    return [round(float(t),5) for t in liste]


def marches(g):
    e=g.d["spirale"]
    n=e["marches"]
    m=g.n==20
    h=g.d["cotes"][-1]
    centre=q(e["centre"])
    r=e["rayon"]
    largeur=e["largeur"]
    r0,r1=r-.5*largeur,r+.5*largeur
    o,c=g.lot("Escalier"),g.c
    def a(i):
        return pi*.5-i*2.5*tau/n if m else -pi*.5+i*tau/n
    def p(i,d,y=0.):
        return centre+Y*y+radial(a(i))*d
    def monter(i):
        return i*h/n
    # Le plan donne le bord où commence la volée. L'appui suit les
    # contremarches au demi-pas, sur la pente exacte des plans de coupe.
    for i in range(n):
        y=monter(i+.5)
        ton=melange(g.pierre,.959+.084*sin(i*9.161))
        bas=monter(i)-.293
        t=[p(k,d,y) for k,d in ((i,r0-.073),(i+1,r0-.073),(i+1,r1),(i,r1))]
        o.face(t,ton,BLOC)
        contact=[p(k,d,monter(k)) for k,d in ((i,r0-.08),(i+1,r0-.08),(i+1,r1),(i,r1))]
        c.face(contact,PIERRE)
        dessous=[v-Y*(y-bas) for v in t]
        o.face(dessous[::-1],melange(g.pierre,.551),GRÈS)
        for k in range(4):
            j=(k+1)%4
            o.face([t[j],t[k],dessous[k],dessous[j]],melange(ton,.739),GRÈS)
        o.poutre(t[0]+Y*.003,t[3]+Y*.003,.026,g.metal,LAITON,.061)
        o.poutre(t[0]+Y*.018,t[0].lerp(t[3],.19)+Y*.018,.033,g.lueur,LAMPE)
        if i%2==0 and (not m or i>0):
            pied=p(i,r1-.08,monter(i))
            o.fut(pied-Y*.163,pied+Y*.879,.049,.043,FOND,FER,8)
            for s in (.148,.738):
                disque(o,pied+Y*s,Y,.072,.064,g.metal,LAITON,8)
        # Garde-corps plein pour le contact, ajouré dans le décor.
        e0,e1=p(i,r1,monter(i)),p(i+1,r1,monter(i+1))
        if not m or i>0: c.face([e0-Y*.16,e1-Y*.16,e1+Y*.925,e0+Y*.925],FOND)
    for decal,rayon,ton,mat in ((.918,.078,g.metal,LAITON),(.321,.031,ACIER,FER),(.766,.033,ACIER,FER),(-.231,.085,FOND,GRÈS)):
        pts=[p(j,r1-.08,monter(j)+decal) for j in range(1 if m else 0,n+1)]
        o.courbe(pts,rayon,ton,mat,8,lisser=True)
    if m:
        depart=p(1,r1-.08,monter(1))
        o.fut(depart-Y*.238,depart+Y*1.04,.082,.062,g.metal,FER,10)
        o.boule(depart+Y*1.086,(.104,.097,.104),GIVRE,LAMPE,10)
    # Noyau habillé de nervures et de jours. Le cylindre du contact
    # se prolonge sur l'arrivée pour exclure le vide central au retour.
    o.fut(centre,centre+Y*(h+3.1),r0-.085,r0-.085,melange(g.pierre,.72),CHAUX,24)
    c.fut(centre,centre+Y*(h+3.1),r0+.046,r0+.046,FOND,BLOC,24)
    for j in range(12):
        v=radial(j*tau/12)
        u=Y.cross(v)
        o.fut(centre+v*(r0-.088),centre+v*(r0-.088)+Y*(h+2.94),.116,.112,g.metal if j%3==0 else PIERRE,GRÈS,8)
        if j%3==0:
            a0=centre+v*(r0+.026)+u*.061
            o.poutre(a0,a0+Y*(h+2.997),.02,g.lueur,LAMPE)
    for j in range(0,n+1,7 if not m else 8):
        v=radial(a(j))
        u=Y.cross(v)
        f=centre+Y*(monter(j)+1.793)+v*(r0+.068)
        g.pose("Verre%d"%g.style,f,cap(u),.661)
        g.feu(f+v*.494,g.lueur,4.72,1.739)
    v=radial(a(n))
    axe=X*(-1. if m else 1.)
    haut=centre+v*r+Y*h
    porte=haut+axe*1.684
    for lot in (c,o):
        lot.bloc(haut+axe*.874-Y*.164,(1.83,.328,largeur),g.pierre,BLOC)
    g.seuil(porte,-axe,5 if m else g.n+1,ferme=m)
    g.feu(haut+Y*2.31,"f7f3ff" if m else g.lueur,5.1,2.1)
    if not m:
        # Puits au-dessus de la trémie, hors du masque du plafond plat.
        p0=centre+Y*4.29
        for j in range(56):
            u,v=[radial(k*tau/56) for k in [j,j+1]]
            A,B=p0+4.431*u,p0+4.431*v
            o.face([A,A+Y*3.746,B+Y*3.746,B],melange(g.pierre,.84),CHAUX)
            if j%4==0:
                o.fut(A,A+Y*3.74,.139,.109,g.metal,FER,7)
                o.poutre(A+Y*3.149,p0+Y*3.648,.109,g.metal,FER)
            if j%7==0:
                g.pose("Verre%d"%g.style,A-u*.117+Y*1.53,cap(u)+pi*.5,1.227)
        disque(o,p0+Y*3.741,Y,4.633,.13,FOND,GRÈS,56)
        for y,r,t,matiere in [(4.187,4.47,FOND,GRÈS),(4.33,4.359,g.metal,LAITON),
                             (7.331,4.37,g.metal,CUIVRE),(7.498,4.31,g.lueur,LAMPE)]:
            anneau(o,centre+Y*y,X,Z,r,.096,t,matiere,56)
    g.feu(centre+Y*3.9,g.lueur,8.35,2.5)
    g.pose("Vent",centre,0.,(4.128,1.,4.128))


class Galerie:
    def __init__(self,b):
        self.b=b
        self.d=d=b["plan"]
        self.n=n=d["numero"]
        self.r=Random(47313+113*n)
        self.objets=[]
        self.c=self.lot("Appuis","Contacts")
        self.base=self.lot("Relief")
        self.s=self.lot("Parois")
        self.pierre,self.metal,self.lueur=d["pierre"],b["metal"],d["lueur"]
        self.style=[0,1,2,1,0,1,3,2,0,1,4,0,2,3,1,0,2,4,0,0][n-1]
        self.panneau=[0,2,1,5,4,1,3,2,1,0,4,2,0,2,5,0,3,4,5,0][n-1]
        self.h=16.78 if n==20 else 4.29
        self.depart=q(d["bas"])
        self.fin=q(d["spirale"]["centre"])
        self.lampes=[]

    def lot(self,nom,groupe=None):
        o=Lot(nom+"_"+self.d["cle"],self.d["centre"],groupe=groupe or self.d["cle"])
        self.objets.append(o)
        return o

    def pose(self,nom,p,angle=0.,taille=1.):
        if isinstance(taille,(float,int)): taille=(taille,)*3
        self.d["motifs"].setdefault(nom,[]).append(arrondi([*p,angle,*taille]))

    def feu(self,p,c,portee,energie,frequence=.0):
        self.d["lumieres"].append([*arrondi(p),c,*arrondi((portee,energie,frequence))])

    def seuil(self,p,v,n,ferme=False,bas=False):
        o,c=self.s,self.c
        u=Y.cross(v)
        axes=equerre(u)
        ton=ACIER if ferme else self.metal
        lumiere="a7bdc2" if ferme else self.lueur
        for lot in (c,o):
            lot.bloc(p+Y*1.17,(1.998,2.347,.227),FOND,GRÈS,axes)
        for s in (-1,1):
            a=p+u*s*.47+Z*0.+v*.086
            o.taille_douce(a+Y*1.075,(.913,2.138,.117),ton,FER if ferme else GRAVURE,axes)
            o.bloc(a+Y*1.039+v*.069,(.664,1.592,.038),FOND,BLOC,axes)
            for x in (-.268,.268):
                o.bloc(a+Y*1.064+v*.092+u*x,(.037,1.548,.061),ton,LAITON,axes)
            b=p+u*s*1.031+v*.049
            o.taille_douce(b+Y*1.167,(.228,2.374,.381),self.pierre,BLOC,axes)
            for y in (.16,2.166):
                o.bloc(b+Y*y,(.309,.27,.468),ton,FER,axes)
            for y in (.274,1.84):
                o.bloc(a+Y*y+v*.128,(.873,.061,.046),DORURE,LAITON,axes)
            anneau(o,a-u*s*.241+Y*.945+v*.167,u,Y,.096,.021,OR,LAITON,15)
            o.fut(b+v*.19+Y*.391,b+v*.19+Y*1.976,.021,.022,lumiere,LAMPE,7)
        o.bloc(p+Y*2.448,(2.456,.482,.499),FOND,BLOC,axes)
        o.bloc(p+Y*2.715,(2.719,.101,.623),ton,LAITON,axes)
        chiffre(o,p+Y*2.444+v*.31,u,n,lumiere)
        roue(o,p+Y*1.478+v*.236,u,Y,.319,DORURE,lumiere,5 if ferme else 7)
        if ferme:
            for s in (-1,1):
                o.poutre(p+v*.364+Y*(.37 if s<0 else 1.329)-u*.741,
                         p+v*.364+Y*(1.329 if s<0 else .37)+u*.741,.073,PIERRE,FER)
        if bas:
            o.bloc(p+Y*3.483-v*.035,(2.476,1.569,.262),self.pierre,CHAUX,axes)
            for s in (-1,1):
                self.pose("Verre%d"%self.style,p+Y*2.162+u*(s*1.419),cap(u))

    def coque(self):
        for nom,h,ton,sign in [("sol",0.,self.pierre,1.),("plafond",self.h,melange(self.pierre,.612),-1.)]:
            for t in self.b[nom]:
                a,b,c=[q(z,h) for z in t]
                if (b-a).cross(c-a).y*sign<0: b,c=c,b
                self.base.face([a,b,c],ton,BLOC)
        # Les trous du plan portent leurs propres parements. L'ordre des
        # points garde aussi les frises et les lampes côté intérieur.
        for boucle in self.b["limites"]:
            for a,b in zip(boucle,boucle[1:]):
                debut,fin=q(a),q(b)
                s=(fin-debut).length
                if s<.001: continue
                u=(fin-debut)/s
                v=u.cross(Y)
                m=(debut+fin)*.5
                t=cap(u)
                ton=melange(self.pierre,self.r.uniform(.843,1.124))
                self.base.face([debut,fin,fin+Y*self.h,debut+Y*self.h],ton,CHAUX)
                if self.n==20: continue
                if self.n==18 and abs(m.x-2.)<.084 and abs(m.z+6.)<14.: continue
                if s>=.304: self.pose("Corniche",m,t,(s+.004,1.,1.))
                if s<2.78: continue
                div=ceil(s/5.24)
                for i in range(div):
                    a0=debut+u*(s*(i+.5)/div)
                    if self.n==10 and (a0-point(10,0,0)).length<5.: continue
                    if i>0: self.pose("Colonnette",debut+u*(s*i/div),t)
                    if self.r.random()<.232 or s/div<2.15:
                        self.pose("Verre%d"%self.style,a0+Y*2.131,t)
                        q0=a0+v*1.18
                        if all((e-q0).length_squared>71. for e in self.lampes):
                            self.feu(q0+Y*2.127,self.lueur,5.772,1.513)
                            self.lampes.append(q0)
                    elif self.r.random()<.349:
                        self.pose("Niche%d"%(self.panneau if self.r.random()<.712 else (self.n+i)%6),a0,t)
        if self.n<20:
            for x,z,a,l in self.b["arcs"]:
                p=point(x,0,z)
                self.pose("Arc%d"%self.style,p,a,(l/4.,1.,1.))
                u,v=rotation(a)[::2]
                for s in (-1,1):
                    self.c.bloc(p+u*(s*(l*.5-.076))+Y*1.37,(.284,2.74,.562),FOND,FER,equerre(u))

    def courant(self):
        axe=self.d["axe"]
        dernier=self.d["spirale"]["debut"]
        sortie=(q(axe[1])-self.depart).normalized()
        if self.n!=20: self.seuil(self.depart-sortie*1.594,sortie,4 if self.n==1 else self.n-1,bas=True)
        self.feu(self.depart+Y*2.832,self.lueur,8.924,3.127)
        self.pose("Vent",self.depart,0.,(1.452,1.,1.452))
        if self.n==20:return
        precedent=None
        for i in range(dernier):
            a,b=q(axe[i]),q(axe[i+1])
            v=(b-a).normalized()
            l=(b-a).length
            if l<.067:continue
            u=v.cross(Y)
            t=cap(u)
            for k in range(ceil(l/6.133)):
                p=a.lerp(b,(k+.5)/ceil(l/6.133))
                if (p-self.fin).length<3.96:continue
                if precedent and (p-precedent).length<2.19:continue
                self.pose("Amont",p,t,1.)
                precedent=p
            for k in range(ceil(l/11.36)):
                p=a.lerp(b,(k+.5)/ceil(l/11.36))
                if (p-self.fin).length<6.12 or (p-self.depart).length<3.: continue
                if self.n==10 and abs(p.x-12.)<1. and abs(p.z)<3.:continue
                self.feu(p+Y*2.94,self.lueur,8.89,2.476)
                self.pose("Opaline%d"%self.style,p+Y*self.h,t,.699)
            if l>6.:
                j=1.817
                for s in (-1,1):
                    c=s*u*(self.d["largeur"]*.333)+Y*.009
                    o=self.s
                    p0,p1=a+v*j+c,b-v*j+c
                    ruban(o,p0,p1,u,.089,FOND,GRÈS)
                    ruban(o,p0+u*.026+Y*.003,p1+u*.026+Y*.003,u,.018,self.metal,CUIVRE)
        self.feu(self.fin+Y*2.664-X*4.4,self.lueur,9.37,2.036)


def cuve(o,r,h,c=GIVRE,mat=ÉMAIL,ton=PIERRE):
    o.fut(Y*.064,Y*h,r*.791,r,ton,GRÈS,16)
    for y,a,m in [(.089,.861,FOND),(.153,.814,OR),(h-.121,.989,ACIER),(h-.041,1.,OR)]:
        anneau(o,Y*y,X,Z,r*a,.029,m,LAITON,16)
    disque(o,Y*(h+.006),Y,r*.958,.02,c,mat,24)
    anneau(o,Y*(h+.04),X,Z,r*.963,.063,ton,GRÈS,20)


def metier(o,n):
    t=FOND if n in [3,5,9,11,15,16,19] else ACIER
    if n in [1,2,14,19]:
        o.fut(Y*.04,Y*.641,.526,.338,t,BLOC,8)
        disque(o,Y*.666,Y,.416,.108,PIERRE,GRÈS,8)
        if n==2:
            for j in range(5):
                u,_,v=rotation(pi*j/5)
                cintre(o,Y*.747,u,v,.501,.654+.147*j,.071,.089,OR,LAITON,10)
            gemme(o,Y*1.04,Y,.091,.561,"fde19f")
        elif n==14:
            for j in range(9):
                a=j*pi/8.
                u=X*cos(a)+Y*sin(a)
                o.fut(Y*.8,Y*.8+u*(.682+.403*sin(a)),.03,.168,OPALE,ÉMAIL,9,nuance=.14)
            o.boule(point(0,1.08,.214),(.216,.212,.211),"f2d4d8",LAMPE,16,10)
        elif n==19:
            for j in range(5):
                u=radial(j*1.25663)
                o.fut(u*.223+Y*.646,u*.254+Y*(1.129+.164*j),.135,.121,PIERRE,BLOC,5)
            anneau(o,Y*1.014,X,Z,.413,.041,OR,CUIVRE,14)
        else:
            roue(o,Y*1.281,X,Y,.524,OCRE,GIVRE,7)
            o.fut(Y*.692,Y*1.26,.072,.062,ACIER,FER,6)
    elif n in [3,9,16]:
        for s in (-1,1):
            o.bloc(point(.43*s,.537,0),(.173,1.07,.357),t,BLOC)
            disque(o,point(.435*s,1.131,0),Y,.127,.164,OR,FER,8)
        for k in range(5):
            if n==9:
                a=X*((k-2)*.123)
                o.fut(a+Y*1.07,a+Y*.149,.035,.034,FER_NOIR,FER,7)
                o.fut(a+Y*.225,a+Y*.029,.065,.001,PIERRE,FER,6)
            else:
                o.bloc(Y*(.151+.206*k),(.703,.188,.14),CHENE if n==3 else PIERRE,BOIS if n==3 else BLOC)
        o.bloc(Y*1.124,(1.02,.16,.29),ACIER,FER)
        o.fut(Y*.8,Y*1.478,.047,.048,OR,LAITON,12)
        roue(o,Y*1.437,X,Z,.361,OCRE,"ffcc61",5)
    elif n in [4,8,12,13]:
        cuve(o,.651,.538,"488590",ÉMAIL,OPALE)
        if n==4:
            for s in (-1,1):
                o.fut(point(.535*s,0.,0),point(.535*s,1.71,0.),.085,.073,CHENE,BOIS,8)
            o.fut(point(-.691,1.617,0),point(.779,1.617,0),.083,.081,FONCE,BOIS,9)
            for i in range(-4,5): disque(o,point(.031*i,1.617,0.),X,.132,.029,OR,BOIS,9)
            o.fut(point(0,.614,.116),point(0,1.613,.116),.021,.021,ECRU,BOIS,6)
        elif n==8:
            o.fut(Y*.511,Y*1.03,.131,.093,OPALE,GRÈS,8)
            o.fut(Y*.891,Y*1.14,.085,.418,OPALE,GRÈS,16)
            anneau(o,Y*1.149,X,Z,.391,.034,OR,LAITON,18)
            disque(o,Y*1.14,Y,.378,.02,"77dcf3",ÉMAIL,16)
            gemme(o,Y*1.273,Y,.052,.274,GIVRE)
            for j in range(8):
                v=radial(j*tau/8)
                o.courbe([v*.3+Y*1.167,v*.418+Y*1.174,v*.459+Y*1.041,v*.49+Y*.547],.025,CHUTE,ÉMAIL,5)
        elif n==12:
            for i in range(9):
                a=radial(tau*i/9)*.381
                o.fut(a+Y*.52,a+Y*4.29,.013,.012,GIVRE,ÉMAIL,6)
                gemme(o,a+Y*(1.483+.899*sin(i*1.775)),-Y,.044,.177,"7cc1cb")
            anneau(o,Y*4.141,X,Z,.412,.12,t,FER,12)
        else:
            for s in (-1,1):
                p=X*.278*s
                o.fut(p+Y*.519,p+Y*1.337,.191,.225,MER,FER,10)
                for y in (.63,1.16,1.32):
                    anneau(o,p+Y*y,X,Z,.229,.024,OR,LAITON,10)
                o.fut(p+Y*1.332,p+Y*1.62,.251,.041,ACIER,FER,10)
    elif n in [5,7,11,17,18]:
        cuve(o,.617,.355,"358a92",ÉMAIL,"88a4a8")
        r=Random(601+n)
        for i in range(13):
            v=radial(i*2.347)
            if n==7:
                t=Y*.388+v*.083
                for j in range(r.randint(2,5)):
                    b=t+v*r.uniform(.047,.149)+Y*r.uniform(.181,.412)
                    o.fut(t,b,.071,.041,"cb6358",ROC,7)
                    o.fut(b,b+v*.113+Y*.126,.047,.026,"fd9d71",GRÈS,6)
                    o.boule(b+v*.113+Y*.125,(.05,.05,.05),"feb192",LAMPE)
                    t=b
            elif n==17:
                for k in range(3):
                    a=v*r.uniform(.138,.381)+Y*(.421+k*.135)
                    h=r.uniform(.063,.187)
                    o.boule(a,(h,h,h),r.choice([OPALE,"cfe7d2","95d9dd"]),ÉMAIL)
            else:
                c=["879ed2","99e3e3"] if n==5 else ["897dea","ad8fff","c3c6ff"]
                p=v*r.uniform(.12,.34)+Y*.671
                u=(v*r.uniform(.056,.323)+Y).normalized()
                gemme(o,p+Y*r.random()*.422,u,.099,r.uniform(.526,1.237),r.choice(c))
    elif n==6:
        for i in range(-4,5):
            y=(4-abs(i))*.033
            o.bloc(point(.104*i,.374-y,0),(.087,.15,1.07-.032*i*i),CHENE,BOIS)
        for z in (-.331,.331):
            o.bloc(point(0,.133,z),(.999,.267,.146),FONCE,BOIS)
            for s in (-1,1): o.poutre(point(.402*s,.431,z),point(.573*s,.989,z),.082,CHENE,BOIS)
        for s in (-1,1): o.poutre(point(.558*s,.862,-.429),point(.558*s,.862,.429),.088,OR,BOIS)
    elif n in [10,15]:
        o.fut(Y*.043,Y*.486,.45,.21,PIERRE,BLOC,10)
        for i in range(3):
            u,v=rotation(i*pi/3)[::2]
            anneau(o,Y*.99,u,Y,.414+.089*i,.041,DORURE,CUIVRE,24)
        gemme(o,Y, Y,.146,.645,"ffcb81")


def pieces(g):
    if g.n==20:return
    occupe=[]
    n=g.n
    for j,(x,z,w,style,places) in enumerate(g.b["salles"]):
        p=point(x,0,z)
        if (p-g.depart).length<3.346:continue
        dim=min(w*.291,2.77)
        g.pose("Opaline%d"%g.style,p+Y*g.h,pi*j*.23,1.129 if style=="rot" else .933)
        g.feu(p+Y*2.95,g.lueur,min(9.884,w*.867),2.511)
        if style in ("rot","salle") or j%3==0:
            g.pose("Vent",p,(j%4)*pi*.125,(dim,1.,dim))
        for i,(px,pz,a) in enumerate(places):
            c=point(px,0,pz)
            if (c-g.depart).length<4.2 or any((c-d).length<2.044 for d in occupe): continue
            if (i+j*3)%3!=0 and len(places)>2:continue
            occupe.append(c)
            g.pose("Ouvrage%02d"%n,c,a+pi*.5)
            h=[1.764,2.02,1.583,1.762,1.69,1.,2.,1.4,1.584,1.61,1.81,4.29,1.62,1.947,1.603,1.635,.912,1.751,1.784][n-1]
            g.c.fut(c,c+Y*h,.56,.511,FOND,BLOC,8)
            if len(places)<=2: break


def refuge(g):
    # De la galerie vers l'ouest, le couvert prend la forme du décagone.
    o,c=g.lot("Repos"),g.c
    g.pose("Arc1",point(10.006,0.,0.),pi*.5,(.681,1.,1.))
    g.pose("Opaline1",Y*4.29,0.,1.443)
    for x in (4.11,7.648):
        for s in (-1,1):
            g.pose("Verre1",point(x,2.11,1.316*s),pi if s>0 else 0.)
    g.feu(point(7.067,2.08,0.),"ffbc72",6.,2.8)
    g.feu(Y*2.398,"ffe5ab",10.5,4.064)
    # Bancs à haut dossier, coussins et lampes au-dessus des couchettes.
    for j in (1,2,3,6,7,8):
        a=(j+.5)*tau/10
        v=-radial(a)
        u=Y.cross(v)
        p=v*(-5.41)
        axes=equerre(u)
        for lot in (c,o): lot.bloc(p+Y*.256,(2.937,.51,1.081),FONCE,BOIS,axes)
        o.taille_douce(p+Y*.601,(2.793,.19,1.041),ECRU,ÉTOFFE,axes,k=1,coupe=.088)
        o.taille_douce(p+Y*.74+u*.932,(.532,.148,.732),"fff3cf",ÉTOFFE,axes,k=1,coupe=.067)
        o.taille_douce(p+Y*.724-u*.593,(1.249,.106,1.121),["ab523d","619290"][j%2],ÉTOFFE,axes)
        for s in (-1,1):
            b=p+u*s*1.456
            o.bloc(b+Y*.389,(.101,.781,1.177),CHENE,BOIS,axes)
            o.bloc(b+Y*1.511-v*.523,(.089,3.027,.081),FONCE,BOIS,axes)
            o.fut(b+Y*.78+v*.492,b+Y*.913+v*.492,.052,.041,OR,LAITON,8)
        for k in range(3):
            o.bloc(p+Y*(.812+k*.177)-v*.527,(2.919,.154,.067),CHENE,BOIS,axes)
        o.bloc(p+Y*2.959-v*.266,(3.03,.113,.681),FONCE,BOIS,axes)
        g.pose("Verre1",p-v*.571+Y*2.197,cap(u))
        g.feu(p+v*.658+Y*2.067,"ffbc71",4.6,1.331)
        for k in range(9):
            b=p+Y*.777-u*(.116+.127*k)
            o.poutre(b-v*.549,b+v*.549,.011,OR if k%4==0 else "ece2b2",ÉTOFFE,.013)
        for k in [-1,1]:
            q=p+u*(1.341*k)+Y*.849+v*.457
            o.boule(q,(.051,.051,.051),OR,CUIVRE)
            o.poutre(q,q-v*.922,.031,FONCE,BOIS)
        for i in range(3):
            a=p+Y*.318+v*.564+u*(i-1)*.86
            o.bloc(a,(.809,.325,.043),CHENE,BOIS,axes)
            disque(o,a+v*.047,v,.035,.064,OR,LAITON,8)
    for s in (-1,1):
        a=point(-4.364,0.,s*3.189)
        o.fut(a,a+Y*.691,.357,.294,OCRE,BOIS,9)
        disque(o,a+Y*.717,Y,.537,.111,FONCE,BOIS)
        c.fut(a,a+Y*.78,.47,.497,OCRE,PLEIN,9)
        for k in range(3):
            b=a+Y*.789+Z*(k-1)*.169
            o.fut(b,b+Y*(.17+.115*k),.054,.058,ECRU,ÉMAIL,9)
            gemme(o,b+Y*(.223+.115*k),Y,.026,.162,"ffca73")
    p=point(-4.593,0.,.061)
    for lot in (o,c): lot.bloc(p+Y*.418,(1.231,.837,2.968),CHENE,BOIS)
    o.taille_douce(p+Y*.896,(1.418,.139,3.227),FONCE,BOIS)
    for k in range(11):
        t=p+point(.398*sin(k*2.48),.98,(k-5)*.251)
        disque(o,t,Y,.124,.021,ECRU,ÉMAIL,12)
        o.fut(t,t+Y*(.174+.042*(k%2)),.061,.086,OCRE if k%4 else MER,ÉMAIL,12)
        anneau(o,t+Y*.143+Z*.098,Z,Y,.046,.014,OR,LAITON,9)
    disque(o,Y*.008,Y,3.89,.009,"864142",ÉTOFFE,36)
    for r in (2.34,2.51,3.43,3.66):
        anneau(o,Y*.017,X,Z,r,.019,OR,LAITON,48)
    for k in range(28):
        u,_,v=rotation(k*tau/28)
        a=u*2.969+Y*.023
        o.face([a-u*.366,a+v*.154,a+u*.366,a-v*.154],"e7bc84",ÉTOFFE)
    g.pose("Vent",Y*.023,0.,(1.71,1.,1.71))


def secrete(g):
    o,c=g.lot("PierreCachee"),g.c
    # Saillie sur le parement de x=2 m, 15 cm sur la pierre de taille.
    p=point(1.925,2.144,-4.034)
    # La pierre coulisse à l'approche latérale. De face, seuls subsistent
    # la saillie du pilier, le joint et les deux traits de la plinthe.
    panneau=g.lot("PierreLevante")
    panneau.bloc(point(2.093,1.48,-6.),(.186,2.96,2.791),g.pierre,CHAUX)
    for y,h,prof,ton,mat in [(.114,.228,.181,FOND,BLOC),(.312,.169,.115,ACIER,GRÈS),
                             (.411,.044,.127,OR,CUIVRE),(.452,.026,.097,FOND,FER)]:
        panneau.bloc(point(2.-prof*.402,y,-6.),(prof,h,2.788),ton,mat)
    for s in (-1,1):
        o.bloc(point(1.966,1.522,-6.+s*1.406),(.087,3.151,.079),FOND,FER)
        for y in (.481,2.793):
            disque(o,point(1.912,y,-6.+s*1.403),X,.046,.023,g.metal,LAITON)
    disque(o,point(1.842,1.262,-4.034),X,.111,.036,g.metal,LAITON)
    disque(o,point(1.819,1.262,-4.034),X,.072,.041,g.lueur,LAMPE)
    for lot in (o,c): lot.bloc(p,(.15,4.287,.747),"857d87",BLOC)
    for i in range(8):
        o.bloc(point(1.849,.526*i+.412,-4.033),(.004,.012,.759),FOND,FER)
    for s in (-1,1):
        p=point(3.,0.,-6.+s*1.326)
        o.bloc(p+Y*1.473,(1.85,2.974,.111),ACIER,GRÈS)
        o.bloc(p+Y*.243,(1.89,.48,.218),FOND,BLOC)
    o.bloc(point(3.018,3.628,-6.),(2.07,1.317,2.797),g.pierre,GRÈS)
    g.pose("Arc4",point(4.128,0.,-6.),pi*.5,(.717,.834,.948))
    g.feu(point(6.103,2.613,-6.),"ffc389",7.117,2.317)
    g.feu(point(11.401,2.922,-6.),"deb7ff",8.84,3.741)
    g.pose("Vent",point(9,0,-6),0.,(3.168,1.,3.168))
    g.pose("Opaline4",point(9,4.29,-6.),0.,1.571)
    # Un ancien astrolabe. L'étage 007 n'est pas chargé ni raccordé.
    p=point(12.948,0.,-6.)
    g.seuil(p,-X,7,ferme=True)
    for s in (-1,1):
        for i in range(5):
            t=point(5.513+i*1.821,0.,-6.+s*4.89)
            g.pose("Niche4",t,pi if s>0 else 0.)
            if i%2==0:
                g.pose("Ouvrage18",t-Z*s*.912)
                c.fut(t-Z*s*.912,t-Z*s*.912+Y*1.559,.681,.391,FOND,BLOC,9)
        roue(o,p+Z*(s*1.892)+Y*1.832,-Z,Y,.731,OR,g.lueur,12)
        o.bloc(p+Z*(s*1.892)+Y*.527,(.374,1.051,.971),FOND,BLOC)
        c.bloc(p+Z*(s*1.892)+Y*1.232,(.391,2.477,1.376),FOND,BLOC)
    roue(o,p+Y*3.364,-Z,Y,.511,DORURE,g.lueur,7)

def pilier_bleu(o):
    # Le bleu vient du couronnement. Socle sombre, cannelures et fleurons
    # de pierre donnent une silhouette lisible depuis la porte opposée.
    pied=Y*0.
    for y,h,dim,t,m in [(.258,.516,2.44,FOND,BLOC),(.571,.124,2.31,ACIER,GRÈS),
                        (.781,.316,2.07,PIERRE,BLOC),(.978,.116,1.951,ACIER,FER)]:
        o.taille_douce(Y*y,(dim,h,dim),t,m,coupe=.048)
    for y,r,h,t,m in [(1.112,1.006,.232,"546577",BLOC),(1.31,.871,.143,ACIER,FER),
                      (1.428,.791,.119,OPALE,CUIVRE),(8.731,.747,.212,ACIER,BLOC),
                      (8.922,.831,.174,OPALE,CUIVRE),(9.179,.966,.379,ACIER,GRÈS),
                      (9.469,1.124,.197,FOND,FER),(9.609,1.171,.089,GIVRE,LAMPE),
                      (9.771,1.293,.236,PIERRE,GRÈS),(9.946,1.164,.106,ACIER,FER)]:
        disque(o,Y*y,Y,r,h,t,m,16)
    o.fut(Y*1.488,Y*8.678,.771,.637,"748295",GRÈS,16,nuance=.137)
    for j in range(12):
        u=radial(j*tau/12)
        v=Y.cross(u)
        o.fut(u*.757+Y*1.48,u*.646+Y*8.651,.055,.036,"aebabf",GRÈS,7)
        o.fut(u*.916+Y*1.14,u*.81+Y*2.174,.097,.009,ACIER,CUIVRE,6)
        o.fut(u*.678+Y*8.267,u*1.164+Y*9.471,.036,.137,OPALE,GRÈS,7)
        o.poutre(u*1.029+Y*9.801,u*.917+Y*11.973,.063,ACIER,FER)
        o.poutre(u*.917+Y*11.973,u*.271+Y*12.881,.048,OPALE,FER)
        if j%2==0:
            gemme(o,u*.648+Y*10.839,Y,.13,1.813,"67bdff")
            o.fut(u*1.149+Y*9.92,u*1.298+Y*10.438,.131,.004,OPALE,GRÈS,6)
            for s in (-1,1):
                o.poutre(u*1.013+Y*10.338,u*.971+v*s*.235+Y*10.652,.031,OPALE,FER)
    gemme(o,Y*11.193,Y,.662,2.731,"4ec0ff",8)
    for y,r in [(10.499,1.028),(11.842,.953),(12.133,.838)]:
        anneau(o,Y*y,X,Z,r,.069,OPALE,FER,18)
    o.fut(Y*12.892,Y*13.939,.216,.021,ACIER,FER,9)
    disque(o,Y*12.756,Y,.317,.123,GIVRE,LAMPE,12)


def porte_eaux(o,c):
    for s in (-1,1):
        p=point(3.548*s,0.,45.982)
        # Chaque battant pivote sur le montant, dans la chambre, son
        # épaisseur est encore visible depuis l'intérieur du vestibule.
        u=point(.214*s,0.,-.977).normalized()
        v=u.cross(Y)
        axes=equerre(u)
        b=p+u*1.792
        for lot in (c,o):lot.bloc(b+Y*4.227,(3.564,8.454,1.134),"687889",GRÈS,axes)
        for t in (-1,1):
            face=b+v*.592*t
            o.taille_douce(face+Y*4.252,(3.158,7.901,.131),PIERRE,BLOC,axes,coupe=.058)
            for y in (1.051,4.163,7.316):
                o.bloc(face+Y*y+v*(t*.079),(3.451,.234,.156),ACIER,FER,axes)
                for k in range(-4,5):
                    disque(o,face+u*(k*.331)+Y*y+v*(t*.166),v,.083,.061,OPALE,FER,7)
            for i in (-1,1):
                o.bloc(face+u*(i*1.413)+v*(t*.097)+Y*4.17,(.161,7.34,.116),ACIER,FER,axes)
            roue(o,face+Y*5.639+v*(.123*t),u,Y,1.116,ACIER,GIVRE,12)
            anneau(o,face+Y*2.814+v*(.181*t),u,Y,.472,.093,"95aab0",FER,24)
        for i in range(6):
            o.fut(p+Y*(1.404*i),p+Y*(1.404*i+1.236),.713,.711,ACIER,FER,12)
            disque(o,p+Y*(1.404*i+1.264),Y,.776,.156,PIERRE,CUIVRE,12)
        d=point(4.759*s,0.,46.)
        for lot in (c,o): lot.bloc(d+Y*4.647,(1.937,9.296,1.749),PIERRE,BLOC)
        o.bloc(d+Y*1.054,(2.291,2.107,2.483),FOND,BLOC)
        for t in (-1,1):
            o.fut(d+Y*2.124+Z*t*.843,d+Y*8.651+Z*t*.843,.562,.486,ACIER,GRÈS,12)
            o.fut(d+Y*3.014+Z*t*1.344,d+Y*7.996+Z*t*1.344,.062,.047,GIVRE,LAMPE,7)
    o.bloc(point(0,9.673,46.),(12.368,2.412,2.466),ACIER,BLOC)
    o.bloc(point(0,10.94,46.),(13.104,.31,2.873),OPALE,BLOC)
    for s in (-1,1):
        p=point(0,9.666,46.+s*1.338)
        u=X*s
        chiffre(o,p+Y*.136,u,20,GIVRE)
        for j in (-1,1):
            roue(o,p+u*j*4.619,u,Y,.923,OPALE,GIVRE,8)
            for y in (-.58,.599):
                o.bloc(p+u*j*2.084+Y*y,(3.267,.048,.095),OPALE,CUIVRE)


def chambre(g):
    o,c=g.lot("GranitBleu"),g.c
    eaux=g.lot("Deversoir")
    # Les deux couronnes sont distinctes. La grille de la rotonde laisse
    # passer le filet d'eau au centre, derrière les portes ouvertes.
    for a,b in zip(g.b["limites"][0],g.b["limites"][0][1:]):
        p,t=q(a),q(b)
        for y,h,ep,m in ((0.,.476,.449,ACIER),(.464,.727,.313,PIERRE),(1.12,.141,.373,FOND),
                          (13.111,.731,.603,"8597a8"),(14.029,.401,.911,ACIER),(15.414,.984,1.628,FOND)):
            if (t-p).length>.025:ligne_pleine(o,p+Y*y,t+Y*y,h,ep,m,BLOC)
    g.seuil(point(0,0.,79.911),-Z,19,bas=True)
    porte_eaux(o,c)
    centre=point(0,0,63.)
    for j in range(72):
        a,b=[tau*k/72 for k in (j,j+1)]
        if abs(cos((a+b)*.5))<.159: continue
        p,t=centre+radial(a)*13.166,centre+radial(b)*13.166
        ligne_pleine(c,p,t,1.393,.17,FOND)
        o.fut(p,p+Y*1.24,.088,.059,ACIER,FER,8)
        o.fut(p+Y*1.138,p+Y*1.438,.138,.011,OPALE,FER,6)
        for y in (.202,.916,1.132):
            o.poutre(p+Y*y,t+Y*y,.071,ACIER,FER)
        for k in (.24,.5,.76):
            f=p.lerp(t,k)
            o.fut(f+Y*.123,f+Y*1.2,.022,.035,ACIER,FER,5)
            if k==.5:disque(o,f+Y*1.169,Y,.069,.118,OPALE,FER,8)
        if j%3==0:
            u=radial(a)
            q0=centre+u*15.46
            for lot in (o,c):lot.fut(q0,q0+Y*14.978,.611,.501,ACIER,BLOC,8)
            for y in (.71,1.047,5.2,12.113,13.284):
                disque(o,q0+Y*y,Y,.817,.318,PIERRE,GRÈS,8)
            g.pose("Verre0",q0-u*.665+Y*4.38,cap(u)+pi*.5,2.566)
            g.feu(q0-u*2.069+Y*4.59,"689fde",9.448,3.664)
            o.poutre(q0+Y*14.272,centre+u*2.32+Y*16.297,.448,ACIER,BLOC,.818)
    disque(o,centre+Y*16.766,Y,17.42,.235,FOND,GRÈS,64)
    o.bloc(point(0,16.804,79.7),(7.767,.324,10.3),FOND,BLOC)
    o.bloc(point(0,16.804,46.),(14.327,.324,5.37),FOND,BLOC)
    for r in (3.17,4.41,12.112,12.647,14.803):
        anneau(o,centre+Y*.011,X,Z,r,.021,ACIER,CUIVRE,96)
        anneau(o,centre+Y*15.482,X,Z,r,.192,ACIER,FER,96)
    roue(o,centre+Y*15.216,X,Z,4.081,ACIER,GIVRE,12)
    g.feu(centre+Y*9.887,GIVRE,18.,8.761)
    g.feu(point(0,5.6,49.62),"8db8ec",12.793,6.311)
    g.feu(point(0,4.03,76.037),GIVRE,9.036,4.317)
    for i in range(39):
        z=41.+i
        def cote(j,s):
            return point(.196*sin(j*.869)+s*(1.452+.218*sin(j*1.616)+.313*sin(j*.94)),.024,41.+j)
        eaux.face([cote(i,1),cote(i,-1),cote(i+1,-1),cote(i+1,1)],CHUTE,ÉMAIL)
    # Des caniveaux sertis dans les dalles reprennent le dernier filet
    # de la décrue vers les marches de l'arrivée.
    for s in (-1,1):
        for i in range(15):
            b=point(s*(1.395+.183*sin(i*.36)),.011,48.21+i*2.013)
            o.bloc(b,(.112,.023,1.959),ACIER,FER)
            for k in range(5):
                o.bloc(b+Z*(k-2)*.377+Y*.014,(.172,.02,.042),OPALE,FER)
        p0=point(s*2.436,0.,77.693)
        o.bloc(p0+Y*.266,(.516,.532,3.63),ACIER,BLOC)
        o.bloc(p0+Y*.59,(.616,.111,3.72),PIERRE,GRÈS)
    for i in range(14):
        b=point((i-6.5)*.291,.013,78.548)
        o.bloc(b,(.228,.044,1.043),NOIR,FER)
        o.bloc(b+Y*.028,(.051,.021,1.041),OPALE,CUIVRE)
    g.d["bassins"]=[[0.,62.,2.8,34.]]
    # Grands cadres étagés sur le granit, sans ouverture sur le ciel.
    o.bloc(point(0,16.877,21.),(39.017,.41,50.727),FOND,BLOC)
    for i in range(7):
        z=1.644+i*6.616
        for s in (-1,1):
            p=point(s*10.72,0.,z)
            g.pose("LanterneBleue",p)
            c.bloc(p+Y*6.385,(2.316,12.77,2.316),FOND,BLOC)
            g.feu(p-X*s*1.383+Y*10.35,"4899ff",15.146,8.728)
            g.feu(p-X*s*2.53+Y*3.77,"649ef7",9.461,2.774)
            p=point(s*18.76,0.,z)
            o.bloc(p+Y*7.25,(1.311,14.5,1.483),PIERRE,BLOC)
            o.bloc(p-X*s*.71+Y*7.28,(.204,12.7,.537),ACIER,GRÈS)
            for y in (.823,12.74):
                o.bloc(p+Y*y,(1.931,1.071,2.13),ACIER,GRÈS)
            if i<6:
                cintre(o,p+Y*9.288+Z*3.308-X*(s*.326),Z,X,2.833,2.973,.617,1.121,"8091a6",BLOC,13,claveaux=True,cle=.128)
                roue(o,p+Y*8.111+Z*3.307-X*(s*.386),Z*s,Y,1.761,ACIER,OPALE,12)
                for a in range(-2,3):
                    t=p+Z*(3.308+.627*a)-X*(.371*s)
                    o.fut(t+Y*1.934,t+Y*(4.59+.453*cos(a)),.141,.089,"909cad",GRÈS,9)
            # Autour du chemin central, l'axe reste libre pour la marche.
            p=point(s*6.793,0.,z)
            o.bloc(p,(.697,.036,6.597),ACIER,GRÈS)
            for k in (-1,1):
                o.bloc(p+X*k*.38+Y*.011,(.074,.039,6.59),OPALE,FER)
        o.bloc(point(0,15.857,z),(37.61,1.381,1.714),PIERRE,BLOC)
        o.bloc(point(0,15.031,z),(37.39,.258,1.843),ACIER,BLOC)
        for s in (-1,1):
            o.poutre(point(18.25*s,12.777,z),point(14.62*s,15.37,z),.682,ACIER,FER,.963)
    for z in [12.782,31.441]:
        g.pose("Vent",point(0,0.,z),0.,(5.771,1.,5.771))
        g.feu(point(0,8.88,z),"5998fc",15.63,3.442)
    for s in (-1,1):
        for i in range(3):
            p=point((6.176+i*4.813)*s,0.,-3.78)
            o.bloc(p+Y*6.711,(.926,13.421,1.128),PIERRE,BLOC)
            o.fut(p+Y*1.473+Z*.573,p+Y*11.786+Z*.573,.42,.399,ACIER,GRÈS,10)
            o.fut(p+Y*2.386+Z*.978,p+Y*11.74+Z*.978,.046,.039,GIVRE,LAMPE,7)
    g.feu(point(0,11.06,5.83),GIVRE,12.81,5.727)
    for z in (41.56,36.03,26.45,22.94,16.66,9.13,6.143,47.763,55.,69.):
        g.pose("Amont",point(0,.039 if z>40. else .017,z),0.,1.333)


def main():
    args=sys.argv[sys.argv.index("--")+1:]
    sortie=Path(args[0])
    plans=json.loads(Path(args[1]).read_text(encoding="utf-8"))
    mat=preparer()
    objets=banque(mat)
    p=Lot("LanterneBleue",groupe="Ornements")
    pilier_bleu(p)
    objets.append(p.finir(mat))
    lots={"granit_parures":objets}
    d={"format":"aincrad.granit/1","niveaux":{}}
    for b in plans:
        g=Galerie(b)
        print(g.d["nom"],flush=True)
        g.coque()
        g.courant()
        marches(g)
        if g.n!=20:
            o=Lot("Ouvrage%02d"%g.n,groupe="Ornements")
            metier(o,g.n)
            objets.append(o.finir(mat))
            pieces(g)
        if g.n==10:refuge(g)
        if g.n==18:secrete(g)
        if g.n==20:chambre(g)
        d["niveaux"][str(g.n)]=g.d
        lots[g.d["cle"]]=[o.finir(mat) for o in g.objets if o.faces]
    livrer("TourGranit","granit",lots,(-180.,-4510.,97.),137.,("Contacts",))
    (sortie/"jeu/monde/granit.json").write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
