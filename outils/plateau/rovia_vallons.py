"""Compositions des deux rives, à partir de la coupe réelle du canal.

Le choix des essences et des profils suit les biefs, même en dehors de la
portée de vue. Les gares, ponts et belvédères gardent leurs propres abords.
"""
from rovia_ripisylve import *


# Début, fin, motif à bâbord, motif à tribord. Les transitions n'effacent
# pas les rives sèches et les clairières où l'on remonte à pied.
BIEFS={
    2:[(64,622,"bruyere","sources"),(640,1262,"perles","miroir"),
       (1263,1789,"sources","bruyere")],
    4:[(91,379,"sources","sources"),(379,751,"verger","perles"),
       (751,1202,"miroir","verger"),(1202,2002,"suspendu","bruyere"),
       (2002,2172,"verger","verger")],
    6:[(58,325,"bruyere","suspendu"),(334,848,"saule","futaie"),
       (848,1738,"vignes","verger"),(1745,2614,"suspendu","sources"),
       (2614,2910,"bruyere","saule"),(2910,3493,"miroir","saule"),
       (3493,4402,"orgue","suspendu"),(4402,4998,"verger","vignes"),
       (4998,5261,"saule","verger"),(5336,5720,"perles","saule"),
       (5721,6123,"futaie","bruyere"),(6123,6431,"perles","perles"),
       (6432,6971,"orgue","bruyere"),(6971,7651,"vignes","miroir"),
       (7651,8301,"voile","voile"),(8302,8784,"suspendu","voile"),
       (8784,9592,"ecumes","ecumes"),(9592,10156,"orgue","ecumes"),
       (10328,10761,"saule","perles"),(10761,11187,"saule","verger"),
       (11329,11883,"bruyere","saule"),(11883,12183,"futaie","perles"),
       (12183,12629,"orgue","futaie"),(12629,13304,"vignes","perles"),
       (13304,13881,"verger","saule"),(13881,13963,"verger","vignes"),
       (14099,14488,"suspendu","futaie")],
    7:[(85,421,"voile","bruyere"),(421,667,"miroir","verger")],
    8:[(93,684,"saule","suspendu"),(684,1052,"bruyere","orgue"),
       (1053,1686,"basalte","orgue"),(1686,2526,"basalte","basalte"),
       (2526,3165,"ecumes","orgue")],
    16:[(130,916,"orgue","futaie"),(916,1412,"miroir","perles"),
        (1412,2147,"verger","saule"),(2147,2703,"suspendu","futaie"),
        (2703,3316,"vignes","saule"),(3316,3871,"saule","miroir")],
}


def retrait(q):
    """Les abordages et les angles du canal demandent un dégagement dédié."""
    for x,z,d in [(-3160,-1460,52.),(-240,4310,87.),(-580,3850,82.),(2960,850,122.),
                  (-520,450,89.),(-1180,1220,82.),(-740,2360,95.),(-2035,1604,174.),
                  (1040,-2920,361.),(-1080,-4140,173.)]:
        if (q.x-x)**2+(q.z-z)**2<d*d:return True
    return False


def sur_chemin(t,q):
    # Depuis l'ouverture de l'anse, les pieds des saules du bras de l'est
    # peuvent remonter sur le chemin qui longe son bord. Garder la largeur
    # utile sur le segment entier, y compris entre deux échantillons.
    if not (2950.<q.x<3770. and 555.<q.z<866.): return False
    axe=t.plan["voies"][17]
    for (x,z),(u,v) in zip(axe,axe[1:]):
        if q.x<min(x,u)-4. or q.x>max(u,x)+4.: continue
        a,b=u-x,v-z
        f=min(1.,max(.0,((q.x-x)*a+(q.z-z)*b)/max(.001,a*a+b*b)))
        if (q.x-x-f*a)**2+(q.z-z-f*b)**2<3.86**2: return True
    return False


