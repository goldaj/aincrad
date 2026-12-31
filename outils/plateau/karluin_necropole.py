"""La double garde et les 30 m de la première volée souterraine."""
from karluin_sculpture import *

P=point(560.,19.,3430.)
AMBRE="b79165"
GRIS="6b7086"
BLEU_GRIS="494f68"
NUIT="393f59"
VERDURE=("58814c","526b3e","688148","94a24a","6e8f4e")


def aile_gravee(o,p,u,v,e=1.):
    for s in (-1,1):
        for j in range(7):
            a=p+Y*(.3-j*.109)*e+u*.181*s*e
            b=a+u*(1.115-j*.079)*s*e+Y*(.683-j*.123)*e
            a+=v*.014
            y=Y*.082*e
            face=[a-y,a+u*.472*e*s+Y*.006*e,b,a+u*.499*e*s-Y*.19*e]
            o.face(face[::-1] if s>0 else face,PONCE,GRAVURE)
    disque(o,p+v*.025,v,.158*e,.055,BRONZE,GRAVURE,9)
    anneau(o,p+v*.065,u,Y,.21*e,.019,AMBRE,LAITON,14)


def garde(g,o,c,p,s):
    t=p+X*4.607*s-Z*.547
    # Volume maçonné et plinthe, hors du gabarit des deux rampants.
    bloc(o,c,t+Y*.831,(3.29,1.832,3.37),BLEU_GRIS,BLOC)
    for y,h,l,col in [(.161,.391,3.94,GRIS),(.445,.123,3.634,BRONZE),
                      (1.566,.169,3.58,PIERRE),(1.794,.237,3.817,PÂLE)]:
        assise(o,t+Y*y,(l,h,l),col,GRÈS,coupe=.063)
    aile_gravee(o,t+Z*1.718+Y*1.04,X,Z,.81)
    couronne(o,t+Y*1.94,1.61,.158,CENDRE,GRÈS,16)
    sculpture(o,t+Y*2.013,g.r,s,1.144)
    c.fut(t+Y*1.71,t+Y*8.74,1.217,.713,PIERRE,PLEIN,10)
    for j in [-1,1]:
        a=t+X*1.467*j+Z*1.724+Y*1.68
        ronce(o,a,X,Z,1.29,g.r,.026,VERDURE)
    g.eclairer(t+Z*1.681+Y*6.41,"ffcb87",4.665,.92)
    for i in range(6):
        a=t+X*.396*(i-2.5)+Z*2.112
        q=a+Z*g.r.uniform(-.116,.245)
        taille=g.r.uniform(.066,.123)
        o.fut(q,q+Y*taille*1.875,taille,taille,IVOIRE,TERRE,8)
        o.fut(q+Y*taille*1.875,q+Y*taille*2.787,.026,.004,LAIT,FEU,7)


