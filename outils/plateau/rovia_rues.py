"""Places et jardins de Rovia. Quatre îlots à découvrir aussi depuis leurs cours."""
from fabrique_blender import *
from rovia_palais import *
from rovia_ponts import paves, duc, PAVES, IVOIRE_PONT, CENTRE, OXYDE
from rovia_place import banc
from rovia_pavillon import colonne, dallage

BORD="c9c4a8"
FROIDE="adb9bc"
YEUX="577887"


def campanile(g,style):
    r=g.r
    o=g.lot("beffrois","Campanile%d"%style,"Beffrois",True)
    p=X*0.
    h=13.8 if style==0 else 10.77
    nb=3 if style==0 else 2
    w=7.677
    v=Y
    col=MURS[style]
    pierre=IVOIRE
    o.bloc(p+Y*h*.5,(w,h,w),col,CHAUX)
    for y,width,ep,ton,mat in [(1.,w+.422,2.,BORD,BLOC),(2.063,w+.54,.266,pierre,GRÈS),
                               (6.056,w+.344,.322,pierre,GRÈS),(h-.616,w+.449,.28,BORD,GRÈS),
                               (h-.246,w+.754,.265,pierre,GRÈS)]:
        o.bloc(p+Y*y,(width,ep,width),ton,mat)
    for i in range(4):
        u=radial(pi*i*.5)
        v=u.cross(Y)
        a=p+v*w*.5
        o.bloc(a-u*(w*.5-.19)+Y*h*.5,(.624,h,.496),pierre,GRÈS,(u,Y,v))
        portail(o,o,a+v*.241,u,2.521,4.528,FONCE,r)
        # Cadrans finement cerclés et aiguilles sur les façades principales.
        q=a+Y*(h*.674)+v*.319
        disque(o,q,v,1.947,.353,pierre,GRÈS,26)
        disque(o,q+v*.217,v,1.729,.121,YEUX,ÉMAIL,39)
        for t in (1.21,1.656,1.841):
            anneau(o,q+v*.314,u,Y,t,.038,OR,LAITON,32)
        for j in range(12):
            b=u*cos(j*pi/6)+Y*sin(j*pi/6)
            o.poutre(q+b*1.324+v*.317,q+b*1.584+v*.317,.059,LIN,GRÈS)
        for b in (u*.91-Y*.168,Y*1.119-u*.759):
            o.poutre(q+v*.378,q+v*.378+b,.11,OR,LAITON)
        disque(o,q+v*.381,v,.164,.149,OR,LAITON)
    for j in range(nb):
        a=p+Y*h
        z=w*.5-j*.314
        hauteur=5.348-j*.217
        for i in range(4):
            u=radial(pi*i*.5)
            v=u.cross(Y)
            q=a+v*(z-.428)
            for s in (-1,1):
                p0=q+u*s*(z-.822)
                o.bloc(p0+Y*(hauteur*.5),(.99,hauteur,.913),col,CHAUX,(u,Y,v))
                colonne(o,p0+v*.501,hauteur*.62,.252,pierre,False)
            colonne(o,q+v*.169,hauteur*.62,.211,pierre,False)
            for x in (-1.,1.):
                cintre(o,q+u*(z-.826)*x*.5+Y*hauteur*.621,u,v,(z-.986)*.5,hauteur*.259,.346,1.014,
                       pierre,GRÈS,15,claveaux=True,cle=.06)
            o.bloc(q+Y*(hauteur-.286),(2.*z,.711,.934),col,CHAUX,(u,Y,v))
            for k in range(11):
                o.bloc(q+Y*(hauteur-.199)+v*.509+u*(k-5)*z*.177,(.29,.278,.449),pierre,GRÈS,(u,Y,v))
        for y,saillie,ep in [(hauteur-.114,.19,.272),(hauteur+.125,.531,.269),
                            (hauteur+.352,.99,.233)]:
            o.bloc(a+Y*y,(z*2+saillie,ep,z*2+saillie),pierre,GRÈS)
        if j==nb-1:
            for t,ray,ray2,d in [(1.293,1.54,1.493,.126),(1.426,1.465,1.16,.313),
                                 (1.742,1.16,.864,1.16),(2.899,.864,.21,.581)]:
                o.fut(a+Y*t,a+Y*(t+d),ray,ray2,"b07539",LAITON,20)
            o.boule(a+Y*1.154,(.207,.303,.195),FONTE,FER,8)
            o.poutre(a+Y*3.1,a+Y*4.416,.222,FONTE,FER)
        h+=hauteur+.442
    a=Y*h
    if style==0:
        for y1,y2,r1,r2 in [(0.,.7,3.54,3.462),(.7,1.51,3.47,3.155),(1.51,2.629,3.155,2.526),
                             (2.626,3.552,2.527,1.32),(3.552,3.917,1.32,.68),(3.917,4.84,.68,.513)]:
            o.fut(a+Y*y1,a+Y*y2,r1,r2,"547d80",CUIVRE,24,False)
            for k in range(16):
                u=radial(k*pi/8)
                o.poutre(a+Y*y1+u*r1,a+Y*y2+u*r2,.079,OR,LAITON)
        for y0,r0 in [(.38,3.62),(.59,3.57),(3.899,.892),(4.845,.761)]:
            disque(o,a+Y*y0,Y,r0,.134,OR,LAITON,24)
        o.fut(a+Y*4.87,a+Y*9.161,.642,.04,OR,LAITON,12)
        o.boule(a+Y*8.01,(.357,.397,.357),OR,LAITON,10)
    else:
        o.fut(a,a+Y*6.452,4.796,.182,"ae4f32",TUILE,4,True,angle=pi*.25)
        o.fut(a+Y*6.45,a+Y*8.16,.243,.011,OR,LAITON,8)
    g.ajouter("beffrois",o)


