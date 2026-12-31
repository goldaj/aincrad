"""La lumière des quatre arcades au carrefour de Karluin.

Le portail de la V1 se lit en suspension au-dessus de ses 6 x 2 m.
La rue, le passage du marché et la diagonale du plateau restent de plain-pied.
"""
from karluin_chambre import *
from karluin_ouvrages import baie as fenetre

FOYER=point(640.,19.,3730.)
NUIT="304261"
AZUR="386b82"
ECUME="8cb4bd"
SAPHIR_FONCE="274765"
CIEL="3fa0be"
PRUNE="593953"
PORTE_CLAIRE="8ed7e3"
TUILE_FONCEE="703d3c"
GRES_ANTIQUE=("797588","797383","655e72","655f70","7c7275","8f8584")
EMAILS=(BLEU_PAON,NUIT,SAPHIR_FONCE,BROCARD,VERT,DAMAS,CANARD)
TEINTES=("993946","295769","cc6839","42726a","802853","b34232")
QUARTZ_CLAIR=("b5f2dd","a0f2ed","57c9de","459db9","3a93cb","67c7c7")
AMBRE=("ffb562","ef933d","ffdca7","fdae56","fbc590")
PROVINCES=("ad3831","344b8b","ae6a29","5f2548","295f4b","743354")
JARDIN=("65763b","3e643e","637e49","406f51","648153","41714b")


def arc_au_sol(o,p,a,b,rayons,tons,n=32,mat=ÉMAIL):
    # L'angle croît dans le sens X, Z. Les pierres plates sont montées face au ciel.
    for i in range(n):
        u=radial(a+(b-a)*i/n)
        v=radial(a+(b-a)*(i+1)/n)
        for k,(w,t) in enumerate(zip(rayons,rayons[1:])):
            col=tons[k]
            if isinstance(col,tuple): col=col[i%len(col)]
            o.face([p+u*w,p+v*w,p+v*t,p+u*t],col,mat)


def parterre(o,d,c,r,p):
    # Bord en pierre de lave, cuivre et quartiers de marbre. Deux aiguilles
    # au sol désignent le pavillon d'arrivée et les tours du nord-est.
    disque(c,p-Y*.123,Y,18.,.298,PIERRE,PLEIN,96)
    disque(o,p-Y*.186,Y,18.,.419,BASALTE,BLOC,96)
    gris=("8f8891","847880","847b85","746f80","8f8180","746c78")
    arc_au_sol(o,p+Y*.031,.0,tau,(.011,5.888,6.268,7.067,7.37,7.537),
               (NUIT,AZUR,GRIS_PALE,AZUR,PIERRE),96,GRÈS)
    for k in range(10):
        w=7.532+k*.967
        arc_au_sol(o,p+Y*.033,k*.247,tau+k*.247,(w,w+.949),
                   [tuple(r.choice(gris) for i in range(17))],40+k*6,GRÈS)
    arc_au_sol(o,p+Y*.035,.0,tau,(16.966,17.146,17.638,17.971),(CALCAIRE,(AZUR,NUIT),BRONZE),144)
    a=p+Y*.049
    for i in range(32):
        u=radial(tau*i/32.)
        v=u.cross(Y)
        w=5.948 if not i%4 else 4.971 if not i%2 else 4.024
        l=.591 if not i%2 else .402
        q=a+u*2.821
        t=a+u*w
        x=a+u*1.221
        o.face([x,t,q-v*l],DORURES[i%3],ÉMAIL)
        o.face([x,q+v*l,t],PÂLE if not i%2 else BLEU_PAON,ÉMAIL)
        h=i%4==0
        e=1.175 if h else .411
        t=a+u*6.679
        if h: rosace(d,t+Y*.008,u,-v,.39,OR_PALE,ÉMAIL,7,BROCARD)
        else:
            d.face([t-u*.212,t+v*e,t+u*.212,t-v*e],BLEU_PAON,ÉMAIL)
        q=p+u*17.404+Y*.048
        d.face([q-u*.191,q+v*.646,q+u*.191,q-v*.646],REFLET,ÉMAIL)
    disque(o,a,Y,1.941,.018,BRONZE,LAITON,48)
    disque(o,a+Y*.021,Y,1.849,.017,AZUR,ÉMAIL,48)
    # Les tesselles affleurent. Le bouton saillant d'une rosace verticale
    # laisserait une bosse au milieu de l'axe de la promenade.
    q=a+Y*.034
    for i in range(13):
        u=radial(tau*i/13.)
        v=u.cross(Y)
        t=q+u*.927
        d.face([q+u*.126,t+v*.211,q+u*1.691,t-v*.211],ORGANDI,ÉMAIL)
        d.face([q+u*.527+Y*.004,t+v*.103+Y*.004,q+u*1.369+Y*.004,t-v*.103+Y*.004],BRONZE,ÉMAIL)
    disque(d,q+Y*.009,Y,.273,.014,BROCARD,ÉMAIL,24)
    anneau(d,q+Y*.013,X,Z,.271,.011,OR_PALE,LAITON,24)
    for h in (1.786,5.971,6.274,7.312):
        anneau(d,p+Y*.052,X,Z,h,.026,BOUTON,LAITON,113)
    for j in range(8):
        u=radial(j*pi/4.)
        v=u.cross(Y)
        q=p+u*12.361+Y*.048
        for k in range(-2,3):
            t=q+u*k*1.204
            s=.733 if j%2 else .441
            for b in (-1,1):
                d.poutre(t+u*.591,t-u*.53+v*s*b,.019,PISTIL,ÉMAIL,.106)


