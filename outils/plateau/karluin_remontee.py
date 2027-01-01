"""Le puits du jour, indépendant du puits de mine de la cuvette.

Un colimaçon autour du vide, avec paliers dans les deux sens et deux garde-
corps dont les vides restent visibles. Le point coté est au centre du passage.
"""
from karluin_crypte import cierge
from karluin_galeries import volutes
from karluin_sculpture import *
from karluin_tunnel import PUITS, LÈVRE, FOND, RAYON_VOLÉE, MARCHES, escalier

P=point(PUITS[0],FOND,PUITS[1])
H=LÈVRE-FOND
T=P+Y*H
MINE="675363"
MARGELLE="ab9178"
LAITON_VERT="548a7a"
OMBRE="4c4354"
GRÈGE="7e7c84"
SABLE="c48e62"
AIGUË="72ecd4"


def barriere(o,c,a,b,col=BRONZE,h=1.054,r=.054,fin=False):
    v=Y*h
    d=(b-a-Y*(b.y-a.y)).normalized()
    u=d.cross(Y)
    # Une seule lame de contact verticale, sans montant qui accroche l'épaule.
    c.face([a-Y*.051,b-Y*.051,b+v,a+v],PIERRE,PLEIN)
    o.poutre(a+v,b+v,r*1.79,col,GRAVURE,r*1.17)
    o.poutre(a+v*.283,b+v*.283,r*1.21,FER_NOIR,FER,r*.99)
    o.poutre(a+v*.839,b+v*.839,r*.923,FER_NOIR,FER,r*.9)
    for k in range(2 if fin else 1):
        p=[a,b][k]
        if not premier_montant(o,p,'lisse',h,r): continue
        o.poutre(p-Y*.17,p+v,r*1.49,FER_NOIR,FER,r*1.42)
        o.fut(p+v*.873,p+v*1.011,r*1.12,r*.941,col,LAITON,7)
        o.fut(p-Y*.081,p+v*.138,r*1.64,r*1.24,LAITON_VERT,GRAVURE,6)
    if (b-a).length>.68:
        q=a.lerp(b,.5)
        o.poutre(q+v*.286,q+v*.831,r*.612,FER_NOIR,FER)
        anneau(o,q+v*.55,d,Y,.152,.024,col,LAITON,10)


def passage(g,o,d,c):
    mm=1.663
    def nez(j,l=mm):
        q=point(*escalier(j))
        u=(q-P-Y*(q.y-P.y)).normalized()
        return q-u*l,q+u*l,u
    for j in range(MARCHES):
        a,b,u=nez(j)
        e,f,v=nez(j+1)
        dy=Y*(H/MARCHES)
        # Tranche fermée aux deux rayons. Les contacts suivent le rampant.
        c.face([a,e,f,b],PIERRE,PLEIN)
        dessous=Y*.452
        tons=[GRÈGE,"777585",MARGELLE,PIERRE,"908784"]
        o.face([a+dy,e,f,b+dy],g.r.choice(tons),GRÈS)
        o.face([a,a+dy,b+dy,b],MINE,BLOC)
        o.face([a-dessous,b-dessous,f-dessous,e-dessous],OMBRE,BLOC)
        o.face([a-dessous,e-dessous,e,a+dy],GRÈGE,GRÈS)
        o.face([b-dessous,b+dy,f,f-dessous],GRÈGE,GRÈS)
        o.poutre(a+dy,b+dy,.057,PÂLE,GRÈS,.027)
        # Sous-face et bande de laiton sertie dans le limon de pierre.
        q=a-Y*.211
        t=e-Y*.211
        o.poutre(q,t,.115,BRONZE,GRAVURE,.073)
        if j%4==0:
            b1,e1,_=nez(j,mm-.12)
            b2,e2,_=nez(j+4,mm-.12)
            barriere(d,c,b1,b2,fin=j+4==MARCHES)
            if j>=4: barriere(d,c,e1,e2,LAITON_VERT,fin=j+4==MARCHES)
        if j%16==3:
            # Deux bras par quart de tour, dans les angles de la cheminée.
            m=(u+v).normalized()
            ancrage=P+Y*(b.y-P.y-.38)+m*(7.67/max(abs(m.x),abs(m.z)))
            o.poutre(b-Y*.173,ancrage,.328,OMBRE,FER,.498)
            o.poutre(b-u*1.827-Y*.273,ancrage-Y*2.013,.334,BRONZE,GRAVURE,.328)
        if j%14==7:
            q,_,_=nez(j,mm-.121)
            t=q+Y*1.557
            d.poutre(q+Y*.856,t,.117,BRONZE,GRAVURE)
            d.fut(t-Y*.133,t+Y*.081,.221,.106,FER_NOIR,FER,8)
            col=AIGUË if j<98 else "f1b575"
            lanterne(d,t+Y*.344,u,1.08,col)
            g.eclairer(t+Y*.4+u*.635,col,6.389,1.891,.136)
    # Le dernier nez est au niveau de la margelle. On avance d'un pas pour
    # tourner à droite, avec 3 m utiles et aucune superposition de contact.
    bloc(o,c,T+X*5.58+Z*1.52-Y*.241,(3.84,.482,3.04),PIERRE,GRÈS,coupe=0.)
    for a,b,n in [((3.776,0.),(3.776,2.911),3),((3.776,2.911),(7.5,2.911),4),
                  ((6.864,.0),(7.5,.0),1)]:
        debut=T+X*a[0]+Z*a[1]
        fin=T+X*b[0]+Z*b[1]
        for j in range(n):
            barriere(d,c,debut.lerp(fin,j/n),debut.lerp(fin,(j+1)/n),fin=j+1==n)
    for j in range(6):
        d.bloc(T+X*5.622+Z*(.276+j*.49)+Y*.007,(3.644,.021,.055),MARGELLE,GRAVURE)


