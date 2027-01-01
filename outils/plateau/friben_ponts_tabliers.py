"""Deux systèmes porteurs. Travées en pierre au midi, suspentes au nord."""
# ruff: noqa: F403,F405
from itertools import pairwise
from lexio_volupta_ouvrage import *
from fabrique_blender import BLOC,corolle
from lexio_ponts import Ouvrage
from stachion_rues import socle
from stachion_auberge import relief,meuble,registre,tasse
from stachion_marais import banc,poteau
from gradins_blender import gradins,parcours,balustrade
from voilure_blender import toile_tendue
from karluin_rue import caisse,baril
import friben_ponts_plan as plan

ACIER,NUIT,ARDOISE,BOULEAU="536172","252d41","69768a","d5c4a6"
BRONZE,ÉTAIN,SAUGE,BEIGE="ae7940","b1b8c2","718875","cfa674"
POMME,ROUILLE,OLIVE,GIVRE="879547","934536","526b41","afe7df"
CHAMP,OCRE,BLEU,VERMEIL="527c59","d48c4e","37718a","b4403d"
PANNEAUX="friben_ajours"
RIVES=(-1,1)


def gland(o,d,q,u,e=1.):
    v=u.cross(Y)
    o.boule(q,(.139*e,.221*e,.139*e),BRONZE,LAITON,9,6)
    o.fut(q+Y*.114*e,q+Y*.199*e,.179*e,.121*e,CHENE,BOIS,10)
    d.fut(q+Y*.186*e,q+Y*.306*e+u*.049*e,.029*e,.021*e,MIEL,BOIS,6)
    for t in RIVES:
        a=q+Y*.238*e
        feuille(d,a,(u*t*.283+Y*.102)*e,(v*.063+Y*.082)*e,POMME if t>0 else CHAMP)


def ajours(g):
    """Les panneaux réemployés restent verticaux. Lisse et contact suivent la pente."""
    for nord in (False,True):
        for k in range(3):
            nom=("MaillonDuNord" if nord else "CheneDuMidi")+str(k)
            o=g.lot(PANNEAUX,nom,modele=True)
            d=g.lot(PANNEAUX,"Proche"+nom,modele=True)
            col=(BLEU,ROUILLE,ÉTAIN)[k] if nord else (OLIVE,VERMEIL,LAGON)[k]
            if nord:
                o.bloc(Y*.588,(.247,1.729,.238),NUIT,FER)
                for y,e in ((.398,.131),(1.282,.206)):
                    o.bloc(Y*y,(.314,e,.299),ACIER,FER)
                    disque(d,Y*y-Z*.178,Z,.049,.043,OR,LAITON,7)
                o.fut(Y*1.41,Y*1.897,.169,.022,col,ÉMAIL,6)
                for s in RIVES:
                    o.poutre(Y*.457,X*s*.346+Y*.917,.077,ÉTAIN,FER)
                    o.poutre(X*s*.346+Y*.917,Y*1.29,.077,ÉTAIN,FER)
                disque(d,Y*.915,Z,.102,.127,col,ÉMAIL,9)
            else:
                o.fut(-Y*.304,Y*.349,.214,.197,SABLE,GRÈS,8)
                o.fut(Y*.348,Y*1.23,.118,.181,CREME,GRÈS,8)
                disque(o,Y*1.231,Y,.226,.183,col,ÉMAIL,9)
                disque(d,Y*1.159,Y,.237,.047,OR,LAITON,10)
                gland(o,d,Y*1.529,X,.919)
                for s in RIVES:
                    a=X*s*.327+Y*.66
                    o.poutre(Y*.324,a,.061,col,FER)
                    o.poutre(a,Y*1.157,.054,BRONZE,FER)
                    feuille(d,a-Z*.034,Y*.312-X*s*.11,X*.082,CHAMP)
            for x in (o,d):x.centre=P((k-1)*3.,0.,4.*int(nord))
            g.ajouter(PANNEAUX,o,d)


