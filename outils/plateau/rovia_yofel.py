"""Yofel · depuis les chaînes du ponton jusqu'aux verrières du logis nord."""
from fabrique_blender import *
from rovia_ogives import *
from rovia_pilotis import passerelle,pieu,ACAJOU,CIRE,SABLE,TECK
from rovia_ponts import paves
from rovia_palais import pampre, FLEURS
from rovia_corniches import groupe
from relief_jeu import Relief

CENTRE=point(2610.,10.,2690.)
MARCHE="e1dfdc"
GRANIT="b1b1b8"
BLEU="1c73eb"
AZUR="326493"
CUIVRE_BRUN="644737"
LUMIERE="ffbd73"
CYAN="8ddfff"
HAIE=["386a55","29624e","4c7f54","324f3d","458061"]
ECAILLE="c6d1d1"
REZ=10.14
HAUT=18.41


def pose(g,modele,p,u=X,e=1.,limite=0):
    g.pose("yofel_pierre",modele,p,atan2(u.z,u.x),e,limite)


def bleue(o,p,u,e=1.):
    """Lanterne en verre soufflé, arêtes de fonte et médaillons facettés."""
    debut=len(o.uv2)
    v=u.cross(Y)
    for h,h1,a,b,col,m in [(-.661,-.499,.031,.199,FER_DORE,LAITON),
                            (-.498,-.376,.209,.378,FER_NOIR,FER),
                            (-.375,-.334,.387,.374,FER_DORE,LAITON),
                            (-.334,.311,.336,.428,BLEU,LAMPE),
                            (.31,.379,.458,.471,FER_NOIR,FER),
                            (.379,.441,.498,.51,FER_DORE,LAITON),
                            (.439,.663,.511,.147,LEAD,ARDOISE),
                            (.663,.797,.152,.041,FER_NOIR,FER)]:
        o.fut(p+Y*h*e,p+Y*h1*e,a*e,b*e,col,m,6,True,angle=pi/6)
    for j in range(6):
        a,b=[radial(k*pi/3+pi/6) for k in (j,j+1)]
        m=(a+b).normalized()
        t=Y.cross(m)
        c=p+m*.361*e
        o.poutre(p+a*.362*e-Y*.388*e,p+a*.461*e+Y*.354*e,.052*e,FER_NOIR,FER)
        o.face([c+t*.124*e,c+Y*.292*e,c-t*.124*e,c-Y*.298*e],CYAN,LAMPE)
        for k in (-1,1):
            o.courbe([c-t*.147*e,c+Y*.262*e*k,c+t*.147*e],.021*e,FER_DORE,LAITON,5)
    anneau(o,p+Y*.817*e,u,Y,.111*e,.023*e,FER_NOIR,FER,13)
    for i in range(debut,len(o.uv2)):
        if o.uv2[i][0]==LAMPE: o.uv2[i]=(LAMPE,-13.)


def lampion(g,o,c,p,u,e=1.,azur=False):
    a=p+Y*4.09*e
    for y,h,ray,fin,mat,col in [(0.,.25,.331,.321,GRÈS,NACRE),(.235,.2,.26,.211,FER,FER_NOIR),
                (.412,.324,.213,.122,LAITON,FER_DORE),(.71,3.54,.135,.091,FER,FER_NOIR)]:
        o.fut(p+Y*y*e,p+Y*(y+h)*e,ray*e,fin*e,col,mat,12)
    for t,b in [(.74,.162),(1.282,.154),(3.133,.148),(3.829,.158),(4.187,.183)]:
        disque(o,p+Y*t*e,Y,b*e,.09*e,OR,LAITON,13)
    o.boule(a+Y*.327*e,(.136*e,.191*e,.136*e),FER_DORE,LAITON,11)
    axe=u,Y,u.cross(Y)
    bras=.762 if azur else 1.
    o.courbe([a+u*x*e*bras+Y*y*e for x,y in [(-.231,.0),(.0,.0),(.313,.021),(.746,.128),
                    (1.123,.139),(1.418,.062),(1.544,-.046),(1.539,-.249),(1.472,-.307),(1.373,-.294)]],
              .066*e,FER_NOIR,FER,8,lisser=True)
    anneau(o,a+(u*.428-Y*.356)*e*bras,u,Y,.392*e*bras,.032*e,FER_NOIR,FER,21)
    anneau(o,a+(u*.421-Y*.354)*e*bras,u,Y,.211*e*bras,.033*e,FER_DORE,LAITON,17)
    b=a+u*(1.404*e*bras)-Y*(1.118*e)
    if azur:
        # Deux maillons en sens contraire au pied de la volute.
        anneau(o,b+Y*.767*e,u.cross(Y),Y,.117*e,.021*e,FER_NOIR,FER,11)
        bleue(o,b,u,e*.738)
    else:
        o.poutre(b+Y*.463*e,b+Y*.829*e,.039,FER_NOIR,FER)
        lanterne(o,b,u,e*1.536,"ffd695")
    g.eclairer(b,CYAN if azur else LUMIERE,e*(8.1 if azur else 7.6),2.412 if azur else 1.821,.137)
    c.fut(p,a,.219*e,.161*e,FER_NOIR,PLEIN,9)


def terrasse(o,c,p,w,d,profondeur,col=GRANIT,dalle=MARCHE):
    o.bloc(p-Y*profondeur*.5,(w,profondeur-.022,d),col,BLOC)
    o.bloc(p-Y*.169,(w+.276,.302,d+.212),ECAILLE,GRÈS)
    paves(o,p,X,w+.298,d+.239,dalle,.663)
    # La face d'appui déborde la maçonnerie. Reculer la contremarche
    # cachée pour que la capsule monte sans buter sur le bord du palier.
    c.bloc(p-Y*profondeur*.5,(w-1.1,profondeur,d-1.742),MARCHE)
    pale(c,p,X,-Z,w+.274,d-.911,MARCHE)


