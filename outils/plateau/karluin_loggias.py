"""Des façades ouvertes sous les loggias du centre, réemployées au marché.

Le repère d'une travée est au nu de la façade. Le pied du mur arrière est
à z négatif. Le trottoir et la rue sont à z positif. Les appuis reprennent
ce même repère. Pas de passage fictif derrière la porte de l'atelier.
"""
from math import atan2
from karluin_dais import *
from karluin_verger import planter

MURS_CENTRE="arcades"
VUES_CENTRE="parements"
GRENIERS=("735757","81555a","45616c","5b5c77","555773","58536a","6e6667")
CŒUR=("214e5b","2d4863","974731","913139","39445a","635535","293e48")
TOITURES=("31695e","284558","714237","3b5667","77353b","61565c","605569")
LOGES=("f1a94d","ec9639","cf6432","ffbb5b","cf7d2f","efa65c","c46538")
FAUX_JOUR=("786967","665360","775c4a","575064","6c5252")
CHAPITEAU="9f9391"
LARG=10.
PROF=10.
PASSAGE=4.541


def tourelle(o,d,c,p,u,v,k,r):
    t=p+v*.49
    w=3.128
    h=2.141+1.462*(k%3)
    col=GRES_ANTIQUE[k%6]
    assise(o,t+Y*.273,(w*2.39,.623,w*2.39),NUIT,BLOC,u,.115)
    d.bloc(t+Y*.651,(w*2.249,.217,w*2.249),LUNE,GRÈS,equerre(u))
    o.fut(t+Y*.74,t+Y*(.741+h),w,w,NUIT,BLOC,12)
    disque(c,t+Y*(h+.743)*.5,Y,w,h+.795,PIERRE,PLEIN,12)
    for i in range(12):
        b=radial(tau*(i+.5)/12.)
        a=Y.cross(b)
        q=t+b*(w*.966)+Y*1.028
        e=r.choice(AMBRE if i%4!=3 else FAUX_JOUR)
        fenetre(o,q,a,.864,h-.433,CHAPITEAU,e,LAMPE if e in AMBRE else VITRE,.033,6)
        o.bloc(q+a*.746+Y*(h-.52)*.5,(.229,h-.241,.243),col,BLOC,equerre(a))
        if i%2: o.bloc(q-Y*.041,(1.39,.137,.276),LUNE,GRÈS,equerre(a))
    a=t+Y*(.741+h)
    for y,h,ray,teinte in ((.043,.255,w+.256,PIERRE),(.263,.339,w+.187,NUIT),(.509,.183,w+.341,LUNE)):
        disque(o,a+Y*y,Y,ray,h,teinte,GRÈS,24)
    coupole(o,a+Y*.553,w+.214,2.788+1.167*(k%2),TOITURES[k%7],24,7,BOUTON)
    q=a+Y*(3.347+1.167*(k%2))
    o.fut(q,q+Y*1.864,.134,.019,BRONZE,LAITON,10)
    disque(d,q,Y,.376,.217,BRONZE,LAITON,12)
    o.boule(q+Y*.477,(.17,.23,.17),BOUTON,LAITON,9,5)


def balconniere(o,d,c,r,p,u,v,w,k):
    b=p+v*.731
    bloc(o,c,b,(w,.283,1.617),CHAPITEAU,GRÈS,u,.033)
    q=b+Y*.159+v*.773
    balcon(o,c,q,u,w,1.103,.038,CŒUR[k%7],FER,LUNE)
    for s in (-1,1):
        a=q+u*(w*.5-.027)*s
        balcon(o,c,a-v*.762,v,1.491,1.11,.037,SCHISTE,FER,LUNE)
        console(o,a-Y*.271-v*1.49,u,v,1.351)
        t=a-v*.439+u*(-s*.409)
        pot(d,t,.268,.431,EMAILS[k%7],True,11)
        gerbe(d,t+Y*.381,r,1.177,True,JARDIN,11)
    t=q+Y*1.011+v*.071
    if k%2==0:
        rosier(o,d,t-u*(w*.247),u,r,CŒUR[k%7],w*.331)
        rosier(o,d,t+u*(w*.246),u,r,CŒUR[k%7],w*.331)
    else:
        flamme(o,t,u,v,1.339,1.993,TEINTES[k%6],PISTIL,.142)
    for s in (-1,1):
        a=p+u*(w*.316*s)
        o.poutre(a-Y*1.048,a+v*1.363-Y*.142,.189,CHAPITEAU,GRÈS,.273)
        o.bloc(a-Y*.301+v*.812,(.294,.317,1.452),CHAPITEAU,BLOC,equerre(u))


