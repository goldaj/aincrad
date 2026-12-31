"""Le seuil boisé du lac occidental et l'enceinte des Elfes de la forêt.

Progressive 9 situe le fort au sud-ouest. L'architecture, les défenses
et la vie matérielle suggérée sur le quai relèvent de l'interprétation.
"""
from rovia_sylvain import *
from gradins_blender import gradins,balustrade
from rovia_amarres import balise,corde
from rovia_squares import massif,marqueterie
from rovia_negoces import fardage
from rovia_ponts import paves

COURONNE=11.282


def creneau(o,c,p,u,l,r):
    n=ceil(l/2.664)
    v=u.cross(Y)
    axes=equerre(u)
    for k in range(n):
        q=p+u*l*((k+.5)/n-.5)
        o.bloc(q+Y*.321,(l/n-.014,.642,.577),PIERRE,BLOC,axes)
        o.bloc(q+Y*.981,(l/n*.561,.68,.576),PIERRE,BLOC,axes)
        o.bloc(q+Y*1.418,(l/n*.613,.218,.689),CLAIR,GRÈS,axes)
        o.bloc(q-v*.28-Y*.143,(l/n-.024,.237,1.08),CLAIR,GRÈS,axes)
        for j in (-1,1):
            t=q+u*.323*j-v*.424-Y*.262
            o.poutre(t,t+v*.54-Y*.884,.284,BAS,GRÈS)
    c.bloc(p+Y*.622,(l,1.251,.59),PIERRE,PLEIN,axes)


def abord(g,r):
    cle="escaliers_sylvains"
    o=g.lot(cle,"MarchesSylvaines")
    c=g.contact(cle,"QuatreVolees")
    # Les paliers suivent le sillon plus bas, dans le relief existant.
    profil=[(2803.,1.108),(2808.,1.429),(2825.,6.37),(2828.,6.68),
            (2844.,11.74),(2847.,12.12),(2863.,16.98),(2866.,17.29),
            (2883.,21.738),(2886.,21.737),(2893.,SOL)]
    pts=[point(-2900.,y,z) for z,y in profil]
    vol=gradins(o,c,pts,5.51,teinte=PIERRE,socle=BAS,nez=CLAIR,bas=-2.3)
    for s in (-1,1):
        p=point(-2900.+s*7.77,1.396,2809.6)
        pavage(o,c,p,10.063,8.034,BAS,ep=3.931)
        paves(o,p+Y*.011,X,10.04,8.,PIERRE)
        for i in range(5):
            q=p+X*(i-2)*1.986-Z*4.08
            o.taille_douce(q-Y*.13,(1.971,.273,.447),CLAIR,GRÈS,k=2,coupe=.037)
            a=q-Z*.409
            o.fut(a-Y*2.83,a+Y*.681,.24,.221,CHATAIGNE,BOIS,10)
            o.fut(a+Y*.56,a+Y*.747,.238,.246,BRONZE,LAITON,10)
            c.fut(a-Y*.661,a+Y*.668,.239,.237,BAS,PLEIN,8)
            for k in range(3): anneau(o,a+Y*(.171+.059*k),X,Z,.243,.027,CORDAGE,BOIS,12)
        for x,z,k in [(-2.87,-1.643,4),(-1.62,-1.468,2),(3.75,2.52,0),(.366,2.352,1)]:
            fardage(g,c,p+X*s*x+Z*z,r.uniform(-.27,.14),k)
        # La barque est tenue par l'avant et par l'arrière.
        t=point(-2900.+s*8.46,1.,2803.23)
        g.pose("gondoles","Cinabre" if s<0 else "Ardoise",t,pi*.5 if s>0 else -pi*.5)
        c.bloc(t+Y*.197,(5.83,.661,1.92),BAS,PLEIN)
        for j in (-1,1):
            cable(o,t+X*j*2.491+Y*.413,p-Z*4.49+X*3.964*j+Y*.27,.142,.024)
        balustrade(o,c,vol[1:],s*2.594,pierre=BAS,metal=BRONZE,main=DORURE,rythme=2.97)
        for k in [1,3,5,7,9]:
            b=pts[k]+X*s*(3.661 if k==1 else 3.282)-Z*.962
            o.bloc(b-Y*1.391,(1.36,3.722,1.546),BAS,BLOC)
            o.bloc(b+Y*.493,(1.49,.18,1.625),CLAIR,GRÈS)
            c.bloc(b-Y*1.217,(1.25,3.533,1.538),BAS,PLEIN)
            b+=Y*.607
            balise(g,o,c,b,X,Z,ROUGE if k<5 else VERT,3.451 if k%4==3 else 4.241)
            if k in (3,7):
                t=b+Y*4.3
                o.fut(b,t,.152,.113,BRUN,BOIS,9)
                o.poutre(t-X*1.032,t+X*1.032,.073,BRONZE,LAITON)
                drapeau(o,t-Z*.257,X,Z,1.927,3.593,ROUGE)
                insigne(o,t-Z*.496-Y*1.62,X,.637)
            couleur(g,b+X*s*.453-Z*.631,pi*s,r,1.133,2 if s==-1 else 4)
    g.ajouter(cle,o,c)