def escalier(o,c,a,b,w,n,u=X,lisse=True,bas=True,haut=True):
    """Première et dernière marche à la hauteur des deux trottoirs."""
    v=(b-a)
    v.y=.0
    delta=v.length
    v.normalize()
    if bas: ruban(c,a-v*.882,a,u,w,MARCHE,PLEIN)
    ruban(c,a,b,u,w,MARCHE,PLEIN)
    if haut: ruban(c,b,b+v*.94,u,w,MARCHE,PLEIN)
    axes=(u,Y,v)
    for i in range(n):
        q=a.lerp(b,(i+.5)/n)
        h=(q.y-a.y)+.567
        o.bloc(q-Y*h*.5,(w+.064,h,delta/n+.014),GRANIT,BLOC,axes)
        o.bloc(q-Y*.06,(w+.136,.119,delta/n+.088),MARCHE,GRÈS,axes)
        if i%6==0:
            o.bloc(q-v*(delta/n*.475)-Y*.008,(w+.086,.031,.066),FER_DORE,LAITON,axes)
    if not lisse: return
    for s in (-1.,1.):
        q=a+u*s*(w*.5+.293)
        f=b+u*s*(w*.5+.293)
        for y,ep,t,ton in [(.424,1.117,.616,NACRE),(1.023,.21,.76,IVOIRIN)]:
            o.poutre(q+Y*y,f+Y*y,ep,ton,GRÈS,t)
        c.poutre(q+Y*.417,f+Y*.417,1.16,NACRE,PLEIN,.63)
        for j in range(5):
            p=q.lerp(f,j*.25)
            o.bloc(p+Y*.591,(.869,1.338,.978),ALBATRE,GRÈS,axes)
            o.bloc(p+Y*1.316,(.943,.174,1.057),NACRE,GRÈS,axes)
            o.fut(p+Y*1.411,p+Y*1.62,.276,.163,NACRE,GRÈS,8)
            o.boule(p+Y*1.735,(.218,.286,.218),ALBATRE,GRÈS,10,6)


def ponton(g):
    o=g.lot("jetee","JeteeDesBrumes")
    c=g.contact("jetee","Jetee")
    r=g.r
    a=point(2610.,1.43,2920.)
    # Les barges ont la place de tourner contre les deux appontements.
    # Entre les deux, resserrer sur la passerelle, avec vue sur les reflets.
    planches=("a56e50","b37754","bc875d","a96d4e","c48b63","a3785b")
    for debut,fin,largeur,arche,pas in [(2.941,-7.664,7.5,.0,5.305),
              (-7.664,-57.242,3.98,.058,3.81),(-57.242,-66.901,7.5,.0,4.83)]:
        passerelle(o,c,a+Z*debut,a+Z*fin,largeur,r,arche,True,pas,True,largeur>4.,
                   planches,.281,2.184)
    for s in (-1,1):
        for z in (-7.664,-57.242):
            q=a+Z*z
            cable(o,q+X*3.661*s+Y*.919,q+X*1.903*s+Y*.891,.121,.046,CORDAGE,11,2)
            c.poutre(q+X*3.661*s+Y*.791,q+X*1.903*s+Y*.791,.179,ACAJOU,PLEIN,.098)
    # Le dernier retour de la barque remonte au centre du ponton.
    bas=point(2606.93,1.136,2931.86)
    pied=point(2606.344,.971,2933.625)
    passerelle(o,c,pied,bas,3.6,r,bordure=False,piquets=False)
    passerelle(o,c,bas,a+Z*2.67,3.6,r,bordure=False,piquets=False)
    for s in (-1.,1.):
        for j in range(14):
            p=a+X*s*1.875-Z*(7.664+49.578*j/13.)
            q=p+X*s*.061
            for lot in o,c:
                lot.fut(q-Y*2.52,q+Y*1.162,.227,.189,"975b3c",TRONC,12)
            for k in range(4):anneau(o,q+Y*(.739+.066*k),X,Z,.197,.038,"d4ab72",BOIS,13)
            disque(o,q+Y*1.171,Y,.173,.024,"b48152",BOIS,12)
            if j<13:
                b=q-Z*(49.578/13.)
                cable(o,q+Y*.888,b+Y*.878,.247,.057,"bd975c",15,3)
                c.poutre(q+Y*.792,b+Y*.792,.253,ACAJOU,PLEIN,.082)
        for k in range(3):
            q=a+X*s*3.72+Z*(2.94-k*5.302)
            anneau(o,q+Y*.446,X,Z,.176,.048,CORDAGE,BOIS,11)
            for i in range(3):anneau(o,q+Y*(.769+i*.059),X,Z,.159,.036,"c6a575",BOIS,11)
    # Le pied en pierre élargit la gauche. Les consoles descendent jusqu'aux
    # deux ducs-d'albe du débarcadère, visibles depuis le côté de la barque.
    t=a-X*4.596-Z*12.678
    for lot in o,c:
        lot.bloc(t+X*.837-Y*.197,(3.776,.383,2.496),ACAJOU,BOIS)
        for k in (-1,1):
            lot.fut(t-X*.377+Z*.971*k-Y*3.04,t-X*.377+Z*.971*k+Y*.092,.247,.211,ACAJOU,TRONC,11)
    for k in range(7):
        o.bloc(t+X*.837+Z*.344*(k-3)+Y*.018,(3.772,.101,.331),TECK[k],BOIS)
    lampion(g,o,c,t+Y*.067,X,.921,True)
    # La lanterne à émail bleu et son reflet servent d'amer.
    palier=point(2610.,2.511,2845.68)
    escalier(o,c,a-Z*66.734,palier+Z*3.68,7.53,7)
    terrasse(o,c,palier,27.866,7.489,3.526)
    bas=palier-Z*3.681
    b=point(2610.,3.711,2830.)
    f=point(2610.,10.143,2804.84)
    escalier(o,c,bas,b,15.92,9,haut=False)
    escalier(o,c,b,f,15.92,43,bas=False)
    terrasse(o,c,point(2610.,REZ,2796.155),44.,17.776,2.111)
    for s in (-1.,1.):
        lampion(g,o,c,palier+X*s*10.686+Z*1.752,-X*s,1.22)
        p=point(2610.,REZ,2796.155)+X*s*10.638+Z*6.112
        lampion(g,o,c,p,-X*s,1.382)
        for j in range(5):
            q=point(2610.,3.711+1.285*j,2830.-5.043*j)+X*s*(10.85+.451*j)
            o.bloc(q,(5.+j,5.673,5.482),NACRE,BLOC)
            o.bloc(q+Y*2.861,(5.531+j,.641,5.76),IVOIRIN,GRÈS)
            c.bloc(q,(5.+j,6.11,5.418),NACRE)
            cypres(g,q+Y*3.021,.17*j,(.942,1.164,.962),j%3)
    g.ajouter("jetee",o,c)




