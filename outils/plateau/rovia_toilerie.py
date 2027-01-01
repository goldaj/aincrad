"""Le puits du dernier village et les étendoirs. Les portes reprennent la V1."""
from math import hypot
from rovia_voiles import *
from rovia_squares import marqueterie,massif
from rovia_place import banc
from rovia_negoces import etal,tonne
from voilure_blender import toile_tendue
from voirie_blender import Desserte

PLACE=point(plan.PUITS[0],plan.DALLES,plan.PUITS[1])
GRENAT="892d32"
BASALTE="405264"
CANARD="268384"


def rues(g,d):
    rue=Desserte(PLACE,103.,15.279)
    for i in range(483,512):
        p,u,v,w,l=logis(d,i)
        if i in plan.ARBRES:
            rue.construit(p,u,2.4,2.4,1.49)
        else:
            rue.construit(p,u,w,l,1.594,i)
    rue.route(5.831,[(x-plan.PUITS[0],z-plan.PUITS[1]) for x,z in d["voies"][13]
                     if hypot(x-plan.PUITS[0],z-plan.PUITS[1])<96.])
    # La rue des étendoirs se partage autour de la place. Les trois portes
    # ouvertes ont un accès direct depuis le puits.
    for i in plan.OUVERTS:
        pieds=rue.seuils[i]
        rue.route(4.618,[(.0,.0),pieds[1],pieds[0]])
    rue.route(4.08,[(.0,.0),(.0,12.),(-.389,23.),(2.84,33.),(8.7,40.751),(9.436,53.)])
    rue.route(3.9,[(.0,-15.),(-11.64,-11.68),(-21.7,-11.8),(-34.2,-17.),(-36.4,-32.6)])
    rue.route(3.318,[(-9.,4.),(-16.1,10.06),(-33.71,12.9),(-46.21,11.44),(-58.742,14.2)])
    rue.route(3.634,[(9.,4.),(17.33,4.267),(30.141,4.681),(40.1,9.3),(57.72,10.7)])
    rue.route(3.127,[(17.33,4.267),(26.53,-6.4),(36.62,-16.37),(41.7,-28.61)])
    rue.relier()
    if set(rue.couloirs)!=set(plan.MAISONS):raise ValueError("Portes sans desserte")
    cle="allees_du_dernier_village"
    o=g.lot(cle,"DallesDesQuilles")
    c=g.contact(cle,"DallesDesQuilles")
    surface=rue.tracer(o,c,"b9a187","725746")
    if not 2100.<surface<10200.:raise ValueError(f"Vérifier la surface dallée · {surface:.2f} m²")
    print("Portes",len(rue.couloirs),"· surface des rues",round(surface,2),"m²")
    g.ajouter(cle,o,c)
    # La chaussée en terre prolonge le dernier pavé. La réserver aussi
    # pour les massifs de la lisière sans prolonger les dalles sur la pente.
    rue.route(5.831,[(x-plan.PUITS[0],z-plan.PUITS[1]) for x,z in d["voies"][13]
                     if hypot(x-plan.PUITS[0],z-plan.PUITS[1])<122.])
    return rue


def moyeu(o,p,u,e):
    # Le moyeu est percé de barres à chacune de ses six prises.
    v=u.cross(Y)
    disque(o,p,u,.16*e,.251*e,BRUN,BOIS,12)
    disque(o,p+u*.124*e,u,.11*e,.046*e,OR,LAITON,10)
    for j in range(6):
        w=v*cos(j*pi/3.)+Y*sin(j*pi/3.)
        a=p+w*.132*e
        b=p+w*.772*e
        o.fut(a,b,.042*e,.033*e,MELEZE,BOIS,7)
        o.fut(b,b+w*.163*e,.039*e,.065*e,NOIX,BOIS,8)
        o.boule(b+w*.166*e,(.064*e,)*3,OR,LAITON,8)
    anneau(o,p,v,Y,.61*e,.069*e,NOIX,BOIS,24)
    anneau(o,p+u*.046*e,v,Y,.62*e,.026*e,OR,LAITON,24)