GRIS_PALE="c2b9ae"


def cle_de_voute(o,d,p,u,k):
    v=u.cross(Y)
    q=p+Y*.297
    for h,e,l,ton in [(.0,.279,2.677,NUIT),(.146,.214,2.616,CALCAIRE),
                       (.253,.213,2.431,SAPHIR_FONCE),(.433,.186,2.266,BRONZE)]:
        disque(o,q+v*h,v,l*.5,e,ton,GRÈS if h<.3 else LAITON,16)
    q+=v*.537
    for f in range(12):
        t=tau*f/12.
        a=u*cos(t)+Y*sin(t)
        x=q+a*.935
        d.poutre(x-a*.191,x+a*.148,.071,BOUTON,LAITON)
        if not f%3: d.boule(x,(.133,.133,.133),PISTIL,LAITON,9,5)
    disque(d,q,v,.843,.121,BLEU_PAON,ÉMAIL,20)
    rosace(o,q+v*.097,u,Y,.777,GRIS_PALE,ÉMAIL,7+k,OR)


def grande_arche(o,d,c,p,u,k,r):
    v=u.cross(Y)
    # Quatre bras vus par-dessous. Deux pièces d'émail dans les écoinçons.
    voute(o,c,p,u,15.41,6.152,6.472,2.673,14.334,NUIT,24,.976)
    for s in (-1,1):
        a=p+v*s*1.647+Y*6.152
        cintre(d,a,u,v,8.107,6.846,.117,.096,BOUTON,LAITON,32)
        cintre(d,a-v*s*.086,u,v,7.753,6.526,.093,.149,REFLET,LAITON,32)
        for i in range(25):
            t=(i+.5)*pi/25.
            q=a+u*(8.255*cos(t))+Y*(6.955*sin(t))
            disque(d,q+v*s*.051,v,.068,.117,OR_PALE,LAITON,8)
        for k0 in (-1,1):
            t=p+v*1.382*s+u*5.844*k0+Y*12.52
            disque(o,t,v,.765,.178,SAPHIR_FONCE,ÉMAIL,14)
            anneau(o,t+v*s*.131,u,Y,.758,.126,PIERRE,GRÈS,26)
            rosace(d,t+v*s*.174,u*s,Y,.576,BRONZE,ÉMAIL,7,REFLET)
    for t,ep,l,h,col in [(14.121,2.931,18.479,.358,SCHISTE),(14.351,3.126,18.882,.222,CALCAIRE),
                         (14.791,3.027,18.769,.742,BLEU_NUIT),(15.216,3.311,18.999,.267,PIERRE)]:
        assise(o,p+Y*t,(l,h,ep),col,GRÈS,u,.072)
    frise(d,p+Y*14.787+v*1.572,u,v,16.259,.481,PISTIL,TEINTES[k],21)
    cle_de_voute(o,d,p+v*1.493+Y*13.873,u,k)
    for s in (-1,1):
        for j in range(6):
            t=p+v*s*1.451+Y*14.018+u*(j*2.347-5.931)
            o.bloc(t,(.623,.371,.431),LUNE,BLOC,equerre(u))
        # Mousse et retombées de feuilles entre le bronze et le sable.
        if k%2: lierre(d,p+v*1.714+u*s*5.964+Y*15.203,u,v,r,3.941,3.353,JARDIN,8)