def bosquet(g,c,t,p,u,v,r,k,e=1.,nb=4):
    """Garder un vrai pied au contact de la pente, depuis la barque et le sol."""
    a=angle(u)-pi*.5
    for i in range(nb):
        q=p-u*r.uniform(5.5,31.)+v*r.uniform(-17.,17.)
        q=sol(t,q)
        h=r.uniform(6.777,16.483)*e
        if q.y<1.46 or retrait(q) or sur_chemin(t,q): continue
        if abs(q.y-sol(t,q+u*1.9).y)>3.1:continue
        saule(g,c,q-Y*.182,a+r.uniform(-1.741,1.336),h,
              k if i==0 or r.random()<.681 else 1,r.uniform(.81,1.258))
        if i%2==0:
            q0=sol(t,q+u*2.761+v*r.uniform(-2.127,2.246))
            couleur(g,q0-Y*.067,a,r,r.uniform(1.461,2.747))


def recif(g,p,u,v,e,r,k,mer=True):
    """Strates à cheval sur le plan d'eau, face mouillée et retrait du pied."""
    a=angle(u)-pi*.5
    q=p+u*e*.176-Y*e*.527
    n=r.randrange(6,9) if k==4 else r.randrange(6)
    g.pose("pierres","Falaise%d"%n,q,a+r.uniform(-.261,.364),
           (e*r.uniform(1.414,2.478),e,e*r.uniform(.913,1.633)))
    if not mer: return
    for j in range(7):
        a0=r.uniform(-1.364,1.379)
        q=p+v*e*a0+u*e*r.uniform(.348,.997)
        if j%2==0:
            f=r.uniform(.097,.458)*e
            g.pose("pierres","Falaise%d"%n,q-Y*f*.586,r.uniform(.0,tau),
                   (f*1.893,f,f*1.218),295)
        else:
            q.y=1.054
            g.pose("torrents","EcumePlaque",q,a+r.uniform(-.296,.48),
                   (e*.342,.456,e*.573),172)
    if k==4: return
    for j in range(r.randrange(2,5)):
        q=p+Y*e*.399+v*e*r.uniform(-.362,.536)
        g.pose("fougeres","Palmure%d"%r.randrange(3),q,a+r.uniform(-.894,.81),
               r.uniform(1.036,1.958),176)


def marais(g,c,t,p,u,v,r,k,saule0):
    a=angle(u)-pi*.5
    # Bouquets successifs. Le nombre de pieds et la courbure diffèrent
    # de la silhouette d'un roseau isolé répété sur la rive entière.
    n=r.randrange(7,18)
    for i in range(n):
        lat=(i-n*.5)*1.391
        b=p+v*lat
        q=b+u*(1.126+.717*sin(lat*.221)+r.uniform(-1.319,1.814))
        f=sol(t,q)
        if .24<f.y<2.1:
            roseau(g,f,angle(u)+r.uniform(-1.6,1.6),r,r.uniform(1.116,1.882),k%3 if i%3==0 else 0)
            if i%3==0:
                t0=sol(t,f-u*1.49)
                if t0.y>1.184: couleur(g,t0-Y*.151,a,r,r.uniform(1.128,2.266),k%6)
        if i%2==0 and k!=4:
            q=b+u*r.uniform(3.43,10.421)
            if sol(t,q).y<.83:
                q.y=1.029
                g.pose("jardins","Nenuphar%d"%(k%3),q,r.uniform(.0,tau),
                       r.uniform(1.246,2.926),173)
    if saule0:
        q=sol(t,p-u*r.uniform(.861,2.426))
        if 1.12<q.y<6.56:
            saule(g,c,q-Y*.132,a+r.uniform(-.566,.463),r.uniform(9.27,16.834),k,1.151)


