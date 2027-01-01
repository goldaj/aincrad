"""Les neuf travées de l'auberge blanche vues du sud. Les baies sont déjà celles des Rues."""
# ruff: noqa: F403,F405
from stachion_damier_atelier import *

PAS=(40.-1.04)/9
Z_MUR=-2496.4
NACRE,AMBRES,CIEL="f8efdc",("ffd579","ffb664","ffc969"),"93dada"


def soleil(lot,p,e,demi=False):
    """Rosace sur tiges courtes. L'ambre existe aussi vue à revers."""
    o,d=lot.o,lot.d
    anneau(o,p,X,Y,.818*e,.043*e,OR,LAITON,27,fin=pi if demi else tau)
    disque(o,p,Z,.308*e,.103*e,IRIS,ÉMAIL,16)
    disque(o,p+Z*.056*e,Z,.236*e,.065*e,LAIT,LAMPE,16)
    anneau(d,p+Z*.097*e,X,Y,.217*e,.022*e,OR,LAITON,18)
    n=9 if demi else 18
    for i in range(n):
        a=(i+.5)*pi/9.
        u=X*cos(a)+Y*sin(a)
        v=Z.cross(u)
        o.poutre(p+u*.284*e,p+u*.828*e,.041*e,OR,LAITON)
        if i%2==0:
            q=p+u*.547*e+Z*.034*e
            o.face([q-u*.241*e,q-v*.112*e,q+u*.241*e,q+v*.112*e],
                   AMBRES[i%3],ÉMAIL)
            disque(d,q+Z*.018*e,Z,.052*e,.05*e,NACRE,ÉMAIL,8)


def jour(lot,q,l,h,j,k):
    """Quelques reflets disjoints dans le clair de vitrage entre les petits bois."""
    d=lot.d
    for i in range(-2,2):
        t=q+X*l*(i+.5)*.25+Z*.061
        largeur=l*.25-.129
        # Décalage de baie en baie, comme un seul pan de ciel sur chaque étage.
        niveau=h*(.041+.047*i+.084*sin(j*1.323+k))
        a=t+Y*niveau-X*largeur*.5
        b=t+Y*(niveau-.138)+X*largeur*.5
        for e,w,col in ((0.,.072,LAIT if (j+k)%3 else CIEL),(-.132,.026,CIEL)):
            d.face([a+Y*(e-w),b+Y*(e-w),b+Y*e,a+Y*e],col,LAMPE if e==0. else ÉMAIL)
        if (j+k+i)%3:
            pale(d,t+Y*h*.342,X,Y,largeur,.139*h,AMBRES[(j+k)%3],LAMPE)
    p=q+Y*(h*.5+.247)+Z*.153
    cintre(lot.o,p,X,Z,l*.568,.377,.112,.186,NACRE,GRÈS,n=13,claveaux=True,cle=.063)
    cintre(d,p+Z*.102,X,Z,l*.589,.413,.023,.049,OR,LAITON,n=13)
    for i in range(7):
        a=(i+.5)*pi/7.
        b=p+Z*.037
        d.poutre(b,b+X*(cos(a)*l*.568)+Y*(sin(a)*.381),.034,OR,LAITON)
    disque(lot.o,p+Z*.051,Z,.134,.125,IRIS,ÉMAIL,10)
    disque(d,p+Z*.119,Z,.089,.027,OR,LAITON,10)


def travées(lot):
    o,d=lot.o,lot.d
    for j in range(-4,5):
        x=2240.+PAS*j
        for k,y in enumerate((17.02,22.252,25.452,28.652)):
            if not j and k<=1:
                continue
            jour(lot,P(x,y,Z_MUR),1.57 if k else 2.053,1.68 if k else 1.84,j,k)
        if j:
            p=P(x,19.729,Z_MUR+.087)
            o.bloc(p,(3.854,.342,.346),NACRE,GRÈS)
            o.bloc(p+Y*.167,(3.971,.064,.369),OR,LAITON)
            for i in range(9):
                q=p+X*(i-4)*.382+Z*.191
                disque(o,q,Z,.153 if i%2==0 else .094,.075,IRIS,ÉMAIL,4)
                disque(d,q+Z*.036,Z,.074 if i%2==0 else .047,.058,OR,LAITON,4)
        if abs(j) in (1,3):
            q=P(x,24.363,Z_MUR+.414)
            o.bloc(q,(2.043,.288,.615),NACRE,GRÈS)
            d.bloc(q+Y*.037,(2.184,.049,.662),OR,LAITON)
            for k in range(-2,3):
                gerbe(o,q+Y*.131+X*.393*k,lot.r,.901,True,VERTS,9)


