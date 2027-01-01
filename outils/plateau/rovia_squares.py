"""Rovia, de la place au parc. Les pépinières, les sols et les étals
partagent des pièces mais pas le dessin des places ni leur histoire.
"""
from fabrique_blender import *
from rovia_palais import *
from rovia_ponts import paves, CENTRE, IVOIRE_PONT
from rovia_pavillon import colonne
from rovia_rues import table, lampes, banc_fleuri, pergola
from rovia_ramees import poterie, arbre, ramee, couleur, HERBES
from rovia_negoces import fardage, etal

CENDRE="9b8b79"
COBALT="38638a"
TURQUOISE="389580"
ROUGE="bf4a38"
TERRE_CUITE="bc7251"
OLIVE="527934"
BLOND="e2bb79"
CLAIR="faf2cf"


def marqueterie(o,p,ray,largeur,nb,clairs,sombre,forme=0):
    """Des tesselles individuelles, lisibles en marchant et en survol."""
    h=.014+.004*(forme%3)
    p=p+Y*h
    for j in range(nb):
        a,b=(j+.008)*tau/nb,(j+.992)*tau/nb
        u,v=radial(a),radial(b)
        w=radial((a+b)*.5)
        ton=clairs[(j+forme)%len(clairs)]
        q=[p+u*ray,p+v*ray,p+v*(ray+largeur),p+u*(ray+largeur)]
        o.face(q if ray else q[1:],ton,GRÈS)
        if forme==0: continue
        a1=p+Y*.006
        debut=a1+u*(ray+.5*largeur)
        fin=a1+v*(ray+.5*largeur)
        sommet=a1+w*(ray+.921*largeur)
        pied=a1+w*(ray+.079*largeur)
        if forme%2==1:
            o.face([debut,sommet,fin,pied],sombre,ÉMAIL)
        else:
            o.face([debut,sommet,pied],sombre,GRÈS)
            o.face([pied,sommet,fin],BLOND,GRÈS)
    for d in ([ray,ray+largeur] if ray else [largeur]):
        anneau(o,p+Y*.009,X,Z,d,.027,CENDRE,GRÈS,nb)


def banc_terre(g,o,c,p,u,w,d,ton,h=.337,sol="496231"):
    v=u.cross(Y)
    axes=(u,Y,v)
    o.bloc(p+Y*h*.471,(w,h*.938,d),ton,BLOC,axes)
    o.bloc(p+Y*(h-.083),(w+.11,.141,d+.11),PIERRES[3],GRÈS,axes)
    o.bloc(p+Y*h,(w-.212,.084,d-.211),sol,MOUSSE,axes)
    c.bloc(p+Y*(h*.5),(w,h,d),ton,PLEIN,axes)
    return p+Y*(h+.034)


def massif(g,o,c,p,a,w,d,k,port=1.,hauteur=.332,arbres=1,variantes=3):
    u=radial(a)
    v=u.cross(Y)
    r=g.r
    q=banc_terre(g,o,c,p,u,w,d,PIERRES[k%6],hauteur)
    for i in range(arbres):
        t=q+u*w*((i+.5)/arbres-.5)
        taille=r.uniform(.913,1.119)*port
        arbre(g,c,t,a+r.uniform(-1.3,1.3),taille,(k+i)%4,r.uniform(.812,1.131))
    n=max(1,int(w/1.49))
    for j in range(n):
        t=q+u*w*((j+.5)/n-.5)
        for s in (-1.,1.):
            f=t+v*(d*.5-.459)*s+u*r.uniform(-.136,.186)
            couleur(g,f,a+pi*(s<0),r,r.uniform(.973,1.437),
                    (k+r.randrange(variantes))%7)
            if (j+k)%3!=0:
                e=r.uniform(.693,1.238)
                g.pose("fougeres","Palmure%d"%((k+j)%3),f-v*.452*s-Y*.041,a+j,(e,e*1.011,e),125)
        for _ in range(6):
            f=t+v*(d*.71*r.uniform(-.5,.5))+u*r.uniform(-.579,.611)
            g.pose("frondes","CanopTapis%d"%r.randrange(4),f-Y*.063,j*1.237,r.uniform(.933,1.773),91)


