"""Le seuil naturel du lac annulaire et les berges au trait d'eau mesuré."""
# ruff: noqa: F403,F405
from friben_mail_bosquets import *
import friben_mail_plan as plan

GRANIT=("494956","675962","8b7374","af927b","bfaa91","827879")


def aiguille(l,p,x,h,z,teinte,*,sommet=True,contact=True):
    """Prisme de granite désaxé. Un profil de joints de fer suit la pierre."""
    o,c,d,r=l.o,l.c,l.d,l.r
    e=radial(r.random()*tau)*min(x,z)*r.uniform(.166,.524)
    niveaux=[(-.23,1.08),(.127,1.09),(.43,.934),(.447,.922),(.68,.976),(.882,.812),(1.,.51)]
    b=None
    n=r.randint(7,10)
    coins=[(P(x*cos(i*tau/n),0.,z*sin(i*tau/n))*r.uniform(.863,1.138),r.uniform(-.041,.041)) for i in range(n)]
    for j,(u,v) in enumerate(niveaux):
        a=[p+e*u+Y*((u+k)*h)+q*v*r.uniform(.957,1.047) for q,k in coins]
        if b:
            for i in range(n):
                contour=[b[i-1],a[i-1],a[i],b[i]]
                t=melange(teinte,r.uniform(.849,1.123)*(.79+.042*j))
                o.face(contour,t if j!=3 else LIN,ROC if j!=3 else GRÈS)
                if contact:c.face(contour,teinte)
        b=a
    centre=p+e+Y*(1.021*h)
    for i in range(n):
        q=[a[i],a[i-1],centre]
        o.face(q,l.r.choice(FEUILLES) if sommet else teinte,MOUSSE if sommet else ROC)
        if contact:c.face(q,teinte)
        if sommet and i%2==0:
            t=centre.lerp(a[i],.518)-Y*.051
            gerbe(d,t,r,r.uniform(.384,.897),True,teintes=FEUILLES,n=7)
            b=a[i]
            if h<3.788:continue
            u=(b-centre).normalized()
            fin=b+u*.785-Y*r.uniform(1.33,2.966)
            d.courbe([t,b+u*.229,fin],[.087,.052,.016],LAQUE,TRONC,5)
            for k in range(7):
                v=radial(k*2.399)
                feuille(d,(b+u*.229).lerp(fin,k*.147),v*.311-Y*.165,v.cross(Y)*.172,r.choice(FEUILLES))


def arche(l,p,x,z,h,e):
    """Les deux culées s'évasent. L'intrados plonge davantage du côté de la grande pile."""
    o,d,c,r=l.o,l.d,l.c,l.r
    a,b,c0,e0=(None,)*4
    for i in range(25):
        t=i*pi/24
        v=Z*cos(t)+Y*sin(t)
        a1=p+Z*(z*cos(t))+Y*(h*sin(t))+X*(x*.21*sin(2*t))
        u=a1+v*e*r.uniform(.764,1.314)
        a2=a1+X*(x*r.uniform(.443,.592))
        b2=a1-X*(x*r.uniform(.427,.554))
        c2=u-X*(x*r.uniform(.384,.669))
        e2=u+X*(x*r.uniform(.344,.676))
        if i:
            for k,face in enumerate(([a,a2,b2,b],[b,b2,c2,c0],[c0,c2,e2,e0],[e0,e2,a2,a])):
                col=l.r.choice(GRANIT[1:4]) if k else GRANIT[0]
                o.face(face,col,ROC)
                c.face(face,col)
            if i%2==0:
                a3=b.lerp(c0,.34)-X*.162
                b3=b2.lerp(c2,.34)-X*.162
                o.poutre(a3,b3,.137,LIN,GRÈS)
            if i%3==0:
                q=a2.lerp(b2,.673)+Y*.132
                d.fut(q,q-Y*r.uniform(.376,e*.726),.192,.042,GRANIT[2],ROC,5)
            if 5<i<21 and i%2:
                p0=c2.lerp(e2,.513)-Y*.084
                gerbe(d,p0,r,e*.379,True,teintes=FEUILLES,n=9)
                br=radial(t)
                d.courbe([p0,c2,c2-X*.723-Y*r.uniform(1.41,e*1.864)],[.124,.077,.023],LAQUE,TRONC,6)
                toupet(d,c2,br,r,FEUILLES,False)
        a,b,c0,e0=a2,b2,c2,e2


