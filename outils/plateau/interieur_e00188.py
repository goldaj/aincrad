"""E00188 Maison du premier soir — foyer en installation, non canonique."""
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
KEY="e00188";ID=100188;SCENE="E00188";NOM="Maison du premier soir"
W,D=17.074488822,11.378758609;H,H2=4.350718212,3.533751277
ANCHOR=(2523.578687439,1291.340040588);NORMAL=(-.560928006,.827864585)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
A,B,ZA,E=-4.90,4.90,-9.12,.91
IV="e2cfbb";MIEL="c6a37a";NOYER="6f544b";AZUR="a58a76";BLEU="986352";CUIVRE="ba8b58";OCRE="be974c";LIN="ded1b1";FERNOIR="515052";PIERRES=("b6aba0","bea99b","a99b97","c4b8aa","b1a29a")
PLANCHES=("bda681","beaa8c","c9ac85","b49373","cbaf8c");DALLES=("b49d91","b39e90","c4b0a7","b19b99","c7b3a5")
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
    typ="clos" if (i+8*4+cote*5+n*3)%11==3 else "journu"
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
            if c==0 and n==0:baies.append(huis(0,2.319011102,3.115609647,ferme=True,modele="PremierSoir",couleur=BLEU))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IV,bois=NOYER if n else BLEU,lambris=.86 if n else .91,ep=.19)
    sol(d,X0,-.8,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.61,.39))
    sol(d,-.8,X1,Z1,Z0,teintes=PLANCHES)
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):
        sol(d,x0,x1,z0,z1,y=H,teintes=PLANCHES)
    m=d.lot("GardePremierSoir","Charpente")
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.69,H,n=23,ouvert=False,retour=None,couleur=NOYER)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.73,aisseliers=False)
    mur(d,0,-2.16,4.0,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=BLEU,lambris=.82,baies=[huis(.13,1.54,2.22,modele="QuartiersPremierSoir")])
    m=d.lot("FrisePremierSoir","Ornement")
    for i in range(5):
        x=A+.88+i*1.72;yy=.29+.21*i
        with m.repere(x,yy,ZA+.947):
            m.taille_douce((0,0,0),(.77,.39,.042),NOYER,BOIS,coupe=.022)
            m.bloc((0,0,.026),(.69,.31,.016),AZUR,BOIS)
            for k in (-1,1):
                m.face([(k*.18-.05,-.10,.039),(k*.18,.083,.039),(k*.18+.05,-.10,.039)],LIN,BOIS)

def panier(m,x,y,z,w,l,h,tone):
    # Woven oval basin, continuous reed base and interlaced curved bands.
    n=48;M=12;rows=[]
    for j in range(M+1):
        q=j/M;scale=.72+.27*q**.49
        rows.append([(x+w*.5*scale*cos(tau*k/n),y+h*q,z+l*.5*scale*sin(tau*k/n))for k in range(n)])
    m.face(rows[0],melange(tone,.76),ÉTOFFE)
    for j in range(M):
        for k in range(n):
            kk=(k+1)%n;m.face([rows[j][k],rows[j+1][k],rows[j+1][kk],rows[j][kk]],melange(tone,.79+.13*((j+k)%2)+.04*sin(k*.38)),ÉTOFFE)
    for j in range(1,M+1):
        ring=[(a,b+(.002 if k%2 else -.002),c)for k,(a,b,c) in enumerate(rows[j])]
        m.courbe(ring,.006,melange(tone,.86+.13*(j%2)),ÉTOFFE,8)
    for k in range(0,n,3):
        m.courbe([rows[j][k]for j in range(M+1)],.007,melange(tone,.89),ÉTOFFE,8)
    m.courbe(rows[-1],.018,tone,ÉTOFFE,12)
    for sgn in (-1,1):
        m.courbe([(x+sgn*w*.44,y+h-.04,z-.12*l),(x+sgn*w*.51,y+h+.08,z-.06*l),(x+sgn*w*.51,y+h+.08,z+.06*l),(x+sgn*w*.44,y+h-.04,z+.12*l)],.015,tone,ÉTOFFE,10)

def rolled(m,x,y,z,l,r,tone,phase=0):
    # Actual spiral open cloth plus edge and straps; z-axis, not repeated coplanar disks.
    n=130;rows=[]
    for k in range(n+1):
        t=k/n;a=4.5*tau*t+phase;rad=.014+(r-.014)*t
        rows.append([(x+rad*cos(a),y+rad*sin(a),z-l*.5+j*l/8)for j in range(9)])
    for k in range(n):
        for j in range(8):
            q=[rows[k][j],rows[k+1][j],rows[k+1][j+1],rows[k][j+1]]
            m.face(q,melange(tone,.82+.16*k/n+.028*sin(k*.4)),ÉTOFFE,uv=[(k/n,j*l/8),( (k+1)/n,j*l/8),((k+1)/n,(j+1)*l/8),(k/n,(j+1)*l/8)])
    for j in (0,8):m.courbe([row[j]for row in rows],.005,LIN,ÉTOFFE,8)
    for pz in (z-l*.31,z+l*.32):
        m.courbe([(x+(r+.008)*cos(tau*k/48),y+(r+.008)*sin(tau*k/48),pz)for k in range(49)],.009,NOYER,ÉTOFFE,10)

