"""Les lices ouvertes et les piliers aux rubans sur le chemin du château."""
from karluin_preau import *
from karluin_lichen import vestige,nappe,lisiere,FOUGERES,VERT_MOUSSE


def seuil(g,o,d,f,c,a,b,k,r):
    v=(b-a).normalized()
    u=Y.cross(v)
    e=(b-a).length
    l=(11.771,11.313,10.371)[k]
    assiette(o,d,a,b,l,r,decor=True)
    for s in (-1,1):
        m=a+u*s*(l*.5+.169)
        t=b+u*s*(l*.5+.169)
        n=5 if not k else 4
        for j in range(n):
            q=m.lerp(t,(j+.44)/n)
            intact=j%2==0
            h=(3.63 if intact else r.uniform(.97,2.14))*(1.231-.109*k)
            colonne(o,c,q,.621,h,LITS[(j+k)%6],not intact,10)
            if intact:
                t0=q+Y*h
                assise(o,t0,(2.111,.363,2.121),MEULE,GRÈS,u,.098)
                t1=t0+Y*.206
                if j==0 or k==1:
                    brasier(g,o,c,t1,1.193,(k+j)%2==1)
                else:
                    disque(o,t1+Y*1.378,Y,.073,3.8,FER_BRUNI,FER,10)
                    o.boule(t1+Y*3.419,(.154,.227,.157),OR_FANE,LAITON,10,7)
                    t2=t1+Y*2.821
                    o.poutre(t2,t2+u*s*2.79,.084,BRONZE,LAITON)
                    flamme(o,t2+u*s*1.421,u,v,2.307,4.212,ECUS[k],MEULE,.263)
                for i in (-1,1):
                    q0=q+v*i*.731+Y*2.612
                    disque(o,q0,v,.357,.167,ETAIN,GRÈS,9)
                    rosace(d,q0+v*i*.134,u*i,Y,.291,VERDIGRIS,LAITON,5)
            if j<n-1:
                a0=q+v*1.132
                b0=q+v*(e/n-1.11)
                q0=a0.lerp(b0,.5)
                ll=(b0-a0).length
                bloc(o,c,q0+Y*.427,(ll,.947,.711),MORTIER,BLOC,v,.051)
                assise(o,q0+Y*.934,(ll+.024,.154,.853),ETAIN,GRÈS,v)
                lisiere(o,f,q0+Y*1.047,v*s,ll,.899,r,True)
                if j%2==k%2:
                    garnir(g,q0-u*s*.872,-Z if k==2 else v*s,11+j%4,.793)
            q0=q+u*s*1.027
            brassee(f,q0+Y*.217,1.487,FOUGERES,r,.781,19)
            nappe(d,q0+Y*.059,u,-v,1.981,1.377,r.choice(VERT_MOUSSE),r)
    # Une travée ruinée en aval laisse voir la grande herse à travers
    # la perche aux clochettes. L'angle de la route s'infléchit à son pied.
    if not k:
        p=b-v*3.926
        for j in (-1,1):
            q=p+u*9.367*j
            colonne(o,c,q,1.436,10.237,BAZAN,False,14,True)
            lanterne_des_cours(g,o,d,q-u*1.412*j+Y*4.761,v*j,j,1.774,False)
            t=q+Y*10.459
            o.bloc(t,(3.762,.811,3.474),MEULE,GRÈS,equerre(u))
            disque(o,t+Y*4.279,Y,1.294,7.88,BAZAN,BLOC,12)
            couronne(o,t+Y*8.554,1.647,.541,ETAIN)
            lierre(d,t+v*1.711+Y*.368,u,v,r,7.247,3.641,PENTES,5)
        voute(o,c,p,u,18.742,10.348,6.111,2.991,18.312,LITS[3],21,.728)
        q=p+Y*18.521
        o.bloc(q,(22.968,.714,3.636),ETAIN,BLOC,equerre(u))
        merlons(o,None,q+Y*.247,u,22.37,2.151,2.393,BAZAN,10,r=r,pertes=.3)
        for j in range(-4,5):
            n=j/5.
            t=p+u*j*1.677+Y*(10.347+6.101*sqrt(1.-n*n))
            a=t-Y*(.917+1.037*cos(n*pi*.5))
            chaine(d,a,t,.094)
            cloche(o,d,a-Y*.934,.271 if j%2 else .217)
            if abs(j)%2==1:
                lierre(d,t+Y*3.863+v*1.613,u,v,r,4.147,3.372,PENTES,3)


