"""Le petit sanctuaire de la carte. Deux galeries se font face à mi-hauteur."""
# ruff: noqa: F403,F405
from friben_rameaux_bois import *


def q(x,h,z):return ici(19,x,plan.P+h,z)


def serrure(l,m,u,e,col):
    v=u.cross(Y)
    o,d=l.o,l.d
    anneau(o,m,u,Y,e,.121*e,OR,LAITON,27)
    anneau(o,m,u,Y,.779*e,.047*e,col,ÉMAIL,24)
    for i in range(8):
        t=m+(u*cos(i*pi*.25)+Y*sin(i*pi*.25))*.876*e
        disque(d,t,v,.144*e,.201*e,col,ÉMAIL,7)
    a=m-Y*.912*e
    b=m-Y*3.761*e
    o.poutre(a,b,.203*e,OR,LAITON)
    for s in (-1,1):
        disque(o,m+v*(.028*e*s),v,.336*e,.127*e,LUNE,LAMPE,8)
    d.poutre(m+u*.754*e,m-u*.746*e,.076*e,OR,LAITON)
    for j in range(3):
        t=b+Y*j*.347*e
        o.poutre(t,t+u*(.577 if j==1 else .882)*e,.17*e,OR,LAITON)
    for y in (1.294,2.669,3.772):
        disque(d,m-Y*y*e,Y,.191*e,.143*e,col,ÉMAIL,9)


def montant(l,p,h,e,t=GRÈGE):
    l.fut(p,h,e,t)
    for j in range(8):
        u=radial(j*tau/8)
        a=p+Y*.647+u*e*.922
        b=p+Y*(h-.661)+u*e*.806
        l.d.poutre(a,b,e*.133,TUF,GRÈS)
    for y in (.774,h-.646):
        disque(l.o,p+Y*y,Y,e*1.148,.18,JADE,ÉMAIL,12)
        disque(l.d,p+Y*(y+.107),Y,e*1.153,.063,OR,LAITON,12)


def clef(l):
    o,d=l.o,l.d
    a=q(-16.45,0.,1.736)
    for y,r,t in ((.176,3.24,BRUN),(.447,2.991,GRÈGE),(.644,2.634,NUIT),(.791,2.349,JADE)):
        disque(o,a+Y*y,Y,r,.321,t,BLOC,32)
        anneau(d,a+Y*(y+.14),X,Z,r,.042,OR,LAITON,32)
    l.c.fut(a,a+Y*1.046,3.253,2.432,BRUN,PLEIN,16)
    for s in (-1,1):
        p=a+Z*3.716*s
        montant(l,p,5.344,.32)
        cintre(d,p+Y*1.856,X,Z,.666,1.29,.059,.084,OR,LAITON,12)
    m=a+Y*5.137
    cintre(o,m,Z,X,3.527,3.534,.469,.611,NUIT,GRÈS,31,claveaux=True,cle=.16)
    for r,e in ((3.398,.083),(4.082,.063)):
        anneau(o,m,Z,Y,r,e,OR,LAITON,44)
    for j in range(24):
        u=Z*cos(j*tau/24)+Y*sin(j*tau/24)
        p=m+u*3.778
        disque(o,p,X,.216,.773,JADE,ÉMAIL,6)
        chevron(d,p+X*.396,u,X.cross(u),.166,.149,LUNE)
    # Revers plein sur l'oculus pour que l'anneau reste lisible même face aux frondaisons.
    b=m-X*.513
    disque(o,b,X,4.032,.171,NUIT,ÉMAIL,44)
    disque(l.c,b,X,4.018,.171,NUIT,PLEIN,23)
    for s in (-1,1):
        for j in range(32):
            u=Z*cos(j*tau/32)+Y*sin(j*tau/32)
            t=b+X*.114*s+u*2.761
            chevron(d,t,u,X.cross(u),.511,.106,JADE if j%2 else BLEU)
            disque(d,t+u*.641,X,.071,.029,OR,LAITON,7)
        anneau(d,b+X*.099*s,Z,Y,3.575,.046,HELIOS,LAITON,48)
    o.poutre(b,a-X*.513+Y*.876,.5,NUIT,FER)
    t=m+Y*1.073
    serrure(l,t,-Z,1.346,JADE)
    for s in (-1,1):
        o.poutre(t+Z*1.307*s,m+Z*3.347*s+Y*.489,.046,HELIOS,LAITON)
    o.poutre(t+Y*1.258,m+Y*3.48,.071,OR,LAITON)
    l.g.eclairer(t+X*1.953,"ffdd84",8.6,3.881,.038)
    for j in range(14):
        u=radial(j*tau/14)
        p=a+u*2.087+Y*.962
        disque(d,p,Y,.142,.182,OR,LAITON,8)
        disque(o,p+Y*.297,Y,.086,.341,LUNE,LAMPE,7)
        o.boule(p+Y*.541,(.052,.137,.053),"ffa133",LAMPE,7,4)
    for i in range(3):
        t=q(17.923,0.,-3.837+i*4.438)
        montant(l,t,5.72,.229,GRÈGE)
        if i==0:continue
        for y in (.69,4.261,5.527):
            o.poutre(t+Y*y,t+Y*y-Z*4.439,.168,BRUN,BOIS)
        for j in range(7):
            a=t-Z*(.631+j*.537)+Y*(3.624-(j%3)*.214)
            o.poutre(a,a+Y*(4.318-a.y+plan.P),.033,OR,LAITON)
            serrure(l,a,Z,.308+(i+j)%3*.078,JADE if j%2 else BLEU)
        l.bloc(t-Z*2.22+Y*.572,(1.563,1.124,4.396),BRUN,BOIS)
        for j in range(10):
            p=t-Z*(.292+j*.414)+Y*1.132
            d.bloc(p,(1.482,.071,.386),CREME,GRÈS)
            rosace(d,p+Y*.072,X,Z,.173,JADE,n=5)
        poterie(l,t+X*1.131,.911,JADE)


