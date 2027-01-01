"""Le collecteur du nord et les deux marches d'eau du 005.

Le tracé de la carte V1 arrive sur la dalle sud-est. La margelle aide à
lire la profondeur. La volée ouest puis la galerie en équerre conduisent
à la même salle sous un plafond ouvert au jour.
"""
from karluin_vieux import *
from karluin_verger import planter
from karluin_fete import garnir
from karluin_lichen import calade
from karluin_chute import jet
from karluin_lichen import VERT_MOUSSE,FOUGERES,vestige,nappe,lisiere,brassee
from karluin_citerne_plan import RUE,PALIER,QUAI,EAU,FOND,VOL,FONDATIONS,IMMERSION,cote


PERLE="b8e3c9"
ONDE="318886"
CIEL="6ad5d5"
SEL="95b996"
EMERAUDE="26736b"
MAREE="235863"
SOLEIL="e6bc7e"
BRAISE="efaf5a"
ANCIEN=("93866e","736974","63727a","65726a","667376","586567")
CLAIRS=("c9b993","bdaca1","d1b988","909189")
MINERAL=("334050","3b4250","4b5461","455560","534755","3d4d55")
DUCATS=("bf864e","c9936a","965842","e0b26e")


def pt(x,z,h=RUE):
    return point(*cote(x,z,h))


def plume(o,d,p,u,v,e,k):
    """Une écaille centrale en cuivre garnie d'une nervure filée."""
    a=p+Y*e
    b=p-Y*1.173*e
    t=p+v*.266*e
    for s in (-1,1):
        q=p+u*s*.612*e
        o.face([a,q,t] if s<0 else [t,q,a],EMERAUDE if s<0 else MAREE,ÉMAIL)
        o.face([b,q,t] if s>0 else [t,q,b],ONDE if s<0 else EMERAUDE,ÉMAIL)
        d.poutre(a,q,.044*e,SOLEIL,LAITON)
        d.poutre(q,b,.066*e,BRONZE,LAITON)
        for j in range(5):
            q0=t.lerp(b,(j+.16)/6.)+v*.031
            q1=q.lerp(b,(j+.59)/6.)+v*.063
            d.poutre(q0,q1,.029*e,SEL,LAITON)
    disque(o,t+v*e*.016,v,e*.129,e*.081,BRAISE if k%3 else CIEL,LAMPE,9)


def rose(o,d,p,u,r):
    v=u.cross(Y)
    disque(o,p,v,2.079,.337,MINERAL[3],BLOC,24)
    disque(o,p+v*.189,v,1.81,.171,ONDE,ÉMAIL,24)
    for r0,t in ((2.067,SOLEIL),(1.803,BRONZE),(.634,PERLE)):
        anneau(o,p+v*.285,u,Y,r0,.112,t,LAITON,24)
    for i in range(12):
        a=i*tau/12.
        t=u*sin(a)+Y*cos(a)
        b=u*cos(a)-Y*sin(a)
        q=p+t*1.209+v*.324
        o.face([q+t*.531,q+b*.298,q-t*.532,q-b*.298],DUCATS[i%4],LAITON)
        d.fut(q,q+v*.138,.161,.081,PERLE if i%2 else BRAISE,LAMPE,9)
    rosace(d,p+v*.391,u,Y,.566,SOLEIL,LAITON,9,PERLE)


def borne(g,o,d,c,p,u,k,e=1.,allumee=False):
    v=u.cross(Y)
    colonne(o,c,p,.413*e,1.61*e,ANCIEN[k%6],n=10)
    p=p+Y*1.616*e
    couronne(o,p,.584*e,.137*e,BRONZE,LAITON,12)
    disque(o,p+Y*.42*e,Y,.324*e,.826*e,MAREE,CUIVRE,10)
    o.boule(p+Y*.617*e,(.436*e,.514*e,.431*e),PERLE if k%2 else BRAISE,LAMPE,12,7)
    for j in range(5):
        a=radial(j*tau/5.)
        q=p+a*.439*e
        o.poutre(q,q+Y*1.143*e-a*.107*e,.063*e,BRONZE,LAITON)
    o.fut(p+Y*1.123*e,p+Y*1.443*e,.558*e,.091*e,ONDE,CUIVRE,10)
    anneau(d,p+Y*1.524*e,u,Y,.149*e,.038*e,OR_FANE,LAITON,12)
    if allumee: g.eclairer(p+Y*.68*e,PERLE if k%2 else BRAISE,8.514*e,2.43)


