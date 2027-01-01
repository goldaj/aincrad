"""Cuvette de Galey, évent et frondaisons de la source.

Les mêmes découpes traversent surface et appuis. Les hauteurs des assises
rejoignent le profil de sol du plateau autour de la faille sèche.
"""
# ruff: noqa: F403,F405
from stachion_galey_ouvrage import *
from karluin_verger import brassee


def dallage(lot):
    # Balayage selon z, bord circulaire, trémie du bain à l'ouest.
    R=108.25
    zs=sorted({-R+2*R*i/138 for i in range(139)} | {-13.,14.,108.}
              | {15.*cos(pi*j/80) for j in range(81)})

    def ext(z):
        return sqrt(max(0.,R*R-z*z))

    def cour(z,escalier,eau):
        x=[-ext(z)]
        if escalier:
            x.extend((-86.8,-83.6))
        if eau:
            a=sqrt(max(0.,225.-z*z))
            x.extend((-a,a))
        return x+[ext(z)]

    for a,b in zip(zs,zs[1:]):
        if b-a<.0005:
            continue
        z=(a+b)*.5
        d,e=cour(a,-13.<z<14.,abs(z)<15.),cour(b,-13.<z<14.,abs(z)<15.)
        for k in range(0,len(d),2):
            pts=[P(d[k],0.,a),P(e[k],0.,b)]
            if e[k+1]-e[k]>.001:
                pts.append(P(e[k+1],0.,b))
            if d[k+1]-d[k]>.001:
                pts.append(P(d[k+1],0.,a))
            lot.face(pts,"c38562",GRÈS)
    lot.salle(-4.42,4.42,108.,118.,.009)
    lot.face([P(-4.42,.009,118.),P(-4.42,-.123,120.),P(4.42,-.123,120.),P(4.42,.009,118.)],GRES)
    lot.salle(-4.42,4.42,119.986,138.319,-.109)
    for s in (-1,1):
        lot.o.bloc(P(3.964*s,-.138,129.),(.804,.304,18.632),BRUN,GRÈS)
    for z in range(97,118,2):
        pale(lot.d,P(0.,.019,z),X,-Z,7.41,1.959,CHENE,GRÈS)


def bande(o,a,b,r1,r2,h,col,m=ÉMAIL):
    o.face([autour(a,r1,h),autour(b,r1,h),autour(b,r2,h),autour(a,r2,h)],col,m)


def mosaique(lot):
    o,d,r=lot.o,lot.d,lot.r
    # Rubans posés sur chant. Une rose à neuf pointes et quatre processions.
    for i in range(288):
        a,b,c=tau*i/288,tau*(i+1)/288,tau*(i+.5)/288
        for ri,re,t in ((15.332,16.51,OR if i%2 else CRAIE),(16.51,18.3,EAU if i%9 else OR),
                        (18.3,18.74,LIN),(18.74,23.38,"375062"),(23.38,23.7,OR),
                        (24.08,24.22,BRUN),(44.92,45.21,ROSE),(45.31,45.62,CRAIE),(45.73,45.86,BRUN),
                        (67.09,67.59,CRAIE),(67.72,68.32,BRUN),(68.44,68.68,OCRE)):
            bande(o,a,b,ri,re,.014,melange(t,r.uniform(.894,1.09)))
        relief=[18.91+(1.-abs((j%32)/16.-1.))*4.344 for j in (i,i+1)]
        o.face([autour(a,18.781,.028),autour(b,18.781,.028),
                autour(b,relief[1],.028),autour(a,relief[0],.028)],OR if i%32<16 else OCRE,ÉMAIL)
        if i%2:
            q=autour(c,17.402,.026)
            u,v=orientation(c)
            d.face([q-u*.304,q+v*.588,q+u*.304,q-v*.588],OR if i%4==1 else LIN,ÉMAIL)
    for j in range(4):
        u,v=orientation(j*pi*.5)
        for k in range(28 if j==2 else 23):
            p=P()+v*(25.672+k*2.569)
            for i in (-1,0,1):
                q=p+u*(2.432*i)
                pale(o,q+Y*.006,u,v,2.38,2.52,melange("dd9c70",r.uniform(.926,1.088)),GRÈS)
                if i:
                    for m,ton in ((0,BRUN),(1,CRAIE)):
                        pale(d,q+Y*.022+u*(i*(1.021-m*.243)),u,v,.201,2.514,ton,ÉMAIL)
                elif k%4==1:
                    for m,t in ((1.046,BRUN),(.892,CRAIE),(.508,OR)):
                        a=q+Y*(.037-.013*m)
                        o.face([a-u*m,a+v*m,a+u*m,a-v*m],t,ÉMAIL)
    for i in range(72):
        a=(i+.5)*tau/72
        u,v=orientation(a)
        lot.bloc(autour(a,15.197,.168),(1.322,.354,.489),ROSE,GRÈS,u)
        o.bloc(autour(a,15.197,.361),(1.34,.116,.596),OR if i%8==0 else CRAIE,GRÈS,equerre(u))
        # Une couronne de tesselles de part et d'autre du joint.
        for h,ray in ((.189,14.944),(.211,15.447)):
            disque(d,autour(a,ray,h),v,.122,.037,OR,LAITON,6)


