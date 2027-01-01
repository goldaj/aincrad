"""Les miroirs de la cour d'honneur et le jardin des neuf sons.

Le carillon et les canaux sont une composition libre du 005. Ils annoncent
l'atelier des fondeurs à l'est sans boucher la diagonale des fouilles.
"""
from karluin_donjon import *
from karluin_fete import garnir, BORDURES


def assiette(o,d,a,b,l,r,decor=True):
    v=(b-a).normalized()
    u=Y.cross(v)
    e=(b-a).length
    p=a.lerp(b,.5)
    o.bloc(p-Y*.113,(l,.258,e),BAZAN,BLOC,equerre(u))
    n=ceil(e/2.471)
    m=ceil(l/2.337)
    for i in range(n):
        t=a+v*e*((i+.5)/n)
        for j in range(m):
            h=t+u*l*((j+.5)/m-.5)
            if r.random()<.028: continue
            pale(d,h+Y*.031,u,-v,l/m-.041,e/n-.037,r.choice(PAVES),GRÈS)
        if i%2 and decor:
            for s in (-1,1):
                q=t+u*s*(l*.5-.599)+Y*.042
                d.face([q+v*.697,q-u*.359,q-v*.697,q+u*.359],OR_FANE,ÉMAIL)
                disque(d,q+Y*.009,Y,.197,.013,VERDIGRIS,ÉMAIL,8)
    for s in (-1,1):
        for h,col,w in [(.127,MORTIER,.234),(.981,ETAIN,.189)]:
            p0=p+u*s*(l*.5-h)
            o.bloc(p0-Y*.114,(w,.321,e),col,GRÈS,equerre(u))


def vivier(g,o,d,c,eau,p,u,r,k,miroir=False):
    v=u.cross(Y)
    l,e=4.638,19.112 if miroir else 12.134
    # Le niveau d'eau est en retrait de la margelle. Les bornes du
    # contact sont communes aux bases des doubles acrotères de cuivre.
    bloc(o,c,p+Y*.174,(l+.466,.693,e+.466),BAZAN,BLOC,u,.061)
    pale(eau,p+Y*.526,u,-v,l,e,"4a9788")
    n=9 if miroir else 7
    for s in (-1,1):
        a=p+u*(l*.5)*s
        b=p+v*(e*.5)*s
        for t,axe,w in [(a,v,e-.481),(b,u,l+.449)]:
            bloc(o,c,t+Y*.489,(w,.614,.528),ETAIN,GRÈS,axe,.041)
            assise(o,t+Y*.771,(w+.027,.162,.613),MEULE,GRÈS,axe,.039)
            assise(o,t+Y*.358,(w+.049,.147,.577),BRONZE,LAITON,axe,.023)
        for j in range(n):
            t=a+v*e*((j+.5)/n-.5)
            moellon(d,t+u*s*.217+Y*.553,e/n-.041,.266,.164,v,r.choice(LITS),.031,j+k)
            q=t+Y*.584+u*s*.299
            disque(d,q,u,.096,.081,OR_FANE,LAITON,10)
            if (j+k)%3==0:
                t=p+v*(e*.431*((j+.5)/n-.5)*2.)+u*s*r.uniform(.757,1.317)+Y*.542
                for i in range(5):
                    a0=radial(i*2.087)
                    disque(d,t+a0*.272+Y*i*.004,Y,r.uniform(.113,.241),.012,
                           r.choice(PENTES),ÉMAIL,12)
                rosace(d,t+Y*.066,X,-Z,.159,"fbefc6",ÉMAIL,9,OR)
        q=b+Y*.831
        colonne(o,None,q,.621,1.862,ETAIN,False,12)
        brasier(g,o,None,q+Y*1.798,1.029,k%2,s>0)
        for i in (-1,1):
            t=b+u*i*2.316
            colonne(o,None,t,.374,1.419,LITS[k],n=10)
            couronne(o,t+Y*1.479,.49,.107,OR_FANE,LAITON)
            d.boule(t+Y*1.711,(.261,.394,.262),VERDIGRIS,CUIVRE,9,5)


