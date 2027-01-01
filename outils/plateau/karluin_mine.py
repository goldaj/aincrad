"""Le chevalement et la descente de Mananarena.

Le tablier octogonal prolonge exactement les huit rues en éventail.
Deux panneaux pleins reprennent les voies obliques. Les six panneaux
ajourés montrent la charpente basse et le croisement des bennes.
"""
from karluin_mecanique import *
from karluin_fosse import (ORIENT, ANGLE, RIVE, PENTE, PLANCHER, PALIER, GALERIE,
                            DESCENTE)

P=point(0,PLANCHER,0)
U=Y.cross(radial(ANGLE))
VUE=radial(ANGLE)
TRAME=9.61
W=RIVE*PENTE
ROCHE="715866"
PLANCHES=("aa6846","965537","93553a","ae7450","ad6942","c38854")
CORDES="ba8c59"


def poste(x,y,z):
    return U*x+Y*y+VUE*z


def passerelle(o,d,c,a,b,l,h=.21,regle=.284,garde=True):
    """Lames sur traverses. Le pied rencontre un seul plan incliné."""
    axe=b-a
    v=point(axe.x,0,axe.z).normalized()
    u=Y.cross(v)
    n=ceil((b-a).dot(v)/regle)
    ep=abs(axe.y)/n
    for i in range(n):
        t=a.lerp(b,(i+.5)/n)
        q=t-Y*(.5*h-.5*ep)
        o.bloc(q,(l,h+ep,(b-a).dot(v)/n-.006),PLANCHES[(i*31+int(a.x))%6],BOIS,equerre(u))
        for s in (-1,1):
            t=q+u*(l*.5-.146)*s
            clou(d,t+Y*(h+ep)*.5,Y,.032)
        if ep>.01:
            t=q+Y*(h+ep)*.5+v*(.5-1./17)*(b-a).dot(v)/n
            o.bloc(t,(l,.027,.049),CHANT,LAITON,equerre(u))
    x=u*l*.5
    c.face([a-x,b-x,b+x,a+x],PIERRE)
    for s in (-1,1):
        p=x*s-u*s*.094
        o.poutre(a+p-Y*.243,b+p-Y*.243,.264,CHOCOLAT,BOIS,.32)
        if garde:
            rambarde(d,c,a+p,b+p,1.56)
    o.poutre(a-Y*.302,b-Y*.302,.41,PEAU,BOIS,.271)


