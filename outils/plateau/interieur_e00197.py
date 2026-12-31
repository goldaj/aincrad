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
IVOIRE="e6dfc9";MAUVE="88644e";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b79259";FERNOIR="44413f";PIERRE="c7b49e"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("b49b87","baa58e","c5ae98","bd9d85","ac917d")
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




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-5.0;B=5.1;ZA=-8.40;ZB=-5.45;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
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

def teinte_croute(v,t,p,scar,noise):
    # Near the scoring the crumb is pale; the ridge is toasted. Vertex colour survives the shared native shader.
    if scar>.56:return melange("e6c187",.92+.10*noise)
    if scar>.22:return melange("88512f",.92+.11*noise)
    base=("b97b40","c98a42","bc884d")[v]
    k=(.75+.29*(cos(t)+1)/2)+.08*noise+.05*sin(3*p+v)
    return melange(base,k)

def pain(m,v):
    """Three original silhouettes; indent the scored crust itself rather than laying a dark ribbon on top."""
    rx,ry,rz=((.215,.127,.225),(.113,.079,.335),(.105,.066,.12))[v]
    n,st=48,24
    def surf(t,p):
        n0=sin(9*p+2*t+v)*sin(11*t+3*p);n1=.018*n0+.012*sin(5*p-4*t)
        x=rx*sin(t)*cos(p)*(1+n1);z=rz*sin(t)*sin(p)*(1+n1)
        top=max(0.,cos(t));val=0.
        offsets=((-0.085,.08),(-.21,-.07,.08,.21),(0.,))[v]
        for f in offsets:
            dx=z-(.62 if v==1 else -.30)*x-f
            val=max(val,exp(-((dx/(.012 if v==1 else .018))**2))*min(1.,top*2.7))
        y=ry*(1+cos(t))*(1+n1)-(.018 if v==1 else .022)*val
        normal=(x/(rx*rx),(y-ry)/(ry*ry),z/(rz*rz));mag=sqrt(sum(q*q for q in normal)) or 1
        return (x,max(.001,y),z),teinte_croute(v,t,p,val,n0),tuple(q/mag for q in normal),(p/tau*2.1,t/pi*1.6)
    rings=[[surf(pi*j/st,tau*i/n) for i in range(n)] for j in range(1,st)]
    top=surf(0.,0.);bot=surf(pi,0.)
    def face(ps):m.face([p[0] for p in ps],mat=PATE,tons=[p[1] for p in ps],normales=[p[2] for p in ps],uv=[p[3] for p in ps])
    for i in range(n):j=(i+1)%n;face([top,rings[0][j],rings[0][i]])
    for a,b in zip(rings,rings[1:]):
        for i in range(n):j=(i+1)%n;face([a[i],a[j],b[j],b[i]])
    for i in range(n):j=(i+1)%n;face([bot,rings[-1][i],rings[-1][j]])
    # Minute irregular flour flecks and grain impression on the broad crown. Geometry is bounded to the loaf surface.
    for i in range(15 if v==0 else 10):
        p=tau*(i*.61803398875%1);t=.38+.21*sin(i*2.73);w=.008+.002*(i%3)
        (x,y,z),_,_,_=surf(t,p)
        m.face([(x-w,y+.003,z-.004),(x+w,y+.003,z-.003),(x+.002,y+.005,z+.006)],melange(CRAIE,.83+.01*(i%4)),PATE)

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
        m.bloc((0,1.52,-.90),(1.60,1.25,.25),"554335",ROC)
        for k in (-1,1):
            m.bloc((k*1.05,1.56,0),(.66,1.35,1.94),"795941",BLOC)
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
        # Soot accumulated inside the reveal; nonuniform discrete shapes on dark interior, not floating.
        for i in range(12):
            u=.06+.48*sin(i*2.31);yy=1.82+.27*cos(i*2.02)
            yy=min(2.15,max(1.7,yy))
            m.face([(u-.04,yy-.08,-.766),(u+.06,yy-.04,-.766),(u+.03,yy+.08,-.766)],melange("554335",.72+.025*(i%5)),ROC)
        # Inert embers on the hearth, irregular wood chunks with endgrain cap.
        for i in range(5):
            u=(i-2)*.22;zz=-.43+.09*sin(i*1.83)
            m.fut((u-.078,1.035,zz-.19),(u+.091,1.09,zz+.16),.071,.060,"4f3829",BOIS,12)
            m.boule((u,1.039,zz+.18),(.05,.022,.035),"d27b38" if i%2 else "a04b2b",FEU,14,7)
        for i in range(8):
            u=(i-3.5)*.16;zz=.38+.025*cos(i*3.1)
            m.boule((u,1.018,zz),(.041,.012,.033),"8e745c",ROC,12,6)
        # Brass hanging oral tools, front sill and iron hook.
        m.taille_douce((0,.964,1.08),(1.48,.10,.21),"bea18a",GRÈS,coupe=.027)
        for u in (-1.20,1.20):
            m.fut((u,2.35,1.10),(u,2.35,1.23),.042,.042,FERNOIR,FER,16)
            m.boule((u,2.35,1.24),(.045,.044,.035),FERNOIR,FER,14,7)
    # Local warm focal light in the open hearth, no interaction or gameplay.
    d.lumiere((x-1.05*sin(a),1.42+y,z+1.05*cos(a)),"efad65",3.15,1.35,.24)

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
        # Local flour, tapered fragments and dust of different extents, vertex patina not a white square.
        for i in range(35):
            a2=tau*(i*.6180339%1);rr=.43*sqrt((i+.5)/35);u=-.55+rr*cos(a2);t=.09+rr*.66*sin(a2);r=.017+.028*(i%4)/3
            m.face([(u-r,.952,t-r*.6),(u+r,.952,t-r*.3),(u+r*.7,.953,t+r*.8),(u-r*.6,.952,t+r*.4)],melange(CRAIE,.68+.045*(i%6)),PATE)
        m.boule((-.49,1.035,.10),(.22,.086,.18),"dbc19a",PATE,28,12,nuance=.045)
        # Wooden rolling pin, turning shaft and rounded handles, beside the dough.
        m.fut((.20,1.03,.22),(.68,1.03,.22),.083,.080,melange(PIN,1.05),BOIS,24)
        for u,k in ((.09,-1),(.79,1)):
            m.fut((u-.11,1.03,.22),(u+.11,1.03,.22),.043,.044,NOYER,BOIS,18)
            m.boule((u+k*.105,1.03,.22),(.044,.045,.045),NOYER,BOIS,14,7)
        # Mixing bowl with an actual turned cavity.
        profil(m,.78,.953,-.28,[(0,.11),(.035,.18),(.08,.24),(.17,.26),(.20,.261)],"94674b",ÉMAIL,n=32)
        m.fut((.78,1.15,-.28),(.78,1.158,-.28),.261,.263,NOYER,ÉMAIL,32)
        m.boule((.78,1.157,-.28),(.174,.022,.174),"cdbb98",PATE,28,8)
        m.poutre((.87,1.17,-.28),(1.08,1.26,-.04),.024,NOYER,BOIS)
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
    # Stitched, bulging linen sack; faceted relief with longitudinal seam and sagging neck.
    profil(m,0,0,0,[(0,.16),(.055,.30),(.30,.34),(.51,.28),(.61,.15),(.66,.13),(.70,.17)],LIN if v==0 else "c8b18d",ÉTOFFE,n=28)
    m.courbe([(.04,.06,.295),(.05,.24,.335),(.04,.45,.297),(.02,.60,.153),(.02,.69,.171)],.013,NOYER,ÉTOFFE,8)
    for i in range(8):
        yy=.10+.055*i;zz=.34-.09*(i/7)**2;m.poutre((.024,yy,zz),(.075,yy+.018,zz),.007,CUIVRE,ÉTOFFE)
    m.courbe([(.144*cos(tau*i/28),.64,.144*sin(tau*i/28)) for i in range(29)],.011,NOYER,BOIS,8)
    m.face([(-.095,.688,.145),(.095,.688,.145),(.086,.598,.17),(-.085,.598,.17)],CRAIE,ÉTOFFE)
    m.bloc((0,.635,.174),(.11,.017,.006),NOYER,BOIS)