def carillon(g,o,d,c,p,u,r):
    # Neuf cloches de taille croissante au long d'une balustrade
    # divisée en trois baies. Le fond de jardin reste traversant.
    v=u.cross(Y)
    for j in range(4):
        t=p+u*(j-1.5)*7.913
        colonne(o,c,t,.796,7.757,LITS[j],False,14,True)
        couronne(o,t+Y*7.77,1.216,.73,ETAIN)
        disque(o,t+Y*8.15,Y,.991,.307,OR_FANE,LAITON,12)
        if j in (0,3):
            brasier(g,o,c,t+Y*8.276,1.771,False)
            for s in (-1,1):
                lanterne_des_cours(g,o,d,t+Y*3.116+v*s*.714,u*s,j,1.143,s<0)
        if j:
            a=t-u*3.9565
            voute(o,None,a,u,7.897,7.819,3.151,1.737,11.86,BAZAN,15,.439)
            o.bloc(a+Y*6.561,(7.722,.611,.661),ECORCE,BOIS,equerre(u))
            for k in (-1,1):
                q=a+v*k*.384+Y*6.471
                o.bloc(q,(7.338,.171,.144),OR_FANE,LAITON,equerre(u))
                lierre(d,q+Y*5.264+v*k*.601,u*k,v*k,r,4.291,6.261,PENTES,5)
            for i in range(3):
                n=3*(j-1)+i
                e=.169+.029*n
                b=a+u*(i-1)*1.887+Y*(5.34-n*.229)
                chaine(d,b+Y*e*3.859,point(b.x,6.436+t.y,b.z),.082)
                cloche(o,d,b,e)
            q=a+Y*11.917
            o.bloc(q,(8.096,.263,2.078),MEULE,GRÈS,equerre(u))
            merlons(o,None,q+Y*.162,u,7.956,1.71,1.541,MORTIER,4,r=r,pertes=.257)


def honneur(g,o,d,c,eau,r):
    def p(x,z):
        return point(x,COUR,z)
    a=p(1260.,3520.)
    # Un seul ruban dans l'axe du donjon. Les galons restent cassés
    # au raccord biais sous la herse et à la bifurcation de la fonderie.
    assiette(o,d,p(1260.,3599.74),a+Z*8.227,12.328,r)
    assiette(o,d,a-Z*7.633,p(1267.,3476.),14.873,r)
    assiette(o,d,p(1203.,3611.),p(1244.,3543.),10.843,r)
    assiette(o,d,p(1228.,3569.),p(1228.,3535.),8.91,r,False)
    for k in range(3):
        q=a+Y*.018
        couronne(o,q-.075*Y-Y*k*.009,10.414+k*.693,.187,
                 (LITS[3],MORTIER,ETAIN)[k],BLOC,24)
        anneau(d,a+Y*.041,X,Z,10.39+k*.676,.046,CHAINE[k],GRÈS,24)
    q=a+Y*.061
    for j in range(16):
        t=tau*j/16.
        v=radial(t)
        u=Y.cross(v)
        q0=q+v*5.16
        b=q+v*9.671
        o.face([q0-u*1.013,b,q0+u*1.013,q+v*1.621],VERDIGRIS if j%2 else MEULE,GRÈS)
        disque(d,q0+Y*.018,Y,.329,.017,OR_FANE,LAITON,10)
    disque(o,q,Y,1.56,.028,BRONZE,LAITON,16)
    for j in range(8):
        v=radial(j*pi*.25)
        u=Y.cross(v)
        m=q+Y*.024
        d.face([m+v*.193,m+v*.714+u*.247,m+v*1.336,m+v*.714-u*.247],OR_FANE,ÉMAIL)
    disque(d,q+Y*.029,Y,.214,.026,VERDIGRIS,ÉMAIL,12)
    for s in (-1,1):
        m=p(1260.+s*11.643,3563.54)
        vivier(g,o,d,c,eau,m,X,r,1 if s>0 else 0,True)
        for j in range(6):
            t=p(1260.+s*7.663,3588.7-j*9.498)
            brise=j==4 and s<0 or j==5 and s>0
            h=r.uniform(2.449,5.641) if brise else 9.327
            colonne(o,c,t,.661,h,r.choice(CHAINE),brise,12)
            if not brise:
                t0=t+Y*h
                couronne(o,t0,.973,.446,BAZAN,GRÈS,12)
                couronne(o,t0+Y*.543,1.094,.189,MEULE,GRÈS,12)
                v=t0+X*s*2.519
                o.poutre(t0,v,.119,BRONZE,LAITON,.121)
                flamme(o,v-X*s*.851,X,Z,1.817,4.926,ECUS[(j+1)%3],OR_FANE,.183)
                if j%3==0:
                    brasier(g,o,c,t0+Y*.638,1.141,s<0)
                else:
                    lierre(d,t0-X*s*.679,Z*s,-X*s,r,r.uniform(2.14,6.17),1.466,PENTES)
            lanterne_des_cours(g,o,d,t-X*s*.554+Y*2.971,Z*s,j,1.167,s<0,j%2==1)
            if j<5:
                garnir(g,t-Z*4.716,Z*s,3+j%4,.89)
        for j in (0,1,2):
            t=p(1260.+s*15.391,3581.91-j*16.721)
            if s<0 and j==2: t=p(1242.766,3556.327)
            planter(g,(j+2)%6,t,1.321*j,1.106,1+j%2)
            garnir(g,t+Z*2.932,X,8+j,.989)
        for j in range(4):
            q=p(1263.21+1.273*j+s*9.613,3511.317-j*8.112)
            if s>0 and not j: q+=Z*4.181
            garnir(g,q,Z*s,j%3,1.336,j%2==0)
            if j%2: planter(g,3 if s>0 else 2,q+X*s*3.619,j*.32,.967,4)
        t=p(1228.+s*6.86,3551.)
        for k in range(1 if s>0 else 3):
            planter(g,(k+4)%6,t+Z*k*7.23,k*1.41,.941,3)
            garnir(g,t+Z*(3.74+k*7.23),Z*s,12,.87)