def frise(o,a,b,w,teinte,centre=IVOIRE):
    u=(b-a).normalized()
    v=u.cross(Y)
    n=ceil((b-a).length/.834)
    for i in range(n):
        q=a.lerp(b,(i+.5)/n)
        e=.489*(b-a).length/n
        pale(o,q+Y*.011,u,v,2.*e,w,teinte if i%2 else centre,GRÈS)
        if i%2==1:
            t=q+Y*.017
            o.face([t-u*e*.869,t-v*w*.417,t+u*e*.869,t+v*w*.417],BLOND,ÉMAIL)


def place(g,o,c):
    r=g.r
    p=CENTRE
    # Une rose des vents sous la porte. Les tracés se prolongent dans
    # les bandes de cabochons jusqu'aux quatre descentes du quai bas.
    for rayon,w,n,cl,ton,f in [(5.91,.488,87,[COBALT,TURQUOISE],BLOND,1),
                     (6.438,.189,101,[CLAIR],BLOND,0),
                     (8.807,.335,87,[CLAIR,BLOND],COBALT,1),
                     (9.187,.798,92,[CENDRE,PIERRES[3]],TURQUOISE,2),
                     (10.01,.227,102,[CLAIR],BLOND,0)]:
        marqueterie(o,p,rayon,w,n,cl,ton,f)
    for i in range(4):
        u=radial(i*pi/2.)
        v=u.cross(Y)
        q=p+u*9.382+v*9.883+Y*.466
        arbre(g,c,q,.55+i*.428,1.881 if i%2 else 1.683,i,.928)
        for j in range(4):
            t=radial(j*1.571)
            couleur(g,q+t*1.024,atan2(t.z,t.x)+pi*.5,r,1.133,(i+j)%6)
        for s in (1.,-1.):
            q=p+v*10.438+u*3.364*s
            frise(o,q,q+v*8.859,.469,COBALT)
            q=p+v*14.589+u*5.237*s
            poterie(g,c,q,i,r,1.569,(i+2)%5)
            poterie(g,c,q+v*.844+u*.247*s,i,r,.852,i)
            q=p+v*16.191+u*11.147*s
            couleur(g,q,i*pi/2.,r,1.246,(i+4)%6)
        # Un jeu de deux jardinières basses ménage la vue du passage entre les baies.
        q=p+u*6.796+v*6.771
        disque(o,q+Y*.119,Y,1.239,.236,"b8b49f",GRÈS,16)
        o.fut(q+Y*.207,q+Y*.772,.832,1.117,JADE,ÉMAIL,17)
        disque(o,q+Y*.807,Y,1.196,.118,LIN,GRÈS,18)
        anneau(o,q+Y*.74,X,Z,1.122,.049,OR,LAITON,18)
        c.fut(q,q+Y*.861,1.171,1.142,LIN,PLEIN,11)
        for j in range(5):
            a=1.257*j
            t=q+radial(a)*.507+Y*.859
            couleur(g,t,a+pi*.5,r,1.346,0 if j%2 else 3)
        g.pose("fougeres","Palmure1",q+Y*.872,i,1.712,162)
        # Encadrement de la verrière. Les plantes pendent depuis des
        # corbeilles au-dessus des piliers et ne cachent pas le cristal.
        if i%2==0:
            s=1 if not i else -1
            q=p+X*3.341*s+Y*6.131
            for signe in (-1.,1.):
                ramee(g,q+Z*.568*signe,pi*(signe<0),r,4,.826,.922)
                for f in [1.73,2.38]:
                    poterie(g,c,p+X*3.56*s+Y*.718+Z*f*signe,f,r,.841,4)


def logis(g,o,c):
    """Quartier des logis. Le vert des cours rejoint l'eau des trois coupes."""
    r=g.r
    p=point(809.,3.,-3156.62)
    for rayon,w,n,tons,ton,forme in [(4.166,.717,61,[PIERRES[0],LIN],COBALT,2),
                       (4.929,.267,74,[TURQUOISE,PIERRES[1]],BLOND,0),
                       (6.179,.413,65,[CENDRE,LIN],TURQUOISE,1),
                       (9.661,.21,78,[TURQUOISE,CLAIR],COBALT,0)]:
        marqueterie(o,p,rayon,w,n,tons,ton,forme)
    for j in range(4):
        a=j*pi*.5
        u=radial(a)
        v=u.cross(Y)
        t=p+v*8.478+u*8.477+Y*.402
        arbre(g,c,t,a,1.864,j%3,1.06)
        t=p+v*13.827+u*12.172
        arbre(g,c,t,a*.26,1.838,(j+2)%4,1.263)
        for s in (-1.,1.):
            q=p+v*8.07+u*4.631*s
            t=q+v*4.584
            massif(g,o,c,q,a+s*.321,3.519,1.864,j+2,1.473,.371,0)
            frise(o,p+v*6.742+u*s*2.489,p+v*16.388+u*s*2.489,.232,COBALT)
            poterie(g,c,t+u*2.392*s,a,r,1.426)
            # Murs végétalisés du jardin clos hors du cloître.
            q=p+v*22.25+u*21.01*s
            massif(g,o,c,q,a,5.447,3.332,j,2.174,.312,1)
        for k in range(9):
            b=p+v*16.368+u*(k-4)*2.784
            ramee(g,b+Y*3.362,pi+a,r,[4,5,4,0,6][(k+j)%5],1.277,.619)