def crate(m,x,z,w,l,h,tone,v):
    # Actual open timber chest, separated plank walls, bevels and hardware.
    with m.repere(x,0,z):
        for u in (-w*.40,w*.40):m.taille_douce((u,.04,0),(.12,.08,l-.06),NOYER,BOIS,coupe=.02)
        m.taille_douce((0,.13,0),(w,.12,l),tone,BOIS,coupe=.023)
        ny=max(2,round((h-.19)/.19));pitch=(h-.19)/ny
        for i in range(ny):
            yy=.19+(i+.5)*pitch
            for t in (-l*.5+.047,l*.5-.047):
                m.taille_douce((0,yy,t),(w-.04,pitch-.008,.095),melange(tone,.88+.06*sin(i*.7+v)),BOIS,coupe=.012)
            for u in (-w*.5+.047,w*.5-.047):
                m.taille_douce((u,yy,0),(.095,pitch-.008,l-.21),melange(tone,.85+.08*cos(i*.8-v)),BOIS,coupe=.012)
        for u in (-w*.48,w*.48):
            for t in (-l*.38,l*.38):
                m.taille_douce((u,h*.54,t),(.075,h*.82,.11),NOYER,BOIS,coupe=.017)
                for yy in (.25,h-.08):m.boule((u+( .042 if u>0 else -.042),yy,t),(.012,.017,.017),FERNOIR,FER,16,8)
        for t in (-l*.5+.04,l*.5-.04):m.taille_douce((0,h+.016,t),(w,.064,.083),NOYER,BOIS,coupe=.022)
        for u in (-w*.5+.04,w*.5-.04):m.taille_douce((u,h+.014,0),(.083,.064,l-.18),NOYER,BOIS,coupe=.020)
        for sg in (-1,1):
            yy=h*.65;z1=sg*(l*.5+.038)
            for u in (-w*.20,w*.20):m.boule((u,yy,z1),(.025,.025,.02),FERNOIR,FER,16,8)
            m.courbe([(-w*.20,yy,z1),(-w*.18,yy-.063,z1+sg*.043),(0,yy-.09,z1+sg*.06),(w*.18,yy-.063,z1+sg*.043),(w*.20,yy,z1)],.018,"a68e67",ÉTOFFE,12)
        # Identification tag, raised over timber, no words/real brand.
        m.taille_douce((w*.20,h*.39,l*.50+.012),(.22,.15,.025),LIN,ÉTOFFE,coupe=.019)
        for i in range(3):m.poutre((w*.20-.063,h*.39+.04-i*.037,l*.50+.029),(w*.20+.052,h*.39+.04-i*.037,l*.50+.029),.004,NOYER,BOIS)

def caisses_ouvertes(d,x,z,y,a):
    m=d.lot("CaissesOuvertesDemenagement","Mobilier")
    with place(d,m,x,z,y,3.04,1.71,1.43,a):
        crate(m,-.73,.11,1.37,1.11,.79,"b99872",0)
        crate(m,.80,-.08,1.17,.91,.63,"a58d72",1)
        # One chest still carries bowls and rag padding; the other is open with rolled linens.
        for i,(u,t) in enumerate(((-1.10,.15),(-.83,.29),(-.48,.24),(-.33,-.03))):
            recipient(m,u,.20,t,[(0,.060),(.055,.105),(.22,.122),(.24,.115),(.22,.099),(.058,.045),(.032,.013)],("bdb59a","a78a6d","927f70")[i%3],ÉMAIL,36)
        # Much of the packed laundry is hidden, retain a low stack and one visibly curled roll.
        for i in range(4):
            m.taille_douce((.60+.004*sin(i*1.6),.28+.075*i,.04+.006*cos(i*1.2)),(.46-.006*i,.081,.65-.008*i),("c0b49c","a08470","cabf99")[i%3],ÉTOFFE,coupe=.034)
            m.courbe([(.37,.289+.075*i,.34),(.60,.305+.075*i,.36),(.82,.29+.075*i,.34)],.005,LIN,ÉTOFFE,8)
        m.taille_douce((1.05,.321,.04),(.35,.241,.61),LIN,ÉTOFFE,coupe=.055)
        rolled(m,1.05,.575,.04,.61,.138,"a58a70")
        recipient(m,-.69,.202,-.24,[(0,.066),(.035,.128),(.19,.178),(.41,.165),(.59,.112),(.612,.142),(.622,.139),(.612,.119),(.53,.095),(.21,.158),(.07,.058)],"a2896a",ÉMAIL,42)
        # Removed lid leans against side; bases stay within the conservative footprint.
        with m.repere(.50,.37,-.58):
            m.face([(-.64,-.33,0),(.64,-.33,0),(.64,.42,-.22),(-.64,.42,-.22)],MIEL,BOIS)
            for i in range(6):
                u=(i-2.5)*.208
                q=[(u-.10,-.33,.012),(u+.10,-.33,.012),(u+.10,.42,-.208),(u-.10,.42,-.208)]
                m.face(q,melange(MIEL,.93+.05*cos(i)),BOIS)
            for yy,t in ((-.23,-.025),(.30,-.178)):
                m.poutre((-.61,yy,t),(.61,yy,t),.053,NOYER,BOIS)
        # Packing list lies on edge, information represented as abstract lines.
        m.taille_douce((-1.12,.829,.53),(.34,.026,.22),LIN,ÉTOFFE,coupe=.007)
        for i in range(4):m.poutre((-1.25,.846,.45+.042*i),(-1.0,.846,.45+.042*i),.004,NOYER,BOIS)