def jardin(g,o,d,c,eau,r):
    # L'aile ouest alterne berceaux couverts et ruines. Le jardin
    # de l'est privilégie une lisière basse devant le passage effondré.
    p=point(1198.,COUR,3503.)
    carillon(g,o,d,c,p-Z*9.416,X,r)
    assiette(o,d,p-Z*12.817,p+Z*8.639,14.18,r,False)
    for s in (-1,1):
        q=p+X*s*11.872
        for j in range(4):
            a=q+Z*(-3.187+j*6.611)
            gauche=s<0
            haut=8.621 if gauche else r.uniform(1.717,5.722)
            colonne(o,c,a,.71,haut,LITS[2],not gauche,14,gauche)
            if gauche:
                voute(o,None,a-Z*3.289,Z,6.612,8.514,2.978,1.616,12.11,
                      LITS[3],13,.426)
                lierre(d,a+Y*12.087+X*.877,Z*s,X,r,8.28,5.334,PENTES,5)
            if j%2:
                garnir(g,a-X*s*1.537,Z*s,1,1.339,j==1)
            if j<3: garnir(g,a+Z*3.478,Z*s,7+j,.873)
        for j in range(6):
            q=p+X*s*17.82+Z*(j-2.1)*7.317
            planter(g,(j+1)%6,q,r.random(),1.247 if s>0 else 1.184,2)
    p=point(1312.,COUR,3549.)
    for j in range(3):
        q=p+Z*(j-1)*15.368
        vivier(g,o,d,c,eau,q,Z,r,j+2)
        for i in (-1,1):
            t=q+X*i*9.397
            garnir(g,t,Z*i,10,1.121)
            garnir(g,t+Z*2.331,Z*i,14,1.039)
            garnir(g,t-Z*2.331,Z*i,11,1.134)
            planter(g,(3+j)%6,t+X*i*3.52,r.uniform(.81,3.737),1.478,4)
            t=p+X*16.637*i+Z*(j-1)*11.184
            colonne(o,c,t,1.146,r.uniform(4.171,14.262),LITS[j],True,14,True)
            lanterne_des_cours(g,o,d,t-X*i*.837+Y*3.71,Z*i,j,1.671,j==1)
            for k in (-1,1):
                garnir(g,t+Z*k*2.016,Z*i,4+j,.793)
        for s in (-1,1):
            t=q+Z*s*4.381
            for i in (-1,1):
                garnir(g,t+X*i*3.211,X*s,3+j,1.329)
    for j in range(5):
        t=p-Z*34.+X*(j-1.6)*8.172
        planter(g,j,t,.973*j,r.uniform(1.124,1.563),3)
        garnir(g,t+Z*2.773,X,j%3,1.211,j%2==0)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550675)
    cle="miroirs"
    o,c=paire(g,cle,"JardinsDesEaux")
    d=g.lot(cle,"ProcheJardins")
    eau=g.lot(cle,"NappeCour")
    honneur(g,o,d,c,eau,r)
    jardin(g,o,d,c,eau,r)
    g.ajouter(cle,o,d,c,eau)
    g.finir(point(1261.,55.,3525.),83.,appuis=["futaie","plantations",BORDURES])