def pile(g,o,d,c,r,p,s,k):
    # Le noyau et les tambours ont un pied commun. La pile porte aussi
    # l'anneau des cloches. Les faces internes sont soignées comme la rue.
    couleur=GRES_ANTIQUE[k]
    bloc(o,c,p+Y*7.678,(3.793,15.711,3.793),NUIT,BLOC,X,.16)
    for t,w,h,col in [(.171,5.118,.52,BASALTE),(.543,4.876,.292,PIERRE),(.989,4.712,.706,SCHISTE),
                      (1.413,4.878,.241,CALCAIRE),(1.634,4.482,.297,couleur),(5.916,4.536,.409,couleur),
                      (6.237,4.671,.311,PIERRE),(6.462,4.424,.129,CALCAIRE),(14.273,4.416,.335,couleur),
                      (14.719,4.617,.528,NUIT),(15.214,4.813,.471,PIERRE)]:
        bloc(o,c if t<7. else None,p+Y*t,(w,h,w),col,GRÈS,X,min(.104,h*.263))
    for j in range(4):
        v=radial(pi*j*.5)
        u=Y.cross(v)
        q=p+v*1.933
        t=q+Y*1.712
        colonne(o,c,t-u*1.283,.39,4.041,PIERRE,False,14,True)
        colonne(o,c,t+u*1.283,.39,4.041,PIERRE,False,14,True)
        d.bloc(t+Y*1.68+v*.061,(1.773,3.391,.164),SAPHIR_FONCE,BLOC,equerre(u))
        fenetre(o,t+Y*.277+v*.125,u,1.138,2.973,BRONZE,NUIT,ÉMAIL,.031,13)
        frise(d,t+v*.289+Y*.299,u,v,1.441,.278,PISTIL,BROCARD,5)
        rosace(d,t+v*.278+Y*1.464,u,Y,.431,REFLET,ÉMAIL,7,BRONZE)
        if v.dot(s)>.0:
            a=q+v*.273+Y*3.976
            applique(g,o,d,a,u,1.84,AMBRE[(k+j)%5],1.381)
            t=p+v*1.983+Y*13.487
            d.poutre(t+u*1.34,t-u*1.34,.116,OR_PALE,LAITON)
            for i in (-1,1):
                d.poutre(t+u*i*1.063,t-v*.413+Y*.219+u*i*1.063,.068,BRONZE,LAITON)
            flamme(o,t,u,v,1.986,6.569,TEINTES[k],REFLET,.233)
            lierre(d,p+v*2.293+u*1.49+Y*14.564,u,v,r,6.433,1.897,JARDIN,5)
        else:
            applique(g,o,d,q+Y*4.991+v*.183,u,1.127,PORCELAINE,.911)
        frise(d,q+Y*14.789+v*.399,u,v,4.623,.386,PISTIL,TEINTES[k],8)
    a=p+Y*15.446
    for i in range(4):
        u=radial(pi*i*.5)
        t=a+(u+u.cross(Y))*1.371
        colonne(o,None,t,.434,3.294,PIERRE,False,14,True)
        o.bloc(a+Y*3.392+u*1.331,(3.623,.381,.531),NUIT,BLOC,equerre(Y.cross(u)))
    bloc(o,None,a+Y*3.723,(4.321,.442,4.321),LUNE,GRÈS)
    coupole(o,a+Y*3.947,2.178,2.481,PATINE,21,6,OR)
    o.fut(a+Y*6.353,a+Y*8.478,.197,.016,BRONZE,LAITON,10)
    o.boule(a+Y*6.643,(.28,.347,.28),REFLET,LAITON,12,7)
    t=a+Y*3.511
    profil(o,t,X,Z,[(.0,-2.671,.0,.946,.946),(.0,-2.467,.0,.954,.954),
                 (.0,-2.079,.0,.682,.682),(.0,-1.152,.0,.556,.556),
                 (.0,-.766,.0,.36,.36),(.0,-.637,.0,.067,.067)],BRONZE,LAITON,24)
    anneau(o,t-Y*2.497,X,Z,.961,.05,REFLET,LAITON,29)
    o.boule(t-Y*2.719,(.154,.193,.154),OR_PALE,LAITON,9,6)
    o.poutre(t-Y,t,.133,FER_BRUNI,FER)