def palier(l,s):
    a=plan.balcons(s)
    b=plan.élévation(s)
    volée(l,a,2.726,GRÈGE,JADE)
    volée(l,b,2.726,GRÈGE,JADE)
    def p(x,y,z):return ici(19,x*s,y,z)
    y=40.56
    dalle(l,p(23.62,y,-10.65),5.24,3.538,.412,OCRE)
    for z in (-12.419,-8.881):
        palissade(l,p(21.,y,z),p(22.634 if z>-9 else 26.24,y,z))
    palissade(l,p(26.24,y,-12.419),p(26.24,y,-8.881))
    palissade(l,p(25.369,y,-8.881),p(26.24,y,-8.881))
    y=plan.HAUT
    dalle(l,p(24.,y,7.207),4.841,13.626,.49,GRÈGE)
    for x in (21.5795,26.4205):
        palissade(l,p(x,y,.394),p(x,y,14.02))
        palissade(l,p(x,y,.394),p(24.+(1.369 if x>24. else -1.369),y,.394))
    palissade(l,p(21.5795,y,14.02),p(26.4205,y,14.02))
    for x in (22.,25.7):
        for z in (4.363,9.254,13.62):
            montant(l,p(x,plan.P,z),4.615,.196,TUF)
        for z in (-11.686,-9.484):montant(l,p(x,plan.P,z),2.167,.17)
    for j in range(3):
        t=p(25.83,y,5.027+j*3.071)
        poterie(l,t,.942,JADE if s==1 else BLEU)


def façade(l,s):
    o,d=l.o,l.d
    t=q(0.,0.,17.721*s)
    for k in (-1,1):
        a=t+X*k*5.823
        montant(l,a,8.675,.436)
        o.poutre(a+Y*8.451,a+X*(k*21.317)+Y*8.451,.47,BRUN,BOIS)
        for j in range(4):
            p=a+X*k*((j+1)*5.317)
            montant(l,p,8.636,.375)
            centre=p-X*k*2.659
            cintre(o,centre+Y*5.917,X,Z,2.339,1.979,.292,.464,JADE,ÉMAIL,15)
            l.bloc(centre+Y*1.43,(4.957,2.86,.534),GRÈGE,BLOC)
            l.bloc(centre+Y*3.094,(5.146,.484,.622),NUIT,BLOC)
            for x in (-1.382,0.,1.382):
                o.poutre(centre+X*x+Y*3.253,centre+X*x+Y*5.881,.122,BRUN,BOIS)
            treillis(o,d,centre+Y*3.331,X,4.616,1.427,OCRE,6)
            anneau(o,centre+Y*6.428,X,Y,1.222,.087,OR,LAITON,24)
            rosace(d,centre+Y*6.428,X,Y,.487,JADE,n=7)
            o.poutre(centre+Y*5.216,centre+Y*7.86,.083,OR,LAITON)
            if j%2==0:
                poterie(l,centre+Z*1.638*s,.887,JADE)
        p=t+X*k*4.86+Z*s*.681
        montant(l,p,5.467,.266)
        o.poutre(p+Y*3.97,p-Z*s*1.164+Y*5.086,.164,BRUN,BOIS)
    a=t+Y*5.232
    cintre(o,a,X,Z,4.676,4.397,.544,1.16,GRÈGE,BLOC,31,claveaux=True,cle=.172)
    cintre(o,a,X,Z,4.461,4.205,.139,1.21,JADE,ÉMAIL,28)
    o.poutre(a+Y*2.845,a+Y*4.635,.063,OR,LAITON)
    serrure(l,a+Y*2.974,X*s,.871,JADE)
    for k in (-1,1):
        p=t+X*k*4.921+Z*s*1.134
        o.poutre(p+Y*3.916,p-Z*s*1.15+Y*3.916,.129,BRUN,BOIS)
        l.lampe(p+Y*3.574,X,1.385)


