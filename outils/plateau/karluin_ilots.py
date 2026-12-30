"""Les îlots bas de Karluin et les tours au-dessus des anciennes maisons.

Quatre gabarits de murs, trois hauteurs, six types de couronnement et des
devantures posées séparément. Les faces hautes gardent des baies lumineuses
quand on ne distingue plus les ferrures. Les façades fermées ont un seuil
identifiable pour le travail futur sur les intérieurs.
"""
from karluin_rue import *

ZERO=point(0.,0.,0.)
STRUCTURE="insules"
FINITION="croisees"
FACADE="devantures"
L=12.8
E=11.6
H=3.673
PIED=4.36
TEINTES=("887b7b","666678","444c63","766978","756c6b","606781","646078",
         "826862","8c8787","605f6b","675668","97846d","636785","675d65")
TAMBOURS=("ad7843","3f7777","854b37","627977","936254")
# La première valeur indique les baies au-dessus des boutiques.
MAISONS=[(1,0),(2,1),(3,2),(1,3),(3,4),(2,5),(2,3),(1,2),(4,1),(2,0),(3,5),(1,4),(3,0),(2,2)]


def motif(g,b,n):
    return g.lot(b,n,"Atelier"+n,modele=True)


def fermeture(o,p,u,w,h,teinte):
    v=u.cross(Y)
    for s in (-1,1):
        a=p+Y*h*.491+u*(w*.724)*s+v*.083
        t=melange(teinte,1.14 if s==1 else .94)
        o.bloc(a,(w*.354,h*.785,.071),t,BOIS,equerre(u))
        for y in (-.277,.277):
            o.bloc(a+Y*y*h+v*.038,(w*.37,.082,.046),melange(t,.68),BOIS,equerre(u))


def entrelacs(o,d,p,u,w,h,teinte,vitrage,profondeur):
    v=u.cross(Y)
    col=ECRU if profondeur else PONCE
    # Tache d'ombre et baie inscrite. Le cadre devient saillant à l'approche.
    pale(o,p+Y*h*.49+v*.019,u,Y,w+.154,h*1.04,COUPE,GRÈS)
    pale(o,p+Y*h*.46+v*.031,u,Y,w-.061,h*.821,vitrage,LAMPE if vitrage in CHAUDS else VITRE)
    pale(o,p+Y*h*.476+v*.038,u,Y,.071,h*.883,FERS[1],FER)
    pale(o,p+Y*h*.537+v*.038,u,Y,w*.947,.078,FERS[1],FER)
    if profondeur:
        cintre(d,p+Y*(h-.393)+v*.057,u,v,w*.51,.411,.112,.166,col,GRÈS,7)
    for t in [-1,1]:
        a=p+u*(w*.5+.053)*t+v*.052
        d.bloc(a+Y*h*.455,(.112,h*.946,.189),col,GRÈS,equerre(u))
    o.bloc(p+v*.081,(w+.42,.178,.393),col,GRÈS,equerre(u))
    d.bloc(p+v*.073+Y*h*.9,(w+.291,.171,.172),melange(teinte,.651),BOIS,equerre(u))
    for j in [1,3]:
        pale(d,p+Y*h*j*.224+v*.049,u,Y,w*.938,.041,BRONZE,LAITON)


def brisure(o,d,p,u,l,h,teinte,r):
    """Vestige à demi engagé devant l'élévation récente."""
    v=u.cross(Y)
    a=p-u*(l*.22)+v*.34
    m=r.uniform(.634,.961)
    h0=h*m
    o.bloc(a+Y*h0*.5,(1.839,h0,.827),teinte,BLOC,equerre(u))
    for j in range(3):
        q=a+Y*h0*(j+.21)/3
        o.bloc(q,(2.14,.289,1.02),melange(teinte,1.34),GRÈS,equerre(u))
    t=a+Y*h0+v*.141
    cintre(o,t+u*2.293,u,v,1.779,1.93,.832,.913,teinte,n=8,depart=pi*.613,claveaux=True)
    for i in [0,1,2]:
        moellon(d,t+u*(i-1)*.477+Y*.099,.469,.451,.694,u,PIERRE,.116,i)
    lierre(d,t+v*.375,u,v,r,3.682,1.82,brins=3)