PATINE="357872"


def lanterneau(o,d,p,r):
    # Espace à ciel ouvert en partie basse. Les quatre arcs-boutants
    # se rejoignent sur une couronne rigide au-dessus du vide.
    q=p+Y*15.371
    for i in range(8):
        u=radial(tau*i/8.)
        v=u.cross(Y)
        w=11.46 if i%2 else 9.687
        t=q+u*w
        for s in (-1,1):
            t0=t+v*s*.433
            a=t0
            for j in range(12):
                x=(j+1)/12.
                b=q+u*(w*(1.-x)+3.486*x)+Y*(.086+sin(pi*.5*x)*7.186)+v*s*.388
                o.poutre(a,b,.483,NUIT,BLOC,.513)
                d.poutre(a+Y*.238,b+Y*.238,.136,REFLET,LAITON)
                d.poutre(a-Y*.219,b-Y*.219,.124,PIERRE,GRÈS)
                a=b
        for j in range(6):
            a=pi*.5*(j+.5)/6.
            t=q+u*(w*(1.-a*2./pi)+3.486*a*2./pi)+Y*(.086+sin(a)*7.186)
            o.poutre(t-v*.456,t+v*.456,.159,BRONZE,LAITON)
        if i%2: continue
        t=q+u*9.618
        o.bloc(t+Y*.312,(2.296,.597,1.776),SCHISTE,BLOC,equerre(v))
        for s in (-1,1):
            a=t+v*s*4.152
            balcon(o,None,a,v,5.647,.994,.044,FER_NOIR,FER,PIERRE)
    t=q+Y*7.189
    for w,h,l,c0 in [(3.832,-.227,.38,CALCAIRE),(3.675,.203,.712,NUIT),(3.916,.646,.247,REFLET)]:
        disque(o,t+Y*h,Y,w,l,c0,GRÈS,32)
    for i in range(12):
        u=radial(tau*i/12.)
        a=t+u*3.077+Y*.783
        colonne(o,None,a,.31,3.041,LUNE,False,11)
        v=u.cross(Y)
        b=t+u*2.094+Y*1.822
        o.bloc(b,(1.194,2.186,.238),AMBRE[i%5],LAMPE,equerre(v))
        for s in (-1,1): o.poutre(b+v*s*.559-Y*1.15,b+v*s*.559+Y*1.165,.094,NOYER,BOIS)
    a=t+Y*3.918
    disque(o,a,Y,3.81,.461,SCHISTE,GRÈS,36)
    coupole(o,a+Y*.151,3.874,4.907,PATINE,32,8,OR_PALE)
    disque(o,a+Y*5.049,Y,.694,.46,BRONZE,LAITON,19)
    o.fut(a+Y*5.078,a+Y*9.779,.326,.043,BRONZE,LAITON,10)
    for y,h in ((5.52,.411),(7.13,.296),(9.774,.169)):
        o.boule(a+Y*y,(h,h*1.442,h),BOUTON,LAITON,13,7)
    for j in range(4):
        b=a+Y*3.024+radial(j*pi*.5)*2.84
        o.poutre(b,b+Y*2.418,.077,BRONZE,LAITON)


def pampille(o,p,y,r,n=6):
    """Cristal à deux pointes, avec plombs aux facettes et douille en partie haute."""
    ring=[p+radial(tau*i/n)*r+Y*y*.29 for i in range(n)]
    tour=[p+radial(tau*i/n+pi/n)*r*.83-Y*y*.18 for i in range(n)]
    haut=p+Y*y*.513
    bas=p-Y*y*.587
    for i in range(n):
        k=QUARTZ_CLAIR[i%len(QUARTZ_CLAIR)]
        o.face([haut,ring[i],ring[i-1]],k,LAMPE if i%4==0 else ÉMAIL)
        o.face([ring[i-1],ring[i],tour[i-1]],k,ÉMAIL)
        o.face([ring[i],tour[i],tour[i-1]],QUARTZ_CLAIR[(i+2)%6],ÉMAIL)
        o.face([bas,tour[i-1],tour[i]],k,LAMPE if i%3==0 else ÉMAIL)
        for a,b in [(haut,ring[i]),(tour[i],bas),(ring[i],tour[i])]:
            o.poutre(a,b,.031*r,BRONZE,LAITON)
    disque(o,haut,Y,r*.223,r*.37,OR,LAITON,10)


