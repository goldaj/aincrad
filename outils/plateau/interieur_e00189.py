"""E00189 Foyer des relèves — guilde originale de trois guides, non canonique."""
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
KEY="e00189";ID=100189;SCENE="E00189";NOM="Foyer des relèves"
W,D=14.217955199,11.502344725;H,H2=4.640776804,3.769343395
ANCHOR=(3103.793577881,1291.576317139);NORMAL=(.598744057,.800940418)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
A,B,ZA,E=-4.90,4.90,-9.22,.91
IV="c9cabd";MIEL="bb9873";NOYER="51473c";AZUR="8b9b76";BLEU="42564d";CUIVRE="9d7347";OCRE="b18b5c";LIN="cfc2a1";FERNOIR="47484a";PIERRES=("9c9b89","b0b09b","938f7c","b5b2a1","8c9382")
PLANCHES=("977a55","9d815e","b2946d","a58c64","8f7559");DALLES=("a4a59a","8c9283","b1b1a2","aab4a1","9da49c")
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
    sx,sz,sy=W/16.64,D/10.24,H/3.829
    u=-span*((i+.5)/nb-.5);w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426)
    typ="clos" if (i+cote*5+n*3)%11==3 else "journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",BLEU if n==0 else NOYER)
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


def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for c in range(4):
            span=W if c%2==0 else D;nb=(5,2,4,2)[c]
            baies=[fenetre(n,c,i,span,nb)for i in range(nb)if not(c==0 and n==0 and i==2)]
            if c==0 and n==0:baies.append(huis(0,1.931044396,3.323324627,ferme=True,modele="Releves",couleur=BLEU))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IV,bois=BLEU if n==0 else NOYER,lambris=1.18 if n==0 else .82,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.76,.54))
    sol(d,0,X1,Z1,Z0,teintes=PLANCHES)
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):
        sol(d,x0,x1,z0,z1,y=H,teintes=PLANCHES)
    m=d.lot("GardeRelevesPanneaux","Charpente")
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=False)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=False)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.69,H,n=25,ouvert=False,retour=None,couleur=BLEU)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.81,aisseliers=False)
    # Two privacy dividers, not full rooms: entry to beds remains open.
    mur(d,0,-2.16,4.0,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=BLEU,lambris=.82,baies=[huis(.13,1.54,2.38,modele="QuartiersReleves")])
    m=d.lot("VolleeRelevesEcarts","Ornement")
    for i in range(5):
        x=A+.88+i*1.72;yy=.31+.23*i
        with m.repere(x,yy,ZA+.947):
            m.taille_douce((0,0,0),(.68,.44,.037),NOYER,BOIS,coupe=.019)
            m.bloc((0,0,.025),(.59,.35,.015),AZUR,BOIS)
            m.courbe([(-.22,-.11,.039),(0,.14,.039),(.22,-.11,.039)],.009,LIN,BOIS,8)
            m.boule((0,-.045,.04),(.028,.028,.012),CUIVRE,LAITON,18,8)

def panneau_releves(d,x,z,y,a):
    # Occupants move the three marked wooden tokens between departure and return.
    m=d.lot("TableauToursGuildeOriginal","Mobilier")
    with place(d,m,x,z,y,2.80,.54,2.76,a):
        for u in (-1.17,1.17):
            m.taille_douce((u,.46,-.08),(.14,.92,.16),NOYER,BOIS,coupe=.027)
            m.taille_douce((u,.105,-.02),(.24,.21,.53),NOYER,BOIS,coupe=.036)
        m.taille_douce((0,1.76,-.105),(2.80,1.99,.20),NOYER,BOIS,coupe=.047)
        for i in range(5):
            u=(i-2)*.515
            m.taille_douce((u,1.76,.008),(.486,1.83,.045),("7e9274","89977b","7b8b74")[i%3],BOIS,coupe=.011)
        for u in (-1.30,1.30):m.taille_douce((u,1.76,.057),(.10,1.98,.12),MIEL,BOIS,coupe=.025)
        for yy in (.82,2.68):m.taille_douce((0,yy,.053),(2.80,.10,.12),MIEL,BOIS,coupe=.025)
        # Three column headers: sunrise, compass and sunset, geometric original motif, no borrowed logo.
        for j,cx in enumerate((-.86,0,.86)):
            m.taille_douce((cx,2.41,.054),(.69,.31,.05),NOYER,BOIS,coupe=.021)
            if j==1:
                for k in range(4):
                    phi=k*pi/2
                    m.face([(cx+.024*cos(phi)+.023*cos(phi+pi/2),2.41+.024*sin(phi)+.023*sin(phi+pi/2),.086),(cx+.13*cos(phi),2.41+.13*sin(phi),.086),(cx+.024*cos(phi)-.023*cos(phi+pi/2),2.41+.024*sin(phi)-.023*sin(phi+pi/2),.086)],LIN,BOIS)
            else:
                m.boule((cx,2.40,.085),(.089,.078,.008),OCRE,BOIS,24,10)
                for k in range(7):
                    ang=k*pi/6
                    m.poutre((cx+.104*cos(ang),2.40+.104*sin(ang),.086),(cx+.134*cos(ang),2.40+.134*sin(ang),.086),.007,CUIVRE,BOIS)
                if j==2:m.bloc((cx,2.38,.096),(.29,.048,.009),NOYER,BOIS)
        for col in range(3):
            cx=(col-1)*.86
            for row in range(3):
                yy=2.04-row*.34
                m.poutre((cx,yy,.021),(cx,yy,.145),.018,FERNOIR,FER)
                m.boule((cx,yy,.142),(.029,.033,.027),MIEL,BOIS,16,8)
                if (col,row) in ((0,0),(1,1),(2,2),(0,2)):
                    m.courbe([(cx-.035,yy-.026,.145),(cx,yy+.018,.161),(cx+.035,yy-.026,.145)],.007,LIN,ÉTOFFE,8)
                    m.taille_douce((cx,yy-.121,.137),(.185,.222,.036),("b28654","889b8b","873e37")[row],BOIS,coupe=.022)
                    for k in range(3):m.poutre((cx-.055,yy-.09-k*.043,.159),(cx+.042,yy-.09-k*.043,.159),.005,LIN,BOIS)
        m.taille_douce((0,.790,.045),(2.64,.13,.28),NOYER,BOIS,coupe=.028)
        # Rolled shared route list and compass plate attached to lower tray.
        for j in range(3):
            x0=-.87+j*.28
            m.fut((x0-.12,.90,.039),(x0+.12,.90,.039),.055,.046,LIN,ÉTOFFE,24)
            m.courbe([(x0,.91+.056*cos(tau*k/25),.039+.056*sin(tau*k/25))for k in range(25)],.009,CUIVRE,ÉTOFFE,8)

