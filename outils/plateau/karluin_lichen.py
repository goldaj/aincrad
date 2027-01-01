"""Champ de pierres jointées, plages de mousse et rangs de murs écroulés.

La pose suit deux axes par baie, dans le repère du jeu. L'empreinte
irrégulière des plages sert de masque. Les UV se raccordent entre blocs
et continuent sur la retombée par sa distance au bord du lit de pose.
"""
from karluin_ouvrages import *
from karluin_verger import brassee

JAUNE_LICHEN=("838e45","a1933c","908537","6b793a","848146")
VERT_MOUSSE=("48613c","466142","3d603e","4e5936","697437","5a6e3a")
FOUGERES=("4d743e","657d41","759246","55793b","406742","739544")
PAREMENT=("838287","6f747e","747682","71737f","85816c","827575","877e73")


def nappe(o,p,u,v,a,b,ton,r,n=13):
    """Petit tapis polygonal, appuyé contre une face de pierre."""
    phase=r.random()*tau
    plan=[]
    uv=[]
    for i in range(n):
        k=phase+tau*i/n
        f=r.uniform(.724,1.)
        x,z=a*cos(k)*f,b*sin(k)*f
        t=p+u*x+v*z
        plan.append(t)
        uv.append((t.dot(u)*.863,t.dot(v)*.863))
    # Les bords concaves ne sont pas triangulés en travers du lobe.
    centre=(p.dot(u)*.863,p.dot(v)*.863)
    for i in range(n):
        o.face([p,plan[i-1],plan[i]],ton,MOUSSE,[centre,uv[i-1],uv[i]])


def lisiere(o,f,p,u,l,e,r,pleine=False,tons=VERT_MOUSSE):
    """Rive cassée et quelques touffes contre l'arête intérieure."""
    v=u.cross(Y)
    n=max(1,round(l/.753))
    a=p-u*(l*.5)
    b=a
    coude=[0.,0.]
    cote=a.dot(u)
    couleur=r.choice(tons)
    for i in range(n+1):
        t=a+u*(l*i/n)
        q=t+v*(e*.5)
        coupe=[r.uniform(.018,e*.268 if not pleine else e*.471),
               r.uniform(.061,e*.313 if not pleine else e*.541)]
        j=q-v*coupe[0]
        if i:
            x,y=b.dot(u),q.dot(u)
            o.face([b,q,j,b-v*coude[0]],couleur,MOUSSE,
                   [(x,cote),(y,cote),(y,cote+coupe[0]),(x,cote+coude[0])])
            o.face([b-Y*coude[1],q-Y*coupe[1],q,b],couleur,MOUSSE,
                   [(x,cote-coude[1]),(y,cote-coupe[1]),(y,cote),(x,cote)])
            if f and r.random()<.473:
                brassee(f,j+Y*.037,r.uniform(.287,.891),FOUGERES,r,.417,r.randint(6,13),True)
        b,coude=q,coupe


def vestige(o,d,f,c,p,u,sommets,e,r,*,pas=2.341,haut=.819,vert=VERT_MOUSSE):
    """Mur traversé par les vides explicitement inscrits dans le profil."""
    v=u.cross(Y)
    for i,n in enumerate(sommets):
        if not n: continue
        a=p+u*(i+.5)*pas
        h=haut*n
        if c: c.bloc(a+Y*(h*.5-.144),(pas-.023,h+.232,e-.034),PIERRE,PLEIN,equerre(u))
        o.bloc(a+Y*(h*.5-.28),(pas-.02,h+.361,e-.181),melange(PAREMENT[1],.664),BLOC,equerre(u))
        for k in range(n):
            t=a+Y*((k+.5)*haut)
            brise=k==n-1
            r0=r.uniform(.191,.361) if brise else .113
            if (i+k)%3:
                moellon(o,t,pas-.026,haut-.017,e,u,r.choice(PAREMENT),r0,r.random())
            else:
                x=r.uniform(.344,.761)
                for w,z in ((x,x-1.),(1.-x,x)):
                    moellon(o,t+u*(z*pas*.5),pas*w-.018,haut-.018,e+.021,u,r.choice(PAREMENT),r0*.767,r.random())
            if not k or r.random()<.172:
                s=-1 if r.random()>.5 else 1
                nappe(d,t+v*s*(e*.5+.013),u*s,Y,r.uniform(.24,.71)*pas,.43*haut,
                      r.choice(vert),r,11)
        for s in (-1,1):
            t=a+Y*(h+.009)
            lisiere(o,f,t,u*s,pas-.029,e+.041,r,n<4,vert)
            if n>2 and r.random()<.324:
                lierre(d,t+v*s*e*.5,u*s,v*s,r,h*r.uniform(.438,.981),pas*.913,vert,3)
            if r.random()<.684:
                brassee(f,a+v*s*(e*.5+.101)+Y*.183,r.uniform(.373,.967),FOUGERES,r,.69,11,True)
            if r.random()<.522:
                q=a+v*s*(e*.5+.341)
                nappe(d,q+Y*.046,u*s,-v*s,1.091,.684,r.choice(vert),r)


def calade(o,d,p,u,l,e,r,*,pas=1.389,tons=PAREMENT,vert=VERT_MOUSSE):
    """Un chemin de pierres irrégulières entre des angles plus humides."""
    v=u.cross(Y)
    n,m=max(2,round(l/pas)),max(2,round(e/(.764*pas)))
    for i in range(m):
        z=e*((i+.5)/m-.5)
        x0=-l*.5
        for j in range(1,n+1):
            x1=l*(j/n-.5)+(0. if j==n else pas*((i%2-.5)*.371+r.uniform(-.177,.177)))
            x=(x0+x1)*.5
            w=x1-x0
            x0=x1
            t=p+u*x+v*z
            # Le bord du carré, dont les joints s'ouvrent davantage.
            poids=((x/l)**2+(z/e)**2)*2.
            y=r.uniform(.017,.046)
            efface=r.random()<poids*.418
            ton=r.choice(vert if efface else tons)
            if efface:
                pale(o,t+Y*.015,u,-v,w-.022,e/m-.029,ton,MOUSSE)
            else:
                moellon(o,t+Y*(y-.094),w-.027,.188,e/m-.031,u,ton,.049,r.random())
            if r.random()<poids*.637:
                nappe(d,t+Y*(y+.017),u,-v,r.uniform(.236,.967)*w,e/m*.483,r.choice(vert),r,11)
