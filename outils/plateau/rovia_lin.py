"""Le fil du versant sud. Le lin fleurit au-dessus des bacs et du chemin de corde."""
from fabrique_blender import *
from rovia_rivages import angle,banquette,touffe
from rovia_ramees import ramee,couleur
from rovia_ripisylve import sol
from restanques import profil,monter

# Abscisses en mètres depuis le ponton, niveau du jardin, largeur utile,
# rive. Les coupes s'arrêtent aux gros arbres du plateau.
JARDINS=(
    (143,184,26.1,3.54,1),
    (160,174,29.3,3.04,1),
    (197,216,32.01,2.1,1),
    (232,243,29.12,2.53,1),
    (235,298,23.98,2.68,1),
    (251,274,29.16,2.31,1),
    (253,283,34.41,2.11,1),
    (249,263,38.93,2.34,1),
    (166,184,25.39,4.18,-1),
    (171,201,30.18,3.46,-1),
    (137,152,24,3.9,-1),
    (131,146,26.9,3.28,-1),
)
RANGS="culture_du_lin"
PIERRE=("b79777","a88d6d","927658","a38065","897862","bca38a","a49476")


def tiges(o,p,ton,r,bleu):
    """Quelques feuilles lancéolées, puis la tige se partage sous les corolles."""
    u=radial(r.random()*tau)
    v=u.cross(Y)
    h=r.uniform(.498,.987)
    q=p+Y*h+u*h*r.uniform(-.041,.146)
    m=p.lerp(q,.689)-v*.039
    o.courbe([p,m,q],.012,ton,TRONC,4)
    for i in range(5):
        d=radial(i*2.381+angle(u))
        f=p.lerp(m,.156+.169*i)
        k=d.cross(Y)
        t=f+d*.164+Y*.213
        s=f.lerp(t,.44)+Y*.034
        o.face([f,s-k*.032,t,s+k*.032],ton,LIMBE,vent=15.)
    for j in range(2):
        a=u if j==0 else -v
        b=q+a*(.086+j*.038)+Y*(.174-.063*j)
        o.poutre(m.lerp(q,.8),b,.009,ton,TRONC)
        if bleu is None or r.random()<.231:
            o.boule(b,(.036,.051,.036),"c79b42",FRUIT,5,4)
        else:
            d=(Y+a*r.uniform(.321,1.314)).normalized()
            w=u if j else v
            n=w.cross(d)
            e=r.uniform(.073,.123)
            for i in range(5):
                arc=tau*i/5.+j
                z=(w*cos(arc)+n*sin(arc))*e
                t=d.cross(z)
                o.face([b,b+z*.516+t*.381,b+z+t*.343+d*e*.27,
                        b+z*1.078+d*e*.291,b+z-t*.343+d*e*.27,
                        b+z*.516-t*.381],bleu,PETALE,vent=15.)
            o.boule(b+d*.023,(.027,.023,.027),"fff7c0",PETALE,5,4)


def semis(g):
    for k in range(5):
        r=Random(1391+k)
        o=g.lot(RANGS,"Liniere%d"%k,modele=True)
        for i in range(13):
            p=radial(2.39996*i)*r.uniform(.021,.153)*sqrt(i)-Y*.051
            ton=r.choice(("769447","99b767","47765a","789d4c","5c8950"))
            if k==4:ton=r.choice(("a18b47","d1b067","b39c47","cdae57"))
            tiges(o,p,ton,r,("5686d8","92c1ff","6578ca","ebe8ff",None)[k])
        g.ajouter(RANGS,o)


def rang(g,o,c,b,r,j,donnees):
    d0,d1,cote,profondeur,signe=donnees
    depart,fin=(d1,d0) if signe==1 else (d0,d1)
    p=b.position(depart)
    u=(b.position(fin)-p).normalized()
    v=u.cross(Y)
    axe=u.x,u.z
    coupes=profil(b.t,(p.x,p.z),axe,d1-d0,cote,profondeur)
    points=monter(o,c,r,coupes,axe,cote,PIERRE,"d7bf95","7d924b")
    for i in range(1,len(points)-2):
        a=points[i]
        h,violette=j%6,i%5 in (0,1)
        if (j*7+i)%4!=1:
            largeur=r.uniform(.374,1.132)
            ramee(g,a-v*.181,angle(-u),r,6 if h%2 else 7,largeur,r.uniform(.36,1.23),133)
        if (j+i)%2==0:
            f=a-v*.71
            if b.t.hauteur(f.x,f.z)<cote-.632:
                touffe(g,sol(b.t,f),r,r.uniform(.769,1.284),fleuri=i%4==0)
        if j in (1,3,7,9,10):
            # Haie irrégulière sur les petites planches. Laisser des vides.
            if i%5!=1:couleur(g,a+v*.921,angle(u)+.136*i,r,1.62,3 if j==1 else 6)
            continue
        if i%9==8:continue
        suivant=points[i+1]
        for k in range(3):
            vb=.68+(profondeur-1.071)*.5*k
            for m in range(3):
                q=a.lerp(suivant,(m+r.uniform(.224,.796))/3.)+v*(vb+r.uniform(-.146,.146))
                if b.t.hauteur(q.x,q.z)>cote-.121:continue
                genre=4 if j==8 else (3 if violette and k==2 else r.randrange(3))
                g.pose(RANGS,"Liniere%d"%genre,q,r.uniform(.0,tau),r.uniform(.71,1.126),109)
    return len(points)


def cultures(g,o,c,b):
    semis(g)
    n=0
    for j,param in enumerate(JARDINS):
        n+=rang(g,o,c,b,Random(1802+j),j,param)
    print("Coupes du coteau",n)
    # L'affleurement forme une corniche discontinue au-dessus des plantations.
    r=Random(265723)
    for d0,sens,haut,nombre in ((157.,1,35.,6),(190.,1,41.,8),(235.,1,43.,11),
                                  (264.,1,47.,7),(288.,1,46.,9),(185.,-1,33.,7)):
        for i in range(nombre):
            d=d0+(i-nombre*.5)*3.418
            p,u,v=b.au(d,sens)
            a=b.t.rive(p.x,p.z,v.x,v.z,59.,haut+r.uniform(-2.31,1.64))
            if a is None:continue
            q=sol(b.t,p+v*a[2])
            h=r.uniform(2.62,8.34)
            sommet=q+Y*h*.714
            banquette(g,sommet,-v,r.uniform(4.397,8.917),h+4.71,r.uniform(4.752,7.916),
                      r,i%4==0,sombre=i%6==1)