def ceinture(g,o,d,c,r):
    """Du carré évidé du terrain au tambour à seize pans."""
    a=[ORIENT+i*tau/16 for i in range(16)]
    a.extend((pi_carre+tau/8) for pi_carre in [0.,tau/4,tau/2,tau*.75])
    a.sort()
    for i in range(len(a)):
        v,w=radial(a[i-1]),radial(a[i])
        def bord(v): return P+v*(22.5/max(abs(v.x),abs(v.z)))
        def rive(t,v):
            v0=radial(ORIENT+(floor((t-ORIENT)*16/tau+.000001)+.5)*tau/16)
            return P+v*(20*cos(tau/32)/v.dot(v0))
        m,n=rive(a[i-1],v),rive(a[i],w)
        points=[m,n,bord(w),bord(v)]
        for objet in (o,c): objet.face(points,"a17e64",GRÈS)
        t=(n-m).normalized()
        j=Y.cross(t)
        for k in range(2):
            couche=1.069 if k==1 else .982
            pas=(n-m).length/ceil((n-m).length/(1.118 if k else 1.33))
            for z in range(round((n-m).length/pas)):
                q=m+t*(z+.5)*pas+j*(.162+k*.427)
                moellon(d,q-Y*.039,pas-.011,.113,.402,t,melange("b09b82",couche*r.uniform(.83,1.16)),
                        .03,z+k*.7)
    for i in range(16):
        t=ORIENT+(i+.5)*tau/16
        v=radial(t)
        u=Y.cross(v)
        m=P+v*(20*cos(tau/32))
        l=40*sin(tau/32)
        fond=-45.
        # La voie de roulage sort par la face plane de la galerie au sud-ouest.
        if i in (8,9):
            a=P-VUE*RIVE
            p=a+U*W*.5*(1 if i==8 else -1)
            for y,h in [(fond,GALERIE-fond-.23),(6.1,2.719)]:
                bloc(o,c,p+Y*(y+h*.5-9.)-VUE*.42,(W,h,.87),ROCHE,ROC,U,0)
            for s in ([1] if i==8 else [-1]):
                bloc(o,c,a+U*(W+4.58)*.5*s+Y*(3.25-9.)-VUE*.421,(W-4.58,5.88,.89),
                     ROCHE,ROC,U,.067)
            # Sous la gorge triangulaire au bord extérieur.
            if i==8: o.face([P-VUE*20.-Y*.01,a+U*W-Y*.01,a-U*W-Y*.01],PEAU,BOIS)
        else:
            bloc(o,c,m+v*.723-Y*((9.-fond)*.5+.161),(l+.45,9.-fond,1.46),ROCHE,ROC,u,0)
            for j in range(2 if i in (0,1) else 0,11):
                h=5.89-j*4.06
                ton=r.choice(("765059","7a5a53","59475a","463b4a","825f55"))
                q=m-Y*(9.-h)-v*.112
                for s in (-1.,1.):
                    x=q+u*1.93*s
                    o.boule(x,(r.uniform(1.82,2.52),r.uniform(1.99,2.94),r.uniform(1.55,2.21)),
                            melange(ton,max(.34,1.-.065*j)),ROC,6,3,.16)
        # Cuvelage interrompu au droit de la sortie.
        for h in (8.53,6.51,1.77,-3.35,-8.93,-16.11,-25.13,-35.13):
            if i in (8,9) and h>-.5: continue
            q=m-Y*(9.-h)-v*.663
            o.bloc(q,(l,.42,.591),ACIER if h>8. else CHOCOLAT,FER if h>8. else BOIS,equerre(u))
        q=P+radial(ORIENT+i*tau/16)*18.83
        if i not in (1,9):
            axe_bois(o,d,q-Y*46.,u,45.983,.652,PEAU)
            for h in (.33,4.,7.14,15.92,24.83,39.86):
                frettage(o,q-Y*h,u,.668,.23,FER_BRUNI,False)
        if i%2==1 and i not in (1,9):
            baladeuse(g=g,o=o,d=d,p=q-Y*1.66-v*.677,u=u,e=1.76,chute=1.51)
    disque(o,P-Y*51.57,Y,20.79,1.13,"111222",ROC,18)


