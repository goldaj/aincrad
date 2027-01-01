"""Lames de calcaire, vires plantées, rideaux d'eau et embruns du quatrième."""
from fabrique_blender import *

COEUR=point(-1080.,0.,-4140.)


def eclat(o,p,u,v,w,h,d,r,ton,basalte=False):
    """Prisme en plans brisés, lèvres éclatées et inflexions communes aux strates."""
    gauche=r.uniform(.09,.26)
    droite=r.uniform(.09,.21)
    nez=r.uniform(.12,.31)
    coins=[(-.5+gauche,-.5),(.5-droite,-.5),(.5,-.5+nez),(.5,.23),
           (.5-droite,.416),(.18,.513),(-.28,.456),(-.5,.378),(-.5,-.24)]
    if basalte:
        coins=[(.5*cos(tau*i/6),.5*sin(tau*i/6)) for i in range(6)]
    t=r.uniform(-.041,.052)
    vol=r.uniform(-.041,.042)
    faces=[r.uniform(-.086,.096) for _ in coins]
    creux=[r.uniform(-.087,.059) for _ in coins]
    derive=[r.uniform(-.053,.052) for _ in coins]
    niveaux=([(0.,1.02),(.78,1.),(.969,.94),(1.,.823)] if basalte else
             [(0.,1.03),(.106,1.08),(.389,.993),(.412,1.04),(.735,1.012),(.923,.994),(1.,.785)])
    precedent=[]
    base=p
    for j,(etage,k) in enumerate(niveaux):
        anneau=[]
        for i,(x,z) in enumerate(coins):
            dx=k*(x+derive[i])+r.uniform(-.026,.018)
            dz=k*(z+creux[i])+r.uniform(-.024,.028)
            dy=(etage+faces[i]*.42+.028*x+z*.035+r.uniform(-.013,.013))
            q=base+u*(w*(dx+dy*t))+v*(d*(dz+dy*vol))+Y*h*dy
            anneau.append(q)
        if precedent:
            for i,a in enumerate(anneau):
                b=anneau[i-1]
                fa,fb=precedent[i],precedent[i-1]
                pigment=melange(ton,(1.+faces[i])*r.uniform(.923,1.074))
                if j==3 and not basalte: pigment=melange(pigment,.489)
                o.face([fb,b,a,fa],pigment,ROC)
        else:
            o.face(anneau,melange(ton,.592),ROC)
        precedent=anneau
    o.face(list(reversed(precedent)),melange(ton,1.058),ROC)


def calcaire(g):
    for i in range(9):
        r=Random(4012+i*17)
        base=i>=6
        o=g.lot("pierres","Falaise%d"%i,"Corniches",True)
        ton=r.choice(["c0c6c2","aabcc2","afbbc5","b8b8b9","b2b4a7"]) if not base else "545876"
        eclat(o,X*0.,X,Z,.991,1.,.981,r,ton,base)
        for k in range(6 if base else 4):
            q=point(r.uniform(-.42,.42),r.uniform(-.056,.03),r.uniform(.236,.377))
            d=r.uniform(.281,.622)
            eclat(o,q,X,Z,r.uniform(.153,.444),r.uniform(.41,.967),d,r,
                  melange(ton,r.uniform(.686,1.067)),base)
        g.ajouter("pierres",o)


