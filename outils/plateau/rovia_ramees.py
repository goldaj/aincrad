"""Plantations du quatrième. Floraisons, racines aériennes et arbres de rive.

La pousse d'une plante accrochée regarde le +Z local. Au sol, le point de
pose est le collet et non le centre de la ramure. Un banc de fleurs ou une
ramée est une seule forme instanciée, le tronc reste un obstacle indépendant.
"""
from fabrique_blender import *
from rovia_balcon import fleurette

FRUITS=["f19942","f7a640","ffbd4e","e68632"]
FLEURS=["fd6d83","ff8a86","d94773","f5ede7","eea7e6","e897fd","b595f4"]
GRAPPES=["db5482","f28aa5","f2a94c","fae5d6","a780e4","707edf"]
HERBES=["557a38","568336","4d8138","639431","6a963c","90b337","95c841"]
ECORCE=["95734f","92684e","876348","946e55","8c654d"]
EMAUX=["397772","445287","b95239","e9dcb8","e4aa59"]


def buisson(g,k):
    r=Random(31129+173*k)
    o=g.lot("jardins","Buisson%d"%k,"Fleurs des murets",True)
    # Trois touffes en quinconce dont le bas reste opaque sous les corolles.
    couleur=GRAPPES[k%6]
    for j in range(3):
        q=point(.374*(j-1),.213+r.uniform(-.041,.123),r.uniform(-.14,.187))
        o.boule(q,(.431,.284,.31),r.choice(HERBES[:3]),MOUSSE,9,4)
        for i in range(36):
            u=radial(i*2.399963+j*.432)
            z=u.cross(Y)
            dx=r.uniform(.112,.38)
            h=.374*(1.-dx*1.72)+r.uniform(-.061,.144)
            debut=q+u*dx*.693+Y*(h-.142)
            sommet=debut+u*dx*.46+Y*.151
            feuille(o,debut,u*.301+Y*.188,z*.161,r.choice(HERBES))
            if i%2: continue
            feuille(o,sommet-Y*.096,z*.204+Y*.173,u*.091,r.choice(HERBES[2:]))
            if i%4==0 and k!=6:
                ton=melange(couleur,r.uniform(.812,1.21))
                v=(Y-u*r.uniform(.09,1.)).normalized()
                pt=sommet+u*r.uniform(.064,.171)+Y*r.uniform(.154,.204)
                o.courbe([debut,sommet,pt],.011,"477534",TRONC,4)
                corolle(o,pt,z,v,r.uniform(.082,.136),ton,PETALE,r.randint(4,8),"ffcc58")
                corolle(o,pt+u*.026+Y*.026,z*.96,(Y-u*1.563).normalized(),.063,
                       melange(ton,1.26),PETALE,5,"fff8c6")
    g.ajouter("jardins",o)


def feuilles_deau(g,k):
    r=Random(453627+k)
    o=g.lot("jardins","Nenuphar%d"%k,"Bord des lacs",True)
    for i in range(14):
        a=radial(i*2.4)
        p=a*r.uniform(.117,.77)+Y*(.026+i*.004)
        t=r.uniform(.089,.342)
        ton=r.choice(["598742","538649","87a642","739939","769c38"])
        l=r.uniform(.144,.449)
        angle=r.uniform(.0,tau)
        for j in range(12):
            def bord(m):
                return p+radial(angle+m*(tau-l)/12.)*t+Y*(.011+.008*cos(m*2.))
            o.face([p,bord(j+1),bord(j)],melange(ton,r.uniform(.81,1.2)),ÉMAIL)
        if i not in (3,10,12): continue
        if k==2 and i!=10: continue
        for j in range(19):
            u=radial(j*2.4)
            v=u.cross(Y)
            b=.152-.117*j/19.
            feuille(o,p+Y*.014,u*b+Y*(.062+.076*j/19.),v*(.036+b*.147),
                    melange(["fff2e8","e781b7","feedaf"][k],.93+j*.031),15.,PETALE)
        o.boule(p+Y*.139,(.044,.023,.044),"f2b74c",FRUIT,8,4)
    g.ajouter("jardins",o)


