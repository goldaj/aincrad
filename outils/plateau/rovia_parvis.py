"""Des amarres de la dernière écluse à la porte de granit."""
from fabrique_blender import *
from gradins_blender import gradins,balustrade
from granit_blender import roue,gemme
from rovia_corniches import groupe,rideau
from rovia_ponts import paves,duc
from rovia_pilotis import pieu
from rovia_usco import tonnelet,nasse
from relief_jeu import Relief

PIERRE="909ba4"
BRIQUE="71665e"
ECUME="c5d1c8"
OMBRE="405261"
BASALTE="455663"
BRONZE="b37d4e"
CHARGE="a47553"
CIEL="48b4e6"
AZUR="3f8e98"
GRAPHITE="2c4551"
CENTRE=point(-180.,8.,4510.)
PORTE=point(-158.60448,8.054,4404.14051)
AVANT=(PORTE-CENTRE-Y*.054).normalized()
ANGLE=atan2(AVANT.z,AVANT.x)
RAYON=108.


def annelets(o,p,v,u,r,m=BRONZE):
    disque(o,p,v,r,.185,GRAPHITE,FER,12)
    disque(o,p+v*.097,v,r*.932,.098,ECUME,GRÈS,16)
    roue(o,p+v*.169,u,Y,r*.789,m,CIEL,8)
    for i in range(16):
        a=tau*i/16
        b=p+v*.164+(u*cos(a)+Y*sin(a))*r*.847
        disque(o,b,v,.038*r,.061*r,m,FER,7)


def assise(o,p,u,v,c,h0,h1,m=BLOC):
    b,d=1.+h0*.0007,1.+h1*.0007
    a,t=(u*b,v*b)
    f,r=(u*d,v*d)
    o.face([p+a+Y*h0,p+f+Y*h1,p+r+Y*h1,p+t+Y*h0],c,m)