def atelier_montage(d,x,z,y,a):
    m=d.lot("EtagereEnMontageEtPlanches","Mobilier")
    with place(d,m,x,z,y,2.90,.92,2.40,a):
        # Half assembled shelf frame with shelf holes visible, empty lower section.
        for u in (-1.20,-.08):
            m.taille_douce((u,1.03,-.05),(.14,2.06,.54),MIEL,BOIS,coupe=.024)
            for yy in (.32,.65,.98,1.31,1.64):m.boule((u,yy,.237),(.020,.020,.008),NOYER,BOIS,16,8)
        for yy in (.18,1.35,1.95):
            m.taille_douce((-.64,yy,-.05),(1.12,.11,.51),NOYER,BOIS,coupe=.025)
        # Loose upright board leaning on a rack, real board volume and visible end grain.
        for j in range(3):
            u=.34+j*.31;tilt=.08+j*.025
            p=[(u-.125,.03,.20),(u+.125,.03,.20),(u+.125,1.97,-.07-tilt),(u-.125,1.97,-.07-tilt)]
            for sg in (-1,1):
                q=[(x,y,z+sg*.026)for x,y,z in p];m.face(q if sg>0 else q[::-1],melange(MIEL,.86+.05*j),BOIS)
            for i in range(4):
                k=(i+1)%4;aa,bb=p[i],p[k];m.face([(aa[0],aa[1],aa[2]-.026),(bb[0],bb[1],bb[2]-.026),(bb[0],bb[1],bb[2]+.026),(aa[0],aa[1],aa[2]+.026)],NOYER,BOIS)
            for t in (.23,.49,.79):
                cy=.03+1.94*t;cz=.20+(-.27-tilt)*t+.029
                m.poutre((u-.09,cy,cz),(u+.09,cy+.006,cz),.003,melange(MIEL,.66),BOIS)
        # Real half-built shelf supports and tool basket.
        panier(m,-.64,.245,-.10,.75,.41,.30,"a88c61")
        for i in range(5):
            u=-.90+.13*i
            m.fut((u,.325,-.20),(u,.40,.08),.018,.017,"8a6c4a",BOIS,20)
            m.fut((u,.40,.08),(u,.68,.10),.011,.010,FERNOIR,FER,16)
        m.taille_douce((.82,.12,.08),(1.11,.18,.57),NOYER,BOIS,coupe=.04)

def coffre_ferme(d,x,z,y,a,v):
    m=d.lot("CoffresTransportFermes","Mobilier");w,l,h=((1.40,.77,.71),(1.04,.68,.90),(1.54,.87,.61))[v]
    with place(d,m,x,z,y,w,l,h+.19,a):
        for u in (-w*.4,w*.4):
            for t in (-l*.35,l*.35):m.taille_douce((u,.073,t),(.12,.146,.13),NOYER,BOIS,coupe=.022)
        m.taille_douce((0,h*.53,0),(w-.035,h*.75,l-.031),("a88b67","a28f7e","ba9b7c")[v],BOIS,coupe=.038)
        m.taille_douce((0,h-.065,0),(w,.13,l),NOYER,BOIS,coupe=.033)
        for u in (-w*.36,w*.36):
            m.taille_douce((u,h*.53,l*.5),(.068,h*.64,.034),CUIVRE,LAITON,coupe=.014)
            for yy in (h*.38,h*.61):m.boule((u,yy,l*.5+.023),(.012,.012,.010),FERNOIR,FER,16,8)
        m.taille_douce((0,h*.69,l*.5),(.16,.11,.04),FERNOIR,FER,coupe=.015)
        m.boule((0,h*.69,l*.5+.027),(.024,.024,.016),CUIVRE,FER,16,8)
        for u in (-w*.33,w*.33):
            # Tied outer strap in one continuous hoop; lock is separate.
            m.courbe([(u,.12,0),(u,.12,-l*.5-.012),(u,h-.10,-l*.5-.012),(u,h+.012,-l*.5+.03),(u,h+.012,l*.5-.03),(u,h-.10,l*.5+.012),(u,.12,l*.5+.012)],.014,"9b825a",ÉTOFFE,10)
        m.taille_douce((w*.20,h+.029,0),(.24,.04,.18),LIN,ÉTOFFE,coupe=.012)
        for k in range(3):m.poutre((w*.20-.075,h+.053,-.05+k*.04),(w*.20+.06,h+.053,-.05+k*.04),.004,NOYER,BOIS)


