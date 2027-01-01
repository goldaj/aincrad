"""Les deux faces du fût du 005.

Le cylindre mesure 30,48 m sur 91,44 m. Le décor des deux portes reprend
les repères de l'intérieur. Les directions extérieures sont celles de la V1.
"""
from karluin_volees import *

BASE=point(3150.,17.,-3500.)
SUD=point(-.6,.0,.8)
EST=Y.cross(SUD)
RAYON=15.24


def anneaux(o,d,p):
    # Le fût et ses douze nervures partagent un même axe. Le dernier
    # rang plus froid reprend le matériau visible dans la salle ronde.
    for k,(y,h,r) in enumerate([(0.,1.47,15.14),(1.47,14.14,14.39),
                    (15.61,2.788,14.72),(18.398,19.86,14.28),
                    (38.258,16.353,14.32),(54.607,19.51,14.246),
                    (74.113,2.36,14.745),(76.466,14.974,15.214)]):
        a=p+Y*y
        o.fut(a,a+Y*h,r,r,("313854" if k==7 else PIERRES[k%7]),BLOC,96,cap=k==7,nuance=.119)
        for j in range(1,round(h/1.26)):
            ceinture(d,a+Y*(j*h/round(h/1.26)),r+.009,.032,"414359",BLOC,96)
        if k==0: continue
        for dy,rayon,ep,col,mat in [(-.416,14.68,.363,ONYX,BLOC),(-.176,14.92,.201,CLAIR,GRÈS),
                    (-.038,15.154,.083,BRONZE,LAITON),(.14,14.774,.151,OMBRE,BLOC)]:
            if k==1 and dy<-.036: continue
            ceinture(o,a+Y*dy,rayon,ep,col,mat,80)
    for k in range(12):
        v=radial(tau*(k+.5)/12.+atan2(EST.z,EST.x))
        u=Y.cross(v)
        q=p+v*14.534
        for j,(bas,h,l,ep) in enumerate([(0.,3.425,2.441,1.228),(3.425,12.172,1.924,1.055),
                  (15.597,2.841,2.189,1.157),(18.438,19.817,1.681,1.019),(38.255,16.351,1.52,1.014),
                  (54.606,19.625,1.357,.87)]):
            b=q+Y*bas
            o.bloc(b+Y*h*.5,(l,h,ep),PIERRES[(2*j+k)%7],GRÈS,equerre(u))
            for s in (-1,1):
                a=b+u*s*(l*.423)+v*ep*.5
                o.poutre(a,a+Y*h,.154,CLAIR,GRÈS,.103)
            for i in range(1,ceil(h/2.366)):
                assise(d,b+Y*(i*h/ceil(h/2.366)),(l+.059,.063,ep+.046),ONYX,GRÈS,u,.018)
            assise(o,b+Y*.151,(l+.248,.389,ep+.144),OMBRE,BLOC,u,.074)
        # Les pierres dressées projettent leur ombre sous la dernière corniche.
        q+=Y*72.313
        o.fut(q,q+Y*2.7,.45,.588,ONYX,GRÈS,8)
        o.fut(q+Y*2.693,q+Y*3.94,.584,.232,CLAIR,GRÈS,8)
        d.boule(q+Y*2.317+v*.444,(.237,.663,.237),NEIGE,FEU,7,5)
    for y,ep,ton,mat in [(76.51,.091,COBALT,ÉMAIL),(76.789,.04,NEIGE,FEU),
                          (89.542,.061,NEIGE,FEU),(90.991,.132,"52577a",GRÈS)]:
        ceinture(o,p+Y*y,15.184,ep,ton,mat,112)
    for k in range(48):
        u=radial(tau*k/48.)
        t=p+u*15.219
        col=NEIGE if k%4 else ROSE
        o.poutre(t+Y*76.783,t+Y*89.551,.048,col,FEU,.063)
        for j in range(3): trame(d,t+Y*(79.117+4.124*j),Y.cross(u),u,1.524,k+j,col,FEU)
    # Les joints visibles depuis le vol et le motif à l'aplomb du pavillon.
    for r in (3.17,6.81,10.424,14.59):
        ceinture(d,p+Y*SORTIE,r,.047,BRONZE,LAITON)
    for j in range(12):
        v=radial(tau*j/12.)
        u=Y.cross(v)
        t=p+Y*(SORTIE+.007)
        for s in (-1,1):
            o.poutre(t+v*3.14+u*s*1.127,t+v*10.428,.034,CLAIR,GRÈS,.217)
    rosace(o,p+Y*(SORTIE+.016),X,-Z,2.89,BRONZE,LAITON,12,NEIGE)


