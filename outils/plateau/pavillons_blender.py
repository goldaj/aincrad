"""Décors originaux des trois jardins. Volumes locaux aux terrasses."""
from math import cos, sin, tau, pi
from random import Random

from mathutils import Vector as V

from ensembles_blender import anneau, radial, limbe
from maillage import (X,Y,Z,melange,LAITON,PLEIN,GRÈS,BOIS,
                      LIMBE,CUIVRE,FRUIT,ÉMAIL,ÉTOFFE,LAMPE)

OR,VERT,IVOIRE,JADE,CIEL="e6b461","45867d","eee0c2","28656c","9bc5cd"
OMBRÉ,PIERRE,NOYER="304854","b09d7c","703d2d"


def opale(o,debut):
    # Le verre des fermetures et des pendeloques luit sans flamme.
    for j in range(debut,len(o.uv2)):
        if o.uv2[j][0]==LAMPE:
            o.uv2[j]=(LAMPE,1.-14.)


def lancettes(o,p,h,b,teinte,n):
    """Les reflets sont pris entre des meneaux de cuivre, au nu du cône."""
    chaud=teinte=="b9774e"
    couleurs=("b97647","8d4836","ce9164") if chaud else ("5ea59d","277887","5185a6")
    # Bandeaux à l'aplomb du sommet des vitraux et de leurs appuis.
    for y0,y1,r0,r1,ton,m in [(.313,.326,.943,.982,PIERRE,GRÈS),
            (.326,.348,.982,.921,IVOIRE,GRÈS),(.348,.353,.93,.933,OR,LAITON),
            (.605,.616,.884,.896,VERT,CUIVRE),(.616,.643,.878,.984,PIERRE,GRÈS),
            (.643,.65,.996,.973,OR,LAITON)]:
        o.fut(p+Y*y0*h,p+Y*y1*h,b*r0,b*r1,ton,m,n)
    for i in range(n):
        angle=i*tau/n+pi/n
        d=radial(angle)
        u=Y.cross(d)
        def plan(x,y,avance=0.):
            r=(.91-.07*(y-.31)/.36)*cos(pi/n)*b
            return p+Y*(y*h)+d*(r+avance)+u*x*b
        l=.142
        bas=.369
        sommet=.532
        voute=[(-l,bas),(-l,sommet),(-l*.79,sommet+.024),(-l*.42,sommet+.035),
               (0.,sommet+.049),(l*.42,sommet+.035),(l*.79,sommet+.024),(l,sommet),(l,bas)]
        o.face([plan(x,y,.021) for x,y in voute],OMBRÉ,PLEIN)
        o.courbe([plan(x,y,.036) for x,y in voute],.036*b,PIERRE,GRÈS,5)
        ton=couleurs[i%3]
        for s in (-1,1):
            o.face([plan(.017*s,bas+.021,.026),plan(.017*s,sommet+.017,.026),
                    plan(.086*s,sommet,.026),plan(.09*s,bas+.02,.026)],ton,ÉMAIL)
        o.fut(plan(0,bas,.039),plan(0,sommet+.037,.039),b*.017,b*.015,OR,LAITON,5)
        for y in (.437,.514):
            o.fut(plan(-.147,y,.047),plan(.147,y,.047),.013,.013,OR,LAITON,5)
        o.bloc(plan(0.,bas,.061),(.368*b,.079,.212),IVOIRE,GRÈS,(u,Y,d))
        o.boule(plan(0.,sommet+.021,.058),(.083*b,.086*b,.083*b),CIEL if not chaud else OR,LAMPE,6,3)
        # Attaches des retombées de toiture, volontairement différentes des meneaux.
        q=radial(tau*i/n)
        o.fut(p+q*b*.86+Y*h*.615,p+q*b*1.14+Y*h*.694,.097,.143,teinte,CUIVRE,6)