def bords(o,p,u,rayon,ton):
    v=u.cross(Y)
    for j in range(5):
        h=.087*j
        disque(o,p+Y*h,Y,rayon*(1.133-.026*j),.094,ton,GRÈS,23)
    for j in range(14):
        a=p+radial(j*tau/14)*rayon*.941
        q=a+Y*.453
        o.fut(q-Y*.074,q+Y*.312,.191,.213,ton,GRÈS,6)
    anneau(o,p+Y*.742,X,Z,rayon*.952,.152,ton,GRÈS,36)
    disque(o,p+Y*.633,Y,rayon*.932,.05,"3d95a2",ÉMAIL,29)


def vasques(g):
    r=g.r
    for k in range(3):
        o=g.lot("rues","Jardin%d"%k,"Plantations",True)
        ton=[BORD,FROIDE,"cfaa7f"][k]
        disque(o,Y*.123,Y,1.617,.236,ton,BLOC,20)
        disque(o,Y*.311,Y,1.497,.19,ton,GRÈS,20)
        anneau(o,Y*.376,X,Z,1.429,.136,IVOIRE,GRÈS,20)
        disque(o,Y*.405,Y,1.353,.04,"594132",BLOC,19)
        for m in range(66):
            a=m*2.399
            n=radial(a)
            u=n.cross(Y)
            d=sqrt((m+.1)/66)*1.201
            h=.417+.409*(1.-d)+r.uniform(-.067,.151)
            q=n*d+Y*.443
            z=q+n*r.uniform(.039,.193)+Y*h
            o.courbe([q,z],.011,"4b6938",BOIS,4)
            for s in (1,-1):
                feuille(o,q+n*.094,n*.123+Y*.32+u*.181*s,n*.131,
                        r.choice(["689333","3e7d45","34875b","8cb86b","8d9744"]))
            rosace(o,z,u,(Y-n*.824).normalized(),r.uniform(.083,.136),FLEURS[(k+m%2*2)%6],PETALE,r.randint(5,8))
        g.ajouter("rues",o)
    o=g.lot("rues","PuitsAuFrais","Places",True)
    bords(o,X*0.,X,1.253,BORD)
    for s in (-1,1):
        colonne(o,X*s*1.4,2.49,.147,LIN,False)
    o.bloc(Y*2.508,(3.423,.187,.219),FONCE,BOIS)
    o.fut(X*1.637+Y*1.939,-X*1.64+Y*1.939,.102,.107,CHENE,BOIS,11)
    for i in range(17):
        anneau(o,X*(i-8)*.047+Y*1.938,Y,Z,.122,.027,CORDAGE,BOIS,13)
    cable(o,Y*1.951+Z*.107,Y*.61+Z*.107,.0,.028,CORDAGE,4)
    for s in (-1.,1.):
        q=Y*3.411
        o.face([q-X*1.834,q+X*1.834,q+X*1.834+Z*1.171*s-Y*.936,q-X*1.834+Z*1.171*s-Y*.936],"b65f3b",TUILE)
    g.ajouter("rues",o)


def jardin(g,c,p,k=0,e=1.):
    g.pose("rues","Jardin%d"%(k%3),p,float(k),e,251)
    c.fut(p,p+Y*.586*e,1.61*e,1.55*e,BORD,PLEIN,10)


def lampes(g,c,p,e=1.):
    g.pose("arches","Lampadaire",p,.0,e,322)
    c.fut(p,p+Y*e*3.112,.139*e,.106*e,LIN,PLEIN,8)
    g.eclairer(p+Y*3.494*e,"ffcb81",6.842*e,1.32,.248)