def reserve(d,x,z,y,a,w=2.63,v=0):
    m=d.lot('ReserveFarinierCaisseSacs','Mobilier')
    with place(d,m,x,z,y,w,.93,.97,a):
        # Wooden slat crate platform, two upright sacks plus folded empty cloth.
        for t in (-.38,.38):m.taille_douce((0,.07,t),(w,.14,.12),NOYER,BOIS,k=0,coupe=.022)
        for i in range(5):
            t=(i-2)*.18;m.taille_douce((0,.15,t),(w,.09,.16),melange(PIN,.94+.04*(i%3)),BOIS,k=0,coupe=.013)
        for i in (-1,1):
            with m.repere(i*w*.26,.196,.02,i*.17):fut_sac(m,0 if i<0 else 1)
        m.taille_douce((0,.25,.20),(.44,.108,.37),TERRE,ÉTOFFE,coupe=.042)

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
        elif v==1:
            m.fut((-.31,1.007,0),(-.31,1.18,0),.09,.13,TERRE,ÉMAIL,18);m.bloc((.28,1.04,0),(.37,.08,.28),LIN,BOIS)
        else:
            m.bloc((-.27,1.05,0),(.33,.09,.24),LIN,BOIS);m.bloc((-.28,1.12,0),(.30,.06,.22),TERRE,BOIS)
            m.boule((.29,1.12,0),(.10,.12,.08),OLIVE,ÉMAIL,18,8)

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

