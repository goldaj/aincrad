"""L0004 — Logette des sièges retrouvés, original noncanonical scene."""
from math import sin,cos,pi,tau,sqrt
from pathlib import Path
import sys,json,bpy
ICI=Path(__file__).resolve().parent;sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur,cercle,cadre,exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import Baie,mur,huis,sol,poutres,garde,escalier,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,PATE,melange
from mobilier_variantes import Meuble,Palette,placer
CLE='l0004';SCENE='SiegesL0004';ID=300004
W,D=12.971901761,8.364255615;H0,H=3.972878718,3.248753133;CX=-4.181658297
SEUIL=(2333.903070051,3684.423176939);DEHORS=(.542588305,-.839998769);DOOR_W,DOOR_H=2.567123783,2.822912342
SX,SY,SZ=1.390641269,.981199980,1.326817198
X0,X1=CX-W/2+.24,CX+W/2-.24;Z0,Z1=-.15,-D+.24
DETAIL='--baseline' not in sys.argv
OCHRE='bd8e56';PINE='c7a779';WALNUT='715440';DARK='59443f';MOSS='65745a';MINT='90a28a';PLUM='785763';CREAM='e1d1b3';STRAW='c6b078';RED='a56d5e';IRON='464442';BRASS='b58b54';SAND='ab9771';BROWN='926f50';CORAL='bc8b73'
PAV=('c8ae94','b99a86','c6b4a0','ab9e92');PLANKS=('c3ae8a','b8a481','ceb996','b4a17f');WORK=Palette(DARK,PINE,PLUM,BRASS,MOSS,CREAM);HOME=Palette(WALNUT,'ccb28a','85735d','bd965e',MINT,CREAM)

def plank(m,p,size,t=PINE,grain=0,r=.020):m.taille_douce(p,size,t,BOIS,coupe=r,k=grain)

def cushion(m,center,w,d,h,col,mode=0):
    # Closed rounded-rectangular loft, seam around side, slight tufted crown.
    cx,cy,cz=center;n=36 if DETAIL else 20
    rings=[(-h*.5,.70),(-h*.35,.96),(0,1.0),(h*.38,.87),(h*.5,.48)]
    def p(i,j):
        y,r=rings[i];a=tau*j/n;c,s=cos(a),sin(a);x=(1 if c>=0 else -1)*abs(c)**.42;z=(1 if s>=0 else -1)*abs(s)**.42
        return(cx+x*w*.5*r,cy+y+.005*cos(4*a),cz+z*d*.5*r)
    def normal(i,j):
        a,b=p(i,j-1),p(i,j+1);c,d=p(max(0,i-1),j),p(min(len(rings)-1,i+1),j);u=[b[k]-a[k] for k in range(3)];v=[d[k]-c[k] for k in range(3)];q=(v[1]*u[2]-v[2]*u[1],v[2]*u[0]-v[0]*u[2],v[0]*u[1]-v[1]*u[0]);l=max(1e-12,sqrt(sum(t*t for t in q)));return tuple(x/l for x in q)
    m.face([p(0,j) for j in range(n)],melange(col,.90),ÉTOFFE)
    for i in range(len(rings)-1):
        for j in range(n):m.face([p(i,j+1),p(i,j),p(i+1,j),p(i+1,j+1)],melange(col,.98+.03*cos(j*1.6+i)),ÉTOFFE,normales=[normal(i,j+1),normal(i,j),normal(i+1,j),normal(i+1,j+1)])
    m.face([p(len(rings)-1,j) for j in reversed(range(n))],col,ÉTOFFE)
    if DETAIL:
        m.courbe([p(2,j) for j in range(n+1)],.007,CREAM if mode==0 else SAND,ÉTOFFE,7)
        for e in (-1,1):m.courbe([(cx+e*w*.20,cy+h*.496,cz-d*.22),(cx+e*w*.20,cy+h*.502,cz),(cx+e*w*.20,cy+h*.49,cz+d*.22)],.004,melange(col,1.08),ÉTOFFE,6)