def source(lot):
    o,d,r=lot.o,lot.d,lot.r
    lot.fut(P(0.,-.47),P(0.,-.152),15.226,15.214,"368e91",ÉMAIL,96)
    for k in range(25):
        a=r.uniform(-pi,pi)
        rad=r.uniform(5.1,14.73)
        anneau(d,P(0.,-.145),X,-Z,rad,.017,r.choice(("b0e8d4","79bda8","54a9aa")),ÉMAIL,
               16,a,a+3.031/rad)
    # Tronc dédoublé devant la lueur bleue et côtes vivantes sous les départs.
    lot.c.fut(P(),P(.31,23.),3.83,1.363,BRUN,PLEIN,13)
    for i in range(9):
        a=i*tau/9
        u,v=orientation(a)
        p=P()+v*3.556
        seq=[p-Y*.48,p-v*.018+Y*2.491,p-u*.49-v*.107+Y*6.341,
             p-u*.69-v*1.092+Y*10.74,p-v*1.646+Y*14.173+u*.959,P(.541,19.71)+v*1.49]
        o.courbe(seq,(1.234,1.377,.983,1.197,1.1,.896),r.choice((BRUN,CHENE,NOYER,"885445")),TRONC,10,lisser=True)
        for s in (-1,1):
            t=p+v*r.uniform(4.261,8.74)+u*s*r.uniform(.953,1.979)
            seq=[p+Y*4.4,p+v*1.117+Y*1.871,p+v*3.097+u*s*.924+Y*.617,t,t+v*1.68-Y*.583]
            o.courbe(seq,(1.099,1.057,.608,.319,.074),BRUN if s>0 else CHENE,TRONC,10,lisser=True)
            lot.c.courbe(seq,(1.111,1.069,.611,.341,.074),BRUN,PLEIN,7)
    o.fut(P(0.,-.249),P(0.,23.),3.147,1.693,NOYER,TRONC,12)
    q=P(0.,4.794,3.994)
    o.boule(q,(1.621,3.569,.613),NUIT,TRONC,21,11)
    for j,(e,c) in enumerate(((1.226,BRUN),(1.025,OCRE),(1.,NOYER),(.896,OR))):
        anneau(o,q+Z*(.254+.071*j),X,Y,1.533*e,.233 if j<3 else .074,c,TRONC if j<3 else LAITON,38,rayon_v=3.463*e)
    for i in range(19):
        t=i/19
        t1=q+X*(.88*sin(t*16.))*sin(t*pi)+Y*(t-.5)*5.237+Z*.682
        o.boule(t1,(.247,.391,.162),"65dffa",LAMPE,7,5)
    lot.g.eclairer(q+Z*1.283,"36d8ff",8.417,3.23,.104)
    for i in range(17):
        u,v=orientation(2.39996*i)
        h=10.734+i*.703
        p=P()+Y*h
        e=1.-.034*i
        seq=[p+v*.81,p+Y*1.917+v*4.189,p+Y*4.794+v*6.219*e+u*1.95,
             p+Y*6.426+v*10.771*e,p+Y*8.373+v*13.178*e-u*1.344]
        o.courbe(seq,(1.112,1.014,.811,.58,.227),CHENE if i%3 else BRUN,TRONC,10,lisser=True)
        for j in range(-1,2):
            a=seq[2+j%2]
            b=seq[-1]+u*(j*4.697)+Y*r.uniform(-2.77,3.172)
            o.courbe([a,(a+b)*.5-Y*.858,b],(.516,.372,.062),NOYER,TRONC,8,lisser=True)
            teintes=r.choice((("295a52","4b895c","9bae58"),("32715b","70ab5c","bfcf71"),("7f8e41","bbaa48","d89737")))
            o.boule(b,(3.89,2.266,3.73),teintes[0],TRONC,10,5,.217)
            brassee(o,b,4.223,teintes,r,h=.537,nb=38)
            for m in (-1,1):
                t=b+u*m*2.98-Y*.57
                brassee(d,t,2.748,teintes,r,h=.62,nb=26)
                n=t-Y*r.uniform(2.797,4.043)
                d.poutre(t,n,.037,OCRE,TRONC)
                d.boule(n,(.212,.361,.217),OR,FRUIT,7,5)
    o.boule(P(.7,30.44,-.389),(5.329,3.333,5.866),"809631",TRONC,11,7)
    brassee(o,P(0.,31.),5.64,("4b895c","9bae58","d89737"),r,h=.596,nb=68)


