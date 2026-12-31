# Original geometry generator: no asset library or copyrighted source.
from math import sin,cos,pi,tau,sqrt,isfinite
import random as _bot_random

def petale_maillage(longueur,largeur,cambrure,epaisseur,*,n=8,k=6,base=.18,pointe=.06,angle=0.,inclinaison=0.,seed=0):
    """Closed volumetric petal, dimensions metres. No collapsed tip.
    Returns positions, oriented quads. Distinct axes and shape per petal.
    Long axis radial X rotated about Y, thickness/curvature chiefly Y.
    """
    if not (all(isfinite(v) for v in (longueur,largeur,cambrure,epaisseur,base,pointe,angle,inclinaison)) and longueur>0 and largeur>0 and 0<epaisseur<largeur*.25 and n>=3 and k>=3 and 0<base<1 and 0<pointe<1):raise ValueError('invalid petal parameters')
    vs=[];faces=[];rng=_bot_random.Random(seed);asym=rng.uniform(-.07,.07)
    for layer in (1,-1):
        for i in range(n+1):
            t=i/n; envelope=(base*(1-t)+pointe*t)+(1-max(base,pointe))*sin(pi*t)**.65
            for j in range(k+1):
                v=2*j/k-1; x=longueur*t; z=largeur*.5*envelope*v + largeur*asym*sin(pi*t)
                y=cambrure*(.48*t*t+ .30*sin(pi*t)+.25*(v*v)*sin(pi*t))+layer*epaisseur*.5
                xr=x*cos(inclinaison)-y*sin(inclinaison);yr=x*sin(inclinaison)+y*cos(inclinaison)
                vs.append((xr*cos(angle)-z*sin(angle),yr,xr*sin(angle)+z*cos(angle)))
    stride=(n+1)*(k+1);ix=lambda i,j:i*(k+1)+j
    for i in range(n):
        for j in range(k):
            q=[ix(i,j),ix(i,j+1),ix(i+1,j+1),ix(i+1,j)];faces.append(q);faces.append([v+stride for v in reversed(q)])
    edges=[ix(0,j) for j in range(k+1)]+[ix(i,k) for i in range(1,n+1)]+[ix(n,j) for j in range(k-1,-1,-1)]+[ix(i,0) for i in range(n-1,0,-1)]
    for a,b in zip(edges,edges[1:]+edges[:1]):faces.append([b,a,a+stride,b+stride])
    return vs,faces

def poser_petale(m,origin,longueur,largeur,cambrure,epaisseur,col,mat,**kw):
    v,f=petale_maillage(longueur,largeur,cambrure,epaisseur,**kw)
    x,y,z=origin
    for q in f:m.face([(x+v[i][0],y+v[i][1],z+v[i][2]) for i in q],col,mat)

def fleur_ouverte(m,centre,rayon,*,anneaux,coeur,palette,mat,graine=0):
    """Several rings of individually profiled solid petals. Ring parameters
    (count,length ratio,width ratio,cup ratio,vertical offset ratio)."""
    rng=_bot_random.Random(graine);x,y,z=centre
    for j,ring in enumerate(anneaux):
        count,l,w,c,dy,*tilt=ring
        inc=tilt[0] if tilt else 0.
        if count<3:raise ValueError('petal ring must have at least three petals')
        for i in range(count):
            a=tau*(i+.48*j)/count+rng.uniform(-.025,.025);rad=rayon*.12
            poser_petale(m,(x+rad*cos(a),y+rayon*dy,z+rad*sin(a)),rayon*l*rng.uniform(.91,1.05),rayon*w*rng.uniform(.94,1.06),rayon*c,rayon*.026,palette[(i+j)%len(palette)],mat,angle=a,inclinaison=inc,n=7,k=5,seed=graine+i*17+j*97)
    m.boule((x,y+rayon*.065,z),(rayon*.22,rayon*.12,rayon*.22),coeur,mat,16,8)
    for i in range(9):
        a=i*tau/9;m.boule((x+rayon*.13*cos(a),y+rayon*.16,z+rayon*.13*sin(a)),(rayon*.035,rayon*.055,rayon*.035),coeur,mat,8,5)