def woven_seat(m,w,d,y,col=STRAW):
    """Real alternating interlaced curved strands, routed into the surrounding rebate."""
    n=12 if DETAIL else 8;seg=n*2;rx,rz=w*.5,d*.5
    for i in range(n):
        z=-rz+(i+.5)*d/n
        m.courbe([(-rx+w*j/seg,y+.009*cos(pi*j+i*pi),z) for j in range(seg+1)],.015,col if i%3 else OCHRE,ÉTOFFE,7)
    for i in range(n):
        x=-rx+(i+.5)*w/n
        m.courbe([(x,y+.009*cos(pi*j+i*pi+pi),-rz+d*j/seg) for j in range(seg+1)],.015,col if i%3 else SAND,ÉTOFFE,7)
    if DETAIL:
        for e in (-1,1):
            m.courbe([(-rx+.01,y+.016,e*rz),(0,y+.016,e*rz),(rx-.01,y+.016,e*rz)],.012,STRAW,ÉTOFFE,7)
            m.courbe([(e*rx,y+.016,-rz+.01),(e*rx,y+.016,0),(e*rx,y+.016,rz-.01)],.012,STRAW,ÉTOFFE,7)

def chair(m,mode):
    # Three visibly distinct seats: naked frame, woven stool-back, low upholstered armchair.
    w,d,h=((.74,.72,1.14),(.82,.78,1.12),(1.00,.85,1.24))[mode%3];seat=(.55,.55,.49)[mode%3];wood=(WALNUT,PINE,DARK)[mode%3];col=(PLUM,MOSS,RED)[mode%3]
    for e in (-1,1):
        for j,z in enumerate((-d/2+.095,d/2-.095)):
            top=h-.06 if j==0 else seat+.02
            tour(m,(e*(w/2-.095),0,z),[(0,.043),(.045,.054),(.15,.040),(.34,.035),(seat-.07,.043),(seat+.01,.055),(top,.033)],wood,BOIS,24 if DETAIL else 14,boucher=True,nuance=.045)
        plank(m,(e*(w/2-.055),seat-.055,0),(.108,.13,d-.08),wood,2,.017)
        plank(m,(e*(w/2-.10),.22,0),(.065,.065,d-.20),wood,2,.009)
    for z in (-d/2+.06,d/2-.06):plank(m,(0,seat-.055,z),(w-.15,.13,.115),wood,0,.017)
    # Back rail curved and joined to upright posts, varied slats.
    m.courbe([(-w*.36+w*.72*k/24,h-.115+.06*sin(pi*k/24),-d/2+.095) for k in range(25)],.042,wood,BOIS,12)
    for x in (-w*.22,0,w*.22):plank(m,(x,(seat+h-.15)/2,-d/2+.095),(.10,h-seat-.13,.075),wood,2,.016)
    if mode==1:woven_seat(m,w-.19,d-.19,seat-.009)
    elif mode==2:
        plank(m,(0,seat-.06,0),(w-.17,.13,d-.17),wood,0,.026)
        cushion(m,(0,seat+.082,0),w-.13,d-.13,.167,RED,1)
        cushion(m,(0,seat+.36,-d*.29),w-.14,.185,.49,PLUM,0)
        for e in (-1,1):
            plank(m,(e*(w/2-.08),seat+.175,d*.13),(.10,.35,.095),wood,2)
            m.courbe([(e*(w/2-.075),seat+.28,-d*.32),(e*(w/2-.065),seat+.31,-.03),(e*(w/2-.075),seat+.28,d*.30)],.055,wood,BOIS,12)
        if DETAIL:
            for i in (-1,0,1):m.boule((i*.19,seat+.38,-d*.29+.093),(.024,.024,.016),BRASS,LAITON,14,7)
    if DETAIL:
        for e in (-1,1):
            for z in (-d/2+.06,d/2-.06):m.boule((e*(w/2-.055),seat-.03,z+.057),(.015,.015,.007),BRASS,LAITON,10,5)

def footstool(m,mode):
    w,d,h=((.69,.55,.48),(.82,.66,.46))[mode%2];col=(MOSS,PLUM)[mode%2]
    for e in (-1,1):
        for z in (-d/2+.08,d/2-.08):tour(m,(e*(w/2-.08),0,z),[(0,.050),(.07,.06),(.17,.043),(.30,.040),(h-.12,.056)],WALNUT,BOIS,20,boucher=True,nuance=.03)
        plank(m,(e*(w/2-.06),h-.15,0),(.11,.11,d-.07),WALNUT,2)
    for z in (-d/2+.055,d/2-.055):plank(m,(0,h-.15,z),(w-.14,.11,.11),WALNUT)
    plank(m,(0,h-.12,0),(w-.11,.075,d-.11),DARK)
    cushion(m,(0,h-.02,0),w-.06,d-.06,.13,col,mode)