def montant(lot,p,h,r):
    lot.c.bloc(p+Y*h*.5,(r*2.39,h,r*2.39),NACRE)
    for y0,y1,a,b,col,mat in (
            (0.,.456,1.376,1.374,GREGE,GRÈS),(.456,.677,1.37,1.,NACRE,GRÈS),
            (.677,h-.581,.882,.701,NACRE,GRÈS),(h-.581,h-.383,.762,1.267,NACRE,GRÈS),
            (h-.383,h-.205,1.267,1.408,IRIS,ÉMAIL),(h-.205,h,1.352,1.446,NACRE,GRÈS)):
        lot.o.fut(p+Y*y0,p+Y*y1,r*a,r*b,col,mat,12)
    for y,a in ((.42,1.398),(.695,1.069),(h-.556,.874),(h-.219,1.43)):
        disque(lot.d,p+Y*y,Y,r*a,.054,OR,LAITON,12)
    for i in range(9):
        u=radial(i*tau/9.)
        lot.d.poutre(p+Y*.765+u*.872*r,p+Y*(h-.627)+u*.698*r,.038,GREGE,GRÈS)


def porche(lot):
    """Marquise en écailles de verre. L'ouverture de la rue transversale reste entière."""
    o,d=lot.o,lot.d
    p=P(2240.,18.831,-2492.21)
    for s in (-1,1):
        q=p+X*s*3.149
        montant(lot,q-Y*3.897,3.911,.346)
        o.bloc(q-Z*1.917,(.358,.236,4.474),NACRE,GRÈS)
        o.bloc(q-Z*1.917+Y*.166,(.407,.095,4.671),OR,LAITON)
        cintre(d,q-Z*1.927-Y*.779,-Z*s,X*s,1.861,.678,.092,.109,
               OR,LAITON,n=18)
        t=q-X*s*.58-Y*.282
        o.poutre(q-X*s*.117,t,.073,OR,LAITON)
        lot.feu(t,X,1.106,FEU,1.474)
        vasque(lot,q-Y*3.826+Z*1.106,IRIS,1.08)
        a=p+X*s*4.222
        lot.o.poutre(q+Y*.124,a+Y*.124,.149,OR,LAITON)
        o.poutre(q-Y*.734,a+Y*.124,.047,OR,LAITON)
        o.poutre(a,a+Y*.764,.093,OR,LAITON)
        dosseret(lot,a+Y*.734)
    for i in range(4):
        t=p-Z*(1.231*i)
        cintre(o,t,X,Z,2.994,1.336,.291,.491,NACRE if not i else IRIS,GRÈS,
               n=23,claveaux=not i,cle=.079 if not i else 0.)
        if i:
            for j in range(16):
                def verre(k,z):
                    a=k*pi/16
                    return t+Z*z+X*3.161*cos(a)+Y*1.529*sin(a)
                o.face([verre(j,0),verre(j+1,0),verre(j+1,1.231),verre(j,1.231)],
                       CIEL if j%4 else LAIT,VITRE)
                d.poutre(verre(j,0),verre(j,1.231),.059,OR,LAITON)
    for e in (.042,.241):
        cintre(d,p+Z*.257,X,Z,2.997+e,1.354+e,.034,.056,OR,LAITON,n=23)
    soleil(lot,p+Y*1.374+Z*.323,1.147)
    for i in range(-5,6):
        if not i:
            continue
        a=pi*.5+i*.239
        t=p+X*3.147*cos(a)+Y*1.511*sin(a)+Z*.317
        disque(d,t,Z,.086,.173,OR,LAITON,7)


def dosseret(lot,p):
    o,d=lot.o,lot.d
    a,b=p-X*.39,p+X*.39
    pale(o,p-Y*.847,X,Y,.76,1.69,IRIS,ÉTOFFE)
    pale(o,p-Y*.847-Z*.024,-X,Y,.76,1.69,IRIS,ÉTOFFE)
    for y in (0.,-1.69):
        lamelle(o,a+Y*y,b+Y*y,.053,OR,LAITON)
    for s in (-1,1):
        q=p+X*.331*s
        d.poutre(q,q-Y*1.678,.028,LAIT,ÉTOFFE)
        d.fut(q-Y*1.705,q-Y*1.914,.028,.077,OR,ÉTOFFE,8)
    soleil(lot,p-Y*.813+Z*.048,.34)


