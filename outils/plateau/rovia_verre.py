"""Le village du premier méandre. Fontaine, venelles, marché du verre et vergers."""
from math import hypot

from rovia_village import *
from rovia_pans import verre as flacon
from rovia_squares import marqueterie,ombrelle,banc_terre
from rovia_sylvain import dome
from rovia_negoces import etal
from voirie_blender import Desserte

TERRAIN=OUEST-Y*.02
COBALT="155b80"
AMBRE="f3ae36"
OLIVE="63824a"
MIEL="e3aa65"
CRAIE="ead5ac"
ANTIQUE="3b7372"
IRIS=("41bbbb","349bb9","2e75ae","7753a4","c84a69","e96a37","f49d31","f8ce59","a9c25b","47a865")


def plan_des_rues(g,d):
    rue=Desserte(TERRAIN,146.,13.418)
    for i in range(411,482):
        p,u,v,w,l=logis(d,i)
        if d["batiments"][i][0]=="arbre":
            rue.construit(p,u,2.4,2.4,1.61)
        elif i==470:
            rue.construit(p,u,6.,6.,1.76,i)
        else:
            rue.construit(p,u,w,l,1.621,i)
    rue.route(4.683,[(x+3390.,z+1820.) for x,z in d["voies"][15] if hypot(x+3390,z+1820)<142.])
    # La rue des fours s'élargit devant le souffleur. Le retour par le
    # kiosque longe le second rang de maisons. Le verger coupe le vent d'est.
    rue.route(5.914,[(1.2,-8.),(3.841,-17.),(4.06,-26.31),(5.5,-32.512)])
    rue.route(3.265,[(-1.,10.),(.4,21.5),(.6,33.71)])
    rue.route(4.252,[(-6.9,-8.),(-14.76,-18.48),(-21.41,-25.5)])
    rue.route(3.132,[(-10.,-3.1),(-23.3,-7.41),(-27.157,7.731),(-35.6,25.9)])
    rue.route(3.454,[(9.1,-3.),(22.,-13.),(31.,-23.),(26.,-39.),(42.,-57.),(57.,-54.)])
    rue.route(3.796,[(27.19,13.942),(44.19,18.742),(55.96,24.38),(65.84,34.7),(68.,42.),(64.5,58.)])
    rue.route(3.163,[(-16.1,-19.05),(-8.,-29.6),(-10.6,-40.),(-4.,-53.6),(-1.,-67.),
                     (1.3,-91.),(2.6,-111.5)])
    rue.route(3.163,[(13.21,6.32),(22.,-13.),(45.2,-5.7),(44.136,18.698)])
    rue.route(2.87,[(33.,19.),(32.,39.),(19.,52.6),(-6.,53.9),(-26.,46.7),(-34.,28.14)])
    rue.relier()
    if len(rue.couloirs)!=64: raise ValueError(f"{len(rue.couloirs)} seuils raccordés")
    cle="allees_du_verre"
    o=g.lot(cle,"DallageDesVerriers")
    c=g.contact(cle,"DallageVerriers")
    surface=rue.tracer(o,c,"938473","715943")
    if surface>18000. or surface<4200.: raise ValueError(f"Vérifier la surface dallée · {surface:.2f} m²")
    print("Surface des rues",round(surface,2),"m²")
    print("Voirie",len(rue.axiales),"segments,",len(o.faces),"faces")
    g.ajouter(cle,o,c)
    return rue


