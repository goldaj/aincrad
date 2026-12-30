"""Objets réemployés dans les galeries et les salles doubles.

Une voûte neuve peut être reprise par des piliers de brique, une ancienne
par du bois. Les signaux changent avant une bifurcation. Les mousses poussent
dans les joints du parement et dans les éboulis, au-dessus du niveau local.
"""
from karluin_galeries import equerres, lire
from karluin_caveaux import falaises, rocaille, grelot, suspension
from karluin_crypte import cierge, oculus
from karluin_ilots import motif, ZERO
from karluin_sculpture import *
from karluin_tunnel import CAVEAUX, profil

PIED="746b76"
PLAQUE="45405b"
DEVERS="414764"
BAUXITE="96695d"
CIEL="8beccf"
ETAIN="8b9b9e"
NACRE="d8cbb2"
LIMON="63575e"
OCRE="c88849"
VELIN="eac182"
TUF="645c67"
BLANC_VEINE="d7bf9c"
OMBRES=("3b4858","48414a","3c3b4a","524654","374559")
FLUO=("45cab8","6af8a4","5ad9b7","357b96","95efb0")
VIOLETS=("9c68ca","643e8a","8d77ac","7b79bd","b9a2c9")
TEINTES=("e3a15c","f3bc75","80f1cc","53c4e3","e2a260","ffbf61","9acfe6",
         "74f3c7","a6e2d7","c290ff","cda369","67d8e6","a2e8b8","ffc665","6ae6e1",
         "cc9dff","a0f4e3","f3aa62","7ddbd9","f2be69")
BANQUE="lapidaire"
LUMIERE="lucarnes"
MUR="reliques"
SOL="eboulements"
SECTIONS=(2,20,40,56,69,87,104,121,135,152,170,187,209,238,261,274,288,305,317,332,349,362,388)


def angle(u):
    return atan2(u.z,u.x)


def arc(g,i):
    o=motif(g,BANQUE,"Portee%d"%i)
    p=ZERO
    if i==3:
        # Deux aisseliers et un cintre démontable derrière les étais.
        o.bloc(p+Y*.666,(4.161,.238,.322),CHENE,BOIS)
        for s in [-1,1]:
            o.poutre(p+X*1.873*s-Y*.663,p+X*.841*s+Y*.699,.264,FONCE,BOIS,.32)
            t=p+X*1.273*s+Y*.689
            o.bloc(t,(.107,.354,.387),BRONZE,GRAVURE)
            for k in (-1,1):
                disque(o,t+Z*.202*k,Z,.046,.048,OR,LAITON,6)
        cintre(o,p+Y*.031,X,Z,1.817,1.32,.236,.227,FONCE,BOIS,10)
    else:
        teinte=(CENDRE,PIERRE,ETAIN,FONCE,POUSSIERE,"735c60")[i]
        n=(15,11,16,12,23,9)[i]
        cintre(o,p,X,Z,1.794,1.302,.302,.395,teinte,GRÈS,n,claveaux=True,cle=.09)
        if i in (0,2,4):
            cintre(o,p,X,Z,1.753,1.26,.084,.44,BRONZE,LAITON,21)
            for s in (-1,1):
                q=p+Y*1.262+Z*s*.25
                disque(o,q,Z,.177,.096,PLAQUE,FER,10)
                disque(o,q+Z*.062*s,Z,.105,.044,OR if i==0 else CIEL,ÉMAIL,9)
            if i==4:
                for j in range(12):
                    t=p+X*(1.859*cos(pi*(j+.5)/12))+Y*(1.384*sin(pi*(j+.5)/12))
                    disque(o,t,Z,.047,.456,BRONZE,LAITON,8)
        elif i==1:
            for j in range(7):
                t=p+X*(1.79*cos(pi*(j+.5)/7))+Y*(1.301*sin(pi*(j+.5)/7))
                o.bloc(t,(.201,.171,.457),PONCE,GRÈS)
    g.ajouter(BANQUE,o)