def cap(g,sol):
    def p(x,t,v=0.):return P(x,sol.hauteur(x,-220.+t)+v,-220.+t)
    l=Lot(g,"mail_voute","VouteDuCap")
    r=l.r
    arche(l,p(-3652.,0.,-.99),11.179,7.691,11.629,3.911)
    for s in (-1,1):
        a=p(-3652.,s*12.091,-.735)
        aiguille(l,a,6.821,12.803 if s==1 else 19.465,5.917,GRANIT[3])
        for i in range(6):
            q=p(-3652.+r.uniform(-9.85,8.85),s*r.uniform(10.169,17.41),-.424)
            aiguille(l,q,r.uniform(2.07,5.91),r.uniform(4.661,10.711),r.uniform(2.647,5.34),r.choice(GRANIT))
        for x,t in ((-3658.,3.181),(-3645.,3.792),(-3603.,4.522)):
            q=p(x,s*t)
            greffer(g,PAIRE[0],q,0.,.623)
            g.eclairer(q+Y*2.137,"ffd097",5.735,1.474)
        for i in range(23):
            x=-3738.+i*5.61
            if -3663.<x<-3640.:continue
            z=s*r.uniform(5.534,15.711)
            q=p(x,z,-.361)
            aiguille(l,q,r.uniform(.77,3.49),r.uniform(1.136,4.361),r.uniform(.71,2.271),r.choice(GRANIT[:4]))
            if i%3==1:
                greffer(g,ARBRES[0],p(x,z+s*4.183),i*.617,r.uniform(.759,1.094))
    l.ajouter()
    l=Lot(g,"mail_amer","AiguillesDuLarge")
    amer(l)
    r=l.r
    for s in (-1,1):
        for i in range(36):
            x=-3597.+i*2.574
            e=11.6 if x<-3551. else 21.
            v=(e+r.uniform(-.64,24.363))*s
            a=p(x,v,-1.012)
            haut=r.uniform(3.399,19.147)
            aiguille(l,a,r.uniform(2.12,6.2),haut,r.uniform(2.238,5.245),r.choice(GRANIT),sommet=i%3==1)
        for i in range(41):
            x=r.uniform(-3542.,-3475.)
            u=r.uniform(10.89,67.821)*s
            if x<-3512. and abs(u)<17.:continue
            q=p(x,u,-.065)
            aiguille(l,q,r.uniform(.481,2.286),r.uniform(.812,2.115),r.uniform(.614,2.16),
                     r.choice(GRANIT),sommet=False)
        q=P(-3524.12,2.563,-220.+8.484*s)
        greffer(g,PAIRE[1],q,pi*.5,1.076)
        for k in (-1,1):
            t=q+X*4.721*k
            l.fut(t,2.761,.201,LIN)
            l.lampe(t+Y*3.101,Z,1.422)
            cable(l.o,t+Y*2.562,t-X*k*3.053+Z*s*2.441+Y*1.133,.347,.047,OR,11)
            l.o.fut(t-X*k*3.053+Z*s*2.441,t-X*k*3.053+Z*s*2.441+Y*1.281,.092,.063,CHENE,TRONC,8)
    l.ajouter()
    l=Lot(g,"mail_ecueils","EcueilsDesCinqDents")
    arche(l,p(-3467.,-43.,-.77),21.63,21.8,27.491,7.763)
    for x,z,h in ((-3467.,-68.9,42.4),(-3467.,-16.2,24.9),(-3398.,45.1,36.7),(-3360.,59.6,29.3),(-3316.,-94.3,17.22)):
        q=p(x,z,-.8)
        aiguille(l,q,12.7,h,10.34,GRANIT[3])
        for i in range(12):
            q=p(x+r.uniform(-12.,12.),z+r.uniform(-9.,9.),-.774)
            aiguille(l,q,r.uniform(2.6,7.83),r.uniform(.21,.72)*h,r.uniform(2.9,6.62),r.choice(GRANIT),sommet=i%4==0)
    l.ajouter()