def seat_frame(m,mode):
    w,d=.73,.62;r=.075
    for e in (-1,1):
        plank(m,(e*(w*.5-r*.5),.041,0),(r,.082,d),PINE,2,.012);plank(m,(0,.041,e*(d*.5-r*.5)),(w-.15,.082,r),PINE,0,.012)
    if mode==1:woven_seat(m,w-.13,d-.13,.072)
    if DETAIL:
        for x in (-w/2+.075,w/2-.075):
            for z in (-d/2+.075,d/2-.075):m.boule((x,.081,z),(.014,.006,.014),DARK,BOIS,10,5)

def cloth_roll(m,mode):
    rr=(.14,.11,.16)[mode%3];col=(PLUM,MOSS,CREAM)[mode%3];h=(.63,.54,.70)[mode%3]
    # Standing cylindrical textile roll around visible wooden spool, layered rim.
    tour(m,(0,0,0),[(0,.076),(.015,.079),(.045,.069),(h-.05,.069),(h-.025,.083),(h,.070)],WALNUT,BOIS,22,boucher=True,nuance=.03)
    tour(m,(0,0,0),[(.023,rr*.83),(.046,rr),(h-.047,rr*.98),(h-.024,rr*.83)],col,ÉTOFFE,28,boucher=True,nuance=.04)
    if DETAIL:
        for e in (.046,h-.047):
            for k in range(3):cercle(m,(0,e+k*.004,0),(1,0,0),(0,0,1),rr-.011*k,.0035,melange(col,1+.03*k),ÉTOFFE,n=28)
        m.courbe([(rr*sin(.15*k),.08+(h-.14)*k/34,rr*cos(.15*k)) for k in range(35)],.0045,CREAM,ÉTOFFE,6)

def fabrics(m,mode):
    # Soft folded fabrics stacked with visible separate layers and patch samples.
    widths=(.54,.48,.43);height=0
    for i,w in enumerate(widths):
        h=.063-.005*i;col=(MINT,CREAM,PLUM)[(i+mode)%3]
        m.taille_douce((.018*i,height+h*.5,0),(w,h,.34-.028*i),col,ÉTOFFE,coupe=.019,k=0)
        if DETAIL:m.courbe([(-w*.41,height+h-.006,.11),(0,height+h-.004,.14),(w*.43,height+h-.006,.11)],.005,SAND,ÉTOFFE,7)
        height+=h

def sample_book(m,mode):
    plank(m,(0,.018,0),(.59,.036,.42),WALNUT,0,.012)
    for j in range(3):
        x=(j-1)*.177;col=(MOSS,PLUM,CREAM)[(j+mode)%3];m.taille_douce((x,.045,0),(.15,.018,.35),col,ÉTOFFE,coupe=.006,k=0)
        if DETAIL:
            for z in (-.11,0,.11):m.courbe([(x-.055,.056,z),(x+.055,.056,z)],.003,SAND,ÉTOFFE,6)
    m.poutre((-.26,.045,-.17),(.26,.045,-.17),.009,BRASS,LAITON)

def spool(m,mode):
    col=(STRAW,CREAM,PLUM)[mode%3];rr=.073 if mode<2 else .063
    tour(m,(0,0,0),[(0,rr),(.018,rr+.018),(.041,rr),(.043,rr*.7),(.132,rr*.7),(.137,rr),(.16,rr+.014),(.181,rr)],PINE,BOIS,20,boucher=True)
    for i in range(6 if DETAIL else 3):cercle(m,(0,.05+i*(.07/(5 if DETAIL else 2)),0),(1,0,0),(0,0,1),rr*.76,.008,col,ÉTOFFE,n=20)