def intrados(o,centre,fin):
    """Douze travées de la rotonde, clefs de pierre, nervures et couronne."""
    n=48 if fin else 24
    for rayon,haut,ep,c,m in [
            (8.814,7.387,.126,VERT,CUIVRE),(7.932,7.759,.168,OR,LAITON),
            (5.583,7.761,.099,IVOIRE,GRÈS),(5.313,7.748,.073,OR,LAITON),
            (2.751,7.433,.148,JADE,CUIVRE),(2.182,7.052,.102,OR,LAITON)]:
        anneau(o,centre+Y*haut,X,Z,rayon,ep,c,m,n)
    o.fut(centre+Y*7.319,centre+Y*7.929,2.673,3.187,VERT,CUIVRE,n)
    o.fut(centre+Y*6.811,centre+Y*7.35,1.032,2.717,PIERRE,GRÈS,n)
    o.fut(centre+Y*6.673,centre+Y*6.943,.99,1.321,OR,LAITON,n)
    o.boule(centre+Y*6.755,(.944,.44,.944),"bde5dd",LAMPE,16,6)
    # La suspension centrale et ses 12 bras laissent 4,25 m sous le point bas.
    o.fut(centre+Y*4.716,centre+Y*6.46,.079,.119,VERT,CUIVRE,9)
    for h,r,e,c,m in ((6.28,.157,.081,OR,LAITON),(5.579,1.89,.068,JADE,CUIVRE),
                      (5.27,1.968,.061,OR,LAITON),(5.23,.336,.107,OR,LAITON)):
        anneau(o,centre+Y*h,X,Z,r,e,c,m,n)
    o.boule(centre+Y*4.859,(.496,.593,.496),"88bdcb",LAMPE,12,6)
    for j in range(12):
        a=tau*j/12.
        d=radial(a)
        u=radial(a+pi/2)
        q=centre+d*(9.16*cos(pi/12))
        def point(x,y,b=0.):
            return q+u*x+Y*y+d*b
        for sign in (-1,1):
            # Penne tronquée du chapiteau et courbe aplatie de la baie.
            profil=[point(sign*x,y) for x,y in
                    ((2.373,5.91),(1.98,6.18),(1.689,6.617),(1.226,6.954),(.627,7.119),(.0,7.163))]
            o.courbe(profil,[.216,.177,.169,.142,.133,.127],IVOIRE,GRÈS,7)
            if fin:
                o.courbe([v+Y*.151+d*.084 for v in profil],.042,OR,LAITON,5)
                for k in (1,2,3):
                    v=profil[k]
                    o.fut(v+Y*.086,v+Y*(7.442-v.y),.062,.084,VERT,CUIVRE,6)
        o.bloc(point(0.,7.294),(.456,.601,.542),PIERRE,GRÈS,(u,Y,d))
        o.boule(point(0.,7.29,.31),(.117,.173,.117),CIEL,LAMPE,7,4)
        o.courbe([centre+d*r+Y*y for r,y in ((1.893,7.19),(2.941,7.448),(5.583,7.74),
                                             (7.936,7.767),(8.941,7.381))],
                 [.116,.12,.099,.156,.223],VERT,CUIVRE,6)
        bras=[centre+d*r+Y*y for r,y in ((0.,5.362),(.634,5.344),(1.182,5.527),
                                         (1.872,5.693),(1.966,5.171),(1.973,5.032))]
        o.courbe(bras,.047,OR,LAITON,6)
        o.boule(bras[-1]-Y*.19,(.097,.237,.097),IVOIRE,LAMPE,7,4)
        if fin:
            # Deux croissants d'émail sur chaque caisson du plafond.
            for s in (-1,1):
                nervure=[]
                for k in range(11):
                    f=k*.1
                    rayon=2.84+4.96*f
                    v=centre+radial(a+pi/12+s*.164*sin(pi*f))*rayon
                    nervure.append(v+Y*(7.75-.32*(1.-f)**2))
                o.courbe(nervure,.049,OR,LAITON,5)
            angle=a+pi/12
            col=centre+radial(angle)*9.16
            for y,e,r,c,m in ((.727,.087,.532,IVOIRE,GRÈS),(1.32,.058,.573,JADE,CUIVRE),
                              (1.671,.149,.534,IVOIRE,GRÈS),(5.713,.122,.49,IVOIRE,GRÈS),
                              (6.326,.096,.492,VERT,CUIVRE),(6.592,.20,.516,IVOIRE,GRÈS)):
                o.fut(col+Y*y,col+Y*(y+e),r,r,c,m,12)
            for i in range(8):
                face=radial(angle+i*tau/8)
                o.fut(col+Y*1.76+face*.476,col+Y*5.744+face*.412,.037,.026,PIERRE,GRÈS,6)
            # Panneaux extérieurs de la corniche, le cuivre reste visible entre les décors.
            v=centre+d*10.692+Y*8.179
            o.boule(v,(.339,.331,.339),OR,LAITON,9,6)
            o.boule(v+d*.193,(.197,.228,.197),CIEL,LAMPE,9,4)