def pilastre(o,d,c,p,u,k,r):
    v=u.cross(Y)
    t=p+v*.011
    bloc(o,c,t+Y*2.563,(.804,5.137,.924),NUIT,BLOC,u,.083)
    for y,w,e,h,col in ((.16,1.164,1.386,.397,BASALTE),(.508,1.079,1.224,.416,PIERRE),(.786,.988,1.124,.144,LUNE),
                         (3.443,.956,1.161,.264,CHAPITEAU),(3.666,1.136,1.331,.181,LUNE)):
        assise(o,t+Y*y,(w,h,e),col,GRÈS,u,.045)
    colonne(o,c,t+Y*.789+v*.511,.201,2.676,PIERRE,False,12,True)
    if k%3!=1:
        applique(None,o,d,t+Y*3.621+v*.636,u,1.176,r.choice(AMBRE),.0)
    else:
        t+=Y*3.311+v*.744
        d.poutre(t,t+v*1.068,.076,NOYER,BOIS)
        flamme(o,t+v*.632,v,-u,.913,1.847,TEINTES[k%6],REFLET,.196)


def boutique(o,d,c,r,k):
    # Le couvrement se raccorde aux blocs antiques. Trois vitrines par
    # travée, avec panneau d'atelier, jardinières et lampe sur potence.
    a=ZERO-Z*PASSAGE
    teinte=GRENIERS[k%7]
    bois=PANNEAUX[k%6]
    bloc(o,c,a-Z*((PROF-PASSAGE)*.5)+Y*2.732,(9.985,5.498,PROF-PASSAGE),teinte,BLOC,X,.104)
    for y,h,col in ((.208,.514,SCHISTE),(.543,.201,PIERRE),(4.716,.226,NUIT)):
        o.bloc(a+Y*y,(9.974,h,.233),col,GRÈS)
    for j in range(3):
        q=a+X*(j-1)*3.211+Z*.13
        if j==[0,2,1,1,0][k%5]:
            vantail(o,q,X,1.957,2.937,bois,OR,12,True,True)
            for s in (-1,1):
                colonne(o,c,q+X*1.206*s,.141,2.977,PIERRE,False,10,True)
            fenetre(o,q+Y*2.914,X,2.222,.943,LUNE,r.choice(AMBRE),LAMPE,.049,9)
            o.bloc(q+Y*2.893,(2.779,.201,.491),CHAPITEAU,GRÈS)
            rosace(d,q+Y*3.238+Z*.237,X,Y,.296,ORGANDI,ÉMAIL,7,BRONZE)
            o.bloc(q+Y*.048+Z*.181,(2.417,.109,.668),PIERRE,GRÈS)
            c.bloc(q+Y*.043+Z*.181,(2.406,.113,.641),PIERRE)
        else:
            fenetre(o,q+Y*.811,X,2.264,2.636,PIERRE,LOGES[(j+k)%7],LAMPE,.093,9)
            for i in (-1,0,1):
                t=q+Y*1.781+X*i*.561+Z*.18
                d.bloc(t,(.058,1.897,.111),bois,BOIS)
            o.bloc(q+Y*1.879+Z*.206,(2.178,.082,.084),CŒUR[k%7],BOIS)
            d.bloc(q+Y*2.297+Z*.206,(2.186,.042,.062),bois,BOIS)
            if (j+k)%2==0: rosier(o,d,q+Y*.593+Z*.29,X,r,NOYER,2.319)
            else:
                o.bloc(q+Y*.782+Z*.147,(2.551,.15,.457),LUNE,GRÈS)
                for i in (-1,0,1):
                    t=q+Z*.276+X*i*.761+Y*.854
                    pot(d,t,.158,.241,r.choice(POTERIE),True,9)
                    gerbe(d,t+Y*.176,r,.462,True,NIDS,6)
    for s in (-1,1):
        q=ZERO+X*4.538*s
        pilastre(o,d,c,q,X,k+(s==1),r)
        o.bloc(q-Z*2.398+Y*4.697,(.743,1.483,3.911),NUIT,BLOC)
        o.poutre(q-Y*.811+Y*3.597,q-Z*1.547+Y*4.231,.263,MARRON,BOIS,.291)
    voute(o,c,ZERO,X,8.29,3.511,1.68,.874,5.812,teinte,21,.338)
    bloc(o,c,point(0.,5.417,-2.326),(9.996,.493,4.729),SCHISTE,BLOC)
    for i in range(8):
        t=a+Y*5.037+X*(i-3.5)*1.227
        o.bloc(t+Z*2.271,(.209,.271,4.552),NOYER,BOIS)
    q=point(.0,4.146,-1.622)
    o.poutre(q,q+Y*1.22,.043,FER_NOIR,FER)
    lanterne(o,q-Y*.209,X,1.667,r.choice(AMBRE))
    enseigne(d,ZERO+X*3.817+Z*.44+Y*3.627,X,TEINTES[k%6],k%5)