def place(g,o,d,c):
    for s in [-1,1]:
        garde(g,o,c,P,s)
        for j in range(4):
            q=P+X*7.373*s-Z*(j*3.481+2.617)
            h=[8.773,6.246,3.371,8.773][j if s==1 else 3-j]
            colonne(o,c,q,.775,h,PIERRE,h<8.,n=14,flutes=h>7.)
            if j in (0,3):
                a=q-X*s*.033+Z*(-.35 if not j else .49)
                c.fut(a,a+Y*8.681,.69,.633,PIERRE,PLEIN,9)
        for j,z in enumerate([4.498,-14.53]):
            # Les foyers sont liés à une assise plutôt qu'au tapis de sol.
            t=P+X*6.689*s+Z*z
            bloc(o,c,t+Y*.199,(2.533,.611,2.573),BLEU_GRIS,GRÈS)
            assise(d,t+Y*.483,(2.26,.158,2.28),PONCE)
            brasier(g,d,c,t+Y*.556,1.231)
            for k in range(3):
                q=t+X*1.45*s+Z*(k-1)*.612
                gerbe(d,q,g.r,g.r.uniform(.78,1.27),j==0,VERDURE)
        t=P+X*7.373*s
        # Le soubassement demeure après la rupture de l'entablement.
        mur(o,c,t-Z*8.2,Z,11.193,1.011,.686,GRIS,3,.196)
        for j in [0,2]:
            q=t-Z*(4.359+3.481*j)
            debut,fin=(0.,1.263) if j==0 else (1.94,pi)
            cintre(o,q+Y*8.732,Z,X,1.411,1.842,.733,1.02,POUSSIERE,
                   n=8,depart=debut,fin=fin,claveaux=True)
        for j in range(4):
            p=t-Z*(j*2.254+3.992)-X*s*.401
            lierre(d,p+Y*1.074,Z,-X*s,g.r,1.183,2.818,VERDURE,4)
        t=P+X*4.583*s-Z*13.041
        bloc(o,c,t+Y*4.583,(2.576,9.37,2.379),GRIS,BLOC)
        for y in [.161,2.471,4.114,7.777,9.013]:
            assise(o,t+Y*y,(2.891,.237,2.694),PONCE)
        for y in [2.717,5.616]:
            t0=t+Y*y+Z*1.266
            baie(d,t0,X,1.317,1.916,SEL,OR,LAMPE,1.34)
            lierre(d,t0+X*.821*s+Y*2.212+Z*.188,X,Z,g.r,1.907,.915,VERDURE,3)
    voute(o,None,P-Z*13.041,X,6.607,6.142,2.473,2.47,9.781,GRIS,19,.741)
    assise(o,P+Y*9.944-Z*13.041,(12.01,.551,2.797),POUSSIERE)
    frise(d,P+Y*9.664-Z*11.515,X,Z,11.91,.533,BRONZE,NUIT)
    for j in range(11):
        q=P-Z*13.041+Y*10.238+X*(j-5)
        h=.588+.431*cos(j*1.456)+1.474*(1.-abs(j-5)/5.)
        moellon(o,q+Y*h*.5,.996,h,1.294,X,g.r.choice([PIERRE,GRIS,CENDRE]),.089,j)
        if g.r.random()<.691:
            lierre(d,q+Z*1.576,X,Z,g.r,g.r.uniform(1.307,4.23),1.473,VERDURE,4)
    t=P+Y*10.59-Z*11.274
    disque(o,t,Z,1.451,.599,GRIS,GRÈS,23)
    disque(d,t+Z*.316,Z,1.221,.084,NUIT,ÉMAIL,26)
    anneau(o,t+Z*.364,X,Y,1.151,.084,BRONZE,LAITON,32)
    rosace(d,t+Z*.381,X,Y,1.022,OR,LAITON,9)
    for i in [-1,1]:
        assise(o,P+X*3.26*i-Z*6.562+Y*.24,(1.026,.573,10.36),BLEU_GRIS,BLOC)
        merlons(d,c,P+X*2.884*i-Z*6.276,Z,12.493,1.236,.692,GRIS,8,base=.67)
    # Traces d'une rosace, des dalles éclatées et des fragments tassés.
    t=P+Z*6.088+Y*.017
    for j in range(52):
        a,b=[tau*(j+i)/52 for i in (.015,.983)]
        u,v=radial(a),radial(b)
        for r,w,teinte in [(1.215,.105,BRONZE),(1.379,.502,(GRIS,PONCE,NUIT)[j%3]),(2.013,.064,PIERRE),
                            (2.193,1.166,g.r.choice([GRIS,CENDRE,PIERRE,PONCE]))]:
            if r>2. and g.r.random()<.184: continue
            d.face([t+u*r,t+v*r,t+v*(r+w),t+u*(r+w)],teinte,GRÈS)
    for i in range(108):
        q=P+X*g.r.choice([-1,1])*g.r.uniform(5.551,8.57)+Z*g.r.uniform(-14.,10.)
        l=g.r.uniform(.14,.66)
        moellon(d,q+Y*l*.178,l*1.389,l*.57,l,radial(i*2.417),
                g.r.choice([PIERRE,GRIS,CENDRE]),l*.122)
        if i%7==0: gerbe(d,q,g.r,g.r.uniform(.57,1.346),False,VERDURE)