def garde(l,a,b,nord=False):
    return balustrade(l.o,l.c,list(parcours([a,b])),0.,pierre=ARDOISE if nord else SABLE,
                      metal=ÉTAIN if nord else OLIVE,main=CHENE if nord else BRONZE,
                      colonnes=False,bornes=True,rythme=2.723)


def dalle(l,m,x,z,nord=False,h=.462):
    l.bloc(m-Y*h*.5,(x,h,z),BOULEAU if nord else CREME,BOIS if nord else BLOC)
    for s in RIVES:
        a=m+X*s*(x*.5-.172)-Y*.351
        l.o.poutre(a-Z*z*.5,a+Z*z*.5,.249,NUIT if nord else TUF,FER if nord else GRÈS)
    n=ceil(z/(.553 if nord else 1.231))
    for j in range(1,n):
        a=m+Z*z*(j/n-.5)+Y*.003
        l.d.poutre(a-X*(x*.5-.113),a+X*(x*.5-.113),.012,CHENE if nord else SABLE,BOIS)


def pieu(l,q,r,nord=False):
    b=P(q.x,-.416,q.z)
    l.o.fut(b,q-Y*.263,r*1.16,r,ARDOISE if nord else TUF,GRÈS,10,nuance=.126)
    l.c.fut(b,q-Y*.311,r*1.105,r,ARDOISE,PLEIN,8)
    for y,h,ton in ((.9,.37,ÉTAIN if nord else CREME),(1.146,.126,FERRE if nord else LAGON),
                    (q.y-.594,.412,ACIER if nord else SABLE)):
        disque(l.o,P(q.x,y,q.z),Y,r*1.273,h,ton,GRÈS,10)


