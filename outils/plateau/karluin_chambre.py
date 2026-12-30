"""Le salon des astres au-dessus de la salle. Aménagement du projet.

Les trois baies libres permettent de garder le couchant en point de mire
depuis le dernier palier. Le dessus de lit et les festons sont maillés
suivant le tombé de l'étoffe. Leurs lisières suivent la même courbe.
"""
from karluin_banquet import *

BLEU_ENCRE="1c334f"
VEUVE="482942"
DAMAS="952a47"
COCHENILLE="9f2538"
VELIN="e9cb97"
BUI="bc8341"
PISTIL="f8c682"
PARCHEMIN="f4dfbb"
ETOFFES=(CANARD,SAPHIR,VEUVE,DAMAS,BROCARD,SAUGE,ACAJOU,BLEU_ENCRE)
CUIRS=("552842","9b4432","613731","22354b","237075","6e5427","465e47","401d2d","834034")


def tapis(o,d,p,u,l,e,ton=GRENAT,second=BLEU_ENCRE):
    v=u.cross(Y)
    # Trois galons en retrait, coins compris, sans surépaisseur au pied.
    o.bloc(p,(l,.014,e),ton,BLOC,equerre(u))
    for k in (-1,1):
        for a,b,w,h in ((u,v,e,l),(v,-u,l,e)):
            t=p+b*k*(w*.5-.212)
            o.bloc(t+Y*.006,(h-.127,.012,.279),second,BLOC,equerre(a))
            for s in (-1,1):
                d.bloc(t+Y*.012+b*s*.132,(h-.129,.007,.031),OR_PALE,BLOC,equerre(a))
            n=max(1,int((h-.482)/.414))
            for i in range(n):
                q=t+Y*.014+a*(i-(n-1)*.5)*((h-.749)/n)
                d.face([q-a*.141,q+b*.073,q+a*.141,q-b*.073],PISTIL,BLOC)
            q=p+Y*.013+b*k*(w*.5-.604)+a*(h*.5-.611)
            rosace(d,q,a,-b,.217,ORGANDI,ÉMAIL,8,OR)


def couette(o,d,p,u):
    v=u.cross(Y)
    # Le drap redescend de chaque côté et au pied du lit.
    def point_drap(s,t):
        bord=max(.0,abs(s)-.829)/.171
        bas=max(.0,-t-.788)/.212
        fronce=.5+.5*cos(s*35.+t*.916)
        x=1.548*s-.128*bord*bord*(1. if s>0 else -1.)
        z=1.806*t+.176*bas*bas-.236*max(t,.0)**2
        y=.812+.088*cos(s*1.52)*cos(t*1.074)-.423*max(bord*bord,bas*bas)
        y+=.029*sin(t*24.-s*3.)*bord+.016*fronce+.013*sin(9.*s+7.*t)
        return p+u*x+v*z+Y*y
    n,m=42,42
    g=[[point_drap(2.*i/n-1.,2.*j/m-1.) for j in range(m+1)] for i in range(n+1)]
    for i in range(n):
        for j in range(m):
            galon=(i in (2,n-3) or j in (2,25,30))
            ton=ORGANDI if j>30 else (DAMAS if j>24 else CANARD)
            if galon: ton=PISTIL
            elif (j-i)%7 in (0,1) and (j+i)%7 in (0,1): ton=melange(ton,1.219)
            o.face([g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j]],ton,ÉTOFFE)
    for k in (0,n):
        d.courbe(g[k],.019,VELIN,ÉTOFFE,6)
    d.courbe([g[i][0] for i in range(n+1)],.021,OR_PALE,ÉTOFFE,6)
    d.courbe([g[i][31] for i in range(n+1)],.04,PARCHEMIN,ÉTOFFE,7)
    for j in (8,16,24):
        for i in (9,17,25,33):
            q=g[i][j]+Y*.021
            rosace(d,q,u,-v,.097,OR_PALE,ÉMAIL,6,DAMAS)