def pin(g,i):
    o=g.lot("jardin_blanc","Cypres%d"%i,"Vert sombre",True)
    r=Random(5500+i*911)
    h=[8.636,11.346,12.631][i]
    e=[1.431,1.116,1.218][i]
    a=X*0.
    o.fut(a-Y*.181,a+Y*h,.237,.061,"674d35",TRONC,9)
    # Les rameaux et les écailles sont deux objets de la même banque.
    # Garder le pied des branches sur le fût et lever les branches vers le haut.
    f=g.lot("jardin_blanc","CanopCypres%d"%i,"Vert sombre",True)
    from rovia_canopee import feuillage
    for j in range(24):
        t=j/24
        b=a+Y*(1.051+(h-1.157)*t)
        w=e*(1.-t)**.591*(.673+.462*sin(t*pi))
        for k in range(8):
            u=radial(j*1.181+k*.785)
            q=b+u*w*.442
            v=u.cross(Y)
            largeur=w*r.uniform(.321,.584)
            longueur=r.uniform(.713,1.31)
            fin=q+u*.247*w+Y*(h*.087)
            teinte=melange(HAIE[(i+k%3)%len(HAIE)],r.uniform(.853,1.263))
            o.fut(b-Y*.223,fin,.051*(1.-t*.432),.011,"674e3d",TRONC,5)
            n=(u+Y*r.uniform(.046,.542)+v*r.uniform(-.249,.272)).normalized()
            direction=(.281*u+Y).normalized()
            feuillage(f,q,n,v,direction*longueur/max(.273,largeur),max(.31,largeur),
                      teinte,1,.269)
            if (j+k)%2==0:
                d=(.053*u+Y-v*.183).normalized()
                feuillage(f,fin-u*.084,(n-v*.317).normalized(),
                          v,d*1.723,largeur*.823,r.choice(HAIE),0,.193)
    g.ajouter("jardin_blanc",o,f)


def cypres(g,p,a,e,k):
    for modele in ["Cypres","CanopCypres"]:
        g.pose("jardin_blanc",modele+str(k),p,a,e)


def parterre(g,i):
    o=g.lot("jardin_blanc","Parterre%d"%i,"Roseraie",True)
    r=Random(44117+761*i)
    couleur=["f5ebd2","96bded","de8686","adb8fa"][i]
    o.bloc(Y*.286,(3.814,.576,1.827),NACRE,BLOC)
    o.bloc(Y*.517,(3.998,.137,2.067),ALBATRE,GRÈS)
    o.bloc(Y*.599,(3.659,.069,1.832),"624836",BOIS)
    for j in range(5):
        for k in range(2):
            q=Y*.799+X*(j-2)*.691+Z*(k-.5)*.81
            o.boule(q,(.604,.39,.61),r.choice(HAIE),TRONC,7,5)
    for j in range(141):
        a=X*r.uniform(-1.861,1.86)+Z*r.uniform(-.931,.936)
        q=a+Y*r.uniform(.923,1.296)
        if abs(a.z)>.64: q-=Y*.186
        b=radial(2.4*j)
        v=b.cross(Y)
        feuille(o,q-Y*.172,b*.296+Y*.236,v*.173,r.choice(HAIE))
        if j%2!=1: continue
        rosace(o,q+Y*.083,v,(Y-b*.573).normalized(),r.uniform(.086,.176),melange(couleur,r.uniform(.79,1.279)),PETALE,6)
    g.ajouter("jardin_blanc",o)