def paroi(g,o,c,p,u,v,r,k,haut,rideaux=False):
    a=angle(u)
    e=min(41.,max(13.,haut))
    avance=r.uniform(3.764,10.61)
    q=p+u*avance
    largeur=r.uniform(14.,42.)
    droite=v if r.random()<.5 else -v
    # Un seul grand pan et deux assises à l'opposé, sur des hauteurs
    # irrégulières. Les couronnes masquent les lignes verticales récurrentes.
    b=q+Y*(e*.47)
    banquette(g,b,u,largeur,b.y+1.661,16.74,r,nu=True,sombre=k==4)
    for i in (0,1,2):
        t=b+droite*(largeur*(.291*i-.41))
        h0=r.uniform(.241,.59)*e
        q0=t-u*(1.967+i*.571)+Y*(h0-1.719)
        banquette(g,q0,u,largeur*.59,h0+5.183,17.274,r,i==1,k==4,nu=i!=0)
        if i==0:
            saule(g,c,q0-u*2.76-Y*1.38,a-pi*.5,r.uniform(9.219,16.054),k,.97)
        else:
            for j in range(4):
                t0=q0+v*(j-1.5)*1.618+u*1.719-Y*.271
                ramee(g,t0,a-pi*.5,r,(6 if k!=3 else 4) if j%2==0 else 7,
                      r.uniform(1.36,2.58),r.uniform(3.26,6.937),348)
    if rideaux:
        t=p+u*(avance+3.839)+droite*largeur*.317
        h0=e*.691
        projetee(g,t,a,h0,r.uniform(2.634,6.102),r.uniform(1.34,4.418),r,son=False)
        banquette(g,t+Y*h0-u*.074,u,7.283,h0+2.613,7.352,r,True,k==4,nu=True)
    else:
        t=b+u*1.126-droite*largeur*.263-Y*(e*.065)
        pousse(g,o,t,u,r,r.uniform(1.237,2.518))
        # La racine latérale ressort parfois du sommet érodé. Le rocher
        # rejoint l'assise, même à son angle le plus fuyant.
        g.pose("pierres","Falaise1" if k!=4 else "Falaise8",
               t-u*1.69-Y*(t.y+1.689),a-pi*.5,(6.961,t.y+1.986,6.747))
    recif(g,p+u*(avance+3.645)-droite*largeur*.187,u,v,r.uniform(2.447,5.471),r,k)


def vigie(g,p,u,v,r,k,sombre=False):
    """Éperon effilé, parfois fendu. Le socle s'enfonce dans la berge."""
    h=r.uniform(17.,39.)
    a=angle(u)-pi*.5
    for i in range(3):
        q=p+u*r.uniform(2.443,5.666)+v*(i-1)*r.uniform(4.861,6.918)
        h0=h*(1. if i==1 else r.uniform(.286,.74))
        w=r.uniform(5.419,10.718)
        y=r.uniform(3.616,6.518)
        z=q-Y*y
        g.pose("pierres","Falaise%d"%r.randrange(6 if sombre else 0,9 if sombre else 6),
               z,a+r.uniform(-.476,.546),(w,h0+y,10.279))
        b=z+Y*(y+h0*.93)+u*.712
        if not sombre or i==1:
            calotte(g,b,u,w*.681,5.721,r,1.396,k==3,272)
            for j in range(3):
                g.pose("frondes","Canop%d"%r.randrange(5),b+v*(j-1)*1.624,a+r.uniform(-1.6,1.83),
                       (2.447,1.116,1.751),451)
        for j in range(1,4):
            q0=q+u*4.371+v*r.uniform(-2.346,2.184)+Y*(h0*j*.209)
            g.pose("pierres","Falaise%d"%r.randrange(6 if sombre else 0,9 if sombre else 6),
                   q0-Y*1.713,a+r.uniform(-.387,.244),(w*.819,1.692,2.161))
    recif(g,p+u*9.471,u,v,3.546,r,k)