def fut_exterieur(g):
    cle="tour_du_sud"
    o=g.lot(cle,"TambourCalcaire")
    c=g.contact(cle,"GranitSud")
    n=192
    # Longs joints debout. Dans la travée axiale, un renfoncement de
    # deux mètres abrite les battants et les deux colonnes du portail.
    for i in range(n):
        theta=ANGLE+tau*i/n
        theta2=ANGLE+tau*(i+1)/n
        a,b=radial(theta),radial(theta2)
        r=RAYON
        entree=i in (0,1,n-1,n-2)
        rayon=r-2.115 if entree else r
        for lot in (c,o):
            p=CENTRE+rayon*a
            t=CENTRE+rayon*b
            lot.face([p-Y*2.7,p+Y*12.971,t+Y*12.971,t-Y*2.7],PIERRE,CHAUX)
            if entree:
                lot.face([p+Y*12.97,CENTRE+a*r+Y*12.97,CENTRE+b*r+Y*12.97,t+Y*12.97],OMBRE,GRÈS)
                if i in (1,n-2):
                    v=b if i==1 else a
                    s=CENTRE+v*rayon
                    lot.face([s-Y*1.173,s+Y*12.972,s+v*2.119+Y*12.972,s+v*2.119-Y*1.173],OMBRE,BLOC)
        assise(c,CENTRE,a*r,b*r,PIERRE,12.969,93.)
        if not entree:
            for y,h,saillie,coul in [(.53,1.02,1.264,BASALTE),(1.074,.527,.987,PIERRE),
                            (1.486,.314,.811,ECUME),(2.014,.811,.51,OMBRE),
                            (2.518,.19,.416,BRONZE),(2.778,.421,.396,ECUME)]:
                u=radial(theta+tau/(2*n)+pi*.5)
                p=CENTRE+(a+b)*(.5*(r+saillie*.41))+Y*y
                o.bloc(p,((r+saillie)*tau/n+.026,h,saillie*1.201),coul,GRÈS,equerre(u))
        # Un fût graniteux et non une pile de niveaux extérieurs. Le rythme
        # des bandes de cuivre répond au fronton de la porte du lac.
        for h1,h2,coul in [(12.936,20.,PIERRE),(20.,42.,OMBRE),(42.,67.,PIERRE),(67.,94.,BASALTE)]:
            cur=melange(coul,.912+.164*sin(193.23*i))
            assise(o,CENTRE,a*r,b*r,cur,h1,h2,CHAUX)
    for y,ray,ep,t,m in [(13.,109.,.527,OMBRE,GRÈS),(14.,109.34,.414,BRONZE,CUIVRE),
                         (19.,110.13,.731,ECUME,GRÈS),(20.36,110.383,.294,BRONZE,LAITON),
                         (39.967,112.,1.617,ECUME,BLOC),(42.291,112.6,.591,AZUR,CUIVRE),
                         (44.,111.513,.671,ECUME,GRÈS),(68.374,114.281,1.854,ECUME,BLOC),
                         (72.481,114.667,.539,BRONZE,LAITON),(88.97,115.33,2.371,OMBRE,GRÈS)]:
        anneau(o,CENTRE+Y*y,X,Z,ray,ep,t,m,n)
    for j in range(40):
        a=ANGLE+pi/40+j*tau/40
        v=radial(a)
        u=Y.cross(v)
        p=CENTRE+v*(RAYON+.447)
        axes=equerre(u)
        for t in (1,-1):
            o.fut(p+u*t*1.117+Y*14.192,p+u*t*.768+Y*91.972+v*6.462,1.079,.631,ECUME,GRÈS,9)
            o.poutre(p+v*.332+Y*18.012+u*t*.318,p+v*6.163+Y*85.147+u*t*.318,.267,BRONZE,CUIVRE)
        for y,h,w,e,t in [(16.047,4.173,4.727,3.291,ECUME),(40.374,3.418,4.27,3.228,BASALTE),
                         (67.74,2.581,4.081,3.716,OMBRE),(87.674,4.278,5.193,4.616,PIERRE)]:
            o.bloc(p+Y*y+v*(.063*y),(w,h,e),t,BLOC,axes)
        p0=p+v*2.641+Y*30.946
        o.bloc(p0-v*.62,(1.721,13.61,1.053),GRAPHITE,FER,axes)
        gemme(o,p0,Y,.561,9.752,CIEL)
        for i in (-1,1):
            o.fut(p0+Y*6.72,p0+Y*(7.394+i*1.824)+u*(i*.92),.274,.179,BRONZE,CUIVRE,8)
        m=p+v*4.283+Y*52.931
        cintre(o,m+u*8.92,u,v,7.081,11.774,.984,1.261,ECUME,GRÈS,18)
        o.fut(m-Y*7.774,m+Y*9.748,1.34,.627,AZUR,FER,9)
        a0=ANGLE+j*tau/40
        q=CENTRE+radial(a0)*110.61+Y*23.683
        if not j%2:roue(o,q,Y.cross(radial(a0)),Y,2.849,BRONZE,CIEL,8)
        if j in (0,39):continue
        for lot in (o,c):
            lot.bloc(p+Y*6.117,(4.017,12.816,4.236),PIERRE,BLOC,axes)
        for y,h,d,coul in [(.814,1.684,5.817,OMBRE),(1.963,.648,5.477,BRONZE),
                         (2.652,.759,5.093,ECUME),(11.178,2.795,5.211,BASALTE),
                         (13.348,1.496,5.671,ECUME),(14.613,1.117,5.419,PIERRE)]:
            o.bloc(p+Y*y,(d,h,d),coul,GRÈS,axes)
        for k in (-1,1):
            o.fut(p+u*k*1.26+Y*2.216+v*1.887,p+u*k*1.26+Y*11.11+v*1.887,.471,.414,OMBRE,GRÈS,10)
        o.fut(p+Y*3.813+v*2.12,p+Y*9.816+v*2.14,.216,.139,AZUR,CUIVRE,7)
    g.ajouter(cle,o,c)