def feuillage(o,r,p,v,longueur,fin):
    """Un pétiole, deux épaules et une nervure pliée sur l'axe du limbe."""
    u=Y.cross(v)
    if u.length_squared<.001:
        u=X.copy()
    u.normalize()
    v=v.normalized()
    t=v.cross(u).normalized()
    u=(u+t*r.uniform(-.581,.522)).normalized()
    t=v.cross(u).normalized()
    c=r.choice(("73a24a","4d853f","6e8f36","7d9d41","457345","8ea741"))
    couleurs=[melange(c,k) for k in (.53,.736,.857,1.123,1.219)]
    fixe=p+v*longueur*.173
    coeurs=fixe+v*longueur*.349
    pointe=p+v*longueur-Y*longueur*.21
    if not fin:
        o.face([p,coeurs+u*longueur*.414,pointe,coeurs-u*longueur*.414],c,LIMBE,
               [(.5,.0),(1.,.452),(.5,1.),(.0,.452)],vent=13.)
        return
    # Les deux bords sont parcourus en sens opposés afin de fermer le limbe.
    contour=[p]
    uv=[(.5,0.)]
    tons=[couleurs[0]]
    for s in (-1,1):
        a=fixe+(u*.351*s+t*.147-v*.029)*longueur
        b=coeurs+(u*.441*s+t*.084)*longueur
        q=coeurs+(v*.178+u*.247*s+t*.089-Y*.076)*longueur
        rives=[(a,.244,.453,1),(b,.471,.5,2),(q,.769,.241,3)]
        for pt, rang, abscisse, index in rives[::-s]:
            contour.append(pt)
            uv.append((.5+abscisse*s,rang))
            tons.append(couleurs[index])
        if s<0:
            contour.append(pointe)
            uv.append((.5,1.))
            tons.append(couleurs[4])
    limbe(o,contour,c,coeur=coeurs,uv=uv,nervure=(.5,.51),tons=tons)


def grappes(o,r,p,fin,mure):
    """Le dernier fruit ferme l'axe du pédoncule. Échelle des grappes de table."""
    bas=p+V((r.uniform(-.111,.131),-r.uniform(.234,.542),r.uniform(-.153,.14)))
    ton=r.choice(("70517b","584067","866491")) if mure else r.choice(("a7ac47","a3b95b","7c9a41"))
    taille=r.uniform(.69,1.25)
    descente=bas-Y*.323*taille
    o.courbe([p,bas,descente],[.027,.023,.009],"526336",BOIS,5)
    if not fin:
        o.boule((bas+descente)*.5,(.126,.238,.126),ton,FRUIT,5,4)
        return
    for i,(nb,rayon) in enumerate(((6,.103),(5,.087),(4,.064),(3,.047),(1,.006))):
        for j in range(nb):
            a=2.4*i+tau*j/nb
            q=bas+radial(a)*rayon*taille-Y*taille*(.073*i+r.uniform(-.013,.018))
            w=taille*r.uniform(.047,.063)
            o.boule(q,(w,w*1.173,w),melange(ton,r.uniform(.81,1.44)),FRUIT,6,4)
    for s in (-1,1):
        feuille=Z*s+X*r.uniform(-.56,.84)+Y*r.uniform(-.511,.56)
        feuillage(o,r,p.lerp(bas,r.uniform(.31,.77)),feuille,.336*taille,fin)