def suspension(g,k):
    r=Random(672737+41*k)
    o=g.lot("suspensions","Feston%d"%k,"Cascades de verdure",True)
    ton=GRAPPES[k%6]
    # Les bouquets peuvent se superposer au-dessus d'un arc et se prolonger
    # de quelques mètres vers le bas sans présenter de bord droit à l'œil.
    for j in range(9):
        x=.296*(j-4)
        p=point(x,.026+r.uniform(-.067,.083),r.uniform(.021,.158))
        couleur=r.choice(HERBES[0:4])
        o.boule(p,(r.uniform(.251,.391),r.uniform(.182,.297),.309),couleur,MOUSSE,7,4)
        for i in range(24):
            u=radial(i*2.39996)
            l=r.uniform(.187,.414)
            q=p+u*.177+Y*r.uniform(-.097,.136)
            feuille(o,q,u*l+Y*(.116+.202*abs(x)),u.cross(Y)*l*.351,r.choice(HERBES))
            if i%4==0 and k<6:
                b=q+u*l*.61+Y*r.uniform(.173,.297)
                o.fut(q,b,.009,.007,"618036",TRONC,4)
                corolle(o,b,X,Y-Z*.316,r.uniform(.073,.131),melange(ton,r.uniform(.718,1.394)),PETALE,5)
        if j%3==0: continue
        depart=p+Z*.276
        phase=r.uniform(.0,tau)
        l=r.uniform(.53,2.12)*(1.38 if k>5 else 1.)
        segs=ceil(l/.183)
        pts=[depart+X*.167*sin(phase+i*.517)-Y*l*i/segs+Z*(.136*sin(i*.36)+i*.019)
             for i in range(segs+1)]
        o.courbe([p,*pts],[.039]+[.025-.018*i/segs for i in range(segs+1)],
                 "457133",TRONC,5)
        for i,a in enumerate(pts):
            b=radial(1.48+(-1)**i*r.uniform(.5,1.62))
            e=r.uniform(.216,.318)*(1.-.49*i/segs)
            feuille(o,a,b*e-Y*e*.74,b.cross(Y)*e*.57,r.choice(HERBES[1:]))
            if i%3==1 and k<6:
                for m in range(7):
                    u=radial(2.4*m+j)
                    debut=a+b*e*.43+u*(.068-.006*m)-Y*m*.055
                    v=Y.cross(u)
                    if not m: o.fut(a,a+b*e*.43-Y*.345,.011,.006,"76903f",TRONC,4)
                    corolle(o,debut,v,(Y+b*.676).normalized(),(.097-.009*m)*r.uniform(.817,1.179),
                           melange(ton,.739+.141*m),PETALE,4,"ffe9cf")
    g.ajouter("suspensions",o)


def pot(g,k):
    o=g.lot("jardins","Pot%d"%k,"Poterie du fleuve",True)
    r=Random(455927+k)
    hauteur=r.uniform(.457,.811)
    couleur=EMAUX[k%5]
    ligne=[(.0,.18),(.109,.201),(.241,.298),(.611,.331),(.783,.276),
           (.904,.309),(.928,.352),(1.,.352),(1.,.285),(.849,.259)]
    for i,((a,u),(b,v)) in enumerate(zip(ligne,ligne[1:])):
        ton=couleur if i not in (2,6) else ("fff3cc" if k%2 else "cd9155")
        if a==b: continue
        o.fut(Y*hauteur*a,Y*hauteur*b,u,v,ton,ÉMAIL if k%2 else TERRE,17)
    for y,d in ((.282,.308),(.576,.336),(.899,.307)):
        anneau(o,Y*(hauteur*y),X,Z,d,.018,"f0c177",ÉMAIL,17)
    disque(o,Y*(hauteur*.96),Y,.292,.038,"4f3c31",TERRE,18)
    p=Y*(hauteur*.951)
    for j in range(47):
        u=radial(j*2.4)
        a=p+u*r.uniform(.0,.198)
        d=r.uniform(.142,.451)
        l=r.uniform(.23,.717)
        q=a+u*(d*.36)+Y*l*.903
        b=a+u*d+Y*l*r.uniform(.66,1.24)
        v=u.cross(Y)*r.uniform(.031,.096)
        feuille(o,a,q-a,v,r.choice(HERBES))
        feuille(o,q-v*.11-q.normalized()*.049,b-q,v*.86,r.choice(HERBES))
        if j%6==0:
            fleurette(o,a,u,r,GRAPPES[k],1.471)
    g.ajouter("jardins",o)