def jambage(g,i):
    o=motif(g,BANQUE,"Montant%d"%i)
    c=g.contact(BANQUE,"Montant%d"%i)
    t=ZERO
    col=[PONCE,PIERRE,ETAIN,CHENE,CENDRE,LIMON][i]
    if i==3:
        for s in [-1,1]:
            o.bloc(t+Y*1.489+X*.117*s,(.207,3.012,.237),CHENE if s==1 else FONCE,BOIS)
        for h in [.194,.618,2.411,2.886]:
            o.bloc(t+Y*h,(.491,.113,.291),FER_NOIR,FER)
            for s in [-1,1]: disque(o,t+X*.119*s+Y*h,Z,.036,.337,BRONZE,GRAVURE,6)
    elif i in (0,4):
        colonne(o,None,t,.223,3.053,col,False,n=10,flutes=i==4)
        for h in [.744,2.269]: disque(o,t+Y*h,Y,.234,.059,BRONZE,GRAVURE,12)
    else:
        for j in range(6):
            a=t+Y*(.249+.5*j)
            o.bloc(a,(.446,.497,.451),melange(col,.866+.051*j),BLOC)
        for h in [.153,.471,2.691,2.876]:
            o.bloc(t+Y*h,(.561,.143,.574),PIERRE if i==5 else PONCE,GRÈS)
        if i==2:
            q=t+Z*.233+Y*1.653
            rosace(o,q,X,Y,.193,OR,LAITON,7)
    c.bloc(t+Y*1.491,(.403,3.004,.448),PIERRE,PLEIN)
    g.ajouter(BANQUE,o,c)


def lichen(o,r,p,u,v,hauteur=1.98,clair=True):
    """Sporanges et points phosphorescents le long d'une petite coulure."""
    phi=r.uniform(-3.,3.)
    teinte=r.choice(FLUO) if clair else ETAIN
    for i in range(21):
        t=i/21.
        q=p+Y*(t*hauteur)+u*(.24*sin(9.71*t+phi)+r.uniform(-.214,.157))+v*r.uniform(.001,.043)
        h=r.uniform(.064,.207)*(1.-t*.57)
        w=h*r.uniform(.91,2.312)
        col=r.choice(["305652","335b38","3d6652","466243","386958"])
        o.boule(q,(w,h,.124),col,MOUSSE,6,3)
        if i%2:
            q+=v*.137
            a=q+v*r.uniform(.034,.144)+Y*r.uniform(.019,.206)
            o.fut(q,a,.019,.013,"71ac68",ROC,5)
            o.boule(a,(.052,.041,.046),teinte,LAMPE if clair else ÉMAIL,6,3)
            for s in [-1,1]:
                a=q+u*.121*s
                feuille(o,a,v*r.uniform(.087,.174)+u*.126*s+Y*.074,Y*.064,
                        r.choice(FLUO) if clair else col,14.)


def mousse(g,i):
    r=g.r
    o=motif(g,SOL,"Flore%d"%i)
    p=ZERO
    if i in [0,1,2]:
        rocaille(o,r,p,.733 if i==0 else .49)
        gerbe(o,p+Z*.077,r,.764,False,("457655","557534","457266","519368"),9)
        if i!=0: lichen(o,r,p,X,Z,1.084 if i==1 else 2.152,True)
    if i==3:
        falaises(o,p,X,-Z,r,VIOLETS,.471)
        rocaille(o,r,p,.373,couleur=PIERRE)
    if i==4:
        lichen(o,r,p,X,Z,1.641,True)
        for j in range(5): ronce(o,p+X*(j-2)*.274+Y*2.176,X,Z,r.uniform(.36,1.52),r,.019,MOUSSES)
    if i==5:
        for j in range(8):
            t=p+X*(j-3.5)*.213
            taille=r.uniform(.077,.481)
            q=t+Y*taille+Z*r.uniform(.019,.388)
            o.fut(t,q,.116,.067,PONCE,GRÈS,7)
            o.fut(q,q+Y*.121,.062,.007,ETAIN,ÉMAIL,7)
            if j%2==0: cierge(o,t,r,.947,True)
    if i==6:
        for k in range(5):
            q=p+X*(k-2)*.336
            pot(o,q,r.uniform(.106,.182),r.uniform(.174,.431),r.choice(ARGILES),k%2==0)
            if k%2==1: cierge(o,q+Z*.191,r)
    if i==7:
        for k in range(6):
            t=p+X*(k-2.5)*.321
            h=r.uniform(.204,1.427)
            o.fut(t,t-Y*h*.287,.17,.086,PIERRE,ROC,7)
            o.fut(t-Y*h*.287,t-Y*h,.086,.004,PONCE,ROC,6)
    g.ajouter(SOL,o)