def toiture(o,d,c,p,w,e,h,forme,i,r,ton):
    a=p+Y*h
    for v in [Z,-Z,X,-X]:
        u=Y.cross(v)
        l,b=(w,e) if v in [Z,-Z] else (e,w)
        t=a+v*(b*.5-.184)
        if forme in [0,1,3]:
            merlons(o,None,t,u,l,1.372,.448,ton,r=r,pertes=.372 if forme==3 else .052,couvert=False)
        elif forme!=4:
            o.bloc(t+Y*.433,(l,.866,.449),ton,BLOC,equerre(u))
            d.bloc(t+Y*.838,(l,.136,.572),PIERRE,GRÈS,equerre(u))
    c.bloc(a+Y*.146,(w,.292,e),PIERRE,PLEIN)
    if forme==1:
        centre=a-X*1.22+Z*.67
        o.fut(centre,centre+Y*1.967,3.841,3.584,PIERRE,GRÈS,12)
        for j in range(12):
            u=radial(j*tau/12)
            v=u.cross(Y)
            q=centre+v*3.804+Y*1.017
            pale(o,q,u,Y,.556,1.108,r.choice(CHAUDS),LAMPE)
        coupole(o,centre+Y*1.969,3.855,3.097,r.choice(TAMBOURS),12,4,bois=None)
        c.fut(centre,centre+Y*4.991,3.931,.497,PIERRE,PLEIN,10)
    elif forme in [2,3]:
        q=a+X*(2 if forme==2 else -3.1)-Z*1.425
        haut=r.uniform(2.48,4.78)
        bloc(o,c,q+Y*haut*.5,(4.68,haut,5.9),ton,BLOC,coupe=.0)
        o.bloc(q+Y*haut,(5.045,.22,6.34),PONCE,GRÈS)
        for v in (Z,-Z):
            for s in (-1,1):
                baie(o,q+v*2.95+X*s+.998*Y,Y.cross(v),.731,haut-1.42,PIERRE,r.choice(CHAUDS),LAMPE)
        if forme==2: banne(d,q+Y*(haut-.113)+Z*2.981,X,4.537,1.794,.628,r.choice(TISSUS),7)
        else:
            for j in range(8):
                moellon(o,a+X*r.uniform(-2.2,3.97)+Z*r.uniform(-3.2,3.98),
                        1.63,r.uniform(.314,1.041),1.066,radial(j*.71),PONCE,.125)
    elif forme==4:
        # Chapiteau de toile sur une tour étêtée. Les sangles font les arêtes.
        rayon=min(w,e)*.598
        t=ECRU
        col=r.choice(TISSUS)
        for k in range(16):
            u,v=[radial(tau*(k+j)/16) for j in (0,1)]
            b=a+Y*4.29
            t0=a+Y*1.414
            q0,q1=a+u*rayon,a+v*rayon
            s0,s1=t0+u*(rayon*.53),t0+v*(rayon*.53)
            o.face([q0,s0,s1,q1],t if k%2 else col,ÉTOFFE)
            o.face([s0,b,s1],t if k%2 else col,ÉTOFFE)
            if k%2==0:
                d.poutre(q0,s0,.069,CHENE,BOIS)
                d.poutre(s0,b,.069,CHENE,BOIS)
        c.fut(a,a+Y*4.261,rayon,.041,PIERRE,PLEIN,12)
    elif forme==5:
        for i in range(2):
            q=a+X*(i*2.7-1.32)
            bloc(o,c,q+Y*1.432,(1.46,2.973,2.076),ton,BLOC,coupe=.0)
            o.fut(q+Y*2.431,q+Y*4.17,1.29,.715,ROUILLE,TUILE,8)
            couronne(o,q+Y*4.12,.921,.242,BRONZE,FER,8)
    if forme in [0,2,5]:
        q=a-X*4.16-Z*3.391
        b=q+Y*r.uniform(4.99,7.37)
        o.poutre(q,b,.147,FOYER,BOIS)
        o.poutre(b-X*.083,b+X*2.516,.093,CHENE,BOIS)
        for j in range(6):
            l,k=j/6,(j+1)/6
            def pli(t):
                return b+X*(t*2.51)+Z*.196*sin(t*9.161)-Y*t*.579
            o.face([pli(l),pli(l)-Y*(1.64-l*.81),pli(k)-Y*(1.64-k*.81),pli(k)],TISSUS[i%len(TISSUS)],ÉTOFFE)


