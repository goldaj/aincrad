"""Logis de grès, appartements de l'ouest, chambres et terrasse à ciel ouvert."""
# ruff: noqa: F403,F405
from stachion_galey_ouvrage import *
from math import tan


def etoffe(lot,p,u,l,h,col=ROUGE):
    v=u.cross(Y)
    o,d=lot.o,lot.d
    q=p+Y*h*.5
    o.poutre(q-u*l*.653,q+u*l*.653,.098,OR,LAITON)
    seq=[]
    for i in range(10):
        a,b=(j/9.-.5 for j in (i,i+1))
        t=sin(i*2.08)*.098
        c=p+u*l*a+v*t
        seq.append((c+Y*h*.498,c-Y*(h*(.626-abs(a)*.281))))
    for j in range(9):
        a,b=seq[j]
        c,e=seq[j+1]
        o.face([a,b,e,c],OR if j in (0,8) else melange(col,1.+.118*sin(j*2.34)),ÉTOFFE)
        for t in (0.,.916):
            pale(d,(a.lerp(b,t)+c.lerp(e,t))*.5+v*.013,u,Y,l/8.9,.073,OR,ÉTOFFE)
    for k in (0,1):
        losange(o,p+v*.116,u,l*(.286-.096*k),h*(.334-.096*k),OR,.053,ÉTOFFE)


def parement(lot,p,u,n,largeur,niveaux=4,porte=None,sans=(),ton=ROSE):
    """p sur le nu du mur, entraxe des travées déduit de la largeur."""
    o,d=lot.o,lot.d
    v=u.cross(Y)
    pas=largeur/n
    h=niveaux*5.
    for y,c,e,g in ((.233,BRUN,.455,.58),(.77,ton,.567,.264),(h-.663,OCRE,.211,.258),
                    (h-.401,BRUN,.187,.546),(h-.182,CRAIE,.309,.729)):
        for a,b in ([(0.,largeur)] if not porte or y>4.5 else
                     [((porte[0]-porte[1]/2-largeur/2)*.5,largeur/2+porte[0]-porte[1]/2),
                      ((porte[0]+porte[1]/2+largeur/2)*.5,largeur/2-porte[0]-porte[1]/2)]):
            o.bloc(p+u*a+v*.126+Y*y,(b,e,g),c,GRÈS,equerre(u))
    for j in range(1,niveaux):
        o.bloc(p+v*.061+Y*(j*5.-.219),(largeur,.311,.464),BRUN,GRÈS,equerre(u))
        o.bloc(p+v*.118+Y*(j*5.-.042),(largeur,.12,.527),ton,GRÈS,equerre(u))
    for i in range(n):
        pos=(i+.5-.5*n)*pas
        q=p+u*pos
        for s in (-1,1):
            if porte and abs(pos+s*(pas*.5-.24)-porte[0])<porte[1]*.5+.328:
                continue
            t=q+u*(s*(pas*.5-.24))+v*.187
            o.bloc(t+Y*(h*.498),(.445,h*.98,.392),ton,GRÈS,equerre(u))
            for e in (.216,.91):
                d.bloc(t+Y*e,(.504,.293,.471),BRUN,GRÈS,equerre(u))
        for j in range(niveaux):
            if (i,j) in sans or (not j and porte and abs(pos-porte[0])<porte[1]/2+pas*.437):
                continue
            t=q+Y*(j*5.+2.528)
            k=i*5+j*3+round(p.x)+round(p.z)
            if j in (1,2) and k%7==3:
                etoffe(lot,t+v*.271,u,1.77,3.54,(LAPIS,ROUGE,EAU)[k%3])
            else:
                nb=2 if pas>5.63 and j%2==1 else 1
                for m in ((-1,1) if nb==2 else (0,)):
                    fenetre(lot,t+u*(m*.841),u,1.114 if nb==2 else 1.777,2.284,k+m)
                if i%2==j%2:
                    cintre(o,t+Y*1.299+v*.186,u,v,1.44 if nb==2 else 1.07,
                           .739,.22,.393,CRAIE,n=8,claveaux=True,cle=.085)
            for s in (-1,1):
                o.bloc(t+u*(s*pas*.287)+Y*2.06+v*.275,(.221,.367,.351),ton,GRÈS,equerre(u))
    if porte:
        ornement(lot,p+u*porte[0],u,porte[1],4.183)
        for s in (-1,1):
            lot.applique(p+u*(porte[0]+s*(porte[1]*.5+.814))+v*.312+Y*2.728,u,1.341)