def banc_fleuri(g,c,p,a):
    u=radial(a)
    g.pose("etalages","Banc004",p,a,1.,151)
    c.bloc(p+Y*.382,(2.27,.777,.574),FONCE,PLEIN,equerre(u))
    for k in (-1,1):
        jardin(g,c,p+u*k*2.119,1,.539)

def theatre(g,o,c,p):
    r=g.r
    h=p-Z*21.
    # Gradins en hémicycle. Cinq allées interrompent les bancs. Le contact
    # lisse ces cinq montées et garde ouvert le plateau de jeu.
    dalle=h+Y*.639
    o.bloc(h+Y*.307,(23.51,.624,8.9),BORD,BLOC)
    paves(o,dalle,X,23.56,8.912,LIN)
    c.bloc(h+Y*.317,(23.51,.633,8.9),LIN)
    for i in range(5):
        o.bloc(h+Z*(4.32+.44*i)+Y*(.521-i*.128),(17.437,.211,.551),LIN,GRÈS)
    ruban(c,h+Z*6.66,dalle+Z*4.391,X,17.509,LIN,PLEIN)
    for k in range(10):
        q=dalle-Z*3.858+X*(k-4.5)*2.437
        colonne(o,q,6.253,.269,LIN)
        c.fut(q,q+Y*6.329,.268,.268,BORD,PLEIN,9)
        if k<9:
            a=q+X*1.218
            cintre(o,a+Y*5.313,X,Z,1.012,.937,.265,.641,LIN,GRÈS,14,claveaux=True)
            if k not in (0,4,8):
                teinte="2e8397" if k%2 else "923243"
                for j in range(12):
                    def pan(t,z):
                        return a+Y*(1.106+z*4.129)+X*(t-.5)*1.861+Z*(.063*sin(t*21.)+.241*(1.-z))
                    o.face([pan(j/12,0.),pan((j+1)/12,0.),pan((j+1)/12,1.),pan(j/12,1.)],
                           teinte,ÉTOFFE,vent=.017)
                rosace(o,a+Y*3.918+Z*.264,X,Y,.522,OR,LAITON,8)
            else: lanterne(o,a+Y*4.576,X,1.816)
    for h0,l,w in ((6.412,23.47,.479),(6.742,23.879,.199),(6.885,24.26,.152)):
        o.bloc(dalle-Z*3.859+Y*h0,(l,w,1.066),IVOIRE,GRÈS)
    q=dalle-Z*3.863+Y*7.
    o.face([q-X*11.713,q+X*11.713,q+Y*3.568],MURS[2],CHAUX)
    for s in (-1,1):
        a=q+X*11.784*s
        o.poutre(a,q+Y*3.647,.39,LIN,GRÈS,.793)
        jardin(g,c,h+X*s*13.+Z*3.998,2,1.25)
        lampes(g,c,h+X*s*12.528-Z*1.033,1.381)
        for k in range(3):
            g.pose("treilles","Glycine1",q+X*(9.-k*2.83)*s+Z*.562,.0,.78,178)
    rosace(o,q+Y*1.224+Z*.096,X,Y,.94,JADE,ÉMAIL,12)
    disque(o,q+Y*1.261+Z*.149,Z,.226,.13,OR,LAITON,10)
    haut=h+Z*2.87
    for j in range(9):
        bas=9.51+1.353*j
        y=.384*(j+1)
        for k in range(48):
            a=.124+(pi-.248)*k/48.
            b=.124+(pi-.248)*(k+1)/48
            m,n=radial(a),radial(b)
            q=[haut+m*bas,haut+n*bas,haut+n*(bas+1.357),haut+m*(bas+1.357)]
            z=[a+Y*y for a in q]
            o.face(z,PIERRES[(j+k)%5],GRÈS)
            o.face([q[0],q[1],z[1],z[0]],BORD,BLOC)
            o.face([q[3],q[2],z[2],z[3]],BORD,BLOC)
            f=haut+m*(bas+1.357)+Y*y
            a0=haut+n*(bas+1.357)+Y*y
            q0=haut+n*bas+Y*(y-.384)
            h0=haut+m*bas+Y*(y-.384)
            c.face([f,a0,q0,h0],BORD)
            if j==8: c.face([q[3],q[2],z[2],z[3]],BORD)
            if k%12 not in [0,11]:
                o.poutre(z[0]+m*.613+Y*.149,z[1]+n*.613+Y*.149,.184,CHENE,BOIS,.531)
            else:
                o.poutre(h0+m*.212+Y*.112,q0+n*.212+Y*.112,.192,BORD,GRÈS,.589)
    for j in range(21):
        u=radial(.091+j*(pi-.182)/20.)
        a=haut+u*24.1
        jardin(g,c,a,j,.875)
        if j%4==0: lampes(g,c,a+u*1.988,1.092)
    for s in (-1,1):
        for j in range(6):
            a=h+X*s*27.84+Z*(5.571*j-5.45)
            banc_fleuri(g,c,a,s*pi*.5)
            if j%2==0: lampes(g,c,a+X*2.5*s)


