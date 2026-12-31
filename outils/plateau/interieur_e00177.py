"""E00177 Maison des anciens compagnons -- capes et souvenirs, sans accessoires offensifs."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,exp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from maillage import BOIS,GRÈS,LAITON,FER,ÉTOFFE,ÉMAIL,ROC,VITRE,melange
KEY='e00177';ID=100177;SCENE='E00177';NOM='Maison des anciens compagnons'
W,D=22.094223093,8.059586366;H,H2=3.678320300,3.185624098;U=H+H2
ANCHOR=(3325.791337738,1277.822727661);NORMAL=(.320447651,-.947266226)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
A,B,ZA,ZB,E=-5.0,5.0,-6.66,-3.91,.86
INDIGO='43536b';ROUGE='884c4a';OLIVE='788069';LIN='dfcfb5';IV='e2d9c4';NOYER='634835';PIN='bf986a';OR='b69a62';FERNOIR='45413d';CUIR='936e53';SABLE='c5b39a';TONS=(INDIGO,ROUGE,OLIVE)
PLANCHES=('b79776','b69474','c3a383','b5a086','c5b293');DALLES=('c0b29e','b3a897','c7bca9','bbaea0')
class Maison(Interieur):
    def verifier(self):
        assert self.plan['id']==ID
        self.plan['id']=1099
        try:super().verifier()
        finally:self.plan['id']=ID

def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,'vue',ton,ep);m.bloc((0,0,-.049),(w,h,.019),'ecd5a2',VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!='journu':return super().poser(d,origine,a,ep)
        d.serie('Croisee'+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/3.591;u=-span*((i+.5)/nb-.5)
    w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426);typ='clos' if (i+11*4+cote*5+n*3)%11==3 else 'journu'
    if n==0 and cote==2 and typ!='clos':typ='jour'
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",INDIGO if n==0 else NOYER)

def tremie(d,y,x0,x1,z0,z1):
    for a,b,c,z in ((X0,X1,z1,Z0),(X0,x0,z0,z1),(x1,X1,z0,z1),(X0,X1,Z1,z0)):sol(d,a,b,c,z,y=y,teintes=PLANCHES)
    m=d.lot('BalustresCompagnons','Charpente')
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)

def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H,U)):
        ht=H if n==0 else H2
        for c in range(4):
            span=W if c%2==0 else D;nb=(5,2,4,2)[c]
            baies=[fenetre(n,c,i,span,nb) for i in range(nb) if not(c==0 and n==0 and i==2)]
            if c==0 and n==0:baies.append(huis(0,3.000777896,2.808675651,ferme=True,modele='Compagnons',couleur=INDIGO))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IV if n==0 else LIN,bois=INDIGO if n==0 else NOYER,lambris=.98 if n==0 else .76,ep=.19)
    sol(d,X0,-3.0,Z1,Z0,teintes=PLANCHES);sol(d,-3.0,3.0,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.49,.47));sol(d,3.0,X1,Z1,Z0,teintes=PLANCHES)
    tremie(d,H,A,B,ZA-E,ZA+E);escalier(d,A,B,ZA,1.52,H,n=20,ouvert=False,retour=None,couleur=INDIGO)
    tremie(d,U,A,B,ZB-E,ZB+E);escalier(d,B,A,ZB,1.52,U,bas=H,n=18,ouvert=False,retour=None,couleur=ROUGE)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.91,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.75,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.66,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):mur(d,xw,-1.62,2.91,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NOYER,lambris=.67,baies=[huis(.02,1.65,2.24,modele=f'CompagnonsAlcove{int(y>H)}{int(xw>0)}')])
    m=d.lot('EmblemesCompagnonsVollee','Ornement')
    for x,z,y,hh,a0,b0 in [(A+1.6,ZA+.858,0,H,A,B),(A+3.45,ZA+.858,0,H,A,B),(A+5.25,ZA+.858,0,H,A,B),(A+7.0,ZA+.858,0,H,A,B),(B-2.55,ZB+.858,H,H2,B,A),(B-3.45,ZB+.858,H,H2,B,A),(B-5.3,ZB+.858,H,H2,B,A),(B-7.5,ZB+.858,H,H2,B,A)]:
        yy=y+.21+hh*abs(x-a0)/(B-A)*.31
        with m.repere(x,yy,z):
            m.taille_douce((0,0,.012),(.67,.35,.035),INDIGO,BOIS,coupe=.019)
            for i in (-1,1):m.poutre((i*.17,-.08,.034),(0,.08,.034),.011,OR,LAITON)

# --- Textile geometry independent of existing rack models ---
def stoff(m,grid,tone,mat=ÉTOFFE):
    # Smooth normal from adjacent grid tangents; UV per local metre, cloth folds genuine geometry.
    nr,nc=len(grid),len(grid[0])
    def vtx(i,j):
        p=grid[i][j];a=grid[i][min(nc-1,j+1)];b=grid[i][max(0,j-1)];c=grid[min(nr-1,i+1)][j];d=grid[max(0,i-1)][j]
        u=tuple(a[k]-b[k] for k in range(3));v=tuple(c[k]-d[k] for k in range(3));N=(v[1]*u[2]-v[2]*u[1],v[2]*u[0]-v[0]*u[2],v[0]*u[1]-v[1]*u[0]);l=sqrt(sum(q*q for q in N)) or 1
        return p,tuple(q/l for q in N),(j/(nc-1),i/(nr-1))
    for i in range(nr-1):
        for j in range(nc-1):
            ps=[vtx(i,j),vtx(i+1,j),vtx(i+1,j+1),vtx(i,j+1)];col=melange(tone,.92+.058*sin(i*.62+j*.51))
            m.face([p[0] for p in ps],col,mat,normales=[p[1] for p in ps],uv=[p[2] for p in ps])
    return grid

def cape(m,v):
    """Three-dimensional travelling cloak on shaped wooden hanger, with open lapels."""
    tone=TONS[v];N,M=48,38;length=1.43 if v==0 else 1.23;neck=1.89 if v==0 else 1.83
    def point_cape(i,j,inside=False):
        t=i/M;edge=.30+(.65 if v==0 else .88)*t**.8
        a=edge+(tau-2*edge)*j/N
        shoulder=min(1.,t/.19);shoulder=shoulder*shoulder*(3-2*shoulder)
        fall=max(0.,(t-.19)/.81)
        rx=.135+(.33-.135)*shoulder+(.24 if v==0 else .18)*fall
        rz=.115+.075*shoulder+.035*fall
        fold=(.012+.027*fall)*sin(a*7+.9*t+v)+.007*sin(a*13-2.9*t)
        r=(rx+fold,rz+fold*.75);depth=.011 if inside else 0.
        x=(r[0]-depth)*sin(a);z=(r[1]-depth)*cos(a)+.045*t
        y=neck-length*t+.035*cos(a+t)*fall+.025*sin(4*a+v)*fall**3
        if v==2:y+=.055*sin(a)*fall # asymmetrical shorter travel cloak
        return x,y,z
    g=[[point_cape(i,j) for j in range(N+1)]for i in range(M+1)]
    b=[[point_cape(i,j,True) for j in range(N+1)]for i in range(M+1)]
    stoff(m,g,tone);stoff(m,[r[::-1]for r in b],melange(tone,.76))
    # Bound curved lapels and hem with a continuous turned edge, not flat side bars.
    for i in range(M):
        for j in (0,N):
            a,c=g[i][j],g[i+1][j];d,e=b[i+1][j],b[i][j]
            m.face([a,c,d,e],melange(tone,.70),ÉTOFFE,uv=[(0,i/M),(.02,i/M),(.02,(i+1)/M),(0,(i+1)/M)])
    for i in (0,M):
        for j in range(N):
            a,c=g[i][j],g[i][j+1];d,e=b[i][j+1],b[i][j]
            m.face([a,c,d,e],melange(tone,.79),ÉTOFFE,uv=[(j/N,0),((j+1)/N,0),((j+1)/N,.011),(j/N,.011)])
    for j in (0,N):
        m.courbe([g[i][j] for i in range(M+1)],.007,LIN if v==0 else melange(tone,.68),ÉTOFFE,9)
    m.courbe(g[-1],.008,melange(tone,.77),ÉTOFFE,8)
    # Collar lapel folded inward at neck, two brooches and joined cord.
    for side,j in ((-1,N),(1,0)):
        a0=g[0][j];a1=g[5][j]
        m.courbe([a0,(side*.102,neck-.045,.147),a1],.017,melange(tone,.72),ÉTOFFE,12)
        x,y,z=g[3][j];m.boule((x,y,z+.016),(.025,.025,.013),OR,LAITON,20,10)
    p0,p1=g[3][N],g[3][0]
    m.courbe([p0,((p0[0]+p1[0])*.5,min(p0[1],p1[1])-.045,max(p0[2],p1[2])+.025),p1],.009,OR,LAITON,10)
    if v==2:
        # Distinct hollow hood: oval face opening, curved cranial canopy and back tip.
        # It rises naturally from shoulder collar and does not use a rectangular fabric panel.
        N2,M2=44,22;cy=1.82
        def hpt(i,k,inner=False):
            t=i/M2;a=-pi/4+1.5*pi*k/N2;r=cos(pi*.5*t)
            x=(.175-.011*inner)*r*cos(a)*(1+.12*sin(pi*t))
            y=cy+(.19-.011*inner)*r*sin(a)+.015*sin(pi*t)
            z=.166-.365*sin(pi*.5*t)+(.009 if inner else 0.)-.014*max(0.,sin(a))*r
            return x,y,z
        outer=[[hpt(i,k)for k in range(N2+1)]for i in range(M2)]
        inner=[[hpt(i,k,True)for k in range(N2+1)]for i in range(M2)]
        stoff(m,outer,tone);stoff(m,[r[::-1]for r in inner],melange(tone,.70))
        for k in range(N2):
            j=k+1
            q=[outer[0][k],outer[0][j],inner[0][j],inner[0][k]]
            m.face(q,melange(tone,.78),ÉTOFFE,uv=[(k/N2,0),(j/N2,0),(j/N2,.012),(k/N2,.012)])
            m.face([outer[-1][k],outer[-1][j],hpt(M2,k)],tone,ÉTOFFE)
            m.face([inner[-1][j],inner[-1][k],hpt(M2,k,True)],melange(tone,.7),ÉTOFFE)
        # The neck stays open underneath, like an actual hood on a cloak, unlike a closed sphere.
        for i in range(M2-1):
            for k in (0,N2):
                q=[outer[i][k],outer[i+1][k],inner[i+1][k],inner[i][k]]
                m.face(q,melange(tone,.72),ÉTOFFE,uv=[(0,i/M2),(.01,i/M2),(.01,(i+1)/M2),(0,(i+1)/M2)])
        m.courbe(outer[0],.011,melange(tone,.72),ÉTOFFE,10)

def anneaux_veste():
    n=40;ys=(.78,.85,1.0,1.16,1.34,1.49,1.62,1.70,1.78);rx=(.26,.28,.255,.24,.28,.32,.33,.23,.15);rz=(.17,.18,.16,.17,.19,.19,.17,.135,.12)
    rings=[]
    for k,y in enumerate(ys):
        row=[]
        for i in range(n+1):
            a=tau*i/n;x=rx[k]*cos(a);z=rz[k]*sin(a);x+=.007*sin(a*7+k*.6);z+=.006*sin(a*9-k*.47)
            row.append((x,y+.006*sin(a*5),z))
        rings.append(row)
    return rings

def avant_veste(rings,x,y):
    # Project onto the real faceted ring surface, not a constant-Z approximation.
    # The jacket body uses explicit triangles matching this projection; no ambiguity of quad diagonal.
    solutions=[]
    for j in range(len(rings)-1):
        for i in range(len(rings[j])-1):
            a,b,c,d=rings[j][i],rings[j+1][i],rings[j+1][i+1],rings[j][i+1]
            for p,q,r in ((a,b,c),(a,c,d)):
                if max(p[2],q[2],r[2])<0:continue
                dx1,dy1=q[0]-p[0],q[1]-p[1];dx2,dy2=r[0]-p[0],r[1]-p[1]
                det=dx1*dy2-dy1*dx2
                if abs(det)<1e-12:continue
                w1=((x-p[0])*dy2-(y-p[1])*dx2)/det;w2=(dx1*(y-p[1])-dy1*(x-p[0]))/det
                if w1>=-1e-8 and w2>=-1e-8 and w1+w2<=1+1e-8:solutions.append(p[2]+w1*(q[2]-p[2])+w2*(r[2]-p[2]))
    if not solutions:raise ValueError(('couture hors du torse',x,y))
    return max(solutions)

def peau_veste(m,rings,tone):
    # Explicit body triangles so seam projection matches exported facet exactly.
    nr,nc=len(rings),len(rings[0])
    def vertex(i,j):
        p=rings[i][j];a=rings[i][min(nc-1,j+1)];b=rings[i][max(0,j-1)];c=rings[min(nr-1,i+1)][j];d=rings[max(0,i-1)][j]
        u=tuple(a[k]-b[k]for k in range(3));v=tuple(c[k]-d[k]for k in range(3));N=(v[1]*u[2]-v[2]*u[1],v[2]*u[0]-v[0]*u[2],v[0]*u[1]-v[1]*u[0]);ll=sqrt(sum(q*q for q in N)) or 1
        return p,tuple(q/ll for q in N),(j/(nc-1),i/(nr-1))
    for i in range(nr-1):
        for j in range(nc-1):
            a,b,c,d=vertex(i,j),vertex(i+1,j),vertex(i+1,j+1),vertex(i,j+1)
            col=melange(tone,.92+.058*sin(i*.62+j*.51))
            for ps in ((a,b,c),(a,c,d)):
                m.face([p[0]for p in ps],col,ÉTOFFE,normales=[p[1]for p in ps],uv=[p[2]for p in ps])

def veste(m,v):
    """Tailored padded jacket: original body rings and sleeves, seams projected onto faceted skin."""
    tone=TONS[v];n=40;rings=anneaux_veste()
    peau_veste(m,rings,tone)
    for k in (0,len(rings)-1):
        outer=rings[k];inner=[(x*.82,y+.003*(1 if k==0 else -1),z*.82) for x,y,z in outer]
        for i in range(n):j=i+1;m.face([outer[i],outer[j],inner[j],inner[i]],melange(tone,.78),ÉTOFFE,uv=[(i/n,0),(j/n,0),(j/n,.03),(i/n,.03)])
    # All quilting lines are clipped clear of waist belt; small increments follow actual skin facet.
    def fil(points,largeur,color,offset):
        pp=[(x,y,avant_veste(rings,x,y)+offset)for x,y in points]
        m.courbe(pp,largeur,color,ÉTOFFE,10)
    for lower,upper in ((.81,.974),(1.082,1.65)):
        n0=round((upper-lower)/.016)
        fil([(0,lower+(upper-lower)*i/n0)for i in range(n0+1)],.009,melange(tone,.70),.005)
    for yy in (.89,1.18,1.33,1.48,1.62):
        z=avant_veste(rings,.01,yy)
        m.boule((.01,yy,z+.012),(.021,.021,.009),OR,LAITON,20,10)
    for side in (-1,1):
        for yy in (.89,1.18,1.325,1.47):
            # mirrored short seams, never crossing y 0.974–1.082 region.
            points=[(side*(.067+.126*i/14),yy-.024+.048*i/14)for i in range(15)]
            fil(points,.004,melange(tone,1.08),.0028)
        # Short draped sleeve ends extra rings, fabric cuffs with seams.
        profil(m,side*.33,1.19,0,[(0,.095),(.04,.12),(.19,.132),(.32,.125),(.42,.10)],melange(tone,.93),ÉTOFFE,n=32)
        m.fut((side*.33,1.205,0),(side*.33,1.24,0),.128,.128,melange(tone,.73),ÉTOFFE,32)
        m.taille_douce((side*.105,1.72,.091),(.13,.22,.07),melange(tone,.74),ÉTOFFE,coupe=.023)
    # Belt hugs interpolated actual ring, raised hardware on the front, no stitches across buckle.
    yy=1.028;r0,r1=rings[2],rings[3];t=(yy-1.0)/.16
    belt=[]
    for a,b in zip(r0,r1):
        x=a[0]+(b[0]-a[0])*t;z=a[2]+(b[2]-a[2])*t;l=sqrt(x*x+z*z)
        belt.append((x+.005*x/l,yy,z+.005*z/l))
    m.courbe(belt,.024,CUIR,BOIS,10)
    bz=max(avant_veste(rings,u,yy)for u in (-.055,0,.055))+.027
    for u in (-.057,.057):m.poutre((u,1.003,bz),(u,1.053,bz),.012,OR,LAITON)
    for yy in (1.003,1.053):m.poutre((-.052,yy,bz+.002),(.052,yy,bz+.002),.012,OR,LAITON)
    m.poutre((-.046,1.028,bz+.006),(.046,1.028,bz+.006),.008,FERNOIR,FER)

def mannequin(d,x,z,y,a,v):
    m=d.lot('SupportsTenuesCompagnons','Mobilier')
    with place(d,m,x,z,y,1.24,.82,1.98,a):
        m.taille_douce((0,.083,0),(.93,.165,.77),NOYER,BOIS,coupe=.046)
        if v==1:
            m.fut((0,.166,0),(0,1.95,0),.071,.058,PIN,BOIS,24)
            m.poutre((-.42,1.86,0),(.42,1.86,0),.074,NOYER,BOIS)
            for u in (-.39,.39):m.boule((u,1.86,0),(.053,.06,.052),OR,LAITON,24,12)
            m.boule((0,1.96,0),(.083,.067,.083),NOYER,BOIS,28,12)
        else:
            neck=1.89 if v==0 else 1.83
            m.fut((0,.166,0),(0,neck-.03,0),.071,.049,PIN,BOIS,24)
            if v==0:
                m.courbe([(-.195,neck-.20,0),(-.148,neck-.13,0),(-.068,neck-.05,0),(0,neck-.03,0),(.068,neck-.05,0),(.148,neck-.13,0),(.195,neck-.20,0)],.018,NOYER,BOIS,16)
                m.boule((0,1.925,0),(.067,.041,.067),NOYER,BOIS,24,12)
            else:
                m.courbe([(-.20,1.59,0),(-.12,1.64,0),(0,1.66,0),(.12,1.64,0),(.20,1.59,0)],.020,NOYER,BOIS,14)
                # Faceless carved head form sits inside the hollow hood.
                m.boule((0,1.79,.070),(.082,.095,.044),NOYER,BOIS,28,12)
    d.serie('TenueCompagnon'+str(v),(x-.035*sin(a) if v!=1 else x,y,z+.035*cos(a) if v!=1 else z),a,cape if v!=1 else veste,v)

def besace(m,v):
    tone=CUIR if v==0 else OLIVE;N=44
    dims=((.010,.15,.076),(.037,.212,.108),(.10,.233,.119),(.20,.236,.127),(.30,.225,.116),(.36,.202,.095),(.397,.165,.075))
    rs=[]
    for k,(y,rx,rz) in enumerate(dims):
        row=[]
        for i in range(N+1):
            a=tau*i/N;c,si=cos(a),sin(a);r=1+.018*sin(5*a+k*.7)
            row.append((rx*(1 if c>=0 else -1)*abs(c)**.63*r,y,rz*(1 if si>=0 else -1)*abs(si)**.65*r))
        rs.append(row)
    stoff(m,rs,tone);m.face(rs[0][:-1],melange(tone,.70),ÉTOFFE);m.face(rs[-1][:-1][::-1],melange(tone,.80),ÉTOFFE)
    # side seam, shoulder strap anchors, leather flap curved over top/front.
    for k in (0,N//2):
        m.courbe([row[k] for row in rs],.006,melange(tone,.62),ÉTOFFE,10)
    grid=[]
    for i in range(23):
        t=i/22;row=[]
        for j in range(29):
            u=-1+2*j/28;w=.177+.034*sin(pi*t)
            x=u*w;y=.396-.184*t-.025*u*u*t
            z=.077+.061*sin(t*pi/2)*sqrt(max(0.,1-u*u*.52))+.008
            row.append((x,y,z))
        grid.append(row)
    stoff(m,grid,melange(tone,.79))
    m.courbe(grid[-1],.006,LIN,ÉTOFFE,10)
    for k in (0,28):m.courbe([r[k]for r in grid],.005,melange(tone,.64),ÉTOFFE,9)
    for s in (-1,1):
        for i in range(7):
            y=.078+.039*i;m.poutre((s*.178,y,.113),(s*.195,y+.014,.119),.004,LIN,ÉTOFFE)
        m.taille_douce((s*.12,.180,.144),(.035,.145,.016),melange(tone,.63),ÉTOFFE,coupe=.008)
        for t in (-1,1):m.poutre((s*.12+t*.020,.162,.157),(s*.12+t*.020,.209,.157),.008,OR,LAITON)
        for yy in (.162,.209):m.poutre((s*.12-.020,yy,.157),(s*.12+.020,yy,.157),.008,OR,LAITON)
        m.boule((s*.12,.185,.161),(.006,.006,.003),FERNOIR,FER,10,5)
    m.courbe([(-.18,.37,0),(-.17,.48,-.012),(-.10,.55,.009),(.07,.55,.012),(.18,.47,0),(.19,.37,0)],.016,CUIR,BOIS,14)

def bottes(m,v):
    # Pair of individually skewed boot lasts, modeled curved toe and genuine hollow collar.
    n=48
    for side in (-1,1):
        u=side*.15;z0=.018*side
        def foot_ring(y,rx,rz,zc):
            q=[]
            for i in range(n+1):
                a=tau*i/n;c,si=cos(a),sin(a)
                x=rx*(1 if c>=0 else -1)*abs(c)**.72*(1+.07*max(0,si)*side)
                z=rz*si+zc
                q.append((u+x+.012*si*side,y,z0+z))
            return q
        sole=[foot_ring(y,rx,rz,zc)for y,rx,rz,zc in ((.006,.095,.208,.045),(.025,.114,.228,.045),(.064,.112,.226,.045),(.073,.10,.215,.045))]
        stoff(m,sole,FERNOIR,BOIS);m.face(sole[0][:-1],FERNOIR,BOIS);m.face(sole[-1][:-1][::-1],FERNOIR,BOIS)
        foot=[foot_ring(y,rx,rz,zc)for y,rx,rz,zc in ((.073,.099,.211,.045),(.091,.109,.213,.046),(.132,.108,.190,.034),(.172,.093,.149,.0),(.22,.071,.089,-.06))]
        stoff(m,foot,melange(CUIR,.93));m.face(foot[-1][:-1][::-1],CUIR,ÉTOFFE)
        # Shaft taper and folded collar; inner lining modeled below open cuff.
        def sr(yy,rx,rz):
            return [(u+rx*cos(tau*i/n),yy,z0-.079+rz*sin(tau*i/n))for i in range(n+1)]
        rows=[sr(yy,rx,rz)for yy,rx,rz in ((.136,.097,.097),(.22,.102,.101),(.35,.099,.102),(.48,.111,.111),(.557,.117,.117),(.567,.106,.106),(.548,.096,.096),(.44,.091,.092))]
        stoff(m,rows,melange(CUIR,.86+.05*v));m.face(rows[-1][:-1][::-1],melange(CUIR,.48),ÉTOFFE)
        m.courbe(rows[3],.005,melange(CUIR,.70),ÉTOFFE,8);m.courbe(rows[5],.006,melange(CUIR,.66),ÉTOFFE,8)
        for k in range(4):
            yy=.236+k*.055;z=z0+.015
            for sign in (-1,1):
                m.boule((u+sign*.041,yy,z),(.009,.009,.005),OR,LAITON,12,6)
            m.courbe([(u-.039,yy,z+.005),(u,yy+.018,z+.013),(u+.039,yy+.032,z+.005)],.004,LIN,ÉTOFFE,8)
            m.courbe([(u+.039,yy,z+.005),(u,yy+.018,z+.015),(u-.039,yy+.032,z+.005)],.004,LIN,ÉTOFFE,8)

def etagere(d,x,z,y,a,w=2.58,v=0):
    m=d.lot('RayonCompagnonsBesaces','Mobilier')
    with place(d,m,x,z,y,w,.84,1.74,a):
        for u in (-w*.45,w*.45):
            for t in (-.32,.32):m.taille_douce((u,.83,t),(.14,1.66,.14),NOYER,BOIS,coupe=.027)
        for yy in (.23,.91,1.60):
            for t in (-.27,0,.27):m.taille_douce((0,yy,t),(w-.04,.08,.259),PIN,BOIS,coupe=.017,k=0)
        for u in (-w*.45,w*.45):m.poutre((u,.28,-.31),(u,1.52,.31),.057,NOYER,BOIS)
    for k,yy in enumerate((.272,.952)):
        for j in (-1,1):
            u=j*w*.24;xx=x+u*cos(a);zz=z+u*sin(a);variant=(j+k+v)%2
            d.serie('CompagnonBesace'+str(variant) if k else 'CompagnonBottes'+str(variant),(xx,y+yy,zz),a+.07*j,besace if k else bottes,variant)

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

def table_entraide(d,x,z,y):
    m=d.lot('TableEntraideCompagnons','Mobilier')
    with place(d,m,x,z,y,2.88,1.30,1.0,0):
        for u in (-1.22,1.22):
            for t in (-.49,.49):
                profil(m,u,0,t,[(0,.092),(.09,.083),(.20,.086),(.32,.048),(.62,.061),(.72,.087)],NOYER,BOIS,n=20)
                for yy in (.17,.62):m.taille_douce((u,yy,t),(.19,.035,.19),PIN,BOIS,coupe=.01)
            m.poutre((u,.20,-.48),(u,.64,.48),.075,PIN,BOIS)
        for t in (-.53,.53):m.taille_douce((0,.73,t),(2.65,.17,.12),NOYER,BOIS,coupe=.025)
        for t in (-.51,-.255,0,.255,.51):m.taille_douce((0,.91,t),(2.88,.14,.249),melange(PIN,.93+.07*sin(8*t)),BOIS,k=0,coupe=.016)
        # Hand-drawn fictive route map, no existing geography, cloth liner between notebook and traveller mug.
        m.taille_douce((0,.993,.05),(1.32,.031,.84),LIN,ÉTOFFE,coupe=.026)
        for i in range(6):
            zz=-.25+i*.12
            m.poutre((-.54,1.011,zz),(.53,1.011,zz+.023*sin(i)),.006,melange(CUIR,.73),BOIS)
        points=[(-.54,1.014,-.29),(-.32,1.014,-.12),(-.03,1.014,-.19),(.17,1.014,.09),(.45,1.014,.21)]
        m.courbe(points,.012,ROUGE,ÉTOFFE,8)
        for u,yy,z0 in points[::2]:m.boule((u,1.020,z0),(.026,.008,.026),OR,LAITON,20,8)
        for i,u in enumerate((-1.02,1.02)):
            tone=(CUIR,OLIVE)[i]
            recipient(m,u,.982,.12,[(0,.047),(.017,.065),(.14,.080),(.16,.075),(.15,.061),(.04,.04),(.028,.009)],tone,ÉMAIL,40)
            ss=-1 if i==0 else 1
            m.courbe([(u+ss*.068,1.026,.12),(u+ss*.131,1.035,.12),(u+ss*.136,1.103,.12),(u+ss*.070,1.123,.12)],.015,tone,ÉMAIL,14)
        # Useful meeting token: small portable compass alongside fictive map, not covering its route.
        m.fut((-.91,.983,-.31),(-.91,1.016,-.31),.125,.125,OR,LAITON,48)
        m.fut((-.91,1.017,-.31),(-.91,1.024,-.31),.105,.105,LIN,ÉMAIL,44)
        for k in range(8):
            phi=tau*k/8
            m.poutre((-.91+.076*cos(phi),1.028,-.31+.076*sin(phi)),(-.91+.097*cos(phi),1.028,-.31+.097*sin(phi)),.004,NOYER,BOIS)
        m.face([(-.94,1.031,-.31),(-.91,1.031,-.38),(-.882,1.031,-.31)],ROUGE,ÉMAIL)
        m.face([(-.94,1.032,-.31),(-.882,1.032,-.31),(-.91,1.032,-.245)],INDIGO,ÉMAIL)
        m.boule((-.91,1.036,-.31),(.012,.008,.012),OR,LAITON,20,8)
        m.taille_douce((.84,.998,-.33),(.37,.036,.25),ROUGE,BOIS,coupe=.019)
        m.taille_douce((.84,1.026,-.33),(.34,.020,.23),LIN,ÉTOFFE,coupe=.007)
        for i in range(4):m.poutre((.72,1.038,-.40+.04*i),(.94-.025*(i%2),1.038,-.40+.04*i),.005,CUIR,BOIS)

def banc(d,x,z,y,a,w=2.3,v=0):
    m=d.lot('BancsCompagnonsPatis','Mobilier')
    with place(d,m,x,z,y,w,.67,.95,a):
        for u in (-w*.42,w*.42):
            m.taille_douce((u,.23,0),(.18,.46,.56),NOYER,BOIS,coupe=.033)
            m.taille_douce((u,.24,.286),(.10,.063,.024),PIN,BOIS,coupe=.012)
        m.taille_douce((0,.49,0),(w,.16,.67),PIN,BOIS,coupe=.041)
        for i in (-1,1):
            u=i*w*.22;m.taille_douce((u,.602,.025),(w*.42,.087,.53),TONS[(v+i)%3],ÉTOFFE,coupe=.039)
            for z0 in (-.19,.25):m.poutre((u-w*.17,.644,z0),(u+w*.17,.644,z0),.006,LIN,ÉTOFFE)
        for u in (-w*.41,w*.41):m.poutre((u,.56,-.27),(u,.96,-.31),.075,NOYER,BOIS)
        m.taille_douce((0,.90,-.31),(w-.15,.17,.10),NOYER,BOIS,coupe=.033)

def coffre(d,x,z,y,a,w=2.2,v=0):
    m=d.lot('CoffresSouvenirsCompagnons','Mobilier')
    with place(d,m,x,z,y,w,.74,1.0,a):
        for u in (-w*.43,w*.43):
            for t in (-.27,.27):m.taille_douce((u,.09,t),(.15,.18,.15),NOYER,BOIS,coupe=.029)
        m.taille_douce((0,.45,0),(w-.06,.61,.67),PIN,BOIS,coupe=.043)
        for u in (-w*.25,w*.25):
            m.taille_douce((u,.44,.337),(w*.44,.47,.055),TONS[v%3],BOIS,coupe=.025)
            m.taille_douce((u,.44,.370),(w*.34,.31,.024),NOYER,BOIS,coupe=.017)
            for yy in (.29,.59):m.taille_douce((u-w*.17,yy,.386),(.08,.063,.026),OR,LAITON,coupe=.01)
            m.boule((u+w*.11,.44,.388),(.035,.035,.024),OR,LAITON,20,10)
        m.taille_douce((0,.84,0),(w,.16,.73),NOYER,BOIS,coupe=.037)
        if y==0 and v%2:
            for i in range(3):m.taille_douce((-.30,.954+i*.045,.01),(.40-.014*i,.043,.31-.012*i),melange(LIN,.90+.06*i),ÉTOFFE,coupe=.017)
        elif y==0:
            for i in range(3):m.taille_douce((-.24,.955+i*.042,0),(.36-.02*i,.04,.28-.017*i),TONS[i],BOIS,coupe=.012)
    if v!=2:
        u=w*.24;xx=x+u*cos(a);zz=z+u*sin(a);d.serie('CompagnonBesace'+str(v%2),(xx,y+.924,zz),a,besace,v%2)

def coussin_compagnon(m,u,y,z,w,l,h,tone):
    N,M=40,22
    def vert(t,a):
        c,si=cos(a),sin(a);r=max(0.,sin(t))
        x=w*.5*(1 if c>=0 else -1)*abs(c)**.58*r**.72
        zz=l*.5*(1 if si>=0 else -1)*abs(si)**.69*r**.75
        yy=y+h*.5*cos(t)*(1-.13*cos(3*a)*r**2)+.007*sin(5*a)*r
        return (u+x,yy,z+zz)
    def data(t,a):
        p=vert(t,a);eps=.0005
        a1,a2=vert(t,a-eps),vert(t,a+eps);b1,b2=vert(max(0,t-eps),a),vert(min(pi,t+eps),a)
        v=tuple(a2[i]-a1[i] for i in range(3));w0=tuple(b2[i]-b1[i] for i in range(3))
        q=(v[1]*w0[2]-v[2]*w0[1],v[2]*w0[0]-v[0]*w0[2],v[0]*w0[1]-v[1]*w0[0]);l2=sqrt(sum(c*c for c in q))
        return p,tuple(c/l2 for c in q) if l2>1e-10 else (0,1 if t<pi/2 else -1,0),(a/tau,t/pi*.6)
    rings=[[data(pi*j/M,tau*k/N) for k in range(N)] for j in range(1,M)]
    def face(ps,v):
        m.face([p[0] for p in ps],melange(tone,v),ÉTOFFE,normales=[p[1] for p in ps],uv=[p[2] for p in ps])
    for k in range(N):
        j=(k+1)%N;face([data(0,tau*(k+.5)/N),rings[0][j],rings[0][k]],1.0)
    for i,(r,s) in enumerate(zip(rings,rings[1:])):
        for k in range(N):
            j=(k+1)%N;face([r[k],r[j],s[j],s[k]],.84 if i==M//2-2 else .98+.018*sin(i))
    for k in range(N):
        j=(k+1)%N;face([data(pi,tau*(k+.5)/N),rings[-1][k],rings[-1][j]],.9)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.16) if v==0 else (1.24,2.04);m=d.lot('CouchesCompagnonsRepos','Mobilier')
    with place(d,m,x,z,y,w,l,1.10,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):
                profil(m,u,0,t,[(0,.087),(.12,.077),(.24,.086),(.39,.058),(.48,.085),(.77 if t>0 else 1.04,.065)],NOYER,BOIS,n=22)
                m.boule((u,.80 if t>0 else 1.07,t),(.07,.07,.07),PIN,BOIS,24,12)
        for t in (-l*.42,l*.42):m.taille_douce((0,.52,t),(w-.075,.18,.14),TONS[v],BOIS,coupe=.031)
        for u in (-w*.43,w*.43):m.taille_douce((u,.52,0),(.14,.18,l-.14),NOYER,BOIS,coupe=.025)
        m.taille_douce((0,.67,0),(w-.12,.175,l-.11),LIN,ÉTOFFE,coupe=.051)
        m.taille_douce((0,.87,-l*.43),(w-.13,.31,.095),NOYER,BOIS,coupe=.032)
        for u in (-w*.27,0,w*.27):m.taille_douce((u,.87,-l*.43+.052),(w*.21,.20,.024),PIN,BOIS,coupe=.014)
        # Grid of folded quilt: support .7575, minimum surface above .772 and hem .759, no clipping.
        N,M=30,32;z0=-.22;z1=(l-.11)*.5+.009;rx=(w-.12)*.5+.008
        def pt(i,j):
            u=-rx+2*rx*i/N;z=z0+(z1-z0)*j/M
            taper=max(0.,min(1.,(z-(.43*l-.25))/.15));u*=1-.28*taper*taper*(3-2*taper)
            env=sin(pi*i/N)**.55*sin(pi*j/M)**.55
            yy=.804+env*(.014*sin(z*18+u*5)+.01*sin(u*21-z*8))-.005*cos(u*5)*(j/M)**2;return u,yy,z
        rows=[[pt(i,j) for i in range(N+1)] for j in range(M+1)]
        for j in range(M):
            for i in range(N):
                ps=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]];tone=PIN if i in (2,3,N-4,N-3) or j in (2,3,M-4,M-3) else TONS[v]
                m.face(ps,melange(tone,.92+.068*sin(i*.81+j*.33)),ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3) for a in ps])
        border=rows[0]+[r[-1] for r in rows[1:]]+rows[-1][-2::-1]+[r[0] for r in rows[-2:0:-1]]
        for i,a0 in enumerate(border):
            b=border[(i+1)%len(border)];dist=sqrt((b[0]-a0[0])**2+(b[2]-a0[2])**2)
            def bas(q,k):
                loose=(abs(q[0])>(w-.12)*.5 or q[2]>(l-.11)*.5) and abs(q[2]-z0)>.015
                return .716+.014*sin(k*.38+v) if loose else .759
            ya,yb=bas(a0,i),bas(b,i+1)
            m.face([a0,b,(b[0],yb,b[2]),(a0[0],ya,a0[2])],TONS[v],ÉTOFFE,uv=[(0,(a0[1]-ya)/1.3),(dist/1.3,(b[1]-yb)/1.3),(dist/1.3,0),(0,0)])
        for u in ((-w*.22,w*.22) if v==0 else (0,)):
            coussin_compagnon(m,u,.825,-l*.28,w*(.34 if v==0 else .63),.44,.134,LIN if v==0 else "c9bdae")

def reparations(d,x,z,y,a):
    m=d.lot('TableRepriseVoyage','Mobilier')
    with place(d,m,x,z,y,2.08,.92,1.07,a):
        for u in (-.86,.86):
            for t in (-.34,.34):m.taille_douce((u,.43,t),(.17,.86,.17),NOYER,BOIS,coupe=.036)
        for t in (-.36,.36):m.taille_douce((0,.69,t),(1.88,.15,.11),NOYER,BOIS,coupe=.025)
        for t in (-.35,-.12,.12,.35):m.taille_douce((0,.90,t),(2.08,.16,.215),PIN,BOIS,k=0,coupe=.017)
        # Fabric under repair with actual small layered pieces and irregular folds.
        N,M=22,18
        rows=[[( -.70+1.10*j/N, .986+.010*sin(i*.48+j*.40),-.25+.51*i/M ) for j in range(N+1)] for i in range(M+1)]
        for i in range(M):
            for j in range(N):
                ps=[rows[i][j],rows[i+1][j],rows[i+1][j+1],rows[i][j+1]];m.face(ps,melange(INDIGO,.91+.08*sin(i*.83+j*.35)),ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3) for a in ps])
        m.taille_douce((-.21,1.008,.07),(.22,.015,.15),OLIVE,ÉTOFFE,coupe=.006)
        for i in range(6):m.poutre((-.31+i*.041,1.017,.001),(-.30+i*.041,1.017,.027),.005,LIN,ÉTOFFE)
        for i,ton in enumerate(TONS):
            u=.56+i*.13;m.fut((u,.984,-.14),(u,1.085,-.14),.045,.045,ton,ÉTOFFE,24)
            for yy in (.99,1.08):m.fut((u,yy-.005,-.14),(u,yy+.005,-.14),.056,.056,NOYER,BOIS,24)
        m.poutre((.42,1.001,.23),(.61,1.001,.27),.012,NOYER,BOIS)
        # Folded offcut and sewn edge, small thimble and thread loops with textile texture.
        m.face([(-.64,1.021,-.11),(-.44,1.027,-.13),(-.38,1.022,.03),(-.61,1.018,.06)],OLIVE,ÉTOFFE)
        for i in range(7):m.poutre((-.62+i*.027,1.030,-.113),(-.618+i*.027,1.031,-.084),.004,LIN,ÉTOFFE)
        m.fut((.20,.983,.29),(.20,1.053,.29),.032,.024,OR,LAITON,24)
        for k in range(8):
            a=tau*k/8
            for yy in (1.004,1.020,1.036):m.boule((.20+.029*cos(a),yy,.29+.029*sin(a)),(.004,.004,.004),FERNOIR,FER,8,4)
        m.courbe([(-.12+.043*cos(tau*i/32),1.005,.34+.031*sin(tau*i/32)) for i in range(33)],.005,LIN,ÉTOFFE,8)


def coffret_route(m,x,z):
    # A personal travel chest, actual walls/hinged lid and souvenirs rather than generic blocks.
    with m.repere(x,0,z):
        w,l=.68,.47
        m.taille_douce((0,.027,0),(w+.018,.054,l+.012),NOYER,BOIS,coupe=.019)
        for u in (-w*.45,w*.45):m.taille_douce((u,.14,0),(.068,.22,l-.02),CUIR,BOIS,coupe=.015)
        for t in (-l*.44,l*.44):m.taille_douce((0,.140,t),(w-.045,.212,.059),CUIR,BOIS,coupe=.013)
        m.taille_douce((0,.068,0),(w-.17,.028,l-.145),INDIGO,ÉTOFFE,coupe=.016)
        for u in (-.20,.20):
            m.taille_douce((u,.20,-l*.5),(.080,.064,.023),OR,LAITON,coupe=.009)
            m.fut((u-.039,.239,-l*.5-.006),(u+.039,.239,-l*.5-.006),.014,.014,OR,LAITON,22)
        aa=70*pi/180
        def p(u,v,d):return (u,.25+v*sin(aa)+d*cos(aa),-.213+v*cos(aa)-d*sin(aa))
        pp=[(-w*.5,0),(-w*.5,l),(w*.5,l),(w*.5,0)];a=[p(u,v,-.015)for u,v in pp];b=[p(u,v,.015)for u,v in pp]
        m.face(a,NOYER,BOIS);m.face(b[::-1],NOYER,BOIS)
        for k in range(4):
            q=(k+1)%4;m.face([a[k],a[q],b[q],b[k]],PIN,BOIS)
        for j in range(3):
            y0=.07+j*.11
            m.face([p(-.27,y0,-.018),p(0,y0+.061,-.018),p(.27,y0,-.018),p(0,y0-.056,-.018)],OLIVE if j%2 else INDIGO,BOIS)
        # Tokens, route keepsakes and tied message on lining.
        for k,u in enumerate((-.20,-.075,.055)):
            m.boule((u,.104,.05),(.048,.028,.041),("979b91","a5967b","717a7b")[k],ROC,30,14)
        m.taille_douce((.185,.101,-.05),(.17,.032,.24),LIN,ÉTOFFE,coupe=.012)
        m.courbe([(.12,.123,-.13),(.19,.132,-.13),(.23,.123,-.13),(.23,.12,.038)],.006,ROUGE,ÉTOFFE,8)
        m.boule((.185,.13,.024),(.021,.007,.023),ROUGE,ÉMAIL,18,8)

def rouleau(m,x,y,z,l,r,tone):
    # Small rolled parchment/fabric: continuous visible spiral, edge bound with cord.
    n=112;rows=[]
    for i in range(n+1):
        t=i/n;aa=4*tau*t;rad=.014+(r-.014)*t
        rows.append([(x-l*.5+j*l,y+rad*cos(aa),z+rad*sin(aa))for j in range(2)])
    for i in range(n):
        for j in range(1):
            q=[rows[i][j],rows[i+1][j],rows[i+1][j+1],rows[i][j+1]]
            m.face(q,melange(tone,.85+.14*i/n+.021*sin(i*.36)),ÉTOFFE,uv=[(q[0][0]/.6,i/n),(q[1][0]/.6,(i+1)/n),(q[2][0]/.6,(i+1)/n),(q[3][0]/.6,i/n)])
    for j in (0,1):m.courbe([r[j]for r in rows],.004,LIN,ÉTOFFE,8)
    for u in (x-l*.28,x+l*.27):
        m.courbe([(u,y+(r+.004)*cos(tau*k/48),z+(r+.004)*sin(tau*k/48))for k in range(49)],.009,NOYER,ÉTOFFE,10)

def portefeuille(m,x,y,z,v):
    # Distinct leather-bound personal travel journal, leaf count and sewn spine.
    m.taille_douce((x,y+.018,z),(.39,.036,.32),TONS[v],BOIS,coupe=.011)
    for j in range(5):m.taille_douce((x,y+.045+j*.015,z),(.35,.013,.28),melange(LIN,.96+.025*sin(j)),ÉTOFFE,coupe=.003)
    m.taille_douce((x,y+.122,z),(.40,.022,.32),TONS[v],BOIS,coupe=.012)
    for k in range(5):
        t=z-.12+k*.06;m.courbe([(x-.178,y+.038,t),(x-.192,y+.071,t),(x-.178,y+.119,t)],.004,OR,ÉTOFFE,8)
    # Embossed original route monogram, decorative abstract marks only.
    for j in range(4):
        t=tau*j/4
        m.face([(x+.020*cos(t)+.013*cos(t+pi/2),y+.136,z+.020*sin(t)+.013*sin(t+pi/2)),(x+.086*cos(t),y+.136,z+.086*sin(t)),(x+.020*cos(t)-.013*cos(t+pi/2),y+.136,z+.020*sin(t)-.013*sin(t+pi/2))],PIN,BOIS)

def coffre_personnel_decor(d,x,z,y,a,v):
    m=d.lot('ObjetsSouvenirsCompagnonsV3','Mobilier')
    with m.repere(x,y+.922,z,a):
        if v==0:
            # Parents' own chest: opened route tokens and framed pressed trail memory.
            coffret_route(m,-.37,-.04)
            m.taille_douce((.35,.17,-.13),(.39,.32,.060),NOYER,BOIS,coupe=.023)
            m.bloc((.35,.17,-.095),(.31,.24,.014),LIN,ÉTOFFE)
            m.courbe([(.33,.073,-.085),(.34,.18,-.085),(.39,.277,-.085)],.009,OLIVE,ÉTOFFE,8)
            for s in (-1,1):
                m.face([(.34,.13,-.083),(.34+s*.095,.18,-.083),(.37+s*.026,.248,-.083)],OLIVE,ÉTOFFE)
            m.taille_douce((.35,.026,-.13),(.46,.052,.26),PIN,BOIS,coupe=.025)
            recipient(m,.35,.002,.21,[(0,.045),(.015,.052),(.09,.069),(.115,.065),(.103,.051),(.028,.039),(.02,.008)],IV,ÉMAIL,32)
        elif v==1:
            # Companion's travel journal and polished waypoint token, separate from bag.
            portefeuille(m,-.33,0,.03,1)
            m.fut((-.19,.003,-.20),(-.19,.049,-.20),.064,.064,OR,LAITON,44)
            m.fut((-.19,.051,-.20),(-.19,.055,-.20),.047,.047,INDIGO,ÉMAIL,38)
            m.face([(-.222,.059,-.20),(-.19,.059,-.24),(-.16,.059,-.20)],LIN,ÉTOFFE)
        elif v==2:
            # Top resting occupant: linen and small water cup, folded wrap with curled edge.
            for j in range(3):
                u=-.36+.006*sin(j*1.6);t=.01+.008*cos(j);w=.49-.013*j;l=.40-.013*j
                m.taille_douce((u,.04+j*.072,t),(w,.081,l),(LIN,SABLE,INDIGO)[j],ÉTOFFE,coupe=.026)
                for tt in (-l*.4,l*.4):m.courbe([(u-w*.44,.046+j*.072,t+tt),(u,.058+j*.072,t+tt),(u+w*.43,.047+j*.072,t+tt)],.005,LIN,ÉTOFFE,8)
            recipient(m,-.04,.002,-.19,[(0,.039),(.012,.051),(.13,.069),(.15,.066),(.137,.051),(.032,.036),(.022,.007)],IV,ÉMAIL,34)
        elif v==3:
            # Long memory chest at top: true keepsake chest, miniature crossed bridge and rolled route note.
            coffret_route(m,-.66,-.02)
            with m.repere(.17,.004,0):
                m.taille_douce((0,.045,0),(.58,.09,.43),NOYER,BOIS,coupe=.034)
                # Original model of a tiny trail footbridge, not architecture claim.
                for u in (-.23,.23):
                    m.taille_douce((u,.11,0),(.10,.12,.36),PIN,BOIS,coupe=.018)
                for j in range(7):
                    u=(j-3)*.07;yy=.17+.065*cos(pi*u/.50)
                    m.taille_douce((u,yy,0),(.066,.055,.29),CUIR,BOIS,coupe=.008)
                for t in (-.13,.13):
                    m.courbe([(u,.195+.065*cos(pi*u/.50),t)for u in (-.24,-.18,-.12,-.06,0,.06,.12,.18,.24)],.019,NOYER,BOIS,10)
                    for u in (-.20,0,.20):m.poutre((u,.21,t),(u,.34,t),.016,PIN,BOIS)
                    m.courbe([(u,.34+.04*cos(pi*u/.5),t)for u in (-.20,-.10,0,.10,.20)],.011,PIN,BOIS,8)
                for k in range(2):m.boule(((-.19 if k else .19),.115,.17),(.069,.032,.046),("7c8583","b2a689")[k],ROC,28,12)
            rouleau(m,.84,.080,-.01,.36,.065,LIN)
            m.boule((.89,.025,.22),(.053,.023,.052),"9c9b86",ROC,27,12)
        elif v==4:
            # Gallery household communal linen chest, folded stack different sizes and jar.
            for j in range(4):
                u=-.57+.008*sin(j);w=.65-.025*j;l=.51-.026*j;z0=.007*cos(j)
                m.taille_douce((u,.044+j*.082,z0),(w,.088,l),(LIN,"c9b7a2",OLIVE,INDIGO)[j],ÉTOFFE,coupe=.037)
                m.courbe([(u-w*.41,.05+j*.082,z0+l*.42),(u,.075+j*.082,z0+l*.42),(u+w*.41,.05+j*.082,z0+l*.42)],.006,LIN,ÉTOFFE,8)
            recipient(m,.45,.002,.01,[(0,.068),(.02,.099),(.13,.143),(.30,.122),(.35,.075),(.36,.067),(.35,.055),(.13,.12),(.04,.023)],"8f9690",ÉMAIL,44)
            m.courbe([(.568,.105,.01),(.65,.142,.01),(.65,.25,.01),(.545,.30,.01)],.017,"8f9690",ÉMAIL,12)
            rouleau(m,.89,.070,.14,.27,.055,LIN)
        else:
            # Upper communal reserve: separate spare route book and hand-tied note on the available side.
            portefeuille(m,-.41,0,-.01,2)
            rouleau(m,-.82,.082,.10,.26,.067,LIN)

def chevet_compagnon(d,x,z,y,a,v):
    m=d.lot('ChevetsCompagnonsHabitesV3','Mobilier')
    w,l=(.79,.61) if v==0 else (.73,.62) if v==1 else (.76,.59)
    with place(d,m,x,z,y,w,l,1.31,a):
        if v==0:
            for u in (-w*.36,w*.36):
                for t in (-l*.32,l*.32):m.taille_douce((u,.10,t),(.11,.20,.12),NOYER,BOIS,coupe=.026)
            m.taille_douce((0,.40,0),(w-.05,.43,l-.06),INDIGO,BOIS,coupe=.036)
            for j in range(2):
                yy=.31+j*.18;m.taille_douce((0,yy,l*.5),(.63,.14,.037),PIN,BOIS,coupe=.018)
                m.poutre((-.084,yy,l*.5+.023),(.084,yy,l*.5+.023),.013,OR,LAITON)
        elif v==1:
            for t in (-l*.33,l*.33):
                m.taille_douce((0,.11,t),(w-.06,.20,.15),NOYER,BOIS,coupe=.028)
            for u in (-w*.38,w*.38):m.taille_douce((u,.39,0),(.10,.58,l-.11),PIN,BOIS,coupe=.024)
            m.taille_douce((0,.28,0),(w-.13,.12,l-.13),OLIVE,BOIS,coupe=.024)
        else:
            m.taille_douce((0,.30,0),(w-.06,.59,l-.06),ROUGE,BOIS,coupe=.049)
            m.taille_douce((0,.32,l*.5),(.57,.33,.041),PIN,BOIS,coupe=.025)
            m.boule((0,.32,l*.5+.033),(.029,.029,.022),OR,LAITON,22,10)
        m.taille_douce((0,.70,0),(w,.15,l),NOYER,BOIS,coupe=.033)
        if v==0:
            # Old couple's little rolled love-letter and lantern.
            rouleau(m,-.15,.852,.045,.30,.063,LIN)
            m.fut((.20,.777,-.08),(.20,.808,-.08),.078,.087,OR,LAITON,34)
            m.fut((.20,.81,-.08),(.20,1.045,-.08),.053,.052,"d4bd87",VITRE,34)
            for k in range(4):
                phi=tau*k/4;u=.20+.072*cos(phi);t=-.08+.072*sin(phi)
                m.poutre((u,.808,t),(u,1.06,t),.010,FERNOIR,FER)
            profil(m,.20,1.064,-.08,[(0,.087),(.028,.08),(.083,.039),(.10,.035)],NOYER,BOIS,n=32)
            m.courbe([(.16,1.175,-.08),(.20,1.224,-.08),(.24,1.175,-.08)],.009,OR,LAITON,10)
        elif v==1:
            # Fellow traveler remembers routes: booklet and polished stone token on the smaller shelf.
            portefeuille(m,-.13,.778,.045,1)
            m.boule((.17,.82,-.13),(.075,.040,.061),"9d9c89",ROC,32,14)
            m.boule((.17,.869,-.13),(.036,.012,.036),OR,LAITON,26,10)
            recipient(m,.17,.779,.17,[(0,.047),(.02,.059),(.14,.08),(.16,.075),(.15,.061),(.04,.04),(.028,.008)],OLIVE,ÉMAIL,36)
        else:
            # Resting occupant: water and a folded handkerchief alongside a carved bird keepsake.
            for j in range(3):
                m.taille_douce((-.14,.799+j*.05,-.10),(.32-.01*j,.052,.31-.01*j),(LIN,SABLE,ROUGE)[j],ÉTOFFE,coupe=.023)
            recipient(m,.17,.779,.14,[(0,.045),(.018,.056),(.15,.076),(.17,.068),(.16,.056),(.034,.04),(.024,.008)],IV,ÉMAIL,36)
            m.boule((.17,.87,-.14),(.090,.076,.060),PIN,BOIS,42,18)
            m.boule((.243,.928,-.14),(.049,.047,.046),PIN,BOIS,34,16)
            m.boule((.29,.926,-.14),(.023,.013,.014),OR,BOIS,24,10)
            for sg in (-1,1):m.boule((.26,.941,-.14+sg*.043),(.007,.007,.004),NOYER,BOIS,16,8)
            m.courbe([(.088,.88,-.14),(.042,.91,-.14),(.021,.954,-.14)],.018,CUIR,BOIS,10)
            for u in (.13,.21):m.poutre((u,.80,-.14),(u,.777,-.14),.012,NOYER,BOIS)

def panneau(d,x,z,y,a,v):
    m=d.lot('CadresCompagnonsMemoires','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.029),(1.0,.76,.060),NOYER,BOIS,coupe=.023);m.bloc((0,0,.004),(.91,.67,.02),TONS[v%3],ÉTOFFE)
        for i in range(4):
            u=(i-1.5)*.17;yy=.08*cos(i*1.3+v)
            m.face([(u-.07,yy,.019),(u,yy+.12,.019),(u+.07,yy,.019),(u,yy-.12,.019)],PIN,ÉTOFFE)
        for s in (-1,1):m.poutre((s*.39,-.27,.019),(s*.39,.27,.019),.008,LIN,ÉTOFFE)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisCompagnonsEtoiles','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),TONS[v%3],ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.055,.014,l-.04),PIN,ÉTOFFE)
        for t in (-l*.36,0,l*.36):
            for u in (-w*.22,w*.22):
                m.face([(u-.12,.039,t-.09),(u,.039,t+.11),(u+.12,.039,t-.09)],LIN,ÉTOFFE);m.face([(u-.065,.040,t-.055),(u,.040,t+.044),(u+.065,.040,t-.055)],PIN,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,'Maison des anciens compagnons, E00177',ANCHOR,NORMAL,ambiance='logis',recul=2.18)
    d.plan.update(court=NOM,superpose=True,largeur_entree=1.44,largeur_sortie=1.40,portee=3.0,accueil=2.06,orientation_accueil=1.46,axe=[[0,0],[0,-2.06],[0,-4.75]],eclairage={'fond':'d1d8ce','ambiant':'d5dcce','energie':.38,'brume':'cad5ce','densite':.0019,'lueur':.34})
    architecture(d)
    mannequin(d,-5.22,-2.65,0,-pi/2,0);mannequin(d,-5.22,-4.08,0,-pi/2,1);mannequin(d,-7.12,-.99,0,pi,2)
    etagere(d,-9.62,-2.25,0,-pi/2,2.52,0);coffre(d,-9.56,-5.28,0,-pi/2,2.0,1);coffre(d,-5.10,-.87,0,pi,1.76,2)
    table_entraide(d,6.65,-2.68,0);banc(d,6.65,-1.30,0,pi,2.54,0);banc(d,6.65,-4.05,0,0,2.54,1);coffre(d,9.45,-1.04,0,pi,2.1,1);etagere(d,9.70,-4.42,0,pi/2,2.34,1)
    for i in (-1,1):panneau(d,i*2.35,-.30,2.08,pi,int(i>0));panneau(d,i*W/4,-D+.33,2.10,0,i+1)
    tapis(d,0,-2.35,0,2.58,2.9,0);tapis(d,3.8,-4.2,0,1.77,1.62,1)
    lit(d,-7.02,-1.75,H,pi,0);coffre(d,-5.0,-.90,H,pi,1.55,2);lit(d,7.02,-1.75,H,pi,1);coffre(d,5.0,-.90,H,pi,1.55,0);banc(d,0,-.91,H,pi,2.20,2)
    etagere(d,-9.4,-5.32,H,-pi/2,2.22,1);coffre(d,9.44,-5.18,H,pi/2,2.25,2)
    coffre_personnel_decor(d,-5.0,-.90,H,pi,0);coffre_personnel_decor(d,5.0,-.90,H,pi,1)
    coffre_personnel_decor(d,9.44,-5.18,H,pi/2,4)
    chevet_compagnon(d,-7.02,-3.39,H,0,0);chevet_compagnon(d,7.02,-3.37,H,0,1)
    for i in (-1,1):panneau(d,i*2.35,-.30,H+1.88,pi,i+1);panneau(d,i*W/4,-D+.33,H+1.88,0,int(i>0))
    panneau(d,0,-D+.33,H+1.88,0,2);tapis(d,0,-1.95,H,2.36,2.25,1)
    lit(d,-7.02,-1.75,U,pi,2);coffre(d,-5.0,-.90,U,pi,1.55,0);reparations(d,7.02,-1.40,U,pi);coffre(d,5.0,-.90,U,pi,1.55,1);banc(d,0,-.91,U,pi,2.20,0)
    coffre(d,-7.22,-7.15,U,0,2.28,2);coffre(d,0,-7.15,U,0,2.45,0);etagere(d,7.22,-7.15,U,0,2.35,1)
    coffre_personnel_decor(d,-5.0,-.90,U,pi,2);coffre_personnel_decor(d,5.0,-.90,U,pi,1)
    coffre_personnel_decor(d,-7.22,-7.15,U,0,3);coffre_personnel_decor(d,0,-7.15,U,0,5)
    chevet_compagnon(d,-7.02,-3.37,U,0,2)
    for i in (-1,1):panneau(d,i*2.35,-.30,U+1.88,pi,i+1);panneau(d,i*W/4,-D+.33,U+1.88,0,int(i>0))
    tapis(d,0,-1.95,U,2.21,1.94,2);tapis(d,0,-5.67,U,2.40,.89,0)
    for x,z,p,t,r,e in [(0,-2.26,H,'e8e7d2',4.4,1.39),(-5.3,-2.60,H,'f6d69d',4.3,1.61),(-8.1,-3.2,H,'e4e6d7',4.2,1.15),(6.5,-2.45,H,'ece0c0',4.5,1.42),(9.05,-4.0,H,'dce7dc',4.2,1.21),(-7.1,-1.95,U,'f5ddaf',4.4,1.33),(7.1,-1.95,U,'f0e2c1',4.4,1.33),(0,-1.7,U,'e6e9d8',4.3,1.13),(-8.3,-5.2,U,'e7e5d7',4.2,1.10),(8.3,-5.2,U,'ebd9b5',4.2,1.17),(-7.1,-1.85,U+H2,'f5ddaf',4.4,1.28),(7.1,-1.85,U+H2,'e6eadd',4.4,1.32),(0,-1.8,U+H2,'e6e9d8',4.2,1.15),(-7.1,-6.5,U+H2,'e7e5d7',4.3,1.15),(0,-6.5,U+H2,'ebd9b5',4.3,1.15),(7.1,-6.5,U+H2,'e3e5d5',4.3,1.19)]:suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[('Entrée',0,-2.06,0),('Cape',-3.85,-2.65,0),('Veste',-3.85,-4.08,0),('Capuche',-7.12,-2.20,0),('Besaces',-8.25,-2.25,0),('Entraide',4.80,-2.68,0),('Equipements',8.45,-4.42,0),('Pied volée',-6.15,ZA,0),('Palier 1',6.18,ZA,H),('Galerie 1',6.00,ZB,H),('Parents',-5.50,-1.75,H),('Compagnon',5.50,-1.75,H),('Palier 2',-6.15,ZB,U),('Repos haut',-5.50,-1.75,U),('Réparation',7.02,-2.50,U),('Souvenirs',-7.22,-6.03,U),('Réserve',7.22,-6.03,U)]
    for n,x,z,y in stations:d.repere(n,x,z,y)
    vues=[('entree',(0,1.67,-2.06),(-5.22,1.32,-2.65),74),('cape',(-3.85,1.67,-2.65),(-5.22,1.32,-2.65),73),('veste',(-3.85,1.67,-4.08),(-5.22,1.32,-4.08),73),('capuche',(-7.12,1.67,-2.20),(-7.12,1.30,-.99),73),('besaces',(-8.25,1.67,-2.25),(-9.62,1.05,-2.25),73),('entraide',(4.80,1.67,-2.68),(6.65,1.07,-2.68),73),('equipements',(8.45,1.67,-4.42),(9.70,1.12,-4.42),73),('montee',(-6.15,1.67,ZA),(0,2.02,ZA),72),('galerie',(6.18,H+1.67,ZA),(6.18,H+1.12,-2.25),73),('parents',(-5.50,H+1.67,-1.75),(-7.02,H+.92,-1.75),73),('compagnon',(5.50,H+1.67,-1.75),(7.02,H+.92,-1.75),73),('montee2',(6.00,H+1.67,ZB),(0,H+1.5,ZB),73),('repos-haut',(-5.50,U+1.67,-1.75),(-7.02,U+.90,-1.75),73),('reparation',(7.02,U+1.67,-2.50),(7.02,U+1.04,-1.40),73),('souvenirs',(-7.22,U+1.67,-6.03),(-7.22,U+.88,-7.15),73),('reserve',(7.22,U+1.67,-6.03),(7.22,U+1.04,-7.15),73),('sortie',(0,1.67,-4.6),(0,1.25,-.1),73),
        ('detail-cape',(-3.85,1.67,-2.65),(-5.10,1.42,-2.65),45),('detail-veste',(-3.85,1.67,-4.08),(-5.05,1.38,-4.08),45),('detail-bottes',(-8.25,1.67,-2.25),(-9.50,.50,-1.64),44),('detail-besace',(-8.25,1.67,-2.25),(-9.49,1.15,-2.85),45),('detail-carte',(4.80,1.67,-2.68),(6.55,1.02,-2.68),47),('detail-literie',(-5.50,H+1.67,-1.75),(-7.02,H+.83,-1.75),46),('detail-reparations',(7.02,U+1.67,-2.50),(7.02,U+1.01,-1.40),46),('detail-veste-oblique',(-3.72,1.67,-4.83),(-5.05,1.34,-4.08),45),('detail-chevet-parents',(-5.50,H+1.67,-3.39),(-7.02,H+.92,-3.39),46),('detail-chevet-compagnon',(5.50,H+1.67,-3.37),(7.02,H+.91,-3.37),46),('detail-chevet-repos',(-5.50,U+1.67,-3.37),(-7.02,U+.89,-3.37),46),('detail-souvenirs',(-7.22,U+1.67,-6.03),(-7.22,U+1.13,-7.15),45)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    d.plan['parcours']=[[0,-2.06],[-3.85,-2.65],[-3.85,-4.08],[-3.85,-5.15],[-8.25,-5.15],[-8.25,-2.25],[-7.12,-2.20],[-8.25,-2.25],[-8.25,-5.15],[-6.15,-5.15],[-6.15,ZA],[A,ZA,0],[B,ZA,H],[6.18,ZA,H],[6.00,ZB,H],[6.00,-2.49,H],[5.50,-1.75,H],[0,-1.75,H],[-5.50,-1.75,H],[0,-1.75,H],[5.50,-1.75,H],[6.00,-2.49,H],[6.00,ZB,H],[B,ZB,H],[A,ZB,U],[-6.15,ZB,U],[-5.50,-1.75,U],[0,-1.75,U],[5.50,-1.75,U],[5.50,-2.50,U],[7.02,-2.50,U],[5.50,-2.50,U],[5.50,-1.75,U],[0,-1.75,U],[-5.50,-1.75,U],[-6.15,ZB,U],[-6.15,-6.03,U],[-7.22,-6.03,U],[-6.15,-6.03,U],[7.22,-6.03,U],[-6.15,-6.03,U],[-6.15,ZB,U],[A,ZB,U],[B,ZB,H],[6.00,ZB,H],[6.18,ZA,H],[B,ZA,H],[A,ZA,0],[-6.15,ZA],[-6.15,-5.35],[0,-5.35],[8.45,-5.35],[8.45,-4.42],[8.45,-5.35],[4.80,-5.35],[4.80,-2.68],[0,-2.06]]
    return d

def lancer():
    if '--' not in sys.argv:raise SystemExit('Indiquer RACINE_SORTIE après --')
    sortie=Path(sys.argv[sys.argv.index('--')+1]);atelier.RECETTES[KEY]=(SCENE,'interieur_e00177');SCENES[SCENE]='interieurs_001'
    plan=atelier.fabriquer(KEY,sortie);dossier=sortie/'jeu/monde/interieurs_001_additions';dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+'.json')).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf8',newline='\n')
if __name__=='__main__':lancer()