def balcon(g,o,d,c,r):
    # La route 7 arrive d'est en ouest sur cette dalle. Au-delà du
    # garde-corps, le puits de lumière est libre jusqu'au quai inférieur.
    tablier(o,d,c,pt(3.3,2.8875),X,13.4,9.225,r,ANCIEN)
    for a,b in [((-3.4,7.5),(-3.4,-7.49)),((-10.,7.5),(-10.,-7.5)),
                 ((-10.,-7.5),(10.,-7.5)),((10.,-7.5),(10.,-1.725)),
                 ((10.,-1.725),(-3.4,-1.725))]:
        t,q=pt(*a),pt(*b)
        o.poutre(t,q,.226,ANCIEN[3],BLOC,.249)
        rambarde(o,c,t+Y*.079,q+Y*.079,1.62,BRONZE,1.158)
    for j,(x,z) in enumerate([(-10.278,7.514),(-3.172,7.514),(-3.27,-1.796),
                               (10.286,-1.87),(10.273,-7.771),(-10.329,-7.671)]):
        borne(g,o,d,c,pt(x,z),X,j,1.194,j%2==0)
    # Dresser les maçonneries à partir du palier et conserver toute
    # la hauteur du passage du quai en dessous.
    for i,(x,z,u,l,h) in enumerate([(-10.372,0.,Z,15.87,6.661),
                                    (3.3,-7.863,X,13.4,6.66),(10.363,-4.619,Z,5.816,6.66),
                                    (-6.7,7.865,X,6.6,6.66)]):
        p=pt(x,z,PALIER)
        chassis(o,d,c,p,u,l,h,.73,r)
        if i==0:
            for j in range(5):
                t=p+Z*(j-2.)*2.997+X*.439+Y*3.59
                plume(o,d,t,-Z,X,1.57,j)
    o.bloc(pt(3.3,-1.883,RUE-.911),(13.967,.713,.521),MINERAL[3],GRÈS)
    for j in range(5):
        t=pt(3.3+(j-2)*2.534,-2.131,RUE-1.139)
        plume(o,d,t,-X,-Z,1.07,j)
    # La première volée reste découverte. La cloison sur son côté
    # extérieur descend sous la mezzanine, à distance de la marche.
    escalier_pierre(o,d,c,VOL,ANCIEN,r,bord=.367)
    a,b=point(*VOL[0].debut),point(*VOL[0].fin)
    for j in range(3):
        q=a.lerp(b,(j+.5)/3.)
        t=q-X*3.124
        lanterne_des_cours(g,o,d,t-X*.129+Y*2.871,-Z,j,1.192,j%2!=0)
        t=q+X*3.314
        o.poutre(t,t+Y*(RUE-q.y+.043),.281,ANCIEN[3],GRÈS,.331)