def repas(d,x,z,y,a):
    m=d.lot("TablePremiereSoiree","Mobilier")
    with place(d,m,x,z,y,2.13,1.32,1.36,a):
        # Trestle bench table from recent unpacking, believable keyed braces.
        for u in (-.87,.87):
            for zz in (-.38,.38):
                m.poutre((u,.07,zz),(u,.64,zz*.68),.115,NOYER,BOIS)
            m.taille_douce((u,.09,0),(.18,.15,1.11),NOYER,BOIS,coupe=.042)
            m.taille_douce((u,.65,0),(.17,.13,1.04),MIEL,BOIS,coupe=.028)
            m.taille_douce((u,.40,0),(.14,.11,.80),NOYER,BOIS,coupe=.028)
        m.taille_douce((0,.36,0),(1.72,.10,.14),BLEU,BOIS,coupe=.028)
        m.taille_douce((0,.774,0),(2.13,.185,1.32),MIEL,BOIS,coupe=.052)
        # 2 distinct place settings, still unpacked ceramics; half-open wrapped plate pile.
        for cx,t,v in ((-.52,.34,0),(.52,-.32,1)):
            recipient(m,cx,.869,t,[(0,.11),(.025,.16),(.055,.185),(.068,.180),(.055,.154),(.033,.105),(.028,.016)],("a58b70","9b9686")[v],ÉMAIL,42)
            for i in range(3):m.boule((cx+.07*cos(i*tau/3),.93,t+.07*sin(i*tau/3)),(.052,.031,.044),("8e5e41","b59051","9a7951")[i],FRUIT,24,10)
            recipient(m,cx+.24,.869,t-.16,[(0,.047),(.02,.061),(.135,.076),(.154,.071),(.144,.057),(.032,.039),(.022,.007)],IV,ÉMAIL,34)
            m.courbe([(cx+.31,.91,t-.16),(cx+.37,.92,t-.16),(cx+.38,.98,t-.16),(cx+.31,1.00,t-.16)],.014,IV,ÉMAIL,12)
        # Cloth parcel with actual folds and rim of stacked dishes visible.
        for i in range(4):recipient(m,-.30,.869+i*.042,-.13,[(0,.11),(.019,.15),(.028,.17),(.038,.169),(.030,.145),(.017,.095),(.015,.018)],"c1b19b",ÉMAIL,38)
        N=26
        for j in range(N):
            t0=-.39+j*.52/N;t1=-.39+(j+1)*.52/N
            for i in range(N):
                u0=-.57+i*.54/N;u1=-.57+(i+1)*.54/N
                def lift(u,t):
                    r=sqrt((u+.30)**2+(t+.13)**2)
                    q=max(0.,min(1.,(r-.19)/.045))
                    return .865+q*q*(3-2*q)*(.036+.083*exp(-((r-.24)/.04)**2)*(.62+.38*sin(u*17+t*11)**2))
                q=[(u0,lift(u0,t0),t0),(u0,lift(u0,t1),t1),(u1,lift(u1,t1),t1),(u1,lift(u1,t0),t0)]
                m.face(q,melange(LIN,.91+.08*sin(i*.36+j*.42)),ÉTOFFE,uv=[(a[0]/.6,a[2]/.6)for a in q])
        recipient(m,.46,.869,.11,[(0,.088),(.028,.145),(.13,.18),(.22,.13),(.26,.108),(.263,.088),(.22,.084),(.12,.147),(.037,.022)],"98745e",ÉMAIL,42)
        m.courbe([(.62,.95,.11),(.71,1.00,.11),(.70,1.075,.11),(.568,1.11,.11)],.018,"98745e",ÉMAIL,12)

def banc(d,x,z,y,a,v):
    m=d.lot("AssisesPremierSoir","Mobilier");w,l=(1.68,.56) if v==0 else (.66,.67)
    with place(d,m,x,z,y,w,l,.91 if v else .63,a):
        for u in (-w*.38,w*.38):
            for t in (-l*.34,l*.34):
                m.taille_douce((u,.25,t),(.13,.50,.13),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.56,0),(w,.14,l),MIEL,BOIS,coupe=.04)
        if v:
            for u in (-w*.36,w*.36):m.taille_douce((u,.72,-l*.38),(.10,.39,.11),NOYER,BOIS,coupe=.025)
            m.taille_douce((0,.89,-l*.38),(w-.06,.07,.10),BLEU,BOIS,coupe=.025)
        else:
            for t in (-l*.25,l*.25):m.taille_douce((0,.26,t),(w-.17,.078,.084),BLEU,BOIS,coupe=.020)