def besace(m,x,y,z,w,h,d,v):
    # Bulging gusset; rounded flap with separately attached buckle and stitching.
    n=42;M=24;rows=[]
    for j in range(1,M):
        t=pi*j/M;kz=cos(t);r=sin(t)**.64
        row=[]
        for i in range(n):
            a=tau*i/n;c=cos(a);s=sin(a)
            row.append((x+w*.49*(1 if c>0 else -1)*abs(c)**.64*r,y+h*.5*kz,z+d*.50*(1 if s>0 else -1)*abs(s)**.64*r))
        rows.append(row)
    for j,(aa,bb) in enumerate(zip(rows,rows[1:])):
        for i in range(n):
            k=(i+1)%n;m.face([aa[i],aa[k],bb[k],bb[i]],melange(v,.83+.17*sin(pi*(j+1)/M)+.025*sin(i*.36+j*.42)),ÉTOFFE)
    for i in range(n):
        k=(i+1)%n;m.face([(x,y+h*.5,z),rows[0][k],rows[0][i]],v,ÉTOFFE);m.face([(x,y-h*.5,z),rows[-1][i],rows[-1][k]],melange(v,.81),ÉTOFFE)
    for j in range(10):
        t=j/10.;z0=z+d*.5+.013
        yy=y+h*.34-.17*t
        ww=w*(.37-.054*t)
        m.face([(x-ww,yy,z0-.015*(1-t)),(x+ww,yy,z0-.015*(1-t)),(x+ww,yy-.018,z0),(x-ww,yy-.018,z0)],melange(v,.88+.05*t),ÉTOFFE)
    for j in range(9):
        xx=x+(j-4)*w*.075
        m.poutre((xx,y+h*.11,z+d*.5+.022),(xx+.019,y+h*.11,z+d*.5+.021),.004,LIN,ÉTOFFE)
    for s in (-1,1):
        cx=x+s*w*.19;yy=y+h*.06;zz=z+d*.5+.023
        for xx in (cx-.022,cx+.022):m.poutre((xx,yy-.028,zz),(xx,yy+.028,zz),.007,CUIVRE,LAITON)
        for py in (yy-.028,yy+.028):m.poutre((cx-.022,py,zz),(cx+.022,py,zz),.007,CUIVRE,LAITON)
        m.poutre((cx,yy-.021,zz),(cx,yy+.021,zz),.004,FERNOIR,FER)
    m.courbe([(x-w*.25,y+h*.42,z),(x-w*.21,y+h*.62,z),(x+w*.21,y+h*.62,z),(x+w*.25,y+h*.42,z)],.018,NOYER,ÉTOFFE,10)

def rack_outils(d,x,z,y,a):
    m=d.lot("RatelierSortiesTroisGuides","Mobilier")
    with place(d,m,x,z,y,2.38,.68,2.13,a):
        for u in (-1.07,1.07):
            m.taille_douce((u,1.06,0),(.18,2.12,.65),NOYER,BOIS,coupe=.041)
        for yy in (.18,.86,1.59,2.03):
            m.taille_douce((0,yy,0),(2.22,.13,.64),MIEL,BOIS,coupe=.028)
            m.taille_douce((0,yy-.027,.336),(2.22,.055,.036),NOYER,BOIS,coupe=.012)
        for i,(cx,v) in enumerate(((-.66,"655b40"),(.03,"535e4a"),(.66,"885f45"))):
            besace(m,cx,1.159,.006,.56,.47,.42,v)
        # Three distinct supplies: roll with tied strap, coil and hooded lantern.
        for i in range(3):
            z0=-.16+i*.14
            m.fut((-.91,.302,z0),(-.39,.302,z0),.061,.058,("a79264","b6ae8f","75896b")[i],ÉTOFFE,28)
            for x0 in (-.77,-.53):m.courbe([(x0,.302+.064*cos(tau*k/24),z0+.064*sin(tau*k/24))for k in range(25)],.008,NOYER,ÉTOFFE,8)
        m.courbe([(.16+.174*cos(tau*k/98)*(.99-.002*k),.261+.0016*k,.174*sin(tau*k/98))for k in range(197)],.024,"999071",ÉTOFFE,10)
        m.fut((.76,.245,0),(.76,.289,0),.128,.128,FERNOIR,FER,30)
        m.fut((.76,.294,0),(.76,.515,0),.089,.091,"d9b66d",VITRE,28)
        for k in range(6):
            aa=k*tau/6;u=.76+.12*cos(aa);t=.12*sin(aa)
            m.poutre((u,.29,t),(u,.53,t),.013,FERNOIR,FER)
        profil(m,.76,.53,0,[(0,.13),(.035,.128),(.086,.045),(.10,.036)],FERNOIR,FER,n=30)
        m.courbe([(.76-.06,.64,0),(.76,.705,0),(.76+.06,.64,0)],.011,CUIVRE,LAITON,10)
        # Shelf high: folded route sheets tied to individual wooden tags.
        for i in range(3):
            cx=(i-1)*.69
            for j in range(4):m.taille_douce((cx,1.665+j*.023,-.01+j*.018),(.48,.021,.41),("b4a584","c0b392","c9c09f")[i],ÉTOFFE,coupe=.006)
            m.poutre((cx,1.775,-.16),(cx,1.775,.18),.012,CUIVRE,ÉTOFFE)