def cheminee(g,o,d,c):
    r=g.r
    bloc(o,c,P-Y*.343,(15.041,.686,15.041),GRÈGE,GRÈS,coupe=.0)
    for k,v in enumerate([Z,X,-Z,-X]):
        u=Y.cross(v)
        q=P+v*7.5
        if k==0:
            # Porte au sud reliée au dernier tronçon. Le cintre cache les
            # joints, le sol demeure libre de seuil y compris à reculons.
            for s in [-1,1]:
                a=q+u*4.805*s+v*.196
                bloc(o,c,a+Y*2.55,(5.39,5.1,.392),OMBRE,BLOC,u,.0)
            volutes(o,c,q,-v,2.11,3.16,1.68)
            cintre(o,q+Y*3.153-v*.163,u,v,2.06,1.66,.37,.391,
                   PONCE,GRÈS,15,claveaux=True)
            for s in [-1,1]:
                colonne(d,None,q+u*2.241*s-v*.081,.239,3.192,PIERRE,n=10)
        debut=4.989 if k==0 else .0
        # Coulées de trois tons sur les joints des levées successives.
        for j in range(8):
            a=debut+(H-debut)*j/8.
            b=debut+(H-debut)*(j+1)/8.
            pos=q+Y*((a+b)*.5)+v*.211
            bloc(o,c,pos,(15.04,b-a,.422),r.choice([GRÈGE,MINE,"6b6774"]),BLOC,u,.0)
            o.bloc(q+Y*(b-.124),(15.021,.226,.194),CENDRE,GRÈS,equerre(u))
            o.bloc(q+Y*(b-.282),(15.019,.087,.19),OMBRE,GRÈS,equerre(u))
            for s in (-1,1):
                t=q+u*5.946*s+Y*((a+b)*.5)
                assise(o,t,(1.332,b-a+.019,.737),GRÈGE,GRÈS,u,.044)
                for dy in (-.12,.12):
                    d.bloc(t+Y*dy,(1.464,.113,.823),MARGELLE,GRÈS,equerre(u))
                if (k+j+s)%3==0:
                    t0=t-v*.484
                    disque(d,t0,v,.418,.243,OMBRE,GRÈS,12)
                    rosace(d,t0-v*.143,-u,Y,.371,BRONZE,LAITON,8)
            if j<4:
                for s in [-1,1]:
                    p=q+u*6.834*s+Y*(b-.082)-v*.957
                    o.poutre(p,p-Y*1.836,.213,LAITON_VERT,GRAVURE)
                    cable(d,p-u*.21*s,p+Y*.89-v*.871,.171,.033,FER_NOIR,6)
                    lanterne(d,p-Y*2.113,u,1.328,AIGUË)
            # L'angle reçoit le signal d'étage, plus clair à l'approche du jour.
            if j%2==k%2:
                p=q+u*5.941+Y*(b-2.476)-v*1.172
                g.eclairer(p,"579797" if j<4 else "f9be81",7.431,1.182)
        for s in (-1,1):
            t=q+u*6.734*s-v*.776
            o.fut(t,t+Y*H,.59,.429,OMBRE,GRÈS,11)
            for j in range(10):
                couronne(d,t+Y*(j*4.257+.313),.643-.0141*j,.329,MARGELLE,GRÈS,11)
    t=P+Y*.022
    for i in range(32):
        a,b=[radial(tau*(i+k)/32) for k in [.015,.991]]
        d.face([t+a*2.342,t+b*2.342,t+b*3.048,t+a*3.048],r.choice([MINE,PIERRE,CENDRE]),GRÈS)
    for w in [1.73,2.235,3.15]: anneau(d,t,X,Z,w,.039,BRONZE,GRAVURE,46)
    rosace(d,t+Y*.037,X,-Z,1.581,"48848b",ÉMAIL,16)
    g.eclairer(t+Y*1.878,"60e6cf",10.078,2.14)