def halle(o,c,p,u,r):
    v=u.cross(Y)
    axe=u,Y,v
    for s in (-1.,1.):
        q=p+u*6.431*s
        for j in range(6):
            a=q+v*5.629*(j-2.5)
            colonne(o,a,5.121,.248,LIN,False)
            c.fut(a,a+Y*5.14,.312,.299,PLINTHE,PLEIN,8)
            if j!=5:
                cintre(o,a+v*2.814+Y*4.37,v,u,2.573,1.119,.286,.404,BORD,GRÈS,15)
            o.poutre(a+Y*4.1,a-u*s*1.446+Y*5.33,.146,FONCE,BOIS)
            if s==1:
                b=a+Y*5.617
                o.poutre(b,b-u*12.862,.293,CHENE,BOIS)
                o.poutre(b,p+Y*8.116+v*5.629*(j-2.5),.218,CHENE,BOIS)
                o.poutre(b-u*12.862,p+Y*8.116+v*5.629*(j-2.5),.218,CHENE,BOIS)
                lanterne(o,b-u*6.431-Y*1.726,u,1.593)
                o.fut(b-u*6.431,b-u*6.431-Y*1.49,.018,.018,FONTE,FER,6)
        o.bloc(q+Y*5.602,(.293,.314,29.52),CHENE,BOIS,axe)
    toit(o,o,p+Y*5.731,u,13.858,29.363,2.654,r,"b96341",True,"ead6ac")


def marche(g,o,c,p):
    # Allées de jour, halles couvertes au levant. L'axe vers les passerelles
    # reste continu de part en part.
    r=g.r
    halle(o,c,p+X*21.841-Z*8.912,X,r)
    for tx,z,n,s in [(-7.,-19.,5,1),(6.2,-19.,5,-1),(17.819,-19.,5,1),
                     (25.998,-19.,5,-1),(-7.,8.,5,1),(7.,8.,4,-1),(-21.,-26.,4,1),
                     (-21.,5.,6,1),(23.,13.,4,-1)]:
        for i in range(n):
            angle=-s*pi*.5
            q=p+X*tx+Z*(z+4.146*i)
            g.pose("etalages","EchoppeRovia%d"%r.randrange(5),q,angle,1.,271)
            c.bloc(q-X*s*.911+Y*1.153,(2.21,2.306,3.719),CHENE)
            if i%3==0: g.eclairer(q+X*s*.527+Y*2.21,"ffd7a6",5.,1.34,.21)
        if tx in (-7.,6.2,7.,-21.):
            a=q+Z*2.791
            lampes(g,c,a,1.125)
            jardin(g,c,a-X*s*1.997,1,.843)
    for z in (-19.,-10.,-3.,13.,21.):
        q=p+Z*z
        cable(o,q-X*7.31+Y*3.51,q+X*7.36+Y*3.51,.497,.021,CORDAGE,24)
        for j in range(25):
            t=(j+.5)/25
            b=q+X*(t-.5)*14.62+Y*(3.514-1.988*t*(1.-t))
            o.face([b-X*.206,b+X*.206,b-Y*.582+Z*.138],
                   ["a54339","4f8884","ecd68b","e7e5cd"][j%4],ÉTOFFE,vent=.035)
    for dx,dz in [(-27.,.0),(31.,-.0),(-6.,-32.),(14.,25.)]:
        q=p+X*dx+Z*dz
        o.bloc(q+Y*2.,(.169,4.,.169),FONCE,BOIS)
        for j in range(3):
            disque(o,q+Y*(.21+1.619*j),Y,.174,.084,OR,LAITON,8)
        o.bloc(q+Y*3.831+X*.77,(1.681,.136,.136),FONCE,BOIS)
        o.face([q+Y*3.779+X*.274,q+Y*3.779+X*1.441,q+Y*2.12+X*1.441,
                q+X*.858+Y*1.813,q+Y*2.12+X*.274],"257679",ÉTOFFE,vent=.024)
        rosace(o,q+Y*2.912+X*.856+Z*.093,X,Y,.413,LIN,ÉMAIL,5)


