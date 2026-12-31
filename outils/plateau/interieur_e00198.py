"""E00198 Maison des deux veillées — foyer original d'un couple, non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,exp,atan2
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from maillage import BOIS,GRÈS,BLOC,CHAUX,ROC,FEU,FER,LAITON,ÉTOFFE,ÉMAIL,PATE,FRUIT,VITRE,melange,rgb
KEY="e00198";ID=100198;SCENE="E00198";NOM="Maison des deux veillées"
W,D=13.016177658,9.348413757;H,H2=4.396077950,3.391665201
ANCHOR=(2268.198304443,1287.804387207);NORMAL=(.555860430,-.831275636)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
A,B,ZA,E=-4.15,4.15,-7.55,.86
IV="ddd4bb";MIEL="b8996a";NOYER="654b3a";AZUR="516b70";BLEU="364d54";CUIVRE="a96d44";OCRE="bb914e";LIN="ded0ab";FERNOIR="4d453b";PIERRES=("a69b83","b3a88d","a69d91","bcb299","958b7e")
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b");DALLES=("acaaa1","bab3a2","a49d90","b2aa97","a9a69c")
def mix(a,b,q):return tuple(x*(1-q)+y*q for x,y in zip(rgb(a),rgb(b)))
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f3dfb1",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/4.031
    u=-span*((i+.5)/nb-.5);w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426)
    typ="clos" if (i+2*4+cote*5+n*3)%11==3 else "journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",AZUR if n==0 else NOYER)
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for c in range(4):
            span=W if c%2==0 else D;nb=(5,2,4,2)[c]
            baies=[fenetre(n,c,i,span,nb)for i in range(nb)if not(c==0 and n==0 and i==2)]
            if c==0 and n==0:baies.append(huis(0,1.767822206,2.990336329,ferme=True,modele="DeuxVeillees",couleur=AZUR))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IV,bois=AZUR if n==0 else NOYER,lambris=.92 if n==0 else .78,ep=.19)
    sol(d,X0,-2.36,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.46,.42))
    sol(d,-2.36,X1,Z1,Z0,teintes=PLANCHES)
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):
        sol(d,x0,x1,z0,z1,y=H,teintes=PLANCHES)
    m=d.lot("GardeVeilleesFuseaux","Charpente")
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.58,H,n=23,ouvert=False,retour=None,couleur=AZUR)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.86,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.66,aisseliers=False)
    mur(d,0,-2.13,3.94,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=AZUR,lambris=.70,baies=[huis(-.09,1.58,2.24,modele="AlcoveDeuxVeillees")])
    m=d.lot("PanneauMaisonVollee","Ornement")
    for i in range(4):
        x=A+1.1+i*1.72;yy=.24+H*(x-A)/(B-A)*.30
        with m.repere(x,yy,ZA+.858):
            m.taille_douce((0,0,.014),(.69,.43,.037),BLEU,BOIS,coupe=.019)
            for k in (-1,1):
                m.face([(k*.14-.055,-.09,.035),(k*.14,.09,.035),(k*.14+.055,-.09,.035)],MIEL,BOIS)
                m.boule((k*.25,.13,.039),(.022,.021,.009),CUIVRE,LAITON,12,6)

# Technique réutilisable: vraie paroi lathe avec profil intérieur et couleur de matière native.
def recipient(m,x,y,z,prof,ton,mat=ÉMAIL,n=44):
    rows=[[(x+r*cos(tau*k/n),y+yy,z+r*sin(tau*k/n))for k in range(n)]for yy,r in prof]
    normals=[]
    for i,(yy,r) in enumerate(prof):
        a,b=prof[max(0,i-1)],prof[min(len(prof)-1,i+1)];dy=b[0]-a[0];dr=b[1]-a[1];l=sqrt(dy*dy+dr*dr) or 1
        normals.append([(dy*cos(tau*k/n)/l,-dr/l,dy*sin(tau*k/n)/l)for k in range(n)])
    for i,(a,b)in enumerate(zip(rows,rows[1:])):
        for k in range(n):
            j=(k+1)%n;ps=[a[k],b[k],b[j],a[j]];ns=[normals[i][k],normals[i+1][k],normals[i+1][j],normals[i][j]]
            m.face(ps,melange(ton,.91+.048*sin(i*.36)),mat,normales=ns)
    m.face(rows[0],melange(ton,.8),mat);m.face(rows[-1][::-1],melange(ton,.84),mat)

def foyer(d,x,z,y,a):
    """Cooking hearth and chimney: open rectangular niche, hung pot, actual wood/stones."""
    m=d.lot("FoyerCoupleChaudron","Mobilier")
    with place(d,m,x,z,y,2.45,1.38,4.0,a):
        m.taille_douce((0,.13,0),(2.44,.26,1.36),PIERRES[1],GRÈS,coupe=.046)
        # Refractory back with integrated smoke patina and distinct squared rubble jambs.
        for j in range(5):
            for i in range(5):
                u=(i-2)*.34;yy=.40+j*.26
                haze=exp(-((u-.11*sin(j))/.57)**2)*j/4
                m.taille_douce((u,yy,-.51),(.325,.247,.25),mix(PIERRES[(i+j)%5],"54473b",.48*haze),BLOC,coupe=.019)
        for k in (-1,1):
            for j in range(5):
                yy=.39+j*.26
                for i in range(3):m.taille_douce((k*.98,yy,(i-1)*.36),(.43,.25,.35),PIERRES[(i+j+k)%5],BLOC,coupe=.023)
        m.taille_douce((0,1.69,0),(2.30,.16,1.24),NOYER,BOIS,coupe=.042)
        # Hood carved in tapered courses, converging to chimney opening.
        for j in range(6):
            yy=1.87+j*.20;ww=2.05-j*.205;dd=1.14-j*.093
            for i in range(4):
                u=(i-1.5)*ww/4;m.taille_douce((u,yy,dd*.44-.02),(ww/4-.014,.189,.16),PIERRES[(i+j)%5],GRÈS,coupe=.019)
            for k in (-1,1):m.taille_douce((k*(ww*.5-.09),yy,-.08),(.17,.19,dd-.08),PIERRES[(j+k)%5],BLOC,coupe=.019)
        m.taille_douce((0,3.15,-.17),(.84,.24,.63),PIERRES[0],GRÈS,coupe=.034)
        for j in range(3):
            yy=3.38+j*.215
            for k in (-1,1):
                m.taille_douce((k*.182,yy,-.17),(.353,.205,.58),PIERRES[(j+k)%5],BLOC,coupe=.018)
        m.taille_douce((0,3.915,-.17),(.77,.066,.60),PIERRES[1],GRÈS,coupe=.025)
        # Coal bed and two asymmetric logs; warm patches embedded under carbon, not aligned bulbs.
        for i,(aa,bb,r) in enumerate((((-.43,.32,-.17),(.13,.34,.22),.071),((.36,.34,-.23),(-.10,.34,.07),.063),((-.12,.39,-.06),(.29,.40,.10),.043))):
            m.fut(aa,bb,r,r*.75,"4a3529",BOIS,18)
        for i in range(19):
            ang=i*2.39996;rr=.06+.44*sqrt((i+.5)/19);u=rr*cos(ang);t=.39*rr*sin(ang)-.03
            r=.026+.016*(i%4);m.boule((u,.271+.008*(i%3),t),(r,r*.48,r*.80),("4b3b32","7b6250","a09377")[i%3],ROC,12,6)
            if i in (0,5,9,14):m.boule((u+r*.20,.282,t+.012),(r*.34,.008,r*.29),"a45532",FEU,10,5)
        # True suspended pot, curved hook from the front hanger and handle on two rim ears.
        m.poutre((-.79,1.56,.04),(.79,1.56,.04),.048,FERNOIR,FER)
        m.courbe([(0,1.57,.04),(.045,1.45,.04),(.035,1.37,.04),(0,1.35,.04)],.017,FERNOIR,FER,12)
        recipient(m,0,.59,.04,[(0,.16),(.055,.25),(.18,.31),(.34,.32),(.39,.30),(.41,.315),(.42,.294),(.395,.277),(.30,.269),(.14,.20),(.08,.073)],"5b4636",FER,54)
        m.courbe([(-.30,.97,.04),(-.25,1.15,.04),(-.13,1.31,.04),(0,1.35,.04),(.13,1.31,.04),(.25,1.15,.04),(.30,.97,.04)],.016,FERNOIR,FER,12)
        for u in (-.31,.31):m.fut((u,.945,.04),(u,.987,.04),.031,.028,CUIVRE,LAITON,20)
        m.boule((0,.78,.04),(.232,.015,.22),"968366",PATE,36,14)
        # Mantel family utensils and a ladle resting on the broad hearth slab.
        m.poutre((-.62,.29,.45),(-.30,.29,.44),.017,NOYER,BOIS)
        m.boule((-.28,.284,.44),(.064,.022,.042),NOYER,BOIS,24,10)
        m.fut((.65,1.78,.07),(.65,1.94,.07),.095,.071,CUIVRE,ÉMAIL,28)
    d.lumiere((x-.59*sin(a),y+1.18,z+.59*cos(a)),"efa65d",2.65,.90,.20)

def banc_cuisine(d,x,z,y,a):
    m=d.lot("PlanCuisineCoutelets","Mobilier")
    with place(d,m,x,z,y,1.85,.78,1.10,a):
        for u in (-.75,.75):
            for t in (-.27,.27):m.taille_douce((u,.43,t),(.14,.86,.14),NOYER,BOIS,coupe=.027)
        for t in (-.31,.31):m.taille_douce((0,.70,t),(1.72,.17,.10),AZUR,BOIS,coupe=.018)
        for t in (-.26,0,.26):m.taille_douce((0,.91,t),(1.85,.16,.253),melange(MIEL,.93+.06*cos(8*t)),BOIS,k=0,coupe=.021)
        m.taille_douce((0,.24,0),(1.62,.08,.67),MIEL,BOIS,coupe=.019)
        # Cutting board, sliced root vegetables, hollow mixing bowl and original spoon.
        m.taille_douce((-.37,1.013,.09),(.63,.042,.46),NOYER,BOIS,coupe=.019)
        for i in range(4):
            u=-.57+.102*i;t=.06+.012*sin(i);m.fut((u,1.037,t),(u,1.064,t),.048,.052,("b99255","9f744d","c09b67","a57543")[i],FRUIT,24)
        m.poutre((-.05,1.04,-.04),(.15,1.04,-.15),.017,NOYER,BOIS)
        m.taille_douce((.19,1.04,-.18),(.16,.031,.064),FERNOIR,FER,coupe=.014)
        recipient(m,.46,.991,-.03,[(0,.075),(.035,.12),(.11,.18),(.18,.207),(.19,.198),(.173,.186),(.10,.14),(.056,.09),(.045,.037)],"93654b")
        m.boule((.45,1.072,-.02),(.11,.042,.095),"c3ac78",PATE,24,12)
        m.courbe([(.38,1.06,.08),(.29,1.10,.18),(.18,1.13,.25)],.016,NOYER,BOIS,10)
        for i in range(3):m.taille_douce((-.48+i*.34,.30,0),(.27,.045,.36),melange(LIN,.93+.05*i),ÉTOFFE,coupe=.014)

def table_deux(d,x,z,y):
    m=d.lot("TableDeuxVeilleesRepas","Mobilier")
    with place(d,m,x,z,y,1.83,1.02,.92,0):
        for u in (-.73,.73):
            for t in (-.38,.38):
                profil(m,u,0,t,[(0,.075),(.07,.066),(.22,.082),(.39,.055),(.63,.062),(.71,.079)],NOYER,BOIS,n=20)
        for t in (-.40,.40):m.taille_douce((0,.66,t),(1.64,.15,.12),AZUR,BOIS,coupe=.022)
        for t in (-.38,-.13,.13,.38):m.taille_douce((0,.781,t),(1.83,.113,.246),melange(MIEL,.91+.07*cos(t*6)),BOIS,k=0,coupe=.014)
        # Shallow bowls with varied meals rather than empty flat circles.
        for t,ton in ((-.28,"bdac8c"),(.29,"8a9a95")):
            recipient(m,-.35,.840,t,[(0,.056),(.015,.10),(.045,.145),(.060,.151),(.065,.142),(.052,.13),(.029,.083),(.024,.032)],ton,ÉMAIL,40)
            recipient(m,.43,.840,t,[(0,.043),(.019,.053),(.105,.058),(.141,.060),(.147,.051),(.138,.044),(.07,.037),(.025,.017)],CUIVRE if t>0 else AZUR,ÉMAIL,36)
            m.courbe([(.487,.968,t),(.535,.969,t),(.558,.915,t),(.489,.884,t)],.012,CUIVRE if t>0 else AZUR,ÉMAIL,12)
            if t<0:m.boule((-.35,.875,t),(.085,.012,.082),"a88e54",PATE,28,12)
            else:
                for i in range(3):m.boule((-.35+.055*cos(i*2.1),.891,t+.043*sin(i*2.1)),(.043,.027,.039),("bf9955","aa7941","8c6b45")[i],FRUIT,20,10)
            m.poutre((-.09,.849,t-.10),(-.09,.849,t+.10),.011,NOYER,BOIS)
            m.boule((-.09,.848,t+.12),(.027,.012,.046),NOYER,BOIS,18,8)
        m.taille_douce((0,.856,0),(.28,.034,.25),AZUR,ÉTOFFE,coupe=.018)
        recipient(m,.03,.87,0,[(0,.054),(.028,.081),(.15,.102),(.222,.068),(.25,.054),(.255,.047),(.225,.04),(.06,.03),(.026,.015)],"b07b52",ÉMAIL,42)
        m.courbe([(.078,1.096,0),(.17,1.08,0),(.18,.969,0),(.099,.95,0)],.017,"b07b52",ÉMAIL,13)

def chaise(d,x,z,y,a,v):
    m=d.lot("AssisesDeuxPersonnes","Mobilier")
    with place(d,m,x,z,y,.72,.69,1.06,a):
        for u in (-.26,.26):
            for t in (-.24,.24):
                profil(m,u,0,t,[(0,.047),(.07,.039),(.32,.048),(.47,.055 if t>0 else .045)],NOYER,BOIS,n=16)
        m.taille_douce((0,.49,0),(.72,.13,.69),MIEL,BOIS,coupe=.035)
        m.taille_douce((0,.582,.012),(.62,.061,.55),AZUR if v==0 else CUIVRE,ÉTOFFE,coupe=.027)
        for u in (-.28,.28):
            m.poutre((u,.49,-.25),(u,.99,-.29),.061,NOYER,BOIS)
        if v==0:
            m.taille_douce((0,.93,-.29),(.65,.16,.086),AZUR,BOIS,coupe=.027)
            for u in (-.15,0,.15):m.poutre((u,.61,-.27),(u,.88,-.29),.038,MIEL,BOIS)
        else:
            for yy in (.70,.88):m.taille_douce((0,yy,-.29),(.65,.093,.083),NOYER,BOIS,coupe=.024)
            for u in (-.19,.19):m.poutre((u,.55,-.26),(0,.88,-.28),.035,MIEL,BOIS)

def garde_manger(d,x,z,y,a,w=2.02):
    m=d.lot("GardeMangerDeuxVeillees","Mobilier")
    with place(d,m,x,z,y,w,.73,1.26,a):
        for u in (-w*.43,w*.43):
            for t in (-.27,.27):m.taille_douce((u,.54,t),(.13,1.08,.14),NOYER,BOIS,coupe=.025)
        for yy in (.18,.61,1.09):m.taille_douce((0,yy,0),(w,.093,.72),MIEL,BOIS,coupe=.021)
        for i in range(3):
            u=(i-1)*w*.28
            recipient(m,u,.659,0,[(0,.075),(.035,.115),(.17,.14),(.29,.104),(.32,.070),(.35,.079),(.36,.071),(.33,.061),(.07,.046),(.03,.017)],("a47a55","88968f","ac7958")[i],ÉMAIL,36)
            m.fut((u,1.015,0),(u,1.039,0),.083,.081,NOYER,BOIS,28)
            m.taille_douce((u,1.055,0),(.044,.032,.043),MIEL,BOIS,coupe=.011)
        for i in (-1,1):
            u=i*w*.24
            m.taille_douce((u,.285,0),(w*.40,.12,.58),NOYER,BOIS,coupe=.022)
            for j in range(3):
                zz=.3 if j==0 else -.3 if j==2 else .0
                m.taille_douce((u,.36,zz),(w*.40,.08,.05),MIEL,BOIS,coupe=.014)
        for i in range(2):
            u=-.39+i*.41;m.boule((u,1.187,.08),(.13,.045,.11),"a9885d",PATE,28,12)
        m.fut((.59,1.137,-.08),(.59,1.26,-.08),.10,.075,CUIVRE,ÉMAIL,32)

def coffre_entree(d,x,z,y,a):
    m=d.lot("CoffreRetourVoyage","Mobilier")
    with place(d,m,x,z,y,1.71,.66,.89,a):
        for u in (-.70,.70):
            for t in (-.22,.22):m.taille_douce((u,.09,t),(.14,.18,.14),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.39,0),(1.64,.47,.59),AZUR,BOIS,coupe=.038)
        m.taille_douce((0,.66,0),(1.71,.13,.65),NOYER,BOIS,coupe=.031)
        for u in (-.50,0,.50):
            m.taille_douce((u,.39,.30),(.43,.34,.045),MIEL,BOIS,coupe=.023)
            for k in (-1,1):m.boule((u+k*.14,.39,.329),(.016,.016,.009),CUIVRE,LAITON,12,6)
        # Travel notebook, shawl and compact water flask.
        m.taille_douce((-.45,.757,0),(.36,.064,.30),CUIVRE,BOIS,coupe=.018)
        m.taille_douce((-.45,.793,.0),(.32,.012,.28),LIN,ÉTOFFE,coupe=.004)
        recipient(m,.51,.728,-.05,[(0,.047),(.04,.087),(.13,.102),(.22,.075),(.26,.044),(.27,.05),(.26,.036),(.06,.025),(.02,.015)],"8b6d50",ÉMAIL,34)
        m.courbe([(.56,.95,-.05),(.63,.94,-.05),(.65,.84,-.05),(.59,.80,-.05)],.015,NOYER,BOIS,10)
        linge_plie(m,.0,.73,.02,.47,.43,LIN,1)

# Textile process: folded ribbon sections (author-specific dimensions, motifs and placements).
def linge_plie(m,x,y,z,w,l,tone,v=0):
    path=[(-.45,.004),(-.15,.006),(.29,.010),(.46,.018),(.49,.031),(.45,.043),(.22,.051),(-.16,.052),(-.43,.052),(-.49,.067),(-.44,.082),(-.15,.086),(.28,.088),(.43,.080)]
    N=15;rows=[]
    for k,(zz,yy)in enumerate(path):
        rows.append([(x+(-1+2*j/N)*w*.5*(1-.035*cos(k*.55+v)),y+yy+.006*sin(j*.47+k*.29+v),z+zz*l+.008*sin(j*.38+v))for j in range(N+1)])
    for k in range(len(rows)-1):
        for j in range(N):
            q=[rows[k][j],rows[k+1][j],rows[k+1][j+1],rows[k][j+1]]
            m.face(q,mix(tone,LIN,.34 if j in (2,N-3) else .08),ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3)for a in q])
            b=[(a[0],a[1]-.003,a[2])for a in q[::-1]];m.face(b,melange(tone,.76),ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3)for a in b])
    for j in (0,N):m.courbe([r[j]for r in rows],.004,melange(tone,.70),ÉTOFFE,8)
    m.courbe(rows[-1],.004,melange(tone,.72),ÉTOFFE,8)

def patere(d,x,z,y,a):
    m=d.lot("PatereCoupleRetour","Mobilier")
    with place(d,m,x,z,y,1.02,.49,1.96,a):
        for u in (-.42,.42):m.taille_douce((u,.92,-.13),(.14,1.82,.15),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.10,0),(1.01,.20,.49),MIEL,BOIS,coupe=.028)
        m.taille_douce((0,1.68,-.10),(.90,.20,.09),AZUR,BOIS,coupe=.026)
        for u in (-.29,0,.28):
            m.courbe([(u,1.61,-.06),(u,1.59,.05),(u,1.65,.13),(u,1.71,.14)],.026,NOYER,BOIS,14)
        # Folded wool wrap draped from middle peg in its own layered shape.
        rows=[];N,M=20,28
        for i in range(M+1):
            t=i/M;row=[]
            for j in range(N+1):
                u=-1+2*j/N;row.append((u*(.07+.15*sin(pi*t*.55)),1.68-.96*t+.033*cos(u*3)*t,.13+.047*sin(u*7.5+2*t)*(.3+.7*t)))
            rows.append(row)
        for i in range(M):
            for j in range(N):
                q=[rows[i][j],rows[i+1][j],rows[i+1][j+1],rows[i][j+1]];col=melange(BLEU,.92+.07*sin(i*.64+j*.42))
                m.face(q,col,ÉTOFFE,uv=[(a[0]/1.3,a[1]/1.3)for a in q])
                b=[(a[0],a[1],a[2]-.01)for a in q[::-1]];m.face(b,melange(col,.82),ÉTOFFE,uv=[(a[0]/1.3,a[1]/1.3)for a in b])
        for j in (0,N):m.courbe([r[j]for r in rows],.005,LIN,ÉTOFFE,8)
        # Pair of worn travel sandals directly on wood shelf, distinct from boot racks.
        for u,t in ((-.20,.03),(.19,.02)):
            m.taille_douce((u,.229,t),(.155,.057,.31),FERNOIR,BOIS,coupe=.038)
            m.taille_douce((u,.267,t),(.145,.022,.29),CUIVRE,ÉTOFFE,coupe=.022)
            for zz in (-.07,.05):m.courbe([(u-.063,.279,t+zz),(u,.339,t+zz),(u+.063,.279,t+zz)],.017,NOYER,ÉTOFFE,10)

def coussin(m,x,y,z,w,l,h,tone):
    N,M=40,20
    def p(t,a):
        r=max(0.,sin(t));c,si=cos(a),sin(a);u=w*.5*(1 if c>=0 else -1)*abs(c)**.63*r**.75
        v=l*.5*(1 if si>=0 else -1)*abs(si)**.65*r**.73
        return x+u,y+h*.5*cos(t)*(1-.13*cos(3*a)*r**2)+.007*sin(a*5)*r,z+v
    def data(t,a):
        q=p(t,a);eps=.0005
        a1,a2=p(t,a-eps),p(t,a+eps);b1,b2=p(max(0,t-eps),a),p(min(pi,t+eps),a)
        u=tuple(a2[i]-a1[i]for i in range(3));v=tuple(b2[i]-b1[i]for i in range(3));N0=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l2=sqrt(sum(c*c for c in N0))
        return q,tuple(c/l2 for c in N0)if l2>1e-10 else (0,1 if t<pi/2 else -1,0),(a/tau,t/pi*.6)
    rings=[[data(pi*j/M,tau*k/N)for k in range(N)]for j in range(1,M)]
    def face(ps,col):
        m.face([q[0]for q in ps],col,ÉTOFFE,normales=[q[1]for q in ps],uv=[q[2]for q in ps])
    for i,(r,s)in enumerate(zip(rings,rings[1:])):
        for k in range(N):j=(k+1)%N;face([r[k],r[j],s[j],s[k]],melange(tone,.84 if i==M//2-2 else .97+.024*sin(i)))
    for k in range(N):
        j=(k+1)%N;face([data(0,tau*(k+.5)/N),rings[0][j],rings[0][k]],tone);face([data(pi,tau*(k+.5)/N),rings[-1][k],rings[-1][j]],melange(tone,.84))

def lit_couple(d,x,z,y,a):
    m=d.lot("LitPartageVeillees","Mobilier");w,l=1.97,2.21
    with place(d,m,x,z,y,w,l,1.12,a):
        for u in (-w*.43,w*.43):
            for t in (-l*.44,l*.44):
                profil(m,u,0,t,[(0,.082),(.12,.068),(.22,.095),(.36,.061),(.52,.079),(.72 if t>0 else 1.07,.061)],NOYER,BOIS,n=22)
                m.boule((u,.75 if t>0 else 1.10,t),(.066,.065,.066),MIEL,BOIS,22,10)
        for u in (-w*.43,w*.43):m.taille_douce((u,.52,0),(.14,.20,l-.10),NOYER,BOIS,coupe=.029)
        for t in (-l*.43,l*.43):m.taille_douce((0,.52,t),(w-.11,.20,.15),AZUR,BOIS,coupe=.034)
        m.taille_douce((0,.67,0),(w-.12,.175,l-.11),LIN,ÉTOFFE,coupe=.048)
        m.taille_douce((0,.86,-l*.44),(w-.16,.35,.095),NOYER,BOIS,coupe=.030)
        for u in (-w*.27,0,w*.27):
            m.taille_douce((u,.87,-l*.44+.058),(w*.21,.19,.021),MIEL,BOIS,coupe=.015)
            m.face([(u-.050,.86,-l*.44+.070),(u,.944,-l*.44+.070),(u+.05,.86,-l*.44+.070),(u,.78,-l*.44+.070)],AZUR,BOIS)
        coussin(m,-.43,.827,-l*.27,.73,.44,.137,LIN);coussin(m,.43,.827,-l*.27,.73,.44,.137,"c6b99b")
        # Broad quilt, raised creases and rounded shortened corners at turned feet.
        N,M=36,38;rx=(w-.12)*.5+.009;z0=-.23;z1=(l-.11)*.5+.011
        rows=[]
        for j in range(M+1):
            t=j/M;row=[]
            for i in range(N+1):
                u=-1+2*i/N;z=z0+(z1-z0)*t+.048*sin(u*4+1)*(1-t)**3
                taper=max(0.,min(1.,(z-(.44*l-.27))/.16));xx=u*rx*(1-.30*taper*taper*(3-2*taper))
                env=sin(pi*i/N)**.62
                yy=max(.765,.772+.059*exp(-((u-.19)/.59)**2-((t-.52)/.28)**2)+.035*(.5+.5*sin(u*8.2+t*11.4))**2*env*sin(pi*t)**.65+.011*cos(u*18-t*14)*env)
                row.append((xx,yy,z))
            rows.append(row)
        for j in range(M):
            for i in range(N):
                q=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]]
                col=mix(BLEU,OCRE,.56 if j in (2,3,18,19,M-4,M-3) or i in (2,N-3) else .06*sin(i*.8+j*.4)**2)
                m.face(q,col,ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3)for a in q])
        m.courbe(rows[0],.012,AZUR,ÉTOFFE,10)
        for side,edge,sgn in (("foot",rows[-1],-1),("side",[q[-1]for q in rows],1),("side",[q[0]for q in rows],-1)):
            for k in range(len(edge)-1):
                aa,bb=edge[k:k+2]
                def low(q,kk):
                    loose=(abs(q[0])>(w-.12)*.5 or q[2]>(l-.11)*.5) and abs(q[2]-z0)>.08
                    return .690+.021*sin(kk*.41) if loose else .759
                ya,yb=low(aa,k),low(bb,k+1)
                q=[aa,bb,(bb[0],yb,bb[2]),(aa[0],ya,aa[2])]
                m.face(q if sgn>0 else q[::-1],BLEU,ÉTOFFE)

def chevet(d,x,z,y,a):
    m=d.lot("ChevetDeuxVeillees","Mobilier")
    with place(d,m,x,z,y,.68,.59,1.17,a):
        for u in (-.24,.24):
            for t in (-.21,.21):m.taille_douce((u,.09,t),(.11,.18,.11),NOYER,BOIS,coupe=.023)
        m.taille_douce((0,.39,0),(.62,.43,.53),AZUR,BOIS,coupe=.035)
        m.taille_douce((0,.69,0),(.68,.15,.59),NOYER,BOIS,coupe=.028)
        m.taille_douce((0,.43,.277),(.49,.23,.045),MIEL,BOIS,coupe=.016);m.poutre((-.063,.43,.308),(.063,.43,.308),.021,CUIVRE,LAITON)
        # Letter to partner, candle and two small keepsakes.
        m.taille_douce((-.14,.787,-.05),(.31,.035,.28),LIN,ÉTOFFE,coupe=.010)
        for i in range(4):m.poutre((-.27,.808,-.14+i*.046),(-.04-.026*(i%2),.808,-.14+i*.046),.004,NOYER,BOIS)
        m.boule((-.055,.816,.09),(.022,.008,.024),CUIVRE,ÉMAIL,18,8)
        m.fut((.20,.765,.04),(.20,.797,.04),.065,.077,CUIVRE,LAITON,28)
        m.fut((.20,.797,.04),(.20,1.04,.04),.038,.036,LIN,ÉTOFFE,24)
        m.poutre((.20,1.04,.04),(.20,1.063,.04),.007,FERNOIR,FER)

def ecritoire(d,x,z,y,a):
    m=d.lot("EcritoireLettresDeuxVeillees","Mobilier")
    with place(d,m,x,z,y,1.57,.82,1.11,a):
        for u in (-.64,.64):
            for t in (-.31,.31):m.taille_douce((u,.328,t),(.14,.656,.14),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.71,0),(1.57,.18,.82),MIEL,BOIS,coupe=.036)
        m.taille_douce((0,.94,-.28),(1.49,.25,.24),AZUR,BOIS,coupe=.028)
        for u in (-.44,0,.44):
            m.taille_douce((u,.94,-.15),(.39,.18,.035),NOYER,BOIS,coupe=.013);m.boule((u,.94,-.127),(.025,.025,.018),CUIVRE,LAITON,18,8)
        # Genuine book with angled page leaves and handwritten abstract lines, not copyrighted text.
        for u in (-.20,.20):
            with m.repere(u,.823,.055,0):
                m.taille_douce((0,.014,0),(.39,.036,.34),BLEU,BOIS,coupe=.012)
                for k in range(5):m.taille_douce((0,.039+k*.006,0),(.37,.005,.32),LIN,ÉTOFFE,coupe=.002)
                for k in range(5):
                    t=-.123+.048*k;m.poutre((-.14,.067,t),(.12-.03*(k%2),.067,t+.005),.003,NOYER,BOIS)
        m.courbe([(-.37,.898,-.11),(-.17,.899,.13),(.06,.898,.09),(.19,.899,-.01)],.007,CUIVRE,ÉTOFFE,8)
        recipient(m,.55,.803,.16,[(0,.039),(.016,.057),(.09,.062),(.12,.045),(.125,.038),(.108,.029),(.037,.022),(.018,.009)],"715f50",ÉMAIL,30)
        m.poutre((.54,.897,.16),(.42,1.043,.09),.009,NOYER,BOIS)
        # Feather-like carved quill shape (wooden stylized ornament).
        for k in range(5):
            y0=.95+k*.017;u=.49-.013*k;m.face([(u,y0,.12),(u-.045,y0+.018,.10),(u-.012,y0+.048,.09)],LIN,ÉTOFFE)

def coffre_haut(d,x,z,y,a):
    m=d.lot("RangementLingeCouple","Mobilier")
    with place(d,m,x,z,y,1.59,.70,1.15,a):
        for u in (-.69,.69):
            for t in (-.26,.26):m.taille_douce((u,.08,t),(.13,.16,.14),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.40,0),(1.51,.49,.63),AZUR,BOIS,coupe=.034)
        for u in (-.36,.36):
            m.taille_douce((u,.39,.318),(.62,.36,.047),MIEL,BOIS,coupe=.018)
            m.boule((u,.40,.348),(.033,.033,.020),CUIVRE,LAITON,16,8)
        m.taille_douce((0,.72,0),(1.59,.14,.70),NOYER,BOIS,coupe=.027)
        linge_plie(m,-.42,.793,-.02,.50,.48,LIN,1);linge_plie(m,-.40,.88,-.03,.46,.43,AZUR,2)
        linge_plie(m,.16,.794,.03,.43,.46,"c5aa86",0)
        # Roll with real winding on the end facing the player.
        r=.095;xc=.56;yc=.884;zc=-.01
        m.fut((xc,yc,zc-.167),(xc,yc,zc+.167),r,r,"a6b0a1",ÉTOFFE,38)
        m.courbe([(xc+(.008+(r-.012)*i/70)*cos(tau*2.6*i/70),yc+(.008+(r-.012)*i/70)*sin(tau*2.6*i/70),zc+.17)for i in range(71)],.004,AZUR,ÉTOFFE,7)

def panneau(d,x,z,y,a,v):
    m=d.lot("CadresVeillees","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.027),(.91,.70,.057),NOYER,BOIS,coupe=.022)
        m.bloc((0,0,.004),(.82,.61,.016),LIN,ÉTOFFE)
        if v<2:
            for k in range(6):
                t=tau*k/6;u=.19*cos(t);yy=.19*sin(t)
                m.face([(u-.034,yy,.019),(u,yy-.053,.019),(u+.034,yy,.019),(u,yy+.053,.019)],AZUR if (k+v)%2 else CUIVRE,ÉTOFFE)
            m.courbe([(.245*cos(tau*k/44),.245*sin(tau*k/44),.020)for k in range(45)],.007,OCRE,ÉTOFFE,8)
        elif v==2:
            # Original abstract remembered landscape in stitched pieces.
            for k,ton in enumerate(("a7ad9a",AZUR,BLEU)):
                h=-.19+k*.13;p0=[(-.36,h,.018)]
                for i in range(8):
                    u=-.36+i*.104;p0.append((u,h+.13+.08*sin(i*1.12+k),.018))
                for i in range(7):
                    a,b=p0[i+1],p0[i+2];m.face([(a[0],h,.018),(b[0],h,.018),b,a],ton,ÉTOFFE)
            m.boule((.21,.18,.021),(.046,.046,.006),OCRE,ÉTOFFE,18,8)
        else:
            for i in range(4):
                u=(i-1.5)*.16
                m.courbe([(u,-.22,.019),(u+.034,-.04,.019),(u-.021,.14,.019)],.008,AZUR,ÉTOFFE,8)
                for k in (-1,1):m.face([(u,.03,.021),(u+k*.057,.091,.021),(u+k*.018,.14,.021)],CUIVRE,ÉTOFFE)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisDeuxVeilleesTisse","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),AZUR if v==0 else CUIVRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.053,.013,l-.06),LIN,ÉTOFFE)
        for t in (-l*.36,0,l*.36):
            for u in (-w*.22,w*.22):
                m.face([(u-.14,.039,t),(u,.039,t-.14),(u+.14,.039,t),(u,.039,t+.14)],OCRE,ÉTOFFE)
                m.face([(u-.066,.040,t),(u,.040,t-.066),(u+.066,.040,t),(u,.040,t+.066)],LIN,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des deux veillées, E00198",ANCHOR,NORMAL,ambiance="logis",recul=2.18)
    d.plan.update(court=NOM,superpose=True,largeur_entree=.84,largeur_sortie=.82,portee=3.0,accueil=2.08,orientation_accueil=1.147,
      axe=[[0,0],[0,-2.08],[0,-4.75]],eclairage={"fond":"dfd6bf","ambiant":"e2dcc8","energie":.38,"brume":"d8d0b8","densite":.0022,"lueur":.36})
    architecture(d)
    foyer(d,-5.36,-4.50,0,-pi/2);banc_cuisine(d,-5.22,-1.38,0,-pi/2)
    table_deux(d,3.55,-3.15,0);chaise(d,3.55,-1.98,0,pi,0);chaise(d,3.55,-4.31,0,0,1)
    garde_manger(d,5.48,-4.95,0,pi/2,2.02);coffre_entree(d,3.50,-.84,0,pi);patere(d,5.68,-1.02,0,pi/2)
    panneau(d,-3.91,-.30,2.15,pi,0);panneau(d,3.91,-.30,2.15,pi,1);panneau(d,6.21,-4.63,2.09,pi/2,4)
    tapis(d,0,-2.35,0,2.25,2.66,0);tapis(d,3.9,-5.09,0,1.37,1.10,1)
    lit_couple(d,-3.42,-2.12,H,pi);chevet(d,-5.02,-3.17,H,-pi/2)
    ecritoire(d,4.93,-2.55,H,pi/2);chaise(d,3.35,-1.35,H,pi/2,1);coffre_haut(d,5.48,-5.30,H,pi/2)
    coffre_haut(d,-5.42,-5.0,H,-pi/2);panneau(d,-3.91,-.30,H+2.10,pi,0);panneau(d,3.91,-.30,H+2.10,pi,1)
    panneau(d,-6.21,-4.63,H+1.93,-pi/2,2);panneau(d,6.21,-4.63,H+1.93,pi/2,3)
    tapis(d,-1.4,-5.20,H,1.58,1.66,1)
    for x,z,p,t,r,e in [(0,-2.35,H,"f4e3bf",4.55,1.28),(-4.2,-4.0,H,"f5d69a",3.9,1.24),(3.8,-3.12,H,"fae3b4",4.2,1.42),(-3.9,-5.55,H,"ecdfc6",3.5,1.13),(3.8,-5.75,H,"e8e3cf",3.5,1.18),(-3.7,-2.2,H+H2,"f4dcb3",4.0,1.21),(3.4,-2.35,H+H2,"e6e9d1",4.0,1.16),(-3.8,-5.4,H+H2,"f2e3be",3.65,1.16),(3.8,-5.4,H+H2,"ede3c8",3.65,1.10)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Arrivée",0,-2.08,0),("Foyer",-3.95,-4.50,0),("Cuisine",-3.70,-1.38,0),("Table",2.10,-3.15,0),("Garde-manger",4.25,-5.15,0),("Retour",2.10,-1.35,0),("Pied de volée",-4.65,ZA,0),("Palier",4.70,ZA,H),("Galerie",4.40,-5.23,H),("Écritoire",3.60,-2.55,H),("Chambre",-1.92,-2.12,H),("Linge",-4.05,-5.0,H)]
    for n,x,z,y in stations:d.repere(n,x,z,y)
    vues=[("entree",(0,1.67,-2.08),(-5.36,1.22,-4.50),73),("foyer",(-3.95,1.67,-4.50),(-5.36,1.18,-4.50),71),("cuisine",(-3.70,1.67,-1.38),(-5.22,1.08,-1.38),72),("repas",(2.10,1.67,-3.15),(3.55,1.04,-3.15),70),("garde-manger",(4.25,1.67,-5.15),(5.48,.91,-4.95),70),("retour",(2.10,1.67,-1.35),(3.50,.90,-.84),72),("montee",(-4.65,1.67,ZA),(0,2.1,ZA),73),("galerie",(4.40,H+1.67,-5.23),(0,H+1.15,-3.0),73),("chambre",(-1.92,H+1.67,-2.12),(-3.42,H+.90,-2.12),73),("ecritoire",(3.60,H+1.67,-2.55),(4.93,H+.90,-2.55),72),("linge",(-4.05,H+1.67,-5.0),(-5.42,H+1.05,-5.0),72),("sortie",(0,1.67,-4.42),(0,1.30,-.10),72),
      ("detail-chaudron",(-3.95,1.67,-4.50),(-5.02,.97,-4.50),47),("detail-tisons",(-3.95,1.67,-4.50),(-5.06,.36,-4.50),46),("detail-cuisine",(-3.70,1.67,-1.38),(-5.11,1.04,-1.38),47),("detail-repas",(2.10,1.67,-3.15),(3.43,.92,-3.15),46),("detail-vaisselle",(4.25,1.67,-5.15),(5.35,.87,-4.95),48),("detail-retour",(2.10,1.67,-1.35),(3.42,.82,-.84),48),("detail-lit",(-1.92,H+1.67,-2.12),(-3.42,H+.82,-2.12),47),("detail-chevet",(-4.08,H+1.67,-3.84),(-5.02,H+.88,-3.17),46),("detail-lettres",(3.60,H+1.67,-2.55),(4.82,H+.86,-2.55),46),("detail-linge",(-4.05,H+1.67,-5.0),(-5.32,H+.93,-5.0),46),("detail-patere",(4.48,1.67,-1.65),(5.55,1.25,-1.02),46),("detail-assises",(2.30,1.67,-1.98),(3.55,.61,-1.98),46)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    d.plan["parcours"]=[[0,-2.08],[-3.95,-4.50],[-3.70,-1.38],[-3.63,-4.9],[0,-4.9],[2.10,-3.15],[2.10,-1.35],[2.10,-3.15],[2.10,-5.65],[4.25,-5.65],[4.25,-5.15],[2.10,-5.65],[0,-5.65],[-3.55,-6.14],[-4.65,-6.14],[-4.65,ZA],[A,ZA,0],[B,ZA,H],[4.70,ZA,H],[4.70,-6.25,H],[4.40,-5.23,H],[3.60,-2.55,H],[3.60,-5.23,H],[-1.92,-5.23,H],[-1.92,-2.12,H],[-1.92,-4.95,H],[-4.05,-5.0,H],[-1.92,-5.23,H],[4.40,-5.23,H],[4.70,-6.25,H],[4.70,ZA,H],[B,ZA,H],[A,ZA,0],[-4.65,ZA],[-4.65,-6.14],[-3.55,-6.14],[0,-5.65],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00198");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie);q=sortie/"jeu/monde/interieurs_001_additions";q.mkdir(parents=True,exist_ok=True)
    (q/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