def banc_prepa(d,x,z,y,a):
    m=d.lot("BancPaquetagesReleves","Mobilier")
    with place(d,m,x,z,y,2.12,.89,1.20,a):
        for u in (-.84,.84):
            for t in (-.30,.30):
                m.taille_douce((u,.35,t),(.165,.70,.16),NOYER,BOIS,coupe=.032)
                m.boule((u,.51,t+.09),(.023,.023,.011),CUIVRE,FER,14,6)
        for z0 in (-.28,.28):m.taille_douce((0,.25,z0),(1.68,.095,.105),NOYER,BOIS,coupe=.02)
        m.taille_douce((0,.79,0),(2.12,.18,.89),MIEL,BOIS,coupe=.043)
        for i in range(2):
            t=(i-.5)*.24
            m.poutre((-.95,.884,t),(.95,.884,t),.003,NOYER,BOIS)
        # Folding cloth roll, hollow cup, small copper pocket compass on strap.
        # Rolled cloak fabric with one continuous spiral, two ties and visible curled seam.
        yc,zc,rr=1.025,-.11,.141
        n=144;rows=[]
        for i in range(n+1):
            t=i/n;aa=5.0*tau*t;rad=.022+(rr-.022)*t
            rows.append([(-.84+j*.63/10,yc+rad*cos(aa),zc+rad*sin(aa)+.004*sin(j*pi/10)*sin(aa*2))for j in range(11)])
        for i in range(n):
            for j in range(10):
                q=[rows[i][j],rows[i+1][j],rows[i+1][j+1],rows[i][j+1]]
                m.face(q,melange("8a9b79",.82+.14*i/n+.035*sin(i*.36)),ÉTOFFE,uv=[(q[0][0]/.75,i/n),(q[1][0]/.75,(i+1)/n),(q[2][0]/.75,(i+1)/n),(q[3][0]/.75,i/n)])
        # Trace spiral ends and bind the outer contour separately, not coplanar discs.
        for j in (0,10):m.courbe([r[j]for r in rows],.005,LIN,ÉTOFFE,8)
        for u in (-.69,-.38):
            m.courbe([(u,yc+(rr+.006)*cos(tau*k/48),zc+(rr+.006)*sin(tau*k/48))for k in range(49)],.009,NOYER,ÉTOFFE,10)
        m.fut((.12,.886,.043),(.12,.922,.043),.121,.122,CUIVRE,LAITON,44)
        m.fut((.12,.922,.043),(.12,.928,.043),.102,.102,IV,ÉMAIL,42)
        for k in range(8):
            a=tau*k/8
            m.poutre((.12+.071*cos(a),.932,.043+.071*sin(a)),(.12+.094*cos(a),.932,.043+.094*sin(a)),.004,NOYER,BOIS)
        m.face([(.12-.028,.936,.043),(.12+.033,.936,.043-.061),(.12+.03,.936,.043+.019)],"80453a",ÉMAIL)
        m.courbe([(.22,.912,.043),(.32,.893,.12),(.39,.89,.24),(.48,.89,.15)],.012,NOYER,ÉTOFFE,10)
        recipient(m,.74,.886,-.09,[(0,.057),(.015,.071),(.17,.089),(.185,.084),(.174,.068),(.05,.049),(.029,.015)],"a4a589",ÉMAIL,32)
        m.courbe([(.819,.94,-.09),(.902,.953,-.09),(.91,1.014,-.09),(.85,1.05,-.09),(.819,1.05,-.09)],.015,"a4a589",ÉMAIL,12)

def table_repas(d,x,z,y,a):
    m=d.lot("TableRelaisDiscussions","Mobilier")
    with place(d,m,x,z,y,2.86,1.31,1.26,a):
        for u in (-1.17,1.17):
            m.taille_douce((u,.32,0),(.15,.64,.91),NOYER,BOIS,coupe=.04)
            m.taille_douce((u,.105,0),(.28,.18,1.13),NOYER,BOIS,coupe=.05)
            for t in (-.27,.27):m.boule((u+.078,.32,t),(.025,.025,.025),CUIVRE,FER,14,8)
        m.taille_douce((0,.45,0),(2.31,.13,.14),BLEU,BOIS,coupe=.028)
        m.taille_douce((0,.74,0),(2.86,.19,1.31),MIEL,BOIS,coupe=.046)
        for zz in (-.33,.16):m.poutre((-1.34,.838,zz),(1.34,.838,zz),.004,NOYER,BOIS)
        # Top uses narrow runner with folded raised ripples, not flat graphic.
        for j in range(28):
            v=-1.24+j*2.48/28;w=v+2.48/28
            m.face([(v,.844+.007*sin(j*.8),-.17),(w,.844+.007*sin((j+1)*.8),-.17),(w,.846,.19),(v,.846,.19)],AZUR if j%7!=2 else LIN,ÉTOFFE)
        for i,(u,t) in enumerate(((-.84,.36),(0,-.36),(.86,.36))):
            recipient(m,u,.843,t,[(0,.115),(.028,.158),(.052,.185),(.066,.181),(.056,.159),(.035,.111),(.025,.025)],("b69976","c5b59b","8c9b8b")[i],ÉMAIL,42)
            for k in range(3):
                ang=k*tau/3;m.boule((u+.07*cos(ang),.902,t+.07*sin(ang)),(.045,.037,.062),("ac783e","856c41","747956")[i],FRUIT,16,10)
            recipient(m,u+.23,.843,t-.15,[(0,.043),(.021,.059),(.14,.07),(.16,.065),(.148,.053),(.033,.035),(.021,.006)],IV,ÉMAIL,30)
        # Pot of tea and small torn bread rounds on shared board.
        recipient(m,0,.843,.07,[(0,.099),(.036,.16),(.11,.18),(.25,.13),(.28,.125),(.283,.102),(.25,.101),(.10,.143),(.04,.04)],"526d59",ÉMAIL,44)
        m.courbe([(.175,.94,.07),(.25,.99,.07),(.245,1.055,.07),(.123,1.10,.07)],.018,"526d59",ÉMAIL,14)
        m.taille_douce((.48,.861,.03),(.55,.041,.29),NOYER,BOIS,coupe=.045)
        for i in range(3):
            m.boule((.29+.17*i,.937,.03+(.05 if i==1 else -.01)),(.092,.054,.099),"b8914f",PATE,28,12)

