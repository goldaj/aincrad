"""L'anse d'arrivée, de la crique au balcon de roche. Coordonnées en mètres."""
from fabrique_blender import *
from rovia_lieux import vire
from rovia_corniches import COEUR, rive, eclat

CALCAIRE=["acafa7","adb0a2","bbb4a0","c9c4b0","bcbfb4"]
VERDURE=["759f43","44843d","527b35","8dac41","a5ba43"]


def fleurette(o,p,u,r,ton="fffcde",taille=1.,*,fine=False):
    v=u.cross(Y)
    t=p+Y*r.uniform(.213,.58)*taille+u*r.uniform(.06,.269)*taille
    z=(p+t)*.5-u*.042*taille
    if fine:
        o.courbe([p-Y*.099,z,t],[.0061*taille,.0044*taille,.0023*taille],"729346",PLEIN,5)
    else:
        o.courbe([p,z,t],.006*taille,"456a37",TRONC,4)
    for s in (-1,1):
        a=z+Y*s*.042*taille
        feuille(o,a,(v*s*.136+u*.046+Y*.093)*taille,u*.038*taille,"78a541")
    normal=(Y*1.045+u).normalized()
    corolle(o,t,v,normal.cross(v),r.uniform(.05,.079)*taille,ton,PETALE,r.randint(7,11),relief=True)


def franges(g):
    """Feston discontinu. Certains troncs se développent en porte-à-faux."""
    r=Random(481073)
    o=g.lot("balcon","FalaisesHautes","Frondaisons")
    bordure=Random(471026)
    for deg in range(0,360,5):
        if 44<deg<61 or 131<deg<161: continue
        theta=(deg+r.uniform(-1.6,1.67))*pi/180
        u=radial(theta)
        v=u.cross(Y)
        p=rive(theta)
        cote=9.11+3.89*sin(theta*4.2)+1.55*sin(theta*12.7)
        for j in range(3):
            if j<2 and r.random()>.628: continue
            h=[cote,22.07+4.16*sin(theta*6.96+.5),38.+3.7*sin(theta*4.7)][j]
            h+=r.uniform(-1.81,1.5)
            if deg in [15,25,70,105,115,170,175,200,240,245,280,310,315,350]: continue
            d=[3.5,2.4,.74][j]+r.uniform(-.731,.941)
            a=p-u*d+Y*h
            k=r.uniform(1.7,3.8)*(.73+.19*j)
            # Une tablette visible jusque sous le surplomb. La lèvre et ses
            # fissures ont des dimensions indépendantes des grandes falaises.
            eclat(o,a+u*2.7-Y*3.13,v,-u,k*2.32,3.14,6.14,r,r.choice(CALCAIRE))
            eclat(o,a+u*2.1-Y*1.07,v,-u,k*1.67,1.29,5.25,r,"77904d")
            # Une racine minérale en biais cache la coupe rectiligne du
            # dessous et rejoint le front de roche en retrait.
            dr=bordure.uniform(3.7,5.8)
            eclat(o,a+u*2.15-Y*dr+v*k*bordure.uniform(-.234,.324),
                  v,-u,k*1.632,dr-.257,5.987,bordure,bordure.choice(CALCAIRE))
            eclat(o,a+u*.851-Y*1.281,v,-u,k*1.92,1.396,3.832,bordure,"94a87a")
            for m in (-1.,0.,1.):
                q=a+v*m*k*.57+u*r.uniform(-.11,.41)
                e=r.uniform(.788,1.37)
                g.pose("fougeres","VireHumide%d"%r.randrange(4),q,theta+pi*.5,(1.59*e,1.81*e,1.16*e),186)
                if m==0.: continue
                g.pose("frondes","Canop%d"%r.choice([0,2,3,4,5]),q+Y*.193,
                       theta+r.uniform(-1.,1.),(k*.72,k*.435,k*.71),460)
            if k>2.42 and r.random()<.54:
                t=a+u*.22+Y*.057
                b=t-u*1.24+Y*1.32
                c=t-u*1.67+Y*2.12
                o.courbe([t-Y*.881,t,b,c],[.276,.216,.139,.067],"534033",TRONC,7,lisser=True)
                for w in (-1.,0.,1.):
                    z=c+v*w*r.uniform(.83,2.141)+Y*(.786-.51*abs(w))
                    o.courbe([b,c+v*w*.762,z],[.149,.08,.04],"674839",TRONC,6,lisser=True)
                    e=k*r.uniform(.58,.93)
                    g.pose("frondes","Canop%d"%r.choice([1,2,3,5]),z,theta+w,(e,e*.704,e*.83))
            if r.random()<.391:
                for k0 in range(5):
                    a0=a+v*k*.16*(k0-2)-u*.741
                    r0=r.uniform(1.3,4.6)
                    o.courbe([a0+Y*.183+u, a0, a0-Y*.718,
                              a0-Y*r0*.722-u*.147+v*.241, a0-Y*r0+v*.391],
                             [.071,.062,.032,.024,.016],"53713a",TRONC,4)
                    for w in range(6):
                        f=w/6.
                        s=(-1)**w
                        q=a0-Y*r0*f+v*.31*f
                        feuille(o,q,v*s*.214-Y*.248,u*.113,r.choice(VERDURE))
    g.ajouter("balcon",o)


