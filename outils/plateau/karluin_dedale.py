"""Les treize arcs du grand dédale et les refends de la V1.

Le profil des travées est du projet. Les murs extérieurs ont deux parapets
et les lits roux des terres sèches. Les chambres ouvertes du centre alternent
des niches à disques et des arcatures de pierre bleue. La pierre d'angle
sert de repère lorsque le regard ne porte pas encore jusqu'au fût de la tour.
"""
from karluin_rempart import *
from karluin_ilots import motif,ZERO
from karluin_enclos import tracer

MURS="enceintes"
BAS_RELIEFS="metopes"
LONGUEUR=12.
HAUTEUR=13.
LARGEUR=4.12
LITS=("554f5b","685e67","696274","6d6c7d","817779","575366","605a63")
OCRES=("907360","947259","796354","785f53","806754")
SCEAUX=("6c3044","324960","2b575c","482b4c","584053","363147")
VOYANTS=("e7bc6c","83c4db","8fddd1","bf9ada","d78967","cab2de")


def petits_blocs(d,v,k,couleur,r):
    # De fines pierres ébréchées affleurent dans les joints. Les remontées
    # de pierre d'angle n'ont pas la même hauteur des deux côtés.
    u=Y.cross(v)
    pied=v*(LARGEUR*.5+.047)
    for j in range(5):
        h=.92 if j==0 else .731
        n=6 if j%2 else 5
        for a in range(n):
            t=pied+u*((a-(n-1)*.5)*LONGUEUR/n)+Y*(.287+.745*j)
            if (t.x<-4.1 and k%3) or (j>2 and abs(t.x)<2.321): continue
            moellon(d,t,LONGUEUR/n-.023,h-.025,.22,u,melange(couleur,r.uniform(.81,1.21)),.055,7*a+k*j)
    for s in (-1,1):
        for j in range(r.randrange(4,11)):
            a=pied+u*(4.583*s)+Y*(3.624+j*.686)
            moellon(d,a,1.277 if j%2 else 1.947,.667,.323,u,r.choice(LITS),.05,j)
    for j in range(14):
        t=pied+u*r.uniform(-5.41,5.51)+v*r.uniform(.09,.593)
        e=.12+r.random()**3*.361
        d.fut(t-Y*.081,t+Y*(.422*e),e,.623*e,r.choice(LITS),GRÈS,r.randrange(4,7))


def niche(o,d,v,k,r):
    u=Y.cross(v)
    p=v*(LARGEUR*.5+.082)
    accent=SCEAUX[k%6]
    feu=VOYANTS[k%6]
    col=r.choice(DALLES)
    forme=k%4
    if forme in [0,2]:
        # Une rosace dans le tympan, trois fausses lancettes en contrebas.
        h=6.131 if forme==2 else 7.167
        o.bloc(p+Y*4.408,(6.44,6.,.172),ONYX,BLOC,equerre(u))
        cintre(o,p+Y*h,u,v,3.407,2.671,.517,.51,col,GRÈS,10)
        cintre(d,p+Y*h+v*.266,u,v,3.317,2.553,.229,.107,CLAIR,GRÈS,17,claveaux=True)
        for s in [-1,1]:
            a=p+u*s*3.403
            o.bloc(a+Y*h*.5,(.641,h,.693),col,GRÈS,equerre(u))
            assise(d,a+Y*h,(.91,.463,.89),CLAIR,GRÈS,u,.03)
        for j in range(3):
            a=p+u*(j-1)*1.779+Y*2.613+v*.118
            baie(d,a,u,1.278,2.173,GRÈGE,accent,ÉMAIL,.106,6)
            d.poutre(a+Y*.37+v*.21,a+Y*1.487+v*.21,.071,BRONZE,LAITON)
        q=p+Y*(h+.033)+v*.139
        disque(o,q,v,1.46,.243,OMBRE,GRÈS,14)
        disque(d,q+v*.143,v,1.226,.19,BRONZE,LAITON,14)
        disque(d,q+v*.262,v,1.103,.117,accent,ÉMAIL,16)
        rosace(d,q+v*.337,u,Y,.917,feu,ÉMAIL,5+k%7,VELIN)
        disque(o,q+v*.371,v,.195,.093,feu,FEU,7)
    else:
        hauteur=7.231 if forme==1 else 9.137
        for j in (-1,0,1):
            t=p+u*(j*3.016)
            h=hauteur-(abs(j)*.791 if forme==3 else 0.)
            o.bloc(t+Y*(h*.5),(1.256,h,.693),GRÈGE,BLOC,equerre(u))
            d.bloc(t+Y*(h*.5+1.031)+v*.338,(.815,h-2.861,.16),accent,BLOC,equerre(u))
            assise(d,t+Y*h,(1.59,.841,.914),col,GRÈS,u,.051)
            for s in (-1,1):
                q=t+u*s*.397+v*.453+Y*2.44
                d.poutre(q,q+Y*(h-2.817),.063,BRONZE,LAITON)
            a=t+Y*(h*.5+1.017)+v*.443
            disque(o,a,v,.354,.113,BRONZE,LAITON,8)
            disque(d,a+v*.077,v,.174,.095,feu,FEU,6)
        for j in (-1,1):
            q=p+u*j*1.508+Y*(hauteur-.873)
            cintre(o,q,u,v,.971,1.036,.392,.871,GRÈGE,GRÈS,9)
            if k%3==0:
                flamme(d,q+v*.573,u,v,1.044,3.731,accent,feu,.277)
                d.poutre(q-u*.693+v*.552,q+u*.693+v*.552,.079,BRONZE,LAITON)


