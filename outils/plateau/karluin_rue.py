"""Objets de rue des trois bourgs. Les façades restent lisibles de profil.

Les points sont sur le nu d'appui des pierres. La matière des petits
objets et la lumière portée sont deux décisions séparées.
"""
from karluin_ouvrages import *

ARGILES=("a84a33","aa7555","ce763d","7e403a","3c766b","889393")
FLEURS=("f9d687","d05f6d","e99b67","f8ecdf","9382ba","fdf0be")
TISSUS=("9f3736","784863","397576","d47642","537482","445068","626c44")
PONCE="ad9b89"
FOYER="6b4134"
CHATAIGNE="895645"
COUPE="493544"
BORD="dfae68"


def pot(o,p,ray,haut,ton,anneaux=False,n=10):
    """Petit vase de terre, creux assombri au col."""
    niveaux=[(0.,.59),(.096,.69),(.284,.97),(.622,.999),(.807,.763),(.896,.604),(.918,.721),(1.,.711)]
    for j,((h,r),(y,l)) in enumerate(zip(niveaux,niveaux[1:])):
        o.fut(p+Y*h*haut,p+Y*y*haut,ray*r,ray*l,
              melange(ton,.72 if j<2 else 1.09 if j==6 else .98),TERRE,n,cap=False)
    couronne(o,p+Y*(haut-.014),ray*.669,.011,COUPE,GRÈS,n)
    if anneaux:
        for fraction,r in [(.39,.984),(.573,1.003),(.967,.719)]:
            couronne(o,p+Y*(haut*fraction),ray*r,.054*haut,BORD,ÉMAIL,n)


def gerbe(o,p,r,taille=1.,fleurs=True,teintes=MOUSSES,n=12):
    ton=r.choice(FLEURS)
    for i in range(n):
        u=radial(2.4*i)
        v=u.cross(Y)
        a=p+u*r.uniform(.001,.144)*taille
        d=(u*r.uniform(.137,.287)+Y*r.uniform(.18,.47))*taille
        feuille(o,a,d,v*r.uniform(.038,.114)*taille,r.choice(teintes),14.)
        if fleurs and i%3==0:
            s=a+d
            corolle(o,s,v*.96,(Y*.67-u*.4).normalized(),r.uniform(.054,.103)*taille,
                    ton if i%2 else melange(ton,1.38),nb=5,relief=False)


def jardiniere(o,p,u,r,teintes=MOUSSES):
    v=u.cross(Y)
    assise(o,p+v*.152,(1.298,.228,.328),r.choice(ARGILES),TERRE,u,.019)
    o.bloc(p+Y*.099+v*.152,(1.36,.091,.389),PONCE,GRÈS,equerre(u))
    o.bloc(p+Y*.148+v*.146,(1.243,.009,.29),COUPE,TERRE,equerre(u))
    for k in (-1,1):
        a=p+u*.48*k
        for b in (-1,1):
            o.bloc(a+Y*.021+v*(.156+.198*b),(.064,.27,.025),FERRON,FER,equerre(u))
        o.bloc(a+v*.146-Y*.123,(.071,.046,.414),FERRON,FER,equerre(u))
        o.poutre(a-Y*.451,a-Y*.106+v*.313,.062,FERRON,FER)
    for i in range(4):
        t=p+Y*.157+u*((i-1.5)*.291)+v*.136
        gerbe(o,t,r,.802,True,teintes,8)


FERRON="453b3f"


