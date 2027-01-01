"""L'éventail et ses bassins, circulation entre les œillets jusqu'aux deux magasins."""
# ruff: noqa: F403,F405
from lexio_salines_ouvrage import *


def q(a,r,y=0.):return P(*plan.éventail(a,r,plan.SEL+y))


def éventail(l,sol):
    o,d,c=l.o,l.d,l.c
    n=72
    for i in range(n):
        a,b=((j/n*2-1)*plan.BORD for j in (i,i+1))
        for j,(r,t) in enumerate(((21.784,38.663),(38.663,58.88),(58.88,76.736),(76.736,100.))):
            points=[q(x,z) for x,z in ((a,r),(a,t),(b,t),(b,r))]
            o.face(points,melange(CREME,1.+.034*sin(i*7.923+j)),BLOC)
            c.face(points,SEL)
            m,p=q(a,r,-.009),q(b,r,-.009)
            o.poutre(m,p,.074,TUF,GRÈS,.193)
        for t in (21.784,100.):
            p,m=q(a,t),q(b,t)
            bas=min(sol.hauteur(v.x,v.z) for v in (p,m))-1.467
            points=[p,m,P(m.x,bas,m.z),P(p.x,bas,p.z)]
            o.face(points,SABLE,GRÈS)
            if t==100. or abs((a+b)*.5)>.102:c.face(points,SEL)
            for h,col in ((.179,MIEL),(.421,NACRE),(.733,INDIGO)):
                o.poutre(p-Y*h,m-Y*h,.111,col,GRÈS,.194)
            if (t==100. and abs((a+b)*.5)>.044) or (t<35. and abs((a+b)*.5)>.13):
                o.poutre(p,m,.324,TUF,GRÈS,.351)
                c.poutre(p,m,.311,TUF,PLEIN,.337)
                if i%4==0:
                    y=sol.hauteur(p.x,p.z)
                    o.fut(P(p.x,y-.932,p.z),p+Y*.336,.719,.426,CREME,BLOC,8)
                    disque(o,p+Y*.365,Y,.473,.155,LAGON,ÉMAIL,10)
                    d.fut(p+Y*.376,p+Y*.761,.292,.061,OR,LAITON,8)
    for s in (-1,1):
        a=plan.BORD*s
        p,m=q(a,21.784),q(a,100.)
        v=(m-p).normalized()
        for i in range(14):
            r,t=p.lerp(m,i/14),p.lerp(m,(i+1)/14)
            mur=[r,t,t-Y*10.,r-Y*10.]
            o.face(mur,SABLE,GRÈS)
            c.face(mur,SEL)
            for h,col in ((.224,CREME),(.562,LAGON)):o.poutre(r-Y*h,t-Y*h,.216,col,GRÈS)
        garde(l,p+v*.211,q(a,38.387))
        garde(l,q(a,42.959),m-v*.318)
    # Double filet de céramique de la porte vers la goulotte d'entrée.
    for s in (-1,1):
        p=q(0.,22.)+X*s*1.292+Y*.009
        o.poutre(p,p+Z*77.426,.018,INDIGO,ÉMAIL,.157)
        for i in range(26):
            v=p+Z*(i*2.973+.711)
            d.face([v+Y*.017+X*x+Z*z for x,z in ((-.17,0.),(0.,-.37),(.17,0.),(0.,.37))],OR,ÉMAIL)