def ailes(lot):
    # Plans tangents à l'hémicycle. Le même pas commande pose, saillies et fenêtres.
    for s in (-1,1):
        for j in range(9):
            a=radians(s*(20+6*j))
            u,v=orientation(a)
            p=P()+v*95.
            l=190.*tan(radians(3.))
            lot.bloc(p+v*7.+Y*9.926,(l,20.148,14.),GRES,GRÈS,u)
            parement(lot,p,u,2,l,ton=ROSE if j%3 else OCRE)
            for f in (-1,1):
                q=p+u*(f*l*.5)
                lot.o.face([q+Y*20.,q+Y*20.+v*14.,q+Y*20.+v*14.+u*(f*.772)],GRES,GRÈS)
            lot.garde(p-u*(l*.5)+Y*20.,p+u*(l*.5)+Y*20.,.333,.353)
            if j in (1,5,8):
                tour(lot,p-v*.77,2.923,21.34 if j==5 else 19.041,ROSE)
            else:
                lot.poteau(p-v*1.912,8.118,.463)
                for f in (-1,1):
                    cintre(lot,p+u*(l*.25*f)-v*1.91+Y*6.92,u,-v,2.247,1.96,.417,.83,CRAIE,n=10)
                lot.o.bloc(p-v*1.374+Y*9.112,(l,.432,2.941),BRUN,GRÈS,equerre(u))
    # Les extrémités sud restent distinctes de la porte et de sa galerie.
    lot.bloc(P(97.42,9.992,0.),(16.84,20.016,48.),GRES)
    parement(lot,P(89.),Z,8,48.)
    parement(lot,P(97.42,0.,24.),X,3,16.84)
    for z in (-24.,24.):
        tour(lot,P(90.4,0.,z),4.013,20.199,ROSE)
        tour(lot,P(-88.21,0.,z),3.672,19.497,OCRE)
    for s in (-1,1):
        tour(lot,P(s*29.974,0.,-87.61),4.297,23.135)
    for j in range(7):
        z=-18.+6.*j
        lot.poteau(P(84.61,0.,z),5.574,.621,OCRE)
        if j<6:
            cintre(lot.o,P(84.61,3.982,z+3.),Z,-X,2.701,1.38,.312,.964,CRAIE,n=11,claveaux=True)
        if j%2:
            lot.applique(P(84.006,2.634,z),Z,1.149)
    lot.salle(83.76,89.27,-18.68,18.68,5.91,.413,TERRE_CUITE)
    lot.garde(P(83.99,5.91,-18.49),P(83.99,5.91,18.49))


def tapis(lot,p,u,l,L,col=ROUGE):
    v=u.cross(Y)
    for i,t in enumerate((BRUN,OR,col)):
        pale(lot.o,p+Y*(.013+.005*i),u,-v,l-.173*i,L-.173*i,t,ÉTOFFE)
    count=int((L-.52)/1.104)
    for s in (-1,1):
        for i in range(count):
            q=p+Y*.031+u*(s*(l*.5-.31))+v*((i-(count-1)*.5)*(L-.591)/count)
            lot.d.face([q-u*.086,q+v*.454,q+u*.086,q-v*.454],LIN,ÉTOFFE)
    for j in (0,1,2,3):
        q=p+Y*(.028+.004*j)
        e=.361-.069*j
        lot.o.face([q-u*l*e,q+v*L*e,q+u*l*e,q-v*L*e],(OR,LAPIS,LIN,col)[j],ÉTOFFE)