def couronne(lot):
    # Le rebord se creuse derrière le logis ouest. Percées laissées
    # au pont et au coucher du soleil, évent ouvert au nord-est.
    o,d,r=lot.o,lot.d,lot.r

    def ri(a):
        if abs(a+90.)<17.:
            return 116.9
        if abs(a)<19.:
            return 113.1
        return 107.963

    def re(a):
        return 133.6+1.24*cos(.334*a)+1.043*sin(1.11*a)

    for i in range(-175,176,5):
        a,b=i-2.5,i+2.5
        a1,b1=radians(a),radians(b)

        def t(k,y,r0=None):
            return autour(radians(k),ri(k) if r0 is None else r0,y)

        def mur(y,z,outer=False,saillie=0.):
            ray=re if outer else ri
            pts=[t(a,y,ray(a)),t(b,y,ray(b)),t(b,z,ray(b)+saillie),t(a,z,ray(a)+saillie)]
            lot.face(pts[::-1] if outer else pts,melange(r.choice((GRES,"a7664e","ae6954","9d5944")),
                     r.uniform(.879,1.128)),ROC)

        def haut(y,x0,x1,inverse=False):
            pts=[t(a,y,x0(a)),t(b,y,x0(b)),t(b,y,x1(b)),t(a,y,x1(a))]
            lot.face(pts[::-1] if inverse else pts,"ae6a52" if inverse else "d69667",ROC)

        for j,(aa,bb) in enumerate(zip((-.66,5.931,9.112,10.48,14.55,20.18,23.28,27.447,29.24),
                                       (5.931,9.112,10.48,14.55,20.18,23.28,27.447,29.24,30.))):
            if j==3 and i in (-95,-100):
                haut(aa,ri,re)
                haut(bb,ri,re,True)
                continue
            for outer in (False,True):
                mur(aa,bb,outer)
                if j not in (0,1,5,7):
                    continue
                ray=re if outer else ri
                s=1. if outer else -1.
                delta=s*r.uniform(.213,.938)
                z=bb-r.uniform(.374,.989)
                q=[t(k,h,ray(k)+(delta if h==z else 0.)) for k,h in
                   ((a,z),(b,z),(b,bb),(a,bb))]
                o.face(q[::-1] if outer else q,r.choice(("c98259","c1794c","cf8b5e")),ROC)
                o.face([q[1],q[0],t(a,z-.088,ray(a)),t(b,z-.088,ray(b))],"814831",ROC)
        if i==-100 or i==-95:
            k=a if i==-100 else b
            pts=[t(k,10.48),t(k,10.48,re(k)),t(k,14.55,re(k)),t(k,14.55)]
            lot.face(pts if i==-100 else pts[::-1],OCRE,ROC)
        if max(ri(a),ri(b))>108.25:
            haut(-.009,lambda _:107.921,ri)
        if i==35:
            haut(30.,ri,lambda _:116.)
            haut(30.,lambda _:128.,re)
            haut(26.9,lambda _:116.,lambda _:128.)
            u,v=orientation(radians(i))
            p=P()
            q=p+v*116.*cos(radians(2.5))+Y*30.
            a0=p+v*125.973+Y*26.9
            lot.vol(a0,q,9.996,main=False,joues=True)
            for s,k in ((-1,a),(1,b)):
                lot.face([t(k,y,w) for w,y in ((116.,26.9),(116.,30.),(128.,30.),(128.,26.9))],BRUN)
                lot.o.poutre(t(k,30.,116.),t(k,30.,128.),.168,CRAIE,GRÈS)
                lot.lampe(p+u*s*4.388+Y*27.936+v*126.71,u,.773)
            lot.bloc(p+v*127.704+Y*28.44,(11.17,3.126,.294),NOYER,GRÈS,u)
            for j in range(-12,13):
                q=p+v*127.523+u*(.401*j)+Y*28.221
                pale(o,q,u,Y,.174,2.13,FLAMME,LAMPE)
                o.bloc(q+u*.181,(.103,2.573,.146),FERME,FER,equerre(u))
        else:
            haut(30.,ri,re)
        if abs(i)==175:
            k=a if i<0 else b
            lot.face([t(k,-.76),t(k,-.76,re(k)),t(k,30.,re(k)),t(k,30.)],BRUN,ROC)
        if abs(i)<=65 and i!=35:
            for j in range(5):
                p=autour(r.uniform(a1,b1),r.uniform(127.46,131.26),30.)
                e=r.uniform(.123,.487)
                d.boule(p,(e,.38*e,e*.704),r.choice((CRAIE,OCRE,GRES)),ROC,6,3)
    # Jambages de la gorge sèche. Les failles restent sous les axes.
    for s in (-1,1):
        for j in range(25):
            x=s*(9.794+j*3.696)
            for c in (-1,1):
                z=180.+5.*sin(.033*x)+c*r.uniform(19.2,25.32)
                e=r.uniform(2.3,4.212)
                h=(abs(z-180.-5.*sin(.033*x))-17.)/13.
                y=20.*h*h*(3.-2.*h)-18.732
                lot.fut(P(x,-20.56,z),P(x+c*.798,y,z),e,.79*e,r.choice((OCRE,GRES,BRUN)),ROC,7)
                lot.fut(P(x+c*.798,y-.27,z),P(x+c*.921,y+.42,z),e*.81,e*.723,ROSE,ROC,7)


