"""Champs ondulants, escarpement et lisière palustre du lac de Pramio."""
# ruff: noqa: F403,F405
from lexio_pramio_atelier import *
from lexio_pramio_verger import VERTS


def talus(t):
    q=P(t[0],0.,t[1])
    return q


def chemin(m,sol,trace,largeur):
    """Rééchantillonner le centre, les bords et les joints sur les triangles."""
    pts=[]
    for a,b in zip(trace,trace[1:]):
        p,q=talus(a),talus(b)
        n=ceil((q-p).length/.829)
        pts.extend(p.lerp(q,i/n) for i in range(n))
    pts.append(talus(trace[-1]))
    ruban=m.g.lot(m.cle,"SentierPramio"+str(round(largeur)))
    gauche=None
    for i,q in enumerate(pts):
        u=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
        v=Y.cross(u)
        l=largeur*(.5+.026*sin(i*.279))
        bande=[]
        for k in (-1.,-.903,-.54,-.22,.22,.54,.903,1.):
            a=q+v*l*k
            a.y=sol.hauteur(a.x,a.z)+.015
            bande.append(a)
        if gauche is not None:
            for j in range(len(bande)-1):
                t="aa8f64" if j in (0,6) else ("c3a87c" if j==3 else "d3b88a")
                ruban.face([gauche[j],bande[j],bande[j+1],gauche[j+1]],melange(t,.987+.016*sin(i*.972)),TERRE)
        gauche=bande
        if i%2==1:
            t=bande[1 if i%4==1 else -2]
            m.d.boule(t-Y*.036,(.158,.085,.131),m.r.choice((TUF,OCRE,CREME)),ROC,6,3)
    m.g.ajouter(m.cle,ruban)


def gerbier(g,k):
    m=Motif(g,PRES,"Moisson"+str(k))
    r=m.r
    for i in range(65):
        p=P(r.uniform(-2.614,2.614),-.177,r.uniform(-1.992,1.992))
        u=radial(2.4*i)
        v=u.cross(Y)
        a=p+Y*r.uniform(.845,1.382)+X*.134
        c=r.choice(("f0b840","c39529","efc75c","eab34e"))
        m.o.face([p-u*.174,a-u*.052,a+u*.049,p+u*.141],c,PLEIN)
        m.o.face([p-v*.158,a+Y*.081,p+v*.189],melange(c,.891),PLEIN)
        if i%3==0:
            b=a+Y*.226+X*.099
            m.d.face([a-u*.041,b-u*.064,b+u*.049,a+u*.041],PAILLE,PLEIN)
            m.d.poutre(a,b,.037,OCRE,BOIS)
    return m.finir()


def roseaux(g,k):
    m=Motif(g,PRES,"Roselière"+str(k))
    for j in range(22):
        u=radial(2.394*j)
        v=u.cross(Y)
        a=u*m.r.uniform(.156,1.316)-Y*.47
        t=a+Y*m.r.uniform(1.047,2.433)+u*m.r.uniform(.113,.342)
        m.o.face([a-v*.046,t,a+v*.049],FORET,PLEIN)
        for s in (-1,1):
            b=a.lerp(t,.478)+u*.236*s
            m.o.face([a-v*.06,b-v*.083,b+v*.086,a+v*.061],m.r.choice(VERTS[k]),PLEIN)
            m.o.face([b-v*.082,t+u*.406*s,b+v*.086],m.r.choice(VERTS[k]),PLEIN)
        if j%4==0:
            disque(m.d,t,Y,.044,.284,CUIR,BOIS,5)
    return m.finir()


def rocher(g,k):
    """Joints de schiste et deux bancs aux chants rompus."""
    m=Motif(g,VERG,"Schiste"+str(k))
    for i in range(3):
        q=Y*(.269*i-.677)+X*(.177*i-.16)
        n=8
        v=.92-.144*i
        points=[radial(tau*j/n)*m.r.uniform(.867,1.123)*v for j in range(n)]
        a=[q+e-Y*m.r.uniform(.197,.415) for e in points]
        b=[q+e*.968+Y*m.r.uniform(.176,.303) for e in points]
        sommet=q+Y*.324
        for j in range(n):
            col=m.r.choice(("756452","826c54","716454","5d524b"))
            m.o.face([a[j-1],a[j],b[j],b[j-1]],col,ROC)
            m.o.face([b[j],b[j-1],sommet],melange(col,1.288),ROC)
        if i==2:
            touffe(m.d,sommet,m.r,.41,PAILLE,8)
    m.c.fut(-Y*.793,Y*.153,.889,.565,"72685c",PLEIN,8)
    return m.finir()