def lames(g,o,d,c,r,j):
    """Parallèles à la corde du secteur, du centre vers le bord."""
    t=ANGLE+j*tau/8
    v=radial(t)
    u=Y.cross(v)
    def position(x,z): return P+u*x+v*z
    def x1(z): return -z*PENTE
    def x2(z): return z*PENTE
    def gauche(z): return -z*PENTE+2.21
    # La route des bains passe à l'est de la sixième traverse.
    def droite(z): return z*(PENTE-.304) if j==5 else z*PENTE-2.21
    def section(avant,fin,gu,dr):
        n=ceil((fin-avant)/.318)
        def contour(z1,z2,m):
            a,b,j,k=m
            if abs(a-b)<.00001: return [position(a,z1),position(j,z2),position(k,z2)]
            if abs(j-k)<.00001: return [position(a,z1),position(j,z2),position(b,z1)]
            return [position(a,z1),position(j,z2),position(k,z2),position(b,z1)]
        c.face(contour(avant,fin,(gu(avant),dr(avant),gu(fin),dr(fin))),PIERRE)
        for i in range(n):
            z1=avant+(fin-avant)*i/n
            z2=avant+(fin-avant)*(i+1)/n
            coins=contour(z1,z2,(gu(z1),dr(z1),gu(z2),dr(z2)))
            ton=r.choice(PLANCHES)
            o.face(coins,ton,BOIS)
            o.face([q-Y*.232 for q in reversed(coins)],melange(ton,.681),BOIS)
            for k,b in enumerate(coins):
                a=coins[k-1]
                if (b-a).length>.017: o.face([a,b,b-Y*.232,a-Y*.232],melange(ton,.76),BOIS)
            if dr(z2)-gu(z2)>.72:
                a=position(gu(z2)+.213,z2-.036)
                b=position(dr(z2)-.213,z2-.036)
                d.poutre(a,b,.013,CHOCOLAT,BOIS)
                if i%2==0:
                    clou(d,a+u*.098-v*.088,Y,.036)
                    clou(d,b-u*.098-v*.088,Y,.036)
    section(0.,TRAME,x1,x2)
    if j in (2,6):
        section(TRAME,RIVE,x1,x2)
    else:
        section(TRAME,RIVE,x1,gauche)
        section(TRAME,RIVE,droite,x2)
        for limite in (gauche,droite):
            a,b=[position(limite(k),k) for k in (TRAME,RIVE)]
            rambarde(d,c,a,b,1.81)
            o.poutre(a-Y*.305,b-Y*.305,.22,PEAU,BOIS,.424)
            for q in (a,b):
                o.poutre(q,q+Y*1.178,.134,PEAU,BOIS)
                disque(d,q+Y*1.206,Y,.122,.082,OR,LAITON,8)
        a,b=[position(h(TRAME),TRAME) for h in (gauche,droite)]
        rambarde(d,c,a,b,1.61)
        o.poutre(a-Y*.361,b-Y*.361,.36,CHOCOLAT,BOIS)
        a,b=[position(h(RIVE),RIVE) for h in (gauche,droite)]
        intervalles=[(a,b)] if j!=0 else [(a,position(-1.492,RIVE)),(position(1.492,RIVE),b)]
        for a,b in intervalles:
            rambarde(d,c,a,b,1.64)
            o.poutre(a-Y*.316,b-Y*.316,.42,CHOCOLAT,BOIS)
    def f(z): return W*(20.-z)/(20.-RIVE)
    section(RIVE,20.,lambda k:-f(k),f)
    a=P+radial(t-tau/16)*.36
    b=P+radial(t-tau/16)*20.
    d.poutre(a,b,.047,FER_BRUNI,FER,.026)
    o.poutre(a-Y*.482,b-Y*.482,.45,CHOCOLAT,BOIS,.51)
    for k in range(12):
        clou(d,a.lerp(b,(k+.5)/12)+Y*.016,Y,.037)
    # Piles intermédiaires. Leurs têtes restent en retrait du nez de marche.
    q=position(x1(TRAME),TRAME)-Y*.226
    axe_bois(o,d,q-Y*32.,u,32.,.477,CHOCOLAT)
    for k in range(5): frettage(o,q-Y*(1.9+k*4.66),u,.505,.188,FER_BRUNI,False)
    o.poutre(q-Y*4.82,q+radial(t-tau/16)*6.15,.329,PEAU,BOIS)
    o.poutre(q-Y*3.94,q-radial(t-tau/16)*3.95,.265,PEAU,BOIS)
    # Enture et renfort sur la poutre du bas, sans barre au travers des escaliers.
    for y in (-7.15,-15.31,-22.18):
        a,b=[position(x,TRAME)+Y*(y-9.) for x in (x1(TRAME),x2(TRAME))]
        o.poutre(a,b,.309,FER_BRUNI,BOIS)
        o.poutre(a+Y*4.95,b,.289,PEAU,BOIS)
        o.poutre(b+Y*4.95,a,.239,CHOCOLAT,BOIS)
    if j not in (0,4):
        baladeuse(g,o,d,q-v*.732-u*.512-Y*1.616,u,1.36,"e59a54",1.58,8.52,2.83)