def mousse(g):
    """Les massifs retombent devant la saillie, le long de l’axe Z local."""
    for variante in range(8):
        k=variante%4
        touche=variante>=4
        r=Random(3447*k+5701)
        nom=("VireHumide%d" if touche else "Vire%d")%k
        o=g.lot("fougeres",nom,"Vires",True)
        feuille_claire=["abca53","a4c540","a4cd77","93c549"][k]
        sombre=["305732","396136","295444","316245"][k]
        # Le dessous est irrégulier, la partie supérieure reçoit des bouquets.
        for j in range(7):
            p=point((j-3)*.286,r.uniform(-.19,.079),r.uniform(-.239,.136))
            b=r.uniform(.24,.56)
            sous_bois="819663" if touche else sombre
            o.boule(p,(b,.244 if touche else .296,b*.739),melange(sous_bois,r.uniform(.57,1.1)),
                    ROC if touche else MOUSSE,6,3)
            for i in range(14):
                n=radial(r.uniform(0.,tau))
                z=n.cross(Y)
                d=r.uniform(.163,.528)
                u=p+Y*.151+n*d*.32
                v=n*d+Y*r.uniform(.038,.428)
                couleur=melange(feuille_claire,r.uniform(.368,1.31))
                feuille(o,u,v,z*d*.373,couleur)
        for i in range(12):
            q=point(r.uniform(-.957,.971),-.047,r.uniform(.084,.316))
            longueur=r.uniform(.346,1.019)*(.61+k*.328)
            nu=r.uniform(0.,tau)
            def lien(t):
                return q-Y*t*longueur+Z*(.136*t+.063*sin(t*4.))+X*.051*sin(nu+4.2*t)
            o.courbe([lien(j/5) for j in range(6)],.013,sombre,BOIS,4)
            for j in range(8):
                t=j*.131
                v=radial(1.412+(-1 if j%2 else 1)*r.uniform(.34,1.656))
                e=.94-.57*t
                feuille(o,lien(t),v*.143*e-Y*.136*e,v.cross(Y)*.061*e,
                        melange(feuille_claire,r.uniform(.24,.912)))
        g.ajouter("fougeres",o)
    for k in range(3):
        palme=g.lot("fougeres","Palmure%d"%k,"Palmes",True)
        r=Random(1554+k*2583)
        for j in range(8):
            u=radial(tau*j/8+r.uniform(-.22,.31))
            v=u.cross(Y)
            d=r.uniform(.441,1.22)
            h=r.uniform(.405,.972)
            def tige(t):
                return u*d*(t**1.35)+Y*h*(1.73*t-t*t*1.126)
            points=[tige(j/8) for j in range(9)]
            palme.courbe(points,[.013-.011*j/8 for j in range(9)],"809448",BOIS,4)
            for i in range(1,9):
                t=i/8
                a=tige(t)
                e=(1.34-t)*d
                for s in (-1,1):
                    b=a+v*.176*e*s+u*.125*e+Y*(.091-.183*t)*e
                    feuille(palme,a,b-a,(b-a).cross(Y)*.166,
                            melange("88b746",.515+t*.58+r.uniform(-.21,.226)))
        g.ajouter("fougeres",palme)


def eau_vive(o,h,largeur,delta,r,ressaut=False):
    """Le ruban rejoint la corniche, s'avance vers le bassin puis se disperse."""
    n=36
    phase=r.random()*tau
    def q(t,u):
        y=h*(1.-t)
        x=(u-.5)*largeur*(.894+t*.397)*(.911+.091*sin(1.72*t+.772))+sin(3.43*t)*.052
        # Un nez de cascade légèrement arrondi avance jusqu'au-delà du
        # rebord du promontoire. Les irrégularités suivent le courant.
        z=delta*sqrt(t)+.029*cos(u*tau*2.7+t*.344+phase)-(.012+u*.032)*t
        x+=.021*t*sin(t*4.181+phase)+.014*(.5-u)*sin(phase+t*7.1)
        if t<.02: z-=.034 if ressaut else .233
        return point(x,y,z),(u,h*t)
    for j in range(n):
        for i in range(12):
            pts=[q((j+a)/n,(i+b)/12) for a,b in [(0,0),(1,0),(1,1),(0,1)]]
            o.face([p[0] for p in pts],"9ad5ec",PLEIN,[p[1] for p in pts])