def bords(g,sol,carte):
    r=Random(8828106)
    for k,c in enumerate(carte["lacs"][2:4]):
        # Aucune plante ne naît sur le platelage. Quelques fenêtres longues sur l'étang.
        for i in range(217):
            x,z,dx,dz=plan.rivage(sol,c,tau*(i+r.uniform(-.283,.283))/217.)
            u=P(dx,0.,dz).normalized()
            v=u.cross(Y)
            q=P(x,plan.EAU,z)
            def libre(p):
                return not ((-217.<p.x<-145. and abs(p.z-771.)<21.) or
                            (152.<p.x<246. and abs(p.z-760.)<15.))
            if not libre(q):continue
            baie=sin(i*.306+k)+.347*sin(i*.713)
            if baie<-.721:continue
            for j in range(2 if baie<.1 else 4):
                t=q+u*r.uniform(-1.184,2.88)+v*r.uniform(-3.9,3.911)
                if not libre(t):continue
                t.y=sol.hauteur(t.x,t.z)
                greffer(g,RIVES[0 if t.y<1.064 else 2],t,r.uniform(0,tau),r.uniform(.626,1.312),137)
            if i%23 in (0,1,7,17):
                t=q+u*r.uniform(4.71,7.92)
                t.y=sol.hauteur(t.x,t.z)
                if libre(t):greffer(g,ARBRES[2 if i%3 else 1],t,r.uniform(0,tau),r.uniform(.921,1.193))
            if baie>.557:
                for j in range(5):
                    t=q-u*r.uniform(2.931,14.31)+v*r.uniform(-5.71,5.91)
                    if libre(t) and sol.hauteur(t.x,t.z)<.336:
                        greffer(g,RIVES[1],t,r.uniform(0,tau),r.uniform(.726,1.174),176)
    for z,centres in ((771.,((-190.,0.),(-214.,7.),(-177.,-23.),(-184.,23.))),
                      (760.,((210.,0.),(239.,-7.),(236.,15.),(222.,-16.)))):
        for x,t in centres:
            for j in range(4):
                a=P(x,plan.EAU,z+t)+radial(j*2.399)*r.uniform(.798,2.388)
                greffer(g,RIVES[1],a,j*.817,r.uniform(.79,1.09),183)


def construire(g,sol,carte):
    bords(g,sol,carte)
    cap(g,sol)


def amer(l):
    o,d=l.o,l.d
    q=P(-3521.3,2.569,-220.)
    disque(o,q,Y,3.757,.018,BLEU,ÉMAIL,48)
    for r in (1.14,3.304,3.776):
        anneau(o,q+Y*.018,X,Z,r,.023,HELIOS,LAITON,48)
    for i in range(24):
        u=radial(i*pi/12)
        v=u.cross(Y)
        t=q+Y*.018
        f=t+u*(1.834 if i%2 else 3.341)
        for s in (-1,1):
            o.face([t+u*.591,f,t+u*1.14+v*s*.138],HELIOS if s>0 else CREME,LAITON)
        if i%2==1:disque(d,t+u*2.836,Y,.132,.029,OR,LAITON,6)
    disque(o,q+Y*.029,Y,.624,.012,OR,LAITON,12)
    # Deux lunettes fixes pour retrouver les aiguilles sur le plan d'eau.
    for s in (-1,1):
        p=P(-3516.271,2.563,-220.+6.076*s)
        axe=(P(-3467.,11.,-254.) if s<0 else P(-3398.,21.,-175.))-p
        u=axe.normalized()
        v=u.cross(Y).normalized()
        l.fut(p,1.173,.167,TUF)
        m=p+Y*1.481
        disque(o,p+Y*1.262,Y,.194,.23,BLEU,FER,10)
        disque(o,m,v,.159,.764,HELIOS,LAITON,12)
        for signe in (-1,1):
            a=p+Y*1.17
            o.poutre(a,m+v*(.34*signe),.086,FERRE,FER)
        for a,b,r,c,ton in ((-.776,-.527,.071,.074,FERRE),(-.534,-.122,.094,.112,OR),
                            (-.121,.787,.198,.271,BLEU),(.779,.929,.293,.311,HELIOS)):
            o.fut(m+u*a,m+u*b,r,c,ton,LAITON,12)
        for t in (.167,.271,.391):
            disque(d,m+u*t,u,.205+.094*t,.033,OR,LAITON,12)
        disque(d,m+u*.934,u,.269,.019,LAGON,VITRE,12)
        disque(d,m-u*.781,u,.061,.017,BLEU,VITRE,10)