def assises(g,o,c):
    """Le sentier repose sur des ressauts irréguliers. Vers l'est, ses
    derniers mètres franchissent la passe sans en raccourcir la voûte."""
    from rovia_corniches import groupe, rideau
    r=Random(311842)
    for k in range(29):
        f=.073+.0297*k
        p=point(*vire(f))
        vers=COEUR-p
        vers.y=0.
        vers.normalize()
        u=vers.cross(Y)
        a=atan2(vers.z,vers.x)
        # La voie au pied du balcon longe la cote 28 avant de s'en écarter.
        # Réserver 1,70 m au-delà de son axe et le passage sous la pierre.
        h=p.y
        libre=f>.812
        cote=8.847 if libre else -.579
        if h<1.6: continue
        creux=.726+.318*sin(k*1.467)
        q=p+vers*creux
        q.y=cote
        hauteur=h-cote
        w=r.uniform(2.16,4.52)
        if hauteur<.57: continue
        eclat(o,q,u,vers,w,hauteur-.353,3.376,r,r.choice(CALCAIRE))
        # Face verticale qu'on ne peut traverser en bateau. Le pied reste
        # entièrement sous le nez de la roche, y compris au niveau d'eau.
        if not libre:
            c.bloc(q+vers*.287+Y*((hauteur-1.11)*.5),(1.198,hauteur-1.11,1.621),"666662",PLEIN,(u,Y,-vers))
        t=1.48+(.85+.525*sin(k*1.76))*(f>.487)
        bell=q+vers*t+u*r.uniform(-.524,.438)
        y=hauteur*r.uniform(.58,.872)
        eclat(o,bell,u,vers,w*.886,y,1.727,r,r.choice(CALCAIRE))
        if f>.484 and not libre:
            pied=q+vers*(t+.95)
            groupe(g,pied,a+r.uniform(-.529,.278),(w*.771,y*.467,1.671),r,k%3!=0)
        if k%4!=3:
            d=bell+Y*(y-.084)
            eclat(o,d-Y*.293,u,vers,w*.812,.351,1.574,r,r.choice(VERDURE))
            for j in range(3):
                pt=d+u*((j-1)*w*.268)+vers*.523
                g.pose("fougeres","VireHumide%d"%r.randrange(4),pt,a-pi*.5,(1.257,1.538,.961),180)
                if (k+j)%4==0:
                    g.pose("fougeres","Palmure%d"%r.randrange(3),pt,r.uniform(0.,tau),1.547,144)
            if k%3==2:
                g.pose("frondes","Canop%d"%r.randrange(5),d+Y*.213,k,(1.79,1.04,1.41),365)
        if k in (9,10,19):
            depart=bell+vers*.92
            depart.y=1.
            rideau(g,depart,a,max(.954,y-1.6),.844 if k==10 else 1.261,1.119,r,False)
        if k in (6,11,14,18,23):
            # Arbustes obliques. Les branches masquent les points de jonction
            # en contre-plongée sans empiéter sur le sentier.
            pied=bell+Y*(y-.24)
            fourche=pied+vers*1.03+Y*.811
            sommet=fourche+Y*r.uniform(.693,1.271)+u*.524
            o.courbe([pied,fourche,sommet],[.231,.149,.066],"654330",TRONC,8,lisser=True)
            for s in (-1,0,1):
                q=sommet+u*(s*1.231)+vers*.34+Y*(.974-.751*abs(s))
                o.courbe([fourche,sommet+u*(s*.649),q],[.11,.073,.022],"594538",TRONC,6)
                e=r.uniform(1.524,2.526)
                g.pose("frondes","Canop%d"%r.randrange(5),q,r.uniform(.0,tau),(e,e*.707,e*.816),365)