def carpet_and_luggage(d,x,z,y,a):
    m=d.lot("RouleauTapisEtBagages","Mobilier")
    with place(d,m,x,z,y,2.34,1.30,1.02,a):
        # Carpet with a clear rolled cylinder at one edge, unrolled dusty section.
        rolled(m,-.55,.238,0,1.24,.222,"9b6957",phase=-pi/2-4.5*tau)
        N=26;M=24
        for i in range(N):
            x0=-.55+i*.84/N;x1=x0+.84/N
            for j in range(M):
                z0=-.61+j*1.22/M;z1=z0+1.22/M
                def yy(u,t):return .018+.031*exp(-((u+.17)/.19)**2)+.004*sin(u*13+t*6)
                q=[(x0,yy(x0,z0),z0),(x0,yy(x0,z1),z1),(x1,yy(x1,z1),z1),(x1,yy(x1,z0),z0)]
                col=LIN if j in (2,3,M-4,M-3) else mix(BLEU,OCRE,.15+.17*sin(i*.48+j*.40)**2)
                m.face(q,col,ÉTOFFE,uv=[(a[0]/.6,a[2]/.6)for a in q])
        # Tied travel bundle, distinct from guild bags: folded soft wrap around packed bedding, knotted strap.
        m.boule((.76,.36,-.16),(.39,.34,.45),"b7a688",ÉTOFFE,44,22)
        for u in (.58,.94):
            m.courbe([(u,.36+.348*cos(k*tau/48),-.16+.457*sin(k*tau/48))for k in range(49)],.016,NOYER,ÉTOFFE,10)
        m.courbe([(.58,.69,-.16),(.67,.77,-.085),(.86,.765,-.085),(.94,.69,-.16)],.018,NOYER,ÉTOFFE,10)
        m.taille_douce((.77,.714,-.16),(.13,.048,.077),LIN,ÉTOFFE,coupe=.014)

def lits(d,x,z,y,a,v):
    m=d.lot("CouchagesInstallation","Mobilier")
    w,l=(1.84,2.18) if v==0 else (1.32,2.21)
    with place(d,m,x,z,y,w,l,1.18 if not v else .57,a):
        if not v:
            for u in (-w*.42,w*.42):
                for t in (-l*.42,l*.42):
                    m.taille_douce((u,.34,t),(.15,.68,.15),NOYER,BOIS,coupe=.031)
                    m.boule((u,.67,t),(.074,.05,.074),MIEL,BOIS,24,12)
            for u in (-w*.42,w*.42):m.taille_douce((u,.52,0),(.13,.21,l-.127),NOYER,BOIS,coupe=.031)
            m.taille_douce((0,.82,-l*.45),(w-.12,.36,.13),BLEU,BOIS,coupe=.044)
            for u in (-w*.28,0,w*.28):
                m.taille_douce((u,.82,-l*.45+.078),(w*.24,.19,.021),MIEL,BOIS,coupe=.019)
            ymat=.6675;top=.7575
            m.taille_douce((0,ymat,0),(w-.10,.18,l-.10),LIN,ÉTOFFE,coupe=.05)
            coussin(m,-.42,.827,-l*.26,.70,.46,.14,LIN);coussin(m,.42,.827,-l*.26,.70,.46,.14,"bda88d")
        else:
            # Newly unpacked mattress on woven rug, bed frame not assembled.
            m.taille_douce((0,.04,0),(w+.03,.08,l+.04),BLEU,ÉTOFFE,coupe=.044)
            m.taille_douce((0,.175,0),(w-.06,.19,l-.06),"baa98e",ÉTOFFE,coupe=.071)
            top=.27
            coussin(m,0,.343,-l*.26,.77,.44,.14,LIN)
            for t in (-l*.38,0,l*.38):
                for u in (-w*.43,w*.43):m.boule((u,.208,t),(.020,.022,.035),NOYER,ÉTOFFE,20,10)
        N,M=34,38;rx=(w-(.1 if not v else .06))*.5+.013;z0=-.24;z1=(l-.10)*.5+.013;rows=[]
        tb=BLEU if v==0 else AZUR;shade=LIN
        for j in range(M+1):
            t=j/M;row=[]
            for i in range(N+1):
                u=-1+2*i/N;z=z0+(z1-z0)*t+.038*cos(3*u+v)*(1-t)**3
                taper=max(0.,min(1.,(z-(.42*l-.27))/.18));xx=u*rx*(1-(.24 if not v else .06)*taper*taper*(3-2*taper))
                env=sin(pi*i/N)**.60
                yy=max(top+.008,top+.015+.06*exp(-((u-.25+v*.17)/.54)**2-((t-.53)/.29)**2)+.028*(.5+.5*sin(u*(7+v)+t*10.4))**2*env*sin(pi*t)**.5+.013*cos(u*(13+2*v)-t*12)*env)
                row.append((xx,yy,z))
            rows.append(row)
        for j in range(M):
            for i in range(N):
                q=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]]
                flag=(j in (2,3,M-5,M-4) and not v) or (i in (2,N-3) and v)
                m.face(q,mix(tb,shade,.46 if flag else .10*sin(i*.5+j*.7+v)**2),ÉTOFFE,uv=[(a[0]/.75,a[2]/.75)for a in q])
        m.courbe(rows[0],.011,shade,ÉTOFFE,10)
        for edge,sgn in ((rows[-1],-1),([r[-1]for r in rows],1),([r[0]for r in rows],-1)):
            for k in range(len(edge)-1):
                aa,bb=edge[k:k+2]
                def low(q,kk):return top-.074+.022*sin(kk*.37+v) if (abs(q[0])>(w-(.1 if not v else .06))*.5 or q[2]>(l-.10)*.5) and abs(q[2]-z0)>.08 else top+.002
                q=[aa,bb,(bb[0],low(bb,k+1),bb[2]),(aa[0],low(aa,k),aa[2])]
                m.face(q if sgn>0 else q[::-1],tb,ÉTOFFE)

