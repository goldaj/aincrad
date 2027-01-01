"""Le guet des orangers. L'escalier s'enroule autour du mur repris par les maisons."""
from karluin_marche import *
from karluin_degres import COINS, PALIER, HAUTEUR, MARCHE, NOMBRES, tours

TIERS=("746775","80757a","65647a","585870","847777","716774")
PATINE="645655"
JONC="ab814a"
SILEX="4d4756"
CIME=point((COINS[0][0]+COINS[1][0])*.5,MARCHE,(COINS[1][1]+COINS[2][1])*.5)
P=(COINS[1][0]-COINS[0][0])*.5-PALIER
Q=(COINS[2][1]-COINS[1][1])*.5-PALIER


def terrasse_pierre(o,d,c,p,q,longueur,largeur,r):
    u=q
    v=u.cross(Y)
    c.bloc(p-Y*.251,(longueur,.502,largeur),PIERRE,PLEIN,equerre(u))
    o.bloc(p-Y*.28,(longueur,.493,largeur),SILEX,BLOC,equerre(u))
    n,m=round(longueur/1.211),round(largeur/.68)
    for i in range(n):
        for j in range(m):
            t=p+u*((i+.5)/n-.5)*longueur+v*((j+.5)/m-.5)*largeur
            moellon(d,t-Y*.037,longueur/n-.014,.074,largeur/m-.011,u,r.choice(TIERS),.026,i+4*j)
    o.bloc(p-Y*.416,(longueur+.103,.146,largeur+.107),CALCITE,GRÈS,equerre(u))


def parapet(g,o,d,c,a,b,u,v,r,k):
    n=max(3,round((b-a).length/1.271))
    # v regarde le côté ouvert. Une joue suit la pente sous les pierres
    # de couvrement. Les grands blocs sont disjoints et légèrement ternis.
    p=a+v*1.638
    q=b+v*1.638
    c.face([p-Y*.237,q-Y*.237,q+Y*1.03,p+Y*1.03],PIERRE,PLEIN)
    o.poutre(p+Y*.212,q+Y*.212,.953,SILEX,BLOC,.449)
    o.poutre(p-Y*.358,q-Y*.358,.128,CALCITE,GRÈS,.636)
    for i in range(n):
        t=p.lerp(q,(i+.5)/n)
        w=(q-p)/n
        ep=(w-w.dot(Y)*Y).length
        for j in range(2):
            moellon(o,t+Y*(.147+j*.426),ep-.013,.473,.492,u,r.choice(TIERS),.053,i*2+j)
        h=.963+r.uniform(-.041,.133)
        moellon(o,t+Y*(h-.211),ep-.021,.417,.602,u,melange(CALCITE,r.uniform(.79,1.14)),.058,i)
        if i%3==1:
            t0=t-v*.091+Y*h
            lierre(d,t0,-u,-v,r,1.027,ep*.776,brins=3)
            lierre(d,t+v*.211+Y*h,u,v,r,3.073,ep,brins=4)
    if k==4:
        # Une branche palissée suit le joint des chaperons. Les courtes
        # queues portent les fruits devant les feuilles du côté des marches.
        r0=Random(550322)
        verts=("658443","708a41","526e37","366838","487040","8b9b52")
        pts=[]
        for i in range(63):
            f=(i+.41)/63.
            t=p.lerp(q,f)-v*(.361+.038*cos(f*36.))+Y*(.788+.073*cos(f*31.))
            pts.append(t)
            if i%7==2:
                d.poutre(t+v*.262,t-v*.042,.034,BRONZE,LAITON)
                anneau(d,t,u.cross(Y),Y,.073,.018,FER_NOIR,FER,9)
            for s in (-1,1):
                a=t+Y*(.111*s)+u*(.083*cos(i*2.821))-v*.037
                d.poutre(t,a,.014,"5a4722",BOIS)
                for j in range(3):
                    axe=u*r0.uniform(-.193,.211)-v*r0.uniform(.017,.113)+Y*r0.uniform(-.091,.267)*s
                    feuille(d,a,axe,(Y+u*r0.uniform(-.87,.631)).normalized()*r0.uniform(.048,.093),
                            r0.choice(verts))
            if i%7 in (1,3,4):
                t0=t-v*(.115+.044*cos(i*.741))-Y*r0.uniform(.068,.224)
                d.poutre(t,t0,.024,"5a4722",BOIS)
                d.boule(t0,(.084,.078,.084),r0.choice(("f0ad42","c3541f","e47c2a")),ÉMAIL,9,6)
                disque(d,t0+Y*.078,Y,.028,.018,"40732a",GRÈS,7)
                feuille(d,t0+Y*.071,u*.163+Y*.081,v*.053,"618145")
            if i%9==6:
                corolle(d,t-v*.143,u,-Y,.071,"fef2c1")
        d.courbe(pts,[.026-.009*i/len(pts) for i in range(len(pts))],"63532c",BOIS,6)
    if k>=0 and n>5:
        for i in (0,1):
            t=p.lerp(q,(i+.5)*.5)
            t0=t+v*.221
            colonne(o,None,t0-Y*.491,.274,2.117,SILEX,False,10)
            dangler(g,d,t0+Y*1.826,u,6.41,1.931,1.497,"ffd37e")