def bench(m,mode):
    w,d=2.65,1.10
    for e in (-1,1):
        for z in (-.40,.40):plank(m,(e*1.19,.47,z),(.18,.94,.18),WALNUT,2)
        m.poutre((e*1.19,.17,-.41),(e*1.19,.73,.41),.042,PINE,BOIS)
    plank(m,(0,.94,0),(w,.14,d),PINE,0,.025)
    plank(m,(0,.22,-.03),(w-.15,.10,d-.20),WALNUT)
    # Fixed clamp decor, physically attached to worktop edge.
    for e in (-1,1):
        p=(e*1.16,1.08,.40);m.courbe([(p[0],.82,.46),(p[0],.82,.58),(p[0],1.18,.58),(p[0],1.18,.43)],.031,IRON,FER,10)
        m.poutre((e*1.16,1.18,.43),(e*1.16,1.08,.43),.013,BRASS,LAITON);m.boule((e*1.16,1.07,.43),(.043,.020,.043),IRON,FER,16,8)
    if DETAIL:
        for x,z in [(-.83,.39),(.31,.38),(.94,-.32)]:m.courbe([(x-.065,1.012,z),(x,1.012,z+.04),(x+.05,1.012,z+.01)],.005,STRAW,ÉTOFFE,6)

def shelf(m,mode):
    w=2.38;d=.80
    for e in (-1,1):plank(m,(e*(w/2-.07),1.22,0),(.14,2.44,d),WALNUT,2)
    plank(m,(0,1.23,-.35),(w-.18,2.34,.10),PLUM,2)
    for y in (.16,.86,1.76,2.38):plank(m,(0,y,0),(w-.10,.11,d),PINE)
    if DETAIL:
        for e in (-1,1):
            for y in (.16,.86,1.76,2.38):m.boule((e*(w/2-.07),y,.41),(.017,.017,.007),BRASS,LAITON,10,5)

def tapestry(m,mode):
    w,h=(1.34,.94) if mode==0 else (1.12,.86)
    plank(m,(0,0,-.045),(w,h,.11),DARK)
    cadre(m,0,0,.03,w-.045,h-.045,.066,PINE,profondeur=.033)
    m.taille_douce((0,0,.046),(w-.19,h-.19,.028),(PLUM,MOSS)[mode%2],ÉTOFFE,coupe=.015,k=0)
    for i in (-1,0,1):
        for j in (-1,0,1):
            x=i*(w-.24)/3;y=j*(h-.22)/3
            rr=.085;pts=[(x+rr*cos(tau*k/24)*(1+.12*cos(tau*k/6)),y+rr*sin(tau*k/24)*(1+.12*cos(tau*k/6)),.065) for k in range(25)];m.courbe(pts,.012,CREAM if (i+j)%3 else OCHRE,ÉTOFFE,8)
    if DETAIL:
        for e in (-1,1):
            for k in range(7):m.boule((e*(w/2-.10),-.28+k*.09,.065),(.007,.009,.006),BRASS,LAITON,8,4)

