"""Des grumes au potager du croissant. Les planches de culture restent flottantes."""
from rovia_pilotis import *
from rovia_semences_plan import (FLOT,ORIGINE,DEBUT,FIN,JARDIN,LARGEUR,PROFONDEUR)
from rovia_huis import mur_perce
from rovia_palais import caisse_fleurs,FLEURS

PAILLE="d8b073"
TERREAU="69402f"
VANNERIE=["b2763c","d5a35b","c18b49","ddb26a","b67b45"]
ORANGE=["e68e36","d96627","f7bb41","db6827"]
VERDURE=["b2c942","88ad38","77a944","699832","98c948","97ba2e"]
ARDOISE="344847"
ENCRE="59342e"
OCRE="ccb576"
BAMBOU="b09249"
GUÉDE="308e96"
ILE=point(*ORIGINE)


def foliole(o,p,u,h,l,w,teinte,denture=.0):
    """Limbe à deux pentes replié autour de la nervure médiane."""
    v=u.cross(Y)
    bord=[]
    for i in range(7):
        a=i/6.
        q=p+u*l*a+Y*(h*a+l*.24*sin(a*pi))
        e=w*(.041+sin(a*pi)**.56*(.947+denture*(i%2)))
        q=q+v*sin(a*7.)*w*.12
        z=q+Y*w*.27*sin(a*pi)
        s=z-v*e
        t=z+v*e
        if bord:
            g,b,d=bord
            o.face([g,b,q,s],teinte,LIMBE)
            o.face([b,d,t,q],melange(teinte,1.108),LIMBE)
        bord=(s,q,t)
    if w>.122:
        o.courbe([p+u*(l*a)+Y*(h*a+l*.24*sin(a*pi)+.003)+v*sin(a*7.)*w*.12
                  for a in (0.,.1667,.3333,.5,.6667,.8333)],.0046,"c9d27f",PLEIN,4)


def fleur(o,p,u,ton,e):
    v=u.cross(Y)
    for i in range(5):
        d=u*cos(i*tau*.2)+v*sin(i*tau*.2)
        q=p+d*.098*e+Y*.113*e
        f=d.cross(Y)*e
        o.face([p,q-f*.052,q+d*.052*e,q+f*.052],ton,PETALE)
        o.face([p,p-f*.03+Y*.076*e,q-f*.052,q],melange(ton,.841),PETALE)
    o.fut(p,p+Y*.106*e,.023*e,.014*e,"ffb43c",PLEIN,6)


def courge(o,p,rayon,r,k=0):
    ton=ORANGE[k%4]
    # Les côtes prolongent la couronne aplatie sous le pédoncule.
    t=p+Y*rayon*.648
    n=21
    for j in range(n):
        def arc(q):
            a=tau*q/n
            return [t+radial(a)*rayon*w*(.974-.106*(q%3==0))+Y*rayon*h
                    for w,h in [(0.,-.627),(.723,-.608),(1.,-.176),(1.,.317),(.689,.692),(.23,.729),(0.,.486)]]
        a,b=arc(j),arc(j+1)
        for i in range(len(a)-1):
            t0=melange(ton,(.907 if j%3!=1 else 1.098)*(.848 if i<2 else 1.))
            face=[a[i],b[i],b[i+1],a[i+1]]
            if i==0:face.pop(0)
            if i==5:face.pop()
            o.face(face,t0,FRUIT)
    t+=Y*rayon*.566
    u=radial(r.random()*tau)
    o.courbe([t,t+Y*rayon*.291,t+Y*rayon*.423+u*rayon*.244],
             [rayon*.12,rayon*.081,rayon*.054],"72552d",BOIS,6)