def sources(g,t,r):
    """Les venues d'eau affleurent dans deux brèches du rebord de l'île."""
    cle="lisiere_fort"
    o=g.lot(cle,"RacinesDuLevant")
    c=g.contact(cle,"ChenesFort")
    for s in (-1,1):
        for i in range(23):
            x=-2900.+s*(12.714+i*6.993)
            h=t.rive(x,2707.,0.,1.,333.,18.)
            if not h: continue
            z=h[1]-r.uniform(.0,7.3)
            hauteur=t.hauteur(x,z)
            a=r.uniform(-.491,.271)+.301*s
            haut=min(22.84,hauteur+r.uniform(1.63,6.11))
            u=radial(a-pi*.5)
            b=point(x,haut,z)
            banquette(g,b,u,r.uniform(7.81,14.61),r.uniform(11.9,19.37),r.uniform(7.12,12.415),r,i%4==0)
            a1=t.rive(x,2707.,0.,1.,333.,1.)
            if not a1: continue
            q=point(x,1.,a1[1])
            # La retombée au lac et le ressaut sont pris depuis le rivage
            # mesuré. Les décrochements cachent la pente derrière la chute.
            n=q+Z*r.uniform(.233,3.223)
            f=abs(i-(4 if s==1 else 8))
            hauteur2=haut*r.uniform(.713,.981)
            if f<2:
                n.z=q.z-.941
                hauteur2=haut+.842
                p=point(x,1.,n.z-1.071)
                projetee(g,p,a-pi*.5,hauteur2-1.1,8.781 if f==0 else 4.38,4.291,r,f==0)
            else:
                g.pose("frondes","Canop%d"%(i%6),b-u*3.04,i,(2.81,1.931,2.634))
            p=point(x,hauteur2,n.z)
            # Une seconde banquette resserre le pied et monte par gradins.
            banquette(g,p,u,10.616,hauteur2+1.886,11.216,r,i%4==0,nu=f<2)
            v=p.lerp(b,.55)
            v.y=.524*p.y+.476*b.y+r.uniform(-.512,1.331)
            profondeur=max(8.,abs(p.z-b.z)*1.043)
            banquette(g,v+u*profondeur*.398,u,12.328,v.y+1.69,profondeur,r,f%4==0)
            if i%2==1:
                pousse(g,o,v,u,r,r.uniform(2.542,3.45),c)
            for k in range(2):
                v0=p-u*3.798+Z*r.uniform(-2.731,3.133)+X*r.uniform(-3.17,3.17)
                g.pose("frondes","Canop%d"%r.randrange(7),v0,k+i,(2.39,1.911,1.874))
            if f>1 and i%3==2:
                p0=p+u*2.514
                p0.y=hauteur2*r.uniform(.437,.79)
                banquette(g,p0,u,8.663,p0.y+2.244,8.61,r,i%2==1)
            if i%2==0:
                t0=b-u*7.323
                t0.y=t.hauteur(t0.x,t0.z)
                pousse(g,o,t0,u,r,r.uniform(2.42,5.36),c)
            for j in range(2):
                k=q+X*r.uniform(-2.04,2.04)+Z*r.uniform(-2.835,5.775)
                r0=r.uniform(1.374,6.916)
                k.y=max(1.,t.hauteur(k.x,k.z))+.57*r0
                banquette(g,k,u,r0*1.35,r0,r0*1.14,r,i%6==1)
        for x,z,h,e in [(22,-78,10.69,.783),(42,-69,11.17,.933),(66,-76,22.4,.789),
                               (84,-62,21.894,.844),(98,-44,27.523,1.135),(89,-13,36.16,.898),
                               (111,8,27.841,.873),(92,39,22.681,1.074),(71,78,40.5,1.093),
                               (31,78,36.2,.974)]:
            p=ici(x*s,z)
            p.y=t.hauteur(p.x,p.z)
            chene(g,o,c,p,r.random()*tau,h*r.uniform(.913,1.141),r,e)
        for k in range(32):
            p=ici(s*r.uniform(5.8,81.631),r.uniform(-86.,-61.9))
            if abs(p.x+2900.)<21.3 and p.z>2902.: continue
            p.y=t.hauteur(p.x,p.z)
            touffe(g,p,r,r.uniform(1.06,2.205),fleuri=k%3==0)
            if k%2==1: couleur(g,p,k,r,r.uniform(.894,1.61))
    # Les souches et îlots de pied de falaise reprennent l'altitude réelle
    # du bord. Le cap central demeure ouvert sur les quatre volées.
    r0=Random(47107)
    for s in (-1,1):
        for k in range(31):
            x=-2900.+s*r0.uniform(19.,172.)
            if abs(x+2900.-(39. if s==1 else -68.))<13.: continue
            rebord=t.rive(x,2707.,0.,1.,333.,1.)
            if rebord is None: continue
            q=point(x,1.,rebord[1])
            a=r0.uniform(-.581,.302)+.18*s
            u=radial(a-pi*.5)
            h=r0.uniform(2.44,12.631)
            t0=q+u*r0.uniform(4.62,13.269)+Y*h
            if t0.z<2799.: continue
            banquette(g,t0,u,h*.81+5.,h+3.,h+3.,r0,k%3==0)
            if k%4==0:
                pousse(g,o,t0-u*2.446,u,r0,r0.uniform(1.134,3.711),c)
            for j in range(2):
                e=r0.uniform(1.932,5.12)
                a1=t0+u*r0.uniform(1.28,7.017)+X*r0.uniform(-1.881,1.838)
                a1.y=1.+e*r0.uniform(.146,.494)
                if a1.z<2796.: continue
                banquette(g,a1,u,e*1.16,e,e,r0,k%3==1)
    for s in (-1,1):
        for i in range(8):
            x=-2900.+s*(6.61+r0.uniform(.0,3.37))
            z=2834.3+i*6.178
            q=point(x,t.hauteur(x,z),z)
            couleur(g,q,-pi*.5*s,r0,r0.uniform(1.61,2.104))
            g.pose("frondes","Canop%d"%r0.randrange(7),q,i,(1.636,1.236,2.966))
            if i%3==1: pousse(g,o,q,-Z,r0,1.61,c)
    g.ajouter(cle,o,c)