def commode(d,x,z,y,a):
    m=d.lot("CommodeDejaEnPlace","Mobilier")
    with place(d,m,x,z,y,1.80,.72,1.32,a):
        for u in (-.76,.76):
            for t in (-.27,.27):m.taille_douce((u,.12,t),(.13,.24,.14),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.51,0),(1.74,.65,.66),BLEU,BOIS,coupe=.044)
        for i in range(3):
            yy=.32+i*.20
            m.taille_douce((0,yy,.35),(1.54,.18,.063),MIEL,BOIS,coupe=.020)
            for u in (-.48,.48):
                m.courbe([(u-.07,yy,.392),(u-.045,yy-.025,.421),(u+.045,yy-.025,.421),(u+.07,yy,.392)],.011,CUIVRE,LAITON,10)
        m.taille_douce((0,.89,0),(1.80,.14,.72),NOYER,BOIS,coupe=.034)
        # Keepsakes already placed: framed landscape and travel cup.
        with m.repere(-.36,.98,-.09):
            m.taille_douce((0,.17,-.035),(.48,.33,.06),NOYER,BOIS,coupe=.021)
            m.bloc((0,.17,.004),(.40,.25,.016),LIN,ÉTOFFE)
            for i in range(3):
                u=(i-1)*.137;m.face([(u-.064,.06,.015),(u,.22+.02*i,.015),(u+.065,.06,.015)],AZUR,ÉTOFFE)
            m.taille_douce((0,.03,0),(.53,.06,.27),MIEL,BOIS,coupe=.025)
        recipient(m,.52,.964,0,[(0,.065),(.015,.085),(.20,.099),(.21,.091),(.195,.072),(.043,.058),(.03,.009)],"93877b",ÉMAIL,34)

def lit_en_pieces(d,x,z,y,a):
    m=d.lot("MontantsLitNonMonte","Mobilier")
    with place(d,m,x,z,y,2.15,.74,1.84,a):
        # Furniture headboard still on side; its silhouette and dowel ends remain legible.
        for j in range(2):
            u=-.57+j*.95
            m.taille_douce((u,.73,-.08),(.13,1.46,.145),NOYER,BOIS,coupe=.035)
            m.boule((u,1.49,-.08),(.073,.073,.073),MIEL,BOIS,24,12)
        for yy in (.41,.95,1.28):m.taille_douce((-.095,yy,-.08),(1.05,.14,.13),MIEL,BOIS,coupe=.033)
        for u in (-.42,-.10,.22):m.taille_douce((u,.76,-.08),(.10,.50,.12),BLEU,BOIS,coupe=.024)
        for j in range(3):
            u=.54+j*.185;z0=.29+.012*j
            # The long rails angle against the inner side; explicit face box (slender board).
            q=[(u-.07,.07,z0),(u+.07,.07,z0),(u+.07,1.80,-.13),(u-.07,1.80,-.13)]
            for s in (-1,1):
                pts=[(x,y,z+s*.037)for x,y,z in q];m.face(pts if s>0 else pts[::-1],melange(MIEL,.83+.05*j),BOIS)
            for i in range(4):
                k=(i+1)%4;aa,bb=q[i],q[k];m.face([(aa[0],aa[1],aa[2]-.037),(bb[0],bb[1],bb[2]-.037),(bb[0],bb[1],bb[2]+.037),(aa[0],aa[1],aa[2]+.037)],NOYER,BOIS)
            m.boule((u,.24,z0-.04),(.017,.021,.014),FERNOIR,FER,16,8)
        m.taille_douce((.58,.08,-.08),(1.03,.16,.51),NOYER,BOIS,coupe=.032)

