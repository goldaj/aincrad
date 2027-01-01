"""Le croissant oriental d'Usco. Les chutes se lisent depuis les pontons."""
from fabrique_blender import *
from rovia_corniches import groupe, rideau, etager
from rovia_ramees import arbre
from profil_chute import jets
from relief_jeu import Relief


# Abscisse sur la rive, cote relative, largeur, portée aval, déversoirs.
# Trois bassins suspendus successifs au nord, deux falaises massives au sud.
CHUTES=(
    (1561.,38.7,2.671,6.42,()),
    (1580.,54.7,4.24,7.23,((22.89,8.52,1.336),)),
    (1592.,66.7,6.21,6.74,((42.26,9.37,1.102),(26.42,7.561,1.311))),
    (1603.,57.28,1.713,6.642,()),
    (1618.,48.61,2.643,7.662,()),
    (1627.,59.719,3.376,7.715,()),
    (1638.,60.67,10.367,9.21,((32.24,10.16,1.315),)),
    (1648.,51.241,2.132,5.48,()),
    (1678.,40.71,3.973,5.891,()),
    (1685.,42.165,4.441,7.121,()),
    (1702.,37.94,3.54,8.482,((12.71,9.314,1.53),)),
    (1737.,41.172,6.667,8.53,()),
    (1752.,28.712,1.447,4.614,()),
)

CRETE=((1523.,38.4),(1553.,51.),(1561.,61.),(1576.,69.),(1594.,81.4),
       (1607.,75.13),(1618.,63.),(1634.,71.6),(1649.,67.09),(1661.,51.42),
       (1672.,63.71),(1684.,57.35),(1697.,52.85),(1726.,60.03),
       (1746.,58.96),(1755.,46.79),(1775.,57.614),(1796.,43.))


def altitude(z):
    for (a,y),(b,h) in zip(CRETE,CRETE[1:]):
        if a<=z<=b:return y+(h-y)*(z-a)/(b-a)
    raise ValueError(f"En dehors du croissant · {z}")


def est(terrain,z):
    t=terrain.rive(-2004.,z,1.,0.,266.)
    if not t: raise ValueError(f"Pas de rivage à {z}")
    return t[0]


def cimes(g,p,u,w,d,r,arbuste):
    """Le dernier épaulement est boisé. Les silhouettes dépassent la crête
    de quelques mètres. Les arbres du premier plan restent seuls sur le lac.
    """
    v=Y.cross(u)
    for k in range(5):
        e=r.uniform(2.423,4.869)
        q=p+v*w*r.uniform(-.412,.412)+u*d*r.uniform(-.219,.334)
        g.pose("frondes","Canop%d"%r.randrange(6),q-Y*e*.147,r.uniform(.0,tau),
               (e*1.445,e*r.uniform(.477,.874),e),718)
    if arbuste:
        a=r.uniform(.0,tau)
        arbre(g,None,p-Y*1.473,a,r.uniform(1.071,1.772),r.choice([2,3]),
              r.uniform(.947,1.317),False,633)


def falaise(g,t,r):
    # Le creux au milieu de la rive laisse voir un second versant,
    # moins contrasté. Aucun déversoir ne sort d'une dalle de la cime.
    for i in range(47):
        z=1538.+i*5.31
        x=est(t,z)
        h=altitude(z)
        a=pi+r.uniform(-.271,.22)
        p=point(x,0.,z)
        for k in range(2):
            dx=12.78+29.16*k+r.uniform(-3.81,5.14)
            w=r.uniform(8.68,16.414)
            d=r.uniform(16.312,23.442)
            sommet=h-(12.31 if k==0 else .0)+r.uniform(-2.187,2.411)
            base=max(-1.,min(sommet-9.,t.hauteur(x+dx,z)-9.76))
            q=p+X*dx+Y*base
            if k==0:groupe(g,q-Y*12.193,a,(w*1.232,17.356,d*1.266),r,False)
            groupe(g,q,a,(w,sommet-base,d),r,False)
            cimes(g,q+Y*(sommet-base),radial(a),w,d,r,(i+k)%3==0)
            if (i+k)%5==0:
                g.pose("torrents","Brumisation",p+X*(dx-15.)+Y*(sommet-4.9),
                       a+r.random(),(23.61,6.471,17.87),672)
        # Les falaises basses sont creusées au débouché des décharges.
        if any(abs(z-z0)<.713*w+4.183 for z0,_,w,_,_ in CHUTES):
            continue
        a=pi+r.uniform(-.487,.451)
        for j in range(2):
            sommet=h*(.357+.211*j)+r.uniform(-4.473,4.167)
            w=r.uniform(6.383,11.413)
            d=r.uniform(10.318,18.44)
            q=p+X*(j*6.831-4.241)-Y*1.861
            groupe(g,q,a,(w,sommet+1.66,d),r,True)
            cimes(g,q+Y*(sommet+1.44),radial(a),w,d,r,i%6==0)
        if i%2==0:
            q=p-X*11.643-Y*1.431
            groupe(g,q,a,(6.14,8.415,6.85),r,True)


def cascade_usco(g):
    t=Relief(g.cible)
    cle="amont_du_croissant"
    vasques=g.lot(cle,"CornichesDuCroissant")
    eaux=g.lot(cle,"EauxDuCroissant")
    c=g.contact(cle,"VasquesDuCroissant")
    falaise(g,t,Random(165418))
    for z,h,w,jet,perrons in CHUTES:
        r=Random(int(z)*377)
        # La dernière nappe tombe dans l'eau, en avant de la rive de terre.
        # Chaque épaulement repose sur le précédent jusqu'au fond du lac.
        profil=jets(h,w,jet,perrons)
        pied=min(est(t,z+s*w*.56) for s in (-1,0,1))-10.77
        p=point(pied+profil[-1].origine,1.,z)
        for l in profil:
            q=p-X*l.origine
            d=max(l.replat+3.517,12.615)
            largeur=l.largeur+5.661
            groupe(g,q+X*(d*.57)-Y*2.174,pi,(largeur,l.haut+2.337,d),r,False)
            cimes(g,q+X*(d*.669)+Y*(l.haut-.236),-X,largeur,d,r,False)
            for s in (-1,1):
                e=q+Z*s*(l.largeur*.474+3.418)+X*2.098-Y*2.124
                ep=r.uniform(4.643,7.243)
                haut=l.haut+r.uniform(1.846,4.441)
                groupe(g,e,pi+r.uniform(-.124,.172),(ep,haut,15.637),r,True)
                cimes(g,e+Y*haut,-X,ep,12.,r,s==1)
        if perrons:
            etager(g,vasques,eaux,c,p,pi,h,w,jet,perrons,r)
        else:
            rideau(g,p,pi,h,w,jet,r,False)
        # Au vent du village les embruns s'échappent des pieds de chute.
        for j in range(4):
            q=point(pied-r.uniform(6.386,14.18),r.uniform(1.921,7.04),z+r.uniform(-6.,6.))
            g.pose("torrents","Brumisation",q,r.uniform(.0,tau),(16.21,6.144,12.36),468)
    for j in range(29):
        z=1566.+j*7.496
        p=point(est(t,z)-21.,3.417,z)
        g.pose("torrents","Brumisation",p,.594*j,(19.128,5.432,16.776),519)
    g.ajouter(cle,vasques,eaux,c)