def repas(d,x,z,y):
    m=d.lot('TableFamilleBoulangers','Mobilier')
    with place(d,m,x,z,y,2.65,1.20,.84,0):
        for u in (-1.05,1.05):
            m.taille_douce((u,.34,0),(.21,.68,1.05),NOYER,BOIS,coupe=.043);m.bloc((u,.21,.54),(.11,.07,.022),PIN,BOIS)
        for i in range(4):m.taille_douce((0,.77,(i-1.5)*.298),(2.65,.14,.292),melange(PIN,.96+.03*(i%3)),BOIS,k=0,coupe=.015)
        for u in (-.75,.75):
            for t in (-.35,.35):
                m.fut((u,.844,t),(u,.88,t),.14,.15,LIN,ÉMAIL,18);m.fut((u+.22,.847,t),(u+.22,.99,t),.057,.06,TERRE,ÉMAIL,16)
        with m.repere(0,.847,0):panier_tresse(m,.27,.22,.11,0)
    serie_pain(d,x,y+.91,z,0,0)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.15) if v==0 else (1.24,2.02)
    m=d.lot('CouchesLingeFournil','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.13,.46,.14),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.48,0),(w,.17,l),PIN,BOIS,coupe=.04)
        # Subtle seams across a thick mattress, raised folds in the wool blanket.
        m.taille_douce((0,.63,0),(w-.07,.15,l-.07),LIN,ÉTOFFE,coupe=.04)
        tone=(NUIT,OLIVE,TERRE)[v]
        m.taille_douce((0,.72,l*.18),(w-.14,.07,l*.65),tone,ÉTOFFE,coupe=.028)
        for k in range(5):
            t=l*.05+l*.11*k
            m.courbe([(-w*.41,.75,t),(-w*.24,.767,t+.016),(0,.755,t-.015),(w*.24,.762,t+.013),(w*.41,.75,t)],.012,melange(tone,.92+.04*(k%3)),ÉTOFFE,8)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.22),LIN,ÉTOFFE,22,10)
        if v==0:
            m.taille_douce((0,.94,-l*.44),(w-.06,.36,.086),NOYER,BOIS,coupe=.05)
            for u in (-w*.28,0,w*.28):m.face([(u-.045,.92,-l*.44+.046),(u,1.03,-l*.44+.046),(u+.045,.92,-l*.44+.046),(u,.82,-l*.44+.046)],LIN,BOIS)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.9,-l*.44),(.15,.31+.08*(i in(1,2)),.08),NOYER,BOIS,coupe=.025)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.06,.25,.082),NOYER,BOIS,coupe=.028);m.poutre((-w*.41,1.0,-l*.44),(w*.41,1.0,-l*.44),.07,PIN,BOIS)