def profil(g,k):
    o=motif(g,MURS,"Arceaux%02d"%k)
    c=g.contact(MURS,o.nom)
    d=motif(g,BAS_RELIEFS,"Tympan%02d"%k)
    r=Random(5506981+917*k)
    rive=k>=10
    ton=OCRES[k%5] if rive else LITS[k%7]
    n=11 if rive else 8
    for j in range(n):
        h=HAUTEUR/n
        o.bloc(Y*((j+.5)*h-.093),(LONGUEUR+.341,h-.013,LARGEUR+.012*(j%3)),melange(ton,r.uniform(.923,1.103)),BLOC)
    # Le noyau ferme le joint de mortier sous le parement.
    o.bloc(Y*6.37,(LONGUEUR+.648,13.139,LARGEUR-.163),OMBRE,BLOC)
    c.bloc(Y*6.427,(LONGUEUR+.593,13.351,LARGEUR+.663),PIERRE,PLEIN)
    for h,l,ep,a,col in [(.227,.681,.691,.416,OMBRE),(1.197,.237,.41,.437,GRÈGE),
                         (10.543,.673,.243,.486,OMBRE),(10.963,.189,.349,.483,CLAIR),
                         (12.481,.557,.676,.568,GRÈGE),(12.817,.181,.819,.719,CLAIR)]:
        o.bloc(Y*h,(LONGUEUR+a,l,LARGEUR+ep),col,GRÈS)
    for s in (-1,1):
        v=Z*s
        u=Y.cross(v)
        p=v*(LARGEUR*.5-.146)
        petits_blocs(d,v,k,ton,r)
        niche(o,d,v,k+(0 if s>0 else 7),r)
        for j in (-1,1):
            a=p+u*j*5.264
            o.bloc(a+Y*6.116,(.814,12.549,1.271),melange(ton,1.21),GRÈS)
            for y in (1.22,5.15,10.597,12.381):
                d.bloc(a+Y*y,(1.132,.324,1.394),GRÈGE,GRÈS)
        if rive or (k+s)%3:
            merlons(o,None,p+Y*12.914,X,LONGUEUR,1.243 if rive else 1.589,
                    .746,ton,nb=5,r=r,pertes=0 if rive else r.uniform(.0,.41))
        if k%3==2:
            d.poutre(p-X*5.73+Y*11.531+v*.239,p+X*5.73+Y*11.531+v*.239,.162,BRONZE,LAITON)
            for j in range(11):
                disque(d,p+X*(j-5)*.977+Y*11.534+v*.293,v,.262,.241,GRÈGE,GRÈS,6)
    g.ajouter(MURS,o,c)
    g.ajouter(BAS_RELIEFS,d)