def semis(g,k):
    r=Random(47122+k*933)
    o=g.lot("potager","FeuillesDuLac%d"%k,"Planches de culture",True)
    p=X*0.
    if k==0 or k==1:
        for i in range(11):
            a=radial(i*2.39+k*3.1)
            q=p+a*r.uniform(.09,.471)
            h=r.uniform(.428,.712)
            o.fut(p,q+Y*h,.023,.009,"a8b142",PLEIN,5)
            foliole(o,q+Y*h,a,r.uniform(-.041,.149),r.uniform(.321,.566),
                    r.uniform(.176,.324),r.choice(VERDURE),.203)
        for i in range(2+k):
            u=radial(2.267*i+k)
            q=p+u*(.351+i*.145)
            if i==1:
                courge(o,q,r.uniform(.186,.317),r,k*2+1)
            else:
                q=p+u*.631+Y*.61
                o.fut(p,q,.021,.01,"81922f",PLEIN,5)
                fleur(o,q,u,"ffb21f",1.046)
    elif k==2:
        for i in range(15):
            u=radial(i*2.4)
            m=i/14.
            foliole(o,p,u,.29+.154*m,.537-.418*m,.199-.127*m,
                    ["659459","82ae60","acd473","bdda78"][i//4],.264)
    else:
        for i in range(7):
            a=radial(i*2.3)
            q=p+a*r.uniform(.108,.192)+Y*r.uniform(.712,1.113)
            o.fut(p,q,.011,.008,"728930",PLEIN,5)
            for x in range(2):
                foliole(o,p.lerp(q,.19+x*.334),a,.012,.287-x*.053,.081,r.choice(VERDURE))
            fleur(o,q,a,("fff0b7","e883a9","d84e38","fbd664")[k-3],r.uniform(.552,.931))
    g.ajouter("potager",o)


def clayette(o,p,u,w,d,h,r):
    """Cage de bambou. Les brins alternent de part et d'autre des montants."""
    v=u.cross(Y)
    n=max(3,round(h/.074))
    for j in range(4):
        a=radial(pi*.5*j)
        axe=u*a.x+v*a.z
        bord=axe.cross(Y)
        l,prof=(w,d) if j%2==0 else (d,w)
        q=p+bord*prof*.5
        m=max(3,round(l/.266))
        for i in range(m):
            t=q+axe*l*(i/m-.5)
            o.fut(t-Y*.081,t+Y*(h+.107),.031,.028,r.choice(VANNERIE),BOIS,6)
        for k in range(n):
            col=r.choice(VANNERIE)
            ligne=q+Y*(h*(k+.5)/n)
            for i in range(m):
                a0=ligne+axe*l*(i/m-.5)+bord*.031*(-1)**(k+i)
                a1=ligne+axe*l*((i+1)/m-.5)-bord*.031*(-1)**(k+i)
                o.face([a0-Y*h*.459/n,a0+Y*h*.46/n,a1+Y*h*.46/n,a1-Y*h*.459/n],col,BOIS)
        for s in (0.,1.):
            a0=q+Y*h*s
            rondin(o,a0,axe,l+.131,.052,BAMBOU,False,7)


def couche(g,o,c,p,w,d,k,r):
    q=p-Y*.785
    clayette(o,q,X,w,d,.469,r)
    o.bloc(q+Y*.174,(w-.031,.44,d-.031),TERREAU,TERRE)
    c.bloc(q+Y*.158,(w,.506,d),TERREAU,PLEIN)
    # Des chaumes échappés sous le treillage et câbles de retenue aux coins.
    for s in (-1,1):
        for i in range(round(13*d)):
            v=Z*s*r.uniform(.044,.144)
            point0=q+X*s*(w*.5-.035)+Z*d*r.uniform(-.49,.49)+Y*.356
            o.face([point0-v,point0+v,point0+X*s*r.uniform(.096,.239)+Y*r.uniform(-.156,.078)],
                   r.choice(VANNERIE),CHAUME)
        for t in (-1,1):
            a=q+X*s*(w*.5+.068)+Z*t*(d*.5+.084)
            pieu(o,a,r.uniform(.642,.956),.082,ACAJOU,.673)
    for i in range(round(d/.774)):
        z=d*((i+.5)/round(d/.774)-.5)
        for j in (-1,0,1):
            x=w*.326*j+r.uniform(-.116,.116)
            b=q+X*x+Z*(z+r.uniform(-.157,.157))+Y*.392
            style=r.choice(k)
            e=r.uniform(.739,1.134)
            g.pose("potager","FeuillesDuLac%d"%style,b,r.random()*tau,e,198)
            if not j and style<2: courge(o,b+X*.418,.269,r,i)


def bambous(o,c,r):
    # Le bambou plie par segments. Les cannes remontent sur les bords du
    # radeau, les entretoises maintiennent le poids des haricots grimpants.
    def arc(x,t):
        return ILE+X*x-Y*.05-Z*(DEBUT+t)+Y*(2.43+1.021*max(.0,1.-(x/1.76)**2)**.63)
    n=6
    pas=(FIN-DEBUT-1.262)/n
    for j in range(n+1):
        t=.631+j*pas
        for sign in (-1,1):
            q=arc(sign*1.76,t)-Y*2.381
            o.fut(q-Y*.418,q+Y*2.65,.091,.065,OCRE,TRONC,8)
            c.fut(q,q+Y*2.58,.093,.083,OCRE,PLEIN,7)
            for k in range(7):
                p=q+Y*(.089+k*.403)
                o.fut(p,p+Y*.037,.103,.096,"8e7741",TRONC,6)
            for k in range(4):
                anneau(o,q+Y*(2.217+k*.052),X,Z,.132,.026,PAILLE,BOIS,9)
            # Une vraie ligne de culture, avec des cosses et des spirales
            # séparées, laisse plus de deux mètres au centre du passage.
            for k in range(2):
                def lien(l):
                    a=l*.658+k*pi
                    b=arc(sign*1.76*(1.-max(.0,l-18.)/13.),t)
                    return b+radial(a)*.126-Y*max(.0,18.-l)*.14
                o.courbe([lien(l) for l in range(30)],.015,r.choice(VERDURE),PLEIN,5)
                for l in range(4+k,29,2):
                    p=lien(l)
                    v=radial(r.random()*tau)
                    foliole(o,p,v,r.uniform(-.082,.139),r.uniform(.189,.334),.125,r.choice(VERDURE))
                    if r.random()<.232:
                        fleur(o,p,v,r.choice(["fff8eb","fdecb1","ff9979"]),.539)
                    if r.random()<.471:
                        a=p+v*.025-Y*.043
                        # Un seul pédoncule, puis les deux cosses divergent.
                        o.fut(p,a,.007,.015,VERDURE[0],PLEIN,5)
                        for i in (-1,1):
                            b=a+X*.079*i-Y*r.uniform(.233,.377)
                            o.courbe([a+X*.008*i,a.lerp(b,.472)+Z*.037,b],[.016,.027,.009],
                                     r.choice(["92bc3b","b3cd31","aec836"]),PLEIN,5)
        o.courbe([arc(1.76*i/10,t) for i in range(-10,11)],.058,BAMBOU,TRONC,7)
        if j==n:continue
        for i in range(-4,5):
            x=.417*i
            q=arc(x,t)
            o.fut(q-Y*.044,q-Z*pas-Y*.044,.042,.042,OCRE,TRONC,6)
            if (j+i)%2==0:
                u=radial(r.random()*tau)
                foliole(o,q,u,-.327,.357,.167,r.choice(VERDURE))
                fleur(o,q-Z*.164,u,"fff3cc",.814)
        for k in (-1,1):
            q=arc(k*1.124,t+pas*.5)-Y*.051
            o.fut(q,q-Y*.296,.01,.01,ENCRE,FER,5)
            lanterne(o,q-Y*.482,Z,.831,"ffd788","805533")


def roseliere(g):
    r=Random(56532)
    for k in range(7):
        semis(g,k)
    cle="jardin_des_grumes"
    o=g.lot(cle,"LitsDePailles")
    c=g.contact(cle,"PlanchesDuJardin")
    from rovia_usco import bastingage
    passerelle(o,c,ILE-Z*7.166,ILE-Z*(DEBUT+.061),2.293,r,.0,True)
    p=ILE-Z*((DEBUT+FIN)*.5)
    radeau(o,p,X,4.217,FIN-DEBUT,r,True)
    bassin(c,p,X,4.217,FIN-DEBUT)
    bambous(o,c,r)
    q=ILE-Z*JARDIN
    radeau(o,q,X,LARGEUR,PROFONDEUR,r,True)
    bassin(c,q,X,LARGEUR,PROFONDEUR)
    for s in (-1,1):
        bastingage(g,o,c,p+X*s*1.894,Z,FIN-DEBUT-.392,r,.827)
        bastingage(g,o,c,q+X*s*(LARGEUR*.5-.235),Z,PROFONDEUR-.527,r,.915)
        bastingage(g,o,c,q+X*s*5.538+Z*(PROFONDEUR*.5-.277),X,5.194,r,.827)
        bastingage(g,o,c,q+X*s*5.164-Z*(PROFONDEUR*.5-.276),X,5.633,r,.915)
        for k in range(2):
            for j in range(2):
                b=ILE+X*s*(4.27+k*3.621)-Z*(DEBUT+4.41+8.094*j)
                modes=([0,1,1,4],[2,2,2,3],[6,0,4,0],[5,4,5,3])
                couche(g,o,c,b+Z*r.uniform(-.411,.251),3.041,6.731,modes[(2*k+j+int(s))%4],r)
                a=b-X*1.521*s+Y*.055
                t=b-X*(1.521+.56*(k+1))*s+Y*.08
                for l in (-1,1):
                    cable(o,a+Z*3.36*l,t+Z*3.36*l,.094,.026)
        # Feuillage aquatique dans les chenaux. Les feuilles n'empiètent
        # pas sur les lits ni sur la voie d'arrivée à la maison voisine.
        for j in range(47):
            a=ILE+X*s*r.uniform(9.746,14.958)-Z*r.uniform(13.13,39.792)-Y*.587
            g.pose("jardins","Nenuphar%d"%r.randrange(3),a,r.random()*tau,r.uniform(.483,1.437),154)
        for j in range(7):
            a=ILE+X*s*r.uniform(1.839,9.041)-Z*r.uniform(39.731,42.318)-Y*.584
            g.pose("jardins","Nenuphar%d"%r.randrange(3),a,r.random()*tau,r.uniform(.663,1.17),144)
        a=q+X*s*7.71+Z*2.782
        pieu(o,a,2.067,.088,FONCE,.772)
        o.poutre(a+Y*1.946,a+Y*1.946-X*s*.456,.084,BAMBOU,TRONC)
        lanterne(o,a-X*s*.411+Y*1.628,Z,1.064,"ffe194",FONCE)
        c.fut(a,a+Y*2.124,.126,.112,FONCE,PLEIN,7)
        g.eclairer(a-X*s*.439+Y*1.613,"feca83",5.716,1.321,.087)
        # Les caisses de récolte restent bien en retrait du début des pontons.
        for k in range(2):
            b=q+X*s*(6.263-k*1.649)-Z*2.736
            clayette(o,b,X,1.34,.805,.451,r)
            c.bloc(b+Y*.292,(1.371,.583,.904),FONCE,PLEIN)
            for j in range(6):
                courge(o,b+X*((j%3)-1)*.413+Z*((j//3)-.5)*.371+Y*.23,
                       r.uniform(.178,.256),r,j+int(s))
        cable(o,q+X*8.331*s-Z*3.486+Y*.729,q+X*10.517*s-Z*11.732-Y*2.718,.73,.081)
    # Descente nord. La dernière planche rejoint l'eau sans marche.
    passerelle(o,c,q-Z*3.624,q-Z*8.973-Y*.598,2.833,r,.0,False,piquets=False)
    g.ajouter(cle,o,c)


def pots(o,p,r,largeur=.142,ton=None):
    """Petit pot à col lustré et couvercle de liège."""
    ton=ton or r.choice(["23716d","cb5038","ae653d","dc9f51","ffdf9a","286888"])
    etages=[(.0,.63),(.097,.82),(.239,.961),(1.374,1.),(1.726,.73),(1.783,.768),(1.944,.78)]
    for j,((h0,l0),(h1,l1)) in enumerate(zip(etages,etages[1:])):
        o.fut(p+Y*h0*largeur,p+Y*h1*largeur,largeur*l0,largeur*l1,
              PAILLE if j==4 else ton,ÉMAIL,12)
    disque(o,p+Y*largeur*2.036,Y,largeur*.587,largeur*.34,BAMBOU,BOIS,10)
    for i in (.318,1.229):
        anneau(o,p+Y*i*largeur,X,Z,.998*largeur,.037*largeur,"ffedc5",ÉMAIL,12)


def chassis(o,c,p,u,w,d,h):
    v=u.cross(Y)
    axes=equerre(u)
    for s in (-1,1):
        for k in (-1,1):
            o.bloc(p+u*s*(w*.5-.103)+v*k*(d*.5-.089)+Y*.5*h,
                   (.121,h,.112),FONCE,TRONC,axes)
        o.bloc(p+u*s*(w*.5-.103)+Y*.213,(.092,.133,d),ACAJOU,BOIS,axes)
    for i in range(3):
        q=p+Y*(h-.039)+v*d*(i-1)/3.
        o.bloc(q,(w,.078,d/3.-.01),TECK[i+2],BOIS,axes)
        for k in (-1,1):
            disque(o,q+Y*.037+u*k*(w*.5-.129),Y,.017,.007,FER_NOIR,FER,6)
    c.bloc(p+Y*h*.5,(w,h,d),FONCE,PLEIN,axes)


def etales(g,o,c,p,r):
    from rovia_ebeniste import herbier,coffret
    from rovia_bureau import livre_ouvert,plume
    a=p-X*2.892+Z*.087
    u=-Z
    v=X
    h=.932
    chassis(o,c,a,u,3.719,.993,h)
    # Registre, deux plateaux de tri et poignées de graines sèches.
    q=a+Y*h
    livre_ouvert(o,q+Z*.522+X*.114,u,r,.846)
    plume(o,q+Z*1.058+X*.084,u,.812)
    coffret(o,q+Z*1.431-X*.041,u,r)
    for i in range(3):
        b=q-Z*(.308+.529*i)
        clayette(o,b,X,.694,.421,.164,r)
        o.bloc(b+Y*.056,(.636,.094,.395),r.choice(TECK),BOIS)
        for j in range(89):
            x,z=r.uniform(-.292,.292),r.uniform(-.163,.163)
            t=b+X*x+Z*z+Y*(.171-.498*x*x-.832*z*z)
            col=["ca7937","e9ae43","875331"][i]
            o.boule(t,(.029,.024,.044),melange(col,r.uniform(.748,1.249)),FRUIT,6,3)
    # Volets de séchage au-dessus de la table. Chaque châssis reste en retrait
    # de l'allée, sur la paroi qui borde l'entrée, à hauteur des mains.
    for s in (-1,1):
        b=p+X*(2.63*s)+Z*2.752+Y*1.992
        herbier(o,b,-X,1.311,1.487,0 if s==1 else 2,r)
        b=p+X*(2.693*s)-Z*2.536
        for j in range(3):
            t=b+Y*(.453+j*.586)
            o.bloc(t,(2.529,.111,.612),CHENE,BOIS)
            for i in range(6):
                pots(o,t+X*(i-2.5)*.406+Z*r.uniform(-.104,.097)+Y*.056,r,r.uniform(.116,.177))
        for k in (-1,1):
            o.bloc(b+X*k*1.211+Y*.938,(.137,1.876,.613),FONCE,TRONC)
        c.bloc(b+Y*.932,(2.536,1.864,.659),FONCE,PLEIN)
        q=p+X*s*2.788+Z*2.343
        clayette(o,q,X,1.871,.715,.659,r)
        c.bloc(q+Y*.379,(1.966,.791,.753),FONCE,PLEIN)
        for k in range(4):
            courge(o,q+X*(k-1.5)*.442+Y*.522,r.uniform(.18,.262),r,k*2+int(s))
        q=p+X*(3.423*s)
        # Feuillage à contre-jour devant les deux persiennes.
        for j in range(2):
            a=p+X*s*3.955+Z*(j-.5)*2.363
            o.bloc(a+Y*1.224,(.647,.122,2.088),ACAJOU,BOIS)
            for i in range(5):
                t=a-X*s*.123+Y*1.287+Z*(i-2)*.324
                o.fut(t,t+Y*.253,.089,.147,"b76941",TERRE,9)
                o.fut(t+Y*.226,t+Y*.259,.165,.161,"d18651",TERRE,9)
                for k in range(4):
                    foliole(o,t+Y*.253,radial(i+3.*k+j),r.uniform(.189,.446),
                            .146,.062,r.choice(VERDURE))
    # Les bottes sont suspendues par leurs tiges. Leurs ombres sont portées
    # sur le larmier, sous les chevrons. Le séchoir est visible des deux côtés.
    a=p+X*3.012
    o.poutre(a-Z*1.941+Y*2.994,a+Z*1.941+Y*2.994,.119,BAMBOU,TRONC)
    chassis(o,c,a,Z,3.516,1.009,.751)
    for i in range(11):
        b=a+Z*((i-5)*.32)+Y*2.991
        t=b-Y*r.uniform(.247,.661)
        o.fut(t,b,.012,.014,OCRE,BOIS,5)
        ton=r.choice(["e3b948","f8ce36","e29646","eedc8c","88b252"])
        for j in range(8):
            v=radial(j*2.4)
            q=t+v*r.uniform(.021,.164)-Y*r.uniform(.311,.557)
            o.fut(t+Y*.094,q,.009,.006,OCRE,PLEIN,4)
            o.fut(q,q-Y*.117,.027,.039,ton,PLEIN,5)
            o.fut(q-Y*.117,q-Y*.273,.039,.006,ton,PLEIN,5)
            foliole(o,t-Y*.139,v,-.369,.121,.046,r.choice(VERDURE))
        anneau(o,t,X,Z,.041,.013,"f5db88",BOIS,8)
    for j in range(4):
        b=a+Z*((j-1.5)*.807)+Y*.755
        clayette(o,b,Z,.692,.789,.16,r)
        for k in (-1,1):
            for m in (-1,1):
                pots(o,b+Z*k*.153+X*m*.199,r,.112)


def graineterie(g,o,c,p,r):
    """Deux portes, quatre fenêtres traversantes et un local de tri à l'aplomb du nord."""
    from rovia_usco import croupe,appui_chaume,voile
    h=3.519
    for s in (-1,1):
        a=p+Z*2.914*s
        # Entre les deux murs bas, l'ouverture réserve 2,10 m sous poutre.
        mur_perce(o,c,a,X,8.243,h,.194,[(0.,2.248,.0,2.894)],"f3ddb0",CHAUX)
        for k in (-1,1):
            t=a+X*k*1.126
            o.bloc(t+Y*1.426,(.139,2.89,.352),FONCE,BOIS)
            c.bloc(t+Y*1.426,(.128,2.89,.352),FONCE,PLEIN)
            b=a+X*k*2.626+Z*.193*s
            # Contrevents de bois teint, S et N distincts à l'accostage.
            o.bloc(b+Y*1.91,(1.882,1.58,.173),ENCRE,BOIS)
            for i in range(-5,6):
                o.bloc(b+Y*1.927+X*.151*i+Z*s*.081,
                       (.144,1.411,.153),GUÉDE if s==1 else "99a74d",BOIS)
            for y in (1.411,2.473):
                o.bloc(b+Y*y+Z*.173*s,(1.783,.109,.081),PAILLE,BOIS)
            caisse_fleurs(o,b+Y*1.068+Z*.351*s,X*s,FLEURS[(k+2*s)%6],r,9,1.761)
            o.poutre(a+Y*2.826+X*1.248*k,a+Y*3.377+X*1.972*k,.132,CHENE,TRONC)
            o.poutre(a+Z*.199*s+Y*.211+X*k*1.135,a+Z*.199*s+Y*.211+X*k*4.116,.156,TECK[4],TRONC)
            # Panne de coin et liens de la grume.
            b=a+X*k*4.116
            o.fut(b,b+Y*(h+.051),.173,.167,FONCE,TRONC,10)
            for j in (.292,.402,1.063,1.114,2.817,2.87):
                anneau(o,b+Y*j,X,Z,.176,.027,PAILLE,BOIS,10)
        o.bloc(a+Y*2.887,(8.48,.174,.394),FONCE,TRONC)
        voile(o,a+Y*3.428+Z*.197*s,X*s,3.682,1.655,"ffd792" if s==1 else "8db9aa",r)
        for k in range(-4,5):
            u=X*s
            b=a+Z*1.862*s+X*k*.384+Y*2.991
            o.face([b-u*.182,b+u*.182,b+u*.182-Y*.218,b-Y*.304,b-u*.182-Y*.218],
                   GUÉDE if k%2 else "dd9448",ÉTOFFE,vent=.017)
        t=a+Z*.511*s+X*1.399*s+Y*2.337
        o.fut(t,t+Y*.827,.014,.014,FONCE,FER,6)
        o.poutre(t+Y*.817,t+Y*.817-Z*.523*s,.072,CHENE,TRONC)
        lanterne(o,t,X,1.14,"ffdca3",FONCE)
        g.eclairer(t,"ffc583",4.777,1.148,.039)
        b=p+X*s*4.113
        mur_perce(o,c,b,Z,5.981,3.522,.194,
                  [(x*1.186,1.882,1.287,2.89) for x in (-1,1)],"dfba86",BOIS)
        for k in (-1,1):
            q=b+Z*k*1.186
            for side in (-1,1):
                o.bloc(q+Z*.953*side+Y*2.063,(.228,1.682,.128),ENCRE,TRONC)
                o.bloc(q+Y*(2.078+side*.82),(.232,.105,2.036),ACAJOU,TRONC)
            for i in range(3):
                o.bloc(q+Z*.452*(i-1)+Y*2.087,(.177,1.61,.044),CIRE,BOIS)
            c.bloc(q+Y*2.073,(.114,1.59,1.88),FONCE,PLEIN)
        # Rideaux de joncs enroulés au-dessus des persiennes latérales.
        rondin(o,b+X*s*.251+Y*2.826,Z,5.034,.197,PAILLE)
        for j in (-2.093,-1.722,-.227,.211,1.722,2.093):
            anneau(o,b+X*s*.251+Y*2.826+Z*j,X,Y,.211,.024,ENCRE,BOIS,9)
    for k in range(-2,3):
        q=p+X*k*1.852+Y*3.314
        o.poutre(q-Z*3.334,q+Z*3.334,.182,ACAJOU,TRONC)
        for s in (-1,1):
            o.poutre(q+Z*s*2.866-Y*.67,q+Z*s*2.107,.127,CHENE,TRONC)
        if k%2:
            o.fut(q,q-Y*.471,.017,.017,FER_NOIR,FER,6)
            lanterne(o,q-Y*.662,X,1.436,"ffd18c",FONCE)
            g.eclairer(q-Y*.687,"ffdd98",5.773,1.451,.068)
    croupe(o,p+Y*h,X,10.521,8.748,3.514,r,3)
    appui_chaume(c,p+Y*h,X,10.521,8.748,3.514,3)
    etales(g,o,c,p,r)