def lanterne_encastree(g,i):
    o=motif(g,LUMIERE,"Lueur%d"%i)
    p=ZERO
    col=TEINTES[i%len(TEINTES)]
    if i%4==0:
        lumiere_mur(o,p,X,1.084,col)
    if i%4==1:
        for h in [-.427,.427]:
            o.bloc(p+Y*h,(.565,.099,.462),PIERRE,GRÈS)
            o.bloc(p+Y*h*.739,(.492,.071,.438),BRONZE,GRAVURE)
        t=p+Z*.178
        o.bloc(t,(.269,.71,.198),col,LAMPE)
        for j in [-1,0,1]:
            o.poutre(t+Z*.119+X*.146*j-Y*.336,t+Z*.119+X*.146*j+Y*.336,.024,BRONZE,GRAVURE)
    if i%4==2:
        t=p+Z*.34
        o.poutre(t-Z*.511-Y*.363,t-Y*.141,.134,FONCE,BOIS)
        disque(o,t-Y*.138,Y,.321,.103,FER_NOIR,FER,9)
        o.fut(t-Y*.09,t+Y*.044,.161,.304,BRONZE,GRAVURE,8)
        for j in range(5):
            q=t+radial(j*2.39)*.126
            o.fut(q,q+Y*(.322+.077*cos(j*2.14)),.113,.011,col,FEU,7)
    if i%4==3:
        disque(o,p,Z,.434,.128,ETAIN,GRÈS,12)
        disque(o,p+Z*.077,Z,.376,.12,DEVERS,ÉMAIL,12)
        for k in range(3):
            anneau(o,p+Z*.144,X,Y,.181+.089*k,.018,col if k%2 else OR,LAMPE if k%2 else LAITON,15)
        rosace(o,p+Z*.173,X,Y,.241,col,LAMPE,8)
    g.ajouter(LUMIERE,o)


def memoire(g,i):
    o=motif(g,MUR,"Logette%d"%i)
    c=g.contact(MUR,"Logette%d"%i)
    p=ZERO
    r=g.r
    # Façade sur la paroi arrière de la salle. L'avant est toujours +Z.
    if i in (0,1,2):
        teinte=(PONCE,PIERRE,ETAIN)[i]
        bloc(o,c,p+Y*.305+Z*.261,(2.461,.608,.614),TUF,BLOC,coupe=.047)
        assise(o,p+Y*.596+Z*.306,(2.538,.171,.798),teinte,GRÈS,coupe=.033)
        if i==0:
            # Deux rangées de vases entre tablettes gravées.
            for j in range(2):
                a=p+Y*(.682+j*.638)+Z*.259
                for k in range(6):
                    q=a+X*.396*(k-2.5)
                    pot(o,q,r.uniform(.091,.161),r.uniform(.234,.47),r.choice(ARGILES),False,7)
                o.bloc(a+Y*.571,(2.412,.134,.696),PIERRE,GRÈS)
            for s in (-1,1):
                o.bloc(p+X*1.186*s+Y*1.271+Z*.231,(.096,1.311,.653),TUF,BLOC)
            c.bloc(p+Y*1.293+Z*.261,(2.43,1.286,.583),PIERRE,PLEIN)
        elif i==1:
            # Deux couvercles ornés, sans dépouille.
            for s in [-1,1]:
                a=p+Y*1.164+Z*.08+X*.613*s
                assise(o,a,(1.118,1.088,.228),DEVERS,GRÈS,coupe=.056)
                rosace(o,a+Z*.132,X,Y,.364,BRONZE,LAITON,7)
                for k in range(5): cierge(o,p+X*(s*.63+(k-2)*.191)+Z*.41+Y*.679,r,.847)
            frise(o,p+Z*.585+Y*.332,X,Z,2.38,.282,OR,DEVERS,7)
        else:
            assise(o,p+Z*.172+Y*1.436,(1.897,1.867,.369),PLAQUE,GRÈS)
            oculus(o,p+Z*.427+Y*1.571,X,.743,VELIN,ÉMAIL,10)
            for s in [-1,1]: disque(o,p+Z*.421+Y*.792+X*.973*s,Y,.177,.246,PONCE,GRÈS,9)
            c.bloc(p+Z*.174+Y*1.491,(1.98,1.815,.336),PIERRE,PLEIN)
    if i in (3,4):
        # Sarcophage, scellement coulé dans deux griffes de bronze.
        a=p+Z*.594
        bloc(o,c,a+Y*.448,(2.587,.864,1.158),LIMON,BLOC,coupe=.134)
        for h,l,w,e,col in [(.092,2.658,.181,1.231,ETAIN),(.875,2.673,.129,1.193,PIERRE),
                            (1.004,2.707,.173,1.226,BLANC_VEINE),(1.142,2.412,.149,1.,PONCE)]:
            assise(o,a+Y*h,(l,w,e),col,GRÈS,coupe=.048)
        c.bloc(a+Y*1.036,(2.693,.323,1.172),PIERRE,PLEIN)
        for s in [-1,1]:
            q=a+X*s*.826
            o.bloc(q+Y*1.136,(.13,.221,1.157),BRONZE,GRAVURE)
            o.bloc(q+Y*.684+Z*.614,(.133,.819,.071),BRONZE,GRAVURE)
            disque(o,q+Y*.362+Z*.697,Z,.153,.127,OR,LAITON,7)
        if i==3:
            rosace(o,a+Y*1.233,X,-Z,.393,OR,LAITON,8)
            oculus(o,p+Y*2.172+Z*.126,X,.62,CIEL,ÉMAIL,10)
        else:
            for j in range(7):
                t=a+Y*1.216+X*(j-3)*.233
                cierge(o,t,r,.891,j%3!=0)
            lichen(o,r,p+X*.291+Y*1.218+Z*.129,X,Z,1.234)
    if i==5:
        # Aisseliers brisés et casiers. Les coins sont dégagés du passage.
        for s in [-1,1]:
            q=p+X*.617*s+Z*.44
            caisse(o,q,(1.151,.823,.916),X,False,CHENE)
            if s>0: caisse(o,q+Y*.823,(.723,.619,.73),X,True,FONCE)
            else: baril(o,q+Y*.823,.914,.36,9,False)
        c.bloc(p+Z*.429+Y*.779,(2.311,1.51,.849),PIERRE,PLEIN)
    if i==6:
        # Le râtelier signale l'approche du puits de remontée.
        for k in [-1,0,1]:
            q=p+X*.79*k+Z*.48
            baril(o,q,1.022,.374,10,k!=0)
        c.bloc(p+Z*.478+Y*.514,(2.261,.989,.778),PIERRE,PLEIN)
        o.bloc(p+Y*1.936,(2.244,.163,.383),CHENE,BOIS)
        for j in range(8):
            q=p+Y*1.591+X*(j-3.5)*.243+Z*.238
            grelot(o,q,X,Z,.547+j*.043)
            o.poutre(q+Y*.183,q+Y*.383-Z*.089,.023,FONCE,BOIS)
    if i==7:
        # Fûts et projecteurs scellés dans une double conduite.
        for k in [0,1]:
            q=p+Z*.142+Y*(1.412+k*.481)
            o.fut(q-X*1.474,q+X*1.474,.237,.237,TUF,CUIVRE,10)
            for s in (-1,0,1):
                a=q+X*1.2*s
                disque(o,a,X,.293,.123,BRONZE,GRAVURE,9)
        disque(o,p+Y*1.638+Z*.422,Z,.372,.171,ETAIN,FER,12)
        rosace(o,p+Y*1.638+Z*.529,X,Y,.342,BRONZE,LAITON,7)
        c.bloc(p+Y*1.649+Z*.152,(2.941,.98,.423),PIERRE,PLEIN)
    g.ajouter(MUR,o,c)


