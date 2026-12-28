"""Petits reliefs et deux expositions des surplombs à l'ouest de Dalhari."""
from math import cos, sin, tau, pi
import random

from botanique import limbe
from ensembles_blender import surface_pierre
from maillage import Y, ROC, ARDOISE, TRONC, PETALE, melange
from ressauts_blender import penne

CALCITE=18.
FOUGERES=("477338","729240","678243","708c32")
GRAVIERS=("aec1bf","82898a","939e9b","717476","677581","68696f","999280")


def niche(o,p,u,v,hauteur,haut):
    """Relief extérieur dans l'épaisseur de la falaise, fermé à contre-jour."""
    n=17
    r=random.Random(9734 if haut else 9714)
    anneaux=[]
    for i,(b,e) in enumerate(((0.,1.02),(.26,.967),(.61,.838),(1.,.61))):
        points=[]
        biais=sin(b*3.1)*.349+(.667 if haut else -.57)*b*b
        for j in range(n+1):
            a=j*pi/n
            k=r.uniform(.931,1.075)
            points.append(p+u*(4.32*cos(a)*e*k+biais)+Y*((hauteur-1.6)*sin(a)*k*e+1.472)
                          -v*(.43+b*6.7+r.uniform(-.17,.17)))
        points=[points[0]-Y*2.6,*points,points[-1]-Y*2.6]
        anneaux.append(points)
    for i in range(3):
        q1,q2=anneaux[i:i+2]
        for j in range(len(q1)-1):
            o.face([q1[j+1],q2[j+1],q2[j],q1[j]],
                   melange(("707a7d","576068","3a4757")[i],r.uniform(.82,1.12)),ARDOISE)
    o.face(anneaux[-1],"1f2c3b",ARDOISE)
    o.face(list(reversed(anneaux[-1])),"545554",ROC)
    o.bloc(p-v*8.24+Y*2.67,(9.08,6.74,2.04),"252f34",ARDOISE,(u,Y,v))


def suintements(o,p,u,v,hauteur,haut,ancrer):
    """Draperies de dépôt courtes dont chaque racine rencontre la pierre."""
    r=random.Random(792816 if haut else 51966)
    indices=([(-2.41,1.04),(-1.754,.977),(.34,-2.131),(1.26,-1.94),(2.49,.117)] if haut else
             [(-2.479,.812),(-.87,-1.04),(.796,-1.869),(1.054,-2.14),(2.671,.311)])
    for j,(x,z) in enumerate(indices):
        for i in range(r.randint(2,5)):
            q=p+u*(x+r.uniform(-.386,.41))+v*(z+r.uniform(-.238,.251))+Y*(hauteur-.57)
            pied=ancrer(q,-Y,1.386,.206)
            if pied is None: continue
            longueur=min(pied.y-p.y-2.37,r.uniform(.359,.613 if haut else .842))
            if longueur<.218: continue
            a=r.uniform(.056,.118)
            tons=("bdb7a1","877f75","c1c1aa","908f83") if haut else ("808c83","9ca197","828682","a1957d")
            points=[pied]
            for t in (.244,.513,.757,1.):
                points.append(pied+u*r.uniform(-.037,.033)+v*r.uniform(-.017,.02)-Y*(t*longueur))
            debut=len(o.uv2)
            o.courbe(points,(a*2.568,a*1.892,a*.923,a*.491,a*.136),r.choice(tons),ROC,9,vent=.327,lisser=True)
            for k in range(debut,len(o.uv2)):
                o.uv2[k]=(ROC,o.uv2[k][1]-CALCITE)


def racines(o,p,u,v,h,ancrer):
    """Reste de grosse racine, branches latérales et frondes à l'ombre."""
    r=random.Random(88217)
    for x,z,depart,longueur in ((-4.72,1.93,6.39,4.914),(-3.67,1.04,6.49,2.08),
                                (-2.45,1.77,6.76,1.718),(3.42,1.12,6.08,2.94),(5.09,2.12,5.01,4.96)):
        q=ancrer(p+u*x+v*z+Y*depart,v,3.8,.128)
        if q is None: continue
        noeuds=23
        points=[q]
        largeurs=[.149 if longueur>4. else .082]
        for i in range(1,noeuds+1):
            t=i/noeuds
            a=q+u*(.29*sin(5.47*t)+.134*sin(14.03*t))-Y*(longueur*t)
            surface=ancrer(a,v,.946,-.059)
            k=surface if surface is not None else a+v*.214
            points.append(k.lerp(points[-1],.21))
            largeurs.append(largeurs[0]*(1.-.91*t)**1.496)
        o.courbe(points,largeurs,"5a442c",TRONC,9,lisser=True)
        for i in (2,4,8,11,14,18,21):
            q=points[i]
            w=r.choice((-1,1))
            end=q+u*(w*r.uniform(.321,.896))+v*.114-Y*r.uniform(.391,1.072)
            milieu=q.lerp(end,.48)+Y*.125
            o.courbe([q,milieu,end],(.048,.029,.008),"775637",TRONC,5)
            for j in range(1,9):
                t=j*.117
                a=q.lerp(milieu,2*t) if t<.5 else milieu.lerp(end,t*2.-1.)
                s=1 if j%2 else -1
                d=(u*(s*.645)+v*.42-Y*r.uniform(.37,.95))*r.uniform(.123,.306)
                limbe(o,a,d,v+Y*.23,d.length*.383,r.choice(FOUGERES),"coeur",0)