def fougere_suspendue(o,p,tige,largeur,ton,r,n=13):
    """Rosette des creux humides. Les pennes se replient au bout du rachis."""
    def rachis(t):
        return p+tige*t+Y*(.183*sin(t*pi)-.316*t*t)
    o.courbe([rachis(i/13.) for i in range(14)],[.0082-.00673*i/13 for i in range(14)],
             "605337",PLEIN,6)
    v=tige.cross(Y).normalized()
    for j in range(1,n+1):
        a=j/(n+1)
        w=largeur*(.233+.767*sin(pi*a)**.767)*(1.-.311*a)
        for k in (-1,1):
            t=a+.011*k
            q=rachis(t)
            u=(v*(k*w)+tige.normalized()*w*.367-Y*.02)
            # La largeur de la penne s'inscrit le long de la nervure
            # principale, même quand elle est presque verticale.
            b=(tige-u*tige.dot(u)/u.length_squared).normalized()*(w*.348)
            milieu=q+u*.58+Y*.017
            bout=q+u
            teinte=melange(ton,r.uniform(.81,1.176))
            for s in (-1,1):
                flanc=[q,milieu+b*s-Y*.022,bout-u*.077+b*.527*s-Y*.019,bout,milieu]
                if s<0:flanc.reverse()
                o.face(flanc,melange(teinte,1.+s*.081),LIMBE,vent=15.)
            o.poutre(q,milieu,.004,"a8b954",TRONC)


def cadre_du_balcon(o,p,n,v,tronc,r):
    """La branche existe aussi à contrechamp. Le milieu du balcon reste libre."""
    def ici(x,y,z):
        return p+v*x+Y*y+n*z
    # Ancrer dans la partie basse du même vieux bois.
    a=tronc[2]
    bois=[a-Y*.073,a+n*.467-v*.236+Y*.514,ici(-3.19,1.599,4.122),
          ici(-2.813,1.824,4.661),ici(-2.217,2.218,4.977),
          ici(-1.411,2.539,5.337),ici(-.568,2.933,5.854)]
    o.courbe(bois,[.324,.277,.244,.203,.156,.081,.013],"62503e",TRONC,12,lisser=True)
    for i in range(2,len(bois)-1):
        a=bois[i]
        b=bois[i+1]
        q=a.lerp(b,.382)
        m=q-v*.157+Y*.279+n*.576
        o.courbe([a,q,m,m+v*.112+Y*.562],[.095,.079,.046,.017],"594638",TRONC,8)
        for j in range(9):
            t=j/9.
            u=radial(r.uniform(.0,tau))
            f=q.lerp(m,t)
            e=r.uniform(.391,.717)
            feuille(o,f,u*e+Y*r.uniform(-.312,.317),u.cross(Y)*e*.362,
                    r.choice(["7a9935","95a834","657833","add14a"]),15.)
        for k in range(3):
            f=a.lerp(b,(k+.37)/3.)
            e=r.uniform(.897,1.233) if i<4 else r.uniform(.629,.971)
            fougere_suspendue(o,f,(-n*r.uniform(.364,.622)+v*r.uniform(-.226,.267)-
                                    Y*r.uniform(.423,.932))*e,r.uniform(.118,.237)*e,
                              r.choice(["a5ba47","547835","7c9a41","98b649"]),r,12)
    # Deux petites pousses retombent devant la roche, sous le premier coude.
    a=bois[2]
    for k in (0,1):
        fougere_suspendue(o,a+v*(k-.5)*.177,n*.129+v*.281-Y*(1.106+k*.434),
                          .326,"afd553",r,16)