def puits(g,o,c,eaux,p,u,r):
    v=u.cross(Y)
    axes=equerre(u)
    # Puits à balancier et réceptacle en saillie vers l'auberge.
    for rayon,depuis,h,ton,mat in [(1.984,-.14,.239,BAS,GRÈS),(1.731,.089,.111,PIERRE,BLOC),
                 (1.334,.182,.098,PRUNE,BOIS),(1.296,.226,.139,ANTIQUE,CUIVRE)]:
        disque(o,p+Y*(depuis+h*.5),Y,rayon,h,ton,mat,32)
    disque(c,p+Y*.078,Y,1.75,.28,PIERRE,PLEIN,16)
    disque(c,p+Y*.581,Y,1.322,.751,PIERRE,PLEIN,22)
    disque(eaux,p+Y*.685,Y,1.161,.04,MER,PLEIN,48)
    for i in range(20):
        a,b=i*tau/20,(i+.979)*tau/20
        s,q=radial(a),radial(b)
        for h,e,t,m,rayon in [(.288,.472,ARDOISES[i%6],BLOC,1.323),(.754,.198,CRAIE,GRÈS,1.388)]:
            j=1.169 if h<.4 else 1.091
            tab=[p+w*l0+Y*h for w,l0 in ((s,j),(s,rayon),(q,rayon),(q,j))]
            for a0,b0 in zip(tab,tab[1:]+tab[:1]):
                o.face([a0,b0,b0+Y*e,a0+Y*e],t,m)
            o.face([x+Y*e for x in tab],t,m)
        m=radial((a+b)*.5)
        co=m.cross(Y)
        t=p+m*1.316+Y*.549
        rosace(o,t,co,Y,.132,IRIS[i%10],ÉMAIL,5)
    for rayon,h,t in [(1.312,.359,ANTIQUE),(1.327,.751,PRUNE),(1.372,.931,OR)]:
        anneau(o,p+Y*h,X,Z,rayon,.043,t,LAITON,40)
    for s in (-1,1):
        a=p+u*1.396*s
        o.bloc(a+Y*.437,(.396,.563,.44),PIERRE,GRÈS,axes)
        o.bloc(a+Y*1.921,(.249,3.257,.322),PRUNE,BOIS,axes)
        c.bloc(a+Y*1.854,(.269,3.217,.343),PIERRE,PLEIN,axes)
        for h in (.77,1.32,1.83,2.413,3.04): o.bloc(a+Y*h,(.309,.091,.396),OR,LAITON,axes)
        for j in (-1,1): o.poutre(a+Y*2.52,a+Y*3.419+v*j*.895,.136,ORME,BOIS)
        for h in (1.061,1.562,2.623,2.861):
            t=a+Y*h+v*.154
            rosace(o,t,u,Y,.096,IRIS[int(h*4)%10],ÉMAIL,5)
    b=p+Y*2.142
    disque(o,b,u,.122,3.767,PAN,BOIS,14)
    for j in range(10): anneau(o,b+u*(.068*j-.31),v,Y,.15,.035,CORDAGE,BOIS,16)
    o.poutre(b+v*.154,p+Y*1.517+v*.154,.045,CORDAGE,BOIS)
    t=p+v*.154+Y*1.177
    o.fut(t-Y*.211,t+Y*.156,.149,.213,ORME,BOIS,14)
    anneau(o,t+Y*.158,u,Y,.213,.023,PRUNE,FER,16,0,pi)
    for h in (.138,-.154):
        anneau(o,t+Y*h,u,v,.156+.187*(h+.193),.026,ANTIQUE,CUIVRE,14)
    t=b+u*1.766
    anneau(o,t,v,Y,.645,.077,PAN,BOIS,32)
    for j in range(7):
        a=t+Y*(.669*cos(j*tau/7))+v*(.669*sin(j*tau/7))
        o.poutre(t,a,.076,ORME,BOIS)
        disque(o,a,u,.059,.168,OR,LAITON,8)
    disque(o,t+v*.397+Y*.457+u*.181,u,.067,.441,PRUNE,BOIS,12)
    # Une calotte de cuivre posée sur une ceinture de verrières.
    t=p+Y*3.387
    o.bloc(t,(3.525,.263,.289),PRUNE,BOIS,axes)
    for s in (-1,1):o.bloc(t+u*s*1.388,(.279,.254,2.621),ORME,BOIS,axes)
    for j in range(16):
        a,b=radial(j*tau/16),radial((j+1)*tau/16)
        q=(a+b).normalized()
        fil=t+q*2.217
        o.poutre(t,fil,.123,PRUNE,BOIS)
        contour=[t+a*2.194,t+b*2.194,t+b*1.922+Y*.338,t+a*1.922+Y*.338]
        o.face(contour,IRIS[(j//2)%10],ÉMAIL)
        o.poutre(contour[0],contour[3],.057,OR,LAITON)
        bout=fil-Y*(.316+.176*(j%2))
        o.poutre(fil,bout,.02,OR,FER)
        flacon(o,bout-Y*.192,q,IRIS[(j*3)%10],.117)
    anneau(o,t,u,v,2.173,.096,OR,LAITON,16)
    dome(o,t+Y*.319,2.14,1.593,r,16,False)
    t=t+Y*2.174
    o.boule(t,(.249,.397,.249),AZUR,ÉMAIL,12,8)
    for i in range(3):anneau(o,t,radial(i*pi/3),Y,.379,.029,OR,LAITON,24,rayon_v=.54)
    disque(o,t+Y*.261,Y,.048,1.071,OR,LAITON,8)
    g.eclairer(p+Y*1.792+v*.811,"85d2f3",4.216,1.874)
    for d,w,n,clairs,sombre,f in [(1.992,.931,36,[PIERRE,CRAIE],LAGON,1),
            (2.967,.156,42,[OR],PRUNE,0),(3.16,.313,24,IRIS,PIERRE,2),
            (11.807,.89,67,[PIERRE,BAS,CRAIE],COBALT,1),(12.748,.202,82,[ANTIQUE],BAS,0)]:
        marqueterie(o,p,d,w,n,clairs,sombre,f)


def carillon(o,a,b,r,creux=.482,suite=10,chine=False):
    """Collier de larmes, alternant bouteilles et pendants en verre soufflé."""
    u=(b-a).normalized()
    v=u.cross(Y)
    cable(o,a,b,creux,.022,PRUNE,suite*2)
    for i in range(1,suite):
        f=i/suite
        t=a.lerp(b,f)-Y*(4*f*(1.-f)*creux)
        e=.161 if i%2 else .214
        q=t-Y*r.uniform(.233,.534)
        couleur0=IRIS[i%10] if not chine else (["3f9bc1","a2df99","67bfca","437ea2"])[i%4]
        o.poutre(t,q,.012,PRUNE,FER)
        disque(o,t,Y,.051,.041,OR,LAITON,7)
        if i%3==2:
            flacon(o,q-Y*(e*1.711),v,couleur0,e)
        else:
            disque(o,q,Y,.067,.117,OR,LAITON,7)
            o.souffle.boule(q-Y*e,(e,e*1.282,e),couleur0,ÉMAIL,16,10)
            anneau(o,q-Y*e,u,Y,e*1.197,.018,OR,LAITON,18,rayon_v=e*1.479)
            disque(o,q-Y*(2.61*e),Y,.045,.099,OR,LAITON,7)


def borne(g,o,c,p,u,ton,r,h=4.837):
    v=u.cross(Y)
    for y,t,e,z,m in [(.0,.266,.382,BAS,BLOC),(.261,.239,.296,CRAIE,GRÈS),
                       (.482,h-.478,.113,PRUNE,BOIS),(h-.126,.146,.204,ton,ÉMAIL),
                       (h+.017,.168,.188,OR,LAITON),(h+.168,.382,.069,LAGON,LAITON)]:
        disque(o,p+Y*(y+.5*t),Y,e,t,z,m,10)
    c.fut(p,p+Y*h,.243,.136,PRUNE,PLEIN,8)
    q=p+Y*(h-.531)
    o.poutre(q,q+v*.782,.087,CHARBON,FER)
    o.poutre(q-Y*.586,q+v*.553,.043,CHARBON,FER)
    lanterne(o,q+v*.736-Y*.427,u,1.22)
    if r.random()<.48:g.eclairer(q+v*.736-Y*.628,"ffcf85",6.462,1.977,.081)
    return p+Y*h


def boutique(g,o,c,p,u,r,ton,double=False):
    """Boutique en plein air. L'assemblage est ancré au sol pavé."""
    axes=equerre(u)
    v=u.cross(Y)
    for s in (-1,1):
        a=p+u*s*1.586
        for z,h in ((.487,2.483),(-1.392,3.257)):
            t=a+v*z
            o.bloc(t+Y*h*.481,(.144,h*1.086,.164),PRUNE,BOIS,axes)
            c.bloc(t+Y*h*.481,(.164,h*1.08,.177),PRUNE,PLEIN,axes)
            disque(o,t+Y*h,Y,.117,.127,OR,LAITON,10)
            o.boule(t+Y*(h+.139),(.097,.154,.097),ANTIQUE,ÉMAIL,8,5)
        o.poutre(a+v*.486+Y*2.444,a-v*1.392+Y*3.194,.127,PAN,BOIS)
        for j in range(3):
            o.bloc(a-v*.14+Y*(1.118+j*.313),(.162,.069,1.355),PANS[1],BOIS,axes)
    for h,z in ((.714,.318),(.118,.244),(2.461,.487),(3.214,-1.392)):
        o.bloc(p+Y*h+v*z,(3.482,.143,.122),ORME,BOIS,axes)
    for j in range(9):
        x=(j-4)*.391
        b=p+u*x
        t=ton if j%2==0 else "ffebc1"
        a=b-v*1.536+Y*3.282
        d=b+v*.762+Y*2.442
        l=a.lerp(d,.549)-Y*.136
        for q,f in [(a,l),(l,d),(d,d-Y*.242)]:
            o.face([q-u*.197,q+u*.197,f+u*.197,f-u*.197],t,ÉTOFFE)
        for a1 in (-1,1):
            o.face([d+u*.197*a1-Y*.24,d-Y*.394,d-Y*.24],t,ÉTOFFE)
    for z,h in ((-1.397,1.637),(-1.406,1.157),(-1.441,.719),(.143,.967)):
        t=p+v*z+Y*h
        e=.328 if z<0 else .912
        o.bloc(t,(3.361,.087,e),ORME,BOIS,axes)
        for j in range(11):
            a=t+u*(j-5)*.244+v*r.uniform(-.041,.033)
            teinte=VERRERIE[(j+(2 if z<0 else 0))%8]
            if j%4==0:
                o.fut(a+Y*.05,a+Y*.244,.067,.113,teinte,ÉMAIL,10)
                anneau(o,a+Y*.241,u,v,.111,.013,OR,LAITON,12)
            else:
                d=r.uniform(.064,.112)
                flacon(o,a+Y*(d*1.248+.046),v,teinte,d)
    o.bloc(p+Y*.492+v*.399,(3.09,.931,.149),PRUNE,BOIS,axes)
    c.bloc(p+Y*.481-v*.419,(3.176,.947,2.119),PRUNE,PLEIN,axes)
    for i in range(7):
        a=p+u*((i-3)*.417)+v*.529+Y*.574
        o.bloc(a,(.371,.643,.118),ton if i%2 else ANTIQUE,BOIS,axes)
        rosace(o,a+v*.062,u,Y,.136,MIEL,LAITON,7)
    if double:
        carillon(o,p-u*1.59-v*1.411+Y*2.946,p+u*1.59-v*1.411+Y*2.946,r,.17,7,True)


def ecrin(g,o,c,p,u,r,h,k,haie=False):
    """Massif à deux hauteurs et clôture à croisillons."""
    axes=equerre(u)
    v=u.cross(Y)
    if haie:
        massif(g,o,c,p,angle(u),6.174,2.464,k,h,.366,0,2)
        arbre(g,c,p-Y*.172,angle(u)+.661,h,k%4,.988)
    else:
        arbre(g,c,p-Y*.114,angle(u)+.251,h,k%4,1.061)
        for j in range(13):
            w=radial(j*tau/13)
            t=p+w*r.uniform(1.11,2.482)
            couleur(g,t,angle(w)-pi*.5,r,r.uniform(.894,1.587),(k+j%3)%7)
            touffe(g,t+w*.649,r,1.491,fleuri=True)
    for s in (-1,1):
        a=p+u*2.932*s-v*.894
        o.bloc(a+Y*.636,(.211,1.331,.211),PRUNE,BOIS,axes)
        disque(o,a+Y*1.269,Y,.173,.169,CRAIE,GRÈS,8)
        o.boule(a+Y*1.416,(.116,.156,.116),ANTIQUE,ÉMAIL,9,6)
    if haie:
        for i in range(10):
            a=p-v*.894+u*(i-4.5)*.584
            for s in (-1,1):
                o.poutre(a+Y*.362+u*.298*s,a+Y*1.019-u*.298*s,.052,PAN,BOIS)
        for h in (.359,1.063):
            o.bloc(p-v*.894+Y*h,(5.971,.083,.086),PRUNE,BOIS,axes)
    for s in (-1,1):
        t=p+u*2.817*s+v*1.363
        poterie(g,c,t,angle(u),r,1.063+(k%2)*.185,(k+int(s))%5)


def devantures(g,o,c,d,r,rue):
    """Les grandes percées viennent de la rive et de la forêt des pins."""
    def ici(x,z):
        return TERRAIN+X*x+Z*z
    def reserver(p,a,w,l):
        u=radial(a)
        rue.gabarits.append((p,u,u.cross(Y),w,l))
    # Les branches cadrent le puits à l'arrivée, les auvents referment
    # l'îlot devant le four. Garder les deux axes en vue dans les deux sens.
    for i,(x,z,a,h) in enumerate([(-10.41,9.041,-2.36,2.117),(1.742,11.114,3.114,2.022),
                   (11.291,-3.583,1.121,2.836),(-8.752,-7.441,-.849,2.647),
                   (-3.172,-15.381,-1.471,2.036),(12.693,-19.728,1.519,2.027),
                   (-28.71,-18.48,-.396,1.837),(15.618,20.176,2.69,1.793),
                   (-10.63,23.566,3.419,2.414),(46.138,25.987,.216,1.891),
                   (59.773,17.92,-.963,2.142),(56.613,32.091,1.411,1.781)]):
        p=ici(x,z)
        ecrin(g,o,c,p,radial(a),r,h,[2,3,1,3,2,1][i%6],i not in (0,2,6,9,10))
        reserver(p,a,8.2,5.51)
    for i,(x,z,a,k) in enumerate([(-6.516,-4.18,-.776,2),(8.221,-6.331,.973,3),
              (-.913,-22.87,-1.395,1),(9.558,-26.011,1.629,4),
              (-16.742,3.434,-1.992,1),(-23.814,-2.92,-1.568,3),
              (17.314,-2.832,1.413,1),(4.642,19.614,1.771,2)]):
        p=ici(x,z)
        u=radial(a)
        v=u.cross(Y)
        if i in (0,1,2,4): boutique(g,o,c,p,u,r,[COBALT,"ae4133",ANTIQUE,"b67535"][i%4],i==2)
        else: etal(g,c,p,a,k)
        reserver(p-v*.624,a,4.632,3.4)
        for j in (-1,1):
            t=p+u*1.912*j
            if (i+j)%3: poterie(g,c,t,a,r,1.314,k)
            else: fardage(g,c,t-v*.719,a,(i+j)%6,.716)
    for a,b,w,e in [
        ((-.938,-11.168),(9.652,-11.584),1.127,16),
        ((.326,-27.819),(8.462,-27.948),.889,12),
        ((-12.459,-7.347),(-6.771,-12.886),1.193,13),
        ((-5.758,22.671),(5.471,23.293),1.147,16),
        ((38.397,29.469),(47.781,23.157),1.294,17)]:
        q,l=ici(*a),ici(*b)
        u=(l-q).normalized()
        t=borne(g,o,c,q,u,COBALT,r)
        t1=borne(g,o,c,l,-u,COBALT,r)
        carillon(o,t,t1,r,w,e)
        for p in (q,l):reserver(p,.0,1.,1.)
    for x,z,a,k in [(-12.046,.241,-1.572,1),(7.086,8.666,2.556,3),
                      (-8.581,17.817,3.327,4),(22.014,-3.65,1.739,0)]:
        q=ici(x,z)
        ombrelle(o,c,q,r,["b44135",ANTIQUE,"d98654",COBALT,"d5832b"][k],1.853)
        for s in (-1,1):
            t=q+radial(a+1.57)*s*1.14
            g.pose("etalages","Banc004",t,a+(pi if s==1 else 0.),1.,152)
            c.bloc(t+Y*.263,(1.912,.492,.577),PRUNE,PLEIN,equerre(radial(a)))
        reserver(q,a,3.5,4.)


def kiosque(g,o,c,p,u,r):
    axes=equerre(u)
    b=p-Y*.126
    for lot in (o,c): disque(lot,b,Y,4.729,.512,BAS,GRÈS,12)
    # Le seuil à quatre pentes absorbe les quinze centimètres du socle,
    # y compris quand une arête du dodécagone tombe sous le pied.
    for i in range(4):
        v=radial(angle(u)+i*pi*.5)
        m=v.cross(Y)
        a=p+v*4.344+Y*.177
        b=p+v*5.935-Y*.047
        t=a.lerp(b,.235)+Y*.046
        for lot in (c,o):
            for q,h in [(a,t),(t,b)]:
                lot.face([q-m*1.436,q+m*1.436,h+m*1.436,h-m*1.436],PIERRE,GRÈS)
                for s in (-1,1):
                    q0=q+m*s*1.436
                    h0=h+m*s*1.436
                    lot.face([q0,h0,h0-Y*.237,q0-Y*.237],BAS,BLOC)
        for s in (-1,1):
            o.poutre(a+m*s*1.391,t+m*s*1.391,.079,CRAIE,GRÈS)
            o.poutre(t+m*s*1.391,b+m*s*1.391,.079,CRAIE,GRÈS)
    disque(o,p+Y*.136,Y,4.389,.074,PIERRE,GRÈS,36)
    marqueterie(o,p+Y*.174,1.92,.449,32,IRIS,PIERRE,1)
    for i in range(8):
        v=radial(angle(u)+(i+.5)*pi*.25)
        a=v.cross(Y)
        t=p+v*3.987
        c.fut(t,t+Y*3.761,.184,.131,BAS,PLEIN,7)
        disque(o,t+Y*.411,Y,.342,.734,PIERRE,GRÈS,8)
        disque(o,t+Y*2.186,Y,.146,3.126,PAN,BOIS,10)
        for h in (.771,.962,2.994,3.682):disque(o,t+Y*h,Y,.214,.123,OR,LAITON,10)
        q=p+radial(angle(u)+(i+1.5)*pi*.25)*3.987
        o.poutre(t+Y*3.681,q+Y*3.681,.224,PAN,BOIS)
        for j,k in ((q,t),(t,q)):
            o.poutre(j+Y*2.571,j.lerp(k,.316)+Y*3.676,.186,ORME,BOIS)
        if i%2==0:
            s=(t+q)*.5
            m=(q-t).normalized()
            n=m.cross(Y)
            o.bloc(s+Y*.682,(2.881,1.079,.163),CRAIE,CHAUX,equerre(m))
            c.bloc(s+Y*.682,(2.881,1.079,.163),CRAIE,PLEIN,equerre(m))
            o.bloc(s+Y*1.221,(3.,.163,.382),PRUNE,BOIS,equerre(m))
            ramee(g,s-n*.218+Y*1.284,angle(-m),r,i%5,1.061,.954)
            for x in (-1,0,1):
                rosace(o,s+m*x*.816+n*.089+Y*.724,m,Y,.29,IRIS[i],ÉMAIL,7)
        else:
            carillon(o,t+Y*3.571,q+Y*3.571,r,.266,7,True)
        o.poutre(t+Y*3.689,p+Y*4.299,.181,PRUNE,BOIS)
    dome(o,p+Y*3.641,5.121,3.652,r,16,False)
    disque(o,p+Y*7.361,Y,.397,.328,MIEL,LAITON,10)
    o.boule(p+Y*8.179,(.426,.717,.426),COBALT,ÉMAIL,10,7)
    o.poutre(p+Y*4.37,p+Y*3.31,.081,OR,FER)
    lanterne(o,p+Y*3.016,u,2.619)
    g.eclairer(p+Y*2.844,"ffd28c",11.,4.319)


def treille(g,o,c,p,u,r,ton,haut=3.186,w=4.116,l=5.189):
    v=u.cross(Y)
    axes=equerre(u)
    for s in (-1,1):
        a=p+u*s*w*.5
        for j in (-1,1):
            t=a+v*j*l*.5
            o.bloc(t+Y*.194,(.348,.437,.348),BAS,GRÈS,axes)
            o.bloc(t+Y*haut*.5,(.191,haut,.201),PAN,BOIS,axes)
            c.bloc(t+Y*haut*.5,(.236,haut,.23),PRUNE,PLEIN,axes)
            for y in (.491,haut-.31,haut):
                o.bloc(t+Y*y,(.247,.104,.265),OR,LAITON,axes)
            o.poutre(t+Y*(haut-1.144),t-v*.841*j+Y*haut,.126,ORME,BOIS)
            o.poutre(t+Y*(haut-.763),t-u*.744*s+Y*(haut+.056),.13,ORME,BOIS)
            poterie(g,c,t+u*.44*s,angle(u),r,1.12,ton%5)
        o.bloc(a+Y*haut,(.216,.267,l+1.169),PRUNE,BOIS,axes)
        for k in (-1,0,1):
            t=a+Y*(haut+.124)+v*l*.317*k+u*.084*s
            ramee(g,t,angle(u)-s*pi*.5,r,ton if k else 6,.944,r.uniform(.748,1.249))
    for j in range(11):
        t=p+v*((j-5)*(l+1.019)*.1)+Y*(haut+.161)
        o.bloc(t,(w+.973,.192,.135),ORME,BOIS,axes)
        if j%2==0:
            for s in (-1,1):
                t0=t+u*s*w*.323+Y*.143
                g.pose("frondes","CanopTapis1",t0,j*.57,(1.686,1.183,1.128),142)
    carillon(o,p+(v*l-u*w)*.5+Y*haut,p+(v*l+u*w)*.5+Y*haut,r,.233,9,True)


def jardins(g,d,rue,r):
    cle="jardins_du_verre"
    o=g.lot(cle,"VergerDesVerriers")
    o.souffle=g.lot(cle,"FlaconsDeLaTreille")
    c=g.contact(cle,"AlleeDesPoiriers")
    p,u,v,w,l=logis(d,470)
    kiosque(g,o,c,p,u,r)
    for x,z,a,k in [(62.041,29.692,2.259,4),(-4.463,-52.86,.137,2),
                      (11.93,52.842,1.639,0),(-6.07,53.79,1.649,4)]:
        t=local(x,z,-.038)
        treille(g,o,c,t,radial(a),r,k,3.59 if k==4 else 3.284,5.124,5.263)
        rue.gabarits.append((t,radial(a),radial(a+1.57),7.2,7.2))
    # Les branches basses des fruitiers masquent les lignes de toits.
    # Leur alignement s'interrompt à chaque rue et au droit des accès.
    for i,(x,z) in enumerate([(52.416,8.981),(62.88,8.167),(72.948,8.113),
                               (65.811,16.381),(75.464,16.745),(67.41,49.552),
                               (72.391,58.192),(42.463,-28.833),(36.671,-34.873)]):
        p=local(x,z,-.137)
        if not rue.libre(p,2.):continue
        arbre(g,c,p,i*.626,1.733,i%2,1.146)
        rue.gabarits.append((p,X,Z,6.,6.))
        for j in range(8):
            t=p+radial(j*.7854)*r.uniform(1.462,3.516)
            touffe(g,t,r,.948,fleuri=True)
    # Couper les vues trop longues. Un fond de jardin, une cour et ses
    # livraisons ne réclament pas la même profondeur.
    for i in range(1608):
        x,z=r.uniform(-141.,141.),r.uniform(-141.,141.)
        p=local(x,z,-.046)
        distance=hypot(x,z)
        if distance<22. or not rue.libre(p,3.416 if i<970 else 2.691): continue
        j=r.randrange(9)
        a=atan2(x,-z)+r.uniform(-.478,.347)
        u=radial(a)
        v=u.cross(Y)
        if j<4 or distance>128.:
            e=r.uniform(1.548,2.448) if distance<126. else r.uniform(2.315,3.647)
            if distance<126. and j==2:e=1.317
            arbre(g,c,p-Y*.217,a,e,r.randrange(4),r.uniform(.82,1.174))
            for k in range(r.randrange(2,5)):
                t=p+radial(a+1.31*k)*r.uniform(.976,2.146)
                couleur(g,t,a+k,r,r.uniform(.838,1.698),r.choice([0,2,4,6]))
            rue.gabarits.append((p,u,v,e*3.24,e*2.874))
        elif j<7:
            # Haie basse, arbustes étagés, réserve de bois adossée.
            w=r.uniform(3.128,4.607)
            for s in (-1,1):
                q=p+u*s*(w-.149)*.5
                o.bloc(q+Y*.532,(.162,1.179,.162),PAN,BOIS,equerre(u))
                disque(o,q+Y*1.121,Y,.124,.136,BAS,GRÈS,7)
            for h in (.291,.816): o.bloc(p+Y*h,(w,.135,.093),ORME,BOIS,equerre(u))
            c.bloc(p+Y*.437,(w,.953,.436),PRUNE,PLEIN,equerre(u))
            for s in (-1.,1.):
                for k in range(3):
                    t=p+v*.439*s+u*(k-1)*w*.351
                    couleur(g,t,a+k+.623,r,r.uniform(.831,1.326),(j+int(s))%7)
            rue.gabarits.append((p,u,v,5.,2.74))
        else:
            fardage(g,c,p,a,i%6,.943)
            if j==7:
                t=p-u*1.387+v*.27
                poterie(g,c,t,a,r,1.235,i%5)
            elif i%3==0:
                t=p+u*1.486-v*.361
                g.pose("etalages","Banc004",t,a+1.391,1.,164)
                c.bloc(t+Y*.262,(1.761,.533,.532),PRUNE,PLEIN,equerre(radial(a+1.391)))
            rue.gabarits.append((p,u,v,4.,3.))
    for i in range(2307):
        p=local(r.uniform(-143.,143.),r.uniform(-143.,143.),-.067)
        if not rue.libre(p,.566):continue
        touffe(g,p,r,r.uniform(.834,1.483),fleuri=i%3==1)
        if i%2==0:couleur(g,p,r.uniform(.0,tau),r,r.uniform(.719,1.281),(i//3)%7)
    g.ajouter(cle,o,c,o.souffle)


def verre(sortie):
    g=Fabrique("Verre004","rovia",sortie)
    d=Relief(sortie).plan
    r=g.r
    rue=plan_des_rues(g,d)
    cle="puits_du_verre"
    o=g.lot(cle,"MargelleDesVerriers")
    o.souffle=g.lot(cle,"FlaconsDeLaPlace")
    eaux=g.lot(cle,"EauxVerriers")
    c=g.contact(cle,"PuitsDuVerre")
    puits(g,o,c,eaux,TERRAIN,radial(.169),r)
    devantures(g,o,c,d,r,rue)
    g.ajouter(cle,o,c,eaux,o.souffle)
    jardins(g,d,rue,r)
    g.finir(tuple(OUEST),84.)