def descente(g,o,d,c,r):
    p=pt(-6.7,-13.35,PALIER)
    tablier(o,d,c,p,X,6.6,11.7,r,ANCIEN)
    # Les salles sont bordées de deux lignes de métal oxydé visibles
    # à l'œil et sur les contremarches à chaque changement de sens.
    bloc(o,c,p+Y*5.511,(6.74,.719,11.77),MINERAL[2],BLOC)
    chassis(o,d,c,pt(-10.347,-13.35,PALIER),Z,11.78,6.002,.718,r)
    chassis(o,d,c,pt(-3.061,-10.141,PALIER),Z,5.282,5.911,.682,r)
    # Mur du fond sur les deux volées, puis ouverture au sud du quai.
    chassis(o,d,c,pt(10.49,-19.571,QUAI),X,41.24,14.611,.789,r)
    rose(o,d,pt(-6.7,-19.119,PALIER+2.581),X,r)
    for s in (-1,1):
        t=pt(-6.7+2.712*s,-18.611,PALIER)
        borne(g,o,d,c,t,X,s+1,1.132,True)
    bloc(o,c,pt(-6.729,-7.489,PALIER+5.726),(7.186,1.879,.811),MINERAL[0],BLOC)
    voute(o,None,pt(-6.7,-7.689,PALIER),X,6.51,2.742,2.161,.847,5.317,MINERAL[4],15,.393)
    baladeuse(g,o,d,pt(-6.7,-11.41,PALIER+3.47),X,1.389,PERLE,1.812,8.603,3.717)
    # Une baie inversée à l'aplomb du départ. Le mur de rive s'arrête
    # à x=18,5 pour donner sur les deux files de colonnes de la citerne.
    escalier_pierre(o,d,c,FONDATIONS,MINERAL,r,bord=.391)
    a,b=point(*FONDATIONS[0].debut),point(*FONDATIONS[0].fin)
    for t in (o,c): t.poutre(a+Y*5.61,b+Y*5.61,.82,MINERAL[1],BLOC,6.503)
    chassis(o,d,c,pt(7.637,-12.466,QUAI),X,21.914,14.273,.728,r)
    for i in range(7):
        t=a.lerp(b,(i+.5)/7)
        voute(o,None,t,Z,6.299,2.496,1.946,.725,5.327,ANCIEN[(i+2)%6],13,.356)
        for s in (-1,1):
            q=t+Z*s*2.931
            colonne(o,None,q,.276,2.541,ANCIEN[i%6],n=10)
            if (i+s)%3==0:
                lanterne_des_cours(g,o,d,q-Z*s*.133+Y*2.19,-X*s,i,.968,i%2)
    p=pt(23.1,-16.,QUAI)
    tablier(o,d,c,p,X,15.8,6.4,r)
    bloc(o,c,p+Y*11.872,(15.8,1.317,6.417),MINERAL[4],BLOC)
    chassis(o,d,c,pt(31.341,-15.771,QUAI),Z,6.94,12.137,.717,r)
    bloc(o,c,pt(15.28,-16.,QUAI+8.776),(.514,7.224,6.539),MINERAL[3],BLOC)
    bloc(o,c,pt(17.271,-12.471,QUAI+5.773),(3.96,11.667,.748),MINERAL[2],BLOC)
    voute(o,None,pt(24.67,-12.438,QUAI),X,12.134,5.763,4.478,1.062,11.847,MINERAL[5],16,.459)
    for s in (-1,1):
        t=pt(24.67+s*5.812,-12.218,QUAI)
        colonne(o,c,t,.678,5.987,ANCIEN[2],n=14)
        lanterne_des_cours(g,o,d,t+Z*.681+Y*3.183,X,2+s,1.512,s<0)
    for i in range(4):
        t=pt(19.88+i*3.223,-19.066,QUAI+6.164)
        plume(o,d,t,X,Z,1.973,i)