def branches(g,o,c,p,n,v,r):
    """Vieux bois accroché au bord gauche du passage, entre fleurs et fougères."""
    a=p-v*2.741+n*2.627
    tronc=[a+v*.76-Y*.7,a,a+Y*1.13-v*.571,a+Y*1.948-v*.339+n*.126,
           a+Y*2.965+n*.411,a+Y*3.72+v*.744+n*.927,a+Y*4.32+v*1.142+n*1.046]
    o.courbe(tronc,[.868,.677,.456,.416,.358,.29,.08],"574132",TRONC,11,lisser=True)
    for a0,b in zip(tronc,tronc[1:]):
        c.fut(a0,b,.337,.27,"767676",PLEIN,7)
    for i in range(16):
        debut=r.choice([tronc[3],tronc[4],tronc[5]])
        d=radial(r.uniform(0.,tau))
        fin=debut+d*r.uniform(1.1,3.43)+Y*r.uniform(1.4,2.68)
        q=debut.lerp(fin,.45)+d*.369-Y*r.uniform(.062,.498)
        o.courbe([debut-Y*.061,q,fin],[.157,.083,.027],"634937",TRONC,8,lisser=True)
        s=r.uniform(1.267,2.056)
        g.pose("frondes","Canop%d"%r.choice([1,2,3,4,5]),fin,i,(s,s*.691,s))
    cadre_du_balcon(o,p,n,v,tronc,Random(27051))
    a=tronc[4]
    b=p-v*1.874+n*3.33+Y*2.964
    o.courbe([a,(a+b)*.5-Y*.254,b,b+v*.582+Y*.236],[.32,.231,.097,.025],"68523c",TRONC,10,lisser=True)
    for i in range(7):
        a0=a.lerp(b,i/6)-Y*(sin(pi*i/6)*.257)
        for j in range(3):
            e=r.uniform(.27,.61)
            u=radial(r.uniform(0.,tau))
            # Fronde récurvée, rachis fixé et paires de folioles inclinées.
            def axe(t):
                return a0+u*(.24*t+.064*sin(t*pi))+Y*e*(.173*sin(4.72*t)-1.5*t)
            o.courbe([axe(i/9.) for i in range(10)],.011,"8dac51",TRONC,4)
            couleur=r.choice(VERDURE)
            for k in range(1,11):
                t=k/11.
                w=e*(.041+.216*sin(t*pi)**.61)
                for s in (-1,1):
                    feuille(o,axe(t+.013*s),u.cross(Y)*(s*w)-Y*e*.146+u*.034,
                            u*(w*.299),melange(couleur,.71+.53*t),15.)
    for k in range(4):
        t=p-v*(1.576+.379*k)+n*r.uniform(1.405,2.166)
        g.pose("fougeres","Palmure%d"%r.randrange(3),t-Y*.054,k,r.uniform(.715,1.129),125)
        for i in range(14):
            u=radial(r.uniform(0.,tau))
            fleurette(o,t+u*r.uniform(.01,.47),u,r,r.choice(["fff8eb","ffffff","f5e3fc","ffec82"]),r.uniform(.78,1.459),fine=True)