def assise(d,x,z,y,a,v):
    m=d.lot("AssisesRelais","Mobilier")
    w,l=(2.13,.53) if v==0 else (.73,.62)
    hh=.62 if v==0 else 1.08
    with place(d,m,x,z,y,w,l,hh,a):
        for u in (-w*.38,w*.38):
            for t in (-l*.31,l*.31):
                m.taille_douce((u,.245,t),(.14,.49,.14),NOYER,BOIS,coupe=.024)
        m.taille_douce((0,.52,0),(w,.13,l),MIEL,BOIS,coupe=.039)
        if v:
            for u in (-w*.38,w*.38):m.taille_douce((u,.77,-.23),(.10,.56,.11),NOYER,BOIS,coupe=.021)
            for yy in (.73,.90):m.taille_douce((0,yy,-.235),(w-.10,.095,.075),BLEU,BOIS,coupe=.024)
            coussin(m,0,.621,0,w-.12,l-.13,.09,"927d55")
        else:
            for t in (-.16,.16):m.taille_douce((0,.29,t),(w-.22,.075,.09),BLEU,BOIS,coupe=.018)
            m.taille_douce((0,.605,0),(w*.81,.05,l-.12),AZUR,ÉTOFFE,coupe=.025)

def linge_plie_releve(m,x,y,z,w,l,ton,seed=0):
    """Linge plié deux fois : trois plis non uniformes, bords arrondis
    et retours de tissu. Les couches se touchent uniquement aux plis."""
    for level in range(3):
        N,M=(12,12) if level<2 else (20,18)
        wi=w*(1-.055*level);li=l*(1-.039*level)
        xc=x+.014*level;zc=z-.010*level
        def pt(i,j):
            u=i/N;v=j/M
            # Le bord enseveli reste droit ; à l'extrémité visible, petites
            # irrégularités du pli et ondulations de matière.
            xx=xc+wi*(u-.5)+.004*sin(9*v+seed+level)*sin(pi*u)
            zz=zc+li*(v-.5)+.006*sin(7*u+seed+level)*sin(pi*v)
            yy=y+.024+.023*level+.006*sin(3*pi*u+.30*sin(pi*v)+seed)*sin(pi*u)*sin(pi*v)
            yy+=.005*max(0.,1-v/.16)**2
            return xx,yy,zz
        col=melange(ton,1-.075*level)
        for i in range(N):
            for j in range(M):
                m.face([pt(i,j),pt(i,j+1),pt(i+1,j+1),pt(i+1,j)],col,ÉTOFFE)
        bord=[(i,0)for i in range(N+1)]+[(N,j)for j in range(1,M+1)]+[(i,M)for i in range(N-1,-1,-1)]+[(0,j)for j in range(M-1,0,-1)]
        for idx,a in enumerate(bord):
            b=bord[(idx+1)%len(bord)]
            p,q=pt(*a),pt(*b)
            m.face([p,q,(q[0],q[1]-.024,q[2]),(p[0],p[1]-.024,p[2])],melange(ton,.85-.05*level),ÉTOFFE)
        # Ourlet visible sur le pli où l'occupant a rabattu le tissu.
        m.courbe([(pt(i,M)[0],pt(i,M)[1]+.002,pt(i,M)[2]-.003)
                  for i in range(N+1)],.0037,melange(ton,.61),ÉTOFFE,6,lisser=True)


def rouleau_releve(m,x,y,z,l,r,ton):
    """Spirale ouverte, section visible aux deux bouts, point bas appuyé.
    Pas de cylindre plein qui simulerait le linge."""
    N=96;A=tau*2.25
    def p(i,v,thick=0):
        t=A*i/N;rad=r*(.16+.84*i/N)+thick
        return (x+rad*cos(t+pi),y+r+rad*sin(t+pi),z+v*l*.5)
    for i in range(N):
        m.face([p(i,-1),p(i+1,-1),p(i+1,1),p(i,1)],ton,ÉTOFFE)
        for side in (-1,1):
            q=[p(i,side),p(i,side,-.004),p(i+1,side,-.004),p(i+1,side)]
            m.face(q if side==1 else q[::-1],melange(ton,.80),ÉTOFFE)
    for side in (-1,1):
        m.courbe([p(i,side,.001)for i in range(N+1)],.0026,melange(ton,.70),ÉTOFFE,6,lisser=True)


