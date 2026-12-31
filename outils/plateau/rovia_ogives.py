"""Tailles de pierre à deux centres, meneaux et couvertures d'ardoise."""
from fabrique_blender import *
from rovia_pavillon import colonne

ALBATRE="f4f2e9"
IVOIRIN="fffaed"
JOINT="aaaeb4"
RETOMBEE="abb5bd"
NEIGE="fff5f1"
LIS="fff7d9"
CREUX="6d7080"
NACRE="d6dadf"
LEAD="41455d"
TOITS=["556178","5c6678","4e5e6f","4c576e"]
FER_DORE="c49a63"
OPALE=["7db7c7","4489a6","729cc8","5876a5","cca075","db9571","ffcd84","ffedb9"]


def ogive(p,u,r,h,n=12):
    """Deux arcs équilatéraux tangents aux jambages, mis à l'échelle."""
    def demi(t):
        phi=t*pi/3.
        return (2.*cos(phi)-1.)*r,2.*sin(phi)*h/sqrt(3.)
    gauche=[p-u*x+Y*y for x,y in (demi(i/n) for i in range(n))]
    droite=[p+u*x+Y*y for x,y in (demi(i/n) for i in reversed(range(n+1)))]
    return gauche+droite


def arc(o,p,u,v,r,h,epaisseur,profondeur,ton=ALBATRE,n=11,mat=GRÈS):
    front=ogive(p,u,r,h,n)
    dos=ogive(p,u,r+epaisseur,h+epaisseur*1.429,n)
    for i in range(2*n):
        a,b,c,d=front[i],front[i+1],dos[i+1],dos[i]
        n0=v*(profondeur*.5)
        for t in (n0,-n0):
            o.face([a+t,b+t,c+t,d+t],ton,mat)
        o.face([a+n0,b+n0,b-n0,a-n0],melange(ton,.891),mat)
        o.face([c+n0,d+n0,d-n0,c-n0],ton,mat)
    return front


def verriere(o,p,u,r,h,b,teinte,mat=LAMPE,n=13):
    v=u.cross(Y)
    # Le maillage suit le profil des meneaux. Aucun rectangle de vitrage
    # ne dépasse sur les angles de la pierre.
    o.face([p-u*r,p+u*r,p+u*r+Y*b,p-u*r+Y*b],teinte,mat)
    points=ogive(p+Y*b,u,r,h,n)
    for a,c in zip(points,points[1:]):
        o.face([p+Y*b,a,c],teinte,mat)


def trefle(o,p,u,v,r,ton,n=4):
    q=p+v*.056
    for i in range(n):
        a=tau*i/n
        b=q+(u*cos(a)+Y*sin(a))*r*.564
        disque(o,b,v,.418*r,.062,ton,ÉMAIL,12)
        anneau(o,b+v*.05,u,Y,r*.417,max(.017,.046*r),ALBATRE,GRÈS,13)
    disque(o,q+v*.063,v,.186*r,.098,FER_DORE,LAITON,10)


def fenetre(o,p,u,w,h,haut,clair,style):
    v=u.cross(Y)
    r=w*.5
    axes=u,Y,v
    b=p+Y*h
    teinte=["e0a76d","ffbd6d","e99d5d","fac98f"][style%4] if clair else ["65718e","5b6989","59697a"][style%3]
    verriere(o,p+v*.034,u,r,haut,h,teinte,LAMPE if clair else ÉMAIL,10)
    arc(o,b+v*.097,u,v,r,haut,.162,.254,NACRE)
    arc(o,b+v*.114,u,v,r+.174,haut+.249,.08,.431,IVOIRIN)
    # Deux foyers sous l'oculus et double filet de laiton.
    for s in (-1.,1.):
        q=p+u*s*(r+.09)
        o.bloc(q+v*.102+Y*h*.5,(.191,h,.314),ALBATRE,GRÈS,axes)
        colonne(o,q+v*.231,h,.093 if w<2.1 else .126,IVOIRIN,False)
        if style in (1,3):
            o.bloc(p+u*s*(r*.54)+v*.072+Y*h*.5,(.041,h,.068),LEAD,FER,axes)
        if w>1.63:
            a=b+u*s*r*.497+v*.156
            o.courbe(ogive(a,u,r*.472,haut*.486,7),.051,IVOIRIN,GRÈS,5)
    o.bloc(p+Y*h*.5+v*.131,(.101,h,.196),ALBATRE,GRÈS,axes)
    for f in (.227,.618,.973):
        o.bloc(p+Y*h*f+v*.087,(w,.061,.071),LEAD,FER,axes)
    if w>1.63:
        q=b+Y*haut*.493+v*.129
        r0=r*.301
        disque(o,q,v,r0,.112,OPALE[style%4],ÉMAIL,13)
        anneau(o,q+v*.068,u,Y,r0,.064,IVOIRIN,GRÈS,19)
        trefle(o,q+v*.062,u,v,r0*.849,LIS,3+style%2)
    for y,t,e,l,ton in [(-.236,.187,.31,.544,NACRE),(-.082,.159,.59,.831,IVOIRIN)]:
        o.bloc(p+v*.143+Y*y,(w+l,t,e),ton,GRÈS,axes)