def treille(o,k,fin):
    r=Random(17045+k)
    rameau=Random(85015+k)
    for j in range(5):
        # Courbe secondaire indépendante des feuilles. Les retombées
        # conservent les mêmes attaches en passant d'une définition à l'autre.
        p=X*k*10.+Z*(j-2)*5.3
        if j!=2:
            q=p-X*k*1.47
            for y in (.644,.863):
                o.bloc(q+X*(k*.391)+Y*y,(.115,.184,2.281),NOYER,BOIS)
            for s in (-1,1):
                u=q+Z*s*.971
                o.bloc(u+X*(k*.36)+Y*.731,(.134,.756,.103),NOYER,BOIS)
                if fin:
                    o.fut(u+Y*.53-X*k*.3,u+Y*.792-X*k*.3,.039,.037,VERT,CUIVRE,6)
                    o.poutre(u+Y*.784-X*k*.37,u+Y*.824+X*k*.4,.089,OR,LAITON)
            if fin:
                for s in (-1,0,1):
                    o.bloc(q-X*(s*.266*k)+Y*.596,(.246,.041,2.316),"af7352",BOIS)
        for h,ep,w,teinte,mat in [
                (.654,.154,1.16,PIERRE,GRÈS),(.754,.082,.86,JADE,CUIVRE),(.893,.112,.689,OR,LAITON),
                (2.99,.209,.678,NOYER,BOIS),(3.119,.061,.699,OR,LAITON),(4.031,.221,.785,JADE,CUIVRE)]:
            o.bloc(p+Y*h,(w,ep,w),teinte,mat)
        cur=[]
        for i in range(17):
            t=i/16
            angle=k*(1.181*tau*t+.776*j)
            cur.append(p+radial(angle)*(.393+.097*sin(pi*t*3))+Y*(.72+3.717*t))
        o.courbe(cur,[.084-.042*i/16 for i in range(17)],"614131",BOIS,7)
        if fin:
            for i in range(1,16):
                depart=cur[i]
                angle=k*(1.181*tau*i/16+.776*j+r.uniform(-.99,.99))
                cible=depart+radial(angle)*r.uniform(.174,.43)+Y*r.uniform(-.127,.29)
                o.fut(depart,cible,.017,.007,"6e733b",BOIS,4)
                for b in (-.88,.0,.76):
                    feuillage(o,r,cible,radial(angle+b)+Y*r.uniform(-.813,.676),r.uniform(.201,.38),fin)
    # Pousses issues de la cepée de chaque poteau. Les espaces de ciel
    # entre les feuilles laissent passer la lumière au travers de la toile.
    for j in range(4):
        for branche in range(3):
            cap=(j-2)*5.3
            a=rameau.uniform(.41,.78)
            offset=(branche-1)*.477
            coude=rameau.uniform(.142,.472)
            axe=[]
            for i in range(13):
                t=i/12.
                x=10.+.276+sin(pi*t)*(offset+coude*sin((2*t+j)*pi))
                y=4.486+sin(pi*t)*(.261+a*cos((2*t+.309*branche)*pi))
                axe.append(X*(x*k)+Y*y+Z*(cap+5.3*t))
            o.courbe(axe,[.072-.034*i/12 for i in range(13)],"62452d",BOIS,6)
            for i in range(1,12):
                g=axe[i]
                av=rameau.uniform(-.216,.223) if branche==1 else offset-.071
                v=V((k*av,rameau.uniform(-.381,.41),rameau.uniform(-.235,.19)))
                pointe=g+v
                o.fut(g,pointe,.031,.016,"60703b",BOIS,5)
                for l in range(7 if fin else 3):
                    a=l*2.39+.151*i
                    direction=radial(a)+v*1.182+Y*r.uniform(-1.102,.873)
                    feuillage(o,r,pointe,direction,r.uniform(.361,.716)*(1. if fin else 1.34),fin)
                if branche!=1 and (i+2*branche+j)%4==2:
                    grappes(o,r,pointe,fin,(k+j)%3!=0)
            if branche!=1:
                depart=axe[5 if branche==0 else 8]
                courbe=[]
                for l in range(10):
                    f=l/9.
                    courbe.append(depart+V(((branche-1)*k*.432*sin(pi*f),-.931*f,.146*sin(3*pi*f))))
                o.courbe(courbe,[.023-.019*l/9 for l in range(10)],"6b7541",BOIS,5)
                for x in range(1,10):
                    feuillage(o,r,courbe[x],V((k*(branche-1)*.616,r.uniform(-.855,.09),(-1)**x)),
                              r.uniform(.208,.42)*(1.-x*.027),fin)