def tours(g,o,d,c,p,u,s,r):
    v=u.cross(Y)
    q=p+u*s*12.642
    # Le retour des ailes passe sous la culée du fronton.
    bloc(o,c,q+Y*11.624,(11.384,23.591,11.526),ONYX,BLOC,u,.11)
    for h,l,y,a,col in [(.284,13.418,.966,12.827,GRÈGE),
                       (1.121,12.921,.833,12.533,TERRE_MUR),
                       (1.826,12.413,.536,12.321,PIERRE),
                       (5.967,12.129,.317,12.196,GRÈGE),
                       (16.267,12.874,.842,12.627,GRÈGE),
                       (16.944,12.419,.533,12.571,BRONZE),
                       (22.533,12.543,.973,12.771,PIERRE),
                       (23.362,13.532,.953,13.416,OCRES[2])]:
        bloc(o,c,q+Y*h,(l,y,a),col,LAITON if col==BRONZE else GRÈS,u,.133)
    for j in range(4):
        t=(u,v,-u,-v)[j]
        w=t.cross(Y)
        deb=q+w*5.824
        for n in range(15):
            nb=4 if n%2 else 5
            for i in range(nb):
                a=deb+Y*(2.153+(n+.5)*1.336)+t*((i-(nb-1)*.5)*11.76/nb)
                moellon(o,a,11.746/nb-.023,1.321,.481,t,r.choice(OCRES),.134,i+n*5)
        merlons(o,c,q+Y*23.848+w*6.047,t,12.031,2.543,1.364,GRÈGE,nb=4)
        if j in (1,3): continue
        a=deb+Y*11.55+w*.315
        assise(o,a,(4.166,8.802,.433),ONYX,GRÈS,t,.071)
        trame(d,a+w*.239,t,w,3.737,j+(s+1)*2,VELIN,LAITON)
        frise(d,deb+Y*18.142+w*.279,t,w,10.481,.528,BRONZE,GRÈGE)
        for k in (-1,1):
            b=deb+t*k*3.933+w*.29
            colonne(o,c,b,.722,15.974,GRÈGE,False,14,True)
            flamme(d,b+Y*15.771+w*.929,t,w,1.386,6.214,"6c3840" if s<0 else "384760",VELIN,.423)
            d.poutre(b+Y*15.774+w*.873-t*.873,b+Y*15.774+w*.873+t*.873,.104,BRONZE,LAITON)
            for e in (-1,1):
                a0=b+Y*15.774+t*.676*e
                d.poutre(a0,a0+w*.917,.103,BRONZE,LAITON)
            t0=b+Y*4.706+w*.841
            d.poutre(t0-w*.363,t0+w*.614,.186,FER_NOIR,FER)
            dangler(g,d,t0+w*.586-Y*.682,t,8.649,1.794,1.933,SAFRAN)
    # Quatre crochets supportent la calotte ajourée, puis la flèche.
    for i in range(4):
        a=q+(u*cos(i*pi*.5)+v*sin(i*pi*.5))*2.951+Y*23.81
        colonne(o,c,a,.635,4.422,GRÈGE,False,12)
    disque(o,q+Y*28.231,Y,4.232,.482,ONYX,BLOC,24)
    coupole(o,q+Y*28.267,4.117,4.327,"465679",16,6,BRONZE,ÉMAIL)
    a=q+Y*32.398
    o.fut(a,a+Y*4.528,.361,.046,BRONZE,LAITON,10)
    o.boule(a+Y*1.237,(.685,.671,.691),SAFRAN,FEU,12,8)
    for s0 in (-1,1):
        cable(d,a+Y*1.971,a+Y*3.559+u*s0*1.91,.198,.064,BRONZE,9)