def enveloppe(o,d,c,r):
    # Le plafond masque la sous-face du terrain jusqu'au joint du puits.
    # Les quatre bandes laissent exactement les 20 × 15 m du relief.
    for x,z,w,e in [(0.,19.644,62.,24.288),(-20.5,-2.678,21.,20.356),
                     (20.5,-2.678,21.,20.356),(3.3,-10.178,13.4,5.356)]:
        bloc(o,c,pt(x,z,28.733),(w,2.369,e),MINERAL[3],BLOC)
    for x,z,u,l,h in [(-31.37,9.918,Z,43.939,12.284),(31.37,9.918,Z,43.939,12.284),
                      (0.,31.94,X,62.12,12.147),(-20.5,-12.456,X,21.21,12.187),
                      (-6.7,-12.453,X,6.6,8.614)]:
        chassis(o,d,c,pt(x,z,QUAI),u,l,h,.881,r)
    # Couloir et bassin au même repère. Garder un fond peu profond
    # au-delà du dernier nez de marche et une berge sur les trois côtés.
    for x,z,w,e in [(0.,-8.9,62.,7.8),(0.,26.296,62.,10.592),
                    (-26.,8.,10.,26.),(26.,8.,10.,26.)]:
        q=pt(x,z,QUAI)
        bloc(o,c,q-Y*.328,(w,.656,e),MINERAL[1],BLOC,X,0.)
        coutures(d,q,X,w,e,MINERAL,r,pas=2.419)
    fond=pt(0.,8.,FOND)
    bloc(o,c,fond-Y*.328,(42.,.656,26.),ONDE,BLOC,X,0.)
    coutures(d,fond,X,42.,26.,ANCIEN,r,pas=2.611)
    for i in range(-9,10):
        for j in range(-5,6):
            p=fond+X*i*2.166+Z*j*2.241+Y*.037
            if (i+j)%3 and r.random()>.322: continue
            t=radial(r.random()*tau)
            k=t.cross(Y)
            d.face([p-t*.433,p-k*.223,p+t*.451,p+k*.223],r.choice((ONDE,EMERAUDE,PERLE)),ÉMAIL)
    escalier_pierre(o,d,c,IMMERSION,ANCIEN,r,rives=(),bord=.231)
    for x,z,u,l in [(-11.513,-5.,X,18.922),(11.513,-5.,X,18.922),
                    (0.,21.,-X,41.872),(21.,8.,Z,26.),(-21.,8.,-Z,26.)]:
        p=pt(x,z,QUAI)
        t,q=p-u*l*.5,p+u*l*.5
        bloc(o,c,p+Y*.087,(l,.343,.509),MINERAL[3],GRÈS,u,.025)
        rambarde(o,c,t+Y*.233,q+Y*.233,2.411,BRONZE,.714)
        n=max(1,round(l/2.1))
        for j in range(n):
            a=t.lerp(q,(j+.5)/n)
            moellon(d,a+Y*.257,l/n-.043,.104,.562,u,r.choice(CLAIRS),.039,j)
    for s in (-1,1):
        for j in (0,1,2):
            q=pt(s*30.849,1.688+j*10.016,QUAI+5.04)
            rose(o,d,q,Z*s,r)
            for i in (-1,1): plume(o,d,q+Z*i*3.166,Z*s,-X*s,2.337,i)
    for j in range(7):
        q=pt(8.*(j-3),31.431,QUAI)
        for k in (-1,1):
            t=q+X*k*1.479
            baie(o,t+Y*2.561,-X,2.171,5.826,ETAIN,MAREE,ÉMAIL,.106,12)
            plume(o,d,t+Y*5.037-Z*.177,-X,-Z,1.716,k+j)
            q0=t-Z*.173+Y*1.846
            disque(o,q0,Z,.147,.289,PERLE,LAMPE,8)
        lierre(d,q+Y*10.891-Z*.577,-X,-Z,r,4.173,6.517,VERT_MOUSSE)
    # Le plafond de la travée du palier est plus bas que ceux de la
    # galerie. La rive verticale bouche le jour sous l'escalier.
    bloc(o,c,pt(-10.28,-9.873,25.701),(.574,5.824,5.148),MINERAL[3],BLOC)
    bloc(o,c,pt(-3.188,-9.873,25.701),(.381,5.824,5.148),MINERAL[3],BLOC)


def piles(g,o,d,c,r):
    for i in range(6):
        x=-20.+i*8.
        for j in range(4):
            z=-2.+8.*j
            t=pt(x,z,FOND if j<3 else QUAI)
            entete=23.18
            h=entete-t.y
            colonne(o,c,t,.803,h,r.choice(ANCIEN),False,12,True)
            for y,ray,ton in [(.79,1.242,ONDE),(1.366,1.071,BRONZE),
                              (h-1.144,.91,ONDE),(h-.773,1.094,BRONZE),(h,1.216,SEL)]:
                couronne(o,t+Y*y,ray,.187,ton,CUIVRE,14)
            q=t+Y*h
            assise(o,q+Y*.182,(2.267,.484,2.274),CLAIRS[j],GRÈS,X,.121)
            if j<3:
                for rayon in (1.271,1.452):
                    anneau(d,pt(x,z,EAU+.006),X,Z,rayon,.009,PERLE,ÉMAIL,26)
            if i<5 and (j!=0 or i not in (2,3)):
                # Les deux arcades les plus proches du puits laissent
                # passer la première volée. Aucune voûte dans sa pente.
                if i!=1 or j>0:
                    voute(o,None,q+X*4.-Y*6.912,X,7.991,7.012,3.546,1.537,11.413,
                          MINERAL[(i+j)%6],16,.371)
            if j<3 and (j!=0 or i not in (2,3)):
                voute(o,None,q+Z*4.-Y*6.912,Z,7.991,7.012,3.546,1.504,11.413,
                      ANCIEN[(i+j)%6],16,.396)
            for s in (-1,1):
                q0=t+Y*4.391+Z*s*.811
                plume(o,d,q0,X*s,Z*s,1.315,j+i)
                if (i+j+s)%4==0:
                    lierre(d,q+Z*s*1.122+Y*.381,X*s,Z*s,r,r.uniform(2.717,5.361),1.977,VERT_MOUSSE,3)
            if j in (0,3) or i in (0,5):
                v=Z if j==3 else -Z if not j else X if i==5 else -X
                q=t+v*.762+Y*2.772
                lanterne_des_cours(g,o,d,q,Y.cross(v),j,1.247,(i+j)%2==1)
            if j in (1,2) and i not in (0,5):
                q=t+Y*1.298
                anneau(d,q,X,Z,1.162,.054,CIEL,LAMPE,16)
                if (j+i)%2: g.eclairer(q+X*1.618,CIEL,8.572,2.4)
    for x in (-24.,-16.,-8.,0.,8.,16.,24.):
        q=pt(x,26.414,22.941)
        baladeuse(g,o,d,q,X,1.594,BRAISE if int(x/8.)%2 else PERLE,4.641,11.413,4.711)
        t=q-Z*1.114+Y*2.811
        o.bloc(t,(8.03,.921,.931),ECORCE,BOIS)
        for s in (-1,1):
            o.poutre(t+X*s*3.987-Y*1.117,t+X*s*3.987+Y*1.911,.413,ETAIN,BLOC)
            d.poutre(t+X*s*2.661,t+X*s*3.917-Y*.963,.259,BRONZE,LAITON)
    for s in (-1,1):
        for j in range(3):
            q=pt(s*25.951,8.*j+2.,21.191)
            baladeuse(g,o,d,q,Z,1.934,PERLE if j==1 else BRAISE,6.388,12.24,5.16)
    for x in (-17.,-11.,-2.,7.,14.):
        q=pt(x,-9.331,18.437)
        g.eclairer(q,CIEL if x<12. else BRAISE,12.161,2.796)