def remise(g):
    for i in range(4):
        o=g.lot("torrents","Cascade%d"%i,"Nappes",True)
        eau_vive(o,1.,1.,[.956,1.,.927,.969][i],Random(9401+i))
        g.ajouter("torrents",o)
        o=g.lot("torrents","CascadeCourte%d"%i,"Nappes",True)
        eau_vive(o,1.,1.,[.956,1.,.927,.969][i],Random(9401+i),True)
        g.ajouter("torrents",o)
    o=g.lot("torrents","EcumePlaque","Remous",True)
    pale(o,X*0.,X,-Z,2.,2.,"cef7fd",uv=[(0.,0.),(1.,0.),(1.,1.),(0.,1.)])
    g.ajouter("torrents",o)
    o=g.lot("torrents","Brumisation","Vapeur",True)
    for a in [0.,1.13,2.14]:
        u=radial(a)
        pale(o,X*0.,u,Y,2.,2.,"d9faff",uv=[(0.,1.),(1.,1.),(1.,0.),(0.,0.)])
    g.ajouter("torrents",o)

def rive(a):
    return COEUR+point(cos(a)*42.,0.,sin(a)*39.)


def rideau(g,p,a,h,largeur,jet,r,son=True,*,noie=False):
    """Le point de départ se tient à l’aplomb de la source."""
    avant=radial(a)
    u=avant.cross(Y)
    q=p+avant*jet
    surcote=.256 if noie else .31
    nom="CascadeCourte%d" if noie else "Cascade%d"
    g.pose("torrents",nom%r.randrange(4),p-Y*.176,a-pi*.5,(largeur,h+surcote,jet))
    for j in range(3):
        t=q+u*largeur*(j-1)*.382
        g.pose("torrents","EcumePlaque",t+Y*(.037+j*.021),a+.752*j,(largeur*.94,1.,largeur*1.251))
        g.pose("torrents","Brumisation",t+Y*(.369+.1*j),a+1.23*j,(largeur*.817,.519+largeur*.348,largeur*.751))
    if son: g.source(q+Y*.24,1.52*largeur+4.,-7.5)


def groupe(g,q,a,e,r,plantes=True,basalte=False):
    """a pointe de la roche vers l'eau."""
    w,h,d=e
    u,v=radial(a-pi*.5),radial(a)
    g.pose("pierres","Falaise%d"%r.randrange(6 if basalte else 0,9 if basalte else 6),q,a-pi*.5,e)
    if not plantes: return
    # Voûte de fougères et bouquet inférieur à deux profondeurs distinctes.
    sommet=q+Y*(h*.941)+v*d*.32
    for j in range(max(1,round(w/1.94))):
        x=r.uniform(-.338,.363)*w
        z=r.uniform(-.096,.041)*d
        s=r.uniform(.553,1.426)
        pt=sommet+u*x+v*z
        modele="VireHumide%d" if g.nom in ("Corniches","Balcon004") else "Vire%d"
        g.pose("fougeres",modele%r.randrange(4),pt,a-pi*.5+r.uniform(-.27,.28),
               (s*1.274,s*r.uniform(.94,1.9),s),294)
        if r.random()>.35:
            g.pose("fougeres","Palmure%d"%r.randrange(3),pt+Y*(s*.095),r.uniform(0.,tau),s*1.17,128)


# Hauteurs des replats au-dessus de l'eau, profondeur gagnée et largeur
# de la décharge suivante par rapport à la source. Les autres jets sont libres.
RESSAUTS={
    14:((10.47,5.334,1.477),),
    170:((15.74,5.94,1.116),(7.22,5.032,1.37)),
    176:((13.669,4.76,.942),),
    200:((6.41,4.53,1.162),),
    278:((21.14,5.031,1.136),(12.47,5.904,1.652)),
    309:((13.51,6.492,1.371),),
    318:((11.48,5.316,1.162),)
}