def fontaine(g,o,c,p):
    bords(o,p,X,3.54,FROIDE)
    c.fut(p,p+Y*.758,3.99,3.438,FROIDE,PLEIN,23)
    for y,k in ((.681,1.121),(2.367,.684),(3.729,.391)):
        haut=y+1.178*k
        for a,b,w,e,mat,col in [(0.,.148,1.,1.,GRÈS,LIN),(.152,.871,.632,.418,GRÈS,BORD),
                                (.844,1.12,.496,1.665,GRÈS,LIN),(1.12,1.28,1.651,1.718,CUIVRE,OXYDE)]:
            o.fut(p+Y*(y+a*k),p+Y*(y+b*k),k*w,k*e,col,mat,24)
        disque(o,p+Y*(haut+.142*k),Y,1.698*k,.042,"67cecc",ÉMAIL,24)
        anneau(o,p+Y*(haut+.104*k),X,Z,k*1.72,.054,OR,LAITON,28)
        for j in range(12):
            u=radial(j*pi/6.)
            q=p+Y*(haut+.132*k)+u*k*1.628
            def jet(t):
                return q+u*t*1.655*k+Y*(t*(1.-t)*1.12-t*min(haut-.47,1.88))
            o.courbe([jet(i/11.) for i in range(12)],.036*k,"c1e6e2",VITRE,4)
            for i in range(4):
                t=.43+i*.147
                o.boule(jet(t)+u*.089,(.037,.066,.037),"b5e3eb",ÉMAIL,5,3)
    g.source(p+Y*1.647,24.,-16.)


def pergola(g,o,c,p,u,n=5):
    r=g.r
    v=u.cross(Y)
    h=3.339
    a=atan2(u.z,u.x)
    for s in (-1,1):
        for j in range(n+1):
            q=p+v*s*1.652+u*(j-n*.5)*3.76
            colonne(o,q,h,.184,LIN,False)
            c.fut(q,q+Y*h,.207,.19,LIN,PLEIN,8)
            if j%2==0:
                g.pose("treilles","Glycine%d"%r.randrange(5),q+Y*h+v*s*.219,a if s==1 else a+pi,
                       r.uniform(1.,1.4),221)
            if j%2==1 and s==1: lanterne(o,q-v*.607+Y*2.813,u)
        q=p+v*s*1.652+Y*h
        o.bloc(q+Y*.116,(3.76*n+.773,.191,.267),FONCE,BOIS,(u,Y,v))
    for j in range(n*7+1):
        q=p+u*(j/7.-n*.5)*3.76+Y*(h+.296)
        o.poutre(q-v*2.146,q+v*2.146,.179,CHENE,BOIS)
        for s in (1.,-1.):
            if r.random()<.466:
                g.pose("frondes","Canop%d"%r.choice([0,2,4,5]),q+v*s*1.57,a+j,
                       (r.uniform(.631,1.124),.422,.614),221)
            if j%9==0:
                pampre(o,q+v*s*1.913,u,r,r.choice(FLEURS[3:]),r.uniform(.546,1.32))


def logis(g,o,c,p):
    # Le cloître habité entoure une fontaine à trois vasques.
    fontaine(g,o,c,p)
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        pergola(g,o,c,p+v*17.64,u,7)
        for s in (-1.,1.):
            banc_fleuri(g,c,p+v*11.769+u*s*5.21,pi+j*pi*.5)
            lampes(g,c,p+v*16.+u*s*14.14)
            q=p+v*30.281+u*s*9.841
            habitation(g,c,q,j*2+s+3,pi+j*pi*.5,(1.58,.89,1.02))
        a=p+v*23.1+u*24.387
        jardin(g,c,a,j+2,1.863)
        g.pose("arches","Lampadaire",a-u*3.481,.0,1.3,219)
        q=p+v*8.478+u*8.477
        jardin(g,c,q,j,.806)


def habitation(g,c,q,j,a,e):
    g.pose("palazzi","Palazzo%d"%j,q,a,e)
    g.pose("parures","Finition%d"%j,q,a,e,143)
    c.bloc(q+Y*3.74*e[1],(11.*e[0]+.12,7.48*e[1],12.*e[2]+.12),PLINTHE,PLEIN,equerre(radial(a)))