def plisser(g,o,c,b,debut,fin,genre,sens,r):
    k={"basalte":4,"orgue":4,"bruyere":3,"verger":3,"miroir":0,"saule":0,
       "futaie":1,"sources":1,"suspendu":1,"vignes":2,"perles":3,
       "voile":1,"ecumes":4}[genre]
    abrupt=genre in ("basalte","orgue","voile","ecumes","sources","suspendu")
    doux=genre in ("saule","perles","miroir")
    pas=r.uniform(1.,11.)
    n=0
    while debut+pas<fin:
        s=debut+pas
        pas+=r.uniform(18.86,44.871)
        n+=1
        a,v,axe=b.au(s,sens)
        if retrait(a): continue
        mesure=b.t.rive(a.x,a.z,axe.x,axe.z,296.,1.)
        if not mesure or mesure[-1]<19.:continue
        p=point(mesure[0],1.,mesure[1])
        if retrait(p):continue
        if debut==58 and 222.<s<302.:continue
        u=-axe
        h=sol(b.t,p-u*12.181).y
        fond=sol(b.t,p-u*28.277).y
        haut=max(h,fond)
        calme=.51+.367*cos(.037*s)+.068*sin(.263*s)
        if genre=="bruyere" and n%3==0:
            bosquet(g,c,b.t,p,u,v,r,3,1.013,4)
        if abrupt and (haut>9.75 or genre=="basalte"):
            if genre in ["orgue","basalte"] and n%3!=0:
                vigie(g,p,u,v,r,k,genre=="basalte")
            elif n%3==1 or (calme>.49 and n%2==0):
                paroi(g,o,c,p,u,v,r,k,haut,genre in ("ecumes","sources") and n%3==1)
            elif genre in ["voile","suspendu"] and calme>.217:
                b0=p+u*3.579+Y*r.uniform(2.517,6.116)
                banquette(g,b0,u,r.uniform(7.118,13.461),b0.y+2.715,9.164,r)
                pousse(g,o,b0-u*.86,u,r,r.uniform(2.413,4.677),c)
                for j in range(4):ramee(g,b0+u*1.168+v*(j-1.6)*1.183,angle(u)-pi*.5,
                                          r,6 if j%3 else k,1.812,1.984,231)
            else:
                recif(g,p+u*3.014,u,v,r.uniform(2.163,7.218),r,k,n%2==0)
            if fond>18. and calme>.434 and genre not in ["basalte","orgue"]:
                q=sol(b.t,p-u*29.181)
                if q.y>3.64 and not retrait(q) and not sur_chemin(b.t,q):
                    saule(g,c,q-Y*.717,angle(u)-pi*.5,r.uniform(11.727,21.361),k)
        elif doux:
            marais(g,c,b.t,p,u,v,r,k,calme>.27)
            if calme>.416:bosquet(g,c,b.t,p,u,v,r,1 if genre=="saule" else k,.827,4)
            if genre=="perles" and n%3==2:
                recif(g,p+u*3.881,u,v,4.027,r,k)
        else:
            if calme>.216 or genre=="futaie":
                bosquet(g,c,b.t,p,u,v,r,k,1.219 if genre=="futaie" else .973,6)
            if n%3==1 and h>4.1:
                recif(g,p+u*2.881,u,v,r.uniform(2.949,6.177),r,k)
            if n%2==0:
                marais(g,c,b.t,p,u,v,r,k,calme>.547)
        if not abrupt and n%4==0:
            # La ligne boisée se ramifie derrière la rive. Entre deux
            # bouquets hauts, l'eau et les villages redeviennent visibles.
            for j in range(2 if calme>.4 else 1):
                q=sol(b.t,p+v*r.uniform(-34.,41.)-u*r.uniform(41.,78.))
                if q.y>4. and not retrait(q):
                    bosquet(g,c,b.t,q,u,v,r,k,r.uniform(1.047,1.627),5)


def vallons(sortie):
    g=Fabrique("Vallons004","rovia",sortie)
    t=Relief(sortie)
    for i,plages in BIEFS.items():
        b=Bief(t,i)
        for j,(debut,fin,gauche,droite) in enumerate(plages):
            cle="vallon_%02d_%02d"%(i,j)
            nom="Bief%02d_%02d"%(i,j)
            o=g.lot(cle,nom)
            c=g.contact(cle,nom)
            for k,choix in enumerate((gauche,droite)):
                plisser(g,o,c,b,debut,fin,choix,1-2*k,Random(771+debut*41+k+7557*i))
            if not o.faces and not c.faces:continue
            g.ajouter(cle,o,c)
    g.finir((1.,1.,-1.),114.)