def vasque(g,o,e,c,p,a,l,d,h,r):
    """p sur la lèvre, amont en retrait. Fermer le dessous jusqu'à la paroi."""
    v=radial(a)
    u=radial(a-pi*.5)
    w=l+2.146
    fond=p-v*(d*.5+.296)
    # La lèvre calcaire borde une vasque peu profonde. Le sol de pose
    # se trouve sous l'eau, à la cote des pierres du fond.
    h0=min(2.917,h*.376)
    o.bloc(fond-Y*(h0*.5+.195),(w,h0,d+.394),"89acaa",ROC,equerre(u))
    c.bloc(fond-Y*(h0*.5+.195),(w,h0,d+.394),"89acaa",PLEIN,equerre(u))
    pale(e,fond+Y*.002,u,-v,w-.147,d+.394,"61a8ae")
    # Rebord continu en travertin sous le départ du jet.
    pied=p-v*.259-Y*.263
    bordure=Random(round(230571+p.x*19.+p.z*5.))
    for j in range(13):
        b=abs(j-6)/6.
        q=pied+u*(j-6)*w/13.-Y*bordure.uniform(.201,.418)+v*b*.124
        eclat(o,q,u,v,w*.112,bordure.uniform(.483,.632),.451,
              bordure,bordure.choice(["a5bab1","91aa9c","849597"]))
    c.bloc(pied,(w+.061,.371,.342),"8eafa5",PLEIN,equerre(u))
    for j in (-1,0,1):
        q=p+u*(l*.319*j)
        g.pose("torrents","Brumisation",q+Y*.093,a+j*1.431,(l*.44,.529,l*.584),261)
    for s in (-1,1):
        for j in range(3):
            q=p+u*s*(l*.479+1.24+r.uniform(-.234,.419))-v*(.176+d*j*.379)
            k=r.uniform(.458,1.04)+j*.445
            # Le dernier piédroit plonge sous le plan de la barque.
            pied=h+1.041 if p.y-h<1.01 else h*.888
            groupe(g,q-Y*pied,a+r.uniform(-.273,.264),
                   (r.uniform(2.391,3.682),pied+k,3.437),r,True)
            m=q+Y*(k-.142)
            g.pose("frondes","Canop%d"%r.randrange(5),m,a+j,(1.637,.52,1.431),256)
        # Les petits filets divergent de part et d'autre du jet principal.
        # Les instances ont pour origine leur pied, comme le jet maître.
        t=p+u*s*(l*.313+r.uniform(.167,.342))-Y*(h+.133)
        g.pose("torrents","CascadeCourte%d"%r.randrange(4),t,a-pi*.5,
               (r.uniform(.264,.682),h+.247,r.uniform(1.386,1.853)))
    # Saillie irrégulière sur le pan taillé. Les blocs plongent sous la
    # lèvre et gardent un passage pour l'eau au milieu.
    for j in range(4):
        t=p+u*(j-1.5)*w*.247-v*r.uniform(1.883,2.52)
        groupe(g,t-Y*(h+.481),a+r.uniform(-.159,.163),
               (w*.466,h+.184,3.721),r,j in (0,3))


def etager(g,o,e,c,p,a,h,l,jet,profil,r):
    """Le dernier jet seul porte la source sonore. Les autres frappent la
    vasque suivante, sans flottement du ruban de sortie au-dessus de l'eau.
    """
    from profil_chute import jets
    v=radial(a)
    tirs=jets(h,l,jet,profil)
    for i,t in enumerate(tirs):
        q=p+v*t.origine
        portee=t.portee if t.replat else min(t.portee,1.183+.153*t.haut)
        rideau(g,q+Y*t.bas,a,t.haut-t.bas,t.largeur,portee,r,
               not t.replat and l>1.82,noie=i>0)
        if t.replat:
            aval=tirs[i+1]
            vasque(g,o,e,c,q+v*t.replat+Y*t.bas,a,aval.largeur,t.replat,
                   aval.haut-aval.bas,r)