def enceinte(g,r):
    cle="enceinte_de_sylve"
    o=g.lot(cle,"EnceinteDeSylve")
    c=g.contact(cle,"EnceinteDeSylve")
    z=-54.52
    for s in (-1,1):
        for x,y,k in [(13.91,z,1),(75.,z,0),(75.,7.,2),(75.,61.,0),(29.,61.,2)]:
            fortin(g,c,x*s,y,k,r.random()*tau)
        for x0,y0,x1,y1,h in [(17.318,z,75.,z,COURONNE),(75.,z,75.,7.,9.346),
                           (75.,7.,75.,61.,9.346),(75.,61.,.0,61.,10.48)]:
            a,b=ici(x0*s,y0),ici(x1*s,y1)
            rempart(g,o,c,a if s==1 else b,b if s==1 else a,h,r)
    # Large préau sous la herse et terrasse de guet. On y accède
    # de la cour par l'escalier logé contre le mur septentrional.
    portail(g,o,c,ici(0.,-58.97),X,Z,8.6,4.77,8.9,r)
    q=ici(0.,z,COURONNE)
    pavage(o,c,q,16.943,9.43,PIERRE,ep=.656)
    paves(o,q+Y*.018,X,16.984,9.5,CLAIR)
    creneau(o,c,q-Z*4.631,X,16.95,r)
    creneau(o,c,q+Z*4.527+X*1.77,-X,13.3,r)
    # Dans l'axe du passage, un bord de pierre et une arcade à la sortie.
    p=ici(-5.759,-46.957,COURONNE)
    pavage(o,c,p,3.719,5.673,PIERRE,ep=.733)
    for x in (-7.221,-4.37):
        a=ici(x,-45.76)
        o.bloc(a+Y*5.826,(.773,11.38,.713),BAS,BLOC)
        c.bloc(a+Y*5.363,(.776,11.23,.72),BAS,PLEIN)
        o.bloc(a+Y*9.542,(1.039,1.839,1.044),CLAIR,GRÈS)
    creneau(o,c,ici(-4.002,-46.927,COURONNE),Z,5.619,r)
    creneau(o,c,ici(-5.759,-44.268,COURONNE),-X,3.685,r)
    creneau(o,c,ici(-7.529,-48.865,COURONNE),-Z,2.171,r)
    vol=gradins(o,c,[ici(x,-45.99,y) for x,y in [(-44.1,.0),(-32.8,3.917),(-31.1,3.917),
                   (-20.7,7.51),(-18.941,7.51),(-7.556,COURONNE)]],
                   3.424,teinte=PIERRE,socle=BAS,nez=CLAIR,bas=21.217)
    for s in (-1,1):
        balustrade(o,c,vol,s*1.582,pierre=CLAIR,metal=BRONZE,main=DORURE)
    # Les volées ont leur propre parement par assises, indépendant
    # de la pente lissée où roulent les pieds du joueur.
    for a,b in zip(vol,vol[1:]):
        p,q=a[0],b[0]
        n=ceil((q.x-p.x)/.878)
        for k in range(n):
            t=p.lerp(q,(k+.5)/n)
            h=max(.126,t.y-SOL-.167)
            v=ici(t.x+2900.,-44.219)
            o.bloc(v+Y*(h*.5-.09),((q.x-p.x)/n-.008,h+.18,.236),r.choice(CAILLOUX),BLOC)
            o.bloc(t+Z*1.841-Y*.341,((q.x-p.x)/n-.008,.321,.343),CLAIR,GRÈS)
            if k%3==1 and h>1.17:
                couleur(g,v+Z*.316,k,r,1.017)
    for i in range(5):
        a=ici(-26.65+i*4.122,-44.034)
        h=3.762+i*1.217
        o.bloc(a+Y*h*.5,(.869,h,.918),PIERRE,BLOC)
        o.bloc(a+Y*h,(.952,.391,.977),BAS,GRÈS)
        c.bloc(a+Y*h*.492,(.879,h,.924),PIERRE,PLEIN)
        poterie(g,c,a+Z*.731,pi,r,1.17)
        if i:
            jour(o,a+X*2.+Y*.383+Z*.011,-X,1.078,2.36,False,CLAIR)
            ramee(g,a+X*2.+Z*.049+Y*(h+.042),pi,r,6,1.41,2.,280)
    g.ajouter(cle,o,c)