def etiquettes(d,x,z,y,a,v):
    # Wall notes, family ornaments hung sparingly among active unpacking.
    m=d.lot("CadresPremierSoir","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.015),(1.02,.68,.058),NOYER,BOIS,coupe=.032)
        m.bloc((0,0,.024),(.91,.58,.017),LIN,ÉTOFFE)
        for i in range(4):
            u=(i-1.5)*.177
            if v%2==0:
                m.face([(u-.082,-.19,.037),(u,.10+.06*sin(i),.037),(u+.09,-.19,.037)],AZUR,ÉTOFFE)
            else:
                m.courbe([(u,-.19,.037),(u+.045,.02,.037),(u-.018,.22,.037)],.009,NOYER,ÉTOFFE,8)
                m.face([(u,.02,.038),(u+.08,.11,.038),(u+.025,.14,.038)],BLEU,ÉTOFFE)

def linge(d,x,z,y,a):
    m=d.lot("BancLingeEtPaniers","Mobilier")
    with place(d,m,x,z,y,2.07,.77,1.17,a):
        for u in (-.88,.88):
            for t in (-.26,.26):m.taille_douce((u,.235,t),(.15,.47,.14),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.53,0),(2.07,.15,.77),MIEL,BOIS,coupe=.043)
        panier(m,-.50,.608,0,.76,.61,.41,"a78c64")
        for i in range(3):
            cx=.50+i*.10
            m.taille_douce((cx,.642+.072*i,-.05+i*.02),(.58,.072,.46),("c5b7a4","a68e76","b7a49b")[i],ÉTOFFE,coupe=.026)
            m.courbe([(cx-.27,.66+.072*i,.18+i*.02),(cx,.68+.072*i,.18+i*.02),(cx+.26,.66+.072*i,.18+i*.02)],.005,LIN,ÉTOFFE,8)


