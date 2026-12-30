"""Calcaire ocre, cuivre vert et poutres à arêtes vives du fort sylvain."""
from rovia_rivages import *
from rovia_goulets import tresse

SOL=21.424
PIERRE="d6bc8d"
CLAIR="efd9ac"
JOINT="826950"
BAS="927d67"
ARGILE="ac6641"
ROUGE="9e3232"
VIGNE="812d31"
VERT="256957"
DIAPRE="498571"
BRONZE="b58343"
DORURE="ebbf67"
CHATAIGNE="633b26"
BRUN="492d24"
JAUNE="f5c55e"
CAILLOUX=("bea383","ae9275","d2b584","c0a184","b5936c","cca47c")
EMAUX=("478473","356d5a","518773","406f5f","448573")


def ici(x,z,y=0.):
    return point(-2900.+x,SOL+y,2970.+z)


def pavage(o,c,q,w,d,ton=PIERRE,a=.0,ep=.163):
    axes=rotation(a)
    for lot in o,c:
        lot.bloc(q-Y*ep*.5,(w,ep,d),ton,BLOC,axes)


def feuille_dor(o,p,u,v,h,w,ton=DORURE,mat=LAITON):
    """Deux valves sur une nervure, en relief sur le support."""
    n=u.cross(v)
    a=p+v*h
    for s in (-1,1):
        def bord(t):
            return p+v*h*t+u*w*s*(sin(t*pi)**.86)*(1.32-.63*t)
        for k in range(6):
            i,j=k/6.,(k+1)/6.
            contour=[p+v*h*i+n*sin(i*pi)*w*.28,bord(i),bord(j),
                     p+v*h*j+n*sin(j*pi)*w*.28]
            if k==0: del contour[1]
            if k==5: del contour[2]
            o.face(contour if s<0 else contour[::-1],ton,mat)
    o.poutre(p,a,max(.009,.051*w),DORURE,LAITON)


def insigne(o,p,u,r):
    """Feuille fendue dans un écu étroit, sans texte ni armoiries empruntées."""
    v=u.cross(Y)
    t=p-v*.013*r
    for s in (-1,1):
        o.courbe([t+Y*.81*r,t+Y*r+u*.88*r*s,t+u*.772*r*s-Y*.162*r,
                  t+u*s*.47*r-Y*.747*r,t-Y*1.217*r],.064*r,JAUNE,LAITON,6)
        o.face([t+Y*.811*r,t+Y*r+u*.88*r*s,t+u*.772*r*s-Y*.162*r,
                t+u*s*.47*r-Y*.747*r,t-Y*1.217*r],VIGNE,ÉMAIL)
        for k in (-1,1):
            feuille_dor(o,t+Y*(.064+.34*k)*r-v*.052*r,
                        u*.611-Y*.792*s,u*.792*s+Y*.611,.594*r,.092*r)
    feuille_dor(o,t-Y*.641*r-v*.07*r,u,Y,1.257*r,.117*r)
    o.boule(t-v*.103*r,(.138*r,.15*r,.117*r),DORURE,LAITON,8,4)