def feston(o,d,p,u,w,h,ton,n):
    v=u.cross(Y)
    m=n*12
    b=[]
    for i in range(m+1):
        x=i/m
        y=h*(.59+.42*sin(x*n*pi)**2)
        q=p+u*w*(x-.5)+v*cos(tau*x*n*3)*.033
        t=q-Y*y
        if i:
            a=[q0,q,t,b[-1]]
            o.face(a,ton,BLOC)
            o.face(a[::-1],ton,BLOC)
        b.append(t)
        q0=q
        if i%12==6:
            disque(d,t-Y*.048,Y,.037,.103,BRONZE,LAITON,8)
            d.fut(t-Y*.089,t-Y*.192,.04,.066,OR_PALE,BLOC,7)
    d.courbe(b,.017,PISTIL,BLOC,7)


def baldaquin(o,d,c,r,p):
    u,v=X,Z
    tapis(o,d,p-Y*.009,u,6.094,5.675,CANARD,VEUVE)
    bloc(o,c,p+Y*.312,(2.691,.412,3.151),VERNIS,BOIS,u,.049)
    assise(o,p+Y*.626,(2.51,.371,2.978),PARCHEMIN,ÉTOFFE,u,.14)
    c.bloc(p+Y*.567,(2.635,.519,3.061),PIERRE)
    couette(o,d,p,u)
    q=p+v*1.643
    bloc(o,c,q+Y*.861,(2.684,1.601,.152),NOYER,BOIS,u,.043)
    o.bloc(q+Y*1.183-v*.087,(2.441,.759,.078),GRENAT,BLOC)
    disque(o,q+Y*1.557,Z,.641,.12,NOYER,BOIS,24)
    disque(o,q+Y*1.557-Z*.097,Z,.491,.111,DAMAS,BLOC,24)
    rosace(d,q+Y*1.772-Z*.167,-X,Y,.324,PISTIL,ÉMAIL,9,BRONZE)
    for s in (-1,1):
        t=p+v*.991+u*s*.636+Y*.883
        for j in range(2):
            a=t-v*.317*j+Y*(.013+.069*j)
            profil(o,a,u,v,[(.0,-.077,.0,.391,.181),(.0,.046,.0,.582,.274),
                (.0,.132,.047,.546,.239),(.0,.179,.093,.379,.117)],
                ORGANDI if j==0 else PAVOT,ÉTOFFE,22)
            d.courbe([a+u*.572*cos(i*tau/28.)+v*.281*sin(i*tau/28.)+Y*.069 for i in range(29)],
                     .014,OR_PALE,LAITON,6)
        for k in (-1,1):
            t=p+v*1.644*k+u*1.417*s
            disque(o,t+Y*1.593,Y,.078,3.209,NOYER,BOIS,13)
            disque(c,t+Y*1.57,Y,.111,3.181,PIERRE,PLEIN,9)
            for h in (.071,.361,.909,2.839,3.245):
                disque(d,t+Y*h,Y,.132,.103,BRONZE,LAITON,13)
            d.boule(t+Y*3.411,(.104,.129,.104),REFLET,LAITON,11,6)
            rideau(o,d,t+u*s*.021,-u*k,-s*k,1,3.199,COCHENILLE if k>0 else DAMAS)
            disque(o,t+Y*3.171-Y*.007-v*1.644*k,v,.049,3.449,BRONZE,LAITON)
        for a,b,l,e in ((u,v,3.17,3.479),(v,-u,3.479,3.17)):
            t=p+b*(e*.5-.065)*s+Y*3.183
            o.bloc(t,(l,.157,.129),NOYER,BOIS,equerre(a))
            feston(o,d,t+b*s*.071,a*s,l,.371,DAMAS,5)
            frise(d,t+b*.097*s+Y*.039,a*s,b*s,l,.123,OR_PALE,CANARD,11)
    o.bloc(p+Y*3.177,(3.084,.099,3.384),VEUVE,BLOC)
    rosace(d,p+Y*3.102,X,Z,.547,REFLET,ÉMAIL,13,BRONZE)
    for s in (-1,1):
        t=p+v*1.227+u*s*2.381
        q=repas(o,d,c,t,X,.921,.892,r,.716)
        if s>0:
            pot(d,q+X*.192,.149,.297,CANARD,True,12)
            gerbe(d,q+X*.192+Y*.276,r,.862,True,NIDS,12)
        else:
            verre(d,q+X*.207,OR_PALE)
        for j in (-1,0,1):
            bougie(d,q-X*.211+v*j*.206,1.087+.402*cos(j*2.571),PARCHEMIN)