def bibliotheque(g):
    for j in range(3): pin(g,j)
    for j in range(4): parterre(g,j)
    # Trois traceries de fenêtre, deux couleurs d'âtre pour chacune.
    for j,(w,h,b) in enumerate([(1.79,1.981,1.186),(2.921,3.717,2.786),(3.471,6.422,3.678)]):
        for k in range(2):
            o=g.lot("yofel_pierre","Baie%d%d"%(j,k),"Remplages",True)
            fenetre(o,X*0,X,w,h,b,k,(j+k)%4)
            g.ajouter("yofel_pierre",o)
    o=g.lot("yofel_pierre","Colonne","Remplages",True)
    colonne(o,X*0.,4.763,.331,IVOIRIN,True)
    g.ajouter("yofel_pierre",o)
    o=g.lot("yofel_pierre","Pointe","Lucarnes et fleurons",True)
    pinacle(o,X*0.,1.569,10.36)
    g.ajouter("yofel_pierre",o)
    o=g.lot("yofel_pierre","Balustre","Promenades hautes",True)
    o.bloc(Y*.132,(3.621,.273,.554),NACRE,GRÈS)
    o.bloc(Y*1.24,(3.624,.213,.623),IVOIRIN,GRÈS)
    for j in range(7):
        a=X*.517*(j-3)
        for z,r0,r1,h in [(.249,.149,.154,.146),(.393,.149,.091,.314),
                           (.697,.092,.183,.284),(.969,.178,.121,.092),(1.05,.157,.181,.126)]:
            o.fut(a+Y*z,a+Y*(z+h),r0,r1,ALBATRE,GRÈS,7)
    g.ajouter("yofel_pierre",o)
    o=g.lot("yofel_pierre","Grille","Jardins",True)
    ferronnerie(o,X*0,X,4.522,2.22)
    g.ajouter("yofel_pierre",o)
    o=g.lot("yofel_pierre","Lucarne","Lucarnes et fleurons",True)
    o.bloc(Y*1.763-Z*.981,(2.431,3.455,2.117),ALBATRE,BLOC)
    fenetre(o,Z*.069+Y*.184,X,1.287,1.77,1.062,True,1)
    o.face([Y*3.411-X*1.218+Z*.118,Y*3.411+X*1.218+Z*.118,Y*5.165+Z*.118],ALBATRE,GRÈS)
    for s in (-1.,1.):
        q=Y*3.314+X*s*1.407+Z*.285
        o.poutre(q,Y*5.211+Z*.285,.143,IVOIRIN,GRÈS,.228)
        o.face([q,q-Z*4.,Y*5.211+Z*.285-Z*4.,Y*5.211+Z*.285],TOITS[1],ARDOISE)
    g.ajouter("yofel_pierre",o)
    for j in range(2):
        o=g.lot("yofel_pierre","Meneau%d"%j,"Remplages",True)
        y=0.
        for k in range(5):
            if k in (0,1,2,4): o.bloc(Y*(.133+y),(3.21,.233,.738),NACRE,GRÈS)
            w=1.392-.086*k
            o.bloc(Y*(y+2.199),(w,4.463,w),ALBATRE,GRÈS)
            for a,l,d,t in [(3.996,.199,.613,NACRE),(4.101,.113,.793,IVOIRIN),
                            (4.257,.22,.741,ALBATRE),(4.406,.113,.993,IVOIRIN)]:
                o.bloc(Y*(a+y),(w+d,l,w+d),t,GRÈS)
            y+=4.432
        if j==1: pinacle(o,Y*y,1.381,6.416)
        g.ajouter("yofel_pierre",o)


def parapet(g,o,c,p,u,l,cloture=False):
    nom="Grille" if cloture else "Balustre"
    w=4.522 if cloture else 3.618
    n=max(1,int(round(l/w)))
    for i in range(n):
        q=p+u*l*((i+.5)/n-.5)
        pose(g,nom,q,u,(l/n/w,1.,1.),441)
    for j in (0,n):
        q=p+u*l*(j/n-.5)
        h=2.41 if cloture else 1.38
        o.bloc(q+Y*.5*h,(.834,h,.893),ALBATRE,GRÈS,equerre(u))
        o.bloc(q+Y*h,(.971,.193,1.022),NACRE,GRÈS,equerre(u))
        disque(o,q+Y*(h+.193),Y,.326,.219,IVOIRIN,GRÈS,12)
        o.boule(q+Y*(h+.433),(.236,.303,.236),FER_DORE,LAITON,11,7)
    c.bloc(p+Y*h*.5,(l+.621,h,.545),ALBATRE,PLEIN,equerre(u))


def toit_pentu(g,o,p,u,w,d,h,n,teinte):
    v=u.cross(Y)
    # Le faîtage suit le côté d. Des lucarnes posées sur les versants en
    # masquent le raccord avec les ailes, les crochets sont de vrais reliefs.
    a=p+Y*h
    w*=.5
    d*=.5
    for s in (-1.,1.):
        q=p+u*w*s
        o.face([q-v*d,q+v*d,a+v*d,a-v*d],teinte,ARDOISE)
        for j in range(n+1):
            t=v*d*(2*j/n-1.)
            o.poutre(q+t,a+t,.12,LEAD,CUIVRE)
            if j%2==1 and j>1 and j<n-1:
                pose(g,"Lucarne",q+t-u*s*1.343+Y*.213,-v*s,1.14)
        q=p+v*s*d
        o.face([q-u*w,q+u*w,q+Y*h],ALBATRE,CHAUX)
        for b in (-1.,1.):
            o.poutre(q+u*(w+.216)*b-Y*.198+v*s*.082,q+Y*(h+.137)+v*s*.082,.394,NACRE,GRÈS,.452)
            o.poutre(q+u*(w+.278)*b+Y*.273+v*s*.125,q+Y*(h+.683)+v*s*.132,.231,IVOIRIN,GRÈS,.486)
    o.poutre(a-v*(d+.378),a+v*(d+.378),.373,LEAD,CUIVRE)


def grand_portail(o,c,p):
    u,v=X,Z
    r=3.339
    h=6.779
    b=p+Y*h
    # Deux portes sculptées, ogive à plusieurs voussures et oculus supérieur.
    verriere(o,p+v*.106,X,r,4.77,h,"493c45",BOIS)
    for t,col in [(0.,LEAD),(.361,ALBATRE),(.707,IVOIRIN),(1.061,NACRE),(1.387,ALBATRE)]:
        arc(o,b+v*(.27+.653*t),u,v,r+t,4.77+1.481*t,.312,.652,col,19)
        for s in (-1.,1.):
            q=p+v*(.291+.649*t)+u*s*(r+.162+t)
            colonne(o,q,h,.177,col,False)
            o.bloc(q+Y*.218,(.513,.438,.718),NACRE,GRÈS)
    for s in (-1.,1.):
        q=p+u*s*r*.5+v*.181
        o.taille_douce(q+Y*3.321,(r-.049,6.624,.209),"694239",BOIS,coupe=.063)
        for k in range(2):
            a=q+Y*(1.674+3.243*k)+Z*.131
            o.taille_douce(a,(r-.544,2.939,.184),"966044",BOIS,coupe=.063)
            o.taille_douce(a+Z*.108,(r-1.046,2.466,.094),"673d34",BOIS,coupe=.046)
            for i in (-1.,1.):
                o.bloc(a+X*i*1.147+Z*.161,(.071,2.617,.066),OR,LAITON)
                o.bloc(a+Y*i*1.273+Z*.166,(2.248,.064,.076),OR,LAITON)
            rosace(o,a+Z*.173,X,Y,.716,FER_DORE,LAITON,9)
        t=p+X*.476*s+Y*1.713+Z*.553
        disque(o,t,Z,.231,.11,FER_NOIR,FER,14)
        anneau(o,t+Z*.122-Y*.148,X,Y,.18,.044,OR,LAITON,18)
        for k in range(4):
            q=p+u*(.235+.791*k)*s+v*.369+Y*6.491
            disque(o,q,Z,.063,.149,OR,LAITON,10)
    q=b+Y*1.594+Z*.409
    rose(o,q,X,1.446,9)
    c.bloc(p+Y*3.513+Z*.43,(6.656,7.038,1.015),LEAD)