def maison(g,i,nb,forme):
    o=motif(g,STRUCTURE,"Insule%02d"%i)
    c=g.contact(STRUCTURE,o.nom)
    d=motif(g,FINITION,"Chambranles%02d"%i)
    r=Random(51984+i*149)
    haut=PIED+H*nb
    ton=TEINTES[i]
    fond=r.choice(["685b5a","585869","695963","685f68","525467"])
    clair=r.choice([QUARTZ_LOCAL,PONCE,PÂLE,"b99778"])
    volet=r.choice(TISSUS)
    p=ZERO
    bloc(o,c,p+Y*(PIED*.5-.532),(L,PIED+1.064,E),fond,BLOC,coupe=.0)
    bloc(o,c,p+Y*(PIED+H*nb*.5),(L,H*nb,E),ton,CHAUX if i%3==0 else BLOC,coupe=.0)
    for h,e,s,t in [(.161,.417,.33,SOMBRE),(.427,.151,.397,PIERRE),(PIED-.19,.28,.414,SOMBRE),
                    (PIED,.133,.546,clair),(haut-.12,.322,.41,SOMBRE),(haut+.09,.161,.647,clair)]:
        o.bloc(p+Y*h,(L+s,e,E+s),t,GRÈS)
    for k in range(1,nb):
        o.bloc(p+Y*(PIED+H*k),(L+.189,.172,E+.189),melange(clair,.82),GRÈS)
    for j,v in enumerate([Z,X,-Z,-X]):
        u=Y.cross(v)
        l,e=(L,E) if j%2==0 else (E,L)
        q=p+v*e*.5
        a=r.choice([2,3,3,3,4])
        pas=(l-1.144)/a
        for s in (-1,1):
            t=q+u*s*(l*.5-.436)+v*.102
            o.bloc(t+Y*haut*.5,(.932,haut,.436),melange(fond,.687),BLOC,equerre(u))
            for k in range(4):
                t0=t+Y*(k*.994+.606)
                d.bloc(t0,(1.181,.952,.546),melange(fond,1.31 if k%2 else 1.064),GRÈS,equerre(u))
            if i%3==1:
                d.bloc(t+Y*(haut-.547),(.51,.667,.683),PONCE,GRÈS,equerre(u))
        # Au centre du côté sud, le linteau reste libre pour la devanture.
        if j==0:
            pale(o,q+Y*1.387+v*.061,u,Y,2.238,2.774,COUPE,BOIS)
        for t in (([-3.49,3.49] if j==0 else [-3.187,.0,3.187])):
            a0=q+u*t+Y*1.181
            eclat=r.choice(CHAUDS if r.random()<.573 else VERRES)
            if j==0 and i%2==0:
                for s in (-1,1):
                    entrelacs(o,d,a0+u*.631*s,u,.946,2.01,ton,eclat,True)
            else:
                entrelacs(o,d,a0,u,1.374,1.942,ton,eclat,True)
                if (i+j)%3: fermeture(d,a0,u,1.367,1.961,volet)
        for k in range(nb):
            y=PIED+.725+H*k
            for b in range(a):
                q0=q+Y*y+u*(b-(a-1)*.5)*pas
                eclat=r.choice(CHAUDS if r.random()<.54 else VERRES)
                largeur=min(1.462,pas*.493)
                if (i+j+k)%3==0:
                    baie(o,q0,u,largeur,2.215,clair,eclat,LAMPE if eclat in CHAUDS else VITRE,0.,5)
                    d.bloc(q0,(largeur+.528,.144,.358),clair,GRÈS,equerre(u))
                else: entrelacs(o,d,q0,u,largeur,2.133,ton,eclat,False)
                if (i+j+b+k)%4==0: fermeture(d,q0,u,largeur,2.09,volet)
            if i%3==0:
                for b in range(1,a):
                    t=q+u*(b-a*.5)*pas+Y*(y-.66)
                    d.bloc(t+Y*H*.5,(.163,H,.239),FONCE,BOIS,equerre(u))
                    d.poutre(t,t+Y*.874+u*.822,.127,FONCE,BOIS)
            if j==0 and k==0 and forme in [2,3,4]:
                t=q+Y*.0+v*.867+Y*(y-1.)
                o.bloc(t,(6.94,.286,1.833),CHATAIGNE,BOIS,equerre(u))
                rambarde(d,None,t+v*.789+Y*.14,u,6.767,.985,.086,volet,FER,CHATAIGNE)
                for s in [-1,1]:
                    rambarde(d,None,t+u*s*3.294+Y*.14,v,1.58,.98,.076,volet,FER,CHATAIGNE)
                    d.poutre(t+u*s*2.7+v*.52,t+u*s*2.7-v*1.04-Y*.85,.215,FONCE,BOIS)
        if j==(i+1)%3+1 and i%3!=1:
            brisure(o,d,q,u,l,haut,fond,r)
            c.bloc(q-u*l*.22+v*.336+Y*haut*.327,(1.889,haut*.763,.846),PIERRE,PLEIN,equerre(u))
        if (j==0 and i%2==0) or (j==(i+2)%4 and i not in (0,4)):
            lierre(d,q+u*(l*.5-.71)+v*.338+Y*(PIED+.242),u,v,r,3.661,1.236,brins=3)
    toiture(o,d,c,p,L,E,haut,forme,i,r,ton)
    g.ajouter(STRUCTURE,o,c)
    g.ajouter(FINITION,d)