def livres(o,d,c,r,p,u,l,h,nb=3):
    v=u.cross(Y)
    c.bloc(p+Y*h*.5,(l,h,.649),PIERRE,PLEIN,equerre(u))
    o.bloc(p+Y*h*.5-v*.274,(l,h,.111),SUIE,BOIS,equerre(u))
    n=int(h/.494)
    pas=h/n
    w=l/nb
    for j in range(nb+1):
        a=p+u*(j*w-l*.5)
        o.bloc(a+Y*h*.5,(.108,h,.631),NOYER,BOIS,equerre(u))
        d.bloc(a+Y*h*.5+v*.317,(.061,h,.025),BUI,BOIS,equerre(u))
    for i in range(n+1):
        q=p+Y*(.069+pas*i)
        o.bloc(q-Y*.041,(l+.128,.081,.651),NOYER,BOIS,equerre(u))
        if i==n: break
        for j in range(nb):
            a=q+u*(j*w-l*.5+.083)
            if (i+j*2)%7==0:
                t=a+u*(w*.5-.061)+v*.067
                if i%2: pot(d,t,.161,.312,r.choice(ETOFFES),True,12)
                else:
                    for m in range(3): disque(d,t+Y*(.047+m*.089),u,.048,w*.693*(1.-m*.067),PARCHEMIN,BLOC,11)
                continue
            x=.0
            while x<w-.259:
                e=r.uniform(.063,.143)
                if x+e>w-.16: break
                t=a+u*(x+e*.5)+v*r.uniform(.047,.128)
                hauteur=(pas-.081)*r.uniform(.639,.997)
                d.bloc(t+Y*hauteur*.5,(e-.008,hauteur,.354),r.choice(CUIRS),BLOC,equerre(u))
                for y in (.057,hauteur-.059):
                    d.bloc(t+Y*y+v*.179,(e-.009,.021,.009),OR_PALE,LAITON,equerre(u))
                x+=e
    frise(d,p+Y*(h+.018)+v*.358,u,v,l+.142,.122,REFLET,CANARD,11)
    assise(o,p+Y*(h+.087),(l+.242,.133,.76),VERNIS,BOIS,u,.031)


def ouvert(d,p,u,r):
    v=u.cross(Y)
    d.bloc(p,(.728,.046,.528),CHOCOLAT,BOIS,equerre(u))
    for s in (-1,1):
        a=p+u*s*.173+Y*.053
        d.bloc(a,(.327,.057,.486),VELIN,BLOC,equerre(u))
        for i in range(11):
            q=a+Y*.031+v*(i-5)*.032
            d.bloc(q,(r.uniform(.141,.27),.004,.006),SUIE,BLOC,equerre(u))


