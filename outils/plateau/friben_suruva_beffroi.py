"""Une montée entre deux galeries, cinq paliers traversants et le lanternon des cloches."""
# ruff: noqa: F403,F405
from friben_suruva_atelier import *
from fabrique_blender import premier_montant
from gradins_blender import balustrade


def q(x,h,z):
    return P(*tour(x,h,z))


def sol(m,h,x1,x2,z1,z2):
    if h<=0.:return
    m.bloc(q(.5*(x1+x2),h-.148,.5*(z1+z2)),(x2-x1,.296,z2-z1),LIN)
    n=max(1,round((x2-x1)/.594))
    for j in range(n):
        p=q(x1+(j+.5)*(x2-x1)/n,h+.004,.5*(z1+z2))
        pan(m.d,p,X,-Z,(x2-x1)/n-.017,z2-z1-.027,melange(MIEL,1.+.093*cos(j*2.19)),BOIS)


def garde(m,a,b,e=.976):
    h=Y*e
    m.c.face([a-Y*.071,b-Y*.071,b+h+Y*.114,a+h+Y*.114],IF,PLEIN)
    m.o.poutre(a+h,b+h,.118,MIEL,BOIS,.158)
    m.o.poutre(a+Y*.118,b+Y*.118,.195,VEINE,GRÈS,.182)
    n=max(1,ceil((b-a).length/.294))
    for i in range(n+1):
        p=a.lerp(b,i/n)
        if not premier_montant(m.d,p,'beffroi',e,bool(i%4)): continue
        m.d.poutre(p,p+h,.059 if i%4 else .099,BASALTE if i%4 else NOIX,FER)
        if i%4==0:
            disque(m.d,p+h,Y,.071,.149,OR,LAITON,7)


def volées(m):
    # Les trois vides sont le retour de la dernière volée, son palier sud et l'arrivée au nord.
    m.bloc(q(0.,9.372,0.),(.742,19.256,5.636),NOIX,BOIS)
    for i,(p,t) in enumerate(montees()):
        a,b=P(*p),P(*t)
        trajet=gradins(m.o,m.c,[a,b],2.42,teinte=LIN,socle=NOIX,nez=MIEL,bas=None,bord=.089)
        for s in (-1,1):
            balustrade(m.o,m.c,trajet,1.139*s,pierre=VEINE,metal=BRONZE,main=MIEL,
                       hauteur=.942,rythme=1.894,colonnes=False,bornes=False)
        s=1 if i%2==0 else -1
        e=(a+b)*.5
        h=e.y-PARVIS
        if i<9:
            t=q(.379*s,h+1.788,0.)
            m.feu(t,-Z*s,.833,CHAUD)
            disque(m.o,t-X*s*.037,X,.281,.107,OR,LAITON,10)
            for u in (-1,1):
                m.o.poutre(t+Z*u*.484-Y*1.513,t+Z*u*.484+Y*.779,.054,MIEL,BOIS)
        if i%2==0:
            y=b.y-PARVIS
            sol(m,y,-2.84,2.84,2.818,5.778)
            m.feu(q(0.,y+2.239,5.532),-X,1.067)
            # Au pied, le dessous bas du premier palier reste fermé.
            if i==0:
                m.bloc(q(0.,.746,4.264),(5.67,1.647,2.911),BASALTE)
                m.bloc(q(-1.586,.765,0.),(2.472,1.568,5.646),BASALTE)
            continue
        y=b.y-PARVIS
        if i==9:
            # La cloison s'arrête sur le chant de la dernière volée.
            m.o.bloc(q(0.,19.014,0.),(.887,.161,5.641),MIEL,BOIS)
        sol(m,y,-5.859,5.859,-5.818,-2.818)
        for x in (-5.859,2.84):
            sol(m,y,x,x+3.019,-2.818,5.816)
        if i<9:
            m.feu(q(-.012,y+2.211,-2.814),-X,.873)
        else:
            m.feu(q(-5.641,y+2.212,-5.371),X,1.032)
        if i==9:
            sol(m,y,-.379,2.84,-2.818,1.382)
            garde(m,q(-.367,y,1.352),q(-.367,y,-2.788))
            garde(m,q(-.367,y,1.352),q(2.876,y,1.352))
            garde(m,q(2.876,y,1.352),q(2.876,y,5.781))
            garde(m,q(-2.866,y,-2.798),q(-2.866,y,5.781))
    # Les galeries de chaque palier sont séparées de la cage par une suite d'ouïes.
    for s in (-1,1):
        p=2.921*s
        for z in (-2.681,2.612,5.603):
            m.bloc(q(p,9.417,z),(.273,19.149,.261),NOIX,BOIS)
        for i in range(NIVEAUX):
            h=HAUTEUR*i
            m.bloc(q(p,h+.558,1.489),(.173,1.132,8.589),BASALTE)
            m.bloc(q(p,h+3.212,1.489),(.173,1.183,8.589),VEINE,BOIS)
            for k in range(1,15):
                a=q(p,h+1.039,-2.682+k*.559)
                m.o.poutre(a,a+Y*1.656,.076,NOIX,FER)
            m.c.face([q(p,h+1.,-2.818),q(p,h+2.689,-2.818),q(p,h+2.689,5.794),q(p,h+1.,5.794)],LIN)
        # Extrémités de la galerie latérale, vue vers les jardins et l'avenue.
        m.bloc(q(4.363*s,9.487,5.717),(3.031,19.126,.196),LIN)
    # Le mur de fond contient le renvoi des cordes de sonnerie.
    m.bloc(q(0.,9.955,5.722),(5.831,20.153,.209),VEINE,BOIS)
    for s in (-1,1):
        for x in (1.01,2.019):
            p=q(x*s,0.,5.523)
            m.o.poutre(p,p+Y*22.203,.082,OR,BOIS)