def vasque(g,o,d,c,eau,r):
    # Le bronze est opaque. Il est donc connu du reflet de la nappe
    # et des rubans de chute. L'eau n'a pas à se refléter elle-même.
    q=pt(0.,15.3,FOND)
    disque(c,q+Y*1.737,Y,3.349,4.145,PIERRE,PLEIN,24)
    for h,w,h1,w1,t,m in [(.0,3.687,.932,3.11,ANCIEN[3],BLOC),
                          (.911,3.18,1.076,3.183,BRONZE,LAITON),
                          (1.074,2.739,1.681,2.041,MINERAL[3],GRÈS),
                          (1.68,1.74,2.471,1.282,SEL,CUIVRE),
                          (2.47,1.347,2.814,2.481,MAREE,CUIVRE),
                          (2.799,2.5,3.734,3.479,ONDE,CUIVRE),
                          (3.746,3.481,3.917,3.636,SOLEIL,LAITON),
                          (3.818,1.622,5.646,.951,EMERAUDE,CUIVRE),
                          (5.633,.753,6.253,1.941,ONDE,CUIVRE),
                          (6.241,1.946,6.437,2.127,SOLEIL,LAITON)]:
        o.fut(q+Y*h,q+Y*h1,w,w1,t,m,32)
    for h,w in ((.832,3.339),(1.631,2.116),(2.464,1.359),(3.689,3.523),(5.642,1.089)):
        anneau(o,q+Y*h,X,Z,w,.091,SOLEIL,LAITON,32)
    for j in range(20):
        v=radial(j*tau/20.)
        u=Y.cross(v)
        t=q+Y*3.743+v*3.572
        plume(o,d,t-Y*.564,u,v,.716,j)
        if j%2: continue
        a=t+Y*.151+v*.083
        disque(o,a-v*.157,v,.193,.986,BRONZE,LAITON,12)
        a+=v*.337
        disque(o,a,v,.176,.061,MAREE,ÉMAIL,12)
        jet(eau,a,point(a.x,EAU,a.z),v,.758)
        p=point(a.x,EAU,a.z)+v*1.646
        for w in (.267,.41,.517):
            anneau(d,p+Y*.018,X,Z,w,.021,PERLE,ÉMAIL,13)
        if j%4==0:
            t=q+Y*6.427+v*2.081
            jet(eau,t,point(t.x,FOND+3.891,t.z),v,.526)
            d.boule(t-v*.119,(.193,.383,.169),PERLE,LAMPE,9,6)
    q+=Y*6.415
    o.boule(q+Y*.642,(.77,1.063,.773),PERLE,LAMPE,18,12)
    for i in range(3):
        v=radial(i*tau/3)
        anneau(o,q+Y*.647,v,Y,1.341,.091,SOLEIL,LAITON,24)
        g.eclairer(q+v*1.171+Y*1.037,PERLE,14.121,4.141)
    g.source(q-Y*6.021,12.41,-15.117)