def fronton(l,s):
    o,d=l.o,l.d
    # Faîte surélevé au-dessus du seuil, décroché des deux longs pans.
    def p(i,v):return q(i,13.391-.781*abs(i),s*v)
    for k in (-1,1):
        for j in range(12):
            x=k*6.27*j/12.
            x1=k*6.27*(j+1)/12.
            t=[p(x,7.),p(x,18.897),p(x1,18.897),p(x1,7.)]
            o.face(t,JADE if j%2 else NUIT,TUILE)
            o.face([a-Y*.149 for a in reversed(t)],GRÈGE,GRÈS)
            if k>0 or j:o.poutre(t[0],t[1],.129,OR if j%4==0 else JADE,ÉMAIL)
        o.poutre(p(0.,18.87),p(k*6.267,18.87),.226,OR,LAITON)
        o.poutre(p(0.,17.713),q(k*4.54,10.01,s*17.713),.129,BRUN,BOIS)
        for t in (8.,17.718):
            o.poutre(p(6.26*k,t),q(k*6.26,10.429,t*s),.219,BRUN,BOIS)
    o.poutre(q(-4.11,10.127,s*17.746),q(4.11,10.127,s*17.746),.154,BRUN,BOIS)
    a=q(0.,11.563,s*17.746)
    o.poutre(a-Y*1.448,a+Y*1.814,.091,OR,LAITON)
    anneau(o,a,X,Y,1.161,.111,OR,LAITON,28)
    rosace(d,a+Z*s*.082,X*s,Y,.874,JADE,n=9)