def theatre(g,o,c):
    """Quartier nord-est. Bosquets en éventail et parc de la comédie."""
    r=g.r
    p=point(1271.,3.,-3168.)
    for s in (1.,-1.):
        q=p+X*s*17.67-Z*2.977
        # Pergola en retour alignée sur les coulisses, rideau d'arbres
        # et lancées de fleurs côté public.
        massif(g,o,c,q,pi*.5,17.146,4.611,0 if s==1 else 4,2.836,.538,3)
        massif(g,o,c,p+X*s*7.812-Z*8.121,.0,14.843,4.287,1,2.751,.386,2)
        massif(g,o,c,p+X*s*11.733-Z*16.121,.0,19.234,4.223,3,3.184,.611,2)
        for j in range(3):
            p0=p+X*s*(10.961-2.162*j)+Z*3.735+Y*.648
            couleur(g,p0,.0,r,1.172,4 if j%2 else 2)
        # Lyre de cuivre ajourée, couronne et deux banderoles de toile.
        a=p+X*s*9.435+Z*2.08+Y*.645
        for y,dim,h,t in [(.106,1.327,.219,IVOIRE),(.684,.876,1.04,ROUGE),(1.267,1.157,.143,IVOIRE_PONT)]:
            o.bloc(a+Y*y,(dim,h,dim),t,GRÈS if h<.5 else ÉMAIL)
        c.bloc(a+Y*.627,(1.163,1.29,1.163),LIN)
        b=a+Y*1.503
        anneau(o,b+Y*.799,X,Y,.872,.076,OR,LAITON,28)
        for m in (-1.,1.):
            t=X*m
            o.courbe([b,b+t*.561+Y*.118,b+t*.673+Y*.398,b+t*.371+Y*.892,b+t*.524+Y*1.393,
                      b+t*.714+Y*1.461],[.118,.114,.093,.069,.069,.109],OR,LAITON,9,lisser=True)
        o.poutre(b-X*.576+Y*1.197,b+X*.576+Y*1.197,.084,OR,LAITON)
        for j in range(7):
            a0=b+X*.103*(j-3)
            o.fut(a0+Y*.051,a0+Y*1.178,.016,.018,LIN,GRÈS,5)
        for k in range(4):
            b=p+X*s*(2.43+2.431*k)+Y*7.584-Z*3.647
            ramee(g,b,.0,r,0 if k%2 else 4,1.08,.693)
            if k%2==0:
                poteau=p+X*s*12.169+Y*.619-Z*(3.46-.02*k)
                o.poutre(poteau,poteau+Y*8.86,.132,FONCE,BOIS)
        for k in range(5):
            q=p+radial(.116+k*.292 if s>0 else pi-.116-k*.292)*26.159+Z*3.387
            massif(g,o,c,q,atan2(q.z-p.z,q.x-p.x)+pi*.5,5.971,2.434,5,1.852,.436,1)
            if k<4: lampes(g,c,q+Z*2.186,1.249)
    # Médaillon de mosaïque au milieu du plateau.
    marqueterie(o,p+Y*.641,2.994,.549,55,[COBALT,IVOIRE],TURQUOISE,1)
    rosace(o,p+Y*.676,X,-Z,2.787,BLOND,ÉMAIL,12)
    disque(o,p+Y*.702,Y,.492,.039,JADE,ÉMAIL,23)