def cour(g,o,d,f,c,r):
    # L'ancien canal se lit dans le lit de pierres sur la corniche
    # nord. La voie venant du sud-est conserve toute sa largeur.
    for j in range(7):
        x=(j-3)*9.937
        t=pt(x,-28.217)
        h=15.447 if j!=6 else 7.649
        colonne(o,c,t,1.374,h,ANCIEN[j%6],j==6,13,j%2==0)
        q=t+Y*h
        if j<=5:
            assise(o,q,(3.738,.893,3.747),CLAIRS[j%4],GRÈS,X,.091)
            plume(o,d,q-Y*4.138+Z*1.263,X,Z,1.961,j)
            lanterne_des_cours(g,o,d,t+Z*1.144+Y*3.46,X,j,1.613,True,j%2==0)
            lierre(d,q+Z*1.748,X,Z,r,r.uniform(4.737,10.687),3.347,VERT_MOUSSE)
        else:
            brassee(f,q,2.446,FOUGERES,r,.781,19)
        if j>=5: continue
        q=t+X*4.9685
        voute(o,c,q,X,9.937,15.417,4.267,2.983,21.547,MINERAL[3],19,.81)
        h=q+Y*21.757
        bloc(o,c,h,(9.937,.782,4.727),ANCIEN[j],BLOC,X,.051)
        for s in (-1,1):
            t=h+Z*s*2.157
            o.bloc(t+Y*.261,(9.937,.273,.674),CLAIRS[j%4],GRÈS)
            merlons(o,None,t+Y*.314,X,9.947,1.757,.813,MINERAL[1],5,r=r,pertes=.168)
            lierre(d,t+Z*s*.362+Y*.151,X*s,Z*s,r,r.uniform(2.211,6.637),8.298,VERT_MOUSSE,7)
        if j in (0,4):
            q=h+Y*.594
            colonne(o,None,q,.892,4.211,ETAIN,n=12)
            roue(o,q+Y*6.,X,Y,2.068,9,16)
    for x,z,u,profil in [(-27.,-26.,Z,[8,10,9,5,4,0,0,1,2,4,6,6]),
                         (-25.,14.,Z,[2,4,6,5,7,9]),(-23.,31.,X,[8,5,4,3,1]),
                         (32.,-11.,Z,[5,6,6,1,0,0,0,4,7,9,10]),
                         (16.,32.,-X,[5,4,10,12,11,7,4,2,1])]:
        vestige(o,d,f,c,pt(x,z),u,profil,2.337,r,pas=2.372,haut=1.147)
    for k in (-1,1):
        for j in range(3):
            t=pt(k*14.782,j*10.31-11.481)
            if k>0 and j==2: continue
            colonne(o,c,t,.917,8.654,ANCIEN[j],False,14)
            borne(g,o,d,None,t+Y*8.554,Z*k,j,1.389,j==0)
            for s in (-1,1):
                q=t+Z*s*.99
                brassee(f,q+Y*.183,1.393,FOUGERES,r,.584,16)
                lierre(d,q+Y*8.687,X*s,Z*s,r,5.11,2.537,VERT_MOUSSE,4)
            if j<2 and (j!=1 or k<0):
                voute(o,c,t+Z*5.155,Z,10.31,8.424,4.48,1.967,13.644,MINERAL[1],15,.72)
    # Trois arches élancées au-dessus du regard. Une roue de cuivre
    # est fixée sur le côté sud de l'arche conservée.
    t=pt(0.,-11.481)
    voute(o,c,t,X,29.564,8.396,10.384,2.37,20.216,ANCIEN[2],21,.984)
    o.bloc(t+Y*20.287,(31.817,.941,3.317),CLAIRS[0],BLOC)
    for k in (-1,1):
        a=t+X*k*13.689+Y*14.611
        for j in range(4):
            q=a-X*k*(j*2.741)
            h=6.911-j*.946
            o.bloc(q+Y*5.66-Y*h*.5,(1.298,h,2.968),MINERAL[j],BLOC)
            lierre(d,q+Y*5.948+Z*1.451,X,Z,r,h,1.51,VERT_MOUSSE)
            o.bloc(q+Y*6.077,(1.927,1.218,3.281),ANCIEN[j],BLOC)
    q=t+Y*18.097+Z*1.646
    disque(o,q-Z*.713,Z,.593,2.617,FER_NOIR,FER,16)
    roue(o,q,X,Y,3.259,14,24,True)
    for i in (-1,1):
        q0=q+X*3.149*i
        chaine(d,q0,q0-Y*8.613,.144)
        baladeuse(g,o,d,q0-Y*9.714,X,2.167,PERLE,1.132,12.841,3.11)
    for k in range(5):
        a=pt((k-2)*5.181,23.413)
        borne(g,o,d,c,a,X,k,1.384,k%3==0)
        if k<4:
            t=a+X*2.591
            couronne(o,t+Y*.199,.963,.497,ANCIEN[k],BLOC)
            couronne(c,t+Y*.199,.963,.497,PIERRE,PLEIN)
            brassee(f,t+Y*.723,1.12,FOUGERES,r,.643,17)