def escalier(g,o,d,c,a,b,n,k,r):
    u=b-a
    u.y=0.
    u.normalize()
    v=Y.cross(u)
    pas=(b-a)/n
    t=pas-u*pas.dot(u)
    # Quatre dalles distinctes par marche, avec une bande de pierre
    # ébréchée sur le côté haut. Le plan porteur reste lisse.
    h=PALIER+.011
    c.face([a-v*h,a+v*h,b+v*h,b-v*h],PIERRE,PLEIN)
    c.face([a-v*h-Y*.491,b-v*h-Y*.491,b+v*h-Y*.491,a+v*h-Y*.491],PIERRE,PLEIN)
    for s in (-1,1):
        p,q=a+v*h*s,b+v*h*s
        o.face([p,q,q-Y*.498,p-Y*.498],SILEX,BLOC)
    o.face([a-v*h-Y*.488,a+v*h-Y*.488,b+v*h-Y*.488,b-v*h-Y*.488],SILEX,BLOC)
    for i in range(n):
        p=a+pas*i
        milieu=p+pas*.5-Y*.083
        e=pas.dot(u)
        o.bloc(milieu,(e+.003,.322,2.*h),SILEX,BLOC,equerre(u))
        f=-h
        for j in range(4):
            w=(j+1)*h*.5-h if j==3 else (j+1)*h*.5-h+r.uniform(-.18,.18)
            q=p+u*(e*.5)+t+v*((f+w)*.5)-Y*.081
            moellon(d,q,w-f-.014,.162,e-.006,v,r.choice(TIERS),.031,j+i*4)
            f=w
        if i%5==1:
            d.poutre(p+v*1.254+Y*.107,p-v*1.574+Y*.107,.041,JONC,LAITON,.033)
    parapet(g,o,d,c,a,b,u,v,r,k)
    if k in (0,4): return
    for j in range(4):
        t0=a.lerp(b,(j+.5)/4.)+v*1.191
        y=t0.y-19.-.49
        p=point(t0.x,19.,t0.z)
        colonne(o,c,p,.632,y,TEINTES_HALLE[k],False,12)
        assise(o,t0-Y*.66,(1.882,.711,1.837),CALCITE,GRÈS,u,.073)