def portail(g,o,d,p,r):
    # La roue sur ses tirants reprend la grande rosace du pavement.
    t=p+Y*7.453
    y=p+Y*22.347
    disque(o,y,Y,1.396,.321,BRONZE,LAITON,24)
    disque(o,y-Y*.329,Y,1.189,.551,SAPHIR_FONCE,BLOC,24)
    o.poutre(t+Y*2.868,y,.173,FER_BRUNI,FER)
    for j in range(10):
        a=t+Y*(3.073+.951*j)
        disque(d,a,Y,.137,.216,OR_PALE,LAITON,9)
    for s in (-1,1):
        for k in (-1,1):
            q=t+X*s*2.473+Y*1.613+Z*k*.204
            a=p+(X*s+Z*k)*8.321+Y*14.158
            o.poutre(a,q,.074,FER_BRUNI,FER)
            d.poutre(a+Y*.06,q+Y*.06,.026,REFLET,LAITON)
            for i in range(5):
                b=a.lerp(q,(i+.5)/5.)
                disque(d,b,(q-a).normalized(),.101,.193,BRONZE,LAITON,10)
    for w,l,m,ton in [(2.994,.119,LAITON,BRONZE),(2.843,.075,LAITON,OR_PALE),
                      (2.471,.131,LAITON,BOUTON),(1.796,.052,FER,FER_BRUNI)]:
        anneau(o,t,X,Y,w,l,ton,m,72)
    for i in range(24):
        angle=i*tau/24.
        u=X*cos(angle)+Y*sin(angle)
        v=Y*cos(angle)-X*sin(angle)
        q=t+u*2.656
        d.poutre(q-u*.278,q+u*.318,.087,REFLET,LAITON)
        if i%2==0:
            b=t+u*2.44
            a=t+u*1.321
            d.poutre(b,a+v*.367,.081,BOUTON,LAITON)
            d.poutre(b,a-v*.367,.081,BOUTON,LAITON)
            anneau(o,b,Z,v,.184,.037,PISTIL,LAITON,16)
            d.boule(b,(.133,.143,.137),AMBRE[i%5],LAMPE,10,5)
        else:
            d.boule(q,(.128,.128,.139),PORTE_CLAIRE,ÉMAIL,9,5)
    anneau(o,t,X,Y,1.371,.077,BRONZE,LAITON,44)
    anneau(o,t,X,Z,1.127,.059,BOUTON,LAITON,40)
    pampille(o,t,2.139,.78,9)
    anneau(d,t,Z,Y,1.136,.049,REFLET,LAITON,44)
    g.eclairer(t-Y*.171,PORTE_CLAIRE,11.741,3.126,.028)
    for i in range(8):
        u=radial(pi/4.*i)
        n=6.871 if i%2 else 5.744
        h=6.931 if i%2 else 12.739
        q=p+u*n+Y*h
        w=11.46 if i%2 else 9.687
        a=p+u*n+Y*(15.457+7.186*sin(pi*.5*((w-n)/(w-3.486))))
        a0=Y.cross(u)
        o.poutre(a-a0*.459,a+a0*.459,.153,BRONZE,LAITON)
        o.poutre(a,q,.044,FER_NOIR,FER)
        anneau(o,q+Y*.363,a0,Y,.366,.041,BRONZE,LAITON,19)
        pampille(o,q-Y*.477,.87,.288)
        for j in range(4):
            t0=q+Y*(1.591+j*1.416)
            disque(d,t0,Y,.087,.178,OR,LAITON,9)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550741)
    cle="dais"
    o,c=paire(g,cle,"Dais")
    d=g.lot(cle,"ProcheDais")
    p=FOYER
    parterre(o,d,c,r,p)
    for k in range(4):
        v=radial(k*pi*.5)
        u=Y.cross(v)
        pile(g,o,d,c,r,p+(u+v)*9.601,u+v,k)
        grande_arche(o,d,c,p+v*9.601,u,k,r)
    lanterneau(o,d,p,r)
    portail(g,o,d,p,r)
    g.ajouter(cle,o,d,c)
    g.finir(p+Y*11.667,31.)