def jardins(g,o,d,f,c,relief):
    """Le vent rabat les petits jardins derrière les murs de l'ancien canal."""
    r=Random(5655168)
    calade(o,d,pt(.0,14.883)-Y*.011,X,32.7,14.627,r,pas=1.899,tons=ANCIEN)
    calade(o,d,pt(21.,-1.08)-Y*.011,Z,32.18,7.916,r,pas=1.837,tons=ANCIEN)
    calade(o,d,pt(-17.15,-3.313)-Y*.011,Z,35.481,9.198,r,pas=2.284,tons=ANCIEN)
    calade(o,d,pt(1.,-20.183)-Y*.011,X,34.672,7.773,r,pas=2.381,tons=ANCIEN)
    # Trois girouettes ajourées se reflètent dans le dessin du parvis.
    for j in range(3):
        q=pt((j-1)*9.44,15.419)+Y*.037
        for e,col in ((3.813,BRONZE),(3.531,CALCAIRE),(2.971,ETAIN),(1.54,EMERAUDE)):
            anneau(o,q,X,Z,e,.023,col,LAITON,60)
        for i in range(16):
            u=radial(i*tau/16.)
            v=u.cross(Y)
            t=q+u*3.189
            pale(d,t,u,-v,.452,.152,BRONZE,GRÈS)
            a=q+u*1.584
            t=q+u*2.844
            o.face([a,t+v*.407,q+u*2.51,t-v*.407],ANCIEN[(i+j)%6],GRÈS)
        roseau=q+Y*.006
        for i in range(9):
            u=radial(i*tau/9.)
            v=u.cross(Y)
            d.face([roseau,roseau+u*.779+v*.145,roseau+u*1.424,roseau+u*.779-v*.145],
                   EMERAUDE if i%2 else MARBRE,ÉMAIL)
    # La route 7 est à z voisin de 0,68 x. Éviter la vue de son dernier coude.
    for i,(x,z) in enumerate([(18.72,-15.73),(26.87,-19.8),(-30.718,3.978),(-19.1,19.86),
                              (26.14,25.565),(-31.71,21.),(-22.,-32.51),(3.71,-33.112),
                              (-36.,9.),(13.137,27.56),(-12.82,28.17),(28.229,3.8)]):
        p=pt(x,z)
        planter(g,(i*5)%6,p,r.uniform(-pi,pi),r.uniform(.927,1.211),i%5)
        for j in range(4):
            q=p+radial(j*2.401+i)*2.396
            brassee(f,q+Y*.147,1.111,FOUGERES,r,.51,12,True)
            gerbe(d,q,r,1.771,True,FOUGERES,11)
    for i in range(71):
        a=tau*i/71.
        if .427<a<.812: continue
        p=pt(.0,.0)+radial(a)*r.uniform(42.7,69.8)
        p.y=relief.hauteur(p.x,p.z)
        if i%6==0:
            colonne(o,c,p-Y*.455,.847,r.uniform(4.3,9.74),ANCIEN[i%6],True,n=11)
        elif i%3==0: planter(g,i%5,p,a,r.uniform(.79,1.527))
        else:
            for j in range(3):
                q=p+radial(a+1.516)*((j-1)*2.631)
                q.y=relief.hauteur(q.x,q.z)
                brassee(f,q+Y*.24,1.913,VERT_MOUSSE,r,.61,12,True)
    # Départs des rigoles, mobilier des fontainiers et porte d'aval.
    for i,(x,z,a) in enumerate([(-17.733,10.,0.),(26.575,-3.,-pi/2),(2.806,34.98,pi),
                                (-13.207,-17.463,pi),(27.157,10.36,pi/2)]):
        p=pt(x,z)
        u=radial(a)
        garnir(g,p,u,(7,8,1,7,9)[i],.979,True)
        for s in (-1,1):
            t=p+u*2.642*s
            garnir(g,t,u,11+(i+s)%4,.931)
    # Un tympan presque démonté sur la porte sud-est.
    v=radial(.58)
    u=Y.cross(v)
    q=pt(36.,24.75)
    for i in (-1,1):
        p=q+u*i*5.71
        colonne(o,c,p,1.415,9.747,ANCIEN[4+i],False,14,True)
        p0=p+Y*9.728
        assise(o,p0,(3.393,.686,3.639),PÂLE,GRÈS,u,.098)
        for j in (-1,1):
            t=p+v*j*1.451
            lanterne_des_cours(g,o,d,t+Y*4.238,u*j,i+2,1.273,True,j==i)
            lierre(d,p0+v*j*1.766,u*j,v*j,r,5.167,3.097,VERT_MOUSSE,7)
    cintre(o,q+Y*9.741,u,v,5.178,6.627,.927,2.833,MINERAL[3],22,claveaux=True,cle=.369)
    for s in (-1,1):
        t=q+Y*16.769+v*s*1.726
        disque(o,t,v,.893,.314,EMERAUDE,ÉMAIL,16)
        roue(o,t+v*s*.193,u*s,Y,1.12,8)
    borne(g,o,d,None,q+Y*17.461,u,2,1.31,True)


