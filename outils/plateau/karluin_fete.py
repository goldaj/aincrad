"""Après la fête, des lampions à la hauteur des galeries.

Aucun personnage et aucune manifestation à date fixe. Les étals, les
cordes de fanions et les lampes de la place restent à explorer librement.
"""
from karluin_toiles import *

BORDURES="bordures"
VERNISSEURS="vernisseurs"
FLAMMES_RUE=("ff974d","ffb362","fba04a","ffc289","ffcc6a","ffa065")
SOIES=("aa394a","336878","d67442","a2322e","286868","6e3a65","eaad61")


def lampadaire(o,d,c,p,u,k,r,fleuri=True):
    # La console laisse 2,66 m sous la lanterne même au bord du trottoir.
    v=u.cross(Y)
    haut=4.376+.146*k
    col=NUIT if k%2 else PETROLE
    bloc(o,c,p+Y*.172,(.803,.434,.803),SCHISTE,GRÈS,u,.031)
    disque(c,p+Y*(haut*.5),Y,.234,haut,PIERRE,PLEIN,9)
    for h,w,e,t in [(.41,.44,.177,CHAPITEAU),(.711,.353,.527,NUIT),(1.059,.417,.17,PIERRE),
                    (1.216,.256,.171,BRONZE),(haut-.448,.209,.211,col),(haut-.283,.253,.181,BRONZE)]:
        disque(o,p+Y*h,Y,w,e,t,GRÈS if h<=1.09 else LAITON,10)
    o.fut(p+Y*1.268,p+Y*haut,.167,.089,col,FER,10)
    for h in (1.57,2.127,3.664,haut-.127):
        disque(d,p+Y*h,Y,.196,.073,BOUTON,LAITON,12)
    disque(o,p+Y*haut,Y,.189,.283,OR,LAITON,9)
    a=p+Y*haut
    o.fut(a,a+Y*.461,.144,.012,BRONZE,LAITON,9)
    o.boule(a+Y*.416,(.069,.083,.069),REFLET,LAITON,9,5)
    for s in (-1,1):
        t=a+u*1.063*s-Y*.159
        o.poutre(a-Y*.19,t,.084,MÉTAL,FER)
        d.courbe([a-Y*1.024,a-Y*.654+u*s*.073,a-Y*.464+u*s*.376,t-u*s*.141],.042,BRONZE,LAITON,7)
        anneau(d,a+u*s*.397-Y*.427,u,Y,.196,.034,BRONZE,LAITON,14)
        disque(d,t,Y,.097,.241,BOUTON,LAITON,9)
        o.poutre(t,t-Y*.237,.034,FER_NOIR,FER)
        lanterne(o,t-Y*.552,u,1.773,FLAMMES_RUE[k%6])
    if fleuri:
        for s in (-1,1):
            t=p+u*s*.291+Y*1.683
            pot(d,t,.192,.343,r.choice(EMAILS),True,9)
            gerbe(d,t+Y*.283,r,.972,True,NIDS,12)
            anneau(o,t+Y*.153,X,Z,.197,.028,BRONZE,LAITON,14)


def jardiniere_longue(o,d,c,p,u,k,r,l=3.451):
    v=u.cross(Y)
    ton=GRES_ANTIQUE[k%6]
    c.bloc(p+Y*.367,(l,.793,.899),PIERRE,PLEIN,equerre(u))
    for w,h,e,t in [(l,.079,.231,SCHISTE),(l-.189,.336,.342,ton),(l,.597,.193,PIERRE)]:
        assise(o,p+Y*h,(w,e,.884 if w==l else .801),t,BLOC,u,.049)
    o.bloc(p+Y*.676,(l-.22,.094,.706),CHOCOLAT,TERRE,equerre(u))
    for s in (-1,1):
        frise(d,p+Y*.344+v*s*.421,u*s,v*s,l-.247,.246,PISTIL,EMAILS[k%7],9)
        t=p+u*s*(l*.5-.057)
        o.bloc(t+Y*.373,(.146,.681,.918),LUNE,GRÈS,equerre(u))
    for i in range(7):
        a=p+Y*.704+u*(i-3)*(l-.561)/6.+v*r.uniform(-.234,.234)
        gerbe(d,a,r,r.uniform(.547,1.157),True,(HOUBLON,NIDS,JARDIN)[k%3],11)