def baquet(o,p,r,h):
    o.fut(p,p+Y*h,r*.791,r,MELEZE,BOIS,14)
    disque(o,p+Y*(h+.008),Y,r*.891,.009,"23586b",VITRE,14)
    for t in (.15,.9):
        disque(o,p+Y*h*t,Y,r*(.841+.22*t),h*.068,ETAIN,FER,14)
    anse=[p+Y*(h+r*sin(k*pi/13.))+X*(r*cos(k*pi/13.)) for k in range(14)]
    o.courbe(anse,.019,ETAIN,FER,6)


def puits(g,o,c,p,r):
    # Une passerelle à claire-voie termine la piste sur le puits public.
    # Les deux potences et la corde restent à l'extérieur de cet axe.
    u=radial(-2.427)
    v=u.cross(Y)
    axes=(u,Y,v)
    for ray,w,n,t,palette in [(2.352,.223,48,1,(SEL,BASALTE)),(2.697,.824,32,2,(BLEU,GRENAT,SEL,BLEU)),
                               (3.511,.141,48,0,(SEL,ETAIN)),(9.076,.318,96,1,(SEL,NOIX,CANARD,SEL))]:
        marqueterie(o,p,ray,w,n,palette,ETAIN,t)
    disque(o,p+Y*.018,Y,2.164,.036,"193846",VITRE,36)
    marqueterie(o,p+Y*.027,1.831,.419,36,(SEL,TUF,SABLE),ETAIN,0)
    for i in range(-10,11):
        q=p+u*(i*.181)+Y*.061
        demi=max(0.,1.932**2-(i*.181)**2)**.5
        o.poutre(q-v*demi,q+v*demi,.046,ETAIN,FER)
    for i in range(-6,7):
        a=p+Y*.078+v*i*.313
        o.bloc(a,(1.573,.057,.288),melange(MELEZE,r.uniform(.79,1.085)),BOIS,axes)
        for s in (-1,1):
            disque(o,a+u*s*.642+Y*.029,Y,.029,.012,OR,LAITON,8)
    c.bloc(p+Y*.048,(1.583,.106,4.047),NOIX,PLEIN,axes)
    for s in (-1,1):
        # Revenir de la passerelle sur les dalles sans quitter l'appui.
        a=p+Y*.101+v*s*2.0235
        b=p-Y*.004+v*s*3.018
        sortie=(b-a).normalized()
        normale=sortie.cross(u*s)
        axe=(u*s,normale,sortie)
        c.bloc(a.lerp(b,.5)-normale*.036,(1.583,.072,(b-a).length+.009),NOIX,PLEIN,axe)
        for k in range(4):
            q0=a.lerp(b,(k+.5)*.25)
            o.bloc(q0-normale*.033,(1.573,.072,.237),BRUN if k==3 else MELEZE,BOIS,axe)
            for cote in (-1,1):
                disque(o,q0+u*cote*.643+normale*.004,normale,.028,.011,OR,LAITON,8)
        q=p+u*s*1.697
        for lot in o,c:
            lot.bloc(q+Y*.479,(.913,.937,1.176),TUF,BLOC,axes)
            lot.bloc(q+Y*2.347,(.306,3.719,.361),NOIX,BOIS,axes)
        o.bloc(q+Y*.924,(1.066,.146,1.337),SEL,GRÈS,axes)
        for k in (-1,1):
            o.poutre(q+Y*3.23,q+Y*4.116+v*k*.994,.146,MELEZE,BOIS,.18)
            o.poutre(q+Y*1.719,q+v*k*.477+Y*.987,.117,MELEZE,BOIS)
        for y in (1.087,2.671,3.768):
            o.bloc(q+Y*y,(.373,.133,.411),OR,LAITON,axes)
        fanal(o,q+Y*3.117,u*s,CANARD)
    # La roue de puisage actionnerait le tambour. Le seau est rangé sur la
    # margelle. L'anse reste visible depuis le dernier pas de la piste.
    moyeu(o,p+u*2.304+Y*2.542,u,1.29)
    q=p+Y*2.542
    o.fut(q-u*2.017,q+u*2.435,.128,.128,MELEZE,BOIS,14)
    o.fut(q-u*1.271,q-u*.61,.281,.281,NOIX,BOIS,14)
    for j in range(12):anneau(o,q-u*(1.243-.051*j),v,Y,.291,.025,CORDAGE,BOIS,14)
    a=p-u*1.581+v*.414+Y*1.013
    baquet(o,a,.238,.417)
    o.courbe([q-u*1.252+v*.291,a+Y*.653],.027,CORDAGE,BOIS,6)
    for s in (-1,1):
        a=p+u*s*1.697+Y*4.13
        o.bloc(a,(.228,.184,3.345),MELEZE,BOIS,axes)
        o.poutre(a-v*1.713,a+Y*.67,.215,NOIX,BOIS)
        o.poutre(a+v*1.713,a+Y*.67,.215,NOIX,BOIS)
        b=p+Y*4.791
        t=p+v*s*1.826+Y*4.067
        toile_tendue(o,b-u*2.437,b+u*2.437,t+u*2.437,t-u*2.437,CARMIN,SEL,-Y*.271,.094,8,7,.034,2,bord_haut=s<0)
        o.bloc(t,(5.012,.188,.186),MELEZE,BOIS,axes)
        c.face([b-u*2.437,b+u*2.437,t+u*2.437,t-u*2.437],NOIX,PLEIN)
    o.bloc(p+Y*4.81,(5.149,.141,.182),NOIX,BOIS,axes)
    o.fut(p+Y*4.864,p+Y*7.7,.079,.049,MELEZE,BOIS,8)
    drapeau(o,p+Y*7.338,(X+Z*.38).normalized(),(Z-X*.38).normalized(),3.126,.816,ECARLATE,.3)