def lices(g,o,d,f,c,r):
    def p(x,z):
        return point(x,COUR,z)
    # Les vestiges décalés dirigent le regard vers l'escalier à
    # l'ouest, le carillon et la route qui mène aux fouilles à l'est.
    for x,z,u,profil in [
            (1214.,3628.,X,[1,5,7,10,9,7,4,0,1,1,1,3,7,6,6,4]),
            (1252.,3644.,X,[1,3,4,3,3,1,0,0,3,6,7,9,13,12,10,10,7,5]),
            (1203.,3650.,X,[2,6,8,7,3,0,1,3,4,3,1,1]),
            (1164.,3608.,X,[2,5,8,6,3,1,0,2,4,3]),
            (1148.,3538.,Z,[1,3,7,4,0,0,2,1,3,6,6]),
            (1154.,3508.,-Z,[4,6,7,7,3,2,0,0,0,1,4,3,2]),
            (1368.,3491.,Z,[7,11,11,6,3,0,3,2,1,0,1,2,5,6,4]),
            (1368.,3438.,-X,[5,6,1,0,3,2]),(1384.,3474.,Z,[1,3,5,4,3,1]),
            (1308.,3413.,-X,[8,7,2,0,1,2,6,5,7,8,9,3,1,1])]:
        vestige(o,d,f,c,p(x,z),u,profil,2.212,r,pas=2.076,haut=1.177,vert=PENTES)
    for j,(x,z) in enumerate([(1239.,3624.),(1227.,3635.),(1201.,3640.),(1251.,3622.),
            (1278.,3634.),(1295.,3616.),(1186.,3618.),(1167.,3591.),(1151.,3549.),
            (1159.,3518.),(1158.,3473.),(1294.,3417.),(1344.,3422.),(1366.,3542.),
            (1364.,3504.),(1376.,3474.),(1304.,3599.),(1289.,3594.)]):
        q=p(x,z)
        planter(g,j%6,q,j*1.792,r.uniform(.894,1.467),j%4)
        brassee(f,q+Y*.451,2.043,FOUGERES,r,.69,28)
    # Retour par les anciens vantaux du sud. Les deux épaules portent
    # les fragments des cloches de garde, la brèche reste libre.
    for k in (-1,1):
        q=p(1287.+k*5.687,3596.418)
        colonne(o,c,q,1.24,5.477,LITS[4+k],False,14,True)
        cloche(o,d,q+Y*5.447,.764)
        lanterne_des_cours(g,o,d,q-X*k*1.117+Y*2.761,Z*k,k,1.37,k==1)
    for j in range(5):
        t=p(1241.+j*6.711,3598.711)
        garnir(g,t,-X,7+j%4,1.086)
        if j: garnir(g,t-X*3.077,-X,11+j%4,1.07)
        if j%2: garnir(g,t+Z*1.141,-X,j-1,1.27,True)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="lices"
    o,c=paire(g,cle,"VestigesDesHerses")
    d=g.lot(cle,"ProcheLices")
    f=g.lot(cle,"CanopLices")
    r=Random(550675)
    for k,(x,z,b,e) in enumerate([(1202.63,3612.69,1187.86,3635.48),
                                 (1354.21,3464.41,1385.43,3446.53),
                                 (1163.985,3530.,1139.851,3530.)]):
        seuil(g,o,d,f,c,point(x,COUR,z),point(b,COUR,e),k,r)
    lices(g,o,d,f,c,r)
    g.ajouter(cle,o,d,f,c)
    g.finir(point(1260.,58.,3536.),142.,appuis=["futaie","plantations",BORDURES])