def œillet(l,j,i,n):
    o,d,c=l.o,l.d,l.c
    r,t=plan.RAYONS[j][1],plan.RAYONS[j+1][0]
    m=plan.BORD*((i+.5)*2/n-1.)
    a,b=m-plan.BORD/n+1.546/((r+t)*.5),m+plan.BORD/n-1.546/((r+t)*.5)
    col=(ÉCUME,("e1ac96","cb8688","c98289","d38c8e"),("dac6af","98beb1","9cc6c6","83bebd"),VERRE)[j][i%4]
    # Les margelles et la fine croûte de sel sont au-dessus du radier continu.
    def muret(p,z):
        o.poutre(p+Y*.165,z+Y*.165,.309,SABLE,GRÈS,.321)
        o.poutre(p+Y*.331,z+Y*.331,.098,SEL,BLOC,.391)
        c.poutre(p+Y*.177,z+Y*.177,.364,SEL,PLEIN,.373)
    for x in (a,b):
        muret(q(x,r),q(x,t))
        for h in (r,t):disque(o,q(x,h,.366),Y,.291,.084,TUF,GRÈS,8)
    k=9
    for h in range(k):
        x,y=a+(b-a)*h/k,a+(b-a)*(h+1)/k
        for z in (r,t):muret(q(x,z),q(y,z))
        for e in range(3):
            y1,y2=r+(t-r)*e/3,r+(t-r)*(e+1)/3
            teinte=melange(col,1.+.049*sin(h*1.23+e*1.784))
            o.face([q(g,f,.181) for g,f in ((x,y1),(x,y2),(y,y2),(y,y1))],teinte,VITRE)
        for e in (0,1):
            z=r+.212 if not e else t-.214
            o.face([q(g,f,.188) for g,f in ((x,z),(x,z+.039+.161*sin(i+h*2.712)**2),
                                           (y,z+.129),(y,z))],FROID if j else SEL,ÉMAIL)
        if (h+i)%3==0:
            z=r+(t-r)*(.283+.41*sin(2.137*i+h)**2)
            d.face([q(x,z,.199),q(y,z+.072,.199),q(y,z+.163,.199),q(x,z+.037,.199)],FROID,ÉMAIL)
    u=X*cos(m)-Z*sin(m)
    v=u.cross(Y)
    p=q(m,r,.374)
    for s in (-1,1):
        t0=p+u*s*.571
        o.fut(t0-Y*.311,t0+Y*.799,.104,.083,CHENE,BOIS,8)
        disque(d,t0+Y*.771,Y,.119,.099,OR,LAITON,9)
    relief(o,p+Y*.237,(1.091,.593,.133),CHÂTAIGNE,BOIS,u)
    disque(o,p+Y*.771,Y,.236,.13,PETROLE,ÉMAIL)
    disque(d,p+Y*.657,Y,.042,.637,FERRE,FER,8)
    o.poutre(p+Y*.917-u*.412,p+Y*.917+u*.412,.083,OR,LAITON)
    c.bloc(p+Y*.434,(1.377,1.067,.267),SEL,PLEIN,equerre(u))
    if j<2:
        for s in (-1,1):
            x=m+s*.234*(b-a)
            p=q(x,t-2.139,.076)
            o.fut(p,p+Y*1.127,1.283,.106,NACRE,ROC,9,nuance=.094,angle=i)
            c.fut(p,p+Y*1.113,1.226,.112,NACRE,PLEIN,8)
            for k in range(11):
                a0=k*2.337
                d.bloc(p+radial(a0)*.826+Y*.379,(.118,.117,.127),FROID,ROC,equerre(radial(a0)))
    if j>=2 and i%2==0:
        q0=q(m,t-.78,.227)
        o.fut(q0,q0+Y*.174,.306,.259,MIEL,BOIS,10)
        cable(d,q0+Y*.139,p+Y*.147,.115,.019,TUF,7)


def magasin(l,m,u,k):
    o,d,c=l.o,l.d,l.c
    v=u.cross(Y)
    ton=LAGON if k else CORAIL
    parasol(l,m,u,6.446,3.124,3.934,ton,.267)
    a=meuble(o,c,m+v*.568,u,4.114,.827,.946,CHENE)
    registre(d,a-u*1.123,u)
    for j in range(3):
        q=a+u*(.128+j*.549)
        disque(o,q+Y*.047,Y,.213,.087,MIEL,BOIS,10)
        disque(o,q+Y*.129,Y,.196,.183,(SEL,"da9b81",FROID)[j],ROC,9)
        anneau(d,q+Y*.127,u,v,.228,.027,OR,LAITON,14)
    for j in (-1,1):
        x=m+u*j*2.527-v*.33
        baril(o,x,.982,.36)
        disque(c,x+Y*.464,Y,.358,.911,CHENE,PLEIN,8)
    l.lampe(m+Y*2.97,u,1.155)
    cable(o,m-u*2.883+Y*4.-v*1.292,m+u*2.887+Y*3.402-v*1.292,.471,.018)
    for j in range(9):
        x=(j+.5)/9
        q=m+u*(x-.5)*5.77+Y*(4.-.598*x-.471*x*(1.-x)*4)-v*1.292
        o.face([q-u*.189,q+u*.189,q-Y*(.342+.073*(j%3))],NACRE if j%2 else ton,ÉTOFFE)
        disque(d,q-Y*.206,v,.048,.047,OR,LAITON,7)


def composer(g,sol):
    p=Lot(g,"salines_tables","TablesEnEventail")
    éventail(p,sol)
    for j,n in enumerate((4,8,8,12)):
        for i in range(n):œillet(p,j,i,n)
    for s in (-1,1):
        repère(p,q(0.,23.)+X*s*2.927,X,2)
        for i,angle0 in enumerate((.15,.36,.592,.821)):
            a=angle0*s
            u0=X*cos(a)-Z*sin(a)
            m=q(a,98.368)
            if i==2:magasin(p,m,u0,int(s==1))
            elif i==0:repère(p,m,u0,i)
            else:objet(g,"Saunier",m,i,angle(u0))
            if i!=1:
                b=q(a,41.227)
                objet(g,"Saunier",b,i+1,angle(u0),.884)
        for j in range(6):
            a=s*(.129+j*.126)
            p0=q(a,79.121)
            u0=X*cos(a)-Z*sin(a)
            if j%2:
                caisse(p.o,p0,(1.172,.623,.911),u0,True)
                p.c.bloc(p0+Y*.312,(1.172,.623,.911),SEL,PLEIN,equerre(u0))
            else:banc(p.o,p.d,p.c,p0,u0,2.733)
    points=[P(*m) for m in plan.accès(sol)]
    gradins(p.o,p.c,points,4.151,teinte=CREME,socle=TUF,nez=NACRE,pente=.17,bord=.172,bas=10.)
    for s in (-1,1):
        a,b=[t+X*s*1.891 for t in points]
        garde(p,a.lerp(b,.121),b-X*s*.079,LAGON,True)
    p.ajouter()