def champs(g,sol,verger,recul):
    m=Fixe(g,"champs","Moissons")
    chemin(m,sol,GREVE,3.682)
    chemin(m,sol,CRETE,2.272)
    epis=[gerbier(g,k) for k in range(3)]
    p=talus(BIF)
    p.x-=3.619
    p.y=sol.hauteur(p.x,p.z)
    m.fut(p-Y*.593,p+Y*3.956,.189,.116,CHENE,BOIS,8)
    for j,q in enumerate((talus(GREVE[2]),talus(CRETE[2]))):
        q.y=p.y
        v=(q-p).normalized()
        a=p+v*.837+Y*(3.174-.738*j)
        m.o.bloc(a,(2.166,.578,.156),IRIS if j else AZUR,BOIS,equerre(v))
        for s in (-1,1):
            corolle(m.d,a+v.cross(Y)*.084*s,v*s,Y,.236,ROUILLE)
    lanterne(m.o,p+Y*4.238,X,.884,AMBRE,FERRE)
    for x,z,n,w in ((-2369.,2936.,13,7),(-2327.,2953.,10,8),(-2264.,2952.,14,10),(-2211.,2932.,9,6)):
        for i in range(-n//2,n//2+1):
            for j in range(-w//2,w//2+1):
                a=x+i*4.783+j*.799
                b=z+j*3.708-i*.478
                if b<2920. or not recul.libre(a,b,3.037): continue
                q=P(a,sol.hauteur(a,b),b)
                epis[(i+j)%3].pose(q,-.101,1.,56,198)
                pts=[]
                for dx,dz in ((-2.389,-1.856),(-2.389,1.856),(2.389,1.856),(2.389,-1.856)):
                    u,v=a+dx+dz*.2149,b+dz-dx*.0998
                    pts.append(P(u,sol.hauteur(u,v)+.059,v))
                m.o.face(pts,melange("c8a545",1.+.081*sin(i)),TERRE)
    for i in range(56):
        x,z=m.r.uniform(-2432.,-2176.),m.r.uniform(2918.,2984.)
        if not recul.placer(x,z,3.376): continue
        t=verger["Olivier" if i%4==0 else "Cyp",i%3]
        t.pose(P(x,sol.hauteur(x,z),z),m.r.uniform(0.,tau),m.r.uniform(.821,1.287))
    m.ajouter()


def bancs(g,sol,verger,recul):
    """Sonder le niveau réel de la rive le long de rayons elliptiques.

    Le contour de dessin sert de point de départ. Le profil de terrain
    fournit chaque franchissement et l'altitude des nouvelles assises.
    """
    m=Fixe(g,"rives","Roselières")
    r=m.r
    schiste=[rocher(g,k) for k in range(3)]
    herbes=[roseaux(g,k) for k in range(3)]
    a=radians(-16.)
    def libre(x,z):
        return not (-2393.<x<-2339. and 3022.<z<3091.) and not (-2295.<x<-2277. and 3033.<z<3066.)
    for j in range(317):
        t=tau*j/317
        dx,dz=478.*cos(t),297.*sin(t)
        u=X*(dx*cos(a)-dz*sin(a))+Z*(dx*sin(a)+dz*cos(a))
        depart=P(LAC[0],.55,LAC[1])
        def h(t):
            q=depart+u*t
            return sol.hauteur(q.x,q.z)
        bas,haut=.603,1.419
        if h(bas)>.55 or h(haut)<.55: continue
        for _ in range(12):
            q=(bas+haut)*.5
            if h(q)<.55: bas=q
            else: haut=q
        p=depart+u*haut
        u.normalize()
        v=Y.cross(u)
        voisin=(p-P(-2352.,.55,3052.)).length<232.
        if not libre(p.x,p.z): continue
        n=6 if voisin else 2
        for k in range(n):
            q=p+u*r.uniform(-2.482,1.339)+v*r.uniform(-4.433,4.671)
            q.y=sol.hauteur(q.x,q.z)
            if q.y<.132 or q.y>1.148 or not libre(q.x,q.z): continue
            herbes[(k+j)%3].pose(q,r.random()*tau,r.uniform(.81,1.44),67,215)
            if voisin and k==2 and q.y<.531:
                for i in range(8):
                    b=q-u*r.uniform(1.,4.911)+v*r.uniform(-2.,2.)
                    b.y=.607+r.uniform(-.011,.03)
                    disque(m.o,b,Y,r.uniform(.167,.362),.034,OLIVE,ÉMAIL,8)
                    if i%4==0:
                        for k in range(7):
                            f=radial(k*2.39)
                            m.d.face([b-f*.007+Y*.018,b+f*.132+Y*.126,
                                      b+f*.057+Y*.058+f.cross(Y)*.061],LAIT,PETALE)
        q=p+u*r.uniform(2.117,7.151)
        q.y=sol.hauteur(q.x,q.z)
        if j%5 and recul.libre(q.x,q.z,5.866) and libre(q.x,q.z):
            e=r.uniform(2.41,5.741)
            schiste[j%3].pose(q,r.random()*tau,(e,e*r.uniform(.65,1.234),e*.958))
        if j%4!=3:
            q=p+u*r.uniform(12.419,37.511)
            q.y=sol.hauteur(q.x,q.z)
            if libre(q.x,q.z) and q.y>1.171 and recul.placer(q.x,q.z,4.119):
                verger["Olivier" if j%3 else "Cyp",j%3].pose(q,r.random()*tau,r.uniform(.942,1.596))
    # Contreforts du promontoire, de part et d'autre du dernier lacet.
    for i in range(112):
        x,z=r.uniform(-2411.,-2210.),r.uniform(2981.,3054.)
        if not libre(x,z) or not recul.placer(x,z,3.728): continue
        q=P(x,sol.hauteur(x,z),z)
        if q.y<1.17: continue
        if i%4:
            e=r.uniform(2.23,3.288)
            schiste[i%3].pose(q,r.random()*tau,(e,e*r.uniform(.55,1.359),e*.888))
        else:
            verger["Cyp",i%3].pose(q,r.random()*tau,r.uniform(.991,1.428))
    m.ajouter()


def herbage(g,k):
    """Touffes basses à tiges croisées, sans carte de transparence."""
    m=Motif(g,PRES,"Accotement"+str(k))
    r=m.r
    for i in range(22):
        t=radial(2.4*i)
        p=t*r.uniform(.09,1.116)-Y*.166
        q=p+Y*r.uniform(.311,.633)+X*.142
        for j in range(3):
            u=radial(j*1.382+i)
            a=q+u*.181
            b=u.cross(Y)
            col=r.choice(VERTS[k]+(PAILLE,))
            m.o.face([p-b*.106,a,p+b*.068],col,PLEIN)
        if i%4==0:
            a=q+Y*.114
            m.d.poutre(p,a,.018,FORET,TRONC)
            for s in range(5):
                u=radial(s*tau/5)
                m.d.face([a,a+u*.098+Y*.041,a+u*.041+u.cross(Y)*.061],JASMIN[k],PETALE)
    return m.finir()


def accotements(g,sol,verger):
    r=Random(7136)
    motifs=[herbage(g,i) for i in range(3)]
    for n,trace in enumerate((GREVE,CRETE)):
        for a,b in zip(trace,trace[1:]):
            p,q=talus(a),talus(b)
            l=(p-q).length
            u=(q-p).normalized()
            for s in (-1,1):
                for i in range(ceil(l/.942)):
                    t=p+u*(i*.941)+u.cross(Y)*s*(r.uniform(2.849,4.611)-n*.531)
                    t.y=sol.hauteur(t.x,t.z)
                    if t.z<2912.57 or t.y<1.17 or min(distance(t.x,t.z,x,y) for t0 in (GREVE,CRETE) for x,y in zip(t0,t0[1:]))<2.1:continue
                    motifs[(i+n)%3].pose(t,r.random()*tau,r.uniform(.812,1.233),49,129)
    for i in range(388):
        q=P(r.uniform(-2401.,-2233.),0.,r.uniform(2969.,3066.))
        if min(distance(q.x,q.z,a,b) for t in (GREVE,CRETE) for a,b in zip(t,t[1:]))<2.367:continue
        q.y=sol.hauteur(q.x,q.z)
        if q.y<.751: continue
        motifs[i%3].pose(q,r.random()*tau,r.uniform(1.071,1.477),61,148)
    for x,z in ((-2320.6,2942.),(-2327.81,2969.),(-2346.74,2972.),(-2361.34,3012.518),
                (-2344.18,3021.092),(-2281.42,3046.287),(-2291.947,3047.118)):
        verger["Olivier",1].pose(P(x,sol.hauteur(x,z),z),r.random()*tau,1.173)