def table(lot,p,u,l,L,h=.852):
    v=u.cross(Y)
    lot.c.bloc(p+Y*h*.5,(l,h,L),NOYER,PLEIN,equerre(u))
    lot.o.bloc(p+Y*(h-.139),(l-.083,.147,L-.083),NOYER,BOIS,equerre(u))
    for i in range(6):
        lot.o.bloc(p+Y*(h-.036)+v*((i-2.5)*L/6.),(l,.072,L/6.-.009),
                   melange(CHENE,.862+.181*sin(2.4*i)),BOIS,equerre(u))
    for s in (-1,1):
        for m in (-1,1):
            q=p+u*((l*.5-.136)*s)+v*((L*.5-.127)*m)
            lot.o.fut(q,q+Y*(h-.162),.083,.113,BRUN,BOIS,8)
            disque(lot.d,q+Y*.136,Y,.109,.089,OR,LAITON,8)
        lot.o.bloc(p+v*((L*.5-.02)*s)+Y*(h-.101),(l,.042,.034),OR,LAITON,equerre(u))


def cruche(lot,p,e,col):
    for y,h,a,b,c in ((0.,.264,.131,.253,col),(.251,.132,.264,.217,col),
                       (.381,.162,.213,.093,col),(.532,.053,.103,.119,OR)):
        lot.d.fut(p+Y*(y*e),p+Y*((y+h)*e),a*e,b*e,c,ÉMAIL,12)
    disque(lot.d,p+Y*.587*e,Y,.092*e,.006,NOYER,ÉMAIL,12)
    anneau(lot.d,p+X*.209*e+Y*.401*e,X,Y,.122*e,.024*e,OR,LAITON,12,rayon_v=.144*e)


def chambre(lot):
    o,d=lot.o,lot.d
    # Une vraie ouverture au couchant, au travers de la paroi taillée.
    for z in (12.52,16.25,19.98):
        q=P(-112.666,12.493,z)
        bati(o,q,-Z,2.811,3.194,CHENE,.132,.242,BOIS)
        treillis(o,q-X*.352,-Z,2.497,2.94,6,NOYER,.043)
        for s in (-1,1):
            t=q+Z*1.462*s
            etoffe(lot,t+X*.306,-Z,.587,3.566,LAPIS)
            o.bloc(t+X*.166+Y*1.793,(.26,.162,.259),OR,LAITON)
        lot.c.bloc(q-X*.356,(.057,3.067,2.522),BRUN)
        o.bloc(q+X*.081-Y*1.516,(.739,.132,2.856),CRAIE,GRÈS)
    tapis(lot,P(-104.617,10.,16.8),X,8.712,10.384,LAPIS)
    for j in (0,1):
        p=P(-97.347,10.,13.244+j*6.69)
        lot.bloc(p+Y*.263,(4.187,.524,2.317),NOYER,BOIS)
        o.bloc(p+Y*.666,(4.141,.288,2.223),LIN,ÉTOFFE)
        o.bloc(p-X*.654+Y*.804,(2.842,.149,2.31),EAU if j else ROUGE,ÉTOFFE)
        for m in range(5):
            q=p-X*1.921+Y*.91+X*(m*.509)
            o.poutre(q-Z*1.134,q+Z*1.134,.034,OR,ÉTOFFE)
        for s in (-1,1):
            o.boule(p+X*1.414+Z*s*.512+Y*.928,(.464,.162,.516),LIN,ÉTOFFE,11,6)
            for f in (-1,1):
                q=p+Z*s*1.084+X*f*2.012
                o.fut(q,q+Y*2.764,.089,.073,BRUN,BOIS,9)
                o.boule(q+Y*2.769,(.114,.133,.119),OR,LAITON,7,5)
                o.bloc(q-X*f*.11+Y*1.668,(.144,2.097,.158),OCRE,ÉTOFFE)
        o.bloc(p+Y*2.697,(4.437,.121,2.556),NOYER,BOIS)
        o.bloc(p+Y*2.77,(4.357,.106,2.491),ROUGE,ÉTOFFE)
        for s in (-1,1):
            o.bloc(p+Z*s*1.224+Y*2.546,(4.417,.217,.078),OR,ÉTOFFE)
    table(lot,P(-96.014,10.,16.61),X,1.266,2.366)
    lot.lampe(P(-96.11,11.337,16.553),Z,.87)
    for z in (11.992,20.337):
        p=P(-109.166,10.,z)
        table(lot,p,Z,3.888,1.417)
        cruche(lot,p+Y*.852+Z*.723,.91,EAU)
        for i in range(4):
            q=p+Y*(.919+.133*i)+Z*(-1.144+i*.074)
            o.bloc(q,(.569,.127,.827),(BRUN,LAPIS,ROUGE,CHENE)[i],BOIS)
            d.bloc(q-X*.018,(.568,.097,.795),LIN,ÉTOFFE)
            d.bloc(q+X*.291,(.019,.051,.391),OR,LAITON)
        table(lot,p+X*1.263,X,.743,.737,.574)
        lot.lampe(p+Y*1.411+Z*1.484,X,.836)
    for x in (-97.21,-101.48,-105.65,-110.09):
        etoffe(lot,P(x,12.536,23.47),-X,2.267,3.522,ROUGE if x<-103 else LAPIS)
    for x in (-99.,-106.,-110.):
        o.bloc(P(x,14.481,16.508),(.288,.482,14.469),NOYER,BOIS)
    ornement(lot,P(-103.,10.,9.318),X,2.982,3.799)
    lot.lampe(P(-103.51,13.114,16.46),X,1.572,FLAMME,2.838,11.44)
    o.poutre(P(-103.51,13.582,16.46),P(-103.51,14.689,16.46),.055,BRUN,FER)


