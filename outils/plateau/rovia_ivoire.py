"""Les deux jardins des sources en aval des salons de Yofel."""
from rovia_yofel import (ALBATRE,IVOIRIN,AZUR,NACRE,FER_DORE,GRANIT,LEAD,
                         parapet,lampion,terrasse,pose,cypres,REZ,TOITS,HAUT)
from rovia_sylvain import *
from rovia_loggias import ALCOVE
from rovia_ogives import trefle,fleche


ARDOISE="46536b"
VERGER=("476537","47845c","739743","77a944")
BLANC="e0e5e3"
PLOMB="465463"
VIOLET="a76cad"
MOUSSE="4b6044"


def bord(x,z,y=0.):
    return point(2610.+x,y,2690.+z)


def bassin_circulaire(g,o,c,p,u,v,a,h,r):
    """Le bec est aligné sur la margelle. L'eau tombe dans le lac."""
    axes=equerre(u)
    base=p+Y*h
    for lot in o,c:
        lot.bloc(p+Y*(h*.5)-v*.684,(a*2.7,h,2.733),NACRE,BLOC,axes)
        lot.bloc(base-Y*.837-v*.132,(a*3.039,.592,2.794),IVOIRIN,GRÈS,axes)
        lot.bloc(base-Y*.463-v*.018,(a*3.215,.229,3.027),BLANC,GRÈS,axes)
    for s in (-1,1):
        pilier=base+u*s*(a*1.22)
        for lot in o,c:
            lot.fut(pilier-Y*h,pilier+Y*.927,.811,.684,ALBATRE,GRÈS,14)
            lot.fut(pilier+Y*.417,pilier+Y*.73,.943,.943,BLANC,GRÈS,14)
        for y in (.12,.91):
            disque(o,pilier+Y*y,Y,.769,.147,FER_DORE,LAITON,14)
        poterie(g,c,pilier+Y*.962,angle(v),r,1.732,1 if s==1 else 4)
        ramee(g,pilier+v*.54+Y*.624,angle(v),r,1,1.377,1.629,241)
    for j in range(7):
        a0=base-v*.277+Y*.354+u*(j-3)*a*.257
        o.fut(a0-Y*.557,a0+Y*.36,.071,.053,PLOMB,FER,8)
    q=base+v*1.046
    o.bloc(q-Y*.173,(a*1.662,.288,1.824),BLANC,GRÈS,axes)
    for s in (-1,1):
        o.bloc(q+u*s*a*.86+Y*.177,(.237,.749,2.003),NACRE,GRÈS,axes)
        o.bloc(q+u*s*a*.86+Y*.418,(.261,.107,1.992),FER_DORE,LAITON,axes)
    o.bloc(q+Y*.046,(a*1.614,.089,1.932),"6fcac8",ÉMAIL,axes)
    rideau(g,p+v*1.848,angle(v),h+.037,1.38*a,1.911,r)
    for j in range(11):
        q=p+u*r.uniform(-a*2.,a*2.)+v*r.uniform(4.4,8.489)+Y*.026
        if abs((q-p).dot(u))<a*.87:continue
        g.pose("jardins","Nenuphar%d"%r.randrange(3),q,angle(v)+j*.377,r.uniform(.79,1.794),127)