def logis(g):
    cle="logis_nord"
    o=g.lot(cle,"LogisNord")
    c=g.contact(cle,"LogisNord")
    p=point(2610.,HAUT,2690.)
    # Le parvis se termine au pied du grand portail, sur le même axe que la jetée.
    terrasse(o,c,p-Z*21.274,94.82,73.678,8.723)
    q=p-Z*34.922
    o.bloc(q+Y*17.863,(35.819,35.832,62.219),ALBATRE,CHAUX)
    c.bloc(q+Y*17.863,(35.819,35.832,62.219),NACRE)
    for y,h,saillie,col in [(.768,1.535,.621,NACRE),(1.78,.41,.731,IVOIRIN),(12.817,.752,.669,NACRE),
                            (13.339,.297,1.163,ALBATRE),(30.43,.471,.643,NACRE),(33.918,.844,.77,NACRE),
                            (34.671,.519,1.273,IVOIRIN),(35.523,1.,1.41,JOINT)]:
        o.bloc(q+Y*y,(35.831+saillie,h,62.238+saillie),col,GRÈS)
    grand_portail(o,c,p-Z*3.823)
    toit_pentu(g,o,q+Y*35.827,X,39.792,65.561,16.217,16,TOITS[2])
    for s in (-1.,1.):
        f=q+Z*31.138*s
        o.bloc(f+Y*35.431+Z*s*1.12,(39.011,.877,2.117),ALBATRE,GRÈS)
        rose(o,f+Y*26.061+Z*s*.364,X*s,5.923,14)
        q0=f+Y*39.621+Z*1.788*s
        anneau(o,q0,X,Y,2.462,.217,NACRE,GRÈS,34)
        trefle(o,q0,X*s,Z*s,2.232,"efa968")
        for t in (-1.,1.):
            for i in range(2):
                k=f+X*t*(8.376+i*5.61)+Z*.151*s
                pose(g,"Baie21",k+Y*2.091,X*s,(.97,.949,1.))
                pose(g,"Baie21",k+Y*15.346,X*s,(1.13,1.441,1.3))
            a=f+X*t*16.314+Z*.869*s
            # Les pinacles campent autour de la grande rose, distincts des
            # quatre tours aux angles des deux ailes.
            o.fut(a,a+Y*36.743,2.163,1.844,ALBATRE,GRÈS,8)
            for y in (1.304,12.531,17.619,26.716,34.587,36.62):
                disque(o,a+Y*y,Y,2.284,.441,NACRE,GRÈS,8)
            for i in range(4):
                t0=radial(pi*i*.5)
                v=t0.cross(Y)
                b=a+v*1.884+Y*26.961
                pose(g,"Baie00",b,t0,(.69,1.53,.614))
                o.poutre(a+v*2.317+Y*36.511,a+v*2.317+Y*38.194,.392,ALBATRE,GRÈS)
            # Les meneaux et la couverture de ces pinacles se poursuivent
            # dans les volumes de la galerie sud (Loggias004).
            c.fut(a,a+Y*36.743,2.181,1.946,ALBATRE,PLEIN,8)
        for k in range(9):
            b=f+X*(k-4)*1.384+Y*14.533+Z*.137*s
            pose(g,"Baie01",b,X*s,(.574,1.392,.619))
    for s in (-1.,1.):
        u=-Z*s
        v=X*s
        a=q+v*17.952
        for j in range(9):
            f=a+u*(j-4)*6.566
            pose(g,"Baie2%d"%(1 if j%4 else 0),f+Y*19.081,u,(1.267,1.141,1.))
            pose(g,"Baie1%d"%(j%2),f+Y*9.471,u,(1.32,1.196,1.))
            pose(g,"Baie11",f+Y*1.937,u,(1.197,.86,.969))
            a0=f+u*3.219
            pose(g,"Meneau1",a0,u,(1.,1.532,1.613))
        lampion(g,o,c,p+v*5.719+Z*2.202,-X*s,1.476)
        for i in range(3):
            a=p+v*(6.71+i*4.043)+Z*6.159
            g.pose("jardin_blanc","Parterre%d"%((i+2)%4),a,.0,1.,256)
            c.bloc(a+Y*.321,(4.,.624,1.849),NACRE)
        for x,w in [(14.178,9.592),(38.138,16.727)]:
            parapet(g,o,c,p+v*x+Z*15.291,X,w)
        parapet(g,o,c,p+v*46.931+Z*5.633,Z,17.181)
    g.ajouter(cle,o,c)