def escalier_logis(lot,x,z0,z1,h,entre_axe,largeur,n,paroi=.316):
    """Trémies et alternance des volées d'un escalier à retours."""
    ep=largeur*.5
    trous=[]
    for j in range(n):
        xx=x-entre_axe*(j%2)
        a,b=(z1,z0) if j%2 else (z0,z1)
        lot.vol(P(xx,h*j,a),P(xx,h*(j+1),b),largeur,joues=True)
        trous.append((xx-ep,xx+ep,z0,z1))
        for s in (-1,1):
            t=xx+s*(ep+paroi*.5)
            lot.bloc(P(t,(j+.5)*h,(a+b)*.5),(paroi,h,z1-z0),ROSE)
            lot.o.bloc(P(t,j*h+1.182,(a+b)*.5),(paroi+.109,.13,z1-z0),BRUN,BOIS)
        # Protection au droit de la colonne d'escalier à l'étage d'arrivée.
        lot.garde(P(xx-ep,h*(j+1),a),P(xx+ep,h*(j+1),a))
        lot.applique(P(xx+ep-.034,j*h+3.312,(a+b)*.5),Z,1.016)
    return trous


def ouest(lot):
    o=lot.o
    lot.paroi(P(-81.),-Z,48.,20.,.624,((17.3,4.1,0.,4.183),))
    lot.paroi(P(-113.2),Z,48.,20.,.868,[(z,2.52,10.993,13.993) for z in (12.52,16.25,19.98)])
    for s in (-1,1):
        lot.paroi(P(-97.1,0.,24.*s),X*s,32.28,20.,.648)
    parement(lot,P(-80.687),-Z,8,48.,porte=(17.3,4.1),sans=((7,0),))
    parement(lot,P(-97.1,0.,24.336),X,5,32.28)
    trous=escalier_logis(lot,-92.,-14.,1.,5.,5.,3.3,4)
    for i,ouverture in enumerate(trous):
        lot.salle(-113.256,-80.736,-24.19,24.19,5.*(i+1),ouvertures=(ouverture,))
    # Les flancs des volées à l'étage. La largeur résiduelle entre deux
    # joues est absorbée dans le mur continu et ne devient pas un piège.
    lot.bloc(P(-94.5,9.948,-6.5),(1.68,19.876,15.),BRUN)
    for x in (-89.994,-99.01):
        lot.bloc(P(x,9.957,-6.5),(.386,19.915,15.),BRUN)
    for j in range(4):
        h=j*5.
        lot.paroi(P(-97.1,h,-20.4),X,32.039,4.999,.327)
        lot.paroi(P(-97.1,h,5.641),-X,32.,4.809,.372,
                  [(5.9,3.,0.,3.845)] if j==2 else [])
        lot.paroi(P(-106.228,h,-7.416),-Z,25.628,4.997,.311)
        if j==2:
            lot.paroi(P(-100.023,h,-4.013),Z,19.338,4.979,.318)
            lot.paroi(P(-97.1,h,9.),X,31.7,4.714,.43,[(-5.9,3.,0.,3.799)])
            lot.paroi(P(-93.134,h,16.411),Z,14.67,4.821,.442)
            for x in (-104.706,-101.284):
                lot.paroi(P(x,h,7.237),Z,3.376,4.713,.375)
            tapis(lot,P(-103.,h,-4.03),X,3.106,17.886,"753344")
            lot.applique(P(-105.979,h+2.661,-4.83),-Z,1.21)
            lot.applique(P(-100.304,h+2.661,2.36),Z,1.21)
        else:
            lot.paroi(P(-101.348,h,-4.343),Z,19.696,4.961,.356)
        # Couloirs latéraux fermés au-delà de chaque palier.
        if j>0:
            lot.paroi(P(-87.302,h,-7.381),Z,25.581,4.978,.391)
        for z,s in ((-20.153,1),(5.359,-1)):
            for x in (-96.971,-91.818):
                etoffe(lot,P(x,h+2.498,z),s*X,2.187,3.612,(ROUGE,LAPIS,EAU,OCRE)[j])
            lot.applique(P(-94.359,h+2.718,z),s*X,1.368)
            for x in (-99.891,-88.71):
                lot.poteau(P(x,h,z-s*.07),4.741,.249,OCRE)
        for x in (-98.067,-88.283):
            o.bloc(P(x,h+4.553,-7.187),(.209,.331,25.513),NOYER,BOIS)
    tapis(lot,P(-89.448,0.,-17.192),Z,3.354,14.706)
    for m in (-1,1):
        x=-85.2+m*1.781
        lot.paroi(P(x,-9.,.5),Z,27.,13.832,.365)
        for j in range(5):
            z=-10.+4.926*j
            if (j%2)*2-1==m:
                lot.applique(P(x-m*.234,1.641-(z+13.)/3.,z),Z*m,1.11)
    lot.paroi(P(-85.2,0.,14.),-X,3.874,4.71,.411)
    ornement(lot,P(-85.2,0.,-13.),-X,3.089,3.87)
    lot.vol(P(-85.2,-9.,14.),P(-85.2,0.,-13.),3.2,joues=True)
    chambre(lot)
    # Couverture de l'escalier, porte vers le nord et garde mesurée sur cour.
    lot.garde(P(-81.024,20.,-23.948),P(-81.024,20.,23.948),.333,.319)
    for z in (-23.871,23.871):
        lot.garde(P(-113.04,20.,z),P(-81.018,20.,z),.333,.319)
    for x in (-98.832,-95.162):
        lot.paroi(P(x,20.,-8.492),Z,19.817,3.853,.368)
    lot.paroi(P(-97.,20.,1.313),-X,3.671,3.853,.364)
    lot.paroi(P(-97.,20.,-18.42),-X,4.074,3.853,.416,[(0.,2.565,0.,3.18)])
    lot.salle(-99.357,-94.688,-19.102,1.924,24.035,.311,OCRE)
    ornement(lot,P(-97.,20.,-18.65),-X,2.565,3.18)
    lot.applique(P(-98.587,22.58,-16.923),-Z,.836)
    lot.vol(P(-108.,20.,17.),P(-108.,30.,-15.),3.176,joues=True)
    for z in (9.,1.,-7.,-14.):
        lot.poteau(P(-108.,20.,z),(17.-z)*10./32.-.341,.499)
    lot.salle(-118.97,-106.393,-19.822,-15.,30.014,.497,ROSE)
    lot.garde(P(-114.64,30.,-19.629),P(-106.569,30.,-19.629))
    lot.garde(P(-106.569,30.,-19.8),P(-106.569,30.,-15.))
    lot.garde(P(-114.64,30.,-15.159),P(-109.547,30.,-15.159))
    for j in range(13):
        for x in (-88.393,-104.012,-112.471):
            pale(o,P(x,20.009,3.487*j-20.87),X,-Z,1.941,3.432,melange(ROSE,.889+.125*sin(j*3.23)),ROC)


def construire_logis(g):
    lot=Lot(g,"hemicycle","Ailes")
    ailes(lot)
    lot.ajouter()
    lot=Lot(g,"couchant","Couchant")
    ouest(lot)
    lot.ajouter()