def lanterne_haute(m):
    o,d=m.o,m.d
    for s in (-1,1):
        for t in (-1,1):
            p=q(5.641*s,0.,5.635*t)
            m.bloc(p+Y*11.939,(.519,24.073,.519),TEINTE,GRÈS)
            for h in (0.,3.8,7.6,11.4,15.2,19.,23.379):
                o.bloc(p+Y*(h+.189),(.724,.414,.742),BASALTE,GRÈS)
                o.bloc(p+Y*(h+.439),(.663,.089,.701),OR,CUIVRE)
            fleche(o,p+Y*23.831,1.754,6.102,VERTDEGRIS)
    for v in (X,-X,Z,-Z):
        u=Y.cross(v)
        p=q(0.,0.,0.)+v*5.651
        for j in range(6):
            h=HAUTEUR*j
            # Décrochement de pierre distinct du plancher à claire-voie.
            o.bloc(p+Y*(h-.178),(11.748,.392,.715),NOIX,BOIS,equerre(u))
            o.bloc(p+Y*(h+.024),(11.901,.127,.834),MIEL,BOIS,equerre(u))
            if j or abs(v.z)>.1:
                garde(m,p-u*5.576+Y*h,p+u*5.576+Y*h)
            else:
                # L'entrée de plain-pied débouche directement sur le premier départ.
                a=q(v.x*5.649,0.,-2.581)
                garde(m,a,a+Z*8.224)
            if j<5:
                for s in (-1,1):
                    a=p+Y*h+u*(2.654*s)
                    m.bloc(a+Y*1.866,(.267,3.876,.284),VEINE,BOIS,u)
                    for t in (-1,1):
                        o.poutre(a+Y*2.557,a+Y*3.546+u*1.062*t,.155,MIEL,BOIS)
                    disque(o,a+Y*1.212,Y,.202,.169,OR,LAITON,8)
            else:
                cintre(o,p+Y*2.798+Y*h,u,v,5.226,1.378,.354,.459,LIN,GRÈS,24,claveaux=True)
            if v.z>0 and j<5:
                a=p+Y*(h+1.933)+v*.223
                croisee(o,d,a,u,3.53,1.77,VERTDEGRIS,volets=0)
        if abs(v.x)>.1 or v.z>0:
            # Deux lés aux teintes de la halle, ourlés de bronze et coupés en pointe.
            for s in (-1,1):
                a=p+Y*15.139+u*2.636*s+v*.621
                o.poutre(a-u*1.067,a+u*1.067,.096,OR,LAITON)
                o.poutre(a-v*.513,a,.113,NOIX,BOIS)
                pts=[a-u*.813,a-u*.813-Y*6.752+v*.264,a-Y*7.671+v*.288,
                     a+u*.813-Y*6.752+v*.264,a+u*.813]
                o.face(pts,PRUNE if s==1 else IF,ÉTOFFE)
                for k in (-1,1):
                    d.poutre(a+u*.751*k,a+u*.751*k-Y*6.827+v*.293,.039,OR,TOILE)
                for i in range(4):
                    bourgeon(d,a-Y*(1.042+1.446*i)+v*(.068+.056*i),Y,u,.886 if i%2 else 1.329)
        # Quatre cadrans de cuivre, fixes et lisibles depuis la rue.
        a=p+Y*23.893+v*.739
        disque(o,a,v,1.902,.351,NOIX,BOIS,24)
        disque(o,a+v*.209,v,1.776,.161,OR,LAITON,24)
        disque(o,a+v*.325,v,1.603,.087,IF,ÉMAIL,24)
        for i in range(12):
            t=tau*i/12.
            w=u*cos(t)+Y*sin(t)
            d.poutre(a+w*1.214+v*.423,a+w*1.539+v*.423,.12,LIN,LAITON)
        for i,t in enumerate((.586,2.657)):
            w=u*cos(t)+Y*sin(t)
            o.poutre(a+v*.478,a+v*.478+w*(1.241-.371*i),.117,OR,LAITON)
        disque(o,a+v*.511,v,.181,.159,LIN,LAITON,10)
    p=q(0.,23.721,0.)
    m.bloc(p,(12.749,.387,12.746),NOIX,BOIS)
    fleche(o,p+Y*.229,7.613,13.787,ARDOISE_BLEUE)
    for j in range(8):
        v=radial(j*pi/4)
        bourgeon(d,p+v*6.121+Y*1.896,(Y-v*.891).normalized(),Y.cross(v),1.558)
    a=q(0.,22.871,0.)
    o.poutre(a-X*5.956,a+X*5.956,.489,VEINE,BOIS)
    for i,x in enumerate((-3.83,0.,3.83)):
        b=a+X*x
        e=1.241 if i==1 else .813
        for y,z,r,s,c in ((0.,.592,.211,.326,BASALTE),(.592,.866,.326,.551,OR),
                          (.866,1.528,.551,.626,BRONZE),(1.528,1.827,.626,.847,BRONZE),
                          (1.827,1.928,.847,.824,OR)):
            o.fut(b-Y*z*e,b-Y*y*e,s*e,r*e,c,LAITON,20)
        o.fut(b-Y*2.16*e,b-Y*1.91*e,.089,.083,NOIX,FER,8)
        o.boule(b-Y*2.139*e,(.117*e,)*3,BASALTE,FER,8,4)
        anneau(d,b-Y*1.11*e,X,Z,.589*e,.031,OR,LAITON,22)
        for j in range(10):
            v=radial(j*tau/10.)
            bourgeon(d,b-Y*1.314*e+v*.621*e,Y,Y.cross(v),.252*e,OR)
    # Les quatre cordes tournent sur leurs poulies avant de rejoindre les jougs.
    o.poutre(q(-5.677,22.406,5.531),q(5.677,22.406,5.531),.269,VEINE,BOIS)
    for x,x1 in ((-2.019,-3.83),(-1.01,-.38),(1.01,.38),(2.019,3.83)):
        p=q(x,22.171,5.523)
        disque(o,p,X,.216,.147,OR,LAITON,12)
        disque(d,p,X,.071,.172,BASALTE,FER,10)
        cable(o,p-Z*.19,q(x1,22.797,0.),.239,.039,MIEL,9)
        o.poutre(p,p-Z*.22,.061,OR,CUIVRE)
    for s in (-1,1):
        p=q(s*5.762,0.,-4.161)
        u=-Z*s
        # Entre la pile et le potelet, l'arc souligne le départ de l'escalier.
        cintre(d,p+Y*2.487,u,X*s,1.14,.716,.119,.242,MIEL,BOIS,14)
        disque(o,p+Y*3.281,X,.343,.193,IF,ÉMAIL,16)
        bourgeon(d,p+Y*3.276+X*s*.111,Y,u,.512,OR)
        m.feu(p+u*1.438+Y*2.399,u,.817)
    # Le point d'attache des tirants tombe directement sur le pilier d'angle.
    disque(o,q(5.693,11.583,-5.59),X,.273,.887,OR,LAITON,10)


TEINTE="eee2c3"


def construire(g):
    m=Lot(g,"beffroi","Beffroi")
    volées(m)
    lanterne_haute(m)
    m.ajouter()