def auberge(g,o,c,p):
    r=g.r
    # Longue façade sur les tables, verrière en travée centrale et toit de cuivre.
    o.bloc(p+Y*5.38,(26.,10.76,17.68),"f2d89e",CHAUX)
    c.bloc(p+Y*5.38,(26.,10.76,17.68),LIN)
    for y,w,t,e,col,mat in [(.679,26.293,17.965,1.37,"a49484",BLOC),(1.43,26.381,18.015,.207,LIN,GRÈS),
                           (4.38,26.627,18.285,.359,LIN,GRÈS),(7.451,26.349,18.037,.211,FONCE,BOIS),
                           (10.13,26.543,18.21,.57,LIN,GRÈS),(10.612,26.925,18.546,.471,FONCE,BOIS)]:
        o.bloc(p+Y*y,(w,e,t),col,mat)
    toit(o,o,p+Y*10.771,Z,19.616,27.866,3.564,r,"ac4f32")
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        a=p+v*(8.842 if j%2==0 else 13.002)
        n=3 if j%2==0 else 2
        portail(o,o,a+v*.164,u,2.139,4.211,"2b6269",r)
        for s in (-1.,1.):
            q=a+u*(2.301*s)+Y*3.38+v*.214
            o.poutre(q,q+v*.839,.08,FONTE,FER)
            lanterne(o,q+v*.747-Y*.496,u,1.329)
            g.eclairer(q+v*.891-Y*.627,"ffdd8f",6.23,1.34,.097)
            for i in range(n):
                b=a+u*s*((4.583+3.156*i) if n==3 else 3.64+3.029*i)
                lucarne(o,b+Y*1.521,u,2.112,2.413,"274f50",r,2,o)
                stores(o,b+Y*3.843,u,2.934,1.889,("b5442c" if j%2==0 else "477579"),r,.429)
            balconnet(o,o,a+Y*4.636+u*s*(4.881 if n==3 else 4.41),u,6.821,r,6)
            jardin(g,c,a+u*s*2.427+v*1.244,j,.657)
        for k in range(-n,n+1):
            for m in range(2):
                t=a+u*k*3.421+Y*(4.821+2.931*m)
                lucarne(o,t,u,1.684,2.227,"34635c",r,2 if m==0 else 4,o)
                if (k+j+m)%3:
                    caisse_fleurs(o,t+v*.269,u,r.choice(FLEURS),r,10,1.324)
        if j==0:
            auvent=a+Y*10.311+v*.544
            q=auvent+Y*4.842
            o.face([auvent-X*4.34,q,auvent+X*4.34],LIN,CHAUX)
            for s in (-1.,1.):
                o.poutre(auvent+X*s*4.58,q+Y*.261,.494,FONCE,BOIS,.763)
                o.poutre(auvent+X*s*4.45,q+Y*.151-Z*5.426,.251,FONCE,BOIS)
                ruban(o,q,auvent+X*s*4.42,-Z,1.16,"9e3833",TUILE)
            b=auvent+Y*1.472+Z*.153
            disque(o,b,Z,1.296,.281,FONCE,BOIS,24)
            disque(o,b+Z*.184,Z,1.071,.193,JADE,ÉMAIL,24)
            rosace(o,b+Z*.316,X,Y,.904,OR,LAITON,8)
            anneau(o,b+Z*.32,X,Y,1.08,.054,OR,LAITON,31)
            stores(o,a+Y*4.211,X,4.376,3.041,"b4513a",r,.577)
            for s in (-1.,1.):
                colonne(o,a+Z*2.489+X*s*1.948,3.713,.149,LIN)
                for k in range(4):
                    g.pose("treilles","Glycine%d"%((k+2)%5),a+X*s*(5.+2.*k)+Y*7.99+Z*.747,.0,.911,171)
                pergola(g,o,c,a+X*s*9.11+Z*8.036,Z,3)
            for dx in [-18.,18.]:
                for z in range(-3,15,4):
                    table(g,o,c,a+X*dx+Z*z)


def table(g,o,c,p):
    disque(o,p+Y*.729,Y,.79,.089,CHENE,BOIS,16)
    o.fut(p,p+Y*.712,.209,.162,FONCE,BOIS,10)
    disque(o,p+Y*.827,Y,.314,.087,LIN,GRÈS,12)
    for s in (-1.,1.):
        q=p+X*s*1.148
        disque(o,q+Y*.464,Y,.348,.096,CHENE,BOIS)
        for j in range(3):
            u=radial(j*tau/3)
            o.poutre(q+u*.318,q+u*.188+Y*.443,.065,FONCE,BOIS)
        o.boule(p+X*.136*s+Y*.964,(.126,.13,.126),"cd5632",FRUIT,8)
        disque(o,p+Z*s*.512+Y*.884,Y,.123,.209,"467480",ÉMAIL,12)
    c.bloc(p+Y*.372,(2.966,.748,1.51),FONCE)