def eperons(g):
    """Le sentier de mousse garde son axe. À ses côtés, la butte affleure
    en petits éclats clairs, puis s'interrompt avant le sable de l'anse.
    """
    from rovia_canopee import hauteur
    r=Random(513976)
    # Centre local du bloc, trois dimensions et remontée au-dessus du lichen.
    for x,z,w,d,h in [(-3.17,8.739,3.151,2.77,.742),(-5.213,7.36,3.636,2.716,.683),
                      (-7.109,6.192,2.835,2.468,.757),(-9.57,3.45,3.769,2.346,.826),
                      (-9.714,-.036,3.827,2.223,.547),(5.219,8.921,3.262,2.603,.738),
                      (7.612,7.13,3.164,2.683,.82),(9.795,4.619,3.167,2.78,.842),
                      (10.272,1.851,3.731,2.68,.721),(9.196,-2.631,3.447,3.18,1.099),
                      (6.855,-6.314,3.471,2.724,.828),(1.926,-9.41,4.445,2.561,.635),
                      (-4.139,-8.495,3.442,2.714,.818),(-7.811,-6.278,3.208,2.797,.638)]:
        a=atan2(z,x)+r.uniform(-.153,.184)
        v=radial(a)
        u=radial(a-pi*.5)
        p=COEUR+point(x,.825,z)
        top=hauteur(x,z)+h
        groupe(g,p,a,(w,top-.825,d),r,False)
        q=p+Y*(top-.883)
        g.pose("fougeres","VireHumide%d"%r.randrange(4),q+v*d*.302,
               a-pi*.5,(w*.41,.704,.893),116)
        g.pose("frondes","CanopTapis%d"%r.randrange(4),q-v*d*.203,a,.84,114)
        for k in (-1,1):
            t=p+v*d*.55+u*k*w*.239
            h1=hauteur(t.x-COEUR.x,t.z-COEUR.z)
            groupe(g,t,a+r.uniform(-.458,.236),(w*r.uniform(.313,.476),h1-.477,.932),r,False)


def resurgences(g,o,e,c):
    """Dent au premier plan du balcon. Le courant ressort de deux creux
    au bout du gradin de l'est, au-delà de l'axe des premières rames.
    """
    r=Random(47120)
    a=pi+.208
    v=radial(a)
    u=Y.cross(v)
    # Poser deux épaules en retrait de la résurgence, puis le doigt de
    # calcaire proprement dit. La passe longe le pied au couchant.
    source=COEUR+point(22.67,1.,9.567)
    def rocher(p,u,v,w,h,d,ton):
        # Même tirage et même triangulation pour le contact à la barque.
        graine=r.randrange(12763739)
        for lot in (o,c):eclat(lot,p,u,v,w,h,d,Random(graine),ton)
    for dx,dz,w,h,d in [(10.58,-1.23,7.595,6.12,6.89),(6.462,1.35,6.931,7.614,7.846),
                         (3.191,-.114,7.514,6.132,5.827),(3.837,-3.381,2.733,7.141,4.676),
                         (1.41,2.214,2.123,5.332,2.961),(.188,-3.873,3.319,3.72,4.107),
                         (-2.388,-1.86,2.184,2.36,2.694),(-2.911,1.88,1.712,1.533,2.314)]:
        q=source-v*dx+u*dz-Y*1.443
        rocher(q,u,v,w,h+1.24,d,r.choice(["acb9ac","a2a9a7","a7b3b0"]))
        t=q+Y*(h+1.121)
        for k in (-1,0,1):
            b=t+u*k*w*.251+v*d*.176
            if (dx==3.191 and abs(k)<1) or (dx==6.462 and k<0):
                continue
            g.pose("fougeres","VireHumide%d"%r.randrange(4),b,a-pi*.5,
                   (w*.184,.886,.887),171)
            g.pose("frondes","CanopTapis%d"%r.randrange(4),b-v*d*.12,a+k,r.uniform(.483,1.132),223)
    for s in (-1,1):
        depart=source+u*s*.842-v*.066
        portee=3.049 if s>0 else 2.747
        rideau(g,depart,a+.037*s,6.094,1.482 if s>0 else 1.164,portee,r,False,noie=True)
        for i in range(3):
            q=depart+v*portee+u*s*.68+Y*r.uniform(.127,1.36)
            g.pose("torrents","Brumisation",q,i*1.76,(3.346,2.081,3.917),219)
    pale(e,source-v*2.744+Y*6.092,u,-v,3.197,5.558,"78bcbd")
    # La pente boisée surmonte le troisième ressaut. La hauteur du feuillage
    # est irrégulière pour laisser des pans visibles derrière les embruns.
    for angle in (189,214,224,261,288,296,331,339):
        b=pi*angle/180.
        q=rive(b)-radial(b)*r.uniform(1.81,3.994)
        h=r.uniform(17.317,30.429)
        for j in range(3):
            w=r.uniform(2.391,4.041)
            f=q+radial(b+pi*.5)*(j-1)*3.135+Y*(h+.743*sin(j*3.1+b))
            groupe(g,f-Y*7.651,b+pi,(w*1.817,7.51,w*1.862),r,False)
            g.pose("frondes","Canop%d"%r.randrange(6),f,b+j,(w*1.418,w*.739,w*1.233),327)
            for s in (-1,1):
                g.pose("fougeres","VireHumide%d"%r.randrange(4),f-radial(b)*w*.712+
                       radial(b+pi*.5)*s*w*.301,b+pi*.5,(w*.512,2.417,w*.551),272)
        if angle in (189,224,261,296):
            g.pose("torrents","Brumisation",q-radial(b)*6.+Y*(h-5.973),b,(8.612,3.14,9.643),312)