def loge(g,o,d,c,r):
    h=MARCHE-19.
    base=CIME-Y*h
    bloc(o,c,base+Y*(h*.5-.18),(2.*P,h-.27,2.*Q),SILEX,BLOC,X,.047)
    # Trois assises rocheuses et un chaînage de calcaire sous la terrasse.
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        p=base+v*(P if j%2 else Q)
        l=2.*(Q if j%2 else P)
        for k in range(24):
            y=(k+.5)*(h-.336)/24.
            n=5 if k%2 else 4
            for i in range(n):
                t=p+u*((i+.5)/n-.5)*l+Y*y
                moellon(o,t,l/n-.024,(h-.358)/24.-.022,.372,u,r.choice(TIERS),.069,i+7*j)
        for y in [1.341,6.077,11.623,17.989,23.149,h-.637]:
            assise(d,p+Y*y,(l+.24,.167,.633),CALCITE,GRÈS,u,.033)
    # Le rythme des fenêtres accompagne la montée d'une travée à l'autre.
    for k,debut,fin,n in tours():
        a,b=point(*debut),point(*fin)
        u=b-a
        u.y=0.
        u.normalize()
        v=Y.cross(u)
        for i in range(4):
            q=a.lerp(b,(i+.5)*.25)-v*(PALIER-.236)
            if k==4 and i>=2: continue
            fenetre(o,q+Y*1.193,-u,1.187,2.426,NUIT,AMBRE[(i+k)%5],VITRE,.143,11)
            for s in (-1,0,1):
                t=q+u*.284*s+v*.083+Y*1.14
                d.poutre(t,t+Y*(2.451-abs(s)*.136),.061,BRONZE,LAITON)
            for h0 in (1.963,2.823):
                t=q+v*.091+Y*h0
                d.poutre(t-u*.562,t+u*.562,.042,BRONZE,LAITON)
            assise(d,q+Y*1.156,(1.564,.176,.382),CALCITE,GRÈS,u)
            if i%2==0:
                g.eclairer(q+Y*2.186+v*.488,"ffd977",5.672,1.44,.023)
    for k in (0,1,2,3):
        q=COINS[k]
        p=point(q[0],19.,q[1])
        u=radial(k*pi*.5)
        v=u.cross(Y)
        # L'angle de départ garde son passage au sol.
        a=p-(u+v)*1.198
        z=MARCHE if k==1 else 19.+HAUTEUR*sum(NOMBRES[:k or 4])
        if k==0:
            o.poutre(a+Y*(z-19.-.731),a+(u+v)*3.411+Y*(z-19.-6.31),1.221,SILEX,BLOC,1.243)
        else:
            colonne(o,c,a,.473,z-19.-.473,TIERS[k],False,12)
        for t in (u,v):
            x=a+t*2.392
            assise(o,x+Y*(z-19.-1.116),(1.72,1.371,1.716),TIERS[3-k],GRÈS,t,.081)
            o.poutre(x+Y*(z-19.-1.343),a+Y*(z-19.-4.24),.591,TIERS[k],BLOC,.784)


def repos(g,o,d,c,r,p,u,k):
    terrasse_pierre(o,d,c,p,u,PALIER*2.,PALIER*2.,r)
    v=u.cross(Y)
    # Au coude le garde-corps rejoint les deux plans inclinés.
    for t,w in ((-u,v),(-v,u)):
        a=p+t*PALIER
        b=a+w*PALIER
        a-=w*PALIER
        parapet(g,o,d,c,a-t*1.638,b-t*1.638,w,t,r,-1)
    if k==1:
        q=p+u*1.26-v*1.24
        pot(d,q,.411,.992,"835340",True,13)
        gerbe(d,q+Y*.923,r,1.43,True)