def terrasses(g,o,c,s,r):
    """Les arcs de soutènement baignent sous l'escalier des salons."""
    u=X*s
    v=Z
    h=10.14
    a=bord(42.476*s,145.336,h)
    # Trois serres basses renfoncées sous le tablier en marbre.
    terrasse(o,c,a-v*9.471,31.782,19.212,1.344)
    # Poser le seuil dans la feuillure des deux dalles. Les gabarits de
    # chaque perron laissent de la place à la contremarche côté rue.
    joint=a-v*18.813+Y*.018
    pavage(o,c,joint,5.047,2.371,NACRE,ep=.147)
    for k in (-1.,1.):
        o.bloc(joint+Z*k*.663+Y*.007,(5.039,.028,.058),AZUR,ÉMAIL)
    parapet(g,o,c,a-v*.415,X,29.859)
    for s0 in (-1.,1.):
        # Contreforts latéraux et chaînage sous le garde-corps.
        b=a+X*14.971*s0-Z*9.711
        for lot in o,c:
            lot.bloc(b-Y*4.468,(1.342,8.729,18.912),NACRE,BLOC)
        for k in range(3):
            q=b+Z*((k-1)*6.126)+X*s0*.693
            for lot in o,c:
                lot.fut(q-Y*9.173,q+Y*.189,1.311,.789,ALBATRE,GRÈS,9)
            disque(o,q-Y*1.429,Y,1.146,.422,BLANC,GRÈS,9)
            ramee(g,q+X*s0*.441,angle(-Z*s0),r,4,1.421,2.447,298)
        parapet(g,o,c,a-v*9.824+X*15.016*s0,Z,18.729)
        t=a-v*5.887+X*11.732*s0
        for lot in o,c:
            lot.fut(t-Y*.092,t+Y*.597,2.432,2.431,GRANIT,GRÈS,16)
        disque(o,t+Y*.502,Y,2.499,.174,IVOIRIN,GRÈS,16)
        disque(o,t+Y*.573,Y,2.293,.179,MOUSSE,BLOC,15)
        arbre(g,c,t+Y*.537,angle(v)+s0*1.497,1.451,2,1.029)
        for j in range(11):
            a0=t+Y*.628+radial(j*.572)*1.858
            couleur(g,a0,j*.57,r,.981,j%5)
        for z in (2.,8.,14.292):
            poterie(g,c,a+X*13.957*s0-v*z,r.random()*tau,r,r.uniform(1.11,1.633))
    for j in range(4):
        t=a+X*(j-1.5)*9.954-v*.443
        for lot in o,c:
            lot.bloc(t-Y*5.679,(1.844,10.89,3.086),NACRE,BLOC)
            lot.bloc(t-Y*4.817,(2.21,.524,3.653),IVOIRIN,GRÈS)
            lot.bloc(t-Y*7.315,(2.284,.346,3.57),BLANC,GRÈS)
        cle=t-Y*.959+v*1.574
        disque(o,cle,v,.623,.186,NACRE,GRÈS,14)
        disque(o,cle+v*.129,v,.527,.097,AZUR,ÉMAIL,14)
        rosace(o,cle+v*.203,X,Y,.447,FER_DORE,LAITON,7)
        for k in (-1,1):
            q=t+X*k*.658+v*1.517
            o.fut(q-Y*9.098,q-Y*1.192,.264,.217,ALBATRE,GRÈS,9)
            ramee(g,q+Y*.021,.0,r,3 if k>0 else 6,.87,1.58,313)
        if j==3:break
        q=t+X*4.977-Y*5.331
        for k in range(2):
            b=q+v*(.532-k*2.476)
            cintre(o,b,X,v,3.967,3.773,.591,2.606,ALBATRE,GRÈS,23,claveaux=True,cle=.124)
            cintre(o,b+v*1.143,X,v,3.867,3.687,.134,.429,FER_DORE,LAITON,23)
        b=q-v*6.138
        o.bloc(b,(10.,10.516,.871),ALCOVE,BLOC)
        c.bloc(b+v*.139,(10.,10.516,.834),ALCOVE,PLEIN)
        for l in range(8):
            f=b+v*.457+X*(l-3.5)*1.093
            o.fut(f-Y*4.859,f+Y*4.425,.067,.067,FER_NOIR,FER,8)
            o.poutre(f-Y*1.766,f+Y*.477+X*.621,.043,FER_DORE,LAITON)
        for n in range(3):
            f=t+v*.117+X*(2.+n*3.017)+Y*.738
            ramee(g,f,.0,r,r.choice([1,4,5,7]),1.478,1.77,295)
        g.eclairer(q-v*1.77,"80e2e8",6.512,1.137)
    # Trois massifs de buis devant le déversoir de la fontaine.
    a=bord(20.212*s,152.327,1.)
    bassin_circulaire(g,o,c,a,u,v,1.655,5.365,r)
    for j in range(6):
        x=16.247+j*2.095
        z=141.926+1.949*sin(j*.849)
        q=bord(x*s,z,4.529+1.461*cos(j*.589))
        banquette(g,q,Z,3.467,6.426,4.37,r,True)
        if j in (0,5):arbre(g,c,q-Z*1.167-Y*.721,1.191*j,1.266,2,1.047)
    for j in range(5):
        h0=6.294+.76*j
        p=bord(s*20.27,149.618-j*4.697,h0)
        for lot in o,c:
            lot.bloc(p-Y*5.461,(6.127,10.922,6.019),NACRE,BLOC)
        o.bloc(p+Y*.067,(5.522,.17,6.177),"61979f",ÉMAIL)
        for k in (-1,1):
            q=p+X*2.86*k
            o.bloc(q+Y*.317,(.743,.711,6.127),ALBATRE,GRÈS)
            o.bloc(q+Y*.577,(.808,.117,6.129),FER_DORE,LAITON)
            poterie(g,c,q+Y*.646,angle(u),r,1.581,j)
        if j:rideau(g,p+Z*2.957-Y*.796,pi*.5,.833,4.124,.622,r,False)
    terrasse(o,c,bord(s*20.003,120.338,10.011),11.887,12.129,3.131)
    for j in range(3):
        q=bord(s*19.991,126.377,10.011)+X*(j-1)*3.968
        pose(g,"Balustre",q,X,1.121)
        c.bloc(q+Y*.68,(4.01,1.391,.457),ALBATRE,PLEIN)