def chapiteaux(g):
    # Deux profils. Les tours du fond portent les flèches les plus hautes,
    # les donjons du lac laissent passer la lumière du levant.
    for k in range(2):
        o=g.lot("quatre_tours","TourIvoire%d"%k,"Les quatre angles",True)
        r=13.773 if not k else 10.214
        n=12
        h=23.738 if k==0 else 34.515
        o.fut(-Y*2.84,Y*h,r,r,ALBATRE,CHAUX,n,True,angle=pi/n)
        for a,b,w,e,col in [(-2.,1.141,1.061,1.053,GRANIT),(1.13,1.481,1.071,1.067,NACRE),
                            (1.459,1.998,1.073,1.012,IVOIRIN),(6.332,6.941,1.034,1.053,NACRE),
                            (6.914,7.137,1.054,1.056,IVOIRIN),(h-3.,h-2.37,1.018,1.064,NACRE),
                            (h-2.37,h-1.82,1.091,1.127,ALBATRE),(h-.963,h-.566,1.107,1.131,NACRE),
                            (h-.562,h+.263,1.154,1.177,IVOIRIN)]:
            o.fut(Y*a,Y*b,r*w,r*e,col,GRÈS,n,True,angle=pi/n)
        for j in range(n):
            angle=j*tau/n
            u=radial(angle)
            v=u.cross(Y)
            q=v*r*cos(pi/n)
            t=radial(angle+pi*.5+pi/n)*r
            o.fut(t,t+Y*h,.763,.482,IVOIRIN,GRÈS,8)
            for f in (2.,6.638,h-2.93):
                o.fut(t+Y*f,t+Y*(f+.377),.823,.863,NACRE,GRÈS,8)
            for i in range(5):
                o.bloc(q+Y*(h-1.459)+u*(i-2)*r*.089+v*.763,(.416,.718,1.489),NACRE,GRÈS,(u,Y,v))
            if k==0:
                q0=q+Y*2.338+v*.09
                verriere(o,q0,u,1.639,1.716,1.69,"688099",ÉMAIL,12)
                arc(o,q0+Y*1.69,u,v,1.619,1.692,.319,.72,IVOIRIN)
                for s in (-1.,1.):
                    colonne(o,q0+u*1.784*s,1.726,.186,NACRE,False)
            if j%2==0:
                f=t*1.065+Y*(h+.17)
                pinacle(o,f,1.414,7.184 if not k else 9.437)
        fleche(o,Y*(h+.198),1.136*r,11.733 if k==0 else 19.391,n,("343847","394153")[k],pi/n)
        g.ajouter("quatre_tours",o)


def tour(g,c,p,k):
    g.pose("quatre_tours","TourIvoire%d"%k,p)
    rayon=13.773 if k==0 else 10.214
    c.fut(p-Y*2.121,p+Y*24.,rayon,rayon,IVOIRIN,PLEIN,12,True,angle=pi/12)
    for j in range(12):
        u=radial(j*pi/6.)
        v=u.cross(Y)
        a=p+v*(rayon*cos(pi/12)+.014)
        pose(g,"Baie2%d"%(0 if j%4==0 else 1),a+Y*8.116,u,((1.353 if k==0 else .927),1.154,1.))
        if k:
            pose(g,"Baie1%d"%(j%2),a+Y*22.14,u,(1.,1.214,1.))


def aile(g,s):
    r=g.r
    cle="aile_ouest" if s<0 else "aile_est"
    o=g.lot(cle,"AileOuest" if s<0 else "AileEst")
    c=g.contact(cle,"RempartOuest" if s<0 else "RempartEst")
    p=CENTRE+X*57.032*s
    # Cinq niveaux, deux ailes de gabarit commun et des retours au nord.
    q=p-Z*2.84
    H=22.161
    o.bloc(q+Y*H*.5,(21.083,H,123.511),ALBATRE,CHAUX)
    c.bloc(q+Y*H*.5,(21.233,H,123.656),ALBATRE)
    for j in range(6):
        w=1.328 if j in (0,5) else .42
        o.bloc(q+Y*4.432*j,(21.073+w,.364,123.518+w),NACRE,GRÈS)
    for m in (-1.,1.):
        u=-Z*m*s
        v=u.cross(Y)
        b=q+v*10.547
        for i in range(18):
            a=b+u*(i-8.5)*5.753
            for j in range(5):
                f=a+Y*(.774+j*4.432)
                for k in (-1.,1.):
                    pose(g,"Baie0%d"%(r.random()>.361),f+u*1.168*k,u,(.887,.979,.743))
            pose(g,"Meneau%d"%(1 if i%3==0 else 0),a+u*2.876+v*.123,u,(.788,1.,.839))
            if i%3!=0:
                for k in range(3):
                    g.pose("treilles","Glycine%d"%((i+k)%5),a+u*(k-1)*1.399+Y*8.91+v*.427,
                           atan2(u.z,u.x),1.49,268)
        # Vitres saillantes et avancées qui interrompent les longues ailes.
        for j in (1,5,11,15):
            a=b+u*(j-8.)*5.753+v*1.147
            o.fut(a-Y*.317,a+Y*16.118,3.664,3.664,ALBATRE,GRÈS,8,True,angle=pi/8)
            c.fut(a,a+Y*16.118,3.712,3.712,ALBATRE,PLEIN,8,True,angle=pi/8)
            for l in (-1,0,1):
                u0=radial(atan2(u.z,u.x)+pi*.25*l)
                f=a+u0.cross(Y)*3.392
                pose(g,"Baie11",f+Y*1.749,u0,(.666,.747,.791))
                pose(g,"Baie10",f+Y*8.052,u0,(.672,.834,.721))
            disque(o,a+Y*16.16,Y,3.86,.571,NACRE,GRÈS,8)
            fleche(o,a+Y*16.469,4.161,5.234,8,TOITS[2],pi/8)
    toit_pentu(g,o,q+Y*H,X,22.452,123.621,8.412,22,TOITS[3])
    tour(g,c,p+Z*60.981,0)
    tour(g,c,p-Z*65.237,1)
    q=CENTRE+X*36.973*s-Z*56.322
    o.bloc(q+Y*12.628,(39.62,25.256,21.368),IVOIRIN,BLOC)
    c.bloc(q+Y*12.628,(39.57,25.273,21.497),ALBATRE)
    toit_pentu(g,o,q+Y*25.399,Z,22.319,39.361,8.316,10,TOITS[0])
    for v in (Z,-Z):
        u=Y.cross(v)
        for j in range(6):
            a=q+v*10.739+u*(j-2.5)*5.446
            for k in range(3):
                pose(g,"Baie1%d"%(int(r.random()<.563)),a+Y*(1.726+7.61*k),u)
            pose(g,"Meneau0",a+u*2.726,u,(.839,1.151,1.137))
    g.ajouter(cle,o,c)