def sphere(o,d,p,e):
    # La roue de la grande porte revient sous la forme d'une sphère armillaire.
    q=p+Y*e
    disque(o,p+Y*.094*e,Y,.484*e,.151*e,NOYER,BOIS,24)
    disque(o,p+Y*.153*e,Y,.479*e,.059*e,BRONZE,LAITON,24)
    disque(o,p+Y*.367*e,Y,.093*e,.488*e,ACAJOU,BOIS,12)
    disque(o,q,Y,.019*e,1.473*e,OR_PALE,LAITON,10)
    o.boule(q,(e*.198,e*.198,e*.198),OR_PALE,LAITON,20,11)
    for k in range(3):
        v=(Z*cos(.27+k*.495)+Y*sin(.27+k*.495)).normalized()
        u=v.cross(X)
        w=e*(.411+.103*k)
        anneau(o,q,X,v,w,.024*e,BRONZE,LAITON,44)
        anneau(d,q,u,v,w,.018*e,BOUTON,LAITON,44)
        a=q+(X*sin(2.043*k+.341)+v*cos(2.043*k+.341))*w
        d.boule(a,(.071*e,.071*e,.071*e),[COCHENILLE,PETROLE,ORGANDI][k],ÉMAIL,15,7)
    anneau(o,q,X,Z,.661*e,.049*e,BROCHE,LAITON,40)
    for j in range(24):
        t=q+radial(tau*j/24.)*.66*e
        disque(d,t+Y*.043*e,Y,.017*e,.023*e,REFLET,LAITON,7)


def ecriture(g,o,d,c,r):
    p=lieu(325.31,ETAGE+.04,-5.396)
    tapis(o,d,p-Y*.012,X,5.313,4.387,BROCARD,SAUGE)
    q=repas(o,d,c,p,-Z,3.368,1.531,r,.84)
    t=q+Z*.971-X*.193
    sphere(o,d,t,.897)
    ouvert(d,q-Z*.118+X*.279,-Z,r)
    pot(d,q-Z*.669+X*.377,.076,.133,BLEU_ENCRE,True,13)
    for k in range(3):
        t=q-Z*.669+X*.377+Y*.107
        a=(Y+X*(k-1)*.477+Z*.151).normalized()
        d.poutre(t,t+a*.418,.019,PISTIL,BOIS)
        b=t+a*.276
        d.face([b,b+X*.021-a*.017,t+a*.492,b-X*.023],PARCHEMIN,BLOC)
    for i in range(5):
        d.bloc(q+Y*(i*.071+.037)-Z*1.243+X*.219,(.547,.069,.351),r.choice(CUIRS),
               BLOC,equerre(radial(r.uniform(-.234,.263))))
    for j in range(3): bougie(d,q-X*.428-Z*(1.231-.257*j),1.142+.367*sin(2.*j),PAPIER)
    g.eclairer(q-X*.431-Z*1.101+Y*.521,LUMIERE,4.136,1.484,.053)
    chaise(o,d,c,p+X*1.128-Z*.25,radial(-1.37),NOYER,GRENAT)
    livres(o,d,c,r,lieu(325.592,ETAGE+.017,-7.903),X,5.894,2.781,5)
    # Longue-vue sur son trépied, tournée entre deux montants.
    a=lieu(322.861,ETAGE+.019,-5.164)
    t=a+Y*1.178
    for i in range(3):
        u=radial(.34+tau*i/3.)
        o.poutre(a+u*.526,t,.076,NOYER,BOIS)
        d.poutre(a+u*.327+Y*.361,a+Y*.421,.041,BRONZE,LAITON)
    disque(c,a+Y*.512,Y,.397,1.061,PIERRE,PLEIN,9)
    disque(o,t,Y,.061,.639,BRONZE,LAITON,14)
    t+=Y*.287
    u=(-X+Z*.139+Y*.284).normalized()
    for j in range(4):
        b=t+u*(j-1.5)*.288
        w=.084+.029*j
        disque(o,b,u,w,.313,BOUTON if j%2 else PETROLE,LAITON,18)
        disque(d,b+u*.133,u,w+.019,.057,REFLET,LAITON,19)
    disque(d,t+u*.591,u,.159,.014,"447f90",ÉMAIL,21)