def deversoir(g,o,d,c):
    """L'axe de la première rue passe sur la voûte, 8,14 m au-dessus des marches."""
    a=P
    b=P-Z*30.-Y*12.6
    volée(o,c,a,b,4.811,75,PIERRE)
    for s in (-1,1):
        q=(a+b)*.5+X*2.557*s
        bloc(o,c,q-Y*.22,(.413,13.04,30.),BLEU_GRIS,BLOC,coupe=.0)
        t=X*s*2.182
        o.poutre(a+t,b+t,.181,POUSSIERE,GRÈS,.323)
        o.poutre(a+t+Y*.936,b+t+Y*.936,.084,BRONZE,GRAVURE,.085)
        for j in range(13):
            p=a.lerp(b,j/12)+t
            o.poutre(p,p+Y*.932,.094,BRONZE,GRAVURE)
            if j%3==0:
                o.bloc(p+Y*.536,(.276,1.203,.282),GRIS,BLOC)
                assise(o,p+Y*1.151,(.315,.138,.317),PONCE)
        for j in range(2,8):
            p=a.lerp(b,j*.125)+Y*2.416+X*2.312*s
            aile_gravee(d,p,Z*s,-X*s,.721)
            if j%2==1:
                position=lumiere_mur(d,p+Y*1.398,Z*s,.871)
                g.eclairer(position,"ffba72",5.711,1.1,.143)
        # Fermer le dessous pour ne laisser voir la pente qu'au-dessus des marches.
    bloc(o,c,P-Z*22.333-Y*.531,(5.012,1.062,15.334),GRIS,GRÈS,coupe=.0)
    # La chaussée reste bord à bord, sans gravats ni nez sur son contact.
    voute(o,c,P-Z*15.742-Y*6.574,X,4.703,3.257,1.774,.978,5.547,GRIS,19,.394)
    for s in (-1,1):
        t=P-Z*15.724+X*2.188*s
        bloc(o,c,t-Y*5.19,(.57,3.822,.984),GRIS,BLOC)
    merlons(d,c,P-Z*15.403,X,4.78,1.324,.675,GRIS,3,base=.67)
    for j in range(4):
        t=P-Z*(18.58+j*3.54)
        h=6.779+j*1.491
        for s in (-1,1):
            q=t+X*s*2.14-Y*(h*.5+.966)
            assise(d,q,(.414,h,.474),GRIS,BLOC)
            assise(d,q+Y*(h*.5-.591),(.694,.277,.686),POUSSIERE)
        cintre(d,t-Y*3.081,X,Z,1.97,1.648,.358,.497,PIERRE,GRÈS,15,claveaux=True)
    # Palier du premier niveau. Son arête nord se raccorde au couloir.
    bloc(o,c,b-Z-Y*.411,(4.9,.822,2.),GRIS,GRÈS,coupe=.0)
    for s in (-1,1):
        bloc(o,c,b-Z+X*2.458*s+Y*2.911,(.316,5.99,2.079),BLEU_GRIS,BLOC,coupe=.0)
    bloc(o,c,b-Z+Y*6.041,(5.021,.39,2.085),NUIT,BLOC,coupe=.0)
    bloc(o,c,b+Y*8.46,(5.16,5.477,.433),NUIT,BLOC,coupe=.0)
    for z in [0.,1.38]:
        cintre(o,b+Y*3.844-Z*z,X,Z,2.073,1.653,.445,.529,PIERRE,GRÈS,15,claveaux=True)
    # Ossuaire en surface, sur l'emprise de la maison qui recouvre le palier.
    q=point(562.66,19.,3396.72)
    bloc(o,c,q+Y*4.8,(11.33,9.732,10.11),BLEU_GRIS,BLOC)
    for y,l,e,ep,t in [(.288,11.67,10.43,.816,GRIS),(.865,11.745,10.58,.347,POUSSIERE),
                       (4.414,11.796,10.577,.573,GRIS),(8.123,11.686,10.455,.46,GRIS),
                       (9.63,12.137,10.926,.457,PONCE)]:
        o.bloc(q+Y*y,(l,ep,e),t,GRÈS)
    for v in [Z,-Z,X,-X]:
        u=Y.cross(v)
        a=q+v*(5.055 if v in [Z,-Z] else 5.665)
        for s in [-1,0,1]:
            for y in [1.32,4.94]:
                t=a+u*(s*3.252)+Y*y
                if s==0 and v==Z and y==1.32: aile_gravee(d,t+Y*1.217+v*.036,u,v,1.073)
                else: baie(d,t,u,1.532,2.779,PIERRE,VERRES[s+1],VITRE,1.32)
        merlons(o,None,a+Y*9.711-v*.372,u,10.52,1.431,.682,GRIS,6,r=g.r,pertes=.196)
    coupole(o,q+Y*9.804,4.67,5.034,"536881",24,9)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="necropole"
    o,c=paire(g,cle,"DallageDesGardiennes")
    d=g.lot(cle,"ProcheGardiennes")
    place(g,o,d,c)
    deversoir(g,o,d,c)
    g.ajouter(cle,o,d,c)
    g.finir(P,34.)