def coffre_personnel(d,x,z,y,a,v):
    m=d.lot("MallesIndividuellesReleves","Mobilier")
    w,l=(1.34,.70) if v==0 else (.91,.66) if v==1 else (1.45,.78)
    h=.76 if v==0 else .96 if v==1 else .68
    with place(d,m,x,z,y,w,l,h+.20,a):
        for u in (-w*.39,w*.39):
            for t in (-l*.35,l*.35):m.taille_douce((u,.083,t),(.13,.166,.13),NOYER,BOIS,coupe=.028)
        m.taille_douce((0,h*.53,0),(w-.03,h*.72,l-.022),("8a7859","71826d","866655")[v],BOIS,coupe=.048)
        m.taille_douce((0,h-.065,0),(w,.13,l),NOYER,BOIS,coupe=.038)
        for u in (-w*.36,w*.36):
            m.taille_douce((u,h*.54,l*.5),(.068,h*.61,.028),CUIVRE,LAITON,coupe=.009)
            for yy in (h*.39,h*.68):m.boule((u,yy,l*.5+.022),(.018,.018,.012),FERNOIR,FER,12,6)
        m.taille_douce((0,h*.67,l*.5),(.17,.10,.035),FERNOIR,FER,coupe=.014)
        m.boule((0,h*.67,l*.5+.026),(.029,.025,.018),CUIVRE,LAITON,20,10)
        if v==0:
            recipient(m,-.30,h+.004,0,[(0,.071),(.018,.090),(.18,.098),(.19,.084),(.17,.074),(.04,.059),(.025,.009)],"7b9180",ÉMAIL,32)
            linge_plie_releve(m,.28,h,0,.42,.34,LIN,1)
            # Médaille privée gravée, souvenir d'une relève terminée.
            m.fut((-.072,h,.17),(-.072,h+.014,.17),.043,.043,CUIVRE,LAITON,28)
            m.courbe([(-.072+.035*cos(tau*i/28),h+.016,.17+.035*sin(tau*i/28))
                      for i in range(29)],.003,OCRE,LAITON,6,cap=False,lisser=True)
            m.poutre((-.094,h+.017,.17),(-.072,h+.017,.190),.004,NOYER,BOIS)
            m.poutre((-.072,h+.017,.190),(-.050,h+.017,.17),.004,NOYER,BOIS)
        elif v==1:
            m.boule((-.10,h+.069,0),(.082,.069,.081),"af9362",BOIS,24,12)
            m.taille_douce((.13,h+.04,.02),(.24,.076,.25),AZUR,BOIS,coupe=.023)
        elif y>0:
            # Couchage est : silhouettes propres aux effets personnels.
            # Rouleau serré, linge plié, sachet souple noué. Le stockage de
            # départ du rez reste strictement le rangement original.
            rouleau_releve(m,-.43,h,0,.49,.077,"a7a78a")
            linge_plie_releve(m,-.04,h,-.024,.36,.38,"837a62",2)
            coussin(m,.38,h+.064,.015,.32,.38,.128,"c7b594")
            # Lacet à deux boucles visible sur la poche, ne traverse pas
            # la surface galbée au milieu du tissu.
            m.courbe([(.38+.069*cos(i*tau/32),h+.123+.008*sin(i*tau/32),.018+.046*sin(i*tau/32))
                      for i in range(33)],.005,NOYER,ÉTOFFE,8,cap=False,lisser=True)
            m.courbe([(.38,h+.126,.020),(.435,h+.136,.080),(.45,h+.119,.133)],.005,NOYER,ÉTOFFE,8,lisser=True)
        else:
            for i in range(3):
                u=-.40+i*.33
                m.taille_douce((u,h+.084,0),(.29,.16,.51),("a7a78a","837a62","c7b594")[i],ÉTOFFE,coupe=.047)
                for yy in (h+.05,h+.12):m.poutre((u-.11,yy,.263),(u+.11,yy,.263),.006,LIN,ÉTOFFE)