def ecrin(g):
    cle="vasques_des_sources"
    vasques=g.lot(cle,"GradinsDeCalcaire")
    eau=g.lot(cle,"EauxDesSources")
    appuis=g.contact(cle,"GradinsDeCalcaire")
    r=g.r
    # Deux interruptions, l'entrée et la passe de trois mètres.
    # Les ouvertures restent libres jusqu'au-delà du coude de sortie.
    for debut,fin,n in [(55,130,15),(156,405,54)]:
        for i in range(n):
            angle=(debut+(fin-debut)*(i+.5)/n)*pi/180
            a=angle+pi
            v=radial(a)
            u=radial(a-pi*.5)
            p=rive(angle)
            # La première pile est derrière la paroi du goulet et non sur sa diagonale.
            if debut==55 and i==0: p+=point(-2.486,0.,2.207)
            w=r.uniform(3.49,5.74)
            p1=r.uniform(.967,4.291)+.92*sin(angle*8.46)
            d1=6.4+r.uniform(-1.6,1.43)
            h=r.uniform(5.1,14.7)+5.2*sin(4.134*angle+1.33)
            h=max(h,3.8)
            groupe(g,p+v*(p1-d1*.5)-Y*1.23,a+r.uniform(-.17,.18),(w,h+1.32,d1),r,r.random()>.16)
            d2=r.uniform(5.673,9.742)
            h2=max(h+1.74,22.346+6.84*sin(4.73*angle)+r.uniform(-3.87,4.597))
            groupe(g,p+v*(p1-d2*.5-r.uniform(.33,1.68))+Y*(h-5.342),a+r.uniform(-.18,.19),
                   (w*1.13,h2-h+7.396,d2),r,r.random()>.22)
            h3=42.587+4.719*sin(angle*4.227+2.35)+r.uniform(-2.87,3.56)
            groupe(g,p-v*r.uniform(2.91,5.43)+Y*(h2-4.641),a+r.uniform(-.129,.163),
                   (w*1.26,h3-h2+4.31,d2*1.33),r,True)
            if r.random()>.387:
                k=r.uniform(1.781,4.16)
                groupe(g,p+v*(p1+.28)+u*r.uniform(-1.14,1.48)-Y*.91,a+r.uniform(-.4,.4),
                       (k,k*r.uniform(.441,1.286),k*.871),r,k>3.32)
            if i%2==0:
                g.pose("torrents","Brumisation",p+v*1.477+Y*r.uniform(29.,41.),angle,(15.,9.,16.))
    # Les nappes voisines n'ont ni la même hauteur de chute ni la même section.
    for deg,h,l,j,sortie in [(14,31.2,3.17,4.31,1.4),(22,18.3,1.425,3.31,2.1),(26,16.3,1.1,2.51,2.4),
                        (72,27.8,2.53,4.2,2.1),(105,37.1,2.67,4.8,1.21),
                        (117,21.3,3.65,4.71,2.42),(122,23.,1.24,2.4,2.33),
                        (170,32.6,3.578,5.3,2.4),(176,32.1,1.657,4.31,1.9),
                        (200,18.1,2.1,3.2,3.4),(239,27.6,3.18,5.21,3.826),
                        (246,34.4,2.42,4.91,3.2),(278,41.1,2.378,4.9,1.5),
                        (309,29.3,5.73,5.72,2.8),(318,26.8,1.814,4.52,3.269),
                        (350,37.7,1.031,4.016,1.22)]:
        theta=deg*pi/180
        p=rive(theta)
        a=theta+pi
        v=radial(a)
        u=radial(a-pi*.5)
        groupe(g,p+v*(sortie-2.367)+Y*(h-7.51),a,(l+3.711,8.5,5.711),r,False)
        bouche=p+v*(sortie+.727)+Y
        if deg in RESSAUTS:
            # Ces jets ont leur tirage propre. Conserver celui de la
            # chute simple pour les strates et buissons déjà placés.
            r.randrange(4)
            etager(g,vasques,eau,appuis,bouche,a,h,l,j,RESSAUTS[deg],Random(47233+deg))
        else:
            rideau(g,bouche,a,h,l,j,r,l>1.82)
        for s in (-1,1):
            t=p+v*(sortie-.911)+u*s*(l*.36+1.033)+Y*(h-3.1)
            groupe(g,t,a,(r.uniform(1.823,2.619),r.uniform(3.92,5.839),3.12),r,True)
            t=p+v*(sortie+j*.62)+u*s*(l*.633+.68)-Y*.244
            groupe(g,t,a,(2.73,r.uniform(1.566,3.749),2.29),r,r.random()>.65)
    resurgences(g,vasques,eau,appuis)
    g.ajouter(cle,vasques,eau,appuis)
    eperons(g)
    # Pierres de rive et lisière au bas du sentier. La voie d'embarquement
    # sud et le tour du tronc restent dégagés.
    for j in range(35):
        angle=tau*j/35.
        if 62.<angle*180/pi<102.: continue
        p=COEUR+radial(angle)*r.uniform(14.773,15.46)
        s=r.uniform(.427,2.342)
        # Le dernier bloc à l'est affleurait dans la ligne de mise à l'eau.
        # Reculer son flanc en gardant le tirage des autres bouquets.
        if j==6: p-=Z*1.164
        groupe(g,p-Y*(.26*s),angle,(s,s*r.uniform(.521,1.173),s*.629),r,s>1.68 and j%2==0)
    # La direction de la vue depuis le seuil justifie le bosquet suspendu de gauche.
    for deg,w,h,e in [(38,8.277,19.5,9.),(126,7.925,12.,7.),(165,9.55,9.1,6.6),
                      (185,7.761,9.2,10.64),(324,5.76,8.7,7.91),(257,7.22,7.,7.14)]:
        a=deg*pi/180
        groupe(g,rive(a)-radial(a)*5.237-Y*.16,a+pi,(w,h,e),r,True)


def corniches(sortie):
    g=Fabrique("Corniches","rovia",sortie)
    calcaire(g)
    mousse(g)
    remise(g)
    ecrin(g)
    g.finir(COEUR+Y*14.,53.)