def rose(o,p,u,rayon,nb=12):
    v=u.cross(Y)
    disque(o,p,v,rayon,.204,"384965",ÉMAIL,64)
    for m,ep,col in [(1.,.092,ALBATRE),(.954,.036,OR),(.921,.043,CREUX),(.856,.039,ALBATRE),
                     (.307,.04,IVOIRIN),(.25,.023,OR)]:
        anneau(o,p+v*.17,u,Y,rayon*m,rayon*ep,col,GRÈS if col!=OR else LAITON,64)
    for i in range(nb):
        phi=i*tau/nb
        z=u*cos(phi)+Y*sin(phi)
        a=Y*cos(phi)-u*sin(phi)
        b=p+v*.201+z*(.59*rayon)
        teinte=OPALE[(i%2)+2]
        q=[b+(z*.238*cos(tau*j/15)+a*.119*sin(tau*j/15))*rayon for j in range(15)]
        for j in range(15): o.face([q[j],q[j-1],b+v*.042],teinte,ÉMAIL,vent=2.75,uv=[(.0,.0),(.0,1.),(1.,.5)])
        o.courbe(q+[q[0]],.021*rayon,ALBATRE,GRÈS,6)
        o.poutre(p+v*.163+z*.269*rayon,p+v*.167+z*.84*rayon,.033*rayon,OR,LAITON)
        sect=(phi+pi/nb)
        q=p+v*.181+(u*cos(sect)+Y*sin(sect))*.761*rayon
        disque(o,q,v,.081*rayon,.162,OPALE[6 if i%2 else 4],LAMPE,10)
        anneau(o,q+v*.101,u,Y,.079*rayon,rayon*.013,LIS,GRÈS,10)
    disque(o,p+v*.137,v,.248*rayon,.134,"cd6e57",ÉMAIL,24)
    rosace(o,p+v*.316,u,Y,.233*rayon,OPALE[7],LAMPE,8)
    disque(o,p+v*.368,v,.041*rayon,.138,"e8b044",LAITON,21)


def fleche(o,p,r,h,n,teinte,angle=0.):
    for j in range(n):
        a,b=[radial(angle+tau*(j+i)/n) for i in (0,1)]
        def pointe(t,d):
            return p+Y*t*h+d*(r*(.031+.852*(1.-t)+.117*(1.-t)**4))
        for t,q in [(0.,.098),(.098,.212),(.212,1.)]:
            o.face([pointe(t,a),pointe(t,b),pointe(q,b),pointe(q,a)],
                   melange(teinte,1.+.037*cos(6.32*j)),ARDOISE)
        o.courbe([pointe(t,a) for t in (0.,.098,.212,1.)],max(.036,.012*r),JOINT,CUIVRE,6)
    for t,col in [(.0,LEAD),(.061,FER_DORE)]:
        a=r*(.031+.852*(1.-t)+.117*(1.-t)**4)
        o.fut(p+Y*(h*t-.091),p+Y*(h*t+.086),a+.143,a+.138,col,
              ARDOISE if t==.0 else LAITON,n,True,angle=angle)
    q=p+Y*h
    o.boule(q,(.061*r,.077*r,.061*r),OR,LAITON,9,5)
    o.fut(q,q+Y*.187*h,.026*r,.016,OR,LAITON,8)


def pinacle(o,p,w,h):
    o.bloc(p+Y*h*.248,(w,h*.496,w),ALBATRE,GRÈS)
    for k in (.043,.296,.497):
        o.bloc(p+Y*h*k,(w*1.189,.028*h,w*1.189),IVOIRIN,GRÈS)
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        q=p+Y*h*.174+v*w*.514
        o.bloc(q+Y*.081*h,(w*.41,h*.172,.114),JOINT,GRÈS,equerre(u))
        o.face([q+Y*h*.164-u*w*.237,q+Y*h*.164+u*w*.237,q+Y*h*.268],JOINT,GRÈS)
    fleche(o,p+Y*h*.519,w*.883,h*.461,4,TOITS[2],pi*.25)


def ferronnerie(o,p,u,w,h):
    """Un panneau de jardin forgé, barreaux à volutes et pointes de laiton."""
    v=u.cross(Y)
    axe=u,Y,v
    m=round(w/.219)
    for i in range(m):
        q=p+u*w*((i+.5)/m-.5)
        z=h+.267*(cos(pi*((i+.5)/m-.5))**2)
        o.bloc(q+Y*z*.5,(.039,z,.052),FER_NOIR,FER,axe)
        o.fut(q+Y*z,q+Y*(z+.161),.064,.002,OR,LAITON,6)
        if i%2==0 and i>0:
            anneau(o,q+Y*h*.721+v*.04,u,Y,.173,.018,FER_NOIR,FER,12)
    for f in (.116,.666,.87):
        o.bloc(p+Y*f*h,(w,.063,.071),FER_NOIR,FER,axe)