def descente(g,o,d,c,r):
    for (z,y),(z2,y2) in zip(DESCENTE[1:-2],DESCENTE[2:-1]):
        largeur=3.12 if z>-8.91 else 5.37
        passerelle(o,d,c,poste(0.,y,z),poste(0.,y2,z2),largeur,regle=.365 if y!=y2 else .26)
    for s in (-1,1):
        q=poste(s*2.554,GALERIE,-8.93)
        rambarde(d,c,q,poste(s*1.46,GALERIE,-8.93),1.)
        for z,y in ((RIVE,9.),(9.61,PALIER),(7.13,PALIER),(-1.,2.77),(-8.93,GALERIE),(-15.55,GALERIE)):
            w=1.738 if z>-8.92 else 2.91
            p=poste(s*w,y,z)
            if z!=RIVE:
                axe_bois(o,d,p-Y*(16.+y),U,16.+y,.368,PEAU)
                frettage(o,p-Y*.22,U,.391,.163,ACIER)
            if z in (7.13,-8.93,RIVE,-15.55):
                p=poste(s*(1.611 if z>-8.92 else 2.63),y,z)
                o.poutre(p,p+Y*2.162,.166,CHOCOLAT,BOIS)
                o.poutre(p+Y*2.061,p+Y*2.061+U*(s*.55),.132,PEAU,BOIS)
                baladeuse(g,o,d,p+U*(s*.445)+Y*1.779,U,1.1,"ffca73" if z>-.5 else "9ae0d4",.281,6.77,1.26)
    # Sous le tablier, trois arbalétriers et les poulies de renvoi.
    for z in [-6.,.32,5.12]:
        q=poste(0.,7.51,z)
        o.poutre(q-U*7.76,q+U*7.76,.389,CHOCOLAT,BOIS,.324)
        for s in (-1,1):
            p=q+U*(3.38*s)
            o.poutre(p+Y*.318,p-Y*.737,.221,FER_NOIR,FER)
            roue(o,p-Y*.881,U,Y,.727,8,0,True)
            if abs(z)<1.:
                a=p+U*.672*s-Y*.866
                b=a-Y*27.33
                o.fut(a,b,.057,.057,CORDES,BOIS,7)
                o.fut(b,b-Y*3.16,.437,.526,ACIER,FER,10)
    for z in (3.14,-4.17):
        for s in [-1,1]:
            a=poste(2.42*s,8.584,z)
            b=poste(9.83*s,7.166,z)
            cable(d,a,b,1.16,.049,CORDES,14)
            baladeuse(g,o,d,a.lerp(b,.55)-Y*1.59,U,1.51,"7ee4d9",.46,7.1,1.86)


def benne(g,o,d,p,v,r,charge):
    u=Y.cross(v)
    # Fond de seau élargi par des brancards. Le câble se termine dans une chape.
    disque(o,p+Y*.114,Y,1.02,.198,FER_NOIR,FER,18)
    for i in range(24):
        a,b=[radial(k*tau/24) for k in (i+.012,i+.989)]
        col=r.choice(PLANCHES)
        o.face([p+a*.961,p+a*1.243+Y*1.931,p+b*1.243+Y*1.931,p+b*.961],col,BOIS)
        o.face([p+b*.961,p+b*1.221+Y*1.931,p+a*1.221+Y*1.931,p+a*.961],col,BOIS)
        for h in (.271,1.063,1.731):
            w=(a+b).normalized()
            clou(d,p+w*(.961+h*.148+.069)+Y*h,w,.061)
    for h in (.263,1.045,1.738,1.936):
        anneau(o,p+Y*h,X,Z,.966+h*.148,.097,FER_NOIR,FER,24)
        anneau(d,p+Y*(h+.003),X,Z,.951+h*.148,.082,PEAU,CUIVRE,24)
    for s in (-1,1):
        a=p+u*(1.304*s)+Y*1.317
        b=p+Y*3.611
        o.poutre(a,b,.148,ACIER,FER,.115)
        disque(o,a,u,.267,.372,FERRURE,FER,9)
        disque(d,a+u*.199*s,u,.119,.06,OR,LAITON,8)
    q=p+Y*3.742
    anneau(o,q,u,Y,.231,.067,BRONZE,LAITON,14)
    anneau(o,q+Y*.363,v,Y,.221,.067,FER_NOIR,FER,14)
    if charge:
        disque(o,p+Y*1.695,Y,1.133,.191,MINERAI[3],ROC,16)
        charbon(o,d,p+Y*1.871,u,1.511,1.536,r,48,.346)
    else:
        g.eclairer(p+Y*1.227,"78d5ba",8.65,2.1)


