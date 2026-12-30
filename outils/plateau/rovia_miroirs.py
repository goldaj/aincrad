"""Des fenêtres du séjour à la rive orientale, les miroirs du levant."""
from rovia_ivoire import *
from rovia_pavillon import colonne
from rovia_squares import massif,marqueterie
from rovia_yofel import escalier,bleue
from rovia_hall import palier,NOYER
from rovia_lieux import PALIERS_EST
from rovia_goulets import tresse
from rovia_ogives import arc

MALACHITE="478978"
ENCRE="285572"
CIEL="62a8b7"
GIVRE="f6edce"
PIERRE="d8c6b8"
BLE="d1a26d"


def eau_vive(g,o,c,eau,r):
    # La lèvre de chaque miroir surplombe le plan d'eau suivant.
    # Les joues ajourées sous les roses ménagent des vues sur la volée.
    for i,(a,b,y) in enumerate(PALIERS_EST):
        x1=94.326 if not i else PALIERS_EST[i-1][1]+.057
        x2=b+.266
        p=bord((x1+x2)*.5,.0,y)
        lg=x2-x1
        largeur=9.926-.911*i
        profondeur=3.916 if i>0 else 1.382
        o.bloc(p-Y*profondeur*.5,(lg,profondeur,largeur),ALBATRE,BLOC)
        o.bloc(p+Y*.018,(lg,.096,largeur),ENCRE,ÉMAIL)
        pale(eau,p+Y*.512,X,-Z,lg+.022,largeur,"448ea8")
        c.bloc(p-Y*.294,(lg,.813,largeur),NACRE)
        for dx in (x1+.673,x2-1.177):
            for z in range(-2,3):
                if z==0: continue
                q=bord(dx,z*.77,y+.068)
                rosace(o,q,X,Z,.332,CIEL,ÉMAIL,7)
        for k in (-1,1):
            q=p+Z*(largeur*.5+.131)*k
            for lot in (o,c):lot.bloc(q+Y*.295,(lg+.043,.981,.621),ALBATRE,GRÈS)
            o.bloc(q+Y*.731,(lg+.077,.127,.755),AZUR,ÉMAIL)
            o.bloc(q+Y*.867,(lg+.102,.194,.891),NACRE,GRÈS)
            for x in (x1+1.619,x2-1.178):
                b0=bord(x,q.z-2690.,y+.94)
                o.fut(b0-Y*.173,b0+Y*.246,.534,.417,ALBATRE,GRÈS,10)
                poterie(g,c,b0+Y*.227,.0,r,1.173,(i+2*k)%5)
            for j in range(7):
                x=r.uniform(x1+.937,x2-.736)
                z=k*r.uniform(largeur*.227,largeur*.411)
                a0=bord(x,z,y+.548)
                g.pose("jardins","Nenuphar%d"%((i+j)%3),a0,r.random()*tau,r.uniform(.748,1.322),204)
                if j%3==0:
                    disque(o,a0+Y*.094,Y,.061,.118,JADE,ÉMAIL,8)
                    rosace(o,a0+Y*.163,X,Z,.26,("ff8c90","ec7ca1",GIVRE)[j//3],PETALE,9)
        cible=(PALIERS_EST[i+1][2]+.512) if i+1<len(PALIERS_EST) else 1.
        largeur_jet=min(4.102,largeur*.704)
        h=y+.512-cible
        a=bord(x2,.0,cible)
        for k in (-1,1):
            f=a+Z*k*(largeur*.37)
            o.bloc(f+Y*(h*.5),(.764,h+1.32,largeur*.245),ALBATRE,BLOC)
            o.bloc(f+Y*(h+.604),(.883,.243,largeur*.257),NACRE,GRÈS)
            ramee(g,f+X*.41+Y*(h+.717),-pi*.5,r,1,1.148,1.018,204)
        rideau(g,a,.0,h-.107,largeur_jet,1.23,r,i in (0,3))
    # Les deux couloirs de pierre ont la même pente que les appuis.
    for s in (-1,1):
        for i,(a,b,h) in enumerate(PALIERS_EST):
            t=bord((a+b)*.5,s*9.137,h)
            palier(o,c,t,b-a+.125,6.51,2.733 if i else 1.076,NACRE)
            for z,ton in [(.0,AZUR),(.143,FER_DORE)]:
                for k in (-1,1):
                    q=t+Z*k*(2.61+z)+Y*.011
                    o.bloc(q,(b-a,.024,.067),ton,ÉMAIL)
            if not i:
                for k in range(4):
                    m=bord(93.+k*7.932,14.088*s,h)
                    massif(g,o,c,m,0.,6.727,2.806,1+k,1.367,.403,1)
                for k in range(3):
                    m=bord(97.737+k*8.679,7.136*s,h)
                    lampion(g,o,c,m,X,.791)
            else:
                q=bord((a+b)*.5,s*9.137,h)
                marqueterie(o,q,.918,.786,14,[ENCRE,MALACHITE],NACRE,1)
                marqueterie(o,q,.0,.904,12,[PIERRE,CIEL],AZUR,2)
                for k in (-1,1):
                    a0=q+Z*2.568*k
                    lampion(g,o,c,a0,X,.924,True)
                    f=q+Z*k*4.452
                    massif(g,o,c,f,.0,(b-a)*.963,2.362,(i+k*s)%5,1.189,.551,1 if k==s else 0)
            if i:
                a0=bord(a,s*9.137,h)
                x,haut=PALIERS_EST[i-1][1:]
                b0=bord(x,s*9.137,haut)
                escalier(o,c,a0,b0,4.981,ceil((haut-h)/.171),Z)
                for k in (-1,1):
                    for j in range(5):
                        f=a0.lerp(b0,(j+.267)/5.)+Z*k*2.967
                        ramee(g,f+Y*1.194,k*pi*.5,r,(i+k+6)%6,1.062,.852,163)
    # Retour au jardin dans l'axe du déversoir de tête.
    palier(o,c,bord(87.43,.0,REZ),10.121,12.181,.571,NACRE)
    for lot in (o,c):
        lot.bloc(bord(94.381,.0,REZ+.283),(.848,.841,10.138),ALBATRE,GRÈS)


    # Le pied des deux becs d'alimentation indique où prend naissance
    # l'axe des nappes, sans couper le reflet entre elles.
    palier(o,c,bord(93.297,.0,REZ),1.714,10.951,.276,ALBATRE)
    for k in (-1,1):
        a=bord(94.381,k*3.569,REZ)
        for lot in o,c:
            lot.fut(a,a+Y*1.467,.654,.571,NACRE,GRÈS,12)
        for y,rayon,ep,ton,mat in [(.181,.724,.357,ALBATRE,GRÈS),(.396,.689,.077,FER_DORE,LAITON),
                                  (1.415,.726,.236,IVOIRIN,GRÈS),(1.572,.754,.126,FER_DORE,LAITON),
                                  (1.669,.644,.116,NACRE,GRÈS)]:
            disque(o,a+Y*y,Y,rayon,ep,ton,mat,16)
        q=a+Y*1.136+X*.433
        o.fut(q,q+X*.971,.216,.147,AZUR,ÉMAIL,12)
        for d in (.17,.463,.847):
            disque(o,q+X*d,X,.196,.081,FER_DORE,LAITON,12)
        rideau(g,a+X*1.38+Y*.512,.0,.593,.331,.478,r,False)
        poterie(g,c,a+Y*1.723,pi*.517,r,1.278,1 if k<0 else 4)
        t=bord(92.678,k*3.579,REZ)
        massif(g,o,c,t,pi*.5,2.638,1.294,4,1.06,.312,0)
    for y,h,prof,ton,mat in [(.109,.201,.982,NACRE,GRÈS),(.196,.045,1.002,FER_DORE,LAITON),
                             (.647,.079,.967,AZUR,ÉMAIL),(.718,.066,1.053,FER_DORE,LAITON),
                             (.798,.117,1.131,NACRE,GRÈS)]:
        o.bloc(bord(94.381,.0,REZ+y),(prof,h,10.287),ton,mat)
    for i in range(-4,5):
        a=bord(93.947,i*.641,REZ+.434)
        rosace(o,a,Z,Y,.183,CIEL if i%2 else FER_DORE,ÉMAIL,8)
    q=bord(89.306,.0,REZ)
    marqueterie(o,q,.047,1.377,15,[ENCRE,CIEL,PIERRE],AZUR,1)
    marqueterie(o,q,1.548,.372,24,[MALACHITE,ENCRE],FER_DORE,1)


def gloriette(g,o,c,p,r,s):
    # Le bronze et les nervures se poursuivent sous le toit. Elles se
    # voient en regardant depuis une arcade vers le château.
    e=5.413
    t=3.817
    for j in range(8):
        u=radial((j+.5)*tau/8.)
        a=p+u*t
        colonne(o,a,e,.292,ALBATRE,True)
        c.fut(a,a+Y*e,.381,.334,NACRE,PLEIN,9)
        b=p+radial((j+1.5)*tau/8.)*t
        o.poutre(a+Y*e,b+Y*e,.481,ALBATRE,GRÈS,.559)
        o.poutre(a+Y*(e+.166),b+Y*(e+.166),.082,FER_DORE,LAITON,.685)
        o.poutre(a+Y*(e-.293),b+Y*(e-.293),.131,NACRE,GRÈS,.61)
        o.poutre(a+Y*e,p+Y*(e+1.227),.15,FER_DORE,LAITON)
        if j%2==1:
            w=(b-a).normalized()
            v=w.cross(Y)
            a0=a.lerp(b,.5)
            if j in [1,5,3]:
                for k in (-1,1):
                    q=a0+w*k*.779+Y*(e-.241)
                    tresse(o,q,v,r,r.uniform(1.47,2.351),.728,True)
                ramee(g,a0+Y*(e+.259),angle(w),r,4,1.127,1.62,377)
            arc(o,a0+Y*3.314,w,v,(a-b).length*.5,1.83,.223,.348,NACRE,11)
        else:
            poterie(g,c,a.lerp(b,.5),.0,r,1.331,(j+s)%5)
    disque(o,p+Y*(e+.486),Y,t+.633,.214,NACRE,GRÈS,16)
    dome(o,p+Y*(e+.496),4.817,5.723,r,16)
    for h,l,m in [(4.981,.916,AZUR),(4.993,.733,FER_DORE)]:
        anneau(o,p+Y*h,X,Z,l,.057,m,LAITON,28)
    o.fut(p+Y*3.226,p+Y*(e+.648),.032,.032,OR,LAITON,7)
    bleue(o,p+Y*3.446,X,1.291)
    g.eclairer(p+Y*3.269,"94f7ff",8.926,2.621)
    for d,w,k in [(.0,.827,1),(.948,.916,2),(2.012,.269,1)]:
        marqueterie(o,p,d,w,24,[MALACHITE,ENCRE,FER_DORE],GIVRE,k)


def halte_basse(g,o,c,r):
    a=PALIERS_EST[-1]
    for s in (-1,1):
        p=bord(205.9,s*9.137,1.281)
        escalier(o,c,p,bord(a[1],9.137*s,a[2]),4.981,14,Z)
        q=bord(211.28,s*9.137,1.281)
        palier(o,c,q,10.837,10.777,3.311,ALBATRE)
        for k in (-1,1):
            t=q+X*4.617*k+Z*4.641*s
            lampion(g,o,c,t,X,.983,True)
            f=q+Z*4.924*k
            o.bloc(f+Y*.018,(10.82,.044,.224),FER_DORE,LAITON)
        gloriette(g,o,c,q,r,s)
        for j in range(9):
            b=q+Z*s*r.uniform(5.671,8.314)+X*r.uniform(-5.,3.)
            b.y=1.054
            g.pose("jardins","Nenuphar%d"%(j%3),b,r.uniform(.0,tau),r.uniform(.823,1.84),237)
    a=bord(211.28,.0,1.281)
    palier(o,c,a,4.441,7.618,2.673,IVOIRIN)
    for s in (-1,1):
        q=a+X*2.117*s
        o.bloc(q+Y*.016,(.176,.04,7.511),AZUR,ÉMAIL)
        for j in (-1,1):
            lampion(g,o,c,q+Z*j*3.242,Z,.701,True)
        for k in range(3):
            ramee(g,q+Z*(k-1)*2.751+X*.137*s,pi*.5,r,1 if s<0 else 2,1.116,.537,273)
    # Un petit débarcadère côté nord. La planche d'embarquement remonte
    # de la barque à la terrasse sans bord saillant sous le pied.
    for s in (-1,1):
        a=bord(216.605,s*9.137,1.281)
        b=bord(217.677,s*9.137,1.133)
        for lot in o,c:
            ruban(lot,a,b,-Z,2.629,CHENE,BOIS)
        palier(o,c,b+X*.311,.667,2.629,.257,CHENE,BOIS)
        for k in (-1,1):
            o.poutre(a+Z*1.286*k,b+Z*1.286*k,.078,FER_DORE,LAITON,.121)
            t=a+Z*k*1.542
            o.fut(t-Y*2.761,t+Y*.473,.168,.141,NOYER,BOIS,11)
            disque(o,t+Y*.479,Y,.146,.039,FER_DORE,LAITON,10)
            c.fut(t-Y*.338,t+Y*.533,.164,.157,NOYER,PLEIN,9)
    for k in range(7):
        a=bord(220.124,13.644-k*1.346,1.047)
        o.fut(a-Y*3.416,a+Y*.997,.108,.094,CHENE,BOIS,9)
        disque(o,a+Y*1.013,Y,.121,.073,FER_DORE,LAITON,9)
    g.pose("gondoles","Nacre",bord(219.126,9.441,1.024),pi,1.,362)


def mail(g,o,c,r):
    for k in range(2):
        s=(-1,1)[k]
        q=bord(87.43,s*44.113,REZ)
        palier(o,c,q,5.784,76.184,.312,IVOIRIN)
        for i in range(10):
            t=bord(87.43,s*(10.876+i*7.193),REZ)
            for k0 in (-1,1):
                a=t+X*k0*2.473
                o.bloc(a+Y*.009,(.148,.021,7.311),AZUR,ÉMAIL)
                if i%2==0:
                    poterie(g,c,t+X*3.461*k0-Y*.129,.0,r,1.411,(i+k0)%5)
                else:
                    t0=t+X*4.358*k0-Y*.126
                    massif(g,o,c,t0,pi*.5,6.382,2.421,i%6,1.176,.401,1)
        for i in (0,1,2,3):
            t=bord(87.43,s*(18.987+14.181*i),REZ)
            for k0 in (-1,1):
                a=t+X*2.531*k0
                colonne(o,a,4.816,.231,ALBATRE,True)
                c.fut(a,a+Y*4.771,.338,.259,NACRE,PLEIN,8)
                b=a+Y*4.827
                c0=b-Z*s*8.46
                f=a-Z*s*8.211
                colonne(o,f,4.816,.214,ALBATRE,True)
                c.fut(f,f+Y*4.771,.321,.238,NACRE,PLEIN,8)
                o.poutre(c0,b+Z*s*.833,.181,FER_DORE,LAITON,.281)
                for j in range(3):
                    a0=b-Z*s*j*2.911
                    ramee(g,a0+Y*.117,angle(Z*s),r,5 if i%2==0 else 0,1.281,1.574,215)
            t+=Y*4.916
            for j in range(10):
                a=t+Z*s*(.761-.967*j)
                o.poutre(a-X*2.978,a+X*2.978,.159,NOYER,BOIS,.14)
                if j%2==1:
                    for m in (-1,1):tresse(o,a+X*1.714*m,X*m,r,r.uniform(.517,1.413),.727,True)
    # Continuité au ras des cyprès du jardin et au-dessus des anciennes allées.
    palier(o,c,bord(64.728,81.714,REZ),45.631,4.772,.286,IVOIRIN)
    for x in (45.416,65.848,87.43):
        marqueterie(o,bord(x,81.714,REZ),.043,1.937,21,[MALACHITE,ENCRE,PIERRE],AZUR,2)

def miroirs(sortie):
    g=Fabrique("Miroirs004","rovia",sortie)
    r=g.r
    cle="jardin_des_miroirs"
    o=g.lot(cle,"MiroirsDuLevant")
    c=g.contact(cle,"DesMiroirs")
    eau=g.lot(cle,"EauxDesMiroirs")
    eau_vive(g,o,c,eau,r)
    # Deux brassées de feuillages s'écartent devant la vasque de tête.
    for s in (-1,1):
        a=bord(93.466,5.451*s,REZ)
        lampion(g,o,c,a,X,1.34,True)
        q=bord(112.77,18.42*s,9.857)
        chene(g,o,c,q,.913*s,14.791 if s>0 else 12.498,r,.934)
        for k in range(18):
            f=q+radial(k*1.829)*r.uniform(1.967,3.795)
            couleur(g,f,r.random()*tau,r,r.uniform(.79,1.516),int(k%5))
    g.ajouter(cle,o,c,eau)
    for cle,nom,fonction in [("portique_des_miroirs","GlycinesDuMail",mail),
                             ("deux_gloriettes","GloriettesDuLac",halte_basse)]:
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        fonction(g,o,c,r)
        g.ajouter(cle,o,c)
    g.finir(tuple(bord(142.41,.0,7.)),142.)