def bois(g,k):
    """Petit tronc de jardin, olivier penché ou sujet de corniche."""
    r=Random(285237+79*k)
    o=g.lot("jardins","Fourche%d"%k,"Bosquets",True)
    couleur=ECORCE[k%5]
    tronc=[-Y*.518,Y*.134,Y*1.082+X*.191,Y*1.772+Z*.311,
           Y*2.456+Z*.437-X*.187,Y*3.114+Z*.639-X*.31,Y*3.826+Z*.818]
    o.courbe(tronc,[.417,.356,.261,.219,.183,.131,.066],couleur,TRONC,10,lisser=True)
    for j in range(7):
        a=radial(tau*j/7.)
        o.courbe([Y*.493+a*.124,a*.468+Y*.064,a*.889-Y*.136],
                 [.154,.093,.027],couleur,TRONC,6)
    for i,(x,y,z) in enumerate(FOURCHE):
        u=tronc[2+i%3]
        b=point(x,y,z)
        q=u.lerp(b,.596)-Y*.417
        o.courbe([u,q,b],[.149-.011*i,.088,.027],couleur,TRONC,7,lisser=True)
        for j in range(2):
            t=b+radial(r.uniform(0.,tau))*r.uniform(.551,1.133)+Y*r.uniform(.121,.724)
            o.courbe([q,q.lerp(t,.613)-Y*.244,t],[.067,.047,.021],couleur,TRONC,5)
        if k<2:
            for j in range(6+i%4):
                d=radial(j*2.4+i*1.96)
                v=d.cross(Y)
                a=b+d*r.uniform(.167,.943)-Y*r.uniform(.198,.593)
                a0=a+Y*.157
                fourche=b.lerp(a0,.714)+Y*.037
                o.courbe([b,fourche,a0,a],[.023,.016,.009,.005],"628236",TRONC,5)
                for s in (-1.,1.):
                    feuille(o,a0,v*(s*.154)+d*.069-Y*r.uniform(-.041,.098),d*.055,
                            r.choice(HERBES[1:]),15.)
                    feuille(o,fourche,v*(s*.135)+d*.117+Y*.046,d*.051,r.choice(HERBES),15.)
                e=r.uniform(.066,.099)
                o.boule(a,(e,e*1.04,e),r.choice(FRUITS),FRUIT,8,5)
    g.ajouter("jardins",o)


FOURCHE=[(-1.27,2.41,.462),(.51,2.538,-1.161),(1.618,2.84,.517),
         (-.96,2.965,-.627),(.11,2.754,1.893),(-.17,3.892,.747),(.677,3.34,-.16)]


def arbre(g,c,p,a,e,k=0,rond=1.,contact=True,limite=0):
    """Une échelle indépendante pour la hauteur et le port de la couronne."""
    u=radial(a)
    v=u.cross(Y)
    g.pose("jardins","Fourche%d"%(k%4),p,a,(e*rond,e,e*rond),limite)
    if c and contact:
        c.fut(p-Y*.167,p+Y*1.847*e,.294*e*rond,.271*e*rond,ECORCE[0],PLEIN,8)
    for i,(x,y,z) in enumerate(FOURCHE):
        q=p+((u*x+v*z)*rond+Y*y)*e
        s=(1.646+sin(i*4.86+a)*.193)*e
        g.pose("frondes","Canop%d"%([1,0,3,4,2,5][(i%2+k)%6]),q,a+i*.71,
               (s*rond,s*(.684 if k%2 else .881),s*.933*rond),limite)


def couleur(g,p,a,r,e=1.,k=None):
    if k is None: k=r.randrange(6)
    g.pose("jardins","Buisson%d"%k,p,a,e,170)


def ramee(g,p,a,r,k=None,largeur=1.,chute=1.,portee=186):
    if k is None: k=r.randrange(6)
    g.pose("suspensions","Feston%d"%k,p,a,(largeur,chute,1.),portee)


def poterie(g,c,p,a,r,e=1.,k=None):
    if k is None: k=r.randrange(5)
    g.pose("jardins","Pot%d"%k,p,a,e,131)
    if c and e>1.16: c.fut(p,p+Y*.571*e,.24*e,.316*e,EMAUX[0],PLEIN,8)


def ramees(sortie):
    g=Fabrique("Ramees004","rovia",sortie)
    for k in range(8):
        if k<7: buisson(g,k)
        if k<5: pot(g,k)
        if k<4: bois(g,k)
        if k<3: feuilles_deau(g,k)
        suspension(g,k)
    g.finir(X*0.,16.)