def nacelle(g,o,d,c,r):
    v=radial(ANGLE+pi/4)
    u=Y.cross(v)
    haut=17.65
    t=P+Y*haut
    # Pieds opposés sur les quatre travées ajourées, libres au droit des rues.
    for i in range(4):
        b=radial(ANGLE+pi/4+i*pi/2)
        a=Y.cross(b)
        for z,h in [(8.76,9.21),(20.54,4.32)]:
            p=P+b*z
            largeur=.934 if z<10 else 1.046
            bloc(o,c,p+Y*.446,(1.584,1.082,1.584),"9a6f5a",BLOC,a,.082)
            assise(o,p+Y*.952,(1.676,.193,1.676),PÂTE,GRÈS,a)
            axe_bois(o,d,p+Y,a,h,largeur,PEAU)
            c.bloc(p+Y*(1+h*.5),(largeur,h,largeur),PIERRE,PLEIN,equerre(a))
            frettage(d,p+Y*2.613,a,largeur,.294,FER_NOIR)
            for s in (-1,1):
                q=p+a*s*.672+Y*1.793
                disque(o,q,a,.27,.39,FERRURE,FER,10)
                disque(d,q+a*.217*s,a,.138,.096,OR,LAITON,8)
            # Une lampe protégée sous le collier, tournée vers l'extérieur.
            q=p+b*.869+Y*3.842
            o.poutre(q-b*.551,q+b*.25,.145,ACIER,FER)
            baladeuse(g,o,d,q-Y*.681,a,1.36,"ffd587",.674,6.35,1.51)
        q=P+b*8.76
        w=P+b*20.54
        o.poutre(w+Y*4.44,q+Y*10.182,.651,CHENE,BOIS,.805)
        o.poutre(w+Y*3.561,q+Y*6.37,.471,CHOCOLAT,BOIS,.458)
        for k in range(7):
            x=k/7.
            y=(k+1)/7.
            def diag(x):
                return (w+Y*4.44).lerp(q+Y*10.182,x)
            def bas(x):
                return (w+Y*3.561).lerp(q+Y*6.37,x)
            o.poutre(diag(x),bas(y),.226,PIN,BOIS)
            o.poutre(diag(y),bas(y),.287,FER_BRUNI,FER)
            disque(d,diag(y),a,.186,.818,ACIER,FER,8)
        f=P+radial(ANGLE+pi/4+(i+1)*pi/2)*8.76
        for y in (6.211,9.45):
            o.poutre(q+Y*y,f+Y*y,.626,PEAU,BOIS,.475)
        o.poutre(q+Y*4.35,q.lerp(f,.28)+Y*6.153,.379,PEAU,BOIS)
        o.poutre(f+Y*4.35,f.lerp(q,.28)+Y*6.153,.379,PEAU,BOIS)
        for j in range(6):
            a0=q.lerp(f,(j+.501)/6.)+Y*9.471
            x0=q.lerp(f,j/6.)+Y*6.261
            x1=q.lerp(f,(j+1)/6.)+Y*6.261
            o.poutre(a0,x0,.246,PIN,BOIS)
            o.poutre(a0,x1,.219,FER_NOIR,FER)
        m=q.lerp(f,.5)+Y*6.263
        vw=(q-f).normalized()
        n=vw.cross(Y)
        for sens in (1.,-1.):
            roue(o,m+n*.441*sens+Y*.912,vw,Y,1.317,9,23)
        b0=q+Y*9.64
        b1=P+b*5.49+Y*14.19
        o.poutre(b0,b1,.782,CHENE,BOIS)
        o.poutre(b1,t,.45,PIN,BOIS)
        if i%2==1:
            for s in (-1,1):
                o.poutre(b0,t+v*9.57*s,.496,PEAU,BOIS)
                cable(o,t+v*(12.67*s),w+Y*5.21,1.027,.073,"54454a")
    # Deux supports ajourés à tête de cheval. Le câble porteur glisse dans le réa.
    for s in (-1,1):
        q=t+v*(11.53*s)
        axe=q+u*.351
        disque(o,q,u,.386,5.336,ACIER,FER,12)
        roue(o,axe,v,Y,2.77,14,0,True)
        roue(o,axe-u*.843,v,Y,2.18,13,35)
        for k in (-1,1):
            p=P+v*(s*8.76)+Y*7.652
            o.poutre(p+u*.356*k,q+u*(1.941*k),.498,PEAU,BOIS)
            o.poutre(q+u*(1.941*k),P+v*(20.54*s)+Y*5.131,.433,FER_BRUNI,BOIS)
            if s==1:  # Entre les deux réas, la même traverse vue de chaque bout.
                o.poutre(q+u*(1.941*k),t+u*(1.941*k)-v*11.53,.411,PIN,BOIS)
            disque(o,q+u*(k*2.514),u,.631,.338,FER_NOIR,FER,10)
            disque(o,q+u*(k*2.711),u,.339,.068,OR,LAITON,8)
        a=axe+v*(s*2.624)
        z=a-Y*(14.891 if s==1 else 28.679)
        o.fut(a,z,.092,.092,CORDES,BOIS,8)
        benne(g,o,d,z-Y*4.22,v,r,s==1)
        disque(d,z+Y*.061,Y,.148,.367,FER_BRUNI,FER,10)
    cable(o,t+u*.351+Y*2.636-v*11.54,t+u*.351+Y*2.636+v*11.54,.192,.076,CORDES)
    # Atelier suspendu de la machine, auvents opposés et pipeline au-dessus de la place.
    for j in (-1.,1.):
        a=P+Y*13.611+u*1.941*j
        o.poutre(a-v*10.81,a+v*10.81,.626,FER_NOIR,FER)
        for i in range(8):
            b=a+v*((i-3.5)*2.63)
            o.poutre(b-v*1.315,b+Y*3.941+v*1.315,.166,MELÈZE,BOIS)
            o.poutre(b+v*1.315,b+v*1.315+Y*3.941,.226,PEAU,BOIS)
    q=P+Y*13.387
    o.bloc(q,(9.12,.366,9.71),PIN,BOIS,equerre(u))
    o.bloc(q+Y*1.827,(6.14,3.319,7.223),"b65a32",BOIS,equerre(u))
    for j in range(4):
        z=radial(ANGLE+pi/4+j*pi/2)
        x=Y.cross(z)
        a=q+z*(3.092 if j%2 else 3.622)
        for i in (-1,0,1):
            p=a+x*i*1.921
            o.bloc(p+Y*1.973,(1.384,1.213,.154),"f9a849",LAMPE,equerre(x))
            for k in (-1,0,1):
                o.bloc(p+Y*1.973+x*.674*k,(.084,1.253,.203),ACIER,FER,equerre(x))
            for k in (-1,1):
                o.bloc(p+Y*(1.973+k*.61),(1.593,.146,.271),ACIER,FER,equerre(x))
        for s in (-1,1):
            o.bloc(a+x*(2.937 if j%2==0 else 3.354)*s+Y*1.86,(.287,3.773,.281),CHOCOLAT,BOIS,equerre(x))
    for k in (-1,1):
        a=q+u*4.17*k+Y*3.33
        b=q+Y*5.49
        for i in range(15):
            p0,p1=a.lerp(b,i/15.),a.lerp(b,(i+1)/15.)
            o.face([p0-v*4.751,p0+v*4.751,p1+v*4.751,p1-v*4.751] if k<0 else
                   [p0+v*4.751,p0-v*4.751,p1-v*4.751,p1+v*4.751],melange(PETROLE,.8+.32*r.random()),ARDOISE)
        for i in range(13):
            w=v*((i-6)*.78)
            o.poutre(a+w,b+w,.134,BRONZE,CUIVRE)
        o.poutre(a-v*4.78,a+v*4.78,.243,PEAU,BOIS)
        m=q+v*4.62*k
        for i in range(5):
            p=m+u*(i-2)*1.78
            o.poutre(p,p+Y*1.242,.119,FERRURE,FER)
        for h in (.628,1.278): o.poutre(m+Y*h-u*3.56,m+Y*h+u*3.56,.092,OR,LAITON)
    # La rose d'assemblage est enfoncée entre les lames du tablier.
    for i in range(4): anneau(d,P+Y*.016,X,Z,1.23+i*.357,.026,BRONZE if i%2 else ACIER,LAITON,52)
    for i in range(16):
        a=radial(ORIENT+i*tau/16)
        b=a.cross(Y)
        q=P+Y*.021
        d.face([q+a*.178,q+a*.65+b*.171,q+a*1.184],OR,LAITON)
        d.face([q+a*.178,q+a*1.184,q+a*.65-b*.171],PETROLE,ÉMAIL)
        clou(d,q+a*1.593,Y,.064)
    disque(o,P+Y*.019,Y,.267,.071,BRONZE,LAITON,16)