def ombrelle(o,c,q,r,teinte,diam=1.829):
    o.fut(q,q+Y*3.153,.069,.061,CHENE,BOIS,9)
    c.fut(q,q+Y*3.146,.078,.073,CHENE,PLEIN,7)
    disque(o,q+Y*.098,Y,.318,.183,PIERRES[0],GRÈS,12)
    disque(o,q+Y*3.23,Y,.071,.213,OR,LAITON,8)
    for i in range(12):
        def pointe(t): return q+radial((i+t)*pi/6.)*diam+Y*(2.639-.042*sin(t*pi))
        col=teinte if i%2 else "fcf4da"
        b=q+Y*3.199
        for j in range(4):
            a=pointe(j/4.)
            z=pointe((j+1)/4.)
            m=b.lerp(a,.437)+Y*.111
            n=b.lerp(z,.437)+Y*.111
            o.face([b,m,n],col,ÉTOFFE)
            o.face([m,a,z,n],col,ÉTOFFE)
            o.face([a,z,z-Y*.213,a-Y*.213],col,ÉTOFFE,vent=.014)
        o.courbe([q+Y*3.147,b.lerp(pointe(.0),.437)+Y*.067,pointe(.0)],.029,FONCE,BOIS,5)


def auberges(g,o,c):
    from rovia_rues import table
    p=point(812.,3.,-2689.)
    r=g.r
    for s in (-1,1):
        for i in range(3):
            q=p+X*(4.48+i*3.27)*s
            for y in (5.616,8.094):
                ramee(g,q+Y*y+Z*.977,.0,r,4 if i==1 else 0,1.083,.69)
        for k in range(2):
            q=p+X*s*(4.381+.71*k)+Z*(1.448+3.606*k)
            poterie(g,c,q,.0,r,1.163 if k else 1.613,2+k)
        q=p+X*s*5.736+Z*8.897
        massif(g,o,c,q,pi*.5,6.219,1.713,4,1.224,.317)
        q=p+X*s*4.06+Z*14.279
        table(g,o,c,q)
        ombrelle(o,c,q+Z*.921,r,ROUGE)
        q=p+X*s*12.881+Z*14.879
        massif(g,o,c,q,.0,8.134,3.396,1,1.714,.379,2)
        q=p+X*s*15.391+Z*2.347
        arbre(g,c,q,.0,1.847,0)
        q=p+X*s*18.184+Z*5.916
        ombrelle(o,c,q+Z*1.167,r,COBALT,1.479)
        for k in (-1,1):
            q=p+X*s*24.13+Z*9.161*k
            massif(g,o,c,q,.0,9.127,3.176,4,1.897,.349,2)
        fardage(g,c,p+X*s*3.493+Z*1.427,.0,5 if s>0 else 0,.78)
        frise(o,p+X*2.279*s,p+X*2.279*s+Z*14.323,.437,TERRE_CUITE)
    q=p+Z*8.42
    marqueterie(o,q,1.743,.288,36,[CENDRE,CLAIR],TURQUOISE,2)
    rosace(o,q+Y*.028,X,-Z,1.572,TURQUOISE,ÉMAIL,9)


def echoppes(g,o,c):
    p=point(1271.,3.,-2689.)
    r=g.r
    # Enfilade des quatre couleurs de stores. Les produits et la table
    # basse débordent par groupes, sans clore les trois allées.
    for i,(dx,dz,k) in enumerate([(-4.937,-15.173,2),(-5.373,-10.387,1),
                           (-4.037,-6.86,3),(-4.891,-2.613,4),
                           (4.363,-16.77,0),(4.892,-11.281,4),(5.132,-6.351,5),
                           (-5.172,10.821,2),(4.746,9.529,3),(-4.811,17.221,5),
                           (5.173,15.224,1),(-5.179,23.173,2),(-19.767,-6.282,4),
                           (-19.733,7.636,2),(15.11,-9.769,5),(-22.371,-16.21,2)]):
        q=p+X*dx+Z*dz
        a=r.uniform(-.581,.573)+(pi*.5 if abs(dx)<7. else .0)
        fardage(g,c,q,a,k,r.uniform(.849,1.224))
        if i%3==0: poterie(g,c,q+Z*1.07,a,r,1.131)
    for s in (-1.,1.):
        q=p+X*5.421*s+Z*3.43
        massif(g,o,c,q,.0,4.169,2.214,0,1.544,.289,1)
        for j in (-1,1):
            q=p+X*s*11.667+Z*j*32.659
            massif(g,o,c,q,.0,17.678,5.477,1,2.382,.42,3)
            q=p+X*31.746*s+Z*10.31*j
            massif(g,o,c,q,pi*.5,11.331,4.127,1,2.387,.364,2)
            poterie(g,c,q+Z*j*6.834,pi*.5,r,1.491)
            q=p+X*s*14.146+Z*j*3.434
            ombrelle(o,c,q,r,["b34d36","32787e"][int(s>0)],2.217)
            table(g,o,c,q+Z*j*1.142)
        frise(o,p+X*s*2.589-Z*32.,p+X*s*2.589+Z*32.,.37,ROUGE)
        for j in range(7):
            q=p+X*s*6.137-Z*(j*1.964+6.334)
            ramee(g,q+Y*2.786,-pi*.5*s,r,r.choice([0,2,6]),.84,.484,122)
        etal(g,c,p+X*s*3.334-Z*25.121,.0,3 if s==1 else 2)
        fardage(g,c,p+X*s*6.19-Z*25.174,.0,1 if s==1 else 4)
    for j in range(6):
        q=p-Z*21.+Z*j*8.441
        marqueterie(o,q,.984,.271,16,[CENDRE,CLAIR],TURQUOISE,2)