def guet(g,o,d,c,r):
    # Le dernier palier rejoint une terrasse posée sur les pierres du guet.
    p=CIME
    terrasse_pierre(o,d,c,p,X,P*2.,Q*2.,r)
    terrasse_pierre(o,d,c,p+X*(P+PALIER),X,PALIER*2.,Q*2.,r)
    # Trois piles à l'extérieur portent les retombées jusqu'au niveau de
    # la galerie, au-dessus de la deuxième volée.
    for i in range(-1,2):
        a,b=[point(*q) for q in list(tours())[1][1:3]]
        t=a.lerp(b,(i+2)/4.)+X*1.448
        h=MARCHE-t.y-.491
        colonne(o,c,t,.381,h,TIERS[i+1],False,12)
        assise(o,t+Y*(h-.375),(1.541,.826,1.429),CALCITE,GRÈS,Z,.042)
    for a,b,t,u in [(p-X*P-Z*Q,p-X*P+Z*Q,-X,Z),
                    (p-X*P+Z*Q,p+X*(P+2.*PALIER)+Z*Q,Z,X),
                    (p+X*(P+2.*PALIER)+Z*Q,p+X*(P+2.*PALIER)-Z*Q,X,-Z),
                    (p+X*P-Z*Q,p-X*P-Z*Q,-Z,-X)]:
        parapet(g,o,d,c,a-t*1.638,b-t*1.638,u,t,r,-1)
    # La chambre du veilleur garde un toit bas, décoré de deux rangs de
    # claveaux. Un large créneau donne sur le marché du château.
    q=p-X*2.489-Z*2.672
    l=5.413
    h=6.362
    bloc(o,c,q+Y*(h*.5),(l,h,l),TEINTES_HALLE[0],BLOC,X,.121)
    assise(o,q+Y*.341,(l+.394,.781,l+.369),SILEX,GRÈS,X,.043)
    assise(o,q+Y*h,(l+.54,.533,l+.54),CALCITE,GRÈS,X,.061)
    for i in range(4):
        u=radial(pi*.5*i)
        v=u.cross(Y)
        a=q+v*2.746
        if not i:
            vantail(o,a,X,1.716,3.126,"6c422c",OR,9,False,True)
            banne(o,a+Y*3.976,X,3.939,1.844,.616,SOIERIES[0])
            assise(o,a+Z*.271+Y*.136,(2.291,.264,.794),CALCITE,GRÈS,X,.043)
        else:
            for j in [-1,0,1]:
                t=a+u*j*1.474+Y*1.746
                fenetre(o,t,u,.776,2.067,SILEX,AMBRE[(i+j)%5],VITRE,.177,9)
                assise(d,t+v*.093-Y*.139,(.994,.303,.314),CALCITE,GRÈS,u,.033)
                for k in [-1,1]:
                    b=t+u*k*.179+v*.097
                    d.poutre(b,b+Y*1.972,.038,BRONZE,LAITON)
        frise(d,a+Y*5.146,u,v,l-.173,.494,JONC,NUIT,6)
        merlons(o,None,q+Y*6.563+v*2.522,u,l,1.579,.816,CALCITE,nb=3)
        lierre(d,a+v*.22+Y*6.341+u*1.877,u,v,r,4.987,1.68,brins=6)
    # Les cagettes à droite de la porte et l'oranger indiquent la sortie
    # vers les marches. Le bord ouest laisse voir la ville entière.
    x=p+X*3.717+Z*3.311
    planter(g,2,x,-1.246,.637,4)
    for k in range(3):
        t=p+X*(.733+k*1.016)+Z*4.32
        caisse(d,t,(.941,.733,.817),X)
        c.bloc(t+Y*.363,(.944,.729,.827),PIERRE,PLEIN)
        for j in range(17):
            t0=t+X*r.uniform(-.347,.347)+Z*r.uniform(-.296,.296)+Y*r.uniform(.713,.813)
            d.boule(t0,(.101,.104,.101),r.choice(("e09734","c95720","c3391a")),ÉMAIL,9,6)
    q0=p+X*4.921-Z*3.161
    garnir(g,q0,Z,7,.93)
    garnir(g,p-X*4.934+Z*3.348,-X,0,.957,True)
    garnir(g,p+X*7.849+Z*4.318,X,3,.941)
    for i in range(4):
        t=p-Z*Q-X*P+X*((i+.5)*P*.5)
        lierre(d,t+Y*.968,-X,-Z,r,3.942,2.641,brins=5)
        if i%2==0:
            t0=t-Z*.342+Y*.473
            d.poutre(t0+Z*.41,t0-Z*.527,.074,FER_NOIR,FER)
            dangler(g,d,t0-Z*.458-Y*.563,X,7.943,2.157,1.532,"ffdb85")


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="guet"
    o,c=paire(g,cle,"Guet")
    d=g.lot(cle,"ProcheGuet")
    r=Random(550311)
    loge(g,o,d,c,r)
    for k,a,b,n in tours():
        escalier(g,o,d,c,point(*a),point(*b),n,k,r)
        x,z=COINS[(k+1)%4]
        repos(g,o,d,c,r,point(x,b[1],z),radial((k+1)*pi*.5),k+1)
    guet(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    g.finir(CIME,41.,appuis=[BORDURES])
