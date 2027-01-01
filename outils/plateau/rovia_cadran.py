"""Le cadran des passes. Chambre des poids, escalier ajouré et galerie haute."""
from fabrique_blender import *
from rovia_cadran_plan import FUT, VIS, HAUT, PARVIS, FOND, BAIES
from rovia_huis import mur_perce
from rovia_palais import balconnet, colonne, lucarne, portail, stores, toit
from rovia_ramees import ramee, poterie
from gradins_blender import gradins, balustrade, parcours

PIERRE="ecd8b7"
TRAVERTIN="dec8a4"
SCELLEMENT="9d8b7d"
SEL="fff4d8"
PONANT="305a70"
EMAUX="367976"
DORURE="fac265"
TERRACOTTA="ae4c31"
CERISE="7a332c"
SAFRAN="ecb368"
NOIX="59332a"
COQUE="3c3438"
PLOMB="4c524f"
NUIT="213852"
LAIT="f4e3bf"

def roue(g):
    o=g.lot("rouage_des_passes","RouageDesPasses","Mouvement",True)
    p=X*0.
    # Les cinq branches se raccordent au cercle de laiton. La lune se
    # déplace dans l'anneau sombre, en face d’une flèche émaillée.
    disque(o,p,Z,.27,.25,DORURE,LAITON,18)
    disque(o,Z*.132,Z,.191,.076,PONANT,ÉMAIL,20)
    o.boule(Z*.205,(.119,.119,.084),DORURE,LAITON,14,7)
    for r,ep in [(1.116,.047),(1.189,.028),(1.983,.061),(2.107,.023)]:
        anneau(o,p,X,Y,r,ep,DORURE,LAITON,64)
    for j in range(5):
        a=pi*.5+tau*j/5
        u=X*cos(a)+Y*sin(a)
        v=Z.cross(u)
        o.poutre(p,u*1.17,.094,DORURE,LAITON,.061)
        for s in (-1,1):
            o.courbe([u*.33,u*.943+v*s*.112,u*1.229+v*s*.446,
                      u*1.777+v*s*.381,u*1.964],.047,DORURE,LAITON,7)
        o.boule(u*1.158+Z*.022,(.127,.127,.072),EMAUX,ÉMAIL,10,5)
    for j in range(60):
        a=j*tau/60
        u=X*cos(a)+Y*sin(a)
        o.bloc(u*2.091,(.125,.129,.124),"d19141",LAITON,(u,Z.cross(u),Z))
    q=p+Z*.154
    for s in (-1,1):
        a=q+X*.137*s+Y*.312
        b=q+X*.061*s+Y*2.628
        o.poutre(a,b,.06,DORURE,LAITON)
        o.face([q,a,b,q+Y*3.358],DORURE,LAITON)
        o.courbe([b,b+X*s*.211-Y*.162,q+Y*3.358],.057,DORURE,LAITON,6)
    o.poutre(q,q-Y*2.263,.148,DORURE,LAITON)
    disque(o,q-Y*2.111,Z,.338,.123,SEL,GRÈS,24)
    disque(o,q-Y*2.111+Z*.061+X*.104,Z,.271,.07,PONANT,ÉMAIL,24)
    g.ajouter("rouage_des_passes",o)


def astrolabe(o,p,u,v):
    # Le repère d'en haut figure une jonction de deux cours d'eau.
    for r,h,d,ton,mat in [(4.124,.301,.0,TRAVERTIN,GRÈS),(3.864,.123,.193,PONANT,ÉMAIL),
                          (3.398,.087,.266,NUIT,ÉMAIL),(2.485,.076,.321,EMAUX,ÉMAIL)]:
        disque(o,p+v*d,v,r,h,ton,mat,64)
    for r in (3.992,3.717,3.455,2.608,2.386,1.346):
        anneau(o,p+v*.367,u,Y,r,.054,DORURE,LAITON,64)
    for j in range(24):
        a=tau*j/24
        n=u*sin(a)+Y*cos(a)
        m=u*cos(a)-Y*sin(a)
        q=p+v*.363
        col=SEL if j%2 else DORURE
        o.poutre(q+n*2.719,q+n*(3.125 if j%2 else 3.281),.102 if j%2 else .171,col,GRÈS)
        if j%2==0:
            t=q+n*3.03
            for s in (-1,1):
                o.poutre(t+n*.243,t-m*s*.142,.094,DORURE,LAITON)
        t=q+n*3.829
        disque(o,t,v,.105,.113,CERISE if j%6 else SEL,ÉMAIL,9)
        for k in (-1,0,1):
            a1=a+k*tau/72
            t=q+(u*sin(a1)+Y*cos(a1))*2.321
            disque(o,t,v,.042,.083,SEL,GRÈS,6)
    for s in (-1,1):
        n=u*s
        o.courbe([p+v*.397+n*.073-Y*.91,p+v*.397+n*.262,
                  p+v*.397+n*.644+Y*.339,p+v*.397+n*.42+Y*.764],
                 .084,"8bdccc",ÉMAIL,8)


