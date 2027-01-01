"""Une paroi de grès extrait par lits, du débouché du 7ᵉ jusqu'au portail."""
# ruff: noqa: F403,F405
from friben_ville_atelier import *
from karluin_rue import pot

LITS=("87746b","89726a","866959","99816a","a88972","8d7268")


def saillie(a,y):
    angle=radians(a)
    return 15.394+.244*sin(9.*angle+y*.054)+.195*cos(13.*angle-.042*y)+.144*sin(y*1.72+3.*angle)


def bloc_roche(m,a,b,bas,haut,teinte,entaille=False,rebord=False):
    """Les normales radiales varient à chaque nœud. Les joints se rejoignent."""
    if haut-bas<.029: return
    o=m.o
    p,q=rayon(14.448,a,bas),rayon(14.448,b,bas)
    k,t=rayon(14.448,a,haut),rayon(14.448,b,haut)
    d=[(bas,-.029),(bas+.244,.148),((bas+haut)*.5,.072),(haut-.239,.196),(haut,-.029)]
    if haut-bas<.94:
        d=[(bas,0.),((bas+haut)*.5,.131),(haut,0.)]
    m.face([p,q,t,k],melange(teinte,.934),ROC)
    va=direction(a)
    vb=direction(b)
    for i,(y,e) in enumerate(d):
        u=va*(saillie(a,y)+e)+V(0.,y,0.)
        v=vb*(saillie(b,y)+e)+V(0.,y,0.)
        if i==0:
            m.face([p,u,v,q],teinte,ROC)
        else:
            m.face([w,u,v,x],melange(teinte,m.r.uniform(.911,1.074)),ROC)
            if entaille:
                m.face([w,rayon(14.448,a,w.y),rayon(14.448,a,y),u],PIERRE,ROC)
                m.face([x,v,rayon(14.448,b,y),rayon(14.448,b,x.y)],PIERRE,ROC)
        w,x=u,v
    m.face([w,k,t,x],TEINTES[4],ROC)
    if rebord:
        milieu=(a+b)*.5
        u=Y.cross(direction(milieu))
        c=(w+x)*.5
        o.bloc(c-Y*.174,((w-x).length+.177,.171,.439),SCHISTE,ROC,equerre(u))


def baie(m,a,b,h,teinte,j,volet):
    """Fenêtre traversante taillée dans la masse. Le jour bas reste derrière le garde-corps."""
    o,d=m.o,m.d
    bloc_roche(m,a,b,h,h+.924,teinte,True,True)
    bloc_roche(m,a,b,h+3.073,h+4.,teinte,True)
    t=(a+b)*.5
    v=direction(t)
    u=Y.cross(v)
    r=saillie(t,h+2.)
    p=rayon(r,t,h+.927)
    q=rayon(14.431,t,h+.927)
    m.c.face([q-u*.966,q+u*.966,q+u*.966+Y*.341,q-u*.966+Y*.341],PIERRE)
    for s in (-1,1):
        a0=p+u*s*.916
        o.bloc(a0+Y*1.123,(.138,2.38,.191),SILEX,BOIS,equerre(u))
        if volet:
            t0=a0+u*.391*s+v*.241
            o.bloc(t0+Y*1.093,(.703,2.038,.106),CHENE if j%2 else PETROLE,BOIS,equerre(u))
            for y in (.468,1.633):
                d.bloc(t0+Y*y+v*.061,(.74,.116,.099),MIEL,BOIS,equerre(u))
    o.bloc(p+Y*2.159,(2.396,.178,.357),CALCAIRE,GRÈS,equerre(u))
    o.bloc(p,(2.139,.148,.552),MIEL,BOIS,equerre(u))
    for i in range(-2,3):
        t0=p+u*.344*i
        d.bloc(t0+Y*.19,(.046,.42,.048),FER_FONCE,FER,equerre(u))
    o.bloc(p+Y*.409,(1.839,.081,.099),BRONZE,LAITON,equerre(u))
    if volet:
        m.feu(p+u*1.012+Y*1.78+v*.202,u,.832,0.)
        a0=p+v*.578
        o.bloc(a0,(1.681,.364,.417),CHENE,BOIS,equerre(u))
        for i in range(-2,3):
            touffe(d,a0+u*.321*i+Y*.156,m.r,.579,m.r.choice(JASMIN),6)