def lit_releve(d,x,z,y,a,v):
    # Three silhouettes, distinct support furniture and textile folds.
    m=d.lot("CouchettesRelevesTroisOccupants","Mobilier")
    w,l=(1.14,2.25) if v==0 else (1.29,2.11) if v==1 else (1.21,2.22)
    tb=("6b775c","b89b72","78665e")[v];shade=("b2ae91","d0c3a5","ac9b82")[v]
    with place(d,m,x,z,y,w,l,1.16,a):
        if v==0:
            for u in (-w*.42,w*.42):
                for t in (-l*.42,l*.42):m.taille_douce((u,.34,t),(.13,.68,.13),NOYER,BOIS,coupe=.029)
            for u in (-w*.42,w*.42):m.taille_douce((u,.51,0),(.115,.17,l-.11),MIEL,BOIS,coupe=.027)
            m.taille_douce((0,.84,-l*.44),(w-.05,.36,.13),BLEU,BOIS,coupe=.035)
        elif v==1:
            for t in (-l*.38,l*.38):
                m.taille_douce((0,.24,t),(w-.09,.48,.18),NOYER,BOIS,coupe=.043)
            for u in (-w*.43,w*.43):m.taille_douce((u,.50,0),(.115,.20,l-.10),NOYER,BOIS,coupe=.033)
            for u in (-w*.34,0,w*.34):
                m.taille_douce((u,.84,-l*.44),(.13,.39,.11),MIEL,BOIS,coupe=.026)
            m.taille_douce((0,1.02,-l*.44),(w-.08,.085,.12),NOYER,BOIS,coupe=.026)
        else:
            m.taille_douce((0,.31,0),(w-.06,.61,l-.06),BLEU,BOIS,coupe=.045)
            for i in range(2):
                t=(i-.5)*.76
                m.taille_douce((w*.5-.01,.31,t),(.045,.31,.68),MIEL,BOIS,coupe=.024)
                m.poutre((w*.5+.015,.32,t-.06),(w*.5+.015,.32,t+.06),.016,CUIVRE,LAITON)
            m.taille_douce((0,.84,-l*.44),(w-.12,.37,.11),NOYER,BOIS,coupe=.06)
        m.taille_douce((0,.6675,0),(w-.10,.18,l-.10),LIN,ÉTOFFE,coupe=.048)
        coussin(m,0,.829,-l*.28,w*.68,.48,.151,shade)
        # Non-uniform blanket with actual edge volume, tailored to bed variant.
        N,M=32,42;rx=(w-.10)*.5+.012;z0=-.24;z1=(l-.10)*.5+.012;rows=[]
        for j in range(M+1):
            t=j/M;row=[]
            for i in range(N+1):
                u=-1+2*i/N;z=z0+(z1-z0)*t+.038*cos(3*u+v)*(1-t)**3
                taper=max(0.,min(1.,(z-(.42*l-.27))/.18));xx=u*rx*(1-(.24 if v==0 else .03)*taper*taper*(3-2*taper))
                env=sin(pi*i/N)**.60
                yy=max(.765,.773+.057*exp(-((u-.25+v*.17)/.54)**2-((t-.53)/.29)**2)+.028*(.5+.5*sin(u*(7+v)+t*10.4))**2*env*sin(pi*t)**.5+.013*cos(u*(13+2*v)-t*12)*env)
                row.append((xx,yy,z))
            rows.append(row)
        for j in range(M):
            for i in range(N):
                q=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]]
                flag=(j in (2,3,M-5,M-4) and v!=1) or (i in (2,N-3) and v==1) or (v==2 and j in (20,21,24,25))
                m.face(q,mix(tb,shade,.57 if flag else .10*sin(i*.5+j*.7+v)**2),ÉTOFFE,uv=[(a[0]/.75,a[2]/.75)for a in q])
        m.courbe(rows[0],.011,shade,ÉTOFFE,10)
        for edge,sgn in ((rows[-1],-1),([r[-1]for r in rows],1),([r[0]for r in rows],-1)):
            for k in range(len(edge)-1):
                aa,bb=edge[k:k+2]
                def low(q,kk):return .676+.023*sin(kk*.37+v) if (abs(q[0])>(w-.10)*.5 or q[2]>(l-.10)*.5) and abs(q[2]-z0)>.08 else .759
                q=[aa,bb,(bb[0],low(bb,k+1),bb[2]),(aa[0],low(aa,k),aa[2])]
                m.face(q if sgn>0 else q[::-1],tb,ÉTOFFE)


def rangement_guilde(d,x,z,y,a):
    m=d.lot("CommodeJournalCommun","Mobilier")
    with place(d,m,x,z,y,2.24,.79,1.34,a):
        for u in (-.96,.96):
            for t in (-.28,.28):m.taille_douce((u,.095,t),(.15,.19,.15),NOYER,BOIS,coupe=.022)
        m.taille_douce((0,.48,0),(2.18,.61,.72),BLEU,BOIS,coupe=.046)
        for u in (-.70,0,.70):
            m.taille_douce((u,.49,.375),(.61,.47,.058),MIEL,BOIS,coupe=.024)
            m.boule((u,.49,.415),(.036,.039,.025),NOYER,BOIS,20,10)
        m.taille_douce((0,.83,0),(2.24,.14,.79),NOYER,BOIS,coupe=.038)
        # Shared journal with pages on a sloped stand supported by carved frame.
        m.face([(-.95,.901,-.23),(-.95,.901,.20),(-.29,.901,.20),(-.29,.901,-.23)],MIEL,BOIS)
        for u in (-.85,-.37):
            m.poutre((u,.91,-.16),(u,1.057,-.22),.056,NOYER,BOIS)
        for i in range(2):
            u0=-.63+(i-.5)*.29
            p=[(u0-.14,1.027,-.17),(u0+.14,1.027,-.17),(u0+.14,.919,.18),(u0-.14,.919,.18)]
            m.face(p,LIN,ÉTOFFE)
            for k in range(4):
                t=-.119+k*.065
                yy=1.027-(t+.17)*.108/.35+.005
                m.poutre((u0-.105,yy,t),(u0+.081,yy,t),.004,NOYER,BOIS)
        # Bell under an open wooden frame; movement not implemented.
        m.taille_douce((.48,.926,0),(.71,.048,.53),MIEL,BOIS,coupe=.04)
        for u in (.21,.75):m.taille_douce((u,1.086,0),(.082,.325,.093),NOYER,BOIS,coupe=.018)
        m.taille_douce((.48,1.272,0),(.67,.092,.10),NOYER,BOIS,coupe=.019)
        recipient(m,.48,.961,0,[(0,.155),(.024,.158),(.052,.109),(.15,.085),(.205,.035),(.224,.028),(.2245,.014),(.181,.032),(.104,.074),(.02,.139)],"b58c43",LAITON,40)
        m.poutre((.48,1.185,0),(.48,1.226,0),.017,NOYER,BOIS)
        m.poutre((.48,1.112,0),(.48,.965,0),.009,FERNOIR,FER)
        m.boule((.48,.958,0),(.018,.026,.018),FERNOIR,FER,18,8)