def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison du premier soir, E00188",ANCHOR,NORMAL,ambiance="logis",recul=2.18)
    d.plan.update(court=NOM,superpose=True,largeur_entree=1.09,largeur_sortie=1.05,portee=3.0,accueil=2.14,orientation_accueil=1.29,
      axe=[[0,0],[0,-2.14],[0,-4.75]],eclairage={"fond":"dfd2c3","ambiant":"e1d7ca","energie":.39,"brume":"d8cfc0","densite":.0022,"lueur":.36})
    architecture(d)
    caisses_ouvertes(d,-4.50,-3.38,0,-pi/2);carpet_and_luggage(d,-6.87,-1.98,0,0)
    atelier_montage(d,-7.55,-5.78,0,-pi/2);coffre_ferme(d,-7.32,-8.07,0,-pi/2,0)
    repas(d,4.2,-3.86,0,0);banc(d,4.2,-2.63,0,pi,0);banc(d,4.6,-5.03,0,0,1)
    commode(d,7.40,-1.64,0,pi/2);linge(d,7.37,-5.87,0,pi/2);coffre_ferme(d,6.82,-7.78,0,0,2)
    etiquettes(d,-5.12,-.32,2.1,pi,0);etiquettes(d,5.12,-.32,2.1,pi,1)
    etiquettes(d,-W/4,-D+.39,2.16,0,0);etiquettes(d,W/4,-D+.39,2.16,0,1)
    etiquettes(d,8.2,-4.7,2.12,pi/2,1);etiquettes(d,-8.2,-10.25,2.18,-pi/2,0)
    lits(d,-5.55,-2.05,H,pi,0);commode(d,-7.30,-3.78,H,-pi/2);linge(d,-7.30,-6.38,H,-pi/2)
    coffre_ferme(d,-4.48,-6.4,H,0,1)
    lits(d,5.52,-2.07,H,pi,1);lit_en_pieces(d,7.24,-4.72,H,pi/2)
    coffre_ferme(d,6.72,-6.90,H,0,0);carpet_and_luggage(d,3.83,-5.30,H,0)
    etiquettes(d,-8.2,-4.88,H+2.10,-pi/2,0);etiquettes(d,8.2,-4.7,H+2.10,pi/2,1)
    etiquettes(d,-5.12,-.32,H+2.04,pi,1);etiquettes(d,5.12,-.32,H+2.04,pi,0)
    etiquettes(d,-W/4,-D+.39,H+1.94,0,0);etiquettes(d,W/4,-D+.39,H+1.94,0,1)
    for x,z,p,t,r,e in [(0,-2.35,H,"f4e3bf",4.55,1.28),(-4.7,-3.3,H,"f5d69a",4.5,1.42),(-7.3,-5.8,H,"ead5b0",4.0,1.33),(3.8,-3.90,H,"fae3b4",4.5,1.40),(6.9,-1.63,H,"e8e4d3",4.3,1.17),(6.6,-6.10,H,"ecdcc3",4.2,1.16),(-5.3,-1.9,H+H2,"f4dcb3",4.2,1.24),(-6.3,-5.4,H+H2,"e6d9c2",4.1,1.17),(5.4,-1.8,H+H2,"f2d9bf",4.2,1.20),(6.2,-5.3,H+H2,"ece0c7",4.1,1.16),(0,-5.15,H+H2,"e8e0cb",4.2,1.20)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Arrivée",0,-2.14,0),("Déballage",-2.93,-3.38,0),("Tapis",-6.87,-3.12,0),("Montage",-6.24,-5.78,0),("Coffre",-6.08,-8.07,0),("Repas",2.65,-3.86,0),("Commode",5.92,-1.64,0),("Linge",6.06,-5.87,0),("Pied de volée",-5.46,ZA,0),("Palier",5.46,ZA,H),("Galerie",3.10,-7.42,H),("Chambre",-3.64,-2.05,H),("Souvenirs",-6.02,-3.78,H),("Paniers",-6.02,-6.38,H),("Matelas",3.93,-2.07,H),("Montants",5.88,-4.72,H),("Bagages",2.10,-5.30,H)]
    for n,x,z,y in stations:d.repere(n,x,z,y)
    vues=[("entree",(0,1.67,-2.14),(-4.50,.84,-3.38),73),("deballage",(-2.93,1.67,-3.38),(-4.50,.83,-3.38),73),("tapis",(-6.87,1.67,-3.12),(-6.87,.52,-1.98),73),("montage",(-6.24,1.67,-5.78),(-7.55,1.12,-5.78),73),("coffre",(-6.08,1.67,-8.07),(-7.32,.68,-8.07),73),("repas",(2.65,1.67,-3.86),(4.2,.92,-3.86),73),("commode",(5.92,1.67,-1.64),(7.40,1.05,-1.64),73),("linge",(6.06,1.67,-5.87),(7.37,.91,-5.87),73),("montee",(-5.46,1.67,ZA),(0,2.1,ZA),72),("galerie",(3.10,H+1.67,-7.42),(0,H+1.17,-4.1),73),("chambre",(-3.64,H+1.67,-2.05),(-5.55,H+.86,-2.05),73),("souvenirs",(-6.02,H+1.67,-3.78),(-7.30,H+1.11,-3.78),73),("paniers",(-6.02,H+1.67,-6.38),(-7.30,H+.80,-6.38),73),("matelas",(3.93,H+1.67,-2.07),(5.52,H+.38,-2.07),73),("montants",(5.88,H+1.67,-4.72),(7.24,H+.91,-4.72),73),("bagages",(2.10,H+1.67,-5.30),(3.83,H+.45,-5.30),73),("sortie",(0,1.67,-5.62),(0,1.25,-.1),73),
        ("detail-caisses",(-2.93,1.67,-3.38),(-4.30,.66,-3.38),46),("detail-tissu",(-6.87,1.67,-3.12),(-7.42,.25,-1.98),47),("detail-sac",(-6.87,1.67,-3.12),(-6.09,.52,-2.14),46),("detail-montage",(-6.24,1.67,-5.78),(-7.44,1.11,-5.78),46),("detail-repas",(2.65,1.67,-3.86),(4.0,.95,-3.86),46),("detail-souvenirs",(5.92,1.67,-1.64),(7.29,1.11,-1.64),46),("detail-linge",(6.06,1.67,-5.87),(7.28,.88,-5.87),46),("detail-lit",(-3.64,H+1.67,-2.05),(-5.55,H+.85,-2.05),46),("detail-matelas",(3.93,H+1.67,-2.07),(5.52,H+.35,-2.07),46),("detail-montants",(5.88,H+1.67,-4.72),(7.10,H+.94,-4.72),46),("detail-coffre",(-6.08,1.67,-8.07),(-7.22,.71,-8.07),46)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    d.plan["parcours"]=[[0,-2.14],[-2.93,-3.38],[-2.93,-5.5],[-5.78,-5.5],[-5.78,-3.12],[-6.87,-3.12],[-5.78,-3.12],[-5.78,-5.78],[-6.24,-5.78],[-6.08,-8.07],[-5.46,-8.07],[-5.46,-7.43],[0,-7.43],[2.65,-3.86],[2.65,-1.64],[5.92,-1.64],[2.65,-1.64],[2.65,-6.38],[6.06,-6.38],[6.06,-5.87],[6.06,-6.38],[2.65,-6.38],[0,-7.43],[-5.46,-7.43],[-5.46,ZA],[A,ZA,0],[B,ZA,H],[5.46,ZA,H],[5.46,-7.72,H],[3.10,-7.42,H],[2.10,-7.42,H],[2.10,-5.30,H],[2.10,-3.90,H],[3.93,-2.07,H],[3.93,-3.85,H],[5.70,-3.85,H],[5.88,-4.72,H],[5.88,-3.85,H],[2.10,-3.85,H],[2.10,-5.30,H],[2.10,-6.05,H],[-3.50,-6.05,H],[-3.64,-2.05,H],[-3.64,-3.78,H],[-6.02,-3.78,H],[-6.02,-6.38,H],[-6.02,-4.4,H],[-3.64,-4.4,H],[-3.50,-6.05,H],[2.10,-6.05,H],[3.10,-7.42,H],[5.46,-7.72,H],[5.46,ZA,H],[B,ZA,H],[A,ZA,0],[-5.46,ZA],[-5.46,-7.43],[0,-7.43],[0,-2.14]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00188");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie);q=sortie/"jeu/monde/interieurs_001_additions";q.mkdir(parents=True,exist_ok=True)
    (q/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()