class Pont(Ouvrage):
    def __init__(self,g,t):
        self.t,self.g,self.i,self.r=t,g,int(t.nord),t.r
        self.lot=Lot(g,"friben_"+("boreal" if t.nord else "royal"),
                     "ChausseeDuNord" if t.nord else "AvenueDuMidi")
        self.o,self.d,self.c=self.lot.o,self.lot.d,self.lot.c
        self.mat=BOIS if t.nord else GRÈS
        self.clair,self.ombre,self.craie,self.vernis,self.laque=(
            ("ad8965",NUIT,ÉTAIN,BLEU,ROUILLE) if t.nord else
            ("dbc89f","966949",CREME,OLIVE,LAGON))

    def promenade(self):
        t,o,d,c=self.t,self.o,self.d,self.c
        h=1.281 if t.nord else 1.183
        nom="MaillonDuNord" if t.nord else "CheneDuMidi"
        for s in RIVES:
            x=(t.r-.235)*s
            intervalles=[0.,*(t.milieu+q for paire in t.ouverture(s) for q in paire),t.longueur]
            for debut,fin in zip(intervalles[::2],intervalles[1::2]):
                n=ceil((fin-debut)/3.047)
                for k in range(n+1):
                    a=debut+(fin-debut)*k/n
                    p=self.p(a,x)
                    code=nom+str((k//5+(s==1))%3)
                    self.g.pose(PANNEAUX,code,p,pi*.5*s)
                    self.g.pose(PANNEAUX,"Proche"+code,p,pi*.5*s,1.,76)
                    if k==n:continue
                    b=debut+(fin-debut)*(k+1)/n
                    q=self.p(b,x)
                    c.face([p-Y*.314,p+Y*(h+.13),q+Y*(h+.13),q-Y*.314])
                    o.poutre(p+Y*.126,q+Y*.126,.251,self.ombre,self.mat,.287)
                    o.poutre(p+Y*h,q+Y*h,.119,self.clair,self.mat,.197)
                    d.poutre(p+Y*(h+.074),q+Y*(h+.074),.036,BRONZE,LAITON)
                    if (k//3)%3==1:
                        for f in (.214,.417,.592,.789):
                            m=p.lerp(q,f)
                            o.fut(m+Y*.213,m+Y*h,.045,.049,self.vernis,FER,6)
                            disque(d,m+Y*.733,Y,.076,.179,self.craie,ÉMAIL,6)
                    else:
                        m=(p+q)*.5
                        for z in (p,q):
                            o.poutre(z+Y*.253,m+Y*h,.064,self.vernis,FER)
                            o.poutre(z+Y*h,m+Y*.253,.061,self.ombre,FER)
                    if k%10!=4 or abs(a-t.milieu)<41.:continue
                    m=(p+q)*.5
                    o.fut(m,m+Y*4.191,.116,.077,self.ombre,self.mat,8)
                    o.poutre(m+Y*4.088,m-X*s*.995+Y*4.088,.093,self.ombre,FER)
                    o.poutre(m+Y*3.498,m+Y*4.06-X*s*.612,.06,self.vernis,FER)
                    a0=m-X*s*.829+Y*3.618
                    lanterne(o,a0,-Z,1.084,GIVRE if t.nord else "ffdb83")
                    d.fut(a0+Y*.252,a0+Y*.464,.019,.016,OR,LAITON,6)
                    if k%20==4:self.g.eclairer(a0-X*s*.336,GIVRE if t.nord else "ffcf75",6.12,1.316)

    def arches(self):
        t,o,c,d=self.t,self.o,self.c,self.d
        self.piles()
        for i,k in enumerate((-196.,-128.,-62.,61.,142.,236.,321.)):
            b=t.milieu+k
            col=(LAGON,ROUILLE,OLIVE)[i%3]
            q=self.p(b)
            for s in RIVES:
                p=q+X*s*5.645
                l=self.lot
                l.fut(p-Y*.232,5.718,.324)
                disque(o,p+Y*5.573,Y,.466,.429,col,ÉMAIL,12)
                gland(o,d,p+Y*6.228,X,1.815)
                a=p+X*s*.391
                for j in range(3):
                    feuille(d,a+Y*(5.835+j*.136),X*s*.621+Y*(.174+.074*j),Z*.174,POMME)
                if i%2==0:
                    m=p+Z*.291+Y*4.783
                    b0=m-X*s*1.181
                    o.poutre(m+X*s*.287,b0,.082,CHENE,BOIS)
                    for j in range(7):
                        n=m.lerp(b0,j/7)
                        hauteur=1.347+.217*sin(pi*j/6)
                        o.face([n,n-X*s*.172,n-X*s*.172-Y*hauteur,n-Y*hauteur],col if j not in (0,6) else OR,ÉTOFFE)
            cintre(o,q+Y*5.429,X,Z,5.644,3.717,.421,.582,self.craie,GRÈS,n=19,claveaux=True,cle=.194)
            for s in RIVES:
                p=q+Y*9.382+Z*s*.331
                rosace(o,p,X*s,Y,.776,col,n=8)
                anneau(d,p+Z*s*.041,X,Y,.819,.047,OR,LAITON,28)
            a=q+Y*8.224
            lanterne(o,a,X,2.117,"fee5a4")
            disque(o,a+Y*.582,Y,.064,.618,CHENE,FER,8)
        # Rinceaux d'émail pendant l'approche des grandes arcades.
        for j in range(2,round(t.longueur/6.213)):
            q=self.p(j*6.213,0.,.019)
            for s in RIVES:chevron(d,q+X*3.982*s,X,Z,.332,.794,self.vernis)


    def pylône(self,a,h,j):
        o,d,c,l=self.o,self.d,self.c,self.lot
        q=self.p(a)
        col=ROUILLE if j%2 else BLEU
        for s in RIVES:
            b=q+X*s*5.813
            pieu(l,b,1.255,True)
            sommet=b+Y*h
            l.bloc(b+Y*.133,(2.991,1.634,2.526),ARDOISE,BLOC)
            for t in RIVES:
                origine=b+Z*t*1.314
                o.fut(origine,sommet+Z*t*.341,.653,.313,NUIT,FER,8)
                c.fut(origine,sommet+Z*t*.341,.621,.293,NUIT,PLEIN,7)
                o.poutre(origine+X*s*.889,sommet+X*s*.462,.228,ÉTAIN,FER)
            for i in range(6):
                m=b+Y*(1.843+i*(h-2.283)/5)
                e=1.472-.181*i
                l.bloc(m,(1.526,.481,e*2.568),ACIER,FER)
                for t in RIVES:
                    disque(d,m+Z*t*e*1.317,Z,.157,.124,OR,LAITON,8)
                    if i==5:continue
                    o.poutre(m+Z*t*e,m-Z*t*(e-.162)+Y*(h-2.283)/5,.136,ROUILLE if i%2 else ÉTAIN,FER)
            for t in RIVES:
                a1=sommet+Z*t*.511
                b1=sommet+Z*t*2.741+Y*2.231+X*s*1.476
                o.fut(a1,b1,.441,.093,col,ÉMAIL,7)
                disque(o,b1,Y,.172,.384,OR,LAITON,8)
            disque(o,sommet,Y,.918,.826,ÉTAIN,FER,10)
            o.fut(sommet+Y*.116,sommet+Y*3.411,.531,.011,NUIT,FER,8)
            p=b+Y*7.793
            o.poutre(p,p-X*s*5.818+Y*3.921,.553,ACIER,FER)
            o.poutre(p+Y*2.031,p-X*s*4.112+Y*.689,.177,col,FER)
            # Aubes opposées et lames colorées au passage du seuil.
            for t in RIVES:
                a=p+Z*t*1.123
                for m in range(4):
                    w=a-X*s*(.484+m*.64)+Y*m*.422
                    o.fut(w-Y*.871,w+Y*.662,.039,.127,col if m%2 else ÉTAIN,ÉMAIL,7)
                    o.poutre(w+Y*.371,w-Z*t*1.123,.133,ACIER,FER)
                    disque(d,w-Y*.744,Y,.115,.129,GIVRE,ÉMAIL,8)
        m=q+Y*11.727
        o.poutre(m-X*5.854,m+X*5.854,.694,NUIT,FER)
        for t in RIVES:
            a=m+Z*t*.392
            anneau(o,a,X,Y,1.497,.146,ÉTAIN,FER,29)
            for i in range(12):
                f=i*tau/12
                u=X*cos(f)+Y*sin(f)
                o.poutre(a+u*.318,a+u*1.765,.097,col,FER)
            rosace(o,a+Z*t*.082,X*t,Y,.531,GIVRE)
            o.poutre(a-Y*1.398,a-Y*2.137,.164,BRONZE,LAITON)
        lanterne(o,m-Y*2.526,X,2.648,GIVRE)
        for y in (h-3.673,h-.643):
            q0=q+Y*y
            a=q0-X*5.832
            b=q0+X*5.832
            o.poutre(a,b,.411,ACIER,FER)
            if y<h-2.:
                for s in RIVES:o.poutre(a+Y*((1-s)*1.511),b+Y*((1+s)*1.511),.123,col,FER)

    def haubans(self):
        o,d,c,t=self.o,self.d,self.c,self.t
        tours=[(t.milieu+x,h) for x,h in ((-162.,22.111),(-56.,27.643),(56.,27.643),
                                           (185.,24.096),(308.,18.337))]
        for i,(a,h) in enumerate(tours):self.pylône(a,h,i)
        bords=[(4.,2.819),*tours,(t.longueur-4.,2.819)]
        for s in RIVES:
            for a,h in (bords[0],bords[-1]):
                p=self.p(a,s*5.813)
                pieu(self.lot,p,.871,True)
                self.lot.bloc(p+Y*.897,(2.236,4.413,4.817),ARDOISE,BLOC)
                disque(o,p+Y*2.817,Y,.669,.584,ÉTAIN,FER,10)
            for k,((a,h),(b,g)) in enumerate(pairwise(bords)):
                m=self.p(a,s*5.813,h)
                n=self.p(b,s*5.813,g)
                creux=(min(h,g)*.676 if 0<k<len(tours) else 4.641)
                nb=round((b-a)/4.927)
                def haut(f):
                    return m.lerp(n,f)-Y*(4*f*(1.-f)*creux)
                for w in (-.248,.248):
                    o.courbe([haut(i/(nb*2))+X*w for i in range(nb*2+1)],.108,NUIT,FER,8,lisser=True)
                for i in range(1,nb):
                    j=i/nb
                    p=haut(j)
                    q=self.p(a+(b-a)*j,s*5.161,-.318)
                    o.poutre(p,q,.072,ÉTAIN,FER)
                    disque(o,p,Y,.449,.404,ACIER,FER,9)
                    o.poutre(q-X*s*.943,q+X*s*.425,.223,NUIT,FER)
                    o.poutre(q-Y*1.326-X*s*1.277,q+Y*.121,.19,ACIER,FER)
                    for e,col in ((.641,BLEU),(1.96,ÉTAIN),(2.277,ROUILLE)):
                        disque(d,q+Y*e,Y,.119,.243,col,ÉMAIL,8)
                    if i%4==2:
                        lanterne(o,q+Y*3.183-X*s*.184,-Z,.761,GIVRE)
                        d.poutre(q+Y*3.535,q+Y*3.535-X*s*.197,.026,ÉTAIN,FER)
        # Deux poutres en treillis, également visibles depuis les roches de la rive.
        n=ceil(t.longueur/5.73)
        for i in range(n):
            for s in RIVES:
                x=s*(t.r-.176)
                a=self.p(i*t.longueur/n,x,-.523)
                b=self.p((i+1)*t.longueur/n,x,-.523)
                o.poutre(a-Y*1.332,b-Y*1.332,.332,NUIT,FER)
                o.poutre(a,b,.319,ACIER,FER)
                o.poutre(a-Y*1.332,b,.118,ÉTAIN,FER)
                o.poutre(a,b-Y*1.332,.094,ROUILLE,FER)
                o.poutre(a-Y*1.332,a,.207,ACIER,FER)

    def construire(self):
        self.planches()
        self.promenade()
        if self.t.nord:self.haubans()
        else:self.arches()
        self.lot.ajouter()



def treilles(g,t):
    """Deux berceaux de chêne ponctuent le pont du midi. Ils encadrent chaque passage au soleil."""
    l=Lot(g,"friben_ramures","LesRameauxDeFriben")
    o,d,c=l.o,l.d,l.c
    def p(a,x,y):return P(*t.section(t.milieu+a,x,y))
    for k,centre in enumerate((-128.,142.)):
        for s in RIVES:
            for j in RIVES:
                m=p(centre+13.121*j,5.63*s,0.)
                l.fut(m-Y*.16,5.141,.249)
                gland(o,d,m+Y*5.386,X,1.767)
            for x0 in (5.62,4.51,3.376):
                x=x0*s
                a=p(centre-13.145,x,4.897)
                b=p(centre+13.145,x,4.897)
                o.poutre(a,b,.161,CHENE,BOIS)
            for j in range(13):
                m=p(centre+(j-6)*2.177,5.628*s,4.784)
                o.poutre(m+X*s*.387,m-X*s*2.561,.184,MIEL,BOIS)
                if j%3==0:
                    a=p(centre+(j-6)*2.177,5.716*s,0.)
                    o.poutre(a-X*s*1.927+Y*4.771,a+Y*3.579,.154,CHENE,BOIS)
                    if j not in (0,6,12):
                        o.fut(a-Y*.219,a+Y*4.944,.149,.124,BEIGE,BOIS,9)
                        c.fut(a,a+Y*4.911,.155,.137,BEIGE,PLEIN,7)
                y=l.r.uniform(4.767,5.103)
                h=m+X*s*.182+Y*(y-4.784)
                v=h-X*s*l.r.uniform(2.396,3.23)
                points=[h.lerp(v,i/9)+Y*(.171*sin(i*.783+j)) for i in range(10)]
                o.courbe(points,.048,CHENE,TRONC,6)
                for i in range(1,10):
                    a=points[i]
                    b=a-Y*l.r.uniform(.129,.614)
                    d.poutre(a,b,.016,OLIVE,TRONC)
                    for w in RIVES:
                        ton=l.r.choice((OLIVE,CHAMP,POMME,"a7b657","678249"))
                        feuille(o,a,Z*w*.453+Y*.114-X*.161*s,X*.176+Y*.094,ton)
                        feuille(d,b,Z*w*.333-Y*.222,X*.148,ton)
                    if (i+j)%7==1:
                        m0=b-Y*.138
                        gland(o,d,m0,Z,.724)
                if j%3==1:
                    b=v-Y*.918
                    o.poutre(v,b+Y*.218,.037,CHENE,FER)
                    lanterne(o,b,Z,.913,"ffe391",OLIVE)
        for a in (-11.,11.):
            # Épouser exactement la flèche du tablier sous la mosaïque.
            def courbe(m,h):return p(centre+a-m.z,m.x,h)
            for j in range(39):
                u,v=radial(j*tau/39),radial((j+1)*tau/39)
                o.face([p(centre+a,0.,.019),courbe(v*1.891,.019),courbe(u*1.891,.019)],CREME,BLOC)
                o.face([courbe(w,.019) for w in (u*1.891,v*1.891,v*2.081,u*2.081)],LAGON if k else OLIVE,ÉMAIL)
            for j in range(13):
                u=radial(j*tau/13)
                v=u.cross(Y)
                d.face([courbe(u*1.172+w,.039) for w in (-u*.591,-v*.22,u*.591,v*.22)],BRONZE,ÉMAIL)
    l.ajouter()


def écueils(g,t):
    """Blocs de lac pris dans le pied des piles et couronnes d'amarrage en retrait."""
    l=Lot(g,"friben_roc_"+str(int(t.nord)),"EcueilsDesGardes"+str(int(t.nord)))
    o,d,c,r=l.o,l.d,l.c,l.r
    teintes=(("877664","9a866c","ae937b","b3a78a"),("5f6267","585960","7d7a74","827e73"))[int(t.nord)]
    for i,portion in enumerate((.076,.228,.304,.551,.752,.876,.922)):
        s=-1 if i%2 else 1
        m=P(*t.section(t.longueur*portion,s*r.uniform(11.997,18.127)))
        m.y=.153
        for j in range(8):
            w=radial(j*2.47+i)
            a=m+w*min(j,6)*r.uniform(.611,1.241)
            e=(1.-j*.106)*r.uniform(1.551,3.426)
            b=a+w*(e*.273)+Y*e*r.uniform(.747,1.791)
            o.fut(a-Y*.78,b,e*1.08,e*.613,teintes[(j+i)%4],ROC,8,nuance=.117,angle=j*.761)
            o.fut(b-Y*e*.094,b+Y*e*.093,e*.714,e*.574,teintes[-1],ROC,7,nuance=.181,angle=j*.761)
            c.fut(a-Y*.684,b+Y*e*.084,e*1.1,e*.625,SABLE,PLEIN,8,angle=j*.761)
            for t0 in RIVES:
                p=b+w*e*.491*t0+Y*e*.081
                d.boule(p,(.156,.098,.189),POMME if not t.nord else ÉTAIN,ROC,6,3)
        p=m+X*s*4.637
        p.y=plan.EAU+.095
        disque(o,p,Y,.424,.347,ROUILLE if t.nord else OLIVE,BOIS,10)
        anneau(d,p+Y*.148,X,Z,.437,.046,SEL,BOIS,12)
        disque(o,p+Y*.714,Y,.061,1.35,CHENE,BOIS,9)
        disque(o,p+Y*1.28,Y,.151,.139,OR,LAITON,10)
        for j in range(3):
            a=p+Y*(.81+j*.138)
            o.face([a,a+Y*.134,a+Y*.067+X*s*(.881-.262*j)],(OR,SEL,ROUILLE)[j],ÉTOFFE)
    l.ajouter()