def balcon(sortie):
    g=Fabrique("Balcon004","rovia",sortie)
    franges(g)
    o=g.lot("balcon","BalconDesEmbruns")
    c=g.contact("balcon","Corniche")
    r=g.r
    precedent=[]
    # Une succession de dalles de calcaire ébréchées et une surface continue
    # pour les pieds. L'extrémité forme un arc au-dessus de la sortie du défilé.
    nb=77
    for j in range(nb+1):
        t=j/nb
        p=point(*vire(t))
        n=(COEUR-p)
        n.y=0.
        n.normalize()
        v=n.cross(Y)
        w=1.449+.261*cos(7.84*t)+.196*sin(t*24)+r.uniform(-.163,.321)
        w+=.593*max(0.,(t-.83)/.17)
        avant=p+n*w
        arriere=p-n*(w+r.uniform(.27,1.557))
        ep=r.uniform(.191,.442)
        profondeur=1.5+r.uniform(.6,1.7)
        base=p.y-.21 if t<.821 else 3.117
        niveau=[avant,arriere,arriere-n*.13-Y*ep,arriere-n*.33-Y*profondeur,
                p-n*.76-Y*(base+.793),avant-n*.702-Y*profondeur,avant+n*.015-Y*ep]
        if precedent:
            teinte=melange(r.choice(CALCAIRE),r.uniform(.836,1.149))
            for k in range(len(niveau)):
                a,b=niveau[k-1],niveau[k]
                d,bb=precedent[k-1],precedent[k]
                o.face([d,bb,b,a],teinte if k==1 else melange(teinte,.58+.206*cos(k*2.1)),GRÈS if k==1 else ROC)
                if k in [1,2,6,0]:
                    c.face([d,bb,b,a],"777777")
            t0=(p+ancien)*.5
            v0=(p-ancien).normalized()
            axes=(v0,(-n).cross(v0).normalized(),-n)
            o.taille_douce(t0+Y*.006,(.51,.055,w*1.537),melange(teinte,1.054),GRÈS,axes=axes,coupe=.019)
        else:
            o.face(niveau,r.choice(CALCAIRE),ROC)
        if j==nb: o.face(niveau[::-1],r.choice(CALCAIRE),ROC)
        if 3<j<nb-2:
            q=arriere+n*.335
            g.pose("fougeres","Palmure%d"%r.randrange(3),q-Y*.069,t*tau,r.uniform(.81,1.68),132)
            if j%3==0:
                g.pose("fougeres","VireHumide%d"%r.randrange(4),avant-Y*.178,atan2(n.z,n.x)-pi*.5,(.641,.923,.832),144)
                if j%2==0:
                    g.pose("frondes","Canop%d"%r.choice([0,1,2]),arriere+Y*.28,j,r.uniform(.74,1.622),404)
            for _ in range(r.randrange(2,7)):
                fleurette(o,avant-n*r.uniform(.11,.497)-Y*.051,radial(r.uniform(0.,tau)),r,
                           r.choice(["fffbdd","ffffe2","ade8f6","c88bf6"]),r.uniform(.63,.912))
        if j%6==0 and 5<j<nb-9:
            h=p.y
            eclat(o,p-n*3.26-Y*(h+.886),v,n,5.7,h+r.uniform(.651,3.223),4.12,r,r.choice(CALCAIRE))
        precedent=niveau
        ancien=p
    # Une plate-forme qui permet de faire le tour de la souche.
    disque(o,p-Y*.436,Y,3.06,.841,"b9bd9e",ROC,27)
    disque(c,p-Y*.13,Y,3.,.26,"888888",PLEIN,23)
    for j in range(15):
        u=radial(j*tau/15)
        a=p+u*r.uniform(1.622,2.31)
        eclat(o,a-Y*1.52,u.cross(Y),u,r.uniform(.956,1.476),1.481,1.38,r,r.choice(CALCAIRE))
        if u.dot(n)>.6 or u.dot(v)<-.75: continue
        k,e=r.randrange(3),r.uniform(.62,1.24)
        if u.dot(n)>.21:e*=.628
        g.pose("fougeres","Palmure%d"%k,a-Y*.076,j,e,70)
    branches(g,o,c,p,n,v,r)
    assises(g,o,c)
    # Les fleurs n'occupent qu'un arc du bord gauche du belvédère.
    for i in range(59):
        a=r.uniform(-.867,-.134)
        d=n*cos(a)+v*sin(a)
        q=p+d*r.uniform(2.648,2.964)
        q.y-=.046
        fleurette(o,q,radial(r.uniform(.0,tau)),r,r.choice(["fff8ec","efedfc","f7f1cf"]),r.uniform(.813,1.294),fine=True)
        if i%5==1:
            g.pose("fougeres","Palmure%d"%r.randrange(3),q-Y*.134,r.uniform(.0,tau),r.uniform(.418,.862),72)
    # La lèvre haute est ébréchée de part et d'autre du point de vue.
    # Le dernier mètre du sentier et son retour restent libres.
    r=Random(654114)
    for i in range(17):
        angle=-.02+.098*i
        u=n*cos(angle)+v*sin(angle)
        centre=p+u*r.uniform(2.798,3.06)
        courbe=.101+.087*sin(angle*5.87)**2
        eclat(o,centre-Y*.937,u.cross(Y),u,r.uniform(.547,.962),courbe+.902,
              r.uniform(.638,.977),r,r.choice(CALCAIRE))
        point_haut=centre+Y*(courbe-.094)
        o.boule(point_haut-Y*.124,(.497,.178,.372),"81a238",ROC,9,5)
        if i not in (4,5,11,12):
            g.pose("frondes","CanopTapis%d"%r.randrange(4),point_haut-u*.08,angle*9.,r.uniform(.228,.432),96)
        if i%2==0:
            g.pose("fougeres","Palmure%d"%r.randrange(3),point_haut-u*.094,angle+2.,r.uniform(.392,.613),96)
        if 2<i<6 or i>12:
            for j in range(10):
                a0=radial(r.random()*tau)
                fleurette(o,point_haut+a0*r.uniform(.07,.241),a0,r,
                           r.choice(["fffbdd","ffffe2","ade8f6"]),r.uniform(.613,1.041),fine=True)
    g.ajouter("balcon",o,c)
    g.finir(p,41.)