def coffre_long(d,x,z,y,a):
    m=d.lot("CasierReserveTours","Mobilier")
    with place(d,m,x,z,y,2.08,.67,1.75,a):
        for u in (-.94,.94):m.taille_douce((u,.86,0),(.13,1.72,.64),NOYER,BOIS,coupe=.033)
        m.taille_douce((0,.13,0),(2.05,.26,.65),BLEU,BOIS,coupe=.03)
        for y0 in (.73,1.40,1.69):m.taille_douce((0,y0,0),(2.08,.13,.67),MIEL,BOIS,coupe=.03)
        for j in range(3):
            u=(j-1)*.65
            m.taille_douce((u,.48,0),(.58,.42,.49),("a7a180","8a8064","a2936c")[j],BOIS,coupe=.033)
            m.taille_douce((u,.48,.259),(.08,.13,.035),NOYER,BOIS,coupe=.014)
            for k in range(3):
                yy=.81+k*.07
                m.taille_douce((u,yy,.01),(.55,.061,.46),("a6a887","c0b292","677763")[(j+k)%3],ÉTOFFE,coupe=.021)
                for q in range(3):m.courbe([(u-.25,.813+k*.07,-.16+q*.17),(u,.848+k*.07,-.16+q*.17),(u+.25,.818+k*.07,-.16+q*.17)],.005,LIN,ÉTOFFE,8)
        m.fut((-.64,1.468,0),(-.64,1.57,0),.15,.12,NOYER,BOIS,32)
        m.taille_douce((0,1.53,0),(.38,.116,.42),AZUR,BOIS,coupe=.034)
        m.boule((.65,1.52,0),(.077,.058,.086),"967f4e",BOIS,24,12)