def corps(o,d,c,r,k,etages):
    premier=5.629
    h=4.431
    haut=premier+etages*h
    base=ZERO-Z*PROF*.5
    couleur=GRENIERS[k%7]
    b=base+Y*(premier-.217)
    bloc(o,c,b+Y*etages*h*.5,(9.957,etages*h+.134,9.979),couleur,BLOC,X,.133)
    # Une seule façade porte les encorbellements. Aux extrémités, les pans
    # de pierre et les soupiraux se glissent derrière l'immeuble voisin.
    for i in range(4):
        v=radial(pi/2.*(i+1))
        u=Y.cross(v)
        q=base+v*4.997
        lateral=i%2==1
        if i==2:
            for j in range(3):
                t=q+u*(j-1)*3.154
                if j==k%3:
                    vantail(o,t+v*.083,u,1.857,2.737,PANNEAUX[k%6],OR,10,True,False)
                    o.bloc(t+Y*2.801,(2.311,.312,.437),PIERRE,GRÈS,equerre(u))
                    applique(None,o,d,t+Y*2.966+v*.322,u,1.118,r.choice(AMBRE),.0)
                else:
                    fenetre(o,t+Y*1.042,u,1.767,2.381,PIERRE,r.choice(LOGES),LAMPE,.083,7)
                    o.bloc(t+Y*.996,(2.186,.151,.391),LUNE,GRÈS,equerre(u))
                    rosier(o,d,t+v*.228+Y*1.079,u,r,CŒUR[k%7],1.759)
        elif lateral:
            # La loggia ouverte s'arrête côté rue.
            t=q+u*(-2.198 if i==1 else 2.198)
            fenetre(o,t+Y*1.963,u,1.171,1.419,PIERRE,r.choice(LOGES),LAMPE,.048,7)
        for j in range(etages):
            a=q+Y*(premier+h*j)
            large=not lateral
            o.bloc(a,(10.124,.467,.416),NUIT,GRÈS,equerre(u))
            o.bloc(a+Y*.223,(10.272,.173,.526),CHAPITEAU,GRÈS,equerre(u))
            if i==0: frise(d,a+v*.227,u,v,10.,.341,REFLET,CŒUR[k%7],21)
            for s in (-1,1):
                t=a+u*(4.477*s)+v*.115
                o.bloc(t+Y*2.299,(.469,4.192,.357),melange(couleur,.806),BLOC,equerre(u))
                o.bloc(t+Y*.387,(.583,.301,.438),CHAPITEAU,GRÈS,equerre(u))
                o.bloc(t+Y*4.082,(.619,.229,.477),PIERRE,GRÈS,equerre(u))
            if lateral:
                for s in (-1,1):
                    t=a+u*2.262*s+Y*.987
                    fenetre(o,t,u,1.26,2.56,PIERRE,r.choice(FAUX_JOUR),VITRE,.064,7)
                continue
            balcon_present=i==0 and (j+k)%3==0
            for b0 in range(3):
                t=a+u*(b0-1)*2.831
                y=.457 if balcon_present else 1.061
                w=1.712 if k%2 else 1.591
                vitrage=r.choice(LOGES) if (b0+j+k)%4!=2 else r.choice(FAUX_JOUR)
                if (b0+k)%3==2:
                    baie(o,d,t+Y*y,u,w,3.501-y,NOYER,vitrage,1,False,r)
                else:
                    fenetre(o,t+Y*y,u,w,3.637-y,CHAPITEAU,vitrage,LAMPE if vitrage in LOGES else VITRE,.141,7)
                    d.bloc(t+Y*((3.181+y)*.5)+v*.221,(.064,3.397-y,.115),NOYER,BOIS,equerre(u))
                    d.bloc(t+Y*2.379+v*.211,(w,.065,.114),NOYER,BOIS,equerre(u))
                    o.bloc(t+Y*(y-.016),(w+.467,.17,.616),PIERRE,GRÈS,equerre(u))
                if not balcon_present and (b0+k+j)%4==0:
                    rosier(o,d,t+Y*(y+.057)+v*.336,u,r,CŒUR[k%7],1.941)
            if balcon_present:
                balconniere(o,d,c,r,a+Y*.283,u,v,7.88,k+j)
                banne(o,a+Y*3.911+v*.243,u,8.314,1.732,.721,TEINTES[k%6],11)
            elif i==0 and k%3==2:
                for s in (-1,1):
                    t=a+u*4.433*s+Y*3.93+v*.436
                    o.poutre(t-u*.61,t+u*.61,.061,BRONZE,LAITON)
                    flamme(o,t,u,v,1.073,3.189,TEINTES[k%6],PISTIL,.169)
        t=q+Y*haut
        o.bloc(t-Y*.214,(10.219,.383,.583),NUIT,BLOC,equerre(u))
        o.bloc(t+Y*.095,(10.338,.314,.764),CHAPITEAU,GRÈS,equerre(u))
        if i in (0,2):
            for m in range(9):
                a=t+u*(m-4)*1.177
                o.bloc(a-Y*.496,(.476,.351,.657),PIERRE,GRÈS,equerre(u))
            a=t+u*r.uniform(-3.773,3.773)+v*.393
            lierre(d,a,u,v,r,r.uniform(2.449,5.772),2.416,JARDIN,5)
    z=base+Y*haut
    bloc(o,c,z,(10.211,.419,10.286),PIERRE,GRÈS)
    if k%4==3:
        toit(o,d,z+Y*.138,X,10.391,10.464,3.473,TOITURES[k%7],r,True)
        cheminee(o,d,z+X*3.216-Z*2.719,X,r,4.513)
    else:
        for i in range(4):
            u=radial(tau*i/4.)
            t=z+u.cross(Y)*4.657
            merlons(o,None,t+Y*.211,u,9.589,1.763,.681,couleur,8,r=r,pertes=.12+.105*(k%3))
        if k in (0,2,5,8,11): tourelle(o,d,c,z+Y*.209,X,Z,k,r)
        else:
            t=z+Y*.256+X*(2.919 if k%2 else -3.417)-Z*2.971
            bloque=r.uniform(2.821,6.773)
            colonne(o,None,t,.837,bloque,CHAPITEAU,True,11,True)
            colonne(o,None,t+Z*4.782,.737,bloque*.629,CHAPITEAU,True,11,True)
            for i in range(9):
                a=z+point(r.uniform(-2.51,2.51),.338,r.uniform(-3.34,3.34))
                moellon(o,a,r.uniform(.79,2.078),r.uniform(.46,1.49),1.312,radial(i*2.713),
                        r.choice(GRES_ANTIQUE),.11,i)