def jardin(g):
    cle="jardin_yofel"
    o=g.lot(cle,"JardinDesBains")
    c=g.contact(cle,"JardinDesBains")
    p=point(2610.,REZ,2690.)
    r=g.r
    t=Relief(g.cible)
    # Quatre paliers, trois volées. Les grilles ne coupent pas la vue centrale.
    terrasse(o,c,p+Z*81.187,18.066,58.448,.419)
    for s in (-1,1):
        bord=p+X*(s*9.033)+Z*81.187
        for lot in (c,o):
            ruban(lot,bord-X*s*.15,bord+X*s*.84-Y*.156,Z,58.076,NACRE,GRÈS)
    escalier(o,c,p+Z*52.666,point(2610.,12.826,2731.24),16.763,17)
    terrasse(o,c,point(2610.,12.826,2729.631),22.,3.533,3.012)
    escalier(o,c,point(2610.,12.826,2728.018),point(2610.,15.583,2718.436),16.59,17)
    terrasse(o,c,point(2610.,15.583,2716.761),22.,3.663,5.914)
    escalier(o,c,point(2610.,15.583,2715.082),point(2610.,HAUT,2705.38),16.426,18)
    # Éviter la répétition des grandes dalles. Les arcs du parvis développent
    # la forme circulaire des roses du portail.
    for j in range(14):
        q=p+Z*(54.027+3.908*j)+Y*.019
        for s in (-1,1):
            o.bloc(q+X*s*6.919,(.136,.032,3.906),AZUR,ÉMAIL)
            o.bloc(q+X*s*7.134,(.054,.031,3.907),FER_DORE,LAITON)
            o.bloc(q+X*s*8.112,(1.563,.087,3.886),NACRE,GRÈS)
    for dz,k in [(62.,8),(91.44,12)]:
        q=p+Z*dz+Y*.037
        for radius,ep,col in [(5.416,.169,JOINT),(4.267,.212,AZUR),(3.926,.074,FER_DORE),(2.161,.067,FER_DORE)]:
            anneau(o,q,X,Z,radius,ep*.338,col,ÉMAIL,60)
        rosace(o,q+Y*.016,X,Z,3.479,"6b95a9",ÉMAIL,k)
    for s in (-1.,1.):
        # Deux promenoirs longent les portes. Les garde-corps ajourés
        # donnent jour sur les plantations en contrebas.
        terrasse(o,c,p+X*s*24.947+Z*40.318,26.739,46.269,.433)
        x=24.414*s
        escalier(o,c,p+X*x+Z*57.761,p+X*x+Y*4.091+Z*41.426,8.514,26)
        terrasse(o,c,p+X*x+Y*4.091+Z*38.827,12.612,5.447,4.396)
        escalier(o,c,p+X*x+Y*4.091+Z*36.213,p+X*x+Y*(HAUT-REZ)+Z*15.246,8.514,26)
        for n in (-1.,1.):
            for j in range(7):
                m=p+X*(x+7.86*n)+Z*(20.826+6.483*j)
                g.pose("jardin_blanc","Parterre%d"%((j+2)%4),m,pi*.5,1.311,261)
                c.bloc(m+Y*.422,(2.671,.844,5.284),ALBATRE)
        for k in range(7):
            if s<0 and k==3: continue
            q=p+X*s*(11.918+.686*sin(k*1.666))+Z*(60.114+6.597*k)
            a=r.uniform(.716,1.042)
            cypres(g,q-Y*.148,r.uniform(0.,pi),a,k%3)
            c.fut(q,q+Y*5.122,.316,.257,NACRE)
            g.pose("jardin_blanc","Parterre%d"%(k%4),q+Z*3.47,pi*.5,1.,241)
            c.bloc(q+Z*3.47+Y*.242,(1.97,.516,3.973),NACRE)
        for z in [55.819,76.522,93.72]:
            lampion(g,o,c,p+Z*z+X*s*8.467,-X*s,1.097)
        for z in [15.,39.,67.,79.582]:
            for dx in (35.,75.,94.):
                if s<0 and dx==94. and z<21.:continue
                q=p+Z*z+X*s*dx
                if dx==75 and z>=39. or dx==35 and z>70.: continue
                pin0=r.randrange(3)
                cypres(g,q-Y*.12,r.uniform(0.,pi),r.uniform(1.037,1.507),pin0)
                c.fut(q,q+Y*4.451,.343,.267,NACRE)
        # Porte de fonte et flèches d'angle, deux accès de côté entre les
        # massifs. Le chemin entre les lampes reste assez large pour marcher.
        for x0,l in [(22.62,28.37),(63.4,39.13)]:
            parapet(g,o,c,p+X*x0*s+Z*87.23,X,l,True)
        a=p+X*s*8.279+Z*87.166
        pose(g,"Pointe",a,X,(1.327,.863,1.327))
        c.bloc(a+Y*1.993,(2.126,4.112,2.126),NACRE)
        parapet(g,o,c,a+Z*4.47,Z,8.007,True)
        for k in range(5):
            q=p+X*s*(22.+13.442*k)+Z*95.867
            for j in range(2):
                g.pose("jardin_blanc","Parterre%d"%((k+j)%4),q+Z*2.849*j,.0,1.274,354)
                c.bloc(q+Z*2.849*j+Y*.383,(5.012,.817,2.394),NACRE)
        # Les terrasses extérieures s'évasent jusqu'au bord de l'île.
        # Les deux terrasses proches du centre portent les salons ouverts.
        for k in (2,3):
            q=point(2610.+s*(36.238+15.665*k),9.362-1.171*k,2803.112)
            y=t.hauteur(q.x,q.z)
            q.y=y-.527
            terrasse(o,c,q,15.427,24.126,5.42)
            for i in range(4):
                z=q+X*s*(i-1.5)*3.619+Z*11.866
                g.pose("treilles","Glycine1",z+Y*.589,.0,r.uniform(.81,1.573),384)
                g.pose("jardin_blanc","Parterre%d"%((i+k)%4),z-Z*1.771,.0,.87,377)
            parapet(g,o,c,q+Z*11.693,X,14.734)
        for j in range(21):
            a=p+X*s*r.uniform(21.,69.)+Z*r.uniform(132.,147.)
            h=t.hauteur(a.x,a.z)
            if h<.836: continue
            a.y=h-.448
            e=r.uniform(.637,1.772)
            g.pose("frondes","Canop%d"%r.choice([0,2,3,4,5]),a,r.uniform(.0,tau),(1.911*e,.776*e,1.381*e),366)
    # Pins et rochers décalés vers la rive. L'échappée des bains à l'ouest
    # et la percée de la jetée au sud restent libres.
    for i in range(200):
        theta=.54+5.73*i/200.
        d=radial(theta)
        if abs(d.x)<.354 and d.z>0 or d.x<-.959: continue
        a=p+X*d.x*184.18+Z*d.z*154.
        h=t.hauteur(a.x,a.z)
        if h<-.19: continue
        e=r.uniform(2.78,8.17)
        a.y=min(.173,h-e*.261)
        groupe(g,a,theta,(e,1.869+e*r.uniform(.438,.957),e*.737),r,True)
    g.ajouter(cle,o,c)