def panneau(d,x,y,z,a,w,h,v):
    m=d.lot('PanneauxGerbesFournil','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.027);m.bloc((0,0,.007),(w-.08,h-.08,.02),LIN,ÉTOFFE)
        for i in range(3):
            u=(i-1)*w*.21;m.poutre((u,-h*.30,.024),(u+.04,h*.24,.024),.014,OCRE,BOIS)
            for j in range(4):
                yy=-h*.01+j*h*.061
                for sign in (-1,1):m.face([(u+.025,yy,.03),(u+.025+sign*.055,yy+.04,.03),(u+.025+sign*.025,yy+.079,.03)],OCRE if (j+v)%2 else TERRE,ÉTOFFE)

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
    panneau(d,-4.0,2.22,-.30,pi,.95,.82,0);panneau(d,4.0,2.22,-.30,pi,.95,.82,1)
    panneau(d,-10.28,2.08,-D/2,-pi/2,1.05,.82,2);panneau(d,10.28,2.08,-D/2,pi/2,1.05,.82,1)
    for i in (-1,1):panneau(d,i*W/6,2.18,-D+.33,0,1.06,.82,i+1)
    tapis(d,0,-2.48,0,2.65,3.13,0);tapis(d,4.35,-3.30,0,1.72,2.82,1)
    # Family and stock at intermediate level. Bed is separate from the baker's ledger table, and dry store is identifiable.
    lit(d,-7.2,-1.80,H,pi,0);coffre(d,-5.30,-.95,H,pi,1.52,2);repas(d,7.2,-2.0,H);banc(d,7.2,-.92,H,pi,2.28,0)
    banc(d,0,-.96,H,pi,2.35,2);reserve(d,-9.43,-5.20,H,-pi/2,2.58,1);coffre(d,9.42,-5.0,H,pi/2,2.23,1)
    panneau(d,-4.0,H+2.01,-.30,pi,.95,.82,2);panneau(d,4.0,H+2.01,-.30,pi,.95,.82,0);panneau(d,-10.28,H+2.01,-D/2,-pi/2,1.05,.82,1);panneau(d,10.28,H+2.01,-D/2,pi/2,1.05,.82,2)
    for i in (-1,1):panneau(d,i*W/6,H+1.91,-D+.33,0,1.06,.82,i+1)
    tapis(d,0,-2.1,H,2.57,2.50,2)
    lit(d,-7.2,-1.80,U,pi,1);coffre(d,-5.30,-.95,U,pi,1.52,0);lit(d,7.2,-1.80,U,pi,2);coffre(d,5.30,-.95,U,pi,1.52,2);banc(d,0,-.96,U,pi,2.35,1)
    reserve(d,-7.2,-8.92,U,0,2.56,0);coffre(d,0,-8.92,U,0,2.52,2);reserve(d,7.2,-8.92,U,0,2.56,1);banc(d,-9.42,-7.38,U,-pi/2,2.22,1);banc(d,9.42,-7.38,U,pi/2,2.22,0)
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
    d.vue("detail-croute-caisse",(4.62,1.56,-2.92),(5.91,1.20,-2.96),44)
    d.vue("detail-croute-claie",(8.13,1.34,-3.4),(9.48,1.05,-3.42),44)
    d.vue("detail-comptoir-assemblage",(4.48,1.20,-3.65),(5.70,.48,-3.38),48)
    d.vue("detail-four-voussoirs",(-6.48,1.58,-4.15),(-7.46,1.68,-4.42),48)
    d.vue("detail-four-cavite",(-6.45,1.20,-4.72),(-7.88,1.18,-4.42),46)
    d.vue("detail-petrin-farine",(-2.77,1.50,-3.31),(-4.41,1.02,-3.20),49)
    d.vue("detail-farinier-coutures",(-8.1,1.17,-7.45),(-8.1,.60,-8.78),45)
    d.vue("detail-banc-tenons",(5.15,H+1.12,-.92),(6.1,H+.48,-.92),46)
    d.vue("detail-literie-pli",(-5.65,H+1.35,-1.72),(-7.2,H+.78,-1.45),48)
    d.plan["parcours"]=[[0,-2.10],[4.55,-2.95],[4.55,-5.57],[8.18,-5.57],[8.18,-3.42],[8.18,-5.57],[4.55,-5.57],[0,-5.57],[-2.67,-5.57],[-2.67,-3.20],[-2.67,-5.57],[-6.57,-5.57],[-6.57,-4.42],[-6.57,-7.50],[-8.1,-7.50],[-6.1,-7.50],[-6.1,ZA],[A,ZA,0],[B,ZA,H],[6.2,ZA,H],[6.2,ZB,H],[6.2,-4.12,H],[5.40,-4.12,H],[5.40,-2.0,H],[0,-1.83,H],[-5.62,-1.83,H],[0,-1.83,H],[5.40,-2.0,H],[5.40,-4.12,H],[6.2,-4.12,H],[6.2,ZB,H],[B,ZB,H],[A,ZB,U],[-6.1,ZB,U],[-6.1,-4.0,U],[-5.60,-1.83,U],[0,-1.83,U],[5.60,-1.83,U],[0,-1.83,U],[-5.60,-1.83,U],[-6.1,-4.0,U],[-6.1,ZB,U],[-6.1,-7.77,U],[-7.2,-7.77,U],[-6.1,-7.77,U],[7.2,-7.77,U],[-6.1,-7.77,U],[-6.1,ZB,U],[A,ZB,U],[B,ZB,H],[6.2,ZB,H],[6.2,ZA,H],[B,ZA,H],[A,ZA,0],[-6.1,ZA],[-6.1,-7.10],[0,-7.10],[0,-2.10]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00197");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