def drapeau(o,p,u,v,l,h,ton=ROUGE,queue=0.):
    """Étoffe froncée sur une hampe, ou drap tendu entre deux chevilles."""
    n=14
    def pan(i,j):
        x,y=i/n,j/8.
        phase=sin(10.*x+1.6*y)+.21*cos(14.*x+2.7*y)
        if queue:
            return p+u*x*l-Y*((y-.5)*h*(1.-x*.62)+.19*x*sin(x*5.236)+.166*x)+v*(phase*x*.44),x*.483
        t=h*y*(1.-.136*abs(2*x-1.)**1.67)
        return p+u*l*(x-.5)-Y*t+v*phase*(.064+.087*y),.109*y
    for j in range(8):
        for i in range(n):
            marge=(i in (0,13) or j in (0,7))
            ornement=(not queue and (i==6 or i==7 or (i in (3,10) and j in (2,3))
                       or (i in (4,9) and j==4) or (i in (5,8) and j==5)))
            couleur=JAUNE if marge or ornement else ton
            passages=[pan(k,l0) for k,l0 in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
            o.face([a for a,_ in passages],couleur,ÉTOFFE,
                   uv=[(i/n,j/8),((i+1)/n,j/8),((i+1)/n,(j+1)/8),(i/n,(j+1)/8)],
                   vent=[x for _,x in passages])


def pennon(o,p,u,v,h):
    o.fut(p,p+Y*h,.107,.068,CHATAIGNE,TRONC,9)
    for x in (.12,.34,h-1.773,h-.19,h-.036):
        disque(o,p+Y*x,Y,.131,.083,BRONZE,LAITON,8)
    o.fut(p+Y*h,p+Y*(h+.84),.21,.01,JAUNE,LAITON,8)
    t=p+Y*(h-.929)+u*.073
    drapeau(o,t,u,v,3.98,1.64,ROUGE,1.)


def jour(o,q,u,w,h,balcon=False,ton=CLAIR):
    """Baie profonde à plein cintre et croisillon forgé. Axe +Z vers le logis."""
    v=u.cross(Y)
    axes=equerre(u)
    r=w*.5
    b=q+Y*(h-r)
    cintre(o,b,u,v,r,r,.147,.372,ton,GRÈS,n=13,claveaux=True,cle=.039)
    cintre(o,b-v*.027,u,v,r-.048,r-.049,.061,.163,BRUN,BOIS,14)
    fond=b-v*.039
    o.bloc(fond-Y*(h-r)*.5,(w,.001+h-r,.073),"302936",VITRE,axes)
    for j in range(12):
        def a(k):
            return fond+u*r*cos(pi*k/12.)+Y*r*sin(pi*k/12.)
        o.face([fond,a(j),a(j+1)],"393c45",ÉMAIL)
    for s in (-1,1):
        cote=q+u*s*(r+.069)+Y*(h-r)*.5
        o.bloc(cote,(.178,h-r,.391),ton,GRÈS,axes)
        o.bloc(cote+Y*((h-r)*.5-.066),(.255,.153,.456),BRONZE,LAITON,axes)
    o.bloc(q-Y*.046,(w+.533,.169,.624),ton,GRÈS,axes)
    for a in (-.26,.0,.26):
        t=q+u*w*a-v*.086
        o.poutre(t,t+Y*(h-.085),.047,CHATAIGNE,BOIS)
    o.poutre(b-u*r,b+u*r,.074,CHATAIGNE,BOIS)
    if balcon:
        o.bloc(q-v*.32-Y*.189,(w+.78,.256,1.039),BAS,BLOC,axes)
        t=q-v*.767
        for i in range(7):
            a=t+u*((i-3)/6)*(w+.473)
            o.poutre(a,a+Y*.813,.053,BRUN,FER)
            disque(o,a+Y*.356,Y,.057,.118,JAUNE,LAITON,6)
        o.poutre(t+Y*.813-u*(r+.351),t+Y*.813+u*(r+.351),.076,BRONZE,LAITON)


def dome(o,p,w,h,r,n=16,flamme=True):
    """Pans à brisis concave et arêtiers. Le profil se relève aux pointes."""
    def t(k,j):
        z,f=[(1.043,.0),(.922,.112),(.561,.37),(.263,.692),(.137,.907),(.024,1.)][j]
        a=tau*k/n
        return p+radial(a)*w*z+Y*(h*f+w*.069*(1.+cos(a*4))*(1.-f)**7)
    for k in range(n):
        teinte=r.choice(EMAUX)
        for j in range(5):
            a,b,c,d=t(k,j),t(k+1,j),t(k+1,j+1),t(k,j+1)
            o.face([a,b,c,d],teinte,ARDOISE)
            nb=[2,4,4,2,1][j]
            for i in range(nb):
                s=i/nb
                a0,b0=a.lerp(d,s),b.lerp(c,s)
                u=(a0+b0)*.5-p
                u.y=0.
                avance=u.normalized()*.04
                o.poutre(a0+avance,b0+avance,.031 if i+j else .126,
                         VERT if i+j else DORURE,CUIVRE)
        o.courbe([t(k,j) for j in range(6)],[.093,.079,.062,.047,.034,.023],DORURE,CUIVRE,6)
        if k%4==0:
            b=t(k,0)
            o.boule(b,(.111,.14,.12),OR,LAITON,7,5)
            o.courbe([b-radial(k*tau/n)*.353,b,b+radial(k*tau/n)*.314+Y*.282],
                     [.098,.094,.014],BRONZE,LAITON,7)
    o.fut(p-Y*.188,p+Y*h*.067,w*.991,w*.938,CHATAIGNE,BOIS,n)
    t0=p+Y*h
    o.boule(t0,(.347,.41,.347),JAUNE,LAITON,12,6)
    if flamme: pennon(o,t0,X,Z,3.44)


def tourelle(g,k):
    """Pierres d'angle, bretèches et étage de guet d'un tambour du fort."""
    r=Random(4710+k)
    w,h=(6.3,18.1) if k==0 else (7.12,33.16) if k==1 else (4.613,12.76)
    cle="bastions"
    o=g.lot(cle,"BastionFort%d"%k,"Guet",True)
    p=point(0.,0.,0.)
    n=16
    o.fut(p-Y*1.14,p+Y*h,w,w,PIERRE,BLOC,n)
    for a,b,r0,rayon,ton in [(.0,.71,1.,1.14,BAS),(.67,2.13,1.14,1.033,BAS),
                            (2.12,2.45,1.065,1.069,CLAIR),(2.44,2.67,1.038,1.034,BRONZE),
                            (h-3.77,h-3.41,1.047,1.034,BAS),(h-.52,h-.21,1.092,1.117,CLAIR),
                            (h-.24,h+.24,1.12,1.12,BAS)]:
        o.fut(p+Y*a,p+Y*b,w*r0,w*rayon,ton,BLOC,n)
    per=w*cos(pi/n)
    largeur=2.*w*sin(pi/n)
    for j in range(n):
        v=-radial(tau*(j+.5)/n)
        u=Y.cross(v)
        q=-v*per
        axes=equerre(u)
        for i in range(4):
            t=q+u*r.uniform(-.27,.226)+Y*r.uniform(2.84,h-3.78)
            o.taille_douce(t,(r.uniform(.58,largeur*.69),r.uniform(.419,.772),.186),r.choice(CAILLOUX),GRÈS,axes=axes,k=2,coupe=.054)
        if j%2==1:
            jour(o,q+Y*(h-7.28)-v*.139,u,1.03,2.677,balcon=k==1)
            if k!=2:
                jour(o,q+Y*4.-v*.139,u,.451,1.687)
        else:
            if k!=2:
                t=q+Y*(h-4.113)-v*.491
                o.poutre(t-u*.949,t+u*.949,.076,BRONZE,LAITON)
                drapeau(o,t,u,v,1.437,4.81 if k==1 else 3.73,ROUGE)
        b=q+Y*(h-.428)-v*.48
        for a in (-.546,.546):
            f=b+u*a
            o.bloc(f+v*.264,(.44,1.293,1.16),BAS,BLOC,axes)
            o.poutre(f-v*.237-Y*.317,f+v*.679-Y*1.81,.356,CLAIR,GRÈS)
        t=q+Y*(h+.781)-v*.294
        o.bloc(t,(largeur*.74,1.38,.67),PIERRE,BLOC,axes)
        o.bloc(t+Y*.746,(largeur*.784,.194,.829),CLAIR,GRÈS,axes)
    if k==1:
        for i in range(16):
            v=radial(tau*(i+.5)/16.)
            p1=p+v*(per+.091)
            if i%2==1:
                jour(o,p1+Y*12.23,v.cross(Y),.939,3.684)
            else:
                drapeau(o,p1+Y*17.437+v*.296,v.cross(Y),-v,1.391,5.01,VERT)
        for y in (10.91,18.365):
            o.fut(p+Y*y,p+Y*(y+.393),w*1.071,w*1.031,CLAIR,GRÈS,n)
            disque(o,p+Y*(y-.112),Y,w*1.048,.17,BRONZE,LAITON,n)
    if k==2:
        o.fut(p+Y*(h+.4),p+Y*(h+1.793),w*.791,w*.783,CHATAIGNE,BOIS,n)
        pennon(o,p+Y*(h+1.744),X,Z,5.08)
    else:
        for i in range(8):
            v=-radial(tau*i/8.)
            u=Y.cross(v)
            t=p-v*w*.73+Y*h
            o.poutre(t,t+Y*3.578,.343,CHATAIGNE,BOIS)
            for s in (-1,1):
                o.poutre(t+Y*2.176,t+u*s*1.17+Y*3.37,.124,FONCE,BOIS)
            if i%2==0: lanterne(o,t-v*.22+Y*2.51,u,1.22)
        dome(o,p+Y*(h+3.374),w*1.093,10.437 if k==0 else 14.33,r)
    g.ajouter(cle,o)

def fortin(g,c,x,z,k,a):
    q=ici(x,z)
    w,h=[(6.3,18.1),(7.12,33.16),(4.613,12.76)][k]
    g.pose("bastions","BastionFort%d"%k,q,a)
    c.fut(q-Y*.41,q+Y*2.71,w*1.14,w*1.068,PIERRE,PLEIN,16)
    c.fut(q+Y*2.69,q+Y*(h+1.78),w,w,PIERRE,PLEIN,16)
    c.fut(q+Y*(h+1.71),q+Y*(h+[13.62,17.713,2.1][k]),w, .378,PIERRE,PLEIN,16)
    for i in range(6):
        alpha=i*tau/6.+a
        p=q+radial(alpha)*(w+.51)+Y*(h-1.17)
        ramee(g,p,alpha-pi*.5,g.r,7,1.42,1.344,331)


def chene(g,o,c,p,a,h,r,port=1.):
    """Le fût s'enroule d'un quart de tour et s'ouvre en six charpentières."""
    def t(k):
        return p+radial(a+k*2.91)*(.211+k*.93)*port+Y*(h*k)
    bois=r.choice(["644031","65442b","765134"])
    racine=h*.064*port
    tronc=[t(f) for f in [-.084,.0,.07,.19,.33,.449,.518,.592]]
    l=[2.,1.61,1.183,1.,.817,.711,.612,.396]
    o.courbe(tronc,[racine*k for k in l],bois,TRONC,13,lisser=True)
    for k in range(7):
        c.fut(tronc[k],tronc[k+1],racine*l[k]*.94,racine*l[k+1]*.94,BRUN,PLEIN,9)
    for j in range(9):
        u=radial(j*2.4+a)
        v=u.cross(Y)
        depart=tronc[3]+u*racine*.55
        pied=tronc[2]+u*racine
        bout=p+u*racine*r.uniform(2.61,4.117)-Y*.239
        t0=pied.lerp(bout,.67)+v*.432
        t0.y=p.y+r.uniform(-.041,.329)
        o.courbe([depart,pied,t0,bout],[racine*.461,racine*.47,racine*.311,.057],
                 melange(bois,r.uniform(.81,1.2)),TRONC,8,lisser=True)
        c.fut(pied,t0,racine*.384,racine*.241,BRUN,PLEIN,6)
    for i in range(7):
        alpha=i*2.387+a+.37*r.random()
        u=radial(alpha)
        v=u.cross(Y)
        pied=t(.354+.053*i)
        cote=h*r.uniform(.213,.356)*port
        fl=Y*h*(.86+.113*sin(i*7.124+alpha))
        sommet=p+u*cote+fl
        appui=pied.lerp(sommet,.48)+v*r.uniform(-1.6,1.49)-Y*r.uniform(.16,1.68)
        o.courbe([pied,appui,sommet],[racine*.617,racine*.414,racine*.159],
                 melange(bois,1.141),TRONC,9,lisser=True)
        for j in (-1,0,1):
            q=sommet+v*(j*.51*cote)+u*(.128*cote*(1-j*j))+Y*r.uniform(-.739,1.913)
            o.courbe([appui.lerp(sommet,.428),sommet+v*j*.139*cote,q],
                     [racine*.226,racine*.149,.063],bois,TRONC,7,lisser=True)
            e=r.uniform(.101,.144)*h*port
            g.pose("frondes","Canop%d"%r.randrange(6),q,alpha+j*.546,
                   (e*1.224,e*(.653+.08*j),e*1.089))
            if j: g.pose("frondes","Canop%d"%r.randrange(6),q-u*.376*e+Y*e*.828,
                         alpha+.83,(e*.976,e*.64,e*.803))
        if i%2==1:
            ramee(g,appui.lerp(sommet,.12),angle(v),r,6,1.6,2.361,395)
    q=p+Y*h
    g.pose("frondes","Canop1",q,a,(h*.26*port,h*.146,h*.251*port))


def rempart(g,o,c,p,f,h,r,ouvrable=False):
    """Couronnement sur consoles, corps de mur et front de taille individuel."""
    u=(f-p).normalized()
    v=u.cross(Y)
    axes=(u,Y,v)
    l=(f-p).length
    centre=(p+f)*.5
    o.bloc(centre+Y*(h*.5-.467),(l,h+.849,3.396),PIERRE,BLOC,axes)
    c.bloc(centre+Y*(h*.5-.703),(l,h+1.406,3.397),PIERRE,PLEIN,axes)
    for z,b,t in [(1.57,.79,BAS),(1.83,.16,DORURE),(h-1.18,.27,BAS),(h-.319,.32,CLAIR),(h-.091,.182,BAS)]:
        o.bloc(centre+Y*z,(l+.027,b,3.94),t,BLOC if t==BAS else GRÈS,axes)
    for s in (-1,1):
        m=ceil(l/3.033)
        w=l/m
        for j in range(m):
            a=p+u*w*(j+.5)
            b=a+v*1.734*s+Y*h
            o.bloc(b-Y*.108,(w-.018,.209,.959),CLAIR,GRÈS,axes)
            if s==-1 or not ouvrable:
                o.bloc(b+Y*.336,(w-.007,.68,.641),PIERRE,BLOC,axes)
                o.bloc(b+Y*.987,(w*.557,.647,.652),PIERRE,BLOC,axes)
                o.bloc(b+Y*1.391,(w*.613,.224,.799),CLAIR,GRÈS,axes)
                for x in (-.41,.41):
                    o.poutre(b+u*x+v*s*.326-Y*.159,b+u*x-v*s*.162-Y*1.151,.251,BAS,GRÈS)
                if j%3==0:
                    ramee(g,b+v*.513*s-Y*.307,angle(u) if s<0 else angle(u)+pi,r,
                          r.choice([0,5,6,6,7]),r.uniform(.876,1.46),r.uniform(1.11,2.52),333)
            if j%3==0:
                q=a+v*s*1.61
                o.bloc(q+Y*h*.438,(.86,h*.88,1.083),BAS,BLOC,axes)
                o.bloc(q+Y*(h-2.117),(.97,.611,1.26),CLAIR,GRÈS,axes)
                c.bloc(q+Y*h*.453,(.817,h*.917,1.093),BAS,PLEIN,axes)
                if h>8. and s<0:
                    drapeau(o,q-v*.846+Y*(h-2.44),u,v,1.09,h*.398,
                            r.choice([VERT,ROUGE,VIGNE]))
            for k in range(6):
                q=a+u*w*r.uniform(-.44,.44)+v*1.688*s+Y*r.uniform(.062,h-1.092)
                o.taille_douce(q,(r.uniform(.47,1.18),r.uniform(.218,.568),r.uniform(.142,.278)),
                               r.choice(CAILLOUX),GRÈS,axes=axes,k=2,coupe=.033)
        if s<0 or not ouvrable:
            c.bloc(centre+Y*(h+.549)+v*1.734*s,(l,1.098,.661),BAS,PLEIN,axes)


def grille(o,p,u,v,w,h):
    """Herse relevée. Les tiges montent dans la chambre au-dessus du seuil."""
    n=ceil(w/.451)
    for k in range(n):
        q=p+u*w*((k+.5)/n-.5)
        o.bloc(q+Y*h*.5,(.113,h,.106),CHATAIGNE,BOIS,equerre(u))
        o.fut(q-Y*.389,q,.007,.127,BRONZE,FER,6)
        for j in range(3):
            disque(o,q+Y*(j*.41+.217)-v*.096,v,.047,.061,OR,LAITON,7)
    for i in range(5):
        a=p+Y*(i*.41+.217)-v*.094
        o.poutre(a-u*w*.5,a+u*w*.5,.087,BRUN,FER)


def portail(g,o,c,p,u,v,w,h,d,r):
    """Seuil à doubles battants sur gonds, chaînes et intrados en claveaux."""
    axes=equerre(u)
    rayon=w*.5
    q=p+Y*h+v*d*.5
    # Voûte et côtés, puis la peau au-dessus des reins de l'arc.
    cintre(o,q,u,v,rayon,3.011,1.22,d,BAS,GRÈS,28)
    cintre(c,q,u,v,rayon,3.011,1.114,d,BAS,PLEIN,18)
    for s in (-1,1):
        cote=p+u*s*(rayon+2.068)+v*d*.5
        o.bloc(cote+Y*2.117,(4.137,5.352,d),PIERRE,BLOC,axes)
        c.bloc(cote+Y*3.961,(4.137,9.09,d),BAS,PLEIN,axes)
        o.bloc(cote+u*s*.592+Y*(h+2.066),(2.941,4.241,d),PIERRE,BLOC,axes)
        c.bloc(cote+u*s*.584+Y*(h+2.066),(2.944,4.241,d),BAS,PLEIN,axes)
    o.bloc(q+Y*5.176,(w+8.29,2.673,d+.07),PIERRE,BLOC,axes)
    for s in (-1,1):
        a=p+v*(.0 if s==-1 else d)
        for z,rayon2,fond,largeur,ton,mat in [(.0,rayon,.688,.391,CLAIR,GRÈS),
                                       (.129,rayon+.394,.693,.833,PIERRE,GRÈS),
                                       (.173,rayon+1.237,.731,.186,DORURE,LAITON)]:
            cintre(o,a+Y*h+v*z*s,u,v,rayon2,3.009+rayon2-rayon,largeur,fond,
                   ton,mat,31,claveaux=mat==GRÈS,cle=.15 if mat==GRÈS else .0)
        for j in (-1,1):
            b=a+u*j*(rayon+.589)
            for k in range(7):
                t=b+Y*h*(k+.5)/7.
                o.taille_douce(t,(1.183,h/7.-.022,1.083),r.choice(CAILLOUX),GRÈS,axes=axes,k=1,coupe=.039)
                if k%2==0:
                    disque(o,t+v*s*.598,v,.116,.127,BRONZE,LAITON,9)
            t=b+v*.806*s
            o.bloc(t+Y*2.03,(.319,3.772,.286),VERT,CUIVRE,axes)
            for y in (.22,.61,3.61,h-.42):
                o.bloc(t+Y*y,(.412,.259,.412),DORURE,LAITON,axes)
            a1=t+Y*3.368+v*s*.752
            o.poutre(t+Y*3.339,a1,.142,CHATAIGNE,BOIS)
            lanterne(o,a1-Y*.659,u,1.876)
            g.eclairer(a1-Y*.714,"ffbd5b",7.373,1.87)
        a1=a+Y*(h+3.536)+v*s*.73
        disque(o,a1,v,1.261,.217,VERT,CUIVRE,18)
        anneau(o,a1+v*s*.124,u,Y,1.268,.091,DORURE,LAITON,26)
        insigne(o,a1+v*s*.214,-u*s,.86)
    grille(o,p+Y*(h+.423)+v*.781,u,v,w,2.764)
    # Battants de chêne ouverts vers les joues intérieures du porche.
    for s in (-1,1):
        t=p+u*s*(rayon-.287)+v*1.21
        for i in range(11):
            a=t+v*(i+.5)*(rayon*.912/11)
            haut=h+1.871*sqrt(1.-(1.-(i+.5)/11)**2)
            o.bloc(a+Y*haut*.5,(.26,haut,rayon*.912/11.-.009),melange(FONCE,.9+.2*sin(i*.713)),BOIS,axes)
        for y in (.441,1.93,3.36):
            a=t-u*s*.153+Y*y
            o.poutre(a,a+v*(rayon*.93),.187,BRUN,FER)
            for j in range(6):
                disque(o,a-u*s*.113+v*(.17+.622*j),u,.066,.059,DORURE,LAITON,9)
        c.bloc(t+Y*2.713+v*(rayon*.46),(.387,5.554,rayon*.931),BAS,PLEIN,axes)
        anneau(o,t-u*s*.17+v*3.08+Y*1.314,v,Y,.177,.034,JAUNE,LAITON,18)