def bains(g):
    """La loggia des eaux est accessible depuis le jardin extérieur ouest."""
    cle="bains"
    o=g.lot(cle,"BainsDuLac")
    c=g.contact(cle,"BainsDuLac")
    eau=g.lot(cle,"EauxDesBains")
    p=point(2519.,16.716,2690.)
    terrasse(o,c,p,32.516,39.479,7.011)
    escalier(o,c,point(2519.,10.051,2735.),p+Z*19.614,8.653,42)
    # Deux bassins à ciel ouvert protégés par une arcade, en vis-à-vis du
    # ruban de sable de la rive ouest.
    for s in (-1.,1.):
        a=p+Z*8.129*s-X*3.269
        for j in range(3):
            y=(j+1)*.166
            for t in (1.,-1.):
                q=a+Z*t*(5.048+.313*j)
                o.bloc(q+Y*y*.5,(17.442+2.*.313*j,y,.506),NACRE,GRÈS)
                q=a+X*t*(8.479+.313*j)
                o.bloc(q+Y*y*.5,(.589,y,10.367+2.*.313*j),NACRE,GRÈS)
        o.bloc(a+Y*.473,(17.627,.093,10.664),"3d8599",ÉMAIL)
        pale(eau,a+Y*.701,X,-Z,16.734,10.017,"518896")
        for t in (-1.,1.):
            for k in range(2):
                q=a+(X if k else Z)*t*(8.564 if k else 5.293)
                axes=(Z,Y,X) if k else (X,Y,Z)
                l=11.2 if k else 18.093
                o.bloc(q+Y*.738,(l,.439,.868),ALBATRE,GRÈS,axes)
                o.bloc(q+Y*.746,(l+.067,.137,.936),FER_DORE,LAITON,axes)
                c.bloc(q+Y*.453,(l,.97,1.635),NACRE,PLEIN,axes)
        for k in range(6):
            q=a+Z*g.r.uniform(-3.,3.)+X*g.r.uniform(-6.,6.)+Y*.933
            g.pose("torrents","Brumisation",q,.0,(3.216,1.25,4.502),168)
        parapet(g,o,c,p+Z*19.297*s-X*10.177,X,10.446)
    for s in (-1.,1.):
        for j in range(7):
            q=p+X*s*14.158+Z*(j-3)*6.194
            if s<0 and j==3:continue
            pose(g,"Colonne",q,X,(1.188,1.42,1.188))
            c.fut(q,q+Y*6.681,.442,.442,NACRE)
            if j<6:
                q0=q+Z*3.097
                if s<0 and j==2:
                    # Depuis le centre des bains, la ligne vers le sable
                    # franchit une baie double sans colonne dans son axe.
                    b=p+X*s*14.158+Y*6.772
                    arc(o,b,Z,X,5.811,4.118,.441,1.224,IVOIRIN,24)
                    arc(o,b,Z,X,5.673,3.941,.147,1.316,FER_DORE,23,LAITON)
                    disque(o,b+Y*2.479,X,.733,1.333,NACRE,GRÈS,21)
                    for k in (-1.,1.):
                        rosace(o,b+Y*2.479+X*k*.691,Z,Y,.597,AZUR,ÉMAIL,9)
                    o.poutre(b+Y*.601,b+Y*4.431,.063,FER_DORE,LAITON)
                    o.poutre(b+Y*2.073,b+Y*.101,.123,FER_NOIR,FER)
                    bleue(o,b-Y*.323,Z,.837)
                else:
                    arc(o,q0+Y*6.772,Z,X,2.819,3.88,.394,1.122,IVOIRIN,12)
                if j%2==1:
                    b=q0+Y*8.152
                    o.poutre(b,b+Y*2.453,.047,FER_NOIR,FER)
                    lanterne(o,b,Z,1.753,"ffdf99")
                    g.eclairer(b,"ffce89",10.676,2.43,.133)
            pose(g,"Pointe",q+Y*10.673,X,.583)
        o.bloc(p+X*s*14.158+Y*11.196,(1.432,1.279,38.39),NACRE,GRÈS)
        for j in range(17):
            q=p+X*s*14.158+Y*11.717+Z*(j-8)*2.232
            g.pose("treilles","Glycine%d"%(j%4),q+X*.737*s,-s*pi*.5,g.r.uniform(1.126,1.779),207)
    parapet(g,o,c,p-X*15.817,Z,37.982)
    parapet(g,o,c,p+X*15.817,Z,37.982)
    for j in range(7):
        a=p+Y*11.692+Z*(j-3)*6.194
        cintre(o,a,X,Z,14.257,4.122,.611,.561,ALBATRE,GRÈS,31)
    g.ajouter(cle,o,c,eau)


def yofel(sortie):
    g=Fabrique("Yofel","rovia",sortie)
    bibliotheque(g)
    chapiteaux(g)
    logis(g)
    aile(g,-1)
    aile(g,1)
    jardin(g)
    ponton(g)
    bains(g)
    g.finir(CENTRE,211.)