def portique(g):
    cle="battants_granit"
    o=g.lot(cle,"SeuilDeLEcluse")
    c=g.contact(cle,"Portique")
    v=AVANT
    u=Y.cross(v)
    p=PORTE-v*1.578
    axes=equerre(u)
    for lot in (c,o):
        lot.bloc(p+Y*4.473,(8.257,8.954,.932),OMBRE,BLOC,axes)
        lot.bloc(p+Y*10.762,(10.173,4.476,1.401),GRAPHITE,BLOC,axes)
    for s in (-1,1):
        a=p+u*s*1.953+v*.446
        o.taille_douce(a+Y*4.279,(3.891,8.586,.174),GRAPHITE,FER,axes,k=1,coupe=.053)
        for i in range(9):
            b=a+u*(i-4)*.401+Y*4.373+v*.098
            o.bloc(b,(.386,8.171,.119),["467c76","457977","5e9288"][i%3],GRAVURE,axes)
        for t in (-1,1):
            o.bloc(a+Y*4.236+u*t*1.847+v*.212,(.14,8.485,.231),BRONZE,LAITON,axes)
            for i in range(5):
                b=a+Y*(.672+1.77*i)+u*t*1.851+v*.34
                disque(o,b,v,.071,.061,OR,LAITON,8)
        for y in (.363,2.532,6.11,8.242):
            o.bloc(a+Y*y+v*.176,(3.649,.188,.18),BRONZE,CUIVRE,axes)
            for i in range(8):
                disque(o,a+Y*y+u*(i-3.5)*.443+v*.291,v,.051,.056,OR,LAITON,6)
        for j in range(8):
            ligne=[a+Y*(1.189+j*.096+.144*sin(k/18.*tau+j*.32))+u*(k-9)*.181+v*.269 for k in range(19)]
            o.courbe(ligne,.031,ECUME if j%2 else BRONZE,LAITON,6,lisser=True)
        b=a+Y*2.032-u*s*1.383+v*.268
        disque(o,b,v,.21,.172,GRAPHITE,FER)
        anneau(o,b-Y*.224+v*.166,u,Y,.27,.059,OR,LAITON,20)
        a=PORTE+u*s*5.12
        for lot in (o,c):lot.bloc(a+Y*4.798,(1.922,9.627,4.454),BASALTE,BLOC,axes)
        for j in range(14):
            o.bloc(a+Y*(.371+.719*j)+v*2.014,(2.049,.704,.793),PIERRE,GRÈS,axes)
        for t in (-1,1):
            b=a+v*2.321+u*t*.86
            o.fut(b,b+Y*8.665,.34,.291,ECUME,GRÈS,13)
            for y in (.14,.33,1.04,8.448,8.59):
                disque(o,b+Y*y,Y,.42,.13,BRONZE,LAITON,12)
        a0=a+v*2.436+Y*4.24
        annelets(o,a0,v,u,.84)
        o.fut(a0-Y*1.521,a0-Y*2.036,.449,.293,OMBRE,BLOC,8)
        lanterne(o,a0-Y*1.729+v*.431,u,1.794,CIEL,FER_NOIR)
        g.eclairer(a0-Y*1.529+v*1.341,"6fcfff",8.13,3.34)
        for lot in (o,c):
            lot.bloc(a+v*1.64+Y*.453,(2.71,1.,2.411),OMBRE,GRÈS,axes)
        o.bloc(a+Y*8.981,(2.982,.689,5.447),ECUME,GRÈS,axes)
        o.bloc(a+Y*9.434,(3.167,.265,5.74),BRONZE,CUIVRE,axes)
    t=p+v*.724+Y*4.409
    annelets(o,t,v,u,1.913)
    for k in range(12):
        a=k*tau/12
        b=t+(u*cos(a)+Y*sin(a))*2.159+v*.13
        o.fut(b,b+(u*cos(a)+Y*sin(a))*.854,.112,.006,OR,LAITON,7)
    q=PORTE+Y*9.061+v*.614
    cintre(o,q,u,v,4.291,3.941,1.731,3.368,PIERRE,BLOC,23,claveaux=True,cle=.481)
    for h in (4.38,4.811,5.761):
        anneau(o,q+v*1.743,u,Y,h,.149,BRONZE if h<5. else ECUME,LAITON,42,0.,pi,h-.35)
    o.bloc(p+Y*8.813+v*1.362,(9.571,.841,2.716),OMBRE,BLOC,axes)
    for i in range(19):
        o.bloc(q+u*(i-9)*.445+v*.566,(.344,.583,1.213),ECUME,BLOC,axes)
    annelets(o,q+v*1.777+Y*2.018,v,u,1.387)
    g.ajouter(cle,o,c)