QUARTZ_LOCAL="bfb19c"


def boutique(g,i):
    o=motif(g,FACADE,"Officine%02d"%i)
    r=Random(99481+i)
    couleur=TISSUS[i%len(TISSUS)]
    autre=r.choice(TAMBOURS)
    u,v=X,Z
    p=ZERO
    porte=r.choice([FOYER,"753d39","466866","4e4143","4b5360","604437"])
    vantail(o,p+v*.107,u,2.091,2.72,porte,OR,12,i%3!=0)
    cintre(o,p+v*.146+Y*2.716,u,v,1.068,.829,.261,.487,PONCE,GRÈS,11,claveaux=True,cle=.08)
    for j in range(10):
        a,b=[pi*(j+x)/10 for x in (0,1)]
        def cle(t): return u*1.08*cos(t)+Y*.862*sin(t)
        t=p+v*.087+Y*2.684
        o.face([t,t+cle(a),t+cle(b)],r.choice(CHAUDS[:3]),LAMPE)
        if j%2==0: o.poutre(t+v*.031,t+cle(a)+v*.031,.048,FERRON,FER)
    for s in (-1,1):
        a=p+u*s*1.216+v*.129
        for j in range(6):
            assise(o,a+Y*(.226+.45*j),(.331 if j%2 else .426,.437,.509),
                   melange(PONCE,.961+.165*sin(j*1.691)),GRÈS,u,.025)
        assise(o,a+Y*2.69,(.487,.177,.604),PIERRE,GRÈS)
        if s==1 or i%3:
            lumiere_mur(o,p+u*s*1.647+Y*2.195,u,.887,r.choice(CHAUDS))
    if i%4!=3: enseigne(o,p+u*2.195+Y*3.804,u,couleur,i)
    if i%3==0:
        banne(o,p+Y*3.791-v*.031,u,4.611,1.966,.674,couleur,9)
    elif i%3==1:
        banne(o,p+Y*3.519-u*3.624,u,3.53,1.979,.473,couleur,7)
        jardiniere(o,p+u*3.49+Y*1.048+v*.093,u,r)
    else:
        for s in (-1,1):
            t=p+u*3.48*s
            if s==1 or i%2:
                jardiniere(o,t+Y*1.036+v*.087,u,r)
            else:
                flamme(o,t+Y*3.842+u*.974+v*.533,u,v,.882,2.384,couleur,OR,.084)
                o.poutre(t+Y*3.842+u*1.306,t+Y*3.842+u*1.306+v*.531,.068,FERRON,FER)
    if i in (0,3,5,8,11):
        q=p+X*4.783+Z*.471
        pot(o,q,.358,.624,autre,True)
        gerbe(o,q+Y*.617,r,1.39)
    g.ajouter(FACADE,o)