def banc(o,d,c,p,u,k,r):
    v=u.cross(Y)
    bloc(o,c,p+Y*.231,(2.931,.516,.896),NUIT,BLOC,u,.057)
    bloc(o,c,p+Y*.667-v*.367,(2.987,.732,.22),PIERRE,GRÈS,u,.047)
    frise(d,p+Y*.782-v*.241,u,v,2.827,.326,PISTIL,TEINTES[k%6],9)
    for i in range(-2,3):
        q=p+Y*.526+v*(.112+i*.154)
        o.bloc(q,(2.916,.103,.149),PANNEAUX[k%6],BOIS,equerre(u))
        for s in (-1,1):
            clou(d,q+u*s*1.197+Y*.054,Y,.019)
    for s in (-1,1):
        q=p+u*1.619*s
        assise(o,q+Y*.382,(.327,.811,1.091),CHAPITEAU,GRÈS,u)
        c.bloc(q+Y*.382,(.319,.794,1.081),PIERRE,PLEIN,equerre(u))
        o.boule(q-v*.334+Y*.877,(.141,.163,.143),BRONZE,LAITON,9,5)
    if k%3==0:
        q=p+u*.777+Y*.588
        ouvert(d,q,u,r)


def composer(g,k):
    n="Bord%d"%k
    o=motif(g,BORDURES,n)
    d=motif(g,VERNISSEURS,"Dorure%d"%k)
    c=g.contact(BORDURES,n)
    r=Random(550382+17*k)
    if k<=2: lampadaire(o,d,c,ZERO,X,k,r,k!=2)
    if 3<=k<=6: jardiniere_longue(o,d,c,ZERO,X,k,r)
    if 7<=k<=10: banc(o,d,c,ZERO,X,k,r)
    if 11<=k<=14:
        e=.58 if k%2 else .441
        ton=EMAILS[k%len(EMAILS)]
        pot(o,ZERO,e,e*1.64,ton,True,13)
        gerbe(d,Y*e*1.448,r,e*4.193,True,HOUBLON if k%2 else NIDS,21)
        disque(c,Y*e*.739,Y,e,e*1.594,PIERRE,PLEIN,10)
    g.ajouter(BORDURES,o,c)
    g.ajouter(VERNISSEURS,d)


def garnir(g,p,u,k,e=1.,lumiere=False):
    a=atan2(u.z,u.x)
    g.pose(BORDURES,"Bord%d"%k,p,a,e,0 if k<=2 else 269)
    g.pose(VERNISSEURS,"Dorure%d"%k,p,a,e,121)
    if k<=2 and lumiere:
        rayon=e if isinstance(e,(int,float)) else e[1]
        g.eclairer(p+Y*3.761*rayon,FLAMMES_RUE[k%6],8.144*rayon,2.561,.067)