def lucarnes(g,o,d,p):
    for k in range(12):
        v=radial(tau*k/12.+atan2(EST.z,EST.x))
        u=Y.cross(v)
        for j,(y,h) in enumerate([(6.361,6.298),(25.41,7.805),(42.93,6.748),(59.452,8.231)]):
            if k==3 and j==0: continue
            q=p+v*14.43+Y*y
            teint=NEIGE if j==3 else ("feab57" if (j*7+k)%5 else "6d8bc1")
            w=1.617
            b=q+v*.138
            for s in (-1,1):
                a=b+u*s*.876
                o.poutre(a,a+Y*h,.36,ONYX,BLOC,.601)
                o.poutre(a+v*.281,a+Y*h+v*.281,.114,CLAIR,GRÈS,.138)
            o.bloc(q+Y*h*.5,(w,h,.416),ONYX,GRÈS,equerre(u))
            t=b+v*.097
            o.bloc(t+Y*h*.5,(1.267,h,.089),teint,VITRE,equerre(u))
            for l in (-1,0,1):
                a=t+u*l*.364+v*.071
                o.poutre(a,a+Y*h,.108,FER_NOIR,FER,.097)
            for l in range(4):
                a=t+v*.071+Y*h*l*.25
                o.bloc(a,(w,.139,.122),BRONZE,FER,equerre(u))
                d.bloc(a+Y*.117,(w-.341,.031,.087),teint,FEU,equerre(u))
            o.bloc(b-Y*.063,(2.57,.289,.924),CLAIR,GRÈS,equerre(u))
            cintre(o,b+Y*h,u,v,.716,1.041,.371,.773,PIERRE,GRÈS,12,claveaux=True,cle=.08)
            o.bloc(b+Y*h,(1.837,.132,.603),BRONZE,LAITON,equerre(u))
            if (k+j)%3==0:
                t=b-Y*.428+v*.487
                flamme(d,t,u,v,1.187,3.988 if j else 3.644,"803545" if j<2 else BLEU_NUIT,VELIN,.27)
                for s in (-1,1): o.poutre(t+u*.62*s,t+u*.62*s+Y*.414-v*.116,.067,BRONZE,LAITON)