def margelle(g,o,d,c):
    # La garde extérieure est continue à l'exception de l'arrivée du palier,
    # entre z=340 et z=343,04, sur le flanc oriental du puits.
    r=g.r
    for v in (X,-Z,-X,Z):
        u=Y.cross(v)
        q=T+v*7.837
        secteurs=[(-7.533,7.533)] if v!=X else [(-7.533,-3.04),(.0,7.533)]
        for a,b in secteurs:
            l=b-a
            t=q+u*(a+b)*.5
            bloc(o,c,t+Y*.321,(l,.725,.671),MINE,BLOC,u,.017)
            assise(o,t+Y*.71,(l,.169,.79),MARGELLE,GRÈS,u,.033)
            n=ceil(l/1.82)
            z=t+Y*.727
            c.bloc(z+Y*.213,(l,.441,.149),PIERRE,PLEIN,equerre(u))
            for j in range(n+1):
                s=z+u*l*(j/n-.5)
                d.fut(s,s+Y*.471,.081,.064,FER_NOIR,FER,8)
                disque(d,s+Y*.392,Y,.102,.049,OR,LAITON,8)
                if j<n:
                    for dy in [.127,.433]:
                        d.poutre(s+Y*dy,s+Y*dy+u*(l/n),.074,BRONZE,GRAVURE)
                    if r.random()<.67:
                        lierre(d,s-Y*.018-v*.373,u,-v,r,r.uniform(.894,4.657),1.156,
                               ("456747","6e8845","999c51","879345"),4)
        t=T+(v+u)*8.327
        bloc(o,c,t+Y*.736,(1.661,1.623,1.658),MINE,BLOC)
        assise(o,t+Y*1.564,(1.865,.258,1.873),MARGELLE,GRÈS,coupe=.063)
        brasier(g,d,c,t+Y*1.698,.837)
        for k in range(7):
            p=t+u*1.152+v*r.uniform(-.951,1.354)
            gerbe(d,p,r,r.uniform(.52,1.18),k%2==0)
    # Deux piles en V au nord et au sud. La vue depuis le chemin sud
    # passe entre elles, d'une extrémité à l'autre de l'arbre d'enroulement.
    for s in (-1,1):
        p=T+X*8.46*s-Z*1.537
        for sign in (-1,1):
            t=p+Z*2.36*sign
            if s==1 and sign==1:
                t+=Z*3.114
            bloc(o,c,t+Y*.89,(1.431,1.921,1.34),MINE,BLOC)
            assise(o,t+Y*1.781,(1.58,.289,1.517),PONCE,GRÈS)
            a=t+Y*1.913
            b=p+Y*9.137
            o.poutre(a,b,.646,FONCE,BOIS,.561)
            o.poutre(a+X*.31*s,b+X*.31*s,.155,CHENE,BOIS,.212)
            for k in range(6):
                q=a.lerp(b,k/6)
                o.poutre(q-X*.457,q+X*.457,.168,BRONZE,GRAVURE,.203)
        # L'axe réel est à z=338,463. Sa saillie laisse le palier oriental libre.
        o.bloc(p+Y*8.622,(1.283,.698,3.911),FONCE,BOIS)
        for h in [8.35,8.85]:
            d.bloc(p+Y*h,(1.35,.109,4.112),BRONZE,GRAVURE)
        t=p+Y*9.143
        disque(o,t,X,1.289,1.53,GRÈGE,GRÈS,20)
        disque(o,t+X*s*.873,X,1.087,.376,BRONZE,GRAVURE,18)
        for j in range(12):
            q=t+X*s*1.056+(Z*cos(j*tau/12)+Y*sin(j*tau/12))*.784
            disque(d,q,X,.077,.156,OR,LAITON,7)
        # La poutre inférieure croise les jambes très au-dessus du regard.
        d.bloc(p+Y*5.438,(.954,.456,5.024),CHENE,GRAVURE)
        d.bloc(p+Y*7.127,(.842,.335,3.109),FONCE,BOIS)
        for j in [-1,1]:
            q=p+Y*5.265+Z*2.421*j
            d.fut(q,q-Y*.811,.034,.033,FER_NOIR,FER,6)
            dangler(g,d,q-Y*1.19,Z,6.31,1.477,1.37)
    pivot=T+Y*9.143-Z*1.537
    o.fut(pivot-X*9.731,pivot+X*9.731,.411,.411,CHENE,BOIS,14)
    o.fut(pivot-X*2.119,pivot+X*2.119,1.473,1.473,FONCE,BOIS,24)
    for i in range(-15,16):
        anneau(d,pivot+X*.126*i,Z,Y,1.484,.072,CORDAGE,BOIS,24)
    for s in (-1,1):
        p=pivot+X*s*2.169
        disque(o,p,X,1.863,.328,FONCE,GRAVURE,20)
        anneau(d,p+X*s*.181,Z,Y,1.782,.116,OR,LAITON,30)
        for k in range(12):
            v=Y*cos(k*pi/6)+Z*sin(k*pi/6)
            d.poutre(p+X*s*.252,p+X*s*.252+v*1.78,.113,BRONZE,GRAVURE)
        q=pivot+X*s*6.315
        anneau(o,q,Z,Y,2.528,.214,MINE,GRAVURE,32)
        anneau(o,q,Z,Y,2.826,.139,BRONZE,GRAVURE,32)
        for k in range(16):
            v=Y*cos(k*pi/8)+Z*sin(k*pi/8)
            o.poutre(q,q+v*2.74,.163,CHENE,BOIS,.188)
            d.poutre(q+v*2.614-X*.38,q+v*2.614+X*.38,.213,FONCE,GRAVURE)
    # Un tonnelet reste suspendu dans le vide, sans bloquer la spirale.
    t=T-Y*8.974
    o.fut(t+Y*2.099,pivot+Z*1.485,.064,.064,CORDAGE,BOIS,9)
    for sign in [-1,1]:
        d.fut(t+X*.763*sign+Y*.968,t+Y*2.106,.039,.037,CORDAGE,BOIS,7)
    for i in range(16):
        a,b=[radial(tau*(i+k)/16) for k in [.014,.992]]
        d.face([t+a*.622,t+a*.811+Y*1.211,t+b*.811+Y*1.211,t+b*.622],
               melange(CHENE,.8+r.random()*.37),BOIS)
    disque(o,t,Y,.644,.116,FONCE,BOIS,16)
    for y in [.139,.541,1.136]:
        anneau(o,t+Y*y,X,Z,.643+.154*y,.064,FER_NOIR,FER,16)
    g.eclairer(t+Y*.866,"e8ab77",7.,1.43)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="remontee"
    o,c=paire(g,cle,"PuitsDuJour")
    d=g.lot(cle,"ProchePuitsDuJour")
    cheminee(g,o,d,c)
    passage(g,o,d,c)
    margelle(g,o,d,c)
    g.ajouter(cle,o,d,c)
    g.finir(T,27.)