def etendoir(g,o,c,p,q,hauteur,h1,bas,ton,r,motif):
    u=q-p
    w=u.length
    u.normalize()
    v=u.cross(Y)
    axes=(u,Y,v)
    for s,(a,h) in enumerate(((p,hauteur),(q,h1))):
        for lot in o,c:
            lot.bloc(a+Y*.326,(.716,.794,.731),TUF,BLOC,axes)
            lot.fut(a,a+Y*(h+.28),.186,.097,NOIX,BOIS,10)
        for t in (.777,1.674,h-.152,h+.186):
            disque(o,a+Y*t,Y,.219-.07*t/h,.114,ETAIN,FER,10)
        o.boule(a+Y*(h+.358),(.161,.234,.161),OR,LAITON,10)
        for i in range(7):
            anneau(o,a+Y*(1.249+.049*i),X,Z,.187,.024,CORDAGE,BOIS,12)
        # Cheville à collet et extrémité libre de la corde.
        o.bloc(a+Y*1.257+v*.241,(.509,.071,.192),MELEZE,BOIS,axes)
        for i in (-1,1):
            o.fut(a+Y*1.043+u*i*.13+v*.261,a+Y*1.485+u*i*.13+v*.261,.021,.055,BRUN,BOIS,8)
    a=p+Y*hauteur
    b=q+Y*h1
    o.poutre(a,b,.137,MELEZE,BOIS,.134)
    # La coupe en biais et le poids des lés font deux pointes inégales.
    t=a+u*.318-Y*.117
    y=b-u*.358-Y*.126
    x=q-u*.976+Y*(bas+.397)
    z=p+u*.671+Y*bas
    toile_tendue(o,t,y,x,z,ton,SEL if ton!=SEL else ECARLATE,v*w*.108,.17,9,15,.033,motif)
    for j in range(9):
        j0=(j+.5)/9.
        anneau(o,t.lerp(y,j0)+Y*.081,Y,v,.151,.018,ETAIN,FER,9)
    for a0,b0 in [(p,z),(q,x)]:
        m=a0+Y*1.498
        o.courbe([m,b0.lerp(m,.59)-Y*.166,b0],.024,CORDAGE,BOIS,6)
    if motif==1:
        moyeu(o,p+v*.493+Y*1.375,v,.691)