def porte(g,o,c,p):
    # La vanne remonte à l'abri dans la frise. 18 m entre les tours.
    # Les fondations se prolongent sous l'eau avant l'élargissement de la rivière.
    r=g.r
    for s in (-1.,1.):
        a=p+X*13.144*s
        o.bloc(a+Y*7.66,(8.24,17.92,9.43),LIN,BLOC)
        c.bloc(a+Y*7.66,(8.24,17.92,9.43),LIN)
        for y,w,e,t in [(.037,9.018,1.9,"989889"),(1.038,8.886,.273,BORD),
                        (3.948,8.65,.42,FROIDE),(4.232,8.91,.198,LIN),
                        (12.827,8.976,.719,BORD),(16.614,9.036,.368,LIN)]:
            o.bloc(a+Y*y,(w,e,w+1.191),t,GRÈS)
        toit(o,o,a+Y*16.855,X,9.418,10.451,3.575,r,OXYDE,mat=CUIVRE)
        for j in range(4):
            u=radial(j*pi*.5)
            v=u.cross(Y)
            b=a+v*(4.717 if j%2==0 else 4.122)
            for k in (-1,0,1):
                q=b+u*k*2.381
                lucarne(o,q+Y*13.551,u,1.081,2.284,"395b65",r,2,o)
                if j%2 and v.x*s<0: continue
                q=b+u*k*2.78
                colonne(o,q+Y*4.378,8.44,.253,LIN,False)
            if j%2: continue
            for k in (-1.,1.):
                q=b+u*k*1.391+v*.149
                lucarne(o,q+Y*8.179,u,1.28,3.231,OXYDE,r,0,o)
                pampre(o,q+Y*7.933,u,r,FLEURS[5],2.)
            q=b+v*.481+Y*4.827
            lanterne(o,q,u,2.33)
            g.eclairer(q+v*.423,"ffbd5b",7.31,1.87,.16)
            for k in range(6):
                g.pose("treilles","Glycine%d"%((k+4)%5),b+Y*16.713+u*(k-2.5)*1.51+v*.723,
                       pi*j*.5,1.141,176)
            q=a+Y*19.273
            o.fut(q,q+Y*4.521,.084,.056,FONCE,BOIS,8)
            for k in range(12):
                def fanion(t):
                    return q+Y*(4.312-t*.708)+X*(2.92*t)+Z*(.414*sin(6.281*t))
                h0=fanion(k/12.)
                h1=fanion((k+1)/12.)
                o.face([h0,h1,h1-Y*(1.412-.108*k),h0-Y*(1.52-.108*k)],JADE,ÉTOFFE,vent=.047)
    o.bloc(p+Y*11.846,(18.082,3.719,6.12),MURS[2],CHAUX)
    for s in (-1,1):
        a=p+Z*3.108*s
        cintre(o,a+Y*4.638,X,Z,8.936,5.267,.821,.838,LIN,GRÈS,26,claveaux=True,cle=.124)
        # Remplir au-dessus des voussoirs en conservant la baie à claire-voie.
        for j in range(36):
            def bord(m):
                t=m*pi/36.
                return a+X*cos(t)*9.076+Y*(4.638+5.372*sin(t))-Z*s*.069
            f,h=bord(j),bord(j+1)
            o.face([f,h,h+Y*(10.052-h.y+p.y),f+Y*(10.052-f.y+p.y)],MURS[2],CHAUX)
        for y,e,d,mat,ton in [(10.073,.223,.326,GRÈS,LIN),(13.207,.428,.52,GRÈS,LIN),
            (13.579,.184,.871,GRÈS,BORD),(13.914,.589,.764,TUILE,"a74c30")]:
            o.bloc(a+Y*y,(18.421,e,d),ton,mat)
        q=a+Z*.333*s+Y*11.437
        disque(o,q,Z,1.581,.49,IVOIRE,GRÈS,30)
        disque(o,q+Z*.308*s,Z,1.311,.121,JADE,ÉMAIL,26)
        anneau(o,q+Z*.419*s,X,Y,1.327,.098,OR,LAITON,28)
        rosace(o,q+Z*.458*s,X,Y,.996,LIN,GRÈS,9)
        for k in (-1.,1.):
            for m in range(4):
                b=a+Y*11.543+X*k*(3.174+m*1.348)+Z*.13*s
                disque(o,b,Z,.491,.217,IVOIRE,GRÈS,12)
                disque(o,b+Z*.149*s,Z,.329,.122,MER,ÉMAIL,12)
                if m%2==1:
                    b+=Z*.322*s-Y*1.757
                    pampre(o,b,X,r,r.choice(FLEURS[3:]),2.52)
    for j in range(29):
        x=(j-14)*.619
        t=sqrt(max(.0,1.-x*x/81.))
        y=4.651+4.411*t
        q=p+X*x+Y*y
        o.fut(q-Y*.475,q,.022,.121,FONTE,FER,6)
        o.bloc(q+Y*(11.-y)*.5,(.22,11.-y,.344),FONCE,BOIS)
        disque(o,q+Z*.187+Y*.167,Z,.064,.046,OR,LAITON,8)
    cintre(o,p+Y*4.571,X,Z,8.812,4.637,.271,.547,FONTE,FER,32)
    # Les collisions suivent la voûte, y compris au pied de la tour.
    cintre(c,p+Y*4.454,X,Z,8.932,3.948,3.396,6.438,LIN,PLEIN,23)
    c.bloc(p+Y*11.846,(18.082,3.719,6.12),LIN)