def banne(o,p,u,largeur,saillie,bas,ton,nb=9,festons=True,dentelle=ECRU,usure=0.):
    """Toile en tension entre mur et barre de devant, avec découpe festonnée."""
    v=u.cross(Y)
    n=6
    def noeud(t,b):
        s=.068*cos(t*nb*tau)-.037*sin(4*tau*t)
        r=(1.-(1.-b)**1.92)*.55+.45*b
        return p+u*((t-.5)*largeur)+v*(b*saillie)-Y*(r*bas+sin(pi*b)*(.069+s))
    for i in range(nb):
        a,b=i/nb,(i+1)/nb
        teinte=ton if i%2==0 else dentelle
        for j in range(n):
            haut,bas_t=j/n,(j+1)/n
            o.face([noeud(a,haut),noeud(a,bas_t),noeud(b,bas_t),noeud(b,haut)],
                   melange(teinte,1.-.091*cos(i*2.345)),TOILE)
        if festons:
            for j in range(6):
                x,y=[noeud(a+(b-a)*t/6,1.) for t in (j,j+1)]
                h,k=[.137+.115*sin(pi*t/6)+.153*usure*sin(2.19*t+i) for t in (j,j+1)]
                c,d=x-Y*h,y-Y*k
                o.face([x,c,d,y],melange(teinte,.836),ÉTOFFE)
                ruban(o,c,d,Y,.027,BORD,ÉTOFFE)
    for i in [0.,1.]:
        a=noeud(i,0.)
        b=noeud(i,1.)
        o.poutre(a-Y*(bas+.91),b,.083,FOYER,BOIS)
        o.poutre(a-Y*bas,b,.068,FOYER,BOIS)
    a=noeud(0.,1.)-u*.164
    b=noeud(1.,1.)+u*.164
    o.poutre(a,b,.086,FOYER,BOIS)
    for q in (a,b): o.boule(q,(.084,.084,.084),BORD,LAITON,7,3)


def vantail(o,p,u,l,h,bois,ton=OR,planches=10,deux=False,ouvrage=True):
    """Bois à listel et ferrures cloutées. p à mi-largeur du seuil."""
    v=u.cross(Y)
    o.bloc(p+Y*h*.5-v*.013,(l+.094,h+.094,.09),COUPE,BOIS,equerre(u))
    w=l/planches
    for i in range(planches):
        teinte=melange(bois,.964+.172*sin(i*.972+3.711))
        a=p+u*((i-(planches-1)*.5)*w)+v*.044
        o.bloc(a+Y*h*.5,(w-.009,h-.018,.065),teinte,BOIS,equerre(u))
    for x in [-1,1]:
        a=p+u*((l*.5-.071)*x)+v*.087
        o.bloc(a+Y*h*.5,(.138,h,.079),melange(bois,.72),BOIS,equerre(u))
    for s in ([-1,1] if deux else [0]):
        a=p+u*(s*l*.25)+v*.094
        e=l*(.5 if s else 1.)
        for t in [.14,.835]:
            b=a+Y*t*h
            o.bloc(b,(e-.038,.12,.064),FERRON,FER,equerre(u))
            for j in range(4):
                disque(o,b+u*((j-1.5)*e*.234)+v*.044,v,.029,.026,ton,LAITON,7)
        if deux:
            o.bloc(a-u*s*(e*.5-.046)+Y*h*.5,(.074,h,.069),FERRON,FER,equerre(u))
        t=a-u*(s or 1)*e*.315+Y*(h*.452)
        disque(o,t,v,.122,.111,FERRON,FER,10)
        disque(o,t+v*.078,v,.043,.114,ton,LAITON,8)
        anneau(o,t+v*.12-Y*.069,u,Y,.086,.016,ton,LAITON,13)
        if ouvrage:
            t=a+Y*(h*.661)+v*.046
            disque(o,t,v,e*.198,.052,melange(bois,.636),GRAVURE,16)
            anneau(o,t+v*.028,u,Y,e*.194,.018,ton,LAITON,16)
            rosace(o,t+v*.052,u,Y,e*.157,ton,LAITON,nb=5,bouton=FERRON)


def baril(o,p,h=.913,r=.321,nb=12,ouvert=False,teinte=CHENE):
    """Douelles avec joint creux et trois cercles de fer."""
    for k in range(nb):
        a,b=[tau*(k+j)/nb for j in (.008,.992)]
        col=melange(teinte,.92+.21*sin(k*2.206))
        for t in (0.,.5):
            f,g=(.854,1.) if t==0. else (1.,.854)
            q=p+Y*h*t
            x,y=q+radial(a)*r*f,q+radial(b)*r*f
            u,v=q+Y*h*.5+radial(a)*r*g,q+Y*h*.5+radial(b)*r*g
            o.face([x,u,v,y],col,BOIS)
    for t in (.1,.486,.9):
        couronne(o,p+Y*h*t,r*(1.021-.294*abs(t-.5)),.067*h,FERRON,FER,nb)
    couronne(o,p+Y*h*(.886 if ouvert else .992),r*.844,.031,COUPE if ouvert else teinte,BOIS,nb)
    if not ouvert:
        for i in (-1,0,1):
            t=p+Y*(1.009*h)+X*i*r*.381
            o.bloc(t,(r*.031,.016,r*(1.653-.171*abs(i))),FOYER,BOIS)