def mur_decor(d,x,z,y,a,v):
    # Three hand-made plaques, distinct patterns not guild UI nor copied symbols.
    m=d.lot("OrnementsReleves","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.015),(1.13,.77,.061),NOYER,BOIS,coupe=.034)
        m.bloc((0,0,.024),(1.03,.67,.016),("9f9e84","a1aa94","b1a184")[v%3],BOIS)
        if v%3==0:
            for i in range(5):
                u=(i-2)*.173
                m.face([(u-.10,-.22,.037),(u, .12+.08*sin(i*1.1),.037),(u+.11,-.22,.037)],BLEU,BOIS)
        elif v%3==1:
            for i in range(4):
                u=(i-1.5)*.23
                m.courbe([(u,-.24,.037),(u+.04,.02,.037),(u-.02,.21,.037)],.009,NOYER,BOIS,8)
                for k in (-1,1):m.face([(u,-.01,.037),(u+k*.073,.07,.037),(u+k*.026,.13,.037)],AZUR,BOIS)
        else:
            for i in range(8):
                t=tau*i/8
                m.face([(.19*cos(t),.19*sin(t),.037),(.32*cos(t+.13),.32*sin(t+.13),.037),(.32*cos(t-.13),.32*sin(t-.13),.037)],NOYER,BOIS)
            m.courbe([(.20*cos(tau*k/48),.20*sin(tau*k/48),.036)for k in range(49)],.009,OCRE,BOIS,8)

def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisRelevesQuadrillage","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),("536e5d","8a7960")[v],ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.013,l-.06),LIN,ÉTOFFE)
        for t in (-l*.33,0,l*.33):
            for u in (-w*.25,w*.25):
                m.face([(u-.14,.039,t-.11),(u,.039,t+.12),(u+.14,.039,t-.11)],OCRE,ÉTOFFE)
                m.face([(u-.05,.04,t-.03),(u,.04,t+.06),(u+.05,.04,t-.03)],LIN,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Foyer des relèves, E00189",ANCHOR,NORMAL,ambiance="logis",recul=2.18)
    d.plan.update(court=NOM,superpose=True,largeur_entree=.92,largeur_sortie=.90,portee=3.0,accueil=2.15,orientation_accueil=1.18,
      axe=[[0,0],[0,-2.15],[0,-4.75]],eclairage={"fond":"d6d8cb","ambiant":"d0d5c7","energie":.37,"brume":"cbd1c7","densite":.0022,"lueur":.35})
    architecture(d)
    panneau_releves(d,-6.16,-4.70,0,-pi/2);rack_outils(d,-6.18,-2.04,0,-pi/2)
    banc_prepa(d,-4.82,-5.80,0,-pi/2);coffre_long(d,-6.16,-7.18,0,-pi/2)
    table_repas(d,3.98,-4.10,0,0);assise(d,3.98,-2.87,0,pi,0);assise(d,3.20,-5.31,0,0,1);assise(d,4.78,-5.31,0,0,1)
    rangement_guilde(d,5.95,-1.62,0,pi/2);coffre_personnel(d,6.08,-7.06,0,pi/2,2)
    for i in (-1,1):
        mur_decor(d,i*4.29,-.32,2.16,pi,int(i>0))
        mur_decor(d,i*W/4,-D+.38,2.12,0,i+1)
    mur_decor(d,6.77,-4.70,2.30,pi/2,2);mur_decor(d,-6.78,-10.51,2.5,-pi/2,1)
    tapis(d,0,-2.63,0,2.21,3.18,0);tapis(d,3.92,-4.08,0,3.18,2.67,1)
    lit_releve(d,-4.75,-1.81,H,pi,0);coffre_personnel(d,-6.10,-3.18,H,-pi/2,0)
    lit_releve(d,-4.75,-5.91,H,-pi/2,1);coffre_personnel(d,-6.08,-7.45,H,-pi/2,1)
    lit_releve(d,4.76,-1.85,H,pi,2);coffre_personnel(d,6.10,-3.20,H,pi/2,2)
    coffre_long(d,6.15,-7.01,H,pi/2);assise(d,4.42,-5.25,H,pi/2,1)
    mur_decor(d,-6.78,-4.70,H+2.10,-pi/2,2);mur_decor(d,6.78,-4.72,H+2.10,pi/2,0)
    mur_decor(d,-4.29,-.33,H+2.1,pi,1);mur_decor(d,4.29,-.33,H+2.1,pi,2)
    mur_decor(d,-W/4,-D+.39,H+1.91,0,2);mur_decor(d,W/4,-D+.39,H+1.91,0,0)
    tapis(d,-2.5,-4.23,H,1.54,2.2,0);tapis(d,2.48,-4.24,H,1.62,2.43,1)
    for x,z,p,t,r,e in [(0,-2.35,H,"e8e4d1",4.55,1.24),(-4.75,-3.6,H,"f4dabb",4.5,1.46),(-4.8,-6.3,H,"e5d7af",4.3,1.33),(3.8,-4.10,H,"f1dbb1",4.6,1.43),(4.1,-1.45,H,"dce8d5",4.0,1.18),(5,-7.10,H,"d3e2d5",3.9,1.13),(-4.6,-1.9,H+H2,"f0deb4",4.0,1.34),(-4.6,-5.9,H+H2,"e4d9b8",4.1,1.24),(4.6,-1.8,H+H2,"dfebd7",4.2,1.26),(4.4,-5.8,H+H2,"e2e8cc",4.2,1.14),(0,-5.4,H+H2,"e1dcca",4.2,1.12)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Arrivée",0,-2.15,0),("Tours",-5.25,-4.20,0),("Sac",-4.82,-2.04,0),("Préparation",-3.49,-5.80,0),("Réserve",-4.65,-7.44,0),("Repas",2.0,-4.10,0),("Journal",4.50,-1.62,0),("Départ",4.85,-7.06,0),("Pied de volée",-5.44,ZA,0),("Palier",5.44,ZA,H),("Galerie",3.50,-7.02,H),("Couchette Ouest",-3.0,-1.81,H),("Couchette basse",-3.0,-5.91,H),("Couchette Est",2.98,-1.85,H),("Casier",4.84,-7.01,H)]
    for n,x,z,y in stations:d.repere(n,x,z,y)
    vues=[("entree",(0,1.67,-2.15),(-5.95,1.49,-4.55),74),("tours",(-5.25,1.67,-4.20),(-6.07,1.78,-4.70),74),("sac",(-4.82,1.67,-2.04),(-6.07,1.20,-2.04),72),("preparation",(-3.49,1.67,-5.80),(-4.82,.93,-5.80),74),("reserve",(-4.65,1.67,-7.44),(-6.16,.94,-7.18),73),("repas",(2.0,1.67,-4.10),(3.98,.96,-4.10),74),("journal",(4.50,1.67,-1.62),(5.95,1.02,-1.62),73),("depart",(4.85,1.67,-7.06),(6.08,.81,-7.06),73),("montee",(-5.44,1.67,ZA),(0,2.09,ZA),72),("galerie",(3.50,H+1.67,-7.02),(0,H+1.05,-4.0),73),("ouest",(-3.0,H+1.67,-1.81),(-4.75,H+.84,-1.81),73),("bas",(-3.0,H+1.67,-5.91),(-4.75,H+.84,-5.91),73),("est",(2.98,H+1.67,-1.85),(4.76,H+.84,-1.85),73),("casier",(4.84,H+1.67,-7.01),(6.15,H+1.02,-7.01),73),("sortie",(0,1.67,-5.68),(0,1.25,-.1),73),
        ("detail-tours",(-4.65,1.67,-3.84),(-6.04,2.13,-3.84),48),("detail-paquets",(-4.82,1.67,-2.04),(-6.04,1.16,-2.04),44),("detail-lanterne",(-4.82,1.67,-2.76),(-6.04,.45,-2.80),48),("detail-boussole",(-3.49,1.67,-5.80),(-4.77,.94,-5.80),45),("detail-journal",(4.50,1.67,-1.62),(5.84,1.07,-1.62),46),("detail-repas",(2.0,1.67,-4.10),(3.68,.94,-4.10),46),("detail-casier",(4.84,H+1.67,-7.01),(6.08,H+1.00,-7.01),46),("detail-lit-ouest",(-3.0,H+1.67,-1.81),(-4.75,H+.84,-1.81),46),("detail-lit-bas",(-3.0,H+1.67,-5.91),(-4.75,H+.84,-5.91),46),("detail-lit-est",(2.98,H+1.67,-1.85),(4.76,H+.84,-1.85),46),("detail-malle",(-4.88,H+1.67,-3.65),(-6.08,H+.81,-3.18),46)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    d.plan["parcours"]=[[0,-2.15],[-4.82,-2.04],[-4.82,-3.21],[-5.25,-4.20],[-4.0,-4.20],[-3.49,-5.80],[-3.49,-7.18],[-4.65,-7.44],[-3.49,-7.18],[0,-7.18],[2.0,-4.10],[2.0,-1.62],[4.50,-1.62],[2,-1.62],[2,-6.50],[4.85,-7.06],[2,-7.06],[0,-7.65],[-5.44,-7.65],[-5.44,ZA],[A,ZA,0],[B,ZA,H],[5.44,ZA,H],[5.44,-8.01,H],[3.50,-7.02,H],[4.84,-7.01,H],[3.50,-7.02,H],[2.98,-1.85,H],[2.98,-5.05,H],[-3.0,-5.05,H],[-3.0,-1.81,H],[-3.0,-5.91,H],[-3.0,-7.02,H],[3.50,-7.02,H],[5.44,-8.01,H],[5.44,ZA,H],[B,ZA,H],[A,ZA,0],[-5.44,ZA],[-5.44,-7.65],[0,-7.65],[0,-2.15]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00189");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie);q=sortie/"jeu/monde/interieurs_001_additions";q.mkdir(parents=True,exist_ok=True)
    (q/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()