def parois(g):
    for j in range(1,13):
        m=Lot(g,"rocher"+str((j-1)//4),"Roche"+str(j))
        h=niveau(j)
        def fenetre(k):
            k=k%48
            if (k+3*j)%7!=1 and (k-2*j)%13!=2:
                return False
            return bool((j<12 and (k+j)%5) or (j==12 and k in (10,11,12,22,33,34)))
        for k in range(48):
            a=k*7.5
            b=a+7.5
            col=m.r.choice(LITS)
            if j==1:
                if k<7 or k>=47 or 23<=k<28:
                    bloc_roche(m,a,b,10.384,11.,col,True)
                else:
                    bloc_roche(m,a,b,6.509,11.,col,True)
                continue
            if fenetre(k):
                baie(m,a,b,h,col,j,j<12 and (k+2*j)%3==0)
            else:
                # Laisser seulement les joues de taille qui peuvent donner sur une baie.
                bloc_roche(m,a,b,h,h+4.,col,fenetre(k-1) or fenetre(k+1),k%9==j%8)
            if j==12:
                bloc_roche(m,a,b,55.,57.023,col,False,True)
            if (k+j*3)%11==1:
                p=rayon(saillie(a,h)+.121,a,h+.133)
                q=p+direction(a)*m.r.uniform(.261,.727)
                m.o.fut(p+Y*.259,q-Y*m.r.uniform(.662,1.847),.436,.169,col,ROC,6)
            if (k+4*j)%37==0:
                u=Y.cross(direction(a))
                q=rayon(saillie(a,h)+.287,a,h+.054)
                for i in range(5):
                    p=q+u*.398*(i-2)
                    touffe(m.d,p,m.r,.747,m.r.choice(JASMIN),9)
                    t=m.r.uniform(.663,2.48)
                    m.d.poutre(p,p-Y*t,.033,MENTHE,TRONC)
                    for w in range(6):
                        a0=p-Y*t*w/6
                        feuille(m.d,a0,-Y*.239+u*.141*(-1)**w,u*.089,"507049",12.)
        m.ajouter()


def pied(g):
    m=Lot(g,"pied","Porche")
    o=m.o
    # Voûte au-dessus des deux voies. L'enduit laisse lire les bancs de roche.
    ruban_sol(m,3.717,6.179,0.,103.,11.,SCHISTE,.258)
    ruban_sol(m,3.717,5.339,103.,180.,11.,SCHISTE,.258)
    ruban_sol(m,3.717,6.179,210.,360.,11.,SCHISTE,.258)
    ruban_sol(m,0.,14.461,0.,360.,PIED,TENDRE,.236)
    for r in (4.144,8.528,13.43):
        anneau(o,V(0.,PIED+.031,0.),X,Z,r,.032,CALCAIRE,GRÈS,54)
    for i in range(64):
        v=direction(i*360./64)
        u=Y.cross(v)
        p=V(0.,PIED+.022,0.)+v*11.217
        pale(o,p,u,v,1.008,3.892,melange(PIERRE,1.+.093*sin(i)),ROC)
    # Coupes aux rayons et aux numéros de voie de l'implantation du 008.
    for a,l in ((22.5,15.148),(191.25,9.638)):
        v=direction(a)
        u=Y.cross(v)
        p=rayon(saillie(a,PIED)*cos(radians(30. if a<90. else 18.75)),a,PIED)
        for s in (-1,1):
            t=p+u*s*(l*.5+.106)
            m.bloc(t+Y*1.958,(.916,4.114,1.036),SILEX,ROC,u)
            for h,col in ((.354,TENDRE),(3.616,CALCAIRE),(3.989,SCHISTE)):
                o.bloc(t+Y*h,(1.242,.317,1.447),col,GRÈS,equerre(u))
            m.feu(t+v*.621+Y*2.166,u,1.718,1.937)
        # L'arc suit la saillie extérieure. Le linteau ne descend pas dans les voies.
        for j in range(16):
            largeur=60. if a<90. else 37.5
            t=a+largeur*((j+.5)/16-.5)
            v0=direction(t)
            q=rayon(saillie(t,PIED+4.066)+.294,t,PIED+3.717)
            o.bloc(q,(.936 if a<90. else .576,.594,.703),m.r.choice((TENDRE,CALCAIRE,PIERRE)),
                   GRÈS,equerre(Y.cross(v0)))
        q=rayon(saillie(a,PIED+4.794)+.471,a,PIED+4.604)
        disque(o,q,v,.932,.323,SILEX,ROC,14)
        disque(o,q+v*.177,v,.829,.146,BRONZE,LAITON,14)
        # Étoile de gland, répétée uniquement aux deux extrémités de la rue.
        for k in range(8):
            w=u*cos(k*pi/4)+Y*sin(k*pi/4)
            chevron(o,q+v*.27+w*.436,w,v.cross(w),.306,.107,TENDRE)
    for k in range(10):
        a=68.+k*11.2
        q=rayon(6.552,a,PIED)
        if k not in (2,4,7):continue
        h=4.*k/10.-.289
        m.bloc(q+Y*(h-.059)*.5,(.799,h+.057,1.948),SCHISTE,ROC,Y.cross(direction(a)))
        for s in (-1,1):
            o.bloc(q+direction(a)*s*.913+Y*h*.5,(.851,.117,.274),TENDRE,GRÈS,equerre(Y.cross(direction(a))))
        if k==7:
            u=Y.cross(direction(a))
            for s in (-1,1):
                p=q+direction(a)*1.003*s
                for t in range(-1,2):
                    b=p+u*.231*t
                    o.poutre(b,b+Y*2.093,.049,BRONZE,LAITON)
                disque(o,p+Y*1.262,s*direction(a),.291,.159,SILEX,ROC,9)
                disque(o,p+Y*1.262+s*direction(a)*.088,s*direction(a),.193,.064,OR,LAITON,9)
    # Poutres en éventail au droit des secteurs de voûte, hors escalier.
    for a in range(0,360,15):
        p=rayon(9.321,a,10.691)
        q=rayon(14.316,a,10.691)
        o.poutre(p,q,.196,MERISIER,BOIS,.158)
        if a not in (0,15,30,45,180,195):
            o.poutre(q-direction(a)*1.104,q-Y*.791,.167,CHENE,BOIS)
        for t in (p,q):
            disque(o,t,Y,.168,.247,BRONZE,LAITON,8)
    for h,e,c in ((10.608,.169,MERISIER),(10.471,.062,BRONZE)):
        pts=anneaux(9.288,0.,360.,54,h)
        for p,q in zip(pts,pts[1:]):
            o.poutre(p,q,e,c,BOIS,.193)
    g.eclairer(rayon(6.552,68.,9.318),AMB,5.861,1.488)
    for a in (74.,112.,151.,219.,257.,286.,328.):
        v=direction(a)
        u=Y.cross(-v)
        p=rayon(14.281,a,PIED)
        m.feu(p+Y*2.377,u,1.141,1.814)
        for s in (-1,1):
            q=p+u*1.573*s-v*1.183
            pot(o,q,.482,.843,CHENE,True,9)
            touffe(o,q+Y*.791,m.r,1.347,ROSE)
            m.c.fut(q,q+Y*.843,.436,.484,PIERRE,PLEIN,9)
    for a in (100.,125.,241.,268.,316.):
        q=rayon(12.749,a,PIED)
        assise(m,q,Y.cross(-direction(a)),MERISIER,.891,3.246)
    for a in (60.,85.,174.,213.,319.):
        q=rayon(8.884,a,10.167)
        o.poutre(q,q+Y*.645,.068,MERISIER,BOIS)
        lanterne(o,q,X,1.168,AMB,FER_FONCE)
        g.eclairer(q-Y*.414,FEUX[1],7.711,1.129)
    m.ajouter()


def contreforts(g):
    """Les extrémités des bancs suivent les plis au lieu de répéter les ouvertures."""
    m=Lot(g,"eboulis","Piedmont")
    o,d,r=m.o,m.d,m.r
    for a in (68.,86.,116.,132.,154.,221.,232.,258.,287.,324.,338.):
        v=direction(a)
        u=Y.cross(v)
        q=rayon(15.021,a,PIED)
        h=r.uniform(5.217,10.842)
        b=q+v*r.uniform(1.038,1.763)-Y*.963
        m.fut(b,b+Y*1.778,2.088,1.521,SCHISTE,ROC,7)
        for k in range(5):
            s=q+u*(k-2)*.937+v*r.uniform(.878,2.322)
            l=h*r.uniform(.438,1.206)
            t=s+Y*l-v*1.339+u*r.uniform(-.347,.339)
            o.fut(s-Y*.839,t,.989,.334,r.choice(LITS),ROC,6)
            m.c.fut(s-Y*.697,t,.948,.307,TENDRE,PLEIN,6)
            for i in range(3):
                p=s+v*r.uniform(.748,2.019)+u*r.uniform(-.377,.398)
                e=r.uniform(.357,.868)
                o.fut(p-Y*.286,p+Y*e-v*.214,e*1.149,e*.777,r.choice(COEURS),ROC,7)
                touffe(o,p+Y*e-v*.214,r,e*.942,r.choice((ROSE,CIEL,OR,CREME)),9)
                if i==0:
                    m.c.fut(p-Y*.131,p+Y*e,e,e*.715,PIERRE,PLEIN,7)
        for j in range(22):
            p=q+v*r.uniform(3.018,5.896)+u*r.uniform(-3.216,3.719)
            touffe(d,p,r,r.uniform(.748,1.251),r.choice((ROSE,CREME,OR)),8)
    # Impostes irrégulières et veines obliques sur la roche pleine.
    for i in range(120):
        a=3.*i+.318
        y=niveau(2+i%10)+r.uniform(-.284,.227)
        u=direction(a)
        v=Y.cross(u)
        p=rayon(saillie(a,y)+.094,a,y)
        q=p+v*r.uniform(.572,1.451)+u*r.uniform(-.108,.261)+Y*r.uniform(-.121,.263)
        o.face([p+v*.108-Y*.376,q-Y*.199,q+u*.173,p+u*.113+Y*.213],r.choice(LITS),ROC)
        o.poutre(p,q,.089,m.r.choice((SILEX,SCHISTE,TENDRE)),ROC)
        if i%5==1:
            for j in range(5):
                t=q.lerp(p,j*.196)
                e=t+u*.302-Y*r.uniform(.916,2.278)
                d.poutre(t,e,.039,"37583c",TRONC)
                for k in range(8):
                    b=t.lerp(e,k/8)
                    feuille(d,b,u*.136-Y*.166+v*.114*(-1)**k,v*.093,r.choice(("547934","789c40","3b6243")))
    m.ajouter()