def pendants(o,fin):
    """Contrefiches de pignon et garniture tissée sous les deux rives du toit."""
    for k in (-1,1):
        axe=Z*k*10.603
        o.bloc(axe+Y*4.631,(20.69,.314,.288),NOYER,BOIS)
        o.poutre(axe+Y*4.591,axe+Y*7.133,.263,NOYER,BOIS)
        for j in range(-9,10):
            x=j*1.031
            h=6.991-abs(x)*.204
            q=axe+X*x
            if j%2==0:
                o.poutre(q+Y*4.713,q+Y*h,.119,VERT,BOIS)
            if not fin:
                continue
            o.bloc(q+Y*4.491,(.49,.117,.326),OR,LAITON)
            w=.283
            a=q+Z*k*.046+Y*4.483
            teinte="418477" if j%2==0 else "be7750"
            b=a-Y*(.477 if j%2 else .681)
            c=b-Y*.171
            o.face([a-X*w,b-X*w,c,b+X*w,a+X*w],teinte,ÉTOFFE,
                   [(.0,.0),(.0,.813),(.5,1.),(1.,.813),(1.,.0)],vent=[0.,.082,.141,.082,0.])
            if j%2==0:
                u=axe+X*x+Y*(4.833+(h-4.833)*.491)+Z*k*.14
                o.boule(u,(.142,.177,.142),IVOIRE,LAMPE,8,4)
        for s in (-1,1):
            o.poutre(axe+X*s*.14+Y*6.625,axe+X*s*4.9+Y*4.721,.151,NOYER,BOIS)
        v=axe+Y*5.859+Z*k*.276
        anneau(o,v,X,Y,.647,.095,OR,LAITON,24)
        o.boule(v,(.34,.34,.34),JADE,CUIVRE,9,5)


def gradins_orbite(o,fin):
    """Socle gradué, repères inclinés et quatre roses au pied de la sphère."""
    n=48 if fin else 24
    for y,r,e,ton,m in [(.367,4.718,.108,JADE,CUIVRE),(.514,4.579,.059,IVOIRE,GRÈS),
                         (1.13,4.123,.067,OR,LAITON),(1.408,4.26,.051,OR,LAITON),
                         (1.65,3.713,.115,VERT,CUIVRE),(2.419,1.81,.156,JADE,CUIVRE),
                         (2.96,1.367,.084,OR,LAITON)]:
        anneau(o,Y*y,X,Z,r,e,ton,m,n)
    for i in range(24):
        a=tau*(i+.5)/24.
        d=radial(a)
        u=Y.cross(d)
        o.fut(d*3.745+Y*1.632,d*1.808+Y*2.424,.087,.064,IVOIRE,GRÈS,5)
        if fin:
            v=d*4.381+Y*.809
            axe=(Y-d*.862).normalized()
            avant=(d+Y*.862).normalized()
            o.courbe([v+u*.247,v+axe*.32,v-u*.247,v-axe*.32,v+u*.247],.028,OR,LAITON,6)
            o.boule(v+avant*.026,(.096,.096,.096),CIEL if i%2 else "ce8851",ÉMAIL,7,5)
    for i in range(4):
        d=radial(tau*i/4.)
        q=d*4.63+Y*.688
        o.courbe([q+d*.317-Y*.341,q+d*.136+Y*.173,q-d*.329+Y*.682,q-d*1.63+Y*1.085],
                 [.162,.177,.169,.069],VERT,CUIVRE,8)
        o.boule(q+d*.126+Y*.174,(.253,.253,.253),OR,LAITON,10,5)
    for y,r in [(3.237,.353),(4.165,.286),(12.614,.268),(15.383,.214)]:
        o.boule(Y*y,(r,1.37*r,r),OR,LAITON,10,5)