def lisiere(g,o,c,s,t,r):
    """Travailler la silhouette de l'île sans obstruer le regard des bains."""
    def pres(x,z):
        p=bord(x*s,z)
        p.y=t.hauteur(p.x,p.z)
        return p
    for i in range(84):
        t0=(i+.597+r.uniform(-.231,.237))*pi/88.+.068
        x=sin(t0)*188.
        z=cos(t0)*158.
        u=(X*s*x*.734+Z*z).normalized()
        a=angle(u)
        if z>0. and x<62.38:continue
        if abs(z)<21.:continue
        q=pres(x,z)
        p=q-u*r.uniform(1.48,4.637)
        w=r.uniform(5.771,11.021)
        h=r.uniform(1.591,5.673)+.537*cos(t0*16.)
        d=r.uniform(4.677,8.981)
        if abs(z)>70. and x>=127.2:h+=2.136
        p.y=max(1.,t.hauteur(p.x,p.z))+h*.732
        banquette(g,p,u,w,p.y+2.81,d,r,fleuri=i%4==0)
        if i%4==1:
            groupe(g,q+u*1.721-Y*(q.y+.632),a,(6.971,2.671,4.278),r)
        if i%3==0:
            q0=p-u*2.761
            q0.y=min(q0.y-.874,t.hauteur(q0.x,q0.z)-.351)
            arbre(g,c,q0,a,r.uniform(1.574,2.736),2+i%2,1.08,True,416)
        if i%4==2:
            q0=p+Y*.037
            g.pose("frondes","Canop%d"%r.randrange(7),q0-u*2.142,a,
                   (r.uniform(2.671,4.271),r.uniform(.927,1.623),2.88),361)
    # Trois plans de feuillages de différente densité devant l'horizon.
    # Chaque grand tronc prend sur la terre et non au sommet d'une couronne.
    for j in range(69):
        a=(j+r.random())*pi/69.
        x,z=sin(a)*r.uniform(122.,163.),cos(a)*r.uniform(99.,138.)
        if z>-.5 and x<91.:continue
        if s<0 and (abs(z)<24.788 or (x<113. and abs(z)<46.)):continue
        if x<80. and z>-88.:continue
        if s>0 and abs(z)<20.:z=(-1. if z<0. else 1.)*(24.+abs(z)*.86)
        p=pres(x,z)
        r0=r.uniform(1.028,2.916)
        if p.y<1.217:continue
        if j%5==1:
            chene(g,o,c,p-Y*.163,r.random()*tau,r.uniform(12.37,18.145),r,port=.827)
        elif j%5==0:
            e=r.uniform(1.184,2.244)
            cypres(g,p-Y*.382,a,(e*1.303,e,e*1.303),r.randrange(3))
            c.fut(p-Y*.447,p+Y*6.817,.284*e,.223*e,GRANIT)
        else:arbre(g,c,p-Y*.117,a,r0,j%4,1.137,True,466)
        for k in range(3):
            b=p+radial(k*2.093+a)*r0
            b.y=t.hauteur(b.x,b.z)
            touffe(g,b,r,r.uniform(.824,1.75),a,True)
    # Deux petits vergers au-dessus des loggias. Préserver la porte et l'axe
    # des feux depuis la jetée, même pour les arbres de plein été.
    for x,z,h,k in [(93.161,97.373,1.788,1),(102.383,92.153,2.473,3),
                    (109.657,111.759,2.039,1),(63.912,99.362,1.849,0),
                    (116.393,126.943,1.919,2),(98.45,118.739,1.471,0),
                    (34.717,90.611,1.823,1),(26.191,77.147,1.718,3),
                    (22.082,72.631,1.831,3),(30.061,66.433,1.922,1),
                    (21.153,92.791,1.993,2),(51.481,90.923,2.391,3)]:
        q=pres(x,z)
        arbre(g,c,q-Y*.117,angle(X*s)+x,h,k,1.227,True,412)
        for i in range(4):
            q0=q+radial(i*1.481)*1.511
            q0.y=t.hauteur(q0.x,q0.z)
            couleur(g,q0,r.random()*tau,r,1.283,k)
    for j in range(6):
        x,z=66.664+j*4.947,126.597+r.random()*4.961
        q=pres(x,z)
        if j in (0,5):
            chene(g,o,c,q-Y*.489,angle(X*s)+j,11.347 if j==0 else 8.223,r,.824)
        else:arbre(g,c,q-Y*.272,r.random()*tau,1.487+r.random()*.533,j%4,1.147,True,321)
        banquette(g,q+Z*2.691+Y*.853,Z,5.653,6.311,5.742,r,True)


def ivoire(sortie):
    g=Fabrique("JardinsDuLac004","rovia",sortie)
    t=Relief(sortie)
    for s,k in [(-1,"Ouest"),(1,"Est")]:
        cle="sources_du_lac_"+k.lower()
        o=g.lot(cle,"SourcesDuLac"+k)
        c=g.contact(cle,"TerrasseDesSources"+k)
        r=Random(70807+134*s)
        terrasses(g,o,c,s,r)
        lisiere(g,o,c,s,t,r)
        g.ajouter(cle,o,c)
    g.finir(tuple(bord(0.,0.,14.1)),243.)