def embrasure(o,p,u,v,w,h):
    """Ecoinçon des deux côtés d'une fenêtre ouverte sur la rampe."""
    r=w*.5
    a=p+Y*(h-r)
    for s in (-1,1):
        q=a+v*.296*s
        cintre(o,q,u,v,r,r,.164,.174,SEL,GRÈS,n=13,claveaux=True,cle=.066)
        for k in (-1,1):
            o.bloc(q+u*(r+.069)*k-Y*(h-r)*.5,(.138,h-r,.167),SEL,GRÈS,equerre(u))
        # Deux demi-écoinçons en retrait dans la feuillure.
        for j in range(14):
            b1=j*pi/14
            b2=(j+1)*pi/14
            l=a+u*(r*cos(b1))+Y*(r*sin(b1))
            t=a+u*(r*cos(b2))+Y*(r*sin(b2))
            b=q+u*(r if j<7 else -r)+Y*r
            o.face([l+v*.296*s,t+v*.296*s,b],PIERRE,GRÈS)
            if s==1:
                o.face([l-v*.296,t-v*.296,t+v*.296,l+v*.296],TRAVERTIN,GRÈS)
    o.bloc(p-Y*.08,(w+.438,.182,.844),SEL,GRÈS,equerre(u))


def email_des_heures(o,p,u,v,rayon,quart,phase,voile=False):
    """Les quatre quarts du jour se lisent depuis les deux volées du palier."""
    from incrustations import Marqueterie

    r=rayon
    ciel,astre,mer=[
        ("397798","ffe0a6","235467"),("276d88","ffbe50","205478"),
        ("9d4552","ffa047","482d52"),("21345b","fbf1db","131e43"),
    ][quart%4]
    disque(o,p+v*.019,v,r,.055,PIERRE,GRÈS,32)
    a=Marqueterie(o,p+v*.047,DORURE,u,Y,v,pas=.003)
    def t(x,y):return (u*x+Y*y)*r
    a.bague(r*.963,r*.963,1,n=36,ton=ciel,mat=ÉMAIL)
    a.bague(r*.979,r*.062,2,n=36)
    a.bague(r*.853,r*.015,2,n=36)
    # La position de l’astre et la phase des ondes suivent le tour du puits.
    longitude=(quart*4+phase+.5)*tau/16.
    centre=t(-.445*cos(longitude),.127+.309*sin(longitude*.5))
    if voile:centre=t(.417,.403)
    a.bague(r*.218,r*.218,3,centre=centre,n=24,ton=astre,mat=ÉMAIL)
    if quart%4==3:
        a.bague(r*.192,r*.192,4,centre=centre+t(.083,.075),n=24,ton=ciel,mat=ÉMAIL)
    elif not voile:
        for i in range(8):
            angle=tau*i/8+longitude
            a.eclat(centre+a.axe(angle)*(.275*r),angle,.041*r,.018*r,astre,4)
    for k in range(3):
        y=-.176-k*.191
        x=(.756,.654,.51)[k]
        vague=[t(x*(j/8.-1.),y+.061*sin(j*pi/4.+longitude)) for j in range(17)]
        a.ruban(vague,.065*r,mer if k!=1 else EMAUX,5,bord=.014*r)
    if voile:
        a.facette([t(-.673,-.071),t(-.431,-.276),t(.284,-.276),t(.53,-.071)],DORURE,8)
        a.facette([t(-.62,-.09),t(-.428,-.228),t(.265,-.228),t(.455,-.09)],CERISE,9)
        a.ruban([t(-.116,-.081),t(-.116,.764)],.02*r,NOIX,10,bord=.006*r)
        a.facette([t(-.145,.653),t(-.545,.025),t(-.145,.025)],SEL,11)
        a.facette([t(-.083,.528),t(-.083,.016),t(.335,.016)],SAFRAN,11)
        a.facette([t(-.098,.757),t(-.098,.637),t(.164,.701)],CERISE,11)
    # Les quatre émaux de la bordure se remplissent au fil des volées.
    for i in range(4):
        angle=pi*.5+(i-1.5)*.381
        a.eclat(a.axe(angle)*(.831*r),angle,.073*r,.071*r,SEL if i<=phase else PONANT,13)