def voûte(l):
    o,d=l.o,l.d
    xs=(-27.1,-20.3,-13.1,-6.27,6.27,13.1,20.3,27.1)
    for x in xs:
        a=q(x,10.214,0.)
        for s in (-1,1):
            b=q(x,0.,s*8.373)
            montant(l,b,10.417,.329)
            o.poutre(b+Y*8.193,b+Y*10.267-Z*s*2.319,.246,JADE,FER)
            o.poutre(b+Y*10.422,b+Y*8.43+Z*s*9.748,.299,BRUN,BOIS)
        cintre(o,a,Z,X,8.197,6.11,.329,.487,JADE,ÉMAIL,31,claveaux=True,cle=.121)
        cintre(d,a,Z,X,8.018,5.969,.16,.489,OR,LAITON,31)
    for x,b in zip(xs,xs[1:]):
        for s in (-1,1):
            p=q(x,10.536,8.471*s)
            o.poutre(p,p+X*(b-x),.422,BRUN,BOIS)
            if x==-6.27:
                fronton(l,s)
                continue
            v=Z*s*10.363-Y*2.082
            for j in range(10):
                a=p+v*j*.1+Y*.116
                a1=a+X*(b-x)
                o.face([a,a1,a1+v*.1,a+v*.1],melange(JADE,1.+.063*(j%3)),TUILE)
                o.face([m-Y*.214 for m in (a,a+v*.1,a1+v*.1,a1)],GRÈGE,GRÈS)
                o.poutre(a,a1,.104,NUIT,ÉMAIL)
            for k in range(5):
                a=p+X*(b-x)*k*.2
                t=a+v
                o.poutre(a+Y*.112,t+Y*.112,.117,JADE,ÉMAIL)
                disque(d,t+Y*.111,Z*s,.182,.123,OR,LAITON,8)
            m=q((b+x)*.5,8.784,s*8.38)
            o.poutre(m,m+Y*1.803,.057,OR,LAITON)
            l.lampe(m-Y*.394,X,1.58,1.34,9.266)
        for k in range(30):
            def t(a,j):
                w=pi*j/30
                return q(a,10.214+6.53*sin(w),8.613*cos(w))
            p0,p1,p2,p3=t(x,k),t(b,k),t(b,k+1),t(x,k+1)
            o.poutre(p0,p1,.108,HELIOS if k%4==0 else NUIT,FER)
            if 12<=k<=17 and abs(x)<20.4:
                for s in (p0,p3):
                    d.poutre(s,p2 if s==p0 else p1,.063,OR,LAITON)
                continue
            o.face([p0,p1,p2,p3],melange(ARDOISE,.923+.147*(k%2)),TUILE)
            o.face([p-Y*.124 for p in (p3,p2,p1,p0)],GRÈGE,GRÈS)
        if x==-6.27:
            for y,e in ((10.,2.674),(9.72,2.234),(9.372,1.754)):
                anneau(o,q(0.,y,0.),X,Z,e,.104,OR,LAITON,32)
            for j in range(10):
                u=radial(j*tau/10)
                t=q(0.,10.,0.)+u*2.666
                d.poutre(t,q(0.,9.318,0.)+u*1.771,.057,OR,LAITON)
                t1=q(0.,14.61,0.)+u*2.943
                o.poutre(t,t1,.037,OR,LAITON)
                o.poutre(t1,q(6.27 if u.x>=0 else -6.27,16.,u.z*3.153),.056,OR,LAITON)
                lanterne(o,t-Y*.394,u,1.586,"ffda87")
            l.g.eclairer(q(0.,8.833,0.),"ffeab2",13.336,3.67)
    for s in (-1,1):
        a=q(27.1*s,10.213,0.)
        for j in range(-4,5):
            t=a+Z*1.718*j
            o.poutre(t,t+Y*6.214*sqrt(1.-(j*.208)**2),.129,HELIOS,LAITON)
        o.poutre(a-Z*8.412,a+Z*8.412,.427,NUIT,BLOC)
        anneau(o,a+Y*2.724,Z,Y,2.39,.157,OR,LAITON,32)
        rosace(d,a+Y*2.724+X*.189*s,-Z*s,Y,2.115,JADE,n=9)
        for k in (-1,1):
            montant(l,q(27.1*s,0.,3.547*k),6.463,.371)
            p=q(27.1*s,2.776,k*6.08)
            l.bloc(p,(.729,5.552,4.994),GRÈGE,BLOC)
            treillis(o,d,p+Y*2.886,Z,4.375,2.067,JADE)
        cintre(o,q(27.1*s,6.219,0.),Z,X,3.328,2.811,.438,.741,GRÈGE,BLOC,17,claveaux=True)


def construire(g,sol):
    l=Lot(g,"rameaux_clef","SanctuaireDuReplat")
    dalle(l,q(0.,0.,0.),56.,38.08,.674)
    o,d=l.o,l.d
    for s in (-1,1):
        façade(l,s)
        palier(l,s)
        for a in (2.861,3.118,10.739,15.691):
            o.bloc(q(0.,.004,s*a),(54.771,.014,.132),JADE if a>3. else OR,ÉMAIL)
        for i in range(-9,10):
            t=q(i*2.792,.022,s*2.547)
            chevron(d,t,X,Z,.562,.258,JADE)
        for i in range(4):
            t=q(s*(10.11+i*3.973),0.,14.72)
            poterie(l,t,1.163,BLEU if i%2 else JADE)
    for i in range(3):anneau(d,q(0.,.023,0.),X,Z,1.887+i*.183,.023,HELIOS,LAITON,32)
    clef(l)
    voûte(l)
    l.ajouter()
    l=Lot(g,"rameaux_jardin_clef","ApprocheDuReplat")
    for s in (-1,1):
        for j in range(10):
            z=-24.06 if j==0 else 20.48+3.548*j
            a=solnu(sol,19,4.571*s,z)
            if j%3==0:
                montant(l,a-Y*.24,2.621,.173,GRÈGE)
                l.lampe(a+Y*2.76,X,1.164)
            else:pousse(g,5,a,j,1.101)
        for j,(x,z) in enumerate(((8.,-44.),(27.,-40.),(18.,31.),(34.,17.),(36.,-9.),(37.,1.))):
            a=solnu(sol,19,x*s,z)
            pousse(g,3+j%2,a,j+s,1.61 if not j else 1.112)
            for i in range(5):
                t=a+radial(i*2.399)*2.336
                t.y=sol.hauteur(t.x,t.z)
                pousse(g,5,t,i*.331,1.063,132)
        for j in range(7):
            a=solnu(sol,19,(10.119+2.996*j)*s,25.137,-.21)
            aiguille(l,a,1.414,1.214+.762*cos(j*.982),1.477,TUF)
    l.ajouter()
