"""E00197 - Fournil des trois croûtes, invention non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,exp,atan2
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase,parchemin
from objets_logis import panier,linge
from maillage import PATE,FEU,FRUIT,GRAVURE,ROC,BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00197";ID=100197;SCENE="E00197";NOM="Fournil des trois croûtes"
W,D=21.530311292,9.851586320;H,H2=4.288072558,3.566703839
ANCHOR=(2875.309451447,1295.479079895);NORMAL=(-.373635444,.927575633)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
MAUVE="88644e"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")

def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/3.739
    u=-span*((i+.5)/nb-.5)
    w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426)
    typ="clos" if (i+4+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and (cote in (0,1,3) or n>0):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          MAUVE if n==0 else TERRE)
def tremie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton)
    sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("BalustresCroutes","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)





A=-5.0;B=5.1;ZA=-8.40;ZB=-5.45;E=.89;U=H+H2



NUIT="925a45";OCRE="cc9850";OLIVE="7b8865";LIN="eee0c2";NOYER="6b4432";PIN="b79a72";SABLE="e9d7bd";TERRE="ab6848";CUIVRE="b89256"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(3,2,3,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i in (1,2))]
            if cote==0 and n==0:baies.append(huis(0,2.404045576,3.060942941,ferme=True,modele="Croutes",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NOYER if n==0 else OLIVE,lambris=.96 if n==0 else .72,ep=.19)
    sol(d,X0,-2.1,Z1,Z0,teintes=("b1a397","b8aca0","b7a69a","b4a195","c5b3a5"),mat=GRÈS,module=(.49,.47))
    sol(d,-2.1,2.1,Z1,Z0,teintes=("c3a78a","c9ac8b","bfa17e"),mat=GRÈS,module=(.36,.34))
    sol(d,2.1,X1,Z1,Z0,teintes=("aa8866","b69a76","b99572","c0a07e"))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=23,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=20,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveCroutes{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseGerbesCroutes","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
# Art direction: a worn dark-framed bakehouse, ivory ash and honey crust, warm brick.
RUBIS="843f2b";CRAIE="f0e2c7";PIERRES=("9c7760","ae8770","b18c73","a67e64","bea287");FERNOIR="4e453f"

def couleur_mix(a,b,q):
    q=max(0.,min(1.,q))
    from maillage import rgb
    return tuple(c*(1-q)+d*q for c,d in zip(rgb(a),rgb(b)))

def teinte_croute(v,t,p,scar,noise):
    # Gradual caramel lip and exposed crumb, no hard colored contours.
    base=("b6753b","c28640","b98143")[v]
    k=.79+.20*(cos(t)+1)/2+.054*noise+.018*sin(3*p+v)*sin(t)
    crown=melange(base,k)
    def ease(x):
        x=max(0.,min(1.,x));return x*x*(3-2*x)
    lip=melange("88502c",.92+.04*noise)
    crumb=melange("e2be86",.91+.045*noise)
    return couleur_mix(couleur_mix(crown,lip,ease(scar/.43)),crumb,ease((scar-.24)/.76))

def pain(m,v):
    """Dense analytic crust relief, real depressed cuts, flattened base and continuous normals."""
    rx,ry,rz=((.215,.127,.225),(.113,.079,.335),(.105,.066,.12))[v]
    n,st=76,38
    def surf(t,p):
        f=sin(t)**1.4
        n0=sin(5*p+2*t+v)*sin(7*t+2*p);n1=(.011*n0+.007*sin(4*p-3*t))*f
        # Combined harmonics p17/t12 below Nyquist at 76 x 38. Fade at poles.
        n2=sin(11*p+7*t)*sin(5*t-6*p)*f
        x=rx*sin(t)*cos(p)*(1+n1+.004*n2);z=rz*sin(t)*sin(p)*(1+n1+.003*n2)
        top=max(0.,cos(t));val=0.
        offsets=((-0.085,.08),(-.21,-.07,.08,.21),(0.,))[v]
        for f in offsets:
            dx=z-(.62 if v==1 else -.30)*x-f-.016*sin(14*x+v)
            val=max(val,exp(-((dx/(.029 if v==1 else .033))**2))*min(1.,top*3.4))
        y=ry*(1+cos(t))*(1+n1)+.00085*n2*top-(.016 if v==1 else .021)*val
        # Loaf has a small resting plateau, in contact with tray rather than a sphere tangent.
        yy=max(.001,y-.012)
        return (x,yy,z),val,n0*.65+n2*.35
    def vertex(t,p):
        pt,val,noise=surf(t,p);eps=.0005
        pa=surf(t,p-eps)[0];pb=surf(t,p+eps)[0];ta=surf(max(0,t-eps),p)[0];tb=surf(min(pi,t+eps),p)[0]
        u=tuple(pb[i]-pa[i] for i in range(3));w=tuple(tb[i]-ta[i] for i in range(3))
        normal=(u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]);mag=sqrt(sum(q*q for q in normal))
        nn=tuple(q/mag for q in normal) if mag>1e-10 else (0,1 if t<pi/2 else -1,0)
        return pt,teinte_croute(v,t,p,val,noise),nn,(p/tau*2.1,t/pi*1.6)
    rings=[[vertex(pi*j/st,tau*i/n) for i in range(n)] for j in range(1,st)]
    top=vertex(0.,0.);bot=vertex(pi,0.)
    def face(ps):m.face([p[0] for p in ps],mat=PATE,tons=[p[1] for p in ps],normales=[p[2] for p in ps],uv=[p[3] for p in ps])
    for i in range(n):j=(i+1)%n;face([top,rings[0][j],rings[0][i]])
    for a,b in zip(rings,rings[1:]):
        for i in range(n):j=(i+1)%n;face([a[i],a[j],b[j],b[i]])
    for i in range(n):j=(i+1)%n;face([bot,rings[-1][i],rings[-1][j]])
    # Flour comes from native material's surface noise, not detached white geometry flecks.


def serie_pain(d,x,y,z,a,v):
    d.serie('PainCroute'+str(v),(x,y,z),a,pain,v)

def panier_tresse(m,rx=.34,rz=.29,h=.19,v=0):
    n=22
    m.taille_douce((0,.025,0),(rx*1.30,.05,rz*1.30),PIN,BOIS,coupe=.035)
    for i in range(n):
        a=i*tau/n;b=a+.035*sin(i*3)
        m.courbe([(rx*.70*cos(a),.038,rz*.70*sin(a)),(rx*.83*cos(b),h*.42,rz*.83*sin(b)),(rx*cos(a),h,rz*sin(a))],.012,melange("b38b51",.90+.04*(i%5)),BOIS,8)
    for k in range(8):
        yy=.035+k*(h-.035)/7;rr=.70+.30*k/7
        points=[]
        for i in range(n*2+1):
            a=i*tau/(n*2);wave=.006*sin(a*n/2+k*pi)
            points.append(((rx*rr+wave)*cos(a),yy+.003*sin(a*n/2+k*pi),(rz*rr+wave)*sin(a)))
        m.courbe(points,.012,melange("b99862",.88+.03*((k+v)%5)),BOIS,8)
    for k in range(3):m.courbe([(rx*cos(tau*i/44),h+k*.011+.004*sin(i*pi/2),(rz+.007)*sin(tau*i/44)) for i in range(45)],.013,melange("c1a477",.89+.05*k),BOIS,9)

def pain_pose(d,x,y,z,a,v):serie_pain(d,x,y,z,a,v)

def four(d,x,z,y,a):
    """True open arch, different stone courses and reveal; not a dark decal on a solid box."""
    m=d.lot('FourVoutePierresCroutes','Mobilier')
    with place(d,m,x,z,y,3.22,2.38,3.39,a):
        # Plinth, independent courses and chamfered stones with staggered joints.
        m.taille_douce((0,.15,0),(3.22,.30,2.38),PIERRES[1],GRÈS,coupe=.065)
        for j in range(3):
            yy=.43+j*.27
            for i in range(6):
                u=(i-2.5)*.51+.015*sin(j*i+2);ton=PIERRES[(i+2*j)%5]
                m.taille_douce((u,yy,.997),(.49,.245,.31),ton,BLOC,coupe=.022)
            for k in (-1,1):
                for i in range(4):m.taille_douce((k*1.44,yy,(i-1.5)*.49),(.32,.245,.466),PIERRES[(i+j+k)%5],BLOC,coupe=.023)
        m.taille_douce((0,.90,0),(2.98,.20,2.18),"ad8b75",GRÈS,coupe=.046)
        # Refractory cavity: back wall, sides, hearth plate, roof. Opening x +/- .70, top 2.25.
        # Continuous back face with soot gradient (same wall footprint).
        xa,xb,ya,yb,za,zb=-.80,.80,.92,2.36,-1.025,-.775
        m.face([(xa,ya,za),(xa,yb,za),(xb,yb,za),(xb,ya,za)],"554335",ROC)
        for u in (xa,xb):m.face([(u,ya,za),(u,ya,zb),(u,yb,zb),(u,yb,za)],"554335",ROC)
        m.face([(xa,yb,za),(xa,yb,zb),(xb,yb,zb),(xb,yb,za)],"554335",ROC)
        m.face([(xa,ya,za),(xb,ya,za),(xb,ya,zb),(xa,ya,zb)],"554335",ROC)
        def soot(i,j):
            u=xa+(xb-xa)*i/22;yy=ya+(yb-ya)*j/18
            haze=exp(-((u-.14-.11*sin(yy*7))/.58)**2)*max(0.,(yy-1.42)/.94)
            fleck=.026*sin(19*u+13*yy)+.022*cos(27*u-5*yy)
            ton=couleur_mix("695043","362e29",min(.85,.12+.66*haze+fleck))
            return (u,yy,zb),ton
        for j in range(18):
            for i in range(22):
                q=[soot(i,j),soot(i+1,j),soot(i+1,j+1),soot(i,j+1)]
                m.face([a[0] for a in q],mat=ROC,tons=[a[1] for a in q])
        for k in (-1,1):
            m.bloc((k*1.05,1.63,0),(.66,1.41,1.94),"795941",BLOC)
            for j in range(3):
                yy=1.38+j*.25
                for i in range(2):m.taille_douce((k*(.91+i*.45),yy,1.005),(.43,.227,.28),PIERRES[(i+j+int(k>0))%5],BLOC,coupe=.025)
            m.taille_douce((k*.81,1.28,.94),(.17,.56,.27),"a8866c",GRÈS,coupe=.023)
        m.bloc((0,2.44,-.05),(2.82,.22,1.90),"6f5240",BLOC)
        m.bloc((0,2.68,-.10),(2.92,.30,2.02),PIERRES[3],BLOC)
        # 12 real voussoirs, each a tapered extruded wedge and warm mortar seam.
        n=12;r=.73;R=1.01;cy=1.53;z0=.82;z1=1.15
        for i in range(n):
            p0=pi*i/n+.008;p1=pi*(i+1)/n-.008
            f=[(r*cos(p0),cy+r*sin(p0)),(R*cos(p0),cy+R*sin(p0)),(R*cos(p1),cy+R*sin(p1)),(r*cos(p1),cy+r*sin(p1))]
            c=PIERRES[(i+1)%5]
            m.face([(u,v,z1) for u,v in f],c,GRÈS);m.face([(u,v,z0) for u,v in f[::-1]],melange(c,.71),BLOC)
            for j in range(4):
                k=(j+1)%4;u,v=f[j];p,q=f[k]
                m.face([(u,v,z0),(p,q,z0),(p,q,z1),(u,v,z1)],melange(c,.83 if j==3 else .96),GRÈS)
        for i in range(7):
            u=(i-3)*.40;m.taille_douce((u,2.76,.92),(.38,.25,.33),PIERRES[(i+3)%5],BLOC,coupe=.023)
        m.taille_douce((0,2.94,0),(3.00,.20,2.13),"b38e73",GRÈS,coupe=.045)
        for j in range(2):
            m.taille_douce((.60,3.13+j*.16,-.45),(.74,.15,.68),PIERRES[(j+1)%5],BLOC,coupe=.025)
        # Uneven wood pile, charcoal fragments in ash, small partially exposed glows.
        logs=[((-.58,1.072,-.61),(-.23,1.08,-.28),.076),
              ((.06,1.055,-.54),(-.17,1.055,-.11),.053),
              ((.47,1.067,-.64),(.18,1.075,-.31),.068),
              ((-.09,1.138,-.46),(.37,1.143,-.40),.05)]
        for i,(a0,b0,r) in enumerate(logs):
            m.fut(a0,b0,r,r*.79,("493329","503a2d","403129","5c3c28")[i],BOIS,16)
            for k in range(3):
                q=(k+.5)/3
                u=a0[0]+(b0[0]-a0[0])*q;yy=a0[1]+(b0[1]-a0[1])*q;zz=a0[2]+(b0[2]-a0[2])*q
                m.boule((u,yy+r*.62,zz),(r*.23,.013,r*.31),"322b26",ROC,10,5)
        for i in range(27):
            a2=i*2.39996;rr=.10+.44*sqrt((i+.5)/27)
            u=rr*cos(a2);zz=-.38+.48*rr*sin(a2)
            y0=1.018+.008*(i%4);r=.024+.024*(i%5)/4
            m.boule((u,y0,zz),(r,r*.48,r*.76),("413631","5b4537","756151","a39478")[i%4],ROC,10,5)
            if i in (1,6,9,16,19,24):
                m.boule((u+r*.34,y0+.007,zz+r*.18),(r*.43,.011,r*.35),"b65c2d" if i%2 else "8b3b25",FEU,9,5)
        # Hearth residues are irregular rather than equally spaced discs.
        for i in range(15):
            a2=i*2.39996;rr=.18+.41*sqrt((i+.5)/15);u=rr*cos(a2);zz=-.02+.46*rr*sin(a2)
            m.boule((u,1.012,zz),(.014+.013*(i%4),.004+.003*(i%3),.015+.009*(i%5)),("9d8b73","766554","625343")[i%3],ROC,9,4)
        # Brass hanging oral tools, front sill and iron hook.
        m.taille_douce((0,.964,1.08),(1.48,.10,.21),"bea18a",GRÈS,coupe=.027)
        for u in (-1.20,1.20):
            m.fut((u,2.35,1.10),(u,2.35,1.23),.042,.042,FERNOIR,FER,16)
            m.boule((u,2.35,1.24),(.045,.044,.035),FERNOIR,FER,14,7)
    # Local warm focal light in the open hearth, no interaction or gameplay.
    d.lumiere((x-1.05*sin(a),1.42+y,z+1.05*cos(a)),"ef9e55",2.55,.91,.24)

def table_petrin(d,x,z,y,a):
    m=d.lot('PetrinUsageFournil','Mobilier')
    with place(d,m,x,z,y,2.72,1.36,1.04,a):
        for u in (-1.08,1.08):
            for t in (-.48,.48):
                m.taille_douce((u,.39,t),(.18,.78,.18),NOYER,BOIS,coupe=.033)
                for yy in (.17,.62):m.bloc((u,yy,t),(.19,.035,.19),melange(NOYER,1.1),BOIS)
            m.poutre((u,.22,-.45),(u,.64,.45),.073,PIN,BOIS)
        for t in (-.52,.52):m.taille_douce((0,.68,t),(2.48,.15,.12),NOYER,BOIS,coupe=.025)
        # Individual boards, grain oriented lengthwise; top seams and local hand-worn edges.
        for i in range(5):
            t=(i-2)*.264;ton=melange(PIN,.89+.055*(i%3))
            m.taille_douce((0,.87,t),(2.72,.16,.258),ton,BOIS,k=0,coupe=.018)
        # Powder gradient directly against the wooden surface, soft irregular edges.
        for cx,cz,rx,rz in [(-.54,.12,.43,.29),(-.82,-.15,.13,.085),(-.22,.31,.15,.067)]:
            def ring(q,k):
                a2=tau*k/48;r=q*(1+.11*sin(7*a2+cx)+.065*cos(11*a2))
                u=cx+rx*r*cos(a2);t=cz+rz*r*sin(a2)
                wood=melange(PIN,.89+.055*(min(4,max(0,round(t/.264)+2))%3))
                col=couleur_mix(wood,"e6d5b6",.72*(1-q*q)**2)
                return (u,.952,t),col
            rings=[[ring(q,k) for k in range(48)] for q in (.10,.30,.55,.80,1.)]
            m.face([a[0] for a in rings[0]][::-1],mat=PATE,tons=[a[1] for a in rings[0]][::-1])
            for a,b in zip(rings,rings[1:]):
                for k in range(48):
                    j=(k+1)%48;q=[a[k],a[j],b[j],b[k]];m.face([v[0] for v in q],mat=PATE,tons=[v[1] for v in q])
        m.boule((-.49,1.035,.10),(.22,.086,.18),"dbc19a",PATE,28,12,nuance=.045)
        # Wooden rolling pin, turning shaft and rounded handles, beside the dough.
        m.fut((.20,1.03,.22),(.68,1.03,.22),.083,.080,melange(PIN,1.05),BOIS,24)
        for u,k in ((.09,-1),(.79,1)):
            m.fut((u-.11,1.03,.22),(u+.11,1.03,.22),.043,.044,NOYER,BOIS,18)
            m.boule((u+k*.105,1.03,.22),(.044,.045,.045),NOYER,BOIS,14,7)
        # Mixing bowl with an actual turned cavity.
        # Hollow bowl: outer and inner rings, closed curved bottom, thin turned lip.
        def bowl_ring(yy,rad):return [(.78+rad*cos(tau*k/64),yy,-.28+rad*sin(tau*k/64)) for k in range(64)]
        rings=[(0.953,.097),(0.974,.15),(1.022,.216),(1.083,.241),(1.133,.263),(1.151,.262),(1.163,.251),(1.151,.239),(1.115,.228),(1.061,.190),(1.019,.133),(1.009,.070)]
        for ii,((y0,r0),(y1,r1)) in enumerate(zip(rings,rings[1:])):
            p0=bowl_ring(y0,r0);p1=bowl_ring(y1,r1)
            for k in range(64):
                kk=(k+1)%64;ps=[p0[k],p0[kk],p1[kk],p1[k]]
                slope=(r1-r0)/(y1-y0) if abs(y1-y0)>1e-8 else 0.;sgn=1 if y1>y0 else -1
                ns=[(sgn*cos(tau*j/64)/sqrt(1+slope*slope),-sgn*slope/sqrt(1+slope*slope),sgn*sin(tau*j/64)/sqrt(1+slope*slope)) for j in (k,kk,kk,k)]
                m.face(ps[::-1],"996d4e" if ii<5 else "b58b65",ÉMAIL,normales=ns[::-1])
        m.face(bowl_ring(.953,.097),"896343",ÉMAIL);m.face(bowl_ring(1.009,.070)[::-1],"aa7c56",ÉMAIL)
        # Partially filled, irregular kneaded piece rather than an opaque disk level with rim.
        m.boule((.76,1.045,-.28),(.124,.035,.109),"cdbb98",PATE,28,12,nuance=.045)
        m.poutre((.82,1.087,-.28),(1.05,1.195,-.06),.019,NOYER,BOIS)
        m.boule((.80,1.081,-.31),(.051,.018,.033),NOYER,BOIS,18,8)
def comptoir(d,x,z,y,a):
    m=d.lot('ComptoirMichesJoinery','Mobilier')
    with place(d,m,x,z,y,3.55,1.02,1.16,a):
        # Four individual legs and a plinth, not one block; frame and panels are recessed.
        for u in (-1.627,1.627):
            for t in (-.38,.38):
                m.taille_douce((u,.45,t),(.19,.90,.19),NOYER,BOIS,coupe=.038)
                for yy in (.09,.76):m.taille_douce((u,yy,t),(.225,.075,.225),melange(NOYER,1.13),BOIS,coupe=.022)
        for t in (-.442,.442):
            m.taille_douce((0,.14,t),(3.38,.18,.12),NOYER,BOIS,k=0,coupe=.025)
            m.taille_douce((0,.84,t),(3.38,.17,.12),NOYER,BOIS,k=0,coupe=.023)
        for i in range(3):
            u=(i-1)*1.07;m.taille_douce((u,.485,.422),(1.00,.55,.09),melange(PIN,.93+.05*i),BOIS,coupe=.029)
            # Inset beveled field and contrasting bands visibly assembled.
            m.taille_douce((u,.485,.469),(.86,.43,.032),RUBIS,BOIS,coupe=.019)
            m.taille_douce((u,.485,.487),(.67,.245,.023),melange(RUBIS,1.18),BOIS,coupe=.014)
            for sign in (-1,1):
                m.taille_douce((u+sign*.45,.485,.463),(.055,.54,.07),NOYER,BOIS,coupe=.014)
                m.boule((u+sign*.31,.83,.50),(.021,.022,.013),CUIVRE,LAITON,14,7)
        # Service side drawers and shelves, drawer fronts varied in depth and hardware.
        for i in range(3):
            u=(i-1)*1.07;m.taille_douce((u,.60,-.423),(1.00,.23,.083),melange(PIN,.95-.06*i),BOIS,coupe=.019)
            m.poutre((u-.09,.61,-.459),(u+.09,.61,-.459),.025,CUIVRE,LAITON)
            for v in (-.09,.09):m.fut((u+v,.61,-.444),(u+v,.61,-.484),.023,.022,CUIVRE,LAITON,12)
        for t in (-.39,.39):m.taille_douce((0,.965,t),(3.55,.18,.24),NOYER,BOIS,k=0,coupe=.033)
        for i in range(3):
            t=(i-1)*.257;m.taille_douce((0,.974,t),(3.46,.16,.253),melange(PIN,.93+.05*i),BOIS,k=0,coupe=.015)
        # Worn customer edge; subtle strip and a few small wood chips at the working corner.
        m.taille_douce((0,1.075,.474),(3.41,.03,.065),melange(PIN,1.13),BOIS,k=0,coupe=.014)
        for i in range(8):
            u=1.10+.065*sin(i*2.7);t=.22+.055*cos(i*3.1)
            m.face([(u-.017,1.057,t-.010),(u+.025,1.058,t-.011),(u+.011,1.061,t+.012)],melange(CRAIE,.76+.04*(i%4)),PATE)
        # Low trays and a small woven basket; loaves sit on these rather than float.
        for u in (-1.10,.03):
            m.taille_douce((u,1.082,0),(.93,.06,.71),NOYER,BOIS,coupe=.029)
            for k in (-1,1):m.poutre((u+k*.44,1.11,-.33),(u+k*.44,1.11,.33),.036,PIN,BOIS)
        with m.repere(1.09,1.06,0):panier_tresse(m,.38,.30,.15,1)
        # A compact bronze balance (pan, column and weights), using honest attachments.
        m.taille_douce((-.37,1.09,-.34),(.28,.071,.22),NOYER,BOIS,coupe=.022)
        m.fut((-.37,1.125,-.34),(-.37,1.47,-.34),.038,.030,CUIVRE,LAITON,20)
        m.poutre((-.61,1.45,-.34),(-.13,1.45,-.34),.026,CUIVRE,LAITON)
        for u in (-.59,-.15):
            for vv in (-1,1):m.poutre((u,1.45,-.34),(u+vv*.082,1.28,-.34+vv*.035),.009,CUIVRE,LAITON)
            m.fut((u,1.267,-.34),(u,1.280,-.34),.092,.100,CUIVRE,LAITON,22)
    def obj(dx,dz,v,y0,a0):
        xx=x+dx*cos(a)-dz*sin(a);zz=z+dx*sin(a)+dz*cos(a);serie_pain(d,xx,y+y0,zz,a+a0,v)
    obj(-1.10,0,0,1.115,0.18);obj(.03,.06,1,1.115,pi/2+.11)
    obj(.93,.06,2,1.113,-.15);obj(1.20,-.06,2,1.113,.4)

def etagere_pains(d,x,z,y,a,w=2.61,v=0):
    m=d.lot('ClaiesPainSechage','Mobilier')
    with place(d,m,x,z,y,w,.89,2.13,a):
        for u in (-w*.45,w*.45):
            for t in (-.34,.34):
                m.taille_douce((u,1.04,t),(.11,2.08,.12),NOYER,BOIS,coupe=.024)
                for yy in (.18,1.88):m.boule((u,yy,t+.067),(.017,.017,.007),CUIVRE,LAITON,12,6)
        for yy in (.18,.82,1.47,2.07):
            for u in (-w*.43,w*.43):m.poutre((u,yy,-.38),(u,yy,.38),.055,NOYER,BOIS)
            for t in (-.34,-.17,0,.17,.34):m.taille_douce((0,yy,t),(w,.069,.14),melange(PIN,.94+.06*((int(yy*100)+int(t*100))%3)),BOIS,k=0,coupe=.016)
        for u in (-w*.44,w*.44):m.poutre((u,.27,-.32),(u,1.96,.32),.041,PIN,BOIS)
        # One cooling cloth draped naturally from the lower rear corner, distinct from product display.
        u=-w*.33;m.taille_douce((u,.236,-.02),(.58,.041,.59),LIN,ÉTOFFE,coupe=.017)
    for i,yy in enumerate((.216,.856,1.506)):
        for j in range(3):
            u=(j-1)*w*.28;dx=u;dz=.025*sin(i+j);xx=x+dx*cos(a)-dz*sin(a);zz=z+dx*sin(a)+dz*cos(a)
            serie_pain(d,xx,y+yy+(.043 if i==0 and j==0 else 0),zz,a+.12*(i-j), (i+j+v)%3)

def fut_sac(m,v=0):
    # Twisted uneven fabric, a broad foot, smooth gathered neck, asymmetric bulge at mid-height.
    controls=((0,.160),(.035,.253),(.11,.302),(.25,.336),(.39,.326),(.51,.264),(.59,.174),(.63,.128),(.655,.127),(.682,.151),(.700,.161))
    n=48;sub=4;ton=LIN if v==0 else "c8b18d"
    def shape(y):
        for j in range(len(controls)-1):
            a,r=controls[j];b,s=controls[j+1]
            if y<=b+1e-10:
                u=min(1.,max(0.,(y-a)/(b-a)));u=u*u*(3-2*u)
                return r+(s-r)*u
        return controls[-1][1]
    def pos(y,a):
        r=shape(y);fold=.014*sin(7*a+4*y+v)+.007*sin(15*a-8*y)
        r+=fold*(.50+.70*exp(-((y-.61)/.12)**2));tilt=.027*sin(pi*y/.70)
        return (r*cos(a)+tilt,y+.006*sin(4*a+v)*(max(0,y-.62)/.08),r*sin(a)*(.92+.04*cos(a+v)))
    def vertex(y,a):
        p=pos(y,a);e=.0004;b=pos(y,a+e);c=pos(y,a-e);d=pos(min(.70,y+e),a);f=pos(max(0,y-e),a)
        u=tuple(b[i]-c[i] for i in range(3));w=tuple(d[i]-f[i] for i in range(3))
        N=(w[1]*u[2]-w[2]*u[1],w[2]*u[0]-w[0]*u[2],w[0]*u[1]-w[1]*u[0]);l=sqrt(sum(q*q for q in N)) or 1
        return p,melange(ton,.85+.10*sin(a*7+y*4+v)+.045*sin(a*13-y*8)),tuple(q/l for q in N),(a/tau*1.8,y*1.2)
    ys=[(controls[j][0]+(controls[j+1][0]-controls[j][0])*k/sub) for j in range(len(controls)-1) for k in range(sub)]+[.70]
    rs=[[vertex(y,tau*i/n) for i in range(n)] for y in ys]
    def face(ps):m.face([p[0] for p in ps],mat=ÉTOFFE,tons=[p[1] for p in ps],normales=[p[2] for p in ps],uv=[p[3] for p in ps])
    for r,s in zip(rs,rs[1:]):
        for i in range(n):j=(i+1)%n;face([r[i],s[i],s[j],r[j]])
    m.face([p[0] for p in rs[0]],melange(ton,.78),ÉTOFFE)
    # The upper cuff closes around a deeply gathered top with a natural ragged lip.
    inner=[(p[0]*.63,.661,p[2]*.63) for p,_,_,_ in rs[-1]]
    for i in range(n):j=(i+1)%n;m.face([rs[-1][i][0],rs[-1][j][0],inner[j],inner[i]],melange(ton,.75),ÉTOFFE)
    m.face(inner[::-1],melange(ton,.55),ÉTOFFE)
    seam=[]
    for i in range(19):
        y=.06+.62*i/18;x,yy,z=pos(y,pi/2+.03*sin(i*.53));seam.append((x,yy,z+.005))
    m.courbe(seam,.005,melange(ton,.65),ÉTOFFE,8)
    for i in range(9):
        y=.11+.056*i;x,yy,z=pos(y,pi/2);m.poutre((x-.017,yy,z+.005),(x+.018,yy+.013,z+.006),.005,CUIVRE,ÉTOFFE)
    m.courbe([pos(.647,tau*i/48) for i in range(49)],.009,NOYER,BOIS,8)
    m.poutre((-.04,.64,.14),(-.11,.60,.17),.012,NOYER,BOIS);m.poutre((.02,.64,.14),(.067,.59,.19),.012,NOYER,BOIS)
    m.face([(-.065,.651,.151),(.065,.651,.151),(.056,.564,.19),(-.058,.564,.19)],CRAIE,ÉTOFFE)
    m.bloc((0,.617,.171),(.076,.011,.004),NOYER,BOIS)


def reserve(d,x,z,y,a,w=2.63,v=0):
    m=d.lot('ReserveFarinierCaisseSacs','Mobilier')
    with place(d,m,x,z,y,w,.93,.97,a):
        # Wooden slat crate platform, two upright sacks plus folded empty cloth.
        for t in (-.38,.38):m.taille_douce((0,.07,t),(w,.14,.12),NOYER,BOIS,k=0,coupe=.022)
        for i in range(5):
            t=(i-2)*.18;m.taille_douce((0,.15,t),(w,.09,.16),melange(PIN,.94+.04*(i%3)),BOIS,k=0,coupe=.013)
        m.taille_douce((0,.25,.20),(.44,.108,.37),TERRE,ÉTOFFE,coupe=.042)
    for i in (-1,1):
        u=i*w*.26;zloc=.02;xx=x+u*cos(a)-zloc*sin(a);zz=z+u*sin(a)+zloc*cos(a);v0=0 if i<0 else 1
        d.serie("SacFarinePlis"+str(v0),(xx,y+.196,zz),a+i*.17,fut_sac,v0)

def linge_plie(m,x,y,z,w,l,tone,v=0,scale=1.):
    # A continuous textile ribbon follows multiple genuine rounded folds in section.
    path=[(-.45,.006),(-.15,.007),(.26,.008),(.44,.015),(.49,.026),(.45,.040),(.25,.045),(-.15,.047),(-.43,.045),(-.49,.060),(-.44,.073),(-.15,.080),(.25,.080),(.43,.076)]
    N=14
    def vertex(k,j,back=False):
        zz,yy=path[k];u=-1+2*j/N
        bulge=.006*sin(u*4*pi+v+k*.29)*sin(pi*j/N)
        return x+u*w*.5*(1-.055*cos(k*.55+v)),y+scale*yy+bulge-(.003 if back else 0),z+zz*l+.012*sin(u*pi+v)*(k/len(path))
    outer=[[vertex(k,j) for j in range(N+1)]for k in range(len(path))]
    inner=[[vertex(k,j,True) for j in range(N+1)]for k in range(len(path))]
    for k in range(len(path)-1):
        for j in range(N):
            q=[outer[k][j],outer[k+1][j],outer[k+1][j+1],outer[k][j+1]]
            r=[inner[k][j+1],inner[k+1][j+1],inner[k+1][j],inner[k][j]]
            col=couleur_mix(tone,LIN,.32 if j in (2,N-3) else .045*sin(k*.65+j*.25)**2)
            m.face(q,col,ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3)for a in q]);m.face(r,melange(col,.82),ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3)for a in r])
    for k in range(len(path)-1):
        for j in (0,N):
            q=[outer[k][j],outer[k+1][j],inner[k+1][j],inner[k][j]]
            m.face(q,melange(tone,.70),ÉTOFFE,uv=[(0,k/13),(.008,k/13),(.008,(k+1)/13),(0,(k+1)/13)])
    m.courbe(outer[-1],.004,melange(tone,.73),ÉTOFFE,8)

def linge_roule(m,x,y,z,r,l,tone,v=0):
    # Real cloth cylinder with uneven surface and visible winding spiral at the front end.
    N=36;M=8;rows=[]
    for j in range(M+1):
        zz=z-l*.5+l*j/M;row=[]
        for k in range(N):
            a=tau*k/N;rr=r*(1+.035*sin(a*5+j*.41+v)+.02*sin(a*9-j*.3))
            row.append((x+rr*cos(a),y+rr*sin(a),zz+.009*sin(a*3+v)*(j/M)**2))
        rows.append(row)
    for j in range(M):
        for k in range(N):
            j2=(k+1)%N;q=[rows[j][k],rows[j][j2],rows[j+1][j2],rows[j+1][k]]
            m.face(q,melange(tone,.94+.038*sin(k*.31+j*.29)),ÉTOFFE,uv=[(k/N,j/M*1.3),(j2/N,j/M*1.3),(j2/N,(j+1)/M*1.3),(k/N,(j+1)/M*1.3)])
    m.face(rows[0][::-1],melange(tone,.86),ÉTOFFE);m.face(rows[-1],tone,ÉTOFFE)
    spiral=[]
    for k in range(76):
        a=tau*2.7*k/75;rr=.007+(r-.012)*k/75
        spiral.append((x+rr*cos(a),y+rr*sin(a),z+l*.5+.013))
    m.courbe(spiral,.004,melange(tone,.68),ÉTOFFE,7)
    m.courbe([rows[-1][k]for k in range(N)]+[rows[-1][0]],.006,melange(tone,.77),ÉTOFFE,9)

def panier_linge(m,rx,rz,h):
    # Smaller laundry hamper: enough visible woven ribs without the dense hero bakery basket.
    n=18
    m.taille_douce((0,.024,0),(rx*1.25,.046,rz*1.25),PIN,BOIS,coupe=.027)
    for k in range(n):
        a=tau*k/n
        m.courbe([(.69*rx*cos(a),.04,.69*rz*sin(a)),(.84*rx*cos(a),h*.52,.84*rz*sin(a)),(rx*cos(a),h,rz*sin(a))],.012,melange("b38b51",.91+.045*(k%4)),BOIS,7)
    for j in range(6):
        yy=.043+(h-.043)*j/5;rr=.69+.31*j/5
        m.courbe([((rx*rr+.006*sin(k*pi/2+j))*cos(tau*k/36),yy+.004*sin(k*pi/2+j),(rz*rr+.006*sin(k*pi/2+j))*sin(tau*k/36))for k in range(37)],.012,melange("b99862",.90+.04*(j%3)),BOIS,7)
    for j in (0,1):
        m.courbe([(rx*cos(tau*k/36),h+j*.011,rz*sin(tau*k/36))for k in range(37)],.013,"bca170",BOIS,7)

def linge_range(d,x,z,y,a,w=2.56,v=0):
    m=d.lot("LingeFamilialCorbeille","Mobilier")
    with place(d,m,x,z,y,w,.93,1.42,a):
        for u in (-w*.45,w*.45):
            for t in (-.34,.34):m.taille_douce((u,.66,t),(.13,1.32,.13),NOYER,BOIS,coupe=.027)
        for yy in (.16,.65,1.22):
            m.taille_douce((0,yy,0),(w,.085,.84),PIN,BOIS,coupe=.023)
        # Folded sheets with visible loops, an actual rolled towel and woven basket at eye level.
        linge_plie(m,-.55,.694,-.02,.52,.52,LIN,1);linge_plie(m,-.55,.78,-.025,.48,.48,"b6bdaa",2)
        linge_plie(m,.09,.694,.01,.44,.49,"d6b69b",0)
        with m.repere(.81,.695,-.04):panier_linge(m,.27,.25,.23)
        linge_roule(m,-.64,1.357,-.03,.095,.46,LIN,0)
        linge_roule(m,-.31,1.345,.01,.083,.42,"aeba99",1)
        linge_plie(m,.40,1.263,-.05,.63,.52,"c5a68e",1)
        linge_plie(m,.43,1.349,-.06,.56,.45,LIN,2,.75)
        # Lower shelf: laundry hamper with cloth trailing over lip.
        with m.repere(-.64,.204,-.03):panier_linge(m,.34,.28,.27)
        linge_plie(m,-.64,.222,-.03,.39,.39,TERRE,0)
        linge_roule(m,.39,.29,.02,.081,.43,"bfc5ae",2)
        linge_roule(m,.64,.29,-.01,.087,.41,LIN,1)

def reserve_habitee(d,x,z,y,a,w,v=0):
    # Distinct domestic storage, crates and turned jars rather than the two flour sacks of the shop.
    m=d.lot("GardeMangerFournilFamille","Mobilier")
    with place(d,m,x,z,y,w,.93,.97,a):
        m.taille_douce((0,.075,0),(w,.15,.86),NOYER,BOIS,coupe=.029)
        for k in (-1,1):
            u=k*w*.245
            m.taille_douce((u,.125,0),(w*.44,.10,.71),PIN,BOIS,coupe=.018)
            for t in (-.315,.315):
                for i in range(3):m.taille_douce((u,.21+i*.09,t),(w*.44,.078,.064),melange(PIN,.9+.07*i),BOIS,coupe=.012)
            for o in (-w*.199,w*.199):
                for j0 in range(3):m.taille_douce((u+o,.21+j0*.09,0),(.071,.077,.63),NOYER,BOIS,coupe=.012)
                for t in (-.32,.32):m.taille_douce((u+o,.31,t),(.090,.385,.088),NOYER,BOIS,coupe=.013)
            if k<0:
                for i in range(5):
                    ang=i*2.39996;rr=.06+.1*sqrt(i/5)
                    m.boule((u+rr*cos(ang),.46,.04+rr*sin(ang)),(.086,.073,.08),("aa7941","9c8258","aa9060")[i%3],FRUIT,24,12)
            else:
                for i,dx in enumerate((-.20,.15)):
                    xx=u+dx;rad=.101+.021*i
                    profil(m,xx,.176,0,[(0,rad*.66),(.06,rad*.89),(.19,rad),(.32,rad*.87),(.35,rad*.53),(.42,rad*.62)],TERRE if i else OLIVE,ÉMAIL,n=32)
                    m.fut((xx,.597,0),(xx,.627,0),rad*.65,rad*.65,NOYER,BOIS,24)
                    m.taille_douce((xx,.64,0),(.046,.029,.045),PIN,BOIS,coupe=.008)
        if v==1:
            linge_plie(m,0,.155,-.05,.39,.39,LIN,1)

def chevet_personnel(d,x,z,y,a,v):
    # Different household members are legible through their bedside objects.
    m=d.lot("ChevetsFournilPersonnels","Mobilier")
    w=.68 if v==0 else .60;depth=.62
    with place(d,m,x,z,y,w,depth,1.14,a):
        if v==1:
            for u in (-.22,.22):
                for t in (-.21,.21):m.taille_douce((u,.29,t),(.095,.58,.095),PIN,BOIS,coupe=.021)
            for t in (-.22,.22):m.taille_douce((0,.323,t),(.48,.092,.10),NOYER,BOIS,coupe=.017)
            m.taille_douce((0,.63,0),(w,.13,.60),NOYER,BOIS,coupe=.035)
            # Original small carved horse on bench; clear rounded silhouette, four legs and mane.
            for u in (-.095,.095):
                for t in (-.045,.045):m.poutre((u,.697,t),(u*.94,.82,t),.021,PIN,BOIS)
            m.boule((0,.851,0),(.145,.065,.060),PIN,BOIS,28,12)
            m.poutre((.092,.86,0),(.145,.978,0),.062,PIN,BOIS)
            m.boule((.185,.969,0),(.072,.041,.039),NOYER,BOIS,24,12)
            for t in (-.025,.025):m.poutre((.15,1.000,t),(.14,1.044,t),.018,PIN,BOIS)
            m.courbe([(-.115,.86,0),(-.175,.82,0),(-.19,.762,.014)],.018,NOYER,BOIS,10)
            m.boule((.19,.981,.037),(.008,.008,.004),FERNOIR,BOIS,12,6)
            linge_plie(m,-.17,.698,-.17,.22,.21,TERRE,1,.65)
        else:
            for u in (-w*.38,w*.38):
                for t in (-.21,.21):m.taille_douce((u,.085,t),(.11,.17,.12),NOYER,BOIS,coupe=.019)
            m.taille_douce((0,.42,0),(w-.06,.50,.53),PIN,BOIS,coupe=.028)
            m.taille_douce((0,.71,0),(w,.13,.62),NOYER,BOIS,coupe=.028)
            for yy in (.32,.54):
                m.taille_douce((0,yy,.274),(w-.12,.17,.05),NUIT if v==0 else OLIVE,BOIS,coupe=.017)
                m.poutre((-.048,yy,.31),(.048,yy,.31),.019,CUIVRE,LAITON)
            if v==0:
                m.taille_douce((-.135,.807,-.03),(.29,.060,.30),NOYER,BOIS,coupe=.018)
                for i in range(4):m.taille_douce((-.135,.84+i*.008,-.03),(.27,.007,.28),LIN,ÉTOFFE,coupe=.003)
                m.taille_douce((-.135,.875,-.03),(.29,.022,.30),TERRE,BOIS,coupe=.010)
                m.courbe([(-.25,.887,-.17),(-.14,.886,-.17),(-.02,.887,-.17)],.005,CUIVRE,LAITON,8)
                m.fut((.20,.777,.065),(.20,.99,.065),.035,.030,CUIVRE,LAITON,24)
                m.fut((.20,.990,.065),(.20,1.08,.065),.027,.023,LIN,ÉTOFFE,24)
                m.poutre((.20,1.080,.065),(.20,1.096,.065),.008,FERNOIR,FER)
            else:
                recipient(m,.01,.776,.00,[(0,.080),(.016,.14),(.053,.21),(.075,.21),(.08,.20),(.065,.19),(.033,.13),(.026,.06)],"c2a887",44)
                linge_plie(m,-.15,.778,-.19,.24,.21,LIN,2,.65)

def coffre(d,x,z,y,a,w=2.18,v=0):
    m=d.lot('BuffetsBoisPatineFournil','Mobilier')
    with place(d,m,x,z,y,w,.70,1.04,a):
        for u in (-w*.43,w*.43):
            for t in (-.27,.27):m.taille_douce((u,.095,t),(.13,.19,.13),NOYER,BOIS,coupe=.025)
        m.taille_douce((0,.49,0),(w-.06,.72,.64),PIN,BOIS,coupe=.043)
        m.taille_douce((0,.93,0),(w,.15,.70),NOYER,BOIS,coupe=.040)
        for u in (-w*.25,w*.25):
            m.taille_douce((u,.49,.331),(w*.43,.61,.056),NUIT if v==0 else OLIVE,BOIS,coupe=.024)
            m.taille_douce((u,.49,.364),(w*.33,.44,.027),melange(PIN,.82),BOIS,coupe=.017)
            for yy in (.29,.69):m.bloc((u-w*.17,yy,.376),(.09,.065,.028),CUIVRE,LAITON)
            m.boule((u+w*.1,.49,.381),(.047,.046,.032),CUIVRE,LAITON,14,7)
        if v==0:
            with m.repere(-w*.26,1.006,0):panier_tresse(m,.25,.21,.11,2)
            m.taille_douce((w*.22,1.04,0),(.34,.075,.28),LIN,ÉTOFFE,coupe=.027)
            if y>0:
                m.taille_douce((w*.22,1.097,0),(.31,.038,.25),"b3a5a2",ÉTOFFE,coupe=.015)
                m.taille_douce((0,1.042,-.13),(.19,.035,.28),TERRE,BOIS,coupe=.012)
                for k in range(7):m.poutre((-.078+k*.026,1.059,-.012),(-.078+k*.026,1.059,.028),.009,PIN,BOIS)
        elif v==1:
            m.fut((-.31,1.007,0),(-.31,1.18,0),.09,.13,TERRE,ÉMAIL,18);m.bloc((.28,1.04,0),(.37,.08,.28),LIN,BOIS)
        else:
            m.bloc((-.27,1.05,0),(.33,.09,.24),LIN,BOIS);m.bloc((-.28,1.12,0),(.30,.06,.22),TERRE,BOIS)
            m.boule((.29,1.12,0),(.10,.12,.08),OLIVE,ÉMAIL,18,8)
            if y>0:
                m.taille_douce((.01,1.026,.155),(.18,.04,.16),LIN,ÉTOFFE,coupe=.015)
                m.boule((.02,1.075,.15),(.05,.037,.04),TERRE,ÉMAIL,16,8)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancFournilTenons','Mobilier')
    with place(d,m,x,z,y,w,.69,.90,a):
        for u in (-w*.42,w*.42):
            m.taille_douce((u,.23,0),(.19,.46,.58),NOYER,BOIS,coupe=.034)
            m.bloc((u,.25,.30),(.11,.061,.025),PIN,BOIS)
        m.taille_douce((0,.48,0),(w,.16,.69),PIN,BOIS,coupe=.045)
        m.taille_douce((0,.59,.03),(w-.11,.085,.53),LIN if v==0 else OLIVE,ÉTOFFE,coupe=.036)
        for i in range(-2,3):m.courbe([(i*w*.16,.635,-.17),(i*w*.16+.02,.637,0),(i*w*.16,.635,.17)],.006,melange(LIN,.75),ÉTOFFE,6)
        for u in (-w*.4,w*.4):m.poutre((u,.55,-.26),(u,.93,-.30),.071,NOYER,BOIS)
        m.taille_douce((0,.89,-.29),(w-.13,.15,.09),NOYER,BOIS,coupe=.031)

def recipient(m,x,y,z,prof,ton,n=40):
    rows=[[(x+r*cos(tau*k/n),y+yy,z+r*sin(tau*k/n))for k in range(n)]for yy,r in prof]
    for i,(a,b) in enumerate(zip(rows,rows[1:])):
        for k in range(n):
            j=(k+1)%n;m.face([a[k],b[k],b[j],a[j]],melange(ton,.90+.06*sin(i*.49)),ÉMAIL)
    m.face(rows[0],melange(ton,.76),ÉMAIL);m.face(rows[-1][::-1],melange(ton,.85),ÉMAIL)

def repas(d,x,z,y):
    m=d.lot('TableFamilleBoulangers','Mobilier')
    with place(d,m,x,z,y,2.65,1.20,.84,0):
        for u in (-1.05,1.05):
            m.taille_douce((u,.34,0),(.21,.68,1.05),NOYER,BOIS,coupe=.043);m.bloc((u,.21,.54),(.11,.07,.022),PIN,BOIS)
        for i in range(4):m.taille_douce((0,.77,(i-1.5)*.298),(2.65,.14,.292),melange(PIN,.96+.03*(i%3)),BOIS,k=0,coupe=.015)
        # Four individual shallow plates and true hollow handled cups, different foods and reused linens.
        for u in (-.75,.75):
            for t in (-.35,.35):
                c=LIN if u*t>0 else "d3b28d"
                recipient(m,u,.842,t,[(0,.052),(.011,.099),(.028,.145),(.039,.153),(.044,.144),(.035,.129),(.016,.079),(.015,.041)],c,44)
                x0=u+.21;zc=t-.018
                recipient(m,x0,.845,zc,[(0,.041),(.012,.051),(.091,.057),(.146,.062),(.151,.054),(.143,.046),(.099,.045),(.032,.036),(.026,.012)],TERRE if u>0 else OLIVE,36)
                m.courbe([(x0+.055,.978,zc),(x0+.108,.981,zc),(x0+.123,.919,zc),(x0+.058,.887,zc)],.013,TERRE if u>0 else OLIVE,ÉMAIL,12)
        with m.repere(0,.847,0):panier_tresse(m,.27,.22,.11,0)
        # Keep central bread hero unchanged; small dishes distinguish a meal under way.
        m.taille_douce((0,.914,0),(.34,.035,.28),LIN,ÉTOFFE,coupe=.015)
        for k in range(3):
            u=-.75+.052*cos(k*2.1);t=-.35+.046*sin(k*2.1)
            m.boule((u,.885,t),(.040,.027,.039),("bf9955","885f3b","b99554")[k],FRUIT,18,8)
        for k in range(2):
            u=.75-.036+.053*k;t=.35+.021*sin(k)
            m.taille_douce((u,.884,t),(.087,.043,.115),"ad743b",PATE,coupe=.022)
            m.face([(u-.036,.907,t-.035),(u+.036,.907,t-.035),(u+.035,.907,t+.035),(u-.034,.907,t+.035)],"e5bd84",PATE)
        recipient(m,-.75,.863,.35,[(0,.045),(.020,.086),(.061,.108),(.070,.101),(.062,.092),(.026,.064),(.022,.02)],"ab8865",32)
        m.boule((-.75,.898,.35),(.060,.012,.057),"967951",PATE,22,10)
        linge_plie(m,-.50,.842,.10,.25,.26,LIN,2,.4)
        recipient(m,.52,.843,-.06,[(0,.061),(.035,.089),(.14,.099),(.22,.063),(.265,.065),(.270,.057),(.258,.048),(.21,.045),(.05,.035),(.028,.018)],"9c5945",40)
        m.courbe([(.578,1.075,-.06),(.656,1.058,-.06),(.662,.958,-.06),(.583,.925,-.06)],.017,"9c5945",ÉMAIL,12)
    serie_pain(d,x,y+.936,z,0,0)

def coussin(m,x,y,z,w,l,h,tone):
    # Sewn rectangular pillow instead of a round disc, softly deflected center and a thin seam.
    n,st=44,18
    def f(t,a):
        ct=cos(a);stt=sin(a);rk=sin(t)
        u=w*.5*(1 if ct>=0 else -1)*abs(ct)**.54*rk**.64
        v=l*.5*(1 if stt>=0 else -1)*abs(stt)**.54*rk**.64
        yy=y+h*.5*cos(t)*(1-.18*exp(-((u/(w*.24))**2+(v/(l*.30))**2)))
        return (x+u,yy+.009*sin(6*a)*rk,z+v)
    def fv(t,a):
        p=f(t,a);e=.0004;b=f(t,a+e);c=f(t,a-e);d=f(min(pi,t+e),a);q=f(max(0,t-e),a)
        u=tuple(b[i]-c[i] for i in range(3));v=tuple(d[i]-q[i] for i in range(3));N=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l2=sqrt(sum(v*v for v in N))
        return p,tuple(q/l2 for q in N) if l2>1e-10 else (0,1 if t<pi/2 else -1,0),(a/tau*1.6,t/pi*.65)
    rings=[[fv(pi*j/st,tau*k/n) for k in range(n)] for j in range(1,st)]
    def face(ps,ton):m.face([p[0] for p in ps],ton,ÉTOFFE,normales=[p[1] for p in ps],uv=[p[2] for p in ps])
    for k in range(n):j=(k+1)%n;top=fv(0,tau*(k+.5)/n);face([top,rings[0][j],rings[0][k]],melange(tone,1.01))
    for ii,(r,s) in enumerate(zip(rings,rings[1:])):
        ton=melange(tone,.89 if ii==st//2-2 else .98+.022*sin(ii))
        for k in range(n):j=(k+1)%n;face([r[k],r[j],s[j],s[k]],ton)
    for k in range(n):j=(k+1)%n;bot=fv(pi,tau*(k+.5)/n);face([bot,rings[-1][k],rings[-1][j]],melange(tone,.86))

def couverture(m,w,l,tone,v):
    N,M=38,40;half=(w-.07)*.5+.013
    z0=(-l*.17,-l*.055,-l*.085)[v];z1=(l-.07)*.5+.014
    def pt(i,j):
        u=-1+2*i/N;t=j/M
        x=u*half*(1-.008*sin(pi*t)*cos(v+t*6))
        z=z0+(z1-z0)*t+(.055*sin(u*1.8+v)+.025*cos(u*5+v))*(1-t)**3+.005*sin(u*8+v)*t
        env=sin(pi*i/N)**.65
        # A soft lump and genuine broad diagonal folds (no planar bedspread).
        lump=.035*exp(-((u-.24+.20*v)/.55)**2-((t-.53)/.29)**2)
        wave=.028*(.5+.5*sin(u*7.6+t*12+v))**2*env*sin(pi*t)**.65
        wrinkle=.013*sin(u*17-t*16+v)*env*sin(pi*t)**.6
        yy=max(.713,.728+lump+wave+wrinkle+.012*cos(u*4+t*6))
        return x,yy,z
    grid=[[pt(i,j) for i in range(N+1)]for j in range(M+1)]
    def tint(i,j):
        base=melange(tone,.89+.07*sin(i*.45+j*.28)+.024*cos(i*1.7-j*.9))
        if v==0 and (i in (2,3,N-3,N-4) or j in (2,3,M-3,M-4)):return couleur_mix(base,LIN,.38)
        if v==1 and ((i//5+j//6)%2==0):return couleur_mix(base,"e1cf9d",.30)
        if v==2 and j>=M-8:return couleur_mix(base,"e4b895",.28+.09*(j%3==0))
        return base
    for j in range(M):
        for i in range(N):
            ps=[grid[j][i],grid[j+1][i],grid[j+1][i+1],grid[j][i+1]]
            m.face(ps,mat=ÉTOFFE,tons=[tint(i,j),tint(i,j+1),tint(i+1,j+1),tint(i+1,j)],uv=[(a[0]/1.3,a[2]/1.3)for a in ps])
    # Round cloth drape, multiple actual folds descend over the exterior lip.
    for side,edge,sgn in (("foot",grid[-1],-1),("side",[r[-1]for r in grid],1),("side",[r[0]for r in grid],-1)):
        for k in range(len(edge)-1):
            a,b=edge[k:k+2]
            def ring(q,j,t):
                x,y,z=q;wave=.011*sin(j*.64+v*1.6);depth=.112+.035*sin(j*.39+v)
                if side=="foot":z+=(.008+wave*.4)*sin(pi*t)
                else:x+=(1 if x>0 else -1)*(.008+wave*.4)*sin(pi*t)
                return (x,y-depth*t,z),melange(tone,.94-.15*t+.025*sin(j*.64+v))
            for n in range(6):
                t=n/6;tt=(n+1)/6;r=[ring(a,k,t),ring(b,k+1,t),ring(b,k+1,tt),ring(a,k,tt)]
                ps=[q[0]for q in r];m.face(ps if sgn>0 else ps[::-1],mat=ÉTOFFE,tons=[q[1]for q in (r if sgn>0 else r[::-1])],uv=[(0,t*.13),(1/38,t*.13),(1/38,tt*.13),(0,tt*.13)])
    # Fold-over head edge physically follows waves; seam and returned flap, not planar border.
    m.courbe(grid[0],.014,couleur_mix(tone,LIN,.20),ÉTOFFE,10)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.15) if v==0 else (1.24,2.02)
    m=d.lot('CouchesLingeFournil','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04)
        m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.04)
        tone=(NUIT,OLIVE,TERRE)[v];couverture(m,w,l,tone,v)
        for u in (-w*.38,w*.38):
            m.taille_douce((u,.756,-l*.44),(.10,.50,.10),NOYER,BOIS,coupe=.022)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):coussin(m,u,.778,-l*.28,w*(.36 if v==0 else .70),.41,.148,LIN)
        if v==0:
            m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
            for u in (-w*.28,0,w*.28):m.face([(u-.045,.92,-l*.44+.046),(u,1.03,-l*.44+.046),(u+.045,.92,-l*.44+.046),(u,.82,-l*.44+.046)],LIN,BOIS)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
            m.taille_douce((0,.755,-l*.44),(w-.09,.09,.095),NOYER,BOIS,coupe=.018)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)


def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('PanneauxGerbesFournil','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        if y<H and v==0:
            for i in range(3):
                u=(i-1)*w*.21;m.poutre((u,-h*.30,.024),(u+.04,h*.24,.024),.014,OCRE,BOIS)
                for j in range(4):
                    yy=-h*.01+j*h*.061
                    for sign in (-1,1):m.face([(u+.025,yy,.03),(u+.025+sign*.055,yy+.04,.03),(u+.025+sign*.025,yy+.079,.03)],OCRE if j%2 else TERRE,ÉTOFFE)
        elif v==1:
            for ix in range(3):
                for iz in range(3):
                    u=(ix-1)*w*.22;t=(iz-1)*h*.24;r=.075
                    m.face([(u-r,t,.028),(u,t-r,.028),(u+r,t,.028),(u,t+r,.028)],OLIVE if (ix+iz)%2 else TERRE,ÉTOFFE)
        else:
            for k in range(3):
                u=(k-1)*w*.22
                m.courbe([(u,-h*.28,.027),(u+.035,0,.027),(u-.02,h*.24,.027)],.008,OLIVE,ÉTOFFE,8)
                for j in (0,1):
                    t=h*(j*.18-.05)
                    m.boule((u+.052,t,.029),(.047,.031,.009),TERRE if k%2 else OCRE,ÉTOFFE,14,7)
def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisFournilPatine','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else OLIVE if v==1 else TERRE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.052,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.10,.039,t-.09),(u+.10,.039,t-.09),(u,.039,t+.11)],LIN,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Fournil des trois croûtes, E00197",ANCHOR,NORMAL,ambiance="boutique",recul=2.18)
    d.plan.update(court="Fournil des trois croûtes",superpose=True,largeur_entree=1.16,largeur_sortie=1.10,portee=3.0,accueil=2.12,orientation_accueil=-1.42,
        axe=[[0,0],[0,-2.12],[0,-4.75]],eclairage={"fond":"dfd1bd","ambiant":"e6decb","energie":.43,"brume":"d6c6b0","densite":.0022,"lueur":.33})
    architecture(d)
    comptoir(d,5.86,-2.95,0,pi/2);etagere_pains(d,9.52,-3.42,0,pi/2,2.88,1);etagere_pains(d,8.48,-.98,0,pi,2.72,0)
    coffre(d,9.48,-6.18,0,pi/2,2.10,0);reserve(d,7.90,-8.80,0,0,2.62,0)
    four(d,-8.54,-4.42,0,-pi/2);table_petrin(d,-4.45,-3.20,0,0);reserve(d,-8.10,-8.78,0,0,2.52,1)
    etagere_pains(d,-7.83,-.98,0,pi,2.74,2);coffre(d,-4.55,-.96,0,pi,1.82,1)
    panneau(d,-4.0,2.22,-.30,pi,.95,.82,0);panneau(d,4.0,2.22,-.30,pi,.95,.82,1);coffre(d,3.98,-.84,0,pi,2.12,1)
    panneau(d,-10.28,2.08,-D/2,-pi/2,1.05,.82,2);panneau(d,10.28,2.08,-D/2,pi/2,1.05,.82,1)
    for i in (-1,1):panneau(d,i*W/6,2.18,-D+.33,0,1.06,.82,i+1)
    tapis(d,0,-2.48,0,2.65,3.13,0);tapis(d,4.35,-3.30,0,1.72,2.82,1)
    # Family and stock at intermediate level. Bed is separate from the baker's ledger table, and dry store is identifiable.
    lit(d,-7.2,-1.80,H,pi,0);chevet_personnel(d,-8.73,-3.04,H,-pi/2,0);coffre(d,-5.30,-.95,H,pi,1.52,2);repas(d,7.2,-2.0,H);banc(d,7.2,-.92,H,pi,2.28,0)
    banc(d,0,-.96,H,pi,2.35,2);reserve_habitee(d,-9.43,-5.20,H,-pi/2,2.58,0);coffre(d,9.42,-5.0,H,pi/2,2.23,1)
    panneau(d,-4.0,H+2.01,-.30,pi,.95,.82,2);panneau(d,4.0,H+2.01,-.30,pi,.95,.82,0);panneau(d,-10.28,H+2.01,-D/2,-pi/2,1.05,.82,1);panneau(d,10.28,H+2.01,-D/2,pi/2,1.05,.82,2)
    for i in (-1,1):panneau(d,i*W/6,H+1.91,-D+.33,0,1.06,.82,i+1)
    tapis(d,0,-2.1,H,2.57,2.50,2)
    lit(d,-7.2,-1.80,U,pi,1);chevet_personnel(d,-8.34,-3.04,U,-pi/2,1);coffre(d,-5.30,-.95,U,pi,1.52,0);lit(d,7.2,-1.80,U,pi,2);chevet_personnel(d,8.34,-3.04,U,pi/2,2);coffre(d,5.30,-.95,U,pi,1.52,2);banc(d,0,-.96,U,pi,2.35,1)
    reserve_habitee(d,-7.2,-8.92,U,0,2.56,1);coffre(d,0,-8.92,U,0,2.52,2);linge_range(d,7.2,-8.92,U,0,2.56,1);banc(d,-9.42,-7.38,U,-pi/2,2.22,1);banc(d,9.42,-7.38,U,pi/2,2.22,0)
    panneau(d,-4.0,U+2.01,-.30,pi,.95,.82,1);panneau(d,4.0,U+2.01,-.30,pi,.95,.82,2);panneau(d,-10.28,U+2.01,-D/2,-pi/2,1.05,.82,0);panneau(d,10.28,U+2.01,-D/2,pi/2,1.05,.82,1)
    for i in (-1,1):panneau(d,i*W/6,U+1.91,-D+.33,0,1.06,.82,i+1)
    tapis(d,0,-2.10,U,2.60,2.52,1);tapis(d,0,-7.13,U,3.50,.97,0)
    # Focused warm retail/furnace contrasts, cooler kitchen daylight from side windows; restful amber above.
    for x,z,p,t,r,e in [(0,-2.52,H,"f1e4ce",5.0,1.39),(5.10,-2.88,H,"ffdb9c",4.65,1.93),(8.2,-2.6,H,"f5dfb9",4.8,1.65),(-4.2,-3.4,H,"f0e2bd",4.8,1.67),(-7.3,-4.4,H,"e6e2d3",4.5,1.23),(-7.8,-7.5,H,"f5d6a5",4.45,1.42),(7.5,-7.5,H,"e6e9d8",4.5,1.34),
        (-7.25,-2,U,"f4e3ba",5.0,1.63),(0,-2,U,"e9e8d8",4.7,1.57),(7.25,-2.05,U,"f4ddb3",5.0,1.63),(-7.25,-6.5,U,"f4dfb5",4.6,1.44),(7.25,-6.5,U,"e9e9d8",4.6,1.45),
        (-7.25,-2.05,U+H2,"e8ead7",5.0,1.65),(0,-2,U+H2,"f4e1b9",4.8,1.58),(7.25,-2.05,U+H2,"f4ddb2",5.0,1.60),(-7.25,-7.65,U+H2,"f4e1b6",4.6,1.45),(0,-7.65,U+H2,"eee7c6",4.8,1.47),(7.25,-7.65,U+H2,"f4dbaf",4.6,1.44)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.10,0),("Comptoir",4.55,-2.95,0),("Claies",8.18,-3.42,0),("Pétrin",-2.67,-3.20,0),("Four",-6.57,-4.42,0),("Farines",-8.10,-7.50,0),("Pied de volée",-6.1,ZA,0),("Palier premier",6.2,ZA,H),("Galerie",6.2,ZB,H),("Parents",-5.62,-1.83,H),("Repas famille",5.40,-2.0,H),("Palier deux",-6.1,ZB,U),("Enfant",-5.60,-1.83,U),("Invité",5.60,-1.83,U),("Réserve haute",-7.2,-7.77,U),("Linge haut",7.2,-7.77,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.10,0,5.86,1.28,-2.95,74),("comptoir",4.55,-2.95,0,5.86,1.20,-2.95,74),("claies",8.18,-3.42,0,9.52,1.31,-3.42,73),("petrin",-2.67,-3.2,0,-4.45,1.15,-3.2,73),("four",-6.57,-4.42,0,-8.54,1.59,-4.42,74),("farines",-8.1,-7.50,0,-8.1,.71,-8.78,73),("montee",-6.1,ZA,0,0,2.05,ZA,73),
        ("palier",6.2,ZA,H,6.20,H+1.3,-3.4,73),("parents",-5.62,-1.83,H,-7.2,H+1.08,-1.8,73),("repas-famille",5.4,-2,H,7.2,H+1.04,-2.0,73),("montee2",6.2,ZB,H,0,H+1.69,ZB,75),
        ("enfant",-5.60,-1.83,U,-7.2,U+1.08,-1.8,73),("invite",5.60,-1.83,U,7.2,U+1.08,-1.8,73),("reserve-haute",-7.2,-7.77,U,-7.2,U+.7,-8.92,73),("linge-haut",7.2,-7.77,U,7.2,U+.7,-8.92,73),("sortie",0,-4.42,0,0,1.30,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    # Primary families each get a near field proof. These camera poses don't replace the walking stations.
    d.vue("detail-croute-caisse",(4.55,1.67,-2.95),(5.91,1.20,-2.96),44)
    d.vue("detail-croute-claie",(8.18,1.67,-3.42),(9.48,1.05,-3.42),44)
    d.vue("detail-comptoir-assemblage",(4.55,1.67,-2.95),(5.70,.48,-3.38),48)
    d.vue("detail-four-voussoirs",(-6.57,1.67,-4.42),(-7.46,1.68,-4.42),48)
    d.vue("detail-four-cavite",(-6.57,1.67,-4.42),(-7.88,1.18,-4.42),46)
    d.vue("detail-petrin-farine",(-2.67,1.67,-3.2),(-4.41,1.02,-3.20),49)
    d.vue("detail-farinier-coutures",(-8.1,1.67,-7.5),(-8.1,.60,-8.78),45)
    d.vue("detail-banc-tenons",(5.4,H+1.67,-0.92),(6.1,H+.48,-.92),46)
    d.vue("detail-literie-pli",(-5.62,H+1.67,-1.83),(-7.2,H+.78,-1.45),48)
    d.vue("detail-chevet-parents",(-5.62,H+1.67,-1.83),(-8.73,H+.85,-3.04),47)
    d.vue("detail-chevet-enfant",(-5.60,U+1.67,-1.83),(-8.34,U+.86,-3.04),46)
    d.vue("detail-chevet-invite",(5.60,U+1.67,-1.83),(8.34,U+.86,-3.04),46)
    d.plan["parcours"]=[[0,-2.10],[4.55,-2.95],[4.55,-5.57],[8.18,-5.57],[8.18,-3.42],[8.18,-5.57],[4.55,-5.57],[0,-5.57],[-2.67,-5.57],[-2.67,-3.20],[-2.67,-5.57],[-6.57,-5.57],[-6.57,-4.42],[-6.57,-7.50],[-8.1,-7.50],[-6.1,-7.50],[-6.1,ZA],[A,ZA,0],[B,ZA,H],[6.2,ZA,H],[6.2,ZB,H],[6.2,-4.12,H],[5.40,-4.12,H],[5.40,-2.0,H],[0,-1.83,H],[-5.62,-1.83,H],[0,-1.83,H],[5.40,-2.0,H],[5.40,-4.12,H],[6.2,-4.12,H],[6.2,ZB,H],[B,ZB,H],[A,ZB,U],[-6.1,ZB,U],[-6.1,-4.0,U],[-5.60,-1.83,U],[0,-1.83,U],[5.60,-1.83,U],[0,-1.83,U],[-5.60,-1.83,U],[-6.1,-4.0,U],[-6.1,ZB,U],[-6.1,-7.77,U],[-7.2,-7.77,U],[-6.1,-7.77,U],[7.2,-7.77,U],[-6.1,-7.77,U],[-6.1,ZB,U],[A,ZB,U],[B,ZB,H],[6.2,ZB,H],[6.2,ZA,H],[B,ZA,H],[A,ZA,0],[-6.1,ZA],[-6.1,-7.10],[0,-7.10],[0,-2.10]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00197");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