def place(g,o,c,r):
    puits(g,o,c,PLACE,r)
    def p(x,z):return PLACE+X*x+Z*z
    # Déployer les toiles entre les trois accès sans fermer la visée sur
    # le puits du voyageur qui arrive par le nord-est.
    for j,(x,z,x1,z1,h,bas,ton) in enumerate([
            (-16.171,-4.47,-8.44,-12.331,8.514,3.126,CARMIN),
            (-6.716,-12.751,5.614,-14.21,6.419,4.432,SEL),
            (10.357,-4.183,17.432,.516,7.284,3.584,BLEU),
            (8.241,9.186,4.876,16.297,5.851,2.467,CARMIN),
            (-3.617,12.737,-10.841,15.662,7.661,2.814,SEL),
            (-13.428,6.786,-15.86,-2.16,6.396,2.038,ECARLATE)]):
        a,b=p(x,z),p(x1,z1)
        etendoir(g,o,c,a,b,h,h+1.337*sin(j*4.77),bas,ton,r,1+j%2)
        direct=(b-a).normalized()
        centre=a.lerp(b,.48)
        if j in (0,3,4):
            q=centre+direct.cross(Y)*.319
            banc(o,q,direct,NOIX)
            c.bloc(q+Y*.423,(2.159,.917,.797),TUF,PLEIN,equerre(direct))
        if j==5:
            fardage(g,c,centre,angle(direct),2,1.139)
        for s in (-1,1):
            a0=centre+direct*s*1.927
            if j in (0,3,4,5):poterie(g,c,a0,angle(direct)+1.21*s,r,1.573)
    for j,(x,z,w,prof,ang) in enumerate([(-6.697,-6.306,4.691,1.697,-.63),
                                         (-8.942,1.793,4.866,1.611,1.11),
                                         (7.663,2.311,3.662,1.516,1.93)]):
        massif(g,o,c,p(x,z),ang,w,prof,j+2,1.044,.28,1 if j!=2 else 0)
    # Brins peignés, vergues et bouts goudronnés sur les tréteaux des tisserands.
    for j,(x,z,a) in enumerate([(-19.436,4.061,1.249),(-7.661,18.271,.218),(16.47,-3.816,.418)]):
        q=p(x,z)
        u=radial(a)
        v=u.cross(Y)
        axes=(u,Y,v)
        for i in (-1,1):
            b=q+u*i*1.796
            for s in (-1,1):
                o.poutre(b+v*s*.561,b-v*s*.242+Y*1.218,.133,BRUN,BOIS)
        for i in range(6):
            b=q+Y*(.984+.114*(i//3))+v*(i%3-1)*.142
            o.fut(b-u*2.381,b+u*(2.741+i*.137),.112,.067,MELEZE if i%2 else NOIX,BOIS,8)
        c.bloc(q+Y*.561,(4.67,1.191,.936),BRUN,PLEIN,axes)
        for j in (-1,1):
            for i in range(5):anneau(o,q+Y*1.047+u*j*(1.732+i*.043),v,Y,.287,.024,CORDAGE,BOIS,14)


GREVES="tonnellerie_des_voiles"


def barriques(g):
    """Trois façons de ranger les bouts sur le quai, autour du même fût."""
    for k in range(3):
        o=g.lot(GREVES,"TonneDesVoiles%d"%k,modele=True)
        tonne(o,Y*.0,Random(6928+k),ferme=k!=1,e=.836)
        t=X*.795
        for j in range((7,4,9)[k]):
            anneau(o,t+Y*(.037+.042*j),X,Z,.292+j*.012,.029,CORDAGE,BOIS,18)
        if k==1:
            for j in range(4):
                q=Y*.684+X*(.093*j-.15)
                o.poutre(q,q+Y*(.442+j*.19)+X*(j-1)*.056,.057,MELEZE,BOIS)
        if k==2:
            for j in range(3):
                anneau(o,Y*(.866+.046*j),X,Z,.194+j*.021,.032,CORDAGE,BOIS,15)
        g.ajouter(GREVES,o)


def courtils(g,o,c,d,rue,r):
    # Le même test d'emprise protège la sortie des chemins et chaque seuil.
    # Les petits objets de la vie quotidienne sont adossés aux murs.
    for i in plan.MAISONS:
        p,u,v,w,l=logis(d,i)
        a=angle(u)
        if i in (484,485,489,494,508):
            s=-1 if i%2 else 1
            q=p+u*s*(w*.5-2.214)+v*(l*.5+3.263)
            etal(g,c,q,a,i%5)
        for k in (-1,1):
            q=p-u*k*(w*.5-1.946)-v*(l*.5+1.181)
            if rue.libre(q+v*(-1.25),1.248):
                g.pose(GREVES,"TonneDesVoiles%d"%((i+k)%3),q,angle(-u*k),1.,156)
                c.bloc(q+Y*.421,(.81,.892,.81),NOIX,PLEIN,equerre(u))
    retenus=[]
    for i in range(1759):
        rayon=r.uniform(.137,.99)**.5*94.
        q=PLACE+radial(i*2.39996323)*rayon
        if not rue.libre(q,3.763 if i<316 else 1.316):continue
        if any((q-x).length<mini for x,mini in retenus): continue
        if i<316:
            taille=r.uniform(1.639,2.547)
            rayon0=r.uniform(.79,1.219)
            # Une branche peut entrer sous un versant bien après le fût.
            # Tenir la couronne entière en dehors des maisons habitées.
            for j in plan.OUVERTS:
                t,u,v,w,l=logis(d,j)
                ecart=hypot(max(.0,abs((q-t).dot(u))-w*.5),max(.0,abs((q-t).dot(v))-l*.5))
                rayon0=min(rayon0,(ecart-.416)/(3.241*taille))
            arbre(g,c,q-Y*.261,angle(q-PLACE),taille,i%4,rayon0)
            retenus.append((q,5.873))
        else:
            retenus.append((q,2.267))
        for k in range(3+i%3):
            a=q+radial(k*2.413)*r.uniform(.246,1.227)
            if k%4==0:
                couleur(g,a,r.uniform(.0,tau),r,r.uniform(.824,1.616),r.randrange(6))
            else:
                genre=(k+i*3)%9
                nom,modele,vue=(("prairies","Panicaut",96) if genre<2 else
                                ("prairies","Oxalis",51) if genre<4 else
                                ("frondes","CanopTapis",72))
                g.pose(nom,modele+str((k+i)%4),a,r.uniform(.0,tau),r.uniform(.78,1.574),vue)
    print("Bosquets et petits massifs",len(retenus))


def toilerie(sortie,controle=None):
    g=Fabrique("Toilerie004","rovia",sortie)
    d=Relief(sortie).plan
    barriques(g)
    rue=rues(g,d)
    cle="puits_des_voiles"
    o=g.lot(cle,"PlaceDesEtendoirs")
    c=g.contact(cle,"PlaceDesEtendoirs")
    place(g,o,c,g.r)
    g.ajouter(cle,o,c)
    cle="vergers_des_voiles"
    o=g.lot(cle,"CourtilDesQuilles")
    c=g.contact(cle,"CourtilDesQuilles")
    courtils(g,o,c,d,rue,g.r)
    g.ajouter(cle,o,c)
    if controle is not None:return controle(g)
    g.finir(tuple(PLACE),119.)