def kiosque(g,i):
    o=motif(g,STRUCTURE,"Loge%02d"%i)
    c=g.contact(STRUCTURE,o.nom)
    d=motif(g,FINITION,"Dessous%02d"%i)
    r=g.r
    teinte=TISSUS[(2*i+1)%len(TISSUS)]
    for j in range(8):
        v=radial(tau*(j+.5)/8)
        u=Y.cross(v)
        q=v*4.137
        # Le sol en place porte déjà le promeneur sous les huit colonnes.
        colonne(o,c,q,.346,4.478,PIERRE,n=9)
        a=q+Y*4.448
        b=radial(tau*(j+1.5)/8)*4.137+Y*4.448
        t=a.lerp(b,.5)
        o.poutre(a,b,.297,FONCE,BOIS)
        for h in [4.625,4.78]:
            o.poutre(a+Y*(h-4.45),b+Y*(h-4.45),.093,BRONZE,GRAVURE)
        if j%2==0:
            s=t-Y*.125
            d.poutre(s,s-Y*.516,.044,FERRON,FER)
            lanterne(d,s-Y*.776,u,1.131)
            lierre(d,a+v*.439,u,v,r,1.172,.811,brins=2)
        else:
            d.poutre(a-Y*.821,t,.138,CHENE,BOIS)
            d.poutre(b-Y*.821,t,.138,CHENE,BOIS)
        for k in range(4):
            q0,q1=[radial(tau*(j+.5+(k+z)/4)/8) for z in (0,1)]
            a0,b0=q0*5.04+Y*4.384,q1*5.04+Y*4.384
            a1,b1=q0*2.35+Y*5.386,q1*2.35+Y*5.386
            col=teinte if j%2 else ECRU
            o.face([a0,a1,b1,b0],col,ÉTOFFE)
            o.face([a1,Y*7.28,b1],col,ÉTOFFE)
            d.face([a0,a0-Y*.287,b0-Y*.285,b0],col,ÉTOFFE)
            if k==0:
                d.poutre(a0,a1,.078,CHENE,BOIS)
                d.poutre(a1,Y*7.28,.074,CHENE,BOIS)
    o.fut(Y*6.985,Y*8.057,.178,.035,OR,LAITON,8)
    c.fut(Y*4.442,Y*7.16,4.81,.107,PIERRE,PLEIN,10)
    if i==0:
        for j in range(4):
            t=radial(tau*j/4)
            banc=-t*3.149
            u=t.cross(Y)
            bloc(d,c,banc+Y*.412,(3.59,.204,.54),CHENE,BOIS,u)
            for s in (-1,1):
                d.bloc(banc+u*1.381*s+Y*.16,(.198,.33,.449),FONCE,BOIS,equerre(u))
    else:
        for j in range(5):
            q=radial(j*1.72)*(1.13+j*.23)
            baril(d,q,1.04,.42)
            c.fut(q,q+Y, .417,.417,PIERRE,PLEIN,8)
    g.ajouter(STRUCTURE,o,c)
    g.ajouter(FINITION,d)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    for i,(nb,forme) in enumerate(MAISONS): maison(g,i,nb,forme)
    for i in range(12): boutique(g,i)
    for i in range(2): kiosque(g,i)
    plan=lecture(racine).plan
    realisees=0
    loges=0
    for i,(typ,x,z,w,e,angle) in enumerate(plan["batiments"]):
        if not (260<x<1012 and 3358<z<4102): continue
        p=point(x,19.,z)
        r=Random(549268+i*131)
        if typ=="kiosque":
            k=loges%2
            g.pose(STRUCTURE,"Loge%02d"%k,p,angle)
            g.pose(FINITION,"Dessous%02d"%k,p,angle,distance=163)
            g.eclairer(p+Y*3.693,CHAUDS[k],7.361,1.19)
            loges+=1
        if typ!="toit": continue
        # La bouche du grand escalier et les deux ruines basses devant
        # l'auberge ont leur propre volume et leur propre contour au sol.
        if (x,z) in [(562.66,3396.72),(306.72,3807.34),(288.91,3789.53)]: continue
        # Retourner les baies vers la rue la plus proche sur cet axe.
        a=angle
        v=radial(a+pi*.5)
        if (z-3730.-round((z-3730.)/45.625)*45.625)*v.z+(x-640.-round((x-640.)/45.625)*45.625)*v.x>0:
            a+=pi
            v=-v
        h=r.uniform(.944,1.142)
        forme=r.randrange(len(MAISONS))
        if forme in [2,3,7,10] and x>811.: forme=r.choice([1,4,8,11,12])
        if forme in [4,8,12] and abs(z-3800.)<44. and x<390.: forme=r.choice([0,5])
        taille=(w/L,h,e/E)
        g.pose(STRUCTURE,"Insule%02d"%forme,p,a,taille)
        g.pose(FINITION,"Chambranles%02d"%forme,p,a,taille,156)
        f=p+v*e*.5
        cle=r.randrange(12)
        g.pose(FACADE,"Officine%02d"%cle,f,a,taille,131)
        if r.random()<.573:
            g.eclairer(f+v*.634+Y*2.248*h+radial(a)*1.59*w/L,r.choice(CHAUDS),5.14,.91,.021)
        realisees+=1
    assert (realisees,loges)==(407,9)
    g.finir(ZERO,24.,appuis=[STRUCTURE])