def construire_cour(g):
    lot=Lot(g,"cuve","Cour")
    dallage(lot)
    mosaique(lot)
    cour_basse(lot)
    lot.ajouter()
    lot=Lot(g,"source","Source")
    source(lot)
    lot.ajouter()
    lot=Lot(g,"rebord","Canyon")
    couronne(lot)
    ressauts(lot)
    lot.ajouter()


def brasier(lot,p,u,haut=2.473,fort=False):
    """Réflecteur de cuivre et cage ajourée, sans entourage de lumière répété."""
    o,d=lot.o,lot.d
    q=p+Y*haut
    lot.fut(p,q,.362,.192,NOYER,GRÈS,9)
    for h,e,a,t in ((.194,.407,.589,BRUN),(.446,.177,.483,ROSE),
                    (haut-.405,.187,.273,OR),(haut-.309,.076,.307,BRUN)):
        disque(o,p+Y*h,Y,a,e,t,GRÈS,9)
    o.fut(q-Y*.27,q+Y*.018,.256,.568,CUIVRE_VIEUX,CUIVRE,9)
    for j in range(9):
        v=radial(j*tau/9.)
        d.poutre(q+v*.533,q+v*.631+Y*.411,.047,OR,LAITON)
        if j%3==0:
            t=q+v*.179
            o.fut(t,t+Y*(.653+.174*sin(j))+u*.121,.187,.012,FLAMME,LAMPE,6)
    anneau(o,q+Y*.346,X,Z,.616,.039,BRUN,FER,18)
    disque(o,q+Y*.061,Y,.567,.122,OR,LAITON,9)
    if fort:
        lot.g.eclairer(q+Y*.497,FLAMME,8.448,1.975,.136)


def banc(lot,p,u):
    v=u.cross(Y)
    for s in (-1,1):
        t=p+u*s*1.373
        lot.o.bloc(t+Y*.217,(.392,.437,.644),BRUN,GRÈS,equerre(u))
        lot.o.bloc(t+Y*.061,(.493,.124,.771),ROSE,GRÈS,equerre(u))
        t=t-v*.247
        lot.o.poutre(t+Y*.42,t-v*.126+Y*1.167,.134,BRUN)
        disque(lot.d,t-v*.106+Y*1.164,Y,.119,.122,OR,LAITON,8)
    lot.bloc(p+Y*.496,(3.974,.162,.792),CRAIE,GRÈS,u)
    lot.bloc(p+Y*.919-v*.347,(3.327,.344,.132),CHENE,BOIS,u)
    for j in range(-4,5):
        disque(lot.d,p+Y*.917-v*.266+u*(j*.344),v,.126,.053,OR,LAITON,4)