def repere(g,p,u,w,h,f,categorie,arcade=True):
    """Jambages séparés pour conserver le diamètre dans les grandes voûtes."""
    a=angle(u)
    if arcade:
        g.pose(BANQUE,"Portee%d"%categorie,p+Y*h,a,(w*.5,f/1.5,1.))
    for s in [-1,1]:
        t=p+u*(s*(w-.182))
        g.pose(BANQUE,"Montant%d"%categorie,t,a+(.5+s*.5)*pi*.5,(1.,h/3.,1.))


def deposer(g,pts,k,i):
    p,q=pts[i:i+2]
    h=q.y-p.y
    v=(q-p-Y*h).normalized()
    u=Y.cross(v)
    n=(q-p).length
    a,b,c=profil(i)
    x,y,z=profil(i+1)
    w=(a+x)*.5
    r=g.r
    serie=(0,4,1,2,5,4,3,1,4,3,2,5,0,4,2,3,5,2,4,1,3,0)[k]
    teinte=TEINTES[k%len(TEINTES)]
    brume=k in [2,3,6,7,8,11,13,16,18,20]
    simple=i in CAVEAUX
    excepté=CAVEAUX[i][0] if simple else 0
    def at(j): return p.lerp(q,j)
    def pose(j,s,prof=.0):
        return at(j)+u*(s*(a+(x-a)*j-prof))
    # Les joints sont traités à distance des angles de changement de cap.
    pas=1 if n<7.91 else 2
    if n>7.5 and simple: pas=2
    for j in range(pas):
        t=(j+.5)/pas
        if simple: t=.159 if j==0 else .841
        if (i<9 and j!=0) or (i>384 and j!=0): continue
        if i in [31,34] and j!=0: continue
        if not simple and n>10.: t+=.035*sin(i*2.14+j)
        if i%7==4 and j>0 and not simple: continue
        repere(g,at(t),u,a+t*(x-a),b+t*(y-b),c+t*(z-c),serie)
    # Chaque réglette éclaire sa propre travée, à tour de rôle. Les doubles
    # portiques ménagent une allée haute au-dessus du passage principal.
    colonnes=w>3.52 and abs(x-a)<.63 and not simple
    if colonnes:
        for j in [.172,.818] if n>12. else [.276]:
            repere(g,at(j),u,min(2.69,w*.58),b+.22,c*.911,0 if i%2 else 4)
    if n>6.2 or i in [2,31,34,387]:
        s=-excepté if simple else (1 if (i%2==0)!=(k%3==0) else -1)
        t=.455 if simple else .114 if n>7.91 else .742
        pos=pose(t,s,.112)+Y*min(b-.638,1.854+.12*sin(2.2*i))
        base=v*s
        e=min(1.,.51*w)
        j=k%len(TEINTES)
        if b<2.646 and j%4==0: e*=.871
        g.pose(LUMIERE,"Lueur%d"%j,pos,angle(base),e,82)
        dec=(.811,.432,.527,.463)[j%4]*e
        portee=min(12.1,6.41+.34*w+n*.17)
        g.eclairer(pos-u*s*dec,teinte,portee,1.891+.32*w,.19 if j%4!=3 else 0.)
        if w>3.36 or (n>11.4 and not simple):
            pos1=pose(.886,-s,.083)+Y*1.87
            if simple: pos1=pose(.671,s,.147)+Y*2.693
            g.pose(LUMIERE,"Lueur%d"%j,pos1,angle(base if simple else -base),.917,82)
            g.eclairer(pos1+u*s*dec*(-1 if simple else 1),teinte,portee,1.687,.092)
        if w>=3.44:
            g.eclairer(at(.557)+Y*(b-.181),"94bdc8" if brume else "dfac78",10.54,1.411)
    # Habiller les parois y compris dans les resserrements. Seules les pièces
    # profondes réclament une travée large de plus de cinq mètres.
    if abs(h)<.011:
        for s in [-1,1]:
            if s==excepté: continue
            face=angle(v*s)
            if n>8.21 and abs(a-x)<.612 and i not in (30,31,34,35,387):
                serie_o=(0,1,1,2,4,0,7,3,4,7,1,2,2,4,0,5,3,4,1,2,5,6)[k]
                if w<2.42 and serie_o in [3,4,5,6]: serie_o=1
                if w<1.653: serie_o=7 if k>=13 else 1
                if i%4!=1 or s<0:
                    t=.515+r.uniform(-.037,.037)
                    taille=min(1.,(w-.596)/1.013)
                    if i%3==0 and w<1.641: taille*=.81
                    if k==11: serie_o=2
                    g.pose(MUR,"Logette%d"%serie_o,pose(t,s,.051),face,
                           (1.,taille,taille),98)
            for n0 in range(2 if n>9.11 else 1):
                t=(.317 if n0==0 else .878)+r.uniform(-.09,.076)
                if i>384: t=.35+.299*n0
                quel=r.choice([0,1,2,4]) if brume else r.choice([0,0,5,6])
                if k==11: quel=3
                if not brume and not k in [0,1,4,5] and r.random()<.347: quel=0
                pos=pose(t,s,.191)
                g.pose(SOL,"Flore%d"%quel,pos,face,r.uniform(.589,.987),69)
                if quel in (1,2,3,4) and r.random()<.286:
                    g.eclairer(pos-u*s*.477+Y*.548,CIEL if quel!=3 else "b18bff",2.863,.799)
            if brume and r.random()>.43:
                t=r.uniform(.244,.809)
                pos=pose(t,s,.185)+Y*(b+t*(y-b)+.267)
                g.pose(SOL,"Flore7",pos,face,r.uniform(.586,1.052),76)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    pts=[point(*p) for p in lire(racine)]
    for i in range(6):
        arc(g,i)
        jambage(g,i)
    for i in range(8):
        memoire(g,i)
        mousse(g,i)
    for i in range(len(TEINTES)): lanterne_encastree(g,i)
    for k,(a,b) in enumerate(zip(SECTIONS,SECTIONS[1:])):
        for i in range(a,b):
            if i in [32,33]: continue
            deposer(g,pts,k,i)
    g.finir(ZERO,5.,appuis=[BANQUE,MUR],instances_souterraines=True)