def salon(g,o,d,c,r):
    cheminee_basse(g,o,d,c,r,lieu(337.989,ETAGE+.037,7.468),-X)
    t=lieu(338.161,ETAGE+.04,2.913)
    tapis(o,d,t-Y*.012,X,7.447,4.963,DAMAS,BLEU_ENCRE)
    q=repas(o,d,c,t,X,2.281,1.281,r,.611,NOYER)
    ouvert(d,q+X*.573+Y*.02,X,r)
    verseuse(d,q-X*.666,-X,1.213,PETROLE)
    for j in (-1,1): tasse(d,q-X*.189+Z*j*.381,X,ORGANDI)
    for s in (-1,1):
        u=Z*s
        v=u.cross(Y)
        p=t-v*2.689
        bloc(o,c,p+Y*.267,(3.214,.468,1.037),NOYER,BOIS,u,.083)
        bloc(o,c,p-v*.451+Y*.793,(3.002,.717,.211),CANARD,ÉTOFFE,u,.067)
        for j in (-1,0,1):
            q=p+u*j*.921+Y*.427
            assise(o,q+Y*.116,(.902,.217,.892),CANARD,ÉTOFFE,u,.093)
            profil(o,q+Y*.371-v*.223,u,v,[(0.,-.152,0.,.367,.084),(.0,.13,.0,.405,.139),
                   (.0,.281,-.042,.292,.121)],BROCARD if j else VELIN,ÉTOFFE,18)
        for k in (-1,1):
            q=p+u*k*1.494
            bloc(o,c,q+Y*.554,(.199,.57,.971),NOYER,BOIS,u,.057)
            frise(d,q+Y*.246+v*.543,u,v,.19,.297,REFLET,ACAJOU,3)
    livres(o,d,c,r,lieu(333.041,ETAGE+.019,7.892),-X,4.346,2.763,4)
    livres(o,d,c,r,lieu(343.182,ETAGE+.018,7.862),-X,4.176,2.337,4)
    for j,z in enumerate((-5.363,.11,5.229)):
        p=lieu(346.492,ETAGE,z)
        plaque(o,d,p,Z,-X,2.347,2.862,j%2)
        q=p-X*.587+Y*.019
        caisse(o,q,(1.981,.789,.983),Z,True,NOYER)
        c.bloc(q+Y*.387,(1.943,.828,.941),PIERRE,PLEIN,equerre(Z))
        if j==1:
            for i in (-1,1): pot(d,q+Y*.817+Z*i*.596,.204,.529,POTERIE[i],True,17)
    for x,z in [(322.694,7.316),(331.423,-4.641),(338.18,-4.488),(345.717,2.518),(332.31,7.046)]:
        q=lieu(x,ETAGE+.024,z)
        pot(o,q,.397,.701,r.choice(POTERIE),True,15)
        gerbe(d,q+Y*.619,r,2.174,True,HOUBLON if z<0. else NIDS,21)
        c.bloc(q+Y*.36,(.737,.731,.749),PIERRE)
    for i in range(2):
        t=lieu(335.673+i*6.371,ETAGE+.014,-4.117)
        caisse(o,t,(1.827,.847,.904),X,True,PANNEAUX[i])
        c.bloc(t+Y*.397,(1.822,.892,.894),PIERRE)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550616)
    cle="chambre"
    o,c=paire(g,cle,"Chambre")
    d=g.lot(cle,"ProcheChambre")
    baldaquin(o,d,c,r,lieu(327.174,ETAGE+.037,4.44))
    ecriture(g,o,d,c,r)
    salon(g,o,d,c,r)
    for i,(x,z) in enumerate(((326.391,-1.174),(330.132,3.701),(334.416,-1.742),
                              (338.238,1.479),(342.13,-2.841),(345.731,3.979))):
        chandelier(g,o,d,lieu(x,ETAGE,z),3.251+i*.034,1)
    g.ajouter(cle,o,d,c)
    g.finir(lieu(CENTRE,ETAGE+1.311),21.)