def portique(g,parois):
    murs=[ligne for i,j,ep,ligne in parois if i==14 and not j]
    assert len(murs)==3
    a,b=[point(x,17.,z) for x,z in (murs[1][-1],murs[2][0])]
    u=(b-a).normalized()
    v=u.cross(Y)
    p=a.lerp(b,.5)
    r=Random(550212)
    cle="gueules"
    o,c=paire(g,cle,"PorteDesSceaux")
    d=g.lot(cle,"ProchePorteDesSceaux")
    for s in (-1,1): tours(g,o,d,c,p,u,s,r)
    voute(o,c,p,u,13.934,10.483,5.715,9.713,19.337,TERRE_MUR,23,.64)
    assise(o,p+Y*19.491,(14.761,.748,10.043),GRÈGE,GRÈS,u,.123)
    for s in (-1,1):
        w=v*s
        merlons(o,c,p+Y*19.837+w*4.328,u,13.517,2.036,1.184,TERRE_MUR,nb=5)
        q=p+w*4.959+Y*10.48
        cintre(o,q,u,w,7.061,5.833,.926,.871,GRÈGE,GRÈS,23,claveaux=True,cle=.671)
        cintre(d,q+w*.45,u,w,6.821,5.491,.088,.217,BRONZE,LAITON,41)
        clef=p+w*5.57+Y*16.643
        disque(o,clef,w,2.326,.714,ONYX,BLOC,16)
        disque(o,clef+w*.382,w,2.134,.344,BRONZE,LAITON,24)
        disque(o,clef+w*.584,w,1.955,.321,"51435b",ÉMAIL,16)
        for k in range(3):
            t=clef+w*(.829+.066*k)
            cintre(d,t,u,w,1.741-.493*k,1.741-.493*k,.067,.111,VELIN,LAITON,23,
                   depart=k*1.994,fin=k*1.994+tau-.34)
        disque(d,clef+w*.994,w,.398,.183,NEIGE,FEU,9)
        for k in (-1,1):
            t=p+u*k*6.826+w*4.607
            colonne(o,c,t,.829,10.476,GRÈGE,False,16,True)
            borne(g,o,d,t-u*k*1.316+w*1.516,u,k,2.077,SAFRAN)
    for i in range(9):
        a=p+Y*.018+v*(i-4)*1.174
        for j in range(9):
            b=a+u*(j-4)*1.42
            o.bloc(b,(1.402,.048,1.16),r.choice(DALLES),GRÈS,equerre(u))
        if i%2==0:
            d.poutre(a-u*5.36+Y*.029,a+u*5.36+Y*.029,.024,BRONZE,LAITON,.083)
        for s in (-1,1):
            q=a+u*s*4.61+Y*.029
            d.poutre(q-v*.576,q+v*.576,.021,VELIN,LAITON,.121)
    g.ajouter(cle,o,d,c)
    return p


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    plan=json.loads((Path(racine)/"jeu/monde/karluin.json").read_text(encoding="utf-8"))
    parois=tracer(plan)
    for k in range(14): profil(g,k)
    r=Random(550193)
    precedent=None
    for i,s,e,ligne in parois:
        rive=i==14 and not s
        h=18.76 if rive else (8.616+3.717*(.5+.5*cos(i*2.345698))+.144*i-r.uniform(.0,1.561))
        for a,b in zip(ligne,ligne[1:]):
            a,b=[point(x,17.,z) for x,z in (a,b)]
            p=(a+b)*.5
            u=b-a
            angle=atan2(u.z,u.x)
            k=r.choice([v for v in (range(10,14) if rive else range(10)) if v!=precedent])
            precedent=k
            m=h if rive else h*r.uniform(.922,1.106)
            echelle=(u.length/LONGUEUR,m/HAUTEUR,e/LARGEUR)
            g.pose(MURS,"Arceaux%02d"%k,p,angle,echelle)
            g.pose(BAS_RELIEFS,"Tympan%02d"%k,p,angle,echelle,131)
    p=portique(g,parois)
    g.finir(p+Y*2.578,136.,appuis=[MURS])