def allees(g,o,c,i,j):
    """Distribution autour des quatre rues principales d'un îlot."""
    p=point([809.,963.,1117.,1271.][i],3.,[-3151.,-2997.,-2843.,-2689.][j])
    r=Random(353973+1039*i+78*j)
    nb=i*4+j
    for k in range(4):
        a=k*pi*.5
        u=radial(a)
        v=u.cross(Y)
        if nb==7: continue
        if nb in (0,3,12,15):
            # Les grands sujets restent sur les angles, à l'écart de la
            # scène, de la terrasse des auberges et des étalages.
            q=p+u*31.108+v*28.357
            massif(g,o,c,q,a,8.11,4.379,nb%6,2.116,.44,2)
            q=p+v*39.864-u*8.517
            banc_fleuri(g,c,q,a+pi)
        else:
            q=p+v*23.312+u*16.311
            if (i,j,k) in [(1,1,3),(2,0,1)]: continue
            arbres=1+(nb+k)%2
            massif(g,o,c,q,a,r.uniform(7.21,12.631),4.441,(nb+k)%6,1.922,.324,arbres)
            q=p+v*32.483+u*19.124
            if nb%3==0:
                table(g,o,c,q)
                ombrelle(o,c,q+v*1.026,r,r.choice([ROUGE,TURQUOISE,BLOND]))
            if nb%3==1:
                etal(g,c,q,a+pi,nb%5)
                fardage(g,c,q+u*3.,a+pi,k)
        # Rebord des canaux secondaires. Ne pas obstruer les pieds de pont.
        if (k==0 and j==1) or (k==2 and j==2) or (k==3 and i==1) or (k==1 and i==2): continue
        if j==3 and k==2 and i==1: continue
        limite=[-3079.,-2929.,-2771.,-2612.][j]-p.z if k==0 else p.z-[-3228.,-3069.,-2911.,-2761.][j] if k==2 else (
                p.x-[732.,891.,1049.,1199.][i] if k==1 else [881.,1031.,1189.,1348.][i]-p.x)
        for m in (-1,1):
            q=p+u*r.uniform(17.,34.)*m+v*(limite-2.346)
            if (i,j,k)==(3,2,3) and q.z<-2894.: continue
            if nb in (4,8) and k==2 and abs(q.x-1040.)<58.: continue
            if (i+j+m+k)%3==0:
                bac=banc_terre(g,o,c,q,u,4.931,1.739,IVOIRE_PONT)
                for t in range(3): couleur(g,bac+u*(t-1)*1.574,a,r,1.218,(nb+t)%6)
            else:
                arbre(g,c,q,r.uniform(.0,6.2),r.uniform(1.11,1.73),(k+1)%4)
                poterie(g,c,q+u*1.1,a,r,1.231)
            if (nb+k)%4==0:
                lampes(g,c,q+u*4.276)
                fardage(g,c,q-u*3.222,a,k,r.uniform(.819,1.1))
        if nb%2==1 and k%2==0:
            frise(o,p+v*(limite-4.379)-u*44.,p+v*(limite-4.379)+u*44.,.472,TURQUOISE)


def squares(sortie):
    g=Fabrique("Squares004","rovia",sortie)
    for i in range(4):
        cle="cours_%d"%i
        o=g.lot(cle,"Plantations%d"%i)
        c=g.contact(cle,"Squares%d"%i)
        for j in range(4): allees(g,o,c,i,j)
        if i==0:
            logis(g,o,c)
            auberges(g,o,c)
        if i==1: place(g,o,c)
        if i==3:
            theatre(g,o,c)
            echoppes(g,o,c)
        g.ajouter(cle,o,c)
    g.finir(CENTRE,329.)