def allee(g,r):
    cle="parvis_de_sylve"
    o=g.lot(cle,"PavesDesChenes")
    c=g.contact(cle,"CoursDeSylve")
    # Accueil et guichet. La ligne des petites fleurs tire vers la porte.
    for p,w,d in [(ici(0.,-63.446),11.316,26.895),(ici(0.,-42.04),11.244,15.92),
                  (ici(-27.219,-38.512),43.194,7.719),(ici(26.212,-38.481),41.153,8.3),
                  (ici(0.,-12.932),51.629,42.287),(ici(0.,15.18),11.666,13.938)]:
        pavage(o,c,p,w,d,BAS)
        paves(o,p+Y*.009,X,w-.016,d-.013,PIERRE)
    for s in (-1,1):
        for i in range(23):
            p=ici(3.21*s,-75.87+i*1.78)
            o.bloc(p+Y*.013,(.481,.034,1.762),CLAIR,BLOC)
            p+=Y*.039
            o.face([p-Z*.478,p+X*.215,p+Z*.477,p-X*.215],JAUNE if i%2 else VERT,ÉMAIL)
        for i in range(3):
            p=ici(5.41*s,-74.45+i*4.816)
            massif(g,o,c,p,pi*.5,4.491,2.216,i%2,1.064,.394,int(i!=1))
        for x,z in [(7.61,-75.11),(5.678,-61.396),(6.871,-35.763)]:
            p=ici(x*s,z)
            o.bloc(p+Y*.718,(.684,1.593,.681),BAS,BLOC)
            o.bloc(p+Y*1.566,(.836,.303,.831),CLAIR,GRÈS)
            c.bloc(p+Y*.757,(.768,1.719,.771),BAS,PLEIN)
            balise(g,o,c,p+Y*1.6,X*s,Z*s,VERT,4.889)
        for x,z,h,k in [(21,-28,28.5,1.183),(22.,1.,18.42,1.26),(34.,23.,31.49,1.174),
                          (54.,44.,22.51,1.26),(61.,-33.,16.8,1.091)]:
            p=ici(x*s,z)
            o.fut(p-Y*.168,p+Y*.233,5.296,5.243,JOINT,BLOC,24)
            o.fut(p+Y*.234,p+Y*.341,5.414,5.414,CLAIR,GRÈS,24)
            c.fut(p-Y*.163,p+Y*.348,5.312,5.367,BAS,PLEIN,24)
            disque(o,p+Y*.34,Y,5.055,.052,"576532",MOUSSE,24)
            chene(g,o,c,p+Y*.37,r.random()*tau,h,r,k)
            for i in range(12):
                u=radial(i*tau/12.)
                t=p+u*r.uniform(4.09,4.611)+Y*.356
                couleur(g,t,angle(u)+1.61,r,r.uniform(.79,1.433),r.choice([0,2,4,5]))
                touffe(g,t+u*.161,r,r.uniform(.84,1.261))
        for i in range(5):
            p=ici(13.097*s,-28.954+i*7.42)
            massif(g,o,c,p,.5*pi,5.596,2.809,i%6,1.046,.478,1 if i%2==0 else 0)
    # Une grande mosaïque marque le point de partage des canaux.
    p=ici(0.,-13.)
    for rayon,w,n,cl,ton,f in [(1.37,.338,22,[CLAIR],VERT,1),(1.796,1.1,27,[VERT,DIAPRE],JAUNE,2),
                            (3.03,.236,38,[CLAIR],DIAPRE,0),(3.43,1.64,41,[PIERRE,CLAIR],BRONZE,1),
                            (5.283,.423,57,[VERT],JAUNE,1),(5.77,.221,57,[CLAIR],DORURE,0),
                            (8.785,.392,87,[CLAIR,BAS],VERT,1),(9.312,.542,87,[CLAIR,PIERRE],ROUGE,2)]:
        marqueterie(o,p,rayon,w,n,cl,ton,f)
    g.ajouter(cle,o,c)


def fort(sortie):
    g=Fabrique("Fort004","rovia",sortie)
    r=g.r
    t=Relief(sortie)
    for k in range(3): tourelle(g,k)
    abord(g,r)
    sources(g,t,r)
    enceinte(g,r)
    allee(g,r)
    g.finir(tuple(ici(0.,-37.)),55.)