def treuil(o,c,p,u):
    v=u.cross(Y)
    axes=equerre(u)
    for lot in (c,o):lot.bloc(p+Y*.136,(2.303,.282,2.426),OMBRE,BLOC,axes)
    for s in (-1,1):
        a=p+u*s*.664
        o.bloc(a+Y*2.347,(.319,4.677,.356),CHENE,BOIS,axes)
        o.poutre(a-v*1.14+Y*.23,a+Y*2.114,.176,FONCE,BOIS)
        for h in (.376,2.73,4.216):
            o.bloc(a+Y*h,(.37,.18,.399),FER_NOIR,FER,axes)
        c.bloc(a+Y*2.347,(.357,4.677,.356),FONCE,PLEIN,axes)
    a=p+Y*4.259
    b=p+v*4.216+Y*5.527
    for s in (-1,1):
        o.poutre(a+u*s*.551,b+u*s*.137,.224,CHENE,BOIS)
        o.poutre(a-Y*2.15+u*s*.704,b-v*.877+u*s*.224-Y*.331,.137,FONCE,BOIS)
        o.poutre(p+u*s*.837+Y*4.643,p+Y*4.643,.221,FONCE,TRONC)
    o.fut(b-u*.264,b+u*.264,.283,.281,FER_NOIR,FER,12)
    disque(o,b+u*.271,u,.217,.074,OR,LAITON,10)
    rouleau=p+Y*2.412
    o.fut(rouleau-u*.969,rouleau+u*1.273,.178,.178,CHENE,BOIS,10)
    roue(o,rouleau+u*.947,v,Y,.838,BRONZE,ECRU,7)
    for k in range(19):
        disque(o,rouleau+u*(k-9)*.052,u,.311,.05,CORDAGE,BOIS,13)
    for s in (-1,1):
        t=b+v*.204*s
        o.poutre(rouleau+v*.273*s,a+v*.222*s,.034,CORDAGE,BOIS)
        o.poutre(a+v*.191*s,b+Y*.197*s,.03,CORDAGE,BOIS)
        o.poutre(t,t-Y*2.183,.041,CORDAGE,BOIS)
    cible=b-Y*2.187
    o.fut(cible-u*.16,cible+u*.16,.268,.268,CHENE,BOIS,10)
    anneau(o,cible-Y*.391,v,Y,.212,.041,FER_NOIR,FER,14,.67,pi*1.55)
    for s in (-1,1):
        cable(o,cible-Y*.382,cible-Y*1.381+u*.745*s,.077,.034,CORDAGE,5)
    o.bloc(cible-Y*1.761,(1.48,.806,.811),CHARGE,BOIS,axes)
    for s in (-1,1):
        for k in range(8):
            o.bloc(cible-Y*1.775+u*((k-3.5)*.177)+v*s*.431,(.159,.641,.052),CHENE,BOIS,axes)
        for h in (1.477,2.058):
            o.bloc(cible-Y*h+v*s*.407,(1.556,.096,.112),FONCE,BOIS,axes)