def jardin_interieur(g,o,c,p,i,j):
    r=g.r
    # Allées du mail et des arbres existants. Éviter les accès transversaux.
    k=i*4+j
    s=(-1)**k
    n=(-1)**i
    if k in [1,8,11]:
        beffroi(g,c,p-X*s*8.-Z*n*9.,1,.791+.041*i)
        pergola(g,o,c,p+Z*n*12.,X,5)
    elif k in [2,6,9,13]:
        fontaine(g,o,c,p+X*s*8.27)
        for m in (1,-1): banc_fleuri(g,c,p+Z*m*9.+X*s*8.27,pi*.5*(m+1))
        pergola(g,o,c,p-X*s*10.,Z,4)
    else:
        for m in (1,-1):
            habitation(g,c,p+X*s*11.3+Z*m*8.,r.randrange(12),s*pi*.5,(1.094,.836,.866))
        q=p-X*s*9.+Z*7.29*n
        g.pose("rues","PuitsAuFrais",q,k,1.,208)
        c.fut(q,q+Y*1.172,1.471,1.388,BORD,PLEIN,11)
        table(g,o,c,p-X*s*11.3-Z*6.834*n)
    for m in (-1.,1.):
        for dx in (-39.,39.):
            if k in [4,8] and dx*s<0: continue
            lampes(g,c,p+X*dx+Z*10.*m,1.113)
            jardin(g,c,p+X*dx+Z*14.19*m,k,.973)
        banc_fleuri(g,c,p+Z*39.*m+X*n*7.146,pi*.5*(1.+m))
    # Du linge coloré tendu d'une loggia à l'autre, au-dessus des passages.
    if k in (4,5,10,14):
        a=p-Z*8.3+X*12.7*s
        b=p-Z*8.3-X*17.78*s
        a+=Y*7.479
        b+=Y*8.54
        o.fut(b-Y*8.637,b+Y*.312,.118,.074,CHENE,BOIS,9)
        cable(o,a,b,1.946,.021,FONCE,25)
        for m in range(25):
            t=(m+1)/26.
            q=a.lerp(b,t)-Y*7.784*t*(1.-t)
            col=r.choice([LIN,IVOIRE,VOLETS[2],FLEURS[0],MURS[9]])
            h=r.uniform(.634,1.237)
            o.face([q-X*.417,q+X*.417,q+X*.422-Y*h+Z*.281,q-X*.423-Y*h+Z*.248],
                   col,ÉTOFFE,vent=.084)


def beffroi(g,c,q,style,e):
    g.pose("beffrois","Campanile%d"%style,q,0.,e)
    c.bloc(q+Y*6.871*e,(8.193*e,13.742*e,8.193*e),LIN)


def rues(sortie):
    g=Fabrique("Rues004","rovia",sortie)
    campanile(g,0)
    campanile(g,1)
    vasques(g)
    for i,x in enumerate((809.,963.,1117.,1271.)):
        cle="rues_%d"%i
        o=g.lot(cle,"Cour%d"%i)
        c=g.contact(cle,"Cour%d"%i)
        for j,z in enumerate((-3151.,-2997.,-2843.,-2689.)):
            if (i,j)==(0,0): logis(g,o,c,point(x,3.,z-5.62))
            elif (i,j)==(3,0): theatre(g,o,c,point(x,3.,-3147.))
            elif (i,j)==(0,3): auberge(g,o,c,point(812.,3.,-2698.))
            elif (i,j)==(3,3): marche(g,o,c,point(x,3.,z))
            elif (i,j)!=(1,3): jardin_interieur(g,o,c,point(x,3.,z),i,j)
        if i==1:
            beffroi(g,c,point(1014.59,3.,-2972.21),0,1.15)
        if i==2:
            porte(g,o,c,point(1040.,1.,-2600.))
        g.ajouter(cle,o,c)
    g.finir(CENTRE,327.)
