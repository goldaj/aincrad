"""Jardins du 008. Les ouvertures, les appuis et les essais lisent les mêmes plans."""
from math import ceil,cos,pi,sin

EAU=.55
SITES={
    # Plan local du 006. Une ligne rejoint une terrasse sur la normale à son bord.
    # Pour chaque entrée, le premier point reste sous le terrain sur toute sa largeur.
    "Ponant":(
        (0.,771.,0.),
        [(-184.,-168.,-8.,8.,2.278),(-210.,-198.,-5.,5.,1.623)],
        [(3.54,[(-150.,1.545,0.),(-156.8,2.278,0.)]),
         (3.54,[(-156.8,2.278,0.),(-168.,2.278,0.)]),
         (2.68,[(-176.,2.278,-8.),(-176.,2.278,-12.),(-184.,2.122,-17.),
                (-196.,1.798,-17.),(-204.,1.623,-11.),(-204.,1.623,-5.)]),
         (2.68,[(-176.,2.278,8.),(-176.,2.278,12.),(-184.,2.122,17.),
                (-196.,1.798,17.),(-204.,1.623,11.),(-204.,1.623,5.)])],
        (0,)),
    "Levant":(
        (0.,760.,0.),
        [(182.,196.,-7.5,7.5,7.751),(221.,237.,-11.,11.,2.114)],
        [(3.94,[(151.,7.033,0.),(159.,7.751,0.)]),
         (3.94,[(159.,7.751,0.),(182.,7.751,0.)]),
         (3.17,[(196.,7.751,-4.76),(206.5,4.931,-4.76),(210.5,4.931,-4.76),
                (221.,2.114,-4.76)]),
         (3.17,[(196.,7.751,4.76),(206.5,4.931,4.76),(210.5,4.931,4.76),
                (221.,2.114,4.76)])],(0,)),
    "Echancrure":(
        (0.,-220.,0.),
        [(-3589.,-3578.,-6.,6.,14.448),(-3559.,-3552.,-7.,7.,8.932),
         (-3529.,-3515.,-12.,12.,2.563)],
        [(3.86,[(-3607.,13.713,0.),(-3597.,14.448,0.)]),
         (3.86,[(-3597.,14.448,0.),(-3589.,14.448,0.)]),
         (3.79,[(-3578.,14.448,0.),(-3559.,8.932,0.)]),
         (2.89,[(-3552.,8.932,-4.46),(-3541.,5.784,-4.46),(-3539.,5.784,-4.46),
                (-3529.,2.563,-4.46)]),
         (2.89,[(-3552.,8.932,4.46),(-3541.,5.784,4.46),(-3539.,5.784,4.46),
                (-3529.,2.563,4.46)])],(0,)),
}
LIGNES={"Ponant":(-5.46,-150.,771.),"Levant":(5.46,151.,760.),
        "Echancrure":(-3744.,-3607.,-220.)}
BAIES=(267.,353.,459.,531.,638.,707.,765.5,843.,950.)
PAIRES=(246.,315.,404.,494.,587.,676.,738.,792.,896.,985.,1047.,1099.,1141.)
# À l'est, la deuxième voie passe sous la latitude de la tête des haies.
AXE=(174.,1175.)


def seuils(carte):
    haies=[q for q in carte["formes"] if q[0]=="haie"]
    if haies!=[["haie",4,[[x,1010],[x,510],[x,220]]] for x in (-28,28)]:
        raise ValueError("Mail du 008 · haies à recaler")
    for _,l,trace in haies:
        x=trace[0][0]
        a=trace[-1][-1]
        for z in (*BAIES,trace[0][-1]):
            e=11.9 if z==765.5 else (0. if z==1010 else 4.32)
            yield x,l,a,z-e
            a=z+e


def visite(sol,nom):
    """Ligne par le milieu des terrasses et deux côtés de la boucle finale."""
    (_,z,_),_,lignes,_=SITES[nom]
    x,b,_=LIGNES[nom]
    solnu=[(x+(b-x)*i/n,sol.hauteur(x+(b-x)*i/n,z),z) for n in (ceil(abs(b-x)/.497),)
           for i in range(n+1)]
    base=[]
    for i,(_,trace) in enumerate(lignes[:-2]):
        for x,y,t in trace[int(i==0):]:
            if not base or base[-1]!=(x,y,z+t):base.append((x,y,z+t))
    point=base[-1]
    u=-1 if nom=="Ponant" else 1
    a,b=[[(x,y,z+t) for x,y,t in v] for _,v in lignes[-2:]]
    if u<0:
        q=[(a[0][0],point[1],z)]
        l=[(a[-1][0],a[-1][1],z)]
    else:
        for ligne in (a,b):
            x,y,t=ligne[0]
            ligne.insert(0,(x-2.,y,t))
            x,y,t=ligne[-1]
            ligne.append((x+(6.467 if nom=="Levant" else 8.),y,t))
        q=[(a[0][0],point[1],z)]
        l=[(a[-1][0],a[-1][1],z)]
    return solnu,base+q+a+l+b[::-1]+q+[point]


def rivage(sol,c,t):
    """Recherche le trait d'eau du vrai terrain au lieu de planter sur l'ellipse."""
    _,x,z,rx,rz,a=c
    a*=pi/180
    u,v=rx*cos(t),rz*sin(t)
    dx,dz=u*cos(a)-v*sin(a),u*sin(a)+v*cos(a)
    inf,sup=.51,1.52
    def p(k):return x+dx*k,z+dz*k
    if not sol.hauteur(*p(inf))<EAU<sol.hauteur(*p(sup)):
        raise ValueError("Absence de rive " + str((x,z,t)))
    for _ in range(13):
        m=(inf+sup)*.5
        if sol.hauteur(*p(m))>EAU:sup=m
        else:inf=m
    return *p((inf+sup)*.5),dx, dz