def couvert(g,o,c,p,u):
    v=u.cross(Y)
    r=g.r
    axes=equerre(u)
    for s in (-1,1):
        for j in range(4):
            q=p+u*(j-1.5)*2.87+v*s*1.947
            o.bloc(q+Y*1.783,(.217,3.588,.217),CHENE,BOIS,axes)
            c.bloc(q+Y*1.783,(.23,3.588,.23),FONCE,PLEIN,axes)
            for h in (.433,2.998):
                o.bloc(q+Y*h,(.263,.084,.269),GRAPHITE,FER,axes)
            for t in (1,-1):o.poutre(q+Y*2.38,q+Y*3.294+u*t*.811,.107,FONCE,BOIS)
            if s==1:
                lanterne(o,q+Y*2.678+v*.32,u,1.072,"fff7ba")
                o.poutre(q+Y*2.963,q+Y*2.963+v*.449,.048,FER_NOIR,FER)
            if j<3:o.poutre(q+Y*3.294,q+Y*3.294+u*2.87,.184,FONCE,BOIS)
            o.poutre(q+Y*3.384,p+u*(j-1.5)*2.87+Y*4.294,.158,CHENE,BOIS)
        for i in range(32):
            a=p+u*(i-16)*.331+Y*4.38
            b=a+v*2.668*s-Y*1.219
            ton=r.choice(["497673","508484","477977"]) if i%7<4 else IVOIRE
            for k in range(5):
                d=a.lerp(b,k/5.)-Y*.208*sin(pi*k/5.)
                e=a.lerp(b,(k+1)/5.)-Y*.208*sin(pi*(k+1)/5.)
                ruban(o,d+u*.165,e+u*.165,u,.333,ton,ÉTOFFE)
            o.face([b,b+u*.332,b+u*.332-Y*.25,b+u*.161-Y*.32,b-Y*.224],ton,ÉTOFFE)
    for j in range(7):
        a=p+u*(j-3)*1.233-v*1.093
        if j%3!=1:
            h=r.uniform(.834,1.371)
            tonnelet(o,a,h,CHENE if j%2 else FONCE)
            c.fut(a,a+Y*h,.411,.421,CHENE,PLEIN,9)
            if j%2==0:
                for k in range(4):anneau(o,a+Y*(h+.076*k+.031),u,v,.296,.038,CORDAGE,BOIS,14)
        else:
            c.bloc(a+Y*.449,(1.06,.944,.873),CHENE,PLEIN,axes)
            o.bloc(a+Y*.449,(1.06,.944,.873),CHENE,BOIS,axes)
            o.poutre(a+Y*.073-u*.467+v*.462,a+Y*.864+u*.467+v*.462,.1,FONCE,BOIS)
            nasse(o,a+Y*1.272,u,r)
    g.eclairer(p+Y*2.419,"ffc574",5.739,1.284)