def porche(g,o,d,c,p,v,k):
    u=Y.cross(v)
    l,h=((6.08,7.618),(3.51,3.985))[k]
    r=l*.5
    e=h*.82
    q=p+v*15.384
    bloc(o,c,q-v*.618+Y*(h*.5),(l+1.285,h+.344,1.161),ONYX,BLOC,u,.079)
    t=q+Y*e
    cintre(o,t,u,v,r+.481,h-e+.211,.579,.747,CLAIR,GRÈS,21,claveaux=True,cle=.113)
    cintre(d,t+v*.119,u,v,r+.776,h-e+.697,.163,.669,BRONZE,LAITON,21)
    battant(g,o,d,c,q,u,k,l,h)
    col=SAFRAN if k==0 else NEIGE
    for s in (-1,1):
        a=q+u*s*(r+.746)
        colonne(o,c,a,.469 if k==0 else .341,e+.187,PIERRE,False,16,True)
        b=a+v*.382
        t=b+Y*h*.46
        assise(o,t,(.838,.413,1.153),OMBRE,GRÈS,u,.065)
        disque(o,t+v*.338+Y*.326,Y,.341,.224,BRONZE,LAITON,12)
        for i in range(7):
            w=radial(tau*i/7.)
            feu=t+v*.348+w*.158+Y*.438
            d.courbe([feu,feu+w*.053+Y*.241,feu-w*.033+Y*.437,
                      feu-w*.156+Y*(.608+.189*sin(i*1.94))],(.076,.097,.043,.005),col,FEU,7)
        g.eclairer(t+Y*.831+v*.569,col,7.864,2.77,.17)
        if not k:
            t=a+Y*7.687+u*s*.527
            o.poutre(a+Y*7.191,t,.171,BRONZE,LAITON)
            flamme(d,t,u,v,1.407,3.19,"794053",VELIN,.201)
    t=q+v*.581+Y*(h+.298)
    disque(o,t,v,.723,.267,BRONZE,LAITON,13)
    disque(o,t+v*.159,v,.634,.087,ONYX,ÉMAIL,16)
    trame(d,t+v*.214,u,v,1.082,k,col,FEU)
    for i in range(4):
        b=q+v*(.479+i*.737)
        o.bloc(b-Y*.167,(l+1.15,.347,.725),PIERRES[(i+k)%7],GRÈS,equerre(u))
        for s in (-1,1):
            t=b+u*s*(l*.397)+Y*.011
            d.bloc(t,(.141,.017,.716),BRONZE,LAITON,equerre(u))


def esplanade(g,o,d,c,p):
    r=Random(550401)
    for k in range(36):
        a,b=[radial(atan2(SUD.z,SUD.x)+tau*(k+w)/36.) for w in (-.5,.5)]
        for j in range(3):
            r1,r2=(15.074+2.237*j,15.052+2.237*(j+1))
            p1,p2=p+Y*.014+a*r1,p+Y*.014+b*r1
            q1,q2=p+Y*.014+a*r2,p+Y*.014+b*r2
            o.face([p1,p2,q2,q1],r.choice(PIERRES),GRÈS)
            if j==2:
                d.poutre(q1,q2,.026,CUIVRES[2],LAITON,.121)
                d.poutre(p1,p2,.022,PIERRE,GRÈS,.103)
        if k not in [2,6,12,16,20,24,28,34]: continue
        v=(a+b).normalized()
        u=Y.cross(v)
        q=p+v*21.362
        colonne(o,c,q,.751,3.057,CLAIR,False,14)
        o.fut(q+Y*3.,q+Y*3.46,.543,.827,BRONZE,LAITON,12)
        t=q+Y*3.458
        for j in range(5):
            n=radial(j*1.256+2.221)
            d.fut(t+n*.423,t+n*.55+Y*(.847+.377*cos(j*.753)),.179,.009,NEIGE,FEU,5)
        g.eclairer(t+Y*.63,NEIGE,9.731,2.96,.14)
        if k in (6,12,16,24):
            for j in range(7):
                t=q+u*r.uniform(-2.093,2.471)+v*(r.uniform(1.34,2.631))
                moellon(d,t+Y*.191,.531,.491,r.uniform(.36,1.352),radial(r.random()*tau),
                        r.choice(PIERRES),.073,j)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="fut"
    o,c=paire(g,cle,"Cylindre")
    d=g.lot(cle,"ProcheNervures")
    anneaux(o,d,BASE)
    lucarnes(g,o,d,BASE)
    # La collision tient compte des deux renfoncements sans couvrir
    # les nez des seuils. On peut longer le pourtour au niveau du sol.
    c.fut(BASE-Y*.265,BASE+Y*91.44,15.146,15.146,PIERRE,PLEIN,96)
    esplanade(g,o,d,c,BASE)
    porche(g,o,d,c,BASE,SUD,0)
    porche(g,o,d,c,BASE+Y*SEUIL,EST,1)
    g.ajouter(cle,o,d,c)
    g.finir(BASE+Y*43.,82.)