def festif(g,o,d,a,b,k,r,n=13,chute=1.054,lampes=1):
    # La ligne porteuse est ancrée aux deux extrémités, avec une flèche
    # au centre. Les fanions vont d'un nœud au suivant.
    u=(b-a).normalized()
    v=point(-u.z,.0,u.x).normalized()
    def point_cable(f):
        return a.lerp(b,f)-Y*4.*f*(1.-f)*chute
    d.courbe([point_cable(i/(n*3.)) for i in range(3*n+1)],.029,CUIR_BRUN,BOIS,6)
    for i in range(n):
        t=(i+.5)/n
        q=point_cable(t)
        if i%4==lampes:
            a0=point_cable(t)-Y*.381
            o.poutre(q,a0,.033,FER_NOIR,FER)
            lanterne(o,a0-Y*.212,Y.cross(v),1.417 if k%2 else 1.811,FLAMMES_RUE[(i+k)%6])
            if i==n//2: g.eclairer(a0-Y*.397,AMBRE[k%5],7.361,1.281,.073)
            continue
        x=point_cable(t-.364/n)
        y=point_cable(t+.364/n)
        col=SOIES[(i//4+k*(i%4+1)+2)%7]
        z=.836+.211*cos(k+i*.779)
        a0=x-Y*z*.67+v*.083
        b0=y-Y*z*.67+v*.083
        q0=q-Y*z+v*.061
        piece(o,x,y,b0,a0,col)
        o.face([a0,b0,q0],col,ÉTOFFE)
        o.face([q0,b0,a0],col,ÉTOFFE)
        d.poutre(a0,q0,.024,PISTIL,BLOC)
        d.poutre(q0,b0,.024,PISTIL,BLOC)
        for s in (-1,1):
            t=q-Y*.316+v*(.048+.036*s)
            d.face([t-u*.146,t-Y*.171,t+u*.146,t+Y*.177][::s],ORGANDI,BLOC)


def borne(g,o,d,c,r,p,h,k):
    disque(o,p+Y*.246,Y,.389,.526,SCHISTE,GRÈS,10)
    disque(c,p+Y*.247,Y,.39,.521,PIERRE,PLEIN,10)
    disque(o,p+Y*.573,Y,.448,.157,CHAPITEAU,GRÈS,10)
    disque(o,p+Y*h*.5,Y,.161,h,NOYER,BOIS,10)
    disque(c,p+Y*h*.5,Y,.163,h,PIERRE,PLEIN,9)
    for y in (.831,1.383,h-2.773,h-.436,h):
        disque(d,p+Y*y,Y,.197,.171,BRONZE,LAITON,10)
    o.boule(p+Y*(h+.193),(.197,.327,.197),BOUTON,LAITON,11,6)
    a=p+Y*(h-.392)
    direction=(FOYER-p).normalized()
    t=a+direction*.584
    o.poutre(a,t,.118,CHENE,BOIS)
    o.poutre(t,t-Y*.341,.038,FER_NOIR,FER)
    lanterne(o,t-Y*.602,Y.cross(direction),1.357,AMBRE[k%5])
    return a


def lanternes(g,o,d,c,r):
    for k in range(4):
        u=radial(k*pi*.5)
        v=u.cross(Y)
        p=FOYER+v*22.785
        # Quatre portiques de fête à l'extérieur des piles de la grande rose.
        rep=[]
        for s in (-1,1):
            q=p+u*s*9.169
            a=borne(g,o,d,c,r,q,7.873,k)
            rep.append(a)
            t=FOYER+(u*s+v)*9.601+v*2.081+Y*9.329
            o.poutre(t,t-v*.447,.11,BRONZE,LAITON)
            festif(g,o,d,a,t,k+s+1,r,9,.914,0 if k%2 else 2)
            dir0=u*s
            # Dans le coin sud-est, la terrasse et sa volée remplacent
            # les ancrages sur les loggias du bord oriental.
            if k==3 and s<0: continue
            t=FOYER+v*31.542+dir0*11.168+Y*6.817
            tourne=s<0
            if tourne: t=FOYER+v*31.599+dir0*12.971+Y*6.591
            festif(g,o,d,a,t,3+k,r,7,.747,1)
        festif(g,o,d,rep[0],rep[1],k+3,r,15,1.371,k%3)
        garnir(g,p+u*7.016,u,k%3,1.011,True)
        garnir(g,p-u*7.016,u,(k+1)%3,1.011,True)
        for s in (-1,1):
            t=p+u*7.021*s
            garnir(g,t+v*2.762,v,3+(k+int(s>0))%4,.988)
            garnir(g,t-v*2.927,v,3+(k+2)%4,1.011)
            garnir(g,t+v*.968,u,11+(k+(s==1))%4,.756)


def brasier(g,o,d,c,r,p,u,k):
    v=u.cross(Y)
    # Délimitent les quatre diagonales de la place sans obturer la rue.
    colonne(o,c,p,.451,1.047,CHAPITEAU,False,11)
    t=p+Y*1.042
    assise(o,t,(1.418,.197,1.418),NUIT,GRÈS,u,.071)
    o.fut(t,t+Y*.367,.396,.624,BRONZE,LAITON,15)
    disque(o,t+Y*.343,Y,.649,.064,BOUTON,LAITON,16)
    disque(o,t+Y*.37,Y,.616,.064,SUIE,BLOC,15)
    for j in range(8):
        v0=radial(tau*(j+.26)/8.)
        a=t+Y*.419+v0*.353
        b=t+Y*.684-v0*.381
        disque(o,(a+b)*.5,(a-b).normalized(),.063,(b-a).length,SUIE,BOIS,7)
        disque(d,a,(a-b).normalized(),.063,.043,"fd7829",FEU,7)
        q=a-v0*.086
        d.courbe([q,q+Y*.356+v0*.054,q+Y*.697-v0*.164,q+Y*r.uniform(.747,1.29)-v0*.244],
                 (.074,.121,.073,.003),r.choice(("f56525","ffc777","f1431e","ffa844")),FEU,7)
        t0=t+v0*.611
        d.poutre(t0+Y*.242,t0+Y*.741,.039,FER_BRUNI,FER)
        d.boule(t0+Y*.745,(.051,.055,.048),BRONZE,LAITON,7,4)
    anneau(o,t+Y*.633,X,Z,.616,.038,FER_NOIR,FER,16)
    g.eclairer(t+Y*1.269,"fe8e46",6.691,2.573,.146)


def angles(g,o,d,c,r):
    for k in range(4):
        u=radial(k*pi*.5)
        v=u.cross(Y)
        a=FOYER+(u+v)*9.601
        p=a+(u+v)*3.211
        brasier(g,o,d,c,r,p,u,k)
        for j in (-1,1):
            q=a+u*(3.28 if j>0 else .307)+v*(.307 if j>0 else 3.28)
            garnir(g,q,v if j>0 else u,3+(k+j)%4,.937)
        # Repos près du grand anneau, avec sièges et pots de fleurs.
        for j in (0,1):
            b=u if j==0 else v
            t=v if j==0 else u
            q=a-b*3.292
            garnir(g,q,Y.cross(-b),7+(k+2*j)%4,.913)
            for s in (-1,1): garnir(g,q+t*s*2.292,X,11+(k+s+j)%4,.817)
        for j,(x,z,e) in enumerate([(11.933,17.114,1.113),(14.077,28.106,1.191),(24.896,25.137,1.34)]):
            if k==0 and j==2: continue
            q=FOYER+u*x+v*z
            planter(g,(j+2*k)%6,q,j+k*.781,e,(j+3*k)%5)
        for x,z,j in [(24.324,30.311,4),(27.461,30.311,7),(30.141,30.311,13),(36.317,30.311,5),
                      (20.88,30.311,0),(11.492,28.849,11),(39.69,30.311,2)]:
            q=FOYER+u*x+v*z
            garnir(g,q,-u,j,.896,True)
        if k:
            for x,z,j in [(30.141,11.419,8),(30.213,13.756,12),(30.209,17.236,6),
                          (30.469,22.617,0),(30.218,25.041,9),(30.146,27.343,14)]:
                q=FOYER+u*x+v*z
                garnir(g,q,v,j,.922,True)
            q=FOYER+u*27.767+v*19.211
            planter(g,(k+2)%6,q,-k*.753,1.063,(k+1)%5)


def pave(o,d,p,u,k,r):
    # Le seuil des loggias touche les larges joints de pierre presque bleue.
    # Les joints transversaux évitent la coïncidence avec le nu des marches.
    v=u.cross(Y)
    for x in range(8):
        a=p+u*(8.94+4.138*x)+v*29.412
        for j in range(5):
            q=a+v*j*1.223
            o.bloc(q-Y*.086,(4.126,.209,1.211),r.choice(GRES_ANTIQUE),GRÈS,equerre(u))
        for t in (a-v*.743,a+v*.591,a+v*5.587):
            o.bloc(t+Y*.018,(4.121,.029,.153),LUNE,BLOC,equerre(u))
    # Les pierres blanches et les clous remontent jusqu'aux galeries.
    for s in (-1,1):
        for j in range(10):
            q=p+v*(17.871+j*2.589)+u*s*5.386
            o.bloc(q-Y*.031,(.631,.114,2.553),NUIT,GRÈS,equerre(u))
            for k0 in (-1,1):
                a=q+u*.318*k0
                d.bloc(a+Y*.018,(.049,.021,2.537),BOUTON if j%3 else LUNE,GRÈS,equerre(u))
            if j%2==0:
                t=q+Y*.032
                d.face([t-u*.227,t+v*.477,t+u*.227,t-v*.477],PISTIL,ÉMAIL)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550392)
    for k in range(15): composer(g,k)
    cle="fanions"
    o,c=paire(g,cle,"Fete")
    d=g.lot(cle,"ProcheFete")
    lanternes(g,o,d,c,r)
    angles(g,o,d,c,r)
    for k in range(4): pave(o,d,FOYER,radial(k*pi*.5),k,r)
    g.ajouter(cle,o,d,c)
    g.finir(FOYER+Y*4.867,57.,appuis=[BORDURES])