def home_bed(m,mode):
    w,d=(1.53,2.10) if mode==0 else (1.02,1.84)
    for e in (-1,1):
        for z in (-d/2+.095,d/2-.095):
            ht=1.28 if z<0 else .60;tour(m,(e*(w/2-.08),0,z),[(0,.055),(.06,.069),(.18,.047),(.33,.041),(ht-.12,.056),(ht,.025)],WALNUT,BOIS,22,boucher=True,nuance=.035)
        plank(m,(e*(w/2-.06),.32,0),(.13,.21,d-.14),WALNUT,2)
    for z in (-d/2+.09,d/2-.09):plank(m,(0,.32,z),(w-.15,.22,.13),WALNUT)
    plank(m,(0,.44,0),(w-.18,.11,d-.18),PINE)
    plank(m,(0,.90,-d/2+.09),(w-.15,.56,.14),MOSS,0)
    if DETAIL:
        for x in (-w*.22,0,w*.22):m.courbe([(x+.075*cos(tau*k/18),.91+.075*sin(tau*k/18),-d/2+.17) for k in range(19)],.009,STRAW,BOIS,6)
    cushion(m,(0,.601,0),w-.10,d-.16,.21,CREAM,mode)
    # quilt patches across a coherent curved surface (local skin, thickness closed).
    nx,nz=12,16;xa=-w*.47;xb=w*.47;za=-d*.19;zb=d*.43
    def pt(i,j):
        u=i/nx;v=j/nz;return(xa+(xb-xa)*u,.717-.102*abs(2*u-1)**24-.025*v**21+.004*cos(6*pi*u+v*5),za+(zb-za)*v)
    for i in range(nx):
        for j in range(nz):
            ps=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)];co=(MOSS,RED,CREAM,PLUM)[((i//3)+(j//4)+mode)%4];m.face(ps[::-1],melange(co,.98+.025*cos(i+j)),ÉTOFFE);m.face([(x,y-.012,z) for x,y,z in ps],melange(co,.88),ÉTOFFE)
    rim=[pt(i,0) for i in range(nx+1)]+[pt(nx,j) for j in range(1,nz+1)]+[pt(i,nz) for i in range(nx-1,-1,-1)]+[pt(0,j) for j in range(nz-1,-1,-1)]
    for a,b in zip(rim,rim[1:]):m.face([a,b,(b[0],b[1]-.012,b[2]),(a[0],a[1]-.012,a[2])],CREAM,ÉTOFFE)
    if DETAIL:m.courbe(rim,.006,SAND,ÉTOFFE,7)
    for x in ((-.32,.32) if mode==0 else (0,)):cushion(m,(x,.775,-d*.34),w*.39 if mode==0 else w*.68,.40,.16,CREAM,mode)

def meal(m,mode):
    m.taille_douce((0,.016,0),(.76,.032,.44),MINT,ÉTOFFE,coupe=.017,k=0)
    for e in (-1,1):
        with m.repere(e*.28,.033,.08):tour(m,(0,0,0),[(0,.041),(.02,.083),(.064,.105),(.081,.095),(.081,.080),(.029,.039)],CREAM,ÉMAIL,28,boucher=True,nuance=.03)
        m.boule((e*.28,.091,.08),(.055,.027,.049),OCHRE,PATE,20,10)
        with m.repere(e*.28,.033,-.18):tour(m,(0,0,0),[(0,.041),(.025,.056),(.138,.067),(.16,.06),(.16,.05),(.027,.038)],MOSS,ÉMAIL,24,boucher=True)
    with m.repere(0,.034,-.14):tour(m,(0,0,0),[(0,.063),(.02,.10),(.22,.109),(.28,.067),(.31,.061),(.31,.05),(.235,.044),(.07,.057)],CREAM,ÉMAIL,30,boucher=True)
    if DETAIL:cercle(m,(.114,.20,-.14),(1,0,0),(0,1,0),.075,.016,CREAM,ÉMAIL,n=22,pans=8)

def construit():
    d=Interieur(ID,'Logette des sièges retrouvés','Porte des sièges',SEUIL,DEHORS,ambiance='boutique',recul=2.42)
    d.plan.update(court='Sièges',superpose=True,largeur_entree=.90,largeur_sortie=.90,portee=3.45,accueil=1.74,regard=.11,orientation_accueil=1.33,
        eclairage={'fond':'d6bcac','ambiant':'d8c6b5','energie':.31,'brume':'d5c2ad','densite':.0016,'lueur':.32},
        axe=[[0,0],[0,-1.74],[1.30,-3.6],[1.30,-6.62],[.30,-6.62]],
        parcours=[[0,-2.62,0],[1.30,-3.60,0],[1.30,-6.62,0],[.30,-6.62,0],[-7.40,-6.62,H0],[-8.75,-6.62,H0],[-8.75,-5.15,H0],[-5.0,-5.15,H0],[-.65,-5.15,H0],[-5.0,-5.15,H0],[-8.75,-5.15,H0],[-8.75,-6.62,H0],[-7.40,-6.62,H0],[.30,-6.62,0],[1.30,-6.62,0],[1.30,-3.60,0],[0,-2.62,0],[0,-1.44,0]])
    # Logette5 off-axis door and scaled windows from the exterior cadence of L0000.
    xlo=CX-W/2+.12;xhi=CX+W/2-.12;a=-.10;b=-D+.12
    for n,y,h in ((0,0,H0-.15),(1,H0,H-.15)):
        for cote in range(4):
            cols=(-3.007,0,3.007) if cote%2==0 else (-1.566,1.566);baies=[]
            for k,u in enumerate(cols):
                if cote==0 and n==0 and k==2:continue
                xx=-u*(SX if cote%2==0 else SZ);wy=2.013*SY if n==0 else (2.31+3.287)*SY-H0
                baies.append(Baie(xx,1.235*(SX if cote%2==0 else SZ),wy,1.59*SY,'jour',f'Sieges{n}{cote}{k}',PLUM if n==0 else MOSS))
            if cote==0 and n==0:baies.append(huis(CX,DOOR_W,DOOR_H,ferme=True,modele='Sieges',couleur=PLUM))
            ox,oz,largeur,angle=((CX,a,W-.24,pi),(xhi,(a+b)/2,D-.43,pi/2),(CX,b,W-.24,0),(xlo,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,h,y=y,a=angle,baies=baies,ton=('e0c3aa','e4d3bc')[n],bois=PLUM if n==0 else MOSS,lambris=.86 if n==0 else .76,ep=.18)
    sol(d,X0,-4.05,Z1,Z0,teintes=PAV,mat=GRÈS,module=(.52,.46),joindre=.008)
    sol(d,-4.05,X1,Z1,Z0,teintes=('c8aa9a','cbb7aa','bfa99e','d3c4b8'),mat=GRÈS,module=(.45,.45),joindre=.007)
    A=.30;B=-7.40;ZS=-6.62;E=1.02
    for x0,x1,z0,z1 in [(X0,X1,ZS+E,Z0),(X0,B,ZS-E,ZS+E),(A,X1,ZS-E,ZS+E),(X0,X1,Z1,ZS-E)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=PLANKS,mat=BOIS,module=(1.68,.27),joindre=.006);poutres(d,x0,x1,z0,z1,H0-.26,ton=WALNUT,portee=1.80,aisseliers=False)
    escalier(d,A,B,ZS,1.60,H0,n=25,ouvert=False,retour=None,couleur=PLUM)
    g=d.lot('GardeSieges','Charpente')
    for z in (ZS-E+.09,ZS+E-.09):
        with g.repere((A+B)/2,H0,z):garde(g,A-B,barre=MOSS,ornes=True)
        d.bloc(((A+B)/2,H0+.53,z),(A-B,1.06,.12),plan=False)
    with g.repere(A,H0,ZS,pi/2):garde(g,2*E,barre=MOSS,ornes=True)
    d.bloc((A,H0+.53,ZS),(.12,1.06,2*E),plan=False)
    poutres(d,X0,X1,Z1,Z0,H0+H-.19,ton=DARK,portee=1.85,aisseliers=True)
    def decal(n,fn,mode,x,y,z,a=0.):d.serie(n+str(mode),(x,y,z),a,fn,mode)
    def series(n,fn,mode,x,z,y,w,dep,h,a=0.):
        decal(n,fn,mode,x,y,z,a);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+dep*s,h,w*s+dep*c))
    def loc(x,y,z,a,lx,ly,lz):return(x+cos(a)*lx-sin(a)*lz,y+ly,z+sin(a)*lx+cos(a)*lz)
    def prop(n,fn,mode,x,y,z,a,lx,ly,lz,local_a=0.):X,Y,Z=loc(x,y,z,a,lx,ly,lz);decal(n,fn,mode,X,Y,Z,a+local_a)
    def stocked(n,mode,x,z,y,a):
        series(n,shelf,mode,x,z,y,2.4,.84,2.46,a)
        for i in range(3):prop('TissusSieges',fabrics,(mode+i)%3,x,y,z,a,(i-1)*.70,.217,0)
        for i in range(5):prop('BobinesSieges',cloth_roll,(mode+i)%3,x,y,z,a,(i-2)*.40,.917,0)
        for i in range(3):prop('EchantillonsSieges',sample_book,(mode+i)%3,x,y,z,a,(i-1)*.70,1.817,0)
    def mv(spec,x,z,y,a=0.):return placer(d,spec,x,z,y,a)
    # Entrance sees a completed chair, a half-restored frame and the sample bench behind.
    series('SiegeRetrouve',chair,1,-2.85,-2.10,0,.84,.80,1.14,-pi/2)
    series('SiegeRetrouve',chair,2,-4.25,-2.10,0,1.04,.91,1.26,-pi/2)
    series('SiegeRetrouve',chair,0,-6.35,-4.70,0,.76,.76,1.16,0)
    series('TabouretSieges',footstool,0,-2.85,-3.62,0,.72,.57,.60,0)
    series('TabouretSieges',footstool,1,-4.14,-3.83,0,.85,.69,.60,0)
    stocked('RayonSieges',0,-9.48,-4.02,0,-pi/2)
    series('EtabliSieges',bench,0,-7.12,-2.72,0,2.67,1.12,1.23)
    prop('CadreAssiseSieges',seat_frame,0,-7.12,0,-2.72,0,-.58,1.012,.05)
    prop('CadreAssiseSieges',seat_frame,1,-7.12,0,-2.72,0,.47,1.012,-.06)
    prop('BobineFilSieges',spool,0,-7.12,0,-2.72,0,.97,1.012,.35)
    prop('BobineFilSieges',spool,1,-7.12,0,-2.72,0,-.12,1.012,-.36)
    mv(Meuble('banc','treteaux_banc',1.80,.43,.50,4004201,WORK),-7.12,-1.40,0)
    series('TabouretSieges',footstool,1,-8.60,-5.05,0,.85,.69,.60,0)
    mv(Meuble('table','treteaux',1.65,.91,.85,4004202,WORK),-4.85,-4.72,0)
    decal('EchantillonsSieges',sample_book,0,-4.85,.851,-4.72)
    for x,z,y,a,m in [(-6.37,-.34,2.15,pi,0),(-2.10,-.34,2.14,pi,1),(-10.23,-4.20,2.86,-pi/2,1)]:decal('MotifSieges',tapestry,m,x,y,z,a)
    # Stair landing and household: reading seat, table and two separate bunks.
    series('LitageSieges',home_bed,0,-8.45,-3.03,H0,1.57,2.15,1.32,pi)
    series('LitageSieges',home_bed,1,-5.85,-2.76,H0,1.07,1.88,1.32,pi)
    mv(Meuble('rangement','coffre',1.12,.52,.62,4004203,HOME),-6.98,-3.04,H0)
    decal('TissusSieges',fabrics,1,-6.98,H0+.622,-3.04)
    mv(Meuble('table','pied_central',1.70,1.06,.87,4004204,HOME),-2.78,-2.72,H0)
    decal('RepasSieges',meal,0,-2.78,H0+.872,-2.72)
    series('SiegeRetrouve',chair,2,-.92,-2.76,H0,1.04,.91,1.26,pi/2)
    series('SiegeRetrouve',chair,1,-4.40,-2.76,H0,.84,.80,1.14,-pi/2)
    series('TabouretSieges',footstool,0,-.92,-4.10,H0,.72,.57,.60,0)
    mv(Meuble('rangement','commode',1.43,.57,1.10,4004205,HOME),-9.60,-4.40,H0,-pi/2)
    decal('TissusSieges',fabrics,2,-9.60,H0+1.102,-4.40,-pi/2)
    mv(Meuble('table','treteaux',1.35,.72,.80,4004206,HOME),-.62,-1.25,H0,pi)
    decal('EchantillonsSieges',sample_book,1,-.62,H0+.802,-1.25,pi)
    for x,z,y,a,m in [(-6.35,-.34,H0+1.80,pi,1),(-2.12,-.34,H0+1.79,pi,0),(-10.22,-4.22,H0+2.42,-pi/2,1)]:decal('MotifSieges',tapestry,m,x,y,z,a)
    # Rugs at two occupied seating islands, separate from collision model.
    rug=d.lot('TapisSieges','Mobilier')
    for x,z,w,dep,col in [(-3.80,-2.80,3.0,2.50,RED),(-2.80,-2.74,3.2,2.18,MOSS),(-8.40,-3.02,2.15,2.67,PLUM)]:
        y=0 if col==RED else H0
        rug.taille_douce((x,y+.008,z),(w,.014,dep),col,ÉTOFFE,coupe=.008,k=0)
        for e in (-1,1):rug.taille_douce((x,y+.016,z+e*(dep/2-.15)),(w-.23,.007,.08),CREAM,ÉTOFFE,coupe=.003,k=0)
    for y,h,locs in [(0,H0,[(-2.4,-2.05),(-6.70,-2.20),(-8.64,-4.45),(-4.6,-4.3),(1.2,-5.0)]),(H0,H,[(-8.4,-2.85),(-5.55,-2.62),(-2.86,-2.7),(.30,-4.75)])]:
        for x,z in locs:
            decal('LanterneSieges',lambda m,mode:lanterne(m,.49,.512 if mode else .396,teinte='ffe2b7',fer=IRON),int(y>0),x,y+h-.70,z);d.lumiere((x,y+h-.86,z),'ffe0b6',4.4,1.75,.10)
    for x,y,z in [(-3.5,2.2,-2.2),(-7.12,2.2,-2.72),(-2.78,H0+2.0,-2.7)]:d.lumiere((x,y,z),'ffdcad',3.3,1.4,.04)
    for x,z,w,dep,y,n,e in [(-2.3,-2.55,5.1,4.6,0,'Accueil',(-1.35,-2.2)),(-7.1,-3.35,6.35,5.5,0,'Atelier',(-5.3,-2.72)),(-7.65,-3.2,5.4,4.5,H0,'Chambres',(-7.25,-4.8)),(-1.75,-2.60,6.6,4.5,H0,'Séjour',(-2.78,-4.3))]:d.piece(x,z,w,dep,nom=n,y=y,etiquette=e,sol=False)
    views=[('Entrée','arrivee',0,-1.74,0,(-3.3,.87,-2.20),71),('Assise tressée','tressage',-1.42,-2.10,0,(-2.85,.58,-2.10),59),('Fauteuil','fauteuil',-2.85,-.95,0,(-4.25,.78,-2.10),65),('Cadre nu','cadre',-5.72,-3.68,0,(-6.35,.60,-4.70),61),('Etabli','etabli',-5.30,-2.72,0,(-7.12,1.10,-2.72),60),('Cadres détail','assises-detail',-7.08,-4.01,0,(-7.12,1.07,-2.72),54),('Tissus','tissus',-7.87,-4.02,0,(-9.48,1.40,-4.02),59),('Echantillons','echantillons',-5.12,-3.70,0,(-4.85,.92,-4.72),56),('Escalier','escalier',1.30,-4.92,0,(-2.5,2.0,-6.62),70),('Palier','palier',-8.75,-6.62,H0,(-5.0,H0+1.3,-3.5),70),('Lit foyer','lit1',-7.25,-4.80,H0,(-8.45,H0+.84,-2.62),65),('Lit enfant','lit2',-4.98,-4.40,H0,(-5.85,H0+.84,-2.50),63),('Salon','repas',-2.78,-4.3,H0,(-2.78,H0+1.02,-2.72),64),('Lecture','bureau',.55,-2.30,H0,(-.62,H0+.95,-1.25),60),('Commode','linge',-8.12,-4.57,H0,(-9.6,H0+1.15,-4.4),60),('Fauteuil foyer','fauteuil-haut',.05,-4.6,H0,(-.92,H0+.76,-2.76),65)]
    for n,k,x,z,y,target,fov in views:d.repere(n,x,z,y);d.vue(k,(x,y+1.67,z),target,fov)
    return d

def verifier(d):
    assert d.plan['id']==ID and len(d.plan['volees'])==1 and len(d.plan['vues'])==16
    for n,l in d.lots.items():assert l.faces and len(l.uv2)==len(l.sommets),n
    assert max(x+w/2 for x,z,w,dep,y in d.plan['pieces'])<=CX+W/2
    assert min(x-w/2 for x,z,w,dep,y in d.plan['pieces'])>=CX-W/2
    assert min(z-dep/2 for x,z,w,dep,y in d.plan['pieces'])>=-D

def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);SCENES[SCENE]='interieurs_001'
    if '--reexport' in sys.argv[sys.argv.index('--')+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/'sources/plateau'/f'{SCENE}.blend').resolve()),load_ui=False,use_scripts=False);exporter(sortie);verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb');return
    mats=preparer();d=construit();verifier(d);objets=[o.finir(mats) for o in d.lots.values()];exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan['volees']),'sondes sur volée');livrer(SCENE,'interieurs_001',{CLE:objets},(-CX,D/2,H0),18,masques=('Appuis',));verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb')
    pi=sortie/'jeu/monde/interieurs_001_additions'/f'{CLE}.json';pi.parent.mkdir(parents=True,exist_ok=True);pi.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n',encoding='utf-8',newline='\n');print(CLE,len(objets),'lots',sum(len(l.faces) for l in d.lots.values()),'faces',flush=True)
if __name__=='__main__':main()