def carreau(o,points,ton,couleur,mat=GRÈS,y=.029):
    m=sum(points,Y*0.)/len(points)
    pave=[q.lerp(m,.018)+Y*(y+.011) for q in points]
    o.face(pave,ton,mat)
    for i,b in enumerate(points):
        a=points[i-1]
        o.face([a-Y*.009,b-Y*.009,pave[i],pave[i-1]],couleur,mat)


def parvis(g,o,d,c,r):
    """Les grands lits de remploi couvrent jusqu'aux coins du terrain retiré."""
    pas=tau/16
    for j in range(16):
        t=ORIENT+(j+.5)*pas
        v=radial(t)
        u=Y.cross(v)
        def p(x,z):
            return P+v*z+u*(x*z*sin(pas/2)/cos(pas/2))
        a=20*cos(pas/2)+.78
        b=32.64
        o.face([p(-1,a)+Y*.004,p(-1,b)+Y*.004,p(1,b)+Y*.004,p(1,a)+Y*.004],
               "6c5045",ROC)
        for k in range(14):
            z1,z2=[a+(b-a)*l/14 for l in (k,k+1)]
            n=6+k//4
            fins=[-1.]+[-1.+(i+(.291 if k%2 else -.213))*2/n for i in range(1,n)]+[1.]
            for i,(l,h) in enumerate(zip(fins,fins[1:])):
                ton="a38a75" if k not in (0,1,7,13) else ("775c53" if k==1 else "cfac7e")
                couleur=melange(ton,r.uniform(.81,1.14))
                coins=[p(l,z1),p(l,z2),p(h,z2),p(h,z1)]
                carreau(o,coins,couleur,melange(ton,.496),GRÈS,r.uniform(.014,.032))
                if (k==7 or k==13) and i%2==0:
                    e=sum(coins,Y*0.)*.25+Y*.054
                    d.face([e+u*.181,e-v*.18,e-u*.181,e+v*.18],PETROLE,ÉMAIL)
                    clou(d,e,Y,.053)
        for k in range(12):
            q=p(-1,a+(b-a)*(k+.5)/12.)
            m,n=[p(-1,a+(b-a)*(k+x)/12.) for x in (0,1)]
            d.poutre(m+Y*.051,n+Y*.051,.063,BRONZE if j%2==0 else FER_NOIR,FER,.031)
            clou(d,q+Y*.076,Y,.045)
    # Les voies convergent sur le couvercle, entre réserves de charbon et outils.
    for j in (0,1,3,4,5,7):
        v=radial(ANGLE+j*tau/8)
        u=Y.cross(v)
        if j==0:
            for s in (-1,1):
                q=P+u*s*4.812+v*22.16
                bloc(o,c,q+Y*.358,(2.415,.763,1.34),FER_BRUNI,BOIS,u,.025)
                caisse(d,q+Y*.743,(1.912,.983,1.087),u,True)
                for k in (-1,1): baril(d,q+u*k*1.62+Y*.04,.997,.371,ouvert=k==s)
            continue
        if j==5: continue
        s=-1. if j in (1,7) else 1.
        t=P+v*25.761+u*(1.677*s)
        a,b=t-v*3.071,t+v*6.949
        rails(o,d,a,b)
        berline(o,d,c,t+Y*.031,v,r,r.choice([PETROLE,SUREAU,PIN]),j!=3)
        for k in (0,1):
            o.poutre(b-u*.946+Y*(.174+.38*k),b+u*.946+Y*(.174+.38*k),.236,CHOCOLAT,BOIS)
        for k in (-1,1):
            o.poutre(b+u*.707*k,b+u*.707*k+Y*.854,.136,SUREAU,BOIS)
        c.bloc(b+Y*.339,(2.,.71,.283),PIERRE,PLEIN,equerre(u))
        # Deux lampes sur pieds, quelques outils dans le bac de service.
        q=t-u*(3.46*s)
        bloc(o,c,q+Y*.271,(2.31,.593,1.635),PIN,BOIS,u)
        charbon(o,d,q+Y*.554,u,2.079,1.498,r,n=28)
        a=q+v*1.064
        axe_bois(o,d,a,u,3.319,.235,CHOCOLAT)
        c.bloc(a+Y*1.65,(.24,3.31,.24),PIERRE)
        for sens in (-1,1):
            q=a+u*(.677*sens)+Y*3.06
            o.poutre(q,a+Y*3.06,.113,PEAU,BOIS)
            o.poutre(q,a+Y*2.628,.076,BRONZE,LAITON)
            baladeuse(g,o,d,q-Y*.371,u,1.13,"ffd39e",.38,6.11,1.01)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="chevalement"
    o,c=paire(g,cle,"Cuvette")
    d=g.lot(cle,"ProcheGalerie")
    r=Random(513714)
    ceinture(g,o,d,c,r)
    for j in range(8): lames(g,o,d,c,r,j)
    descente(g,o,d,c,r)
    nacelle(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    cle="courminiere"
    o,c=paire(g,cle,"Reservoir")
    d=g.lot(cle,"ProcheReservoir")
    parvis(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    cle="roulage"
    o,c=paire(g,cle,"Perron")
    d=g.lot(cle,"ProcheBerline")
    bloc(o,c,poste(0.,GALERIE-.235,-24.55),(9.26,.47,10.9),"89635c",ROC,U,0)
    for s in (-1,1):
        bloc(o,c,poste(s*4.85,GALERIE+2.85,-24.23),(.61,6.34,11.57),ROCHE,ROC,U,0)
        berline(o,d,c,poste(s*3.48,GALERIE,-21.6),-VUE,r,teinte=SUREAU if s<0 else PETROLE)
        rails(o,d,poste(s*3.48,GALERIE,-19.49),poste(s*3.48,GALERIE,-27.1))
        rambarde(d,c,poste(s*2.554,GALERIE,-19.1),poste(s*4.58,GALERIE,-19.1))
    bloc(o,c,poste(0.,6.47,-24.23),(9.26,.75,11.57),ROCHE,ROC,U,0)
    for z in (-19.15,-23.48,-28.43):
        for s in (-1,1):
            axe_bois(o,d,poste(s*4.423,GALERIE,z),U,5.63,.43)
        q=poste(0.,5.73,z)
        o.poutre(q-U*4.639,q+U*4.639,.453,PEAU,BOIS)
        baladeuse(g,o,d,q-Y*1.35,U,1.53,"ffc679",1.33,9.3,4.)
    g.ajouter(cle,o,d,c)
    g.finir(P,43.)