def cour_basse(lot):
    for s in (-1,1):
        for j in (29,54,126,151):
            a=radians(s*j)
            u,v=orientation(a)
            p=P()+v*33.817
            banc(lot,p,u)
            for m in (-1,1):
                brasier(lot,p+u*m*3.082,u,1.936,fort=m*s==1)
            for ray,w,c in ((3.12,.241,BRUN),(3.398,.147,OR)):
                for k in range(13):
                    t,w1=(a+pi*.196+i*.04678 for i in (k,k+1))
                    # Frise autour du socle, entièrement dans l'épaisseur des tesselles.
                    d1,d2=v*cos(t-a)+u*sin(t-a),v*cos(w1-a)+u*sin(w1-a)
                    q=p+Y*.016
                    lot.o.face([q+d1*ray,q+d2*ray,q+d2*(ray+w),q+d1*(ray+w)],c,ÉMAIL)
        for z in (-77.,-55.,53.,78.):
            brasier(lot,P(s*5.31,0.,z),X,2.973,fort=True)
        for x in (-66.,65.):
            brasier(lot,P(x,0.,s*5.427),Z,2.797,fort=True)
    # Paliers d'attente et contreforts contre la moitié non bâtie.
    for s in (-1,1):
        for j in (113,122,131,140):
            a=radians(s*j)
            u,v=orientation(a)
            p=P()+v*102.127
            for m in (-1,1):
                t=p+u*(m*5.242)
                lot.poteau(t,9.938,.876,GRES)
                lot.bloc(t+v*3.878+Y*5.817,(2.396,11.771,6.574),OCRE,GRÈS,u)
            cintre(lot.o,p+Y*6.721,u,-v,4.832,3.722,.831,1.632,CRAIE,n=17,claveaux=True,cle=.261)
            lot.bloc(p+Y*11.393+v*2.83,(12.388,.773,7.815),ROSE,GRÈS,u)
            lot.bloc(p+Y*11.782+v*2.83,(12.718,.24,7.978),BRUN,GRÈS,u)
            banc(lot,p+v*3.12,u)
            lot.lampe(p+Y*7.554,u,1.496)
            lot.o.poutre(p+Y*7.917,p+Y*10.969,.055,BRUN,FER)
            for m in (-1,1):
                brasier(lot,p+u*(m*4.68)-v*2.218,u,2.372)
                lot.o.bloc(p+u*(m*4.868)+v*.3+Y*12.971,(1.323,2.058,1.323),BRUN,GRÈS,equerre(u))
            disque(lot.o,p+Y*11.448-v*1.163,-v,.719,.229,OR,LAITON,9)


def ressauts(lot):
    """Contreforts d'érosion de plusieurs assises devant l'entrée de la faille."""
    r=lot.r
    for s in (-1,1):
        for j in range(10):
            a=radians(s*(169.741-j*4.631))
            u,v=orientation(a)
            e=r.uniform(3.76,6.712)
            h=r.uniform(6.41,23.86)
            p=P()+v*(132.31+r.uniform(-.661,.993))
            profils=[]
            for k,(y,w) in enumerate(((-1.424,1.261),(.27*h,1.177),(.372*h,.876),
                                        (.693*h,.959),(.893*h,.798),(h,.737))):
                q=p+Y*y+u*(.787*sin(k*1.719+j))
                profils.append([q+(u*cos(t)+v*sin(t))*e*w*r.uniform(.922,1.089)
                                for t in (l*pi/6 for l in range(7))])
            for k,(f,g) in enumerate(zip(profils,profils[1:])):
                ton=(BRUN,GRES,ROSE,OCRE,GRES)[k]
                for i in range(6):
                    lot.face([f[i],g[i],g[i+1],f[i+1]],melange(ton,r.uniform(.849,1.098)),ROC)
            for i in range(6):
                lot.face([p+Y*h-v*2.9,profils[-1][i],profils[-1][i+1]],"d19067",ROC)