def modele(g,k):
    r=Random(550715+k)
    nom="Galerie%d"%k
    o=motif(g,MURS_CENTRE,nom)
    c=g.contact(MURS_CENTRE,nom)
    d=motif(g,VUES_CENTRE,"Ciel%d"%k)
    boutique(o,d,c,r,k)
    corps(o,d,c,r,k,(3,1,2,1,2,1,2,2,2,3,1,2)[k])
    g.ajouter(MURS_CENTRE,o,c)
    g.ajouter(VUES_CENTRE,d)


def loger(g,p,u,k,l=1.,h=1.,e=1.):
    v=u.cross(Y)
    a=atan2(u.z,u.x)
    g.pose(MURS_CENTRE,"Galerie%d"%k,p,a,(l,h,e))
    g.pose(VUES_CENTRE,"Ciel%d"%k,p,a,(l,h,e),127)
    g.eclairer(p-v*e*1.677+Y*h*3.726,AMBRE[k%5],7.311,2.497,.041)


def coins():
    # Deux constructions en retour à chaque angle, l'une des ailes évite
    # la saillie des balcons de la seconde. Les encoignures mènent aux ruelles.
    for k in range(4):
        u=radial(k*pi*.5)
        v=u.cross(Y)
        p=FOYER+u*25.931+v*31.383
        for j in range(3):
            t=p+u*(j-1)*10.287
            i=[(5,1,4),(2,8,7),(0,3,1),(10,6,9)][k][j]
            yield t,-u,i,1.0287,1.+.024*sin(k*2.+j),1.049
        if k==0: continue
        p=FOYER+u*31.431+v*19.086
        for j in range(2):
            t=p+v*(j-.5)*9.419
            yield t,v,[(4,2),(11,6),(8,5),(3,7)][k][j],.9419,1.,1.031


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    for k in range(12): modele(g,k)
    for t,u,k,l,h,e in coins(): loger(g,t,u,k,l,h,e)
    g.finir(ZERO,24.,appuis=[MURS_CENTRE])