def rose_du_retour(o,p,u,v,n):
    """En face du paysage, l’aiguille progresse d’un seizième de tour par volée."""
    from incrustations import Marqueterie

    axes=equerre(u)
    couleur=(PONANT,EMAUX,"862f31",NUIT)[n//4%4]
    o.bloc(p+v*.019,(1.089,1.346,.058),TRAVERTIN,GRÈS,axes)
    o.bloc(p+v*.052,(1.014,1.263,.043),couleur,ÉMAIL,axes)
    a=Marqueterie(o,p+v*.075,DORURE,u,Y,v,pas=.003)
    a.bague(.47,.47,1,ton=NUIT,mat=ÉMAIL,n=32)
    a.bague(.48,.027,2,n=32)
    for signe in (-1,1):
        for i in range(4):
            q=u*((i-1.5)*.216)+Y*(signe*.546)
            a.eclat(q,0.,.078,.044,SEL if i<=n//4 else DORURE,2)
    for i in range(16):
        angle=i*tau/16
        b=a.axe(angle)
        if i%4==0:
            a.eclat(b*.249,angle,.181,.076,DORURE,4)
        else:
            a.eclat(b*.374,angle,.054,.023,SEL,3)
    angle=pi*.5-n*tau/16
    axe=a.axe(angle)
    a.eclat(axe*.204,angle,.229,.072,CERISE,6)
    a.eclat(-axe*.143,angle,.156,.051,SEL,7)
    a.bague(.066,.066,8,n=12)
    disque(o,p+v*.113,v,.038,.033,PONANT,ÉMAIL,10)


def jalons(o,q,u,v,i):
    # Le panneau est ancré dans un trumeau, au-delà des baies.
    for k in range(VIS.tours):
        n=k*4+i
        h=n*VIS.levee
        a=q-v*.29+Y*(1.794+h)
        email_des_heures(o,a+u*VIS.rayon,-u,-v,.718,k,i)
        if n<4*VIS.tours-1:
            rose_du_retour(o,a-u*VIS.rayon+Y*VIS.levee,-u,-v,n+1)
    if i==3:
        # Le grand émail sur le quai marque la porte en dessous des fenêtres.
        email_des_heures(o,q+v*.29+Y*4.113+u*.536,u,v,2.218,1,3,voile=True)


def faces(g,o,c,p,r):
    h=HAUT-FUT[1]
    # Chaque fenêtre suit sa volée. L’allège au-dessus des marches met
    # les ouvertures à vue et une lisse protège le bas de chaque travée.
    cote=5.874
    for i,(u,v) in enumerate(((X,Z),(Z,-X),(-X,-Z),(-Z,X))):
        q=p+v*cote
        axes=equerre(u)
        trous=[]
        if i==3:
            # La première marche se rejoint depuis le quai oriental.
            trous.append((-VIS.rayon,2.526,0.,4.18))
            b=q-u*VIS.rayon+v*.38
            for s in (-1,1):
                colonne(o,b+u*(1.412*s),3.181,.239,PIERRE,False)
            cintre(o,b+Y*3.165,u,v,1.228,1.081,.336,.51,SEL,GRÈS,18,cle=.221,claveaux=True)
            lanterne(o,b+Y*4.947+v*.339,u,1.287)
            o.poutre(b+Y*5.342,b+Y*5.342+v*.416,.082,COQUE,FER)
            g.eclairer(b+Y*4.66+v*.621,"ffbb58",5.,1.414)
        for j in range(VIS.tours):
            h0=(4*j+i)*VIS.levee
            for k in (-1,0,1):
                x=k*1.995
                # Le cadran prend la place du registre supérieur au nord.
                if i==2 and j==2:continue
                y=h0+VIS.levee*(.5-x/(VIS.giron*VIS.marches))+.864
                w=1.316
                haut=min(3.616,h-y-.533)
                if haut<1.484:continue
                b=q+u*x+Y*y
                trous.append((x,w,y,y+haut))
                embrasure(o,b,u,v,w,haut)
                c.bloc(b+Y*.23,(w,.486,.086),TRAVERTIN,PLEIN,axes)
                for t in (.178,.438):
                    o.poutre(b-u*.711+Y*t,b+u*.711+Y*t,.046,EMAUX,FER)
                if (i+j+k)%3==0:
                    a=b+v*.524
                    o.bloc(a,(1.674,.21,.391),TRAVERTIN,BLOC,axes)
                    ramee(g,a+v*.213,atan2(u.z,u.x),r,(2*j+i+2*k)%6,.719,.92,214)
        mur_perce(o,c,q,u,12.338 if i%2==0 else 11.132,h-.32,.58,trous,
                  "d9ae89" if i%2 else "efca9b")
        for s in (-1,1):
            a=p+v*5.962+u*5.497*s
            o.bloc(a+Y*(h-.632)*.5,(.624,h-.632,.687),PIERRE,GRÈS,axes)
            for k in range(7):
                b=a+Y*(.362+k*.709)
                o.bloc(b,(.789,.688,.821),r.choice([SEL,PIERRE,TRAVERTIN]),BLOC,axes)
            for y in (5.192,14.536,23.88,33.224,h-.771):
                o.bloc(a+Y*y,(.856,.318,.941),SEL,GRÈS,axes)
                o.bloc(a+Y*(y-.309),(.706,.197,.846),PONANT,ÉMAIL,axes)
        for y in (.322,h-1.065,h-.638):
            for x1,x2 in ([(-2.992,6.07)] if i==3 and y<1. else [(-6.07,6.07)]):
                o.bloc(q+u*(x1+x2)*.5+Y*y+v*.363,(x2-x1,.512 if y<1. else .231,.266),SEL,GRÈS,axes)
        jalons(o,q,u,v,i)
        if i==2:
            b=q+v*.381+Y*25.232
            astrolabe(o,b,u,v)
            g.eclairer(b+v*4.25,"ffc788",9.267,2.315)


def contrepoids(o,c,p):
    # La garde du cylindre évite de s'engager sous le contrepoids au sol.
    disque(c,p+Y*.601,Y,2.838,1.208,PIERRE,PLEIN,28)
    for r,y,h,col in [(2.919,.118,.236,SCELLEMENT),(2.567,.342,.216,PIERRE),
                      (2.321,.652,.411,COQUE),(2.556,.921,.127,EMAUX),(2.392,1.086,.199,DORURE)]:
        disque(o,p+Y*y,Y,r,h,col,GRÈS,28)
    for j in range(4):
        t=p+radial(j*pi/2)*1.726
        a=t+Y*(3.74+4.138*j)
        b=t+Y*42.18
        for s in (-1.,1.):
            u=radial(j*pi/2+.5*pi)
            o.fut(a+u*s*.289,b+u*s*.289,.027,.027,"905933",BOIS,7)
        disque(o,a,Y,.431,2.372,COQUE,FER,18)
        for y in (-1.133,-.84,.821,1.12):
            disque(o,a+Y*y,Y,.469,.133,DORURE,LAITON,18)
        disque(o,b,radial(j*pi/2),.438,.254,NOIX,BOIS,18)
    for y in (1.41,9.653,18.479,30.19,40.186):
        t=p+Y*y
        disque(o,t,Y,.44,.574,PONANT,ÉMAIL,18)
        anneau(o,t,X,Z,.973,.063,DORURE,LAITON,36)
        for a in range(6):
            u=radial(a*pi/3)
            o.poutre(t,t+u*.961,.092,DORURE,LAITON)
        if y>3.:
            anneau(o,t,X,Y*.717+Z*.697,1.164,.049,SEL,GRÈS,37)
            anneau(o,t,Z,Y*.673-X*.739,1.271,.043,DORURE,LAITON,37)
            o.boule(t+Z*.667+Y*.685,(.173,.173,.173),TERRACOTTA,ÉMAIL,10,6)
    o.fut(p+Y*.131,p+Y*43.734,.139,.114,DORURE,LAITON,11)


def montee(g,o,c,p):
    pts=[point(*v) for v in VIS.parcours(*FUT)][:-1]
    trajet=gradins(o,c,pts,VIS.largeur,teinte=PIERRE,nez=SEL,socle=TRAVERTIN,
                   bas=None,hauteur=VIS.hauteur+.0001,bord=.091)
    # La main courante suit l'angle intérieur même au retour du dernier tour.
    balustrade(o,c,trajet,-1.035,pierre=SCELLEMENT,metal=PONANT,main=DORURE,
               rythme=2.286)
    for i,(b,n,t) in enumerate(trajet):
        if i%3: continue
        if not i:
            # La tête de la première volée reste ouverte au niveau du sol.
            o.bloc(b+X*.722-Y*.128,(1.443,.249,2.19),TRAVERTIN,BLOC)
        if i==len(trajet)-1:continue
        coin=b+n.normalized()*1.467
        debut=coin+Y*1.164
        bout=debut-n.normalized()*.287
        o.poutre(debut,bout,.061,NOIX,BOIS)
        lanterne(o,bout+Y*.351,t,.813,"ffebac")
        if i%6==0:
            g.eclairer(bout-n.normalized()+Y*1.54,"ffbd7d",6.4,1.874)
        if i:
            # Consoles sous les paliers, vers les pilastres d'angle.
            o.poutre(coin-Y*2.186,b-n*.737-Y*.433,.191,SCELLEMENT,GRÈS,.261)
    for j in range(4):
        u=radial(j*pi/2)
        q=p+u*3.012+u.cross(Y)*3.012
        h=HAUT-FUT[1]
        o.fut(q,q+Y*h,.17,.157,TRAVERTIN,GRÈS,10)
        for k in range(1,8):
            disque(o,q+Y*((h*k/8)-.457),Y,.223,.171,EMAUX,ÉMAIL,12)
        # Goussets du vide central et sablières du dernier palier.
        b=q+Y*(h-.499)
        o.poutre(b,b-u*6.024,.218,NOIX,BOIS,.32)


def galerie(g,o,c,p,r):
    h=HAUT-FUT[1]
    a=p+Y*h
    # Le débouché est à l'est. Le palier posé par gradins tient entre
    # x=3,179 et 5,393 dans l'angle. Pas de dalle à travers la dernière volée.
    bas,haut=VIS.rayon-.5*VIS.largeur,VIS.rayon+.5*VIS.largeur
    def pan(x1,x2,z1,z2,ep=.506):
        w,d=x2-x1,z2-z1
        b=a+X*(x1+x2)*.5+Z*(z1+z2)*.5
        for lot in o,c:
            lot.bloc(b-Y*(ep*.5),(w,ep,d),PIERRE,BLOC)
        nx,nz=ceil(w/1.316),ceil(d/1.316)
        for i in range(nx):
            for j in range(nz):
                q=a+X*(x1+(i+.5)*w/nx)+Z*(z1+(j+.5)*d/nz)
                o.bloc(q,(w/nx-.018,.033,d/nz-.018),
                       r.choice(["efe0c7","d9c6a9","d5c3a9","e9d8bd"]),BLOC)
    # Quatre côtés du puits de lumière. Laisser le dernier coude en
    # continuité avec la marche finale. Un rail ceint la trémie côté est.
    # Le dernier palier passe sous la rive nord. À cet aplomb la
    # dalle s'amincit entre les deux poutres pour conserver 2,15 m libres.
    pan(-6.537,6.537,-6.537,-bas-.27,.183)
    pan(-6.537,-bas,-bas-.27,bas)
    pan(-6.537,bas,bas,6.537)
    sortie=VIS.rayon-VIS.demi_palier
    pan(bas,6.537,sortie,6.537)
    pan(haut,6.537,-bas-.27,sortie)
    def garde(points,decor=False):
        balustrade(o,c,list(parcours(points)),0.,pierre=PIERRE,
                   main=EMAUX if decor else NOIX,metal=DORURE,rythme=3.149)
    def q(x,z):return a+X*x+Z*z
    # Une seule ligne autour du vide. Chaque angle porte un potelet unique.
    garde([q(bas,bas),q(-bas,bas),q(-bas,-bas-.27),q(haut,-bas-.27),q(haut,sortie)])
    for j in range(4):
        u=radial(pi*.5*j)
        v=u.cross(Y)
        b=a+v*6.389
        garde([b-u*6.347,b+u*6.347],True)
        axes=equerre(u)
        for y,saillie,ep,col in [(-.262,.0,.216,SEL),(-.492,-.114,.119,EMAUX),(-.711,-.268,.252,PIERRE)]:
            o.bloc(b+Y*y+v*saillie,(12.812+saillie*2,ep,.391),col,GRÈS,axes)
        for k in range(-4,5):
            t=b+u*k*1.354
            o.bloc(t-Y*1.091,(.339,.713,.411),SEL,GRÈS,axes)
            if k==0:
                # Fenêtre sur le canal. La jardinière prend appui sur la
                # corniche, sous la ligne de vue depuis la baie centrale.
                bac=t+v*.284-Y*.203
                o.bloc(bac,(3.174,.247,.468),EMAUX,GRÈS,axes)
                o.bloc(bac+Y*.109,(3.221,.056,.494),DORURE,LAITON,axes)
                for signe in (-1,1):
                    o.poutre(bac+u*signe*1.216-Y*.117+v*.159,
                             t+u*signe*1.216-Y*.687,.085,SEL,GRÈS)
                ramee(g,bac+Y*.126,atan2(u.z,u.x),r,(j*4)%6,.989,1.045,342)
            elif k%3==0:
                ramee(g,t+v*.241+Y*.844,atan2(u.z,u.x),r,(j*4+k)%6,1.088,1.829,342)
        for k in (-1,1):
            t=b+u*k*4.141-v*.349
            lanterne(o,t+Y*1.517,u,1.156)
            o.poutre(t+Y*.234,t+Y*1.209,.077,COQUE,FER)
        # Arcade à trois baies sous la voûte du mouvement.
        for k in range(3):
            t=b-v*.87+u*(k-1)*3.68
            cintre(o,t+Y*3.484,u,v,1.63,1.553,.241,.494,SEL,GRÈS,n=16,claveaux=True,cle=.168)
            if k==1:cintre(o,t+Y*3.484,u,v,1.845,1.78,.114,.614,PONANT,ÉMAIL,n=22)
        for k in range(3):
            t=b-v*.87+u*(k-1.5)*3.68
            colonne(o,t,3.519,.25,SEL,False)
            c.fut(t,t+Y*3.483,.241,.231,PIERRE,PLEIN,9)
            if k==0 or (j!=2 and k==2):
                poterie(g,c,t+v*.452-u*.412,atan2(u.z,u.x),r,1.324,(j+k+2)%5)
        for y,ep,large,col in [(5.197,.412,.787,TRAVERTIN),(5.491,.213,1.087,PIERRE),(5.689,.16,1.231,SEL)]:
            o.bloc(b+Y*y-v*.87,(11.17+large,ep,large),col,GRÈS,axes)
    for k in (-1,1):
        a1=a-X*5.511+Z*5.505*k
        o.poutre(a1+Y*4.912,a1+X*11.023+Y*4.912,.284,NOIX,BOIS)
    o.bloc(a+Y*5.894,(12.863,.226,12.863),NOIX,BOIS)
    c.bloc(a+Y*5.894,(12.863,.226,12.863),NOIX,PLEIN)


def lanterneau(o,c,p,r,rayon,levee,cuivre=False):
    """Quatre croupes de chêne, épis de faîtage et calotte octogonale."""
    tuile="53867e" if cuivre else TERRACOTTA
    mat=CUIVRE if cuivre else TUILE
    cote=rayon*.281
    # Recouvrement débordant sur la rangée précédente et arêtiers de cuivre.
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        axes=equerre(u)
        o.bloc(p+v*(rayon-.144),(2*rayon,.281,.274),NOIX,BOIS,axes)
        for k in range(16):
            q=p+u*(k-7.5)*rayon*.119
            o.poutre(q+v*(rayon-.037)-Y*.051,
                     q+v*(rayon-1.024)-Y*.56,.126,NOIX,BOIS,.18)
        def ligne(t):
            d=rayon*(1.-t)+cote*t
            a=p+Y*(t**1.34*levee)+v*d
            return a-u*d,a+u*d
        for k in range(10):
            a,b=ligne(k/10.)
            f,g=ligne((k+1)/10.)
            o.face([a,b,g,f],melange(tuile,r.uniform(.849,1.103)),mat)
            o.poutre(a,b,.068,melange(tuile,.864),mat,.099)
            o.poutre(b,g,.16,DORURE if cuivre else "ce7346",LAITON if cuivre else TUILE)
            c.face([a,b,g,f],PIERRE,PLEIN)
    # Tout le poids de la petite couronne porte sur la plateforme haute.
    a=p+Y*levee
    o.bloc(a,(2*cote+.239,.321,2*cote+.239),PIERRE,GRÈS)
    ht=cote*1.287
    for j in range(8):
        d=(j+.5)*pi*.25
        u=radial(d)
        v=Y.cross(u)
        q=a+u*(cote*.868)
        b=q+v*(.36*cote)
        o.fut(b,b+Y*ht,.124,.088,SEL,GRÈS,9)
        cintre(o,q+Y*(ht-.317*cote),v,u,cote*.279,cote*.304,.116,.221,PIERRE,GRÈS,n=9)
    o.boule(a+Y*(ht*.529),(.316,.508,.316),SAFRAN,LAMPE,12,6)
    b=a+Y*ht
    disque(o,b,Y,cote*1.119,.267,TRAVERTIN,GRÈS,8)
    o.fut(b,b+Y*3.298,cote*1.184,.114,tuile,mat,8)
    o.fut(b+Y*3.021,b+Y*4.77,.079,.049,DORURE,LAITON,10)
    o.boule(b+Y*3.479,(.202,.202,.202),DORURE,LAITON,12,6)
    # Girouette de barque découpée dans une tôle.
    d=b+Y*4.185
    for s in (-1,1):
        m=d+Z*.046*s
        o.face([m-X*.786+Y*.099,m-X*.476-Y*.123,m+X*.671-Y*.123,
                m+X*.951+Y*.197,m+X*.263,m-X*.237],DORURE,LAITON)
        o.face([m+Y*.093,m+Y*.657,m+X*.399+Y*.093],DORURE,LAITON)


def cloche(o,p,r,h):
    """Profil tourné autour de l'axe du battant, ouvert au-dessous."""
    profils=[(1.,.0),(1.009,.039),(.978,.11),(.889,.158),(.724,.309),
             (.654,.47),(.601,.726),(.533,.913),(.43,.974),(.167,1.)]
    for (a,y),(b,z) in zip(profils,profils[1:]):
        o.fut(p+Y*y*h,p+Y*z*h,a*r,b*r,"a76938",LAITON,32,False)
        if y in (.11,.726,.913):
            anneau(o,p+Y*y*h,X,Z,r*a,r*.042,DORURE,LAITON,32)
    disque(o,p+Y*h,Y,.19*r,.062,NOIX,BOIS,18)
    o.fut(p-Y*.091,p+Y*(h+.189),.062,.062,COQUE,FER,10)
    o.boule(p-Y*.069,(.148,.201,.148),COQUE,FER,9,6)


def vigie(g,o,c,p,r):
    """La loge ouverte de la place garde des passages d’au moins deux mètres."""
    for s in (-1,1):
        for k in (-1,1):
            b=p+X*3.021*s+Z*2.166*k
            colonne(o,b,3.951,.331,PIERRE,False)
            c.fut(b,b+Y*3.963,.4,.341,SEL,PLEIN,10)
    for i in range(4):
        u=radial(.5*pi*i)
        v=u.cross(Y)
        l,d=(3.021,2.166) if i%2==0 else (2.166,3.021)
        q=p+v*d
        axes=equerre(u)
        cintre(o,q+Y*3.824,u,v,l-.322,1.167,.497,.634,PIERRE,GRÈS,n=18,claveaux=True,cle=.132)
        o.bloc(q+Y*5.389,(l*2+.811,.647,.744),TRAVERTIN,BLOC,axes)
        for s in (-1,1):
            t=q+u*(l-.174)*s
            o.bloc(t+Y*13.966,(.424,16.973,.564),PIERRE,GRÈS,axes)
            if i%2==0:
                o.poutre(t+Y*5.347,t+Y*4.046+u*.739*s,.19,NOIX,BOIS)
        for j in range(3):
            y=6.522+j*4.982
            for k in (-1,1):
                b=q+u*k*l*.383+Y*y
                lucarne(o,b,u,1.356 if i%2==0 else .981,3.19,EMAUX,r,3,o)
            if j==0:
                balconnet(o,o,q+Y*6.112,u,2*l-.514,r,3)
                for k in range(-1,2):
                    ramee(g,q+Y*7.067+v*.994+u*k*1.372,i*pi*.5,r,1 if k else 4,1.032,.987,301)
        # Chaque baie traversante se détache du toit à croupes.
        a=q+Y*22.533
        for k in (-1,1):
            b=a+u*(l-.341)*k
            o.bloc(b+Y*2.11,(.674,4.23,.742),SEL,GRÈS,axes)
        colonne(o,a,3.12,.226,PIERRE,False)
        for k in (-1,1):
            b=a+u*k*(l-.284)*.5
            cintre(o,b+Y*3.079,u,v,(l-.787)*.5,1.159,.318,.476,SEL,GRÈS,n=14)
        o.bloc(a+Y*4.594,(l*2+.144,.572,.739),PIERRE,BLOC,axes)
    for y,m,ep,col in [(5.481,.5,.518,SEL),(5.874,.319,.123,EMAUX),(10.573,.221,.186,TRAVERTIN),
                        (15.571,.25,.226,SEL),(20.35,.227,.162,SEL),(21.916,.463,.586,PIERRE),
                        (22.347,.617,.213,DORURE),(27.327,.576,.364,TRAVERTIN),(27.592,.812,.166,SEL)]:
        o.bloc(p+Y*y,(6.042+m,ep,4.332+m),col,GRÈS)
    o.bloc(p+Y*13.864,(6.041,16.327,4.331),"ffdfb4",CHAUX)
    c.bloc(p+Y*13.896,(6.171,17.334,4.459),SEL,PLEIN)
    cloche(o,p+Y*24.152,1.323,2.686)
    o.bloc(p+Y*27.021,(.584,.477,4.611),COQUE,BOIS)
    lanterneau(o,c,p+Y*27.861,r,3.67,4.72)
    lanterne(o,p+Y*4.178,X,1.433,"ffe5ad")
    o.fut(p+Y*4.612,p+Y*5.54,.063,.063,COQUE,FER,9)
    g.eclairer(p+Y*4.133,"ffbd5b",7.411,1.876)


def maisons_de_rive(g,o,c,p,w,d,n,k,r):
    """Deux maisons de la place ouvrent leur portique sur le bassin."""
    from rovia_yofel import cypres
    h=5.13+n*3.897
    blanc=["fff2d6","e5bea0"][k]
    teinte=[PONANT,CERISE][k]
    # Rez-de-chaussée sous les arcades, passages ouverts à leurs deux bouts.
    mur=p+Z*1.376
    for lot in o,c:
        lot.bloc(mur+Y*2.568,(w,5.136,d-2.752),TRAVERTIN,BLOC)
        lot.bloc(p+Y*(5.124+h)*.5,(w,h-5.124,d),blanc,CHAUX)
    face=p-Z*(d*.5-2.752)
    portail(o,o,face-Z*.028,-X,1.861,3.717,teinte,r)
    for s in (-1,1):
        a=face+X*w*.285*s
        lucarne(o,a+Y*.831,-X,1.563,2.526,teinte,r,0,o)
        t=face+X*w*.139*s-Z*.57+Y*3.614
        o.poutre(t+Y*.325,t+Y*.325+Z*.578,.081,COQUE,FER)
        lanterne(o,t,X,1.208,"ffdb8d")
        if s==1:
            g.eclairer(t-Z*.547,"ffc376",5.342,2.256)
    nombre=4 if k==0 else 3
    pas=(w-.846)/nombre
    for i in range(nombre+1):
        a=p+X*(i-nombre*.5)*pas-Z*(d*.5-.342)
        colonne(o,a,3.263,.259,SEL,False)
        c.fut(a,a+Y*3.253,.284,.244,PIERRE,PLEIN,9)
        if i<nombre:
            q=a+X*pas*.5+Y*3.196
            cintre(o,q,X,Z,pas*.5-.213,1.617,.323,.646,SEL,GRÈS,n=16,claveaux=True)
            cintre(o,q-Z*.316,X,Z,pas*.5-.327,1.503,.136,.144,teinte,ÉMAIL,n=16)
    for i in range(4):
        u=radial(pi*.5*i)
        v=u.cross(Y)
        l,prof=(w,d) if i%2==0 else (d,w)
        q=p+v*prof*.5
        axes=equerre(u)
        for s in (-1,1):
            t=q+u*(l*.5-.174)*s
            o.bloc(t+Y*(h+5.137)*.5,(.364,h-5.128,.327),PIERRE,GRÈS,axes)
        nb=nombre if i%2==0 else 2
        for j in range(n):
            b=q+Y*(5.138+3.897*j)
            o.bloc(b,(l+.36,.228,.38),SEL,GRÈS,axes)
            if j%2==k and i==2:
                balconnet(o,o,b+Y*.353,u,l-.789,r,3 if k else 4)
                for m in range(5):
                    ramee(g,b+u*l*.19*(m-2)+v*.949+Y*1.372,i*pi*.5,r,
                          (m+j+4)%6,1.118,1.297,236)
            for m in range(nb):
                a=b+u*((m-(nb-1)*.5)*(l-1.024)/nb)
                mode=3 if j==n-1 else (0 if j%2==0 and l/nb>3.1 else 1)
                lucarne(o,a+Y*.547,u,1.428,2.694,teinte,r,mode,o if i==2 or j==0 else None)
        o.bloc(q+Y*(h-.33),(l+.861,.441,.772),SEL,GRÈS,axes)
        for m in range(ceil(l/.647)):
            t=q+v*.214+Y*(h-.737)+u*(m-(ceil(l/.647)-1)*.5)*.633
            o.bloc(t,(.249,.493,.287),TRAVERTIN,GRÈS,axes)
    # Un toit en retrait dégage les deux angles plantés de la terrasse.
    toit(o,o,p+Y*h,X,w,d,3.11,r,"ba5335" if not k else "994431",bool(k),blanc,contact=c)
    for s in (-1,1):
        q=p+X*s*(w*.5-.7)-Z*(d*.5-.478)+Y*h
        disque(o,q+Y*.627,Y,.747,1.641,TRAVERTIN,BLOC,12)
        disque(o,q+Y*1.436,Y,.835,.183,SEL,GRÈS,12)
        cypres(g,q+Y*1.411,.77*s,(.729,.811+(.244 if (s==1)==bool(k) else 0.),.729),1 if s<0 else 2)


def guilde(g,o,c,p,r):
    """Les trois retraits d'une maison de métiers au bord de la rue du sud."""
    from rovia_yofel import cypres
    for j,(bas,h,w,d) in enumerate([(0.,15.283,11.731,14.772),(15.283,11.778,9.876,10.741),
                                     (27.061,7.621,7.468,7.393)]):
        a=p+Y*bas+Z*(j*.685)
        for lot in o,c:
            lot.bloc(a+Y*h*.5,(w,h,d),("e4ccb4","f3ddae","f7e5cd")[j],CHAUX)
            lot.bloc(a+Y*(h-.091),(w+.865,.182,d+.865),SEL,BLOC)
        for i in range(4):
            u=radial(i*.5*pi)
            v=u.cross(Y)
            axes=equerre(u)
            l,prof=(w,d) if i%2==0 else (d,w)
            q=a+v*prof*.5
            nb=(3 if i%2==0 else 4) if j==0 else 2
            if j==0 and i in (0,2):
                portail(o,o,q,u,2.233,3.674,EMAUX,r)
                stores(o,q+Y*3.927,u,4.236,1.64,TERRACOTTA,r,.476)
                for s in (-1,1):
                    poterie(g,c,q+v*.812+u*3.362*s,i*pi*.5,r,1.352,2 if s>0 else 3)
            for m in range(4-j):
                y=h*m/(4-j)
                t=q+Y*y
                for n in range(nb):
                    if m==0 and j==0 and i in (0,2) and n==1:continue
                    b=t+u*(n-(nb-1)*.5)*(l-.717)/nb
                    lucarne(o,b+Y*.68,u,1.469 if j==0 else 1.901,2.51,EMAUX,r,3 if j else m%2,o if m==0 else None)
                if m==1 and i in (2,1):
                    balconnet(o,o,t+Y*.178,u,l*.787,r,j)
                    for n in (-1,1):
                        ramee(g,t+u*n*(l*.281)+v*.933+Y*1.228,i*pi*.5,r,2 if n>0 else 0,1.716,1.319)
            for s in (-1,1):
                o.bloc(q+u*(l*.5-.331)*s+Y*h*.5,(.511,h,.456),SEL,BLOC,axes)
            o.bloc(q+Y*(h-.471),(l+.611,.1,.521),EMAUX,ÉMAIL,axes)
        if j==0:
            b=a-Z*(d*.5-.644)+Y*h
            for s in (-1,1):
                cypres(g,b+X*4.974*s,j+s,(.896,1.154,.896),2)
                disque(o,b+X*s*4.974+Y*.317,Y,.792,.651,TRAVERTIN,BLOC,12)
            for k in range(-2,3):
                ramee(g,b+X*k*1.941-Z*1.162+Y*.641,pi,r,(k+4)%6,1.114,2.203,317)
    lanterneau(o,c,p+Y*34.787+Z*1.37,r,4.269,4.192)


def cadran(sortie,controle=None):
    g=Fabrique("Cadran004","rovia",sortie)
    r=g.r
    cle="tour_des_heures"
    o=g.lot(cle,"CadranDesPasses")
    c=g.contact(cle,"Cadran")
    p=point(*FUT)
    roue(g)
    # La découpe du plan retrouve le sol au pied de la première volée.
    o.bloc(p-Y*.096,(11.17,.238,11.17),TRAVERTIN,BLOC)
    c.bloc(p-Y*.096,(11.17,.215,11.17),TRAVERTIN,PLEIN)
    faces(g,o,c,p,r)
    contrepoids(o,c,p)
    montee(g,o,c,p)
    galerie(g,o,c,p,r)
    lanterneau(o,c,p+Y*(HAUT-FUT[1]+6.063),r,6.617,3.911,True)
    g.ajouter(cle,o,c)
    pivot=p-Z*(5.874+.381+.62)+Y*25.232
    cle2="loge_des_cloches"
    o=g.lot(cle2,"LogeDesCloches")
    c=g.contact(cle2,"Loge")
    vigie(g,o,c,point(*PARVIS),r)
    g.ajouter(cle2,o,c)
    cle3="rives_du_bassin"
    o=g.lot(cle3,"MaisonsDeLaPlace")
    c=g.contact(cle3,"MaisonsDeLaPlace")
    for x,y,z,w,d,n,k in BAIES:
        maisons_de_rive(g,o,c,point(x,y,z),w,d,n,k,r)
    guilde(g,o,c,point(*FOND),r)
    g.ajouter(cle3,o,c)
    if controle is not None:
        controle(g)
        return
    g.finir(tuple(p+Y*22.),113.,roues={cle:["rouage_des_passes","RouageDesPasses",*pivot,pi,-tau/360.]})