def arrivee(g,plan):
    r=g.r
    cle="quai_du_canyon"
    o=g.lot(cle,"EntailleDePierre")
    c=g.contact(cle,"QuaisDuCanyon")
    route=plan["voies"][12]
    y=[1.14,1.14,1.939,1.939,2.668,4.107,5.62,6.943,8.018,8.054,8.054,8.054,8.054]
    pts=[point(x,h,z) for (x,z),h in zip(route,y,strict=True)]
    p=pts[0]
    v=pts[3]-p
    v.y=0.
    v.normalize()
    u=Y.cross(v)
    axes=equerre(u)
    # La lèvre du quai est basse au milieu, flanquée de deux massifs
    # maçonnés qui remplacent la roche du canyon. Des canots y restent
    # amarrés et le débarcadère proprement dit est libre de toute entrave.
    for s in (-1,1):
        b=p+u*s*9.836+v*14.756+Y*.799
        for lot in (o,c):lot.bloc(b-Y*2.187,(14.208,4.374,23.33),"8f8980",BLOC,axes)
        paves(o,b+Y*.007,u,14.31,23.441,"ddd1b1")
        for i in range(9):
            a=b+u*(i-4)*1.578-v*11.727
            o.bloc(a-Y*.088,(1.566,.233,.51),ECUME,GRÈS,axes)
            if i%2==0:
                a1=a-v*.611
                pieu(o,a1,.657,.211,FONCE,2.3,dore=True)
                c.fut(a1-Y*1.47,a1+Y*.63,.221,.199,FER_NOIR,PLEIN,8)
                for k in range(3):anneau(o,a1+Y*(.146+.051*k),u,v,.254,.023,CORDAGE,BOIS,12)
            else:
                anneau(o,a-v*.312-Y*.419,u,Y,.171,.029,FER_NOIR,FER,16)
        for j in range(2):
            q=p+v*(.272+j*1.064)+u*s*(7.314+5.971*j)-Y*.14
            angle=atan2(v.z,v.x)+pi*(1 if s==1 else 0)
            g.pose("gondoles","Cinabre" if j else "Ardoise",q,angle,1.08,236)
            c.bloc(q+Y*.396,(4.731,1.027,1.311),GRAPHITE,PLEIN,axes)
            for k in (-1,1):cable(o,q+u*k*1.79+Y*.561,q+u*k*2.193+v*(2.281-j*1.1)+Y*1.139,.218,.033)
        if s==1:treuil(o,c,b-v*8.288,-u)
        else: couvert(g,o,c,b+v*1.159,-u)
        for k in (0,1,2,3):
            a=b+v*(9.344+k*.714)+u*(s*(4.152-.716*k))
            tonnelet(o,a,.979,CHENE)
            c.fut(a,a+Y*.994,.389,.379,BASALTE,PLEIN,8)
        f=p+u*(s*3.371)+Y*.799+v*3.658
        g.pose("arches","Lampadaire",f,0.,1.241,252)
        c.fut(f-Y*.08,f+Y*3.33,.183,.081,FER_NOIR,PLEIN,9)
        g.eclairer(f+Y*3.62,"ffb371",6.13,1.8)
    # Une dalle biaise immergée remplace le bord à pic au contact de l’eau.
    gradins(o,c,[p-v*1.594-Y*.173]+pts[:4],5.659,teinte="d5d0c3",socle=BRIQUE,nez=ECUME,hauteur=.115,pente=.17,bord=.0)
    # Les volées encadrées de candélabres reprennent les cotes de la
    # piste. Le palier supérieur donne de biais sur le fût de la tour.
    ouvrage=gradins(o,c,pts[3:],5.568,teinte="c0beb3",socle=OMBRE,nez="d7d0bc",hauteur=.146)
    for s in (-1.,1.):
        f=balustrade(o,c,ouvrage,s*2.619,pierre=OMBRE,metal=BRONZE,main=ECUME,rythme=3.294)
        for i,(a,t) in enumerate(f[::4]):
            p0=a+Y*1.188
            o.fut(p0,p0+Y*1.28,.157,.089,GRAPHITE,FER,9)
            anneau(o,p0+Y*.891,t,Y,.235,.03,BRONZE,LAITON,16)
            lanterne(o,p0+Y*1.587,t,1.256,"e6edff")
            if i%2==1:g.eclairer(p0+Y*1.487,"ffdab3",6.218,1.116)
    g.ajouter(cle,o,c)
    bord=Relief(g.cible)
    for i in range(26):
        j=3+int(r.random()*6)
        for s in (-1.,1.):
            p0=pts[j].lerp(pts[j+1],r.random())
            u=Y.cross(pts[j+1]-pts[j]).normalized()
            a=p0+u*(s*r.uniform(6.6,13.4))
            a.y=bord.hauteur(a.x,a.z)-1.4
            if j==3 and a.y<1.931:continue
            h=r.uniform(2.42,6.17)
            groupe(g,a,atan2(-s*u.z,-s*u.x),(r.uniform(2.81,5.934),h,3.51),r,True,True)
            if i%4==0:g.pose("frondes","Canop%d"%r.randrange(7),a+Y*(h*.748),r.uniform(0.,tau),.87,184)
    # Les deux déversoirs sont tournés vers le canyon, à distance du
    # chenal central. Mesurer la rive et prendre la chute sur le roc.
    for s in (-1.,1.):
        for k in range(8):
            a=p-v*(42.+k*5.)
            w=Y.cross(v)
            t=bord.rive(a.x,a.z,w.x*s,w.z*s,123.)
            if not t: continue
            x,z,d=t
            if d<14.: continue
            f=point(x,1.,z)
            haut=f+w*s*4.153
            y=bord.hauteur(haut.x,haut.z)
            if y<6.11: continue
            d=atan2(-s*w.z,-s*w.x)
            groupe(g,f+w*s*1.822-Y*.68,d,(7.142,y*.813,4.86),r,True,True)
            if k in (2,3):
                rideau(g,f-w*s*.543,d,y*.771,3.442,1.981,r)


def parvis(sortie):
    g=Fabrique("Parvis004","rovia",sortie)
    plan=json.loads((sortie/"jeu/monde/rovia.json").read_text(encoding="utf-8"))
    fut_exterieur(g)
    portique(g)
    arrivee(g,plan)
    g.finir(PORTE,133.)