def cour(lot):
    o,d=lot.o,lot.d
    # Pergola de l'aile ouest écartée des châssis et de la descente de corniche.
    for j in (-4,-3,-2):
        x=2240.+PAS*(j-.5)
        p=P(x,18.453,-2491.928)
        montant(lot,p-Y*3.509,3.519,.242)
        o.bloc(p-Z*2.081,(.226,.233,4.963),NACRE,GRÈS)
        o.poutre(p-Y*.82,p-Z*1.196,.13,MIEL)
        vasque(lot,p-Y*3.432+Z*1.131,IRIS if j%2 else LAGON,1.161)
        if j==-2:
            break
        q=p+X*(PAS*.5)
        cintre(o,q-Y*.822,X,Z,PAS*.5-.098,.789,.203,.289,NACRE,GRÈS,n=15)
        cintre(d,q-Y*.822+Z*.153,X,Z,PAS*.5-.043,.839,.036,.051,OR,LAITON,n=15)
        for k in range(10):
            t=p+X*PAS*(k+.5)/10
            o.bloc(t+Y*.146-Z*2.222,(.086,.16,4.697),GREGE,BOIS)
        for i in range(3):
            o.bloc(q+Y*.279-Z*(2.084*i),(PAS,.119,.1),MIEL,BOIS)
        for i in range(6):
            t=q+X*.686*(i-2.5)+Y*.348
            brassee(o,t,.584,VERTS,lot.r,.397,9)
            if i%2:
                gerbe(d,t,lot.r,.807,True,VERTS,8)
        if j==-3:
            banc(o,d,lot.c,P(q.x,15.01,-2491.268),2.529,IRIS)
    # Une cuvette entièrement émaillée, aux arêtes de porcelaine. La rue passe à l'ouest.
    q=P(2253.192,15.,-2486.617)
    lot.c.bloc(q+Y*.393,(2.988,.784,2.988),NACRE)
    for h,e,r,col,mat in ((.091,.284,1.794,GREGE,GRÈS),(.263,.143,1.673,NACRE,GRÈS),
                          (.428,.344,1.431,IRIS,ÉMAIL),(.59,.072,1.51,OR,LAITON),
                          (.686,.143,1.655,NACRE,GRÈS),(.786,.089,1.578,CIEL,VITRE)):
        disque(o,q+Y*h,Y,r,e,col,mat,18)
    anneau(o,q+Y*.857,X,Z,1.591,.124,NACRE,GRÈS,27)
    anneau(d,q+Y*.845,X,Z,1.383,.023,OR,LAITON,27)
    for j in range(18):
        t=radial(j*tau/18.)
        a=q+t*1.421+Y*.443
        disque(d,a,t,.147,.059,OR,LAITON,4)
        disque(d,a+t*.042,t,.08,.048,CIEL,ÉMAIL,4)
    montant(lot,q+Y*.748,1.468,.318)
    q+=Y*2.181
    o.fut(q,q+Y*.218,.316,.957,NACRE,GRÈS,18)
    disque(o,q+Y*.238,Y,.952,.071,OR,LAITON,18)
    disque(o,q+Y*.289,Y,.923,.049,CIEL,VITRE,18)
    q+=Y*.316
    for s in (-1,1):
        o.poutre(q+X*s*.519,q+X*s*.519+Y*.598,.061,OR,LAITON)
    soleil(lot,q+Y*1.038,1.021)
    for s in (-1,1):
        vasque(lot,P(2253.19,15.,-2486.617+s*2.465),LAGON,.873)


def blanche(g):
    lot=Lot(g,"VerriereDuJour","verriere")
    sol=P(2239.2,15.,-2483.8)
    pavement(lot,sol,18,1.242,5.42,(GREGE,"ba9f86","c2ad92",NACRE),1.)
    pavement(lot,sol,36,.718,1.142,(NACRE,"cc9854","ac8175"))
    pavement(lot,sol,54,5.501,5.932,("998a93","c3ae99","ac9882"))
    disque(lot.o,sol+Y*.019,Y,.66,.017,OR,ÉMAIL,18)
    disque(lot.o,sol+Y*.026,Y,.442,.019,NACRE,GRÈS,18)
    travées(lot)
    porche(lot)
    cour(lot)
    lot.finir()