def prises(g,o,d,r):
    # Depuis la rive basse, voir la tuyauterie de réglage sous l'escalier.
    for j,x in enumerate((-26.117,-18.217,-12.764,-1.167,6.749,14.616)):
        q=pt(x,-11.974,QUAI)
        h=5.781+1.889*((j+1)%3)
        for i in (-1,1):
            t=q+X*.679*i+Z*.557
            o.fut(t,t+Y*h,.176,.198,ETAIN,LAITON,9)
            for y in (.624,1.919,h-.367):
                disque(d,t+Y*y,Y,.256,.167,BRONZE,LAITON,11)
        t=q+Z*.557+Y*h
        disque(o,t,X,.197,1.619,ETAIN,LAITON,9)
        disque(o,q+Y*1.919+Z*.547,X,.177,1.578,BRONZE,LAITON,11)
        roue(d,q+Y*1.919+Z*.857,X,Y,.782,8,13)
        disque(o,q+Y*1.919+Z*.696,Z,.133,.583,FER_NOIR,FER,10)
        o.bloc(q+Y*(h+.481)+Z*.337,(2.415,.247,.994),PONCE,GRÈS)
        plume(o,d,q+Y*(h-.927)+Z*.15,X,Z,.661,j)
        if j%2==1:
            t=q+X*1.616+Y*2.771+Z*.637
            lanterne(o,t,X,1.116,PERLE)
            o.poutre(t,t-Z*.682,.087,BRONZE,LAITON)
            g.eclairer(t+Z*.748,PERLE,8.231,2.117)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550701)
    cle="pluvium"
    o,c=paire(g,cle,"Aqueduc")
    d=g.lot(cle,"ProcheAqueduc")
    f=g.lot(cle,"CanopGres")
    cour(g,o,d,f,c,r)
    jardins(g,o,d,f,c,lecture(racine))
    balcon(g,o,d,c,r)
    g.ajouter(cle,o,d,f,c)
    cle="regards"
    o,c=paire(g,cle,"Citerne")
    d=g.lot(cle,"ProcheGarde")
    descente(g,o,d,c,r)
    enveloppe(o,d,c,r)
    prises(g,o,d,r)
    g.ajouter(cle,o,d,c)
    cle="piscine"
    o,c=paire(g,cle,"PiliersBassins")
    d=g.lot(cle,"ProchePluies")
    eau=g.lot(cle,"NappeCiterne")
    pale(eau,pt(0.,8.,EAU),X,-Z,42.,26.,"539896",vent=1.)
    piles(g,o,d,c,r)
    vasque(g,o,d,c,eau,r)
    g.ajouter(cle,o,d,c,eau)
    g.finir(pt(0.,.0,28.),49.,enterrés=["regards","piscine"],appuis=["futaie","plantations","bordures"])