def bouquets(o,p,u,v,haut,ancrer):
    """Fougères contre la paroi boisée. Plus haut les hampes plient au jour."""
    r=random.Random(71458 if haut else 86279)
    for k in (-1,1):
        for i in range(14):
            z=r.uniform(.454,5.68 if haut else 6.37)
            x=r.uniform(2.62 if z<4.2 else 3.42,5.63)
            if haut:
                centre_x,centre_z=((3.183,1.984),(4.606,4.282),(3.948,1.21))[i%3]
                if (i%3==2 and k==-1) or (i%3==0 and k==1 and i>6): continue
                x=centre_x+r.uniform(-.683,.728)
                z=centre_z+r.uniform(-.732,.894)
            elif i<3 and k==1:
                z-=2.613
                x=r.uniform(2.78,3.54)
            q=p+u*(k*x)+v*z
            b=ancrer(q,Y,.681,.094)
            if b is None: b=q-Y*.041
            if haut:
                perchee=b.y-p.y>.085
                if perchee and i%2: continue
                taille=r.uniform(.49,.919) if i%4 or perchee else r.uniform(.97,1.31)
                for j in range(r.randint(7,14)):
                    a=tau*j/13+r.uniform(-.2,.2)
                    e=u*cos(a)+v*sin(a)
                    d=(e*r.uniform(.2,.49)+Y*r.uniform(.23,.569))*taille
                    limbe(o,b,d,Y-e,r.uniform(.024,.043)*taille,
                          r.choice(("537537","7e933c","839449","8f9647")),"ovale",0,.19,.246)
                if (perchee and i%4) or (i+k)%5==0: continue
                for j in range(r.randint(1,4)):
                    a=r.uniform(-1.66,1.756)
                    d=u*sin(a)+v*cos(a)
                    t=b+(Y*r.uniform(.437,.768)+d*r.uniform(.105,.37))*taille
                    q1=t.lerp(b,.41)+Y*.122
                    o.courbe((b,q1,t),(.012,.008,.004),"5a762d",TRONC,5)
                    teinte=r.choice(("f0b467","f8ecbf","eaaaa3","f9d99b"))
                    for m in range(6):
                        b0=tau*m/6+a
                        e=u*cos(b0)+v*sin(b0)
                        a0=(e*.846-Y*.571+v*.36)*r.uniform(.064,.103)*(.63+.44*taille)
                        limbe(o,t,a0,Y+e*.47,.041,teinte,"petale",0,.176,.162,.169,PETALE)
                    o.fut(t-Y*.043,t+Y*.026,.024,.021,"efad4b",PETALE,7)
            else:
                for j in range(5 if i%2 else 7):
                    a=tau*(j+r.uniform(-.24,.24))/6
                    penne(o,r,b,u*cos(a)+v*sin(a),r.uniform(.622,1.142),r.choice(FOUGERES))


def couvrir(o,p,u,v,h,haut,debut):
    # Le dernier dégagement d'herbe est laissé à la prairie. Aucun ajout
    # au centre du passage, hormis des graviers à fleur de sol.
    ancrer=surface_pierre(o,debut)
    suintements(o,p,u,v,h,haut,ancrer)
    if not haut: racines(o,p,u,v,h,ancrer)
    bouquets(o,p,u,v,haut,ancrer)
    r=random.Random(71891 if haut else 5819)
    for j in range(241):
        x,z=r.uniform(-3.97,3.97),r.uniform(-4.2,5.6 if haut else 8.82)
        b=r.uniform(.046,.137) if abs(x)>2.58 else r.uniform(.031,.084)
        q=p+u*x+v*z
        o.boule(q-Y*(.193*b),(.969*b,b*.456,.713*b),r.choice(GRAVIERS),ROC,6,3)
    return ancrer