def caisse(o,p,taille,u=X,coffre=False,teinte=CHENE):
    v=u.cross(Y)
    w,h,e=taille
    q=p+Y*h*.5
    o.bloc(q,(w-.044,h-.056,e-.044),melange(teinte,.69),BOIS,equerre(u))
    for k in (-1,1):
        for j in (-1,1):
            t=q+u*(w*.5-.035)*k+v*(e*.5-.035)*j
            o.bloc(t,(.073,h,.073),teinte,BOIS,equerre(u))
        for y in (.057,h-.057):
            o.bloc(p+Y*y+v*(e*.5-.017)*k,(w,.099,.075),teinte,BOIS,equerre(u))
            o.bloc(p+Y*y+u*(w*.5-.017)*k,(.075,.099,e),teinte,BOIS,equerre(u))
        if not coffre:
            t=p+v*e*.5*k
            o.poutre(t+u*(w*.5-.071),t-u*(w*.5-.071)+Y*h,.071,teinte,BOIS)
        else:
            t=q+u*w*.338*k
            o.bloc(t,(.067,h+.033,e+.035),FERRON,FER,equerre(u))


def lumiere_mur(o,p,u,taille=1.,ton=LAIT):
    v=u.cross(Y)
    a=p+Y*.573*taille
    b=a+v*.712*taille
    o.bloc(a,(.133*taille,.741*taille,.189*taille),BRONZE,GRAVURE,equerre(u))
    o.poutre(a,b,.071*taille,FERRON,FER)
    o.poutre(a-Y*.292*taille,b-v*.126*taille,.069*taille,FERRON,FER)
    o.poutre(b,b-Y*.33*taille,.021*taille,BRONZE,FER)
    lanterne(o,b-Y*.58*taille,u,taille,ton)
    return b-Y*.58*taille


def enseigne(o,p,u,teinte,genre=0):
    """Objet doré en silhouette, lisible depuis les deux bouts de la ruelle."""
    v=u.cross(Y)
    o.bloc(p,(.122,.64,.18),FERRON,FER,equerre(u))
    o.poutre(p,p+v*1.374,.073,FERRON,FER)
    o.poutre(p-Y*.266,p+v*.41,.063,FERRON,FER)
    q=p+v*.846-Y*.58
    for s in (-1,1):
        t=p+v*(.846+.217*s)
        o.poutre(t,t-Y*.34,.021,BRONZE,FER)
    disque(o,q,u,.438,.098,teinte,GRAVURE,18)
    for s in (-1,1):
        t=q+u*.06*s
        e=-v*s
        anneau(o,t,e,Y,.411,.026,OR,LAITON,18)
        t+=u*.011*s
        if genre%5==0:
            rosace(o,t,e,Y,.331,BORD,LAITON,8)
        elif genre%5==1:
            pale(o,t,e,Y,.51,.172,OR,LAITON)
            for x in (-1,1):
                pale(o,t+e*.271*x,e,Y,.052,.297,OR,LAITON)
            disque(o,t+Y*.131-e*.143,u*s,.066,.016,ECRU,LAITON,9)
        elif genre%5==2:
            for j in range(3):
                a=t+e*((j-1)*.139)-Y*.117
                o.poutre(a,a+Y*.351,.047,OR,LAITON)
                o.boule(a,(.063,.107,.041),ECRU,BOIS,7,4)
        elif genre%5==3:
            for j in (-1,1):
                a=(e*j+Y)*.198
                o.poutre(t+a,t-a,.052,OR,LAITON)
                b=(e*j-Y)*.097
                o.poutre(t-a*.59+b,t-a*.59-b,.054,ECRU,LAITON)
        else:
            anneau(o,t,e,Y,.264,.039,OR,LAITON,14,0.,pi)
            o.poutre(t-e*.277,t+e*.277,.063,ECRU,LAITON)
            disque(o,t-Y*.094,u*s,.072,.026,OR,LAITON,9)
