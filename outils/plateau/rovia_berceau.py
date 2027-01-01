"""Anse du Feu. Trois horizons différents entre l'estuaire et le port.

La roche enjambe le bras d'eau. Les deux appuis sont usés par la houle.
Les témoins en contrebas prolongent l'ancienne ligne de la falaise.
"""
from rovia_rivages import *
from voilure_blender import toile_tendue
from rovia_sylves import retombee
from rovia_ripisylve import roseau, saule
from rovia_vallons import recif
from rovia_corniches import eclat
from rovia_goulets import tresse
from rovia_sylvain import drapeau
from rovia_lieux import TRAJET_FEU

CRAIE="e1d7b6"
SABLE="ceb999"
OMBRE="87a0a9"
GIVRE="f4f4d5"
BLEU="29667a"
SILEX_NOIR="596867"
LAQUE="ae4331"

# Coupe dans le plan transversal. Les quatre cotes de chaque échantillon
# définissent les deux bords. Au sommet, le faîte perd de la hauteur à
# droite. Les deux pieds descendent sous le fond du chenal.
PROFIL=[
    (-35.,-6.,-78.,-7.),(-37.,.6,-77.,.7),(-38.,2.8,-74.,3.2),
    (-35.,4.7,-74.,5.),(-34.,8.,-72.,7.),(-32.,10.,-70.,8.5),
    (-33.,13.,-68.,11.),(-31.,17.,-67.,17.),(-29.,20.,-66.,22.),
    (-28.,21.3,-63.,27.),(-23.,22.2,-61.,32.),(-22.,26.,-59.,36.),
    (-20.,30.,-55.,39.),(-15.,34.,-51.,41.),(-13.,36.,-47.,44.),
    (-10.,37.,-40.,45.),(-5.,37.5,-35.,49.),(-3.,40.1,-28.,52.),
    (1.,40.7,-19.,53.),(4.,39.4,-12.,54.),(8.,39.6,-6.,52.),
    (13.,38.1,2.,54.),(16.,35.6,10.,54.7),(19.,35.,18.,58.),
    (21.,30.,26.,60.),(24.,28.,31.,59.),(25.,26.,38.,61.),
    (26.,22.,42.,62.),(26.,18.,47.,60.),(27.,14.,52.,57.),
    (31.,11.,58.,54.),(33.,8.,61.,49.),(33.,4.,67.,42.),
    (35.,2.,71.,32.),(36.,.8,79.,19.),(35.,-.4,82.,10.),(34.,-7.,89.,-6.)
]
# Section de la lèvre, du fond de l'évidement jusqu'à la crête. Les étages
# se prolongent sur la face aval et se raccordent sous le ventre de l'arche.
TRANCHE=[(.0,-.52),(-.022,-.12),(.018,.344),(.052,.723),(.106,.862),
         (.193,.91),(.211,1.016),(.346,1.052),(.536,1.04),(.564,.962),
         (.627,.992),(.783,.914),(.916,.743),(.986,.34),(1.,-.178),
         (.96,-.49),(.886,-.797),(.85,-.942),(.692,-1.017),(.67,-.94),
         (.558,-.994),(.428,-1.053),(.359,-1.028),(.328,-.963),(.273,-.928),
         (.218,-.956),(.132,-.89),(.058,-.739)]


def face_roche(o,c,a,b,d,centre,pigment):
    # Chaque triangle conserve son sens quand l'arête change de pente.
    if (b-a).cross(d-a).dot((a+b+d)/3.-centre)<0.: b,d=d,b
    o.face([a,b,d],pigment,ROC)
    c.face([a,b,d],pigment,PLEIN)


def ouverture(g,o,c,p,u,v,r,branches):
    derniers=[]
    milieux=[]
    for i,(l,y,b,h) in enumerate(PROFIL):
        a=p+u*l+Y*y
        z=p+u*b+Y*h
        e=15.3+2.996*sin(.47*i)+.973*sin(1.76*i)+abs(l*.135)
        biais=4.67*cos(.35*i)-2.004*sin(.176*i)
        m=(a+z)*.5+v*biais
        points=[]
        for j,(s,d) in enumerate(TRANCHE):
            dent=(.256+.243*cos(.318*i+.61*j))*r.uniform(-1.,1.)
            corr=.235*sin(j*.462+i*.681)+dent
            recul=r.uniform(-.347,.391)+.993*cos(.486*i+.516*j)+.73*sin(1.224*i-.307*j)
            q=a.lerp(z,s)+v*(e*d+biais+recul)+Y*corr+u*(dent*1.527)
            points.append(q)
        if derniers:
            centre=(m+milieux[-1])*.5
            for j,q in enumerate(points):
                avant=derniers[j-1]
                ton=melange(OMBRE,.779+r.random()*.438) if j in [0,1,2,3,4,27] else (
                    melange(SABLE,.617+r.random()*.241) if j in [6,10,19,23,25] else
                    melange(CRAIE,.818+r.random()*.246))
                face_roche(o,c,avant,derniers[j],q,centre,ton)
                face_roche(o,c,avant,q,points[j-1],centre,melange(ton,r.uniform(.894,1.096)))
        derniers=points
        milieux.append(m)
        if 11<=i<=30:
            q=points[14]-Y*.542
            if i in (12,17,19,23,27,29):
                saule(g,c,q-Y*.331,angle(u)+r.uniform(-1.75,1.261),
                      r.uniform(7.741,16.217),1 if i%2 else 3,r.uniform(.929,1.419))
            for j in (13,14,15,16):
                g.pose("frondes","Canop%d"%r.randrange(7),points[j]-Y*.474,r.uniform(.0,tau),
                       (r.uniform(3.4,6.569),r.uniform(1.46,2.411),r.uniform(2.648,4.264)),641)
            for s,k in ((1,11),(-1,18)):
                if r.random()>.43:
                    q=points[k]+v*s*.474
                    banquette(g,q,s*v,6.527,r.uniform(3.42,8.15),6.842,r,True)
                if i%3==0:
                    q=points[5 if s==1 else 26]
                    for j in (-1,0,1):
                        tresse(branches,q+u*(j*.668)-v*s*.23,v*s,r,r.uniform(1.327,5.628),1.415,j==1)
        if i in (4,8,10,14,24,28,30,31,33):
            for j in [5,25]:
                q=points[j]-v*(1.042 if j==5 else -1.042)
                banquette(g,q,v*(1. if j==5 else -1.),r.uniform(4.37,9.277),
                          r.uniform(2.614,6.616),5.113,r,i%3==1)
                if i in (10,30,33): pousse(g,branches,q,v*(1. if j==5 else -1.),r,2.236,c)


def roche(g,o,c,p,r,largeur,haut,prof,angle0,branches=None):
    """Dent incisée, couronne en dévers et bancs partagés avec les rives."""
    u=radial(angle0)
    v=u.cross(Y)
    # Dériver le contact de toutes les facettes du prisme, pas de son aplomb.
    rng=r.getstate()
    eclat(o,p-Y*3.114,u,v,largeur,haut+3.114,prof,r,CRAIE)
    r.setstate(rng)
    eclat(c,p-Y*3.114,u,v,largeur,haut+3.114,prof,r,CRAIE)
    sommet=p+Y*haut
    if branches:
        pousses=max(1,int(largeur/6.1))
        for i in range(pousses):
            q=sommet+u*((i-(pousses-1)*.5)*3.11)-Y*min(1.186,haut*.078)
            pousse(g,branches,q,v,r,r.uniform(1.473,3.54),c)
        for k in (-1,1):
            calotte(g,sommet+v*k*prof*.239-Y*.36,v*k,largeur*.74,prof*.38,r,1.621,True,312)
    return sommet

def batture(g,p,u,v,r,k):
    """Sillage de pierres de plus en plus basses dans le prolongement d'une dent."""
    for j in range(5):
        e=(1.-j*.162)*r.uniform(4.15,7.194)
        q=p+u*(8.+j*3.767)+v*r.uniform(-3.682,2.77)
        recif(g,q,u,v,e,r,k,True)
        for i in range(3):
            a=q+v*r.uniform(-3.713,5.641)+u*r.uniform(2.156,4.876)
            a.y=1.018
            g.pose("jardins","Nenuphar%d"%r.randrange(3),a,r.random()*tau,r.uniform(.748,1.623),165)


def porche(g,r):
    cle="arche_percee"
    rocher=g.lot(cle,"FalaiseDesVents")
    o=g.lot(cle,"EpineDuRoc")
    c=g.contact(cle,"FalaisesPercees")
    v=radial(.134)
    u=Y.cross(v)
    p=point(3364.,0.,859.)
    ouverture(g,rocher,c,p,u,v,r,o)
    # La même faille ressort de chaque côté, au pied de la pile de gauche
    # puis sur la face aval. Le batelier peut en faire le tour par le nord.
    for j,(x,z,w,h,d) in enumerate([
            (58.,-16.,22.1,40.4,26.8),(48.,-25.,14.6,32.8,18.3),
            (35.,-20.,11.1,19.5,12.4),(37.,22.,11.8,17.1,21.7),
            (45.,29.,13.6,22.2,15.2),(48.,40.,9.1,8.2,21.1),
            (-50.,17.,24.1,19.7,22.8),(-70.,17.,17.2,14.4,11.9),
            (-64.,-17.,14.7,25.9,22.9),(-57.,-21.,13.2,31.8,20.2),
            (-48.,-22.,10.4,20.,16.8),(-45.,-34.,11.1,8.9,13.2),
            (-83.,2.,9.7,15.1,11.8),(-93.,3.,5.8,9.9,11.9)]):
        q=p+u*x+v*z+Y
        roche(g,rocher,c,q,r,w,h,d,angle(u)+r.uniform(-.272,.348),o if j in [0,1,6,9,10] else None)
        if j in (1,5,8,11,13):
            batture(g,q,v*(1. if z>0. else -1.),u,r,1)
        if j in (0,1,3,7,9,10):
            q+=v*(.411*d*(1. if z>0. else -1.))
            for i in (-1,0,1):
                f=q+u*i*w*.293+Y*(h*.701)
                banquette(g,f,v*(1. if z>0. else -1.),w*.438,h*.384,6.11,r,j%2==0)
    # L'épave a pris appui sur la roche en bord de chenal.
    # Au retour, le batelier découvre son flanc ouvert.
    v=-v
    q=p-u*34.113+v*17.141+Y*1.126
    epave(g,o,c,q,v,u,r)
    g.ajouter(cle,rocher,o,c)


def epave(g,o,c,q,v,u,r):
    """Mât rompu, étrave soulevée, couples visibles et traces de réparation."""
    def coque(t,s,h):
        w=1.967*(.979-(2*t-1.)**2*.937)*(.433+.609*h)
        return q+v*(t-.5)*12.873+u*(w*s+h*.424)+Y*(h*1.827+t*t*1.541-1.153+w*s*.231)
    for i in range(19):
        t=i/18.
        for s in (-1.,1.):
            a=coque(t,s,.0)
            b=coque(t,s,.34)
            d=coque(t,s,1.)
            if s==1. and 4<=i<=8: d=b+Y*r.uniform(.247,.594)
            o.courbe([a,b,d],[.128,.134,.09],FONCE,TRONC,6)
            if i==0: continue
            n=coque((i-1)/18.,s,.0)
            m=coque((i-1)/18.,s,1.)
            c.face([n,a,d,m],FONCE,PLEIN)
            for j in range(7):
                if s==1. and 4<=i<=9 and j>1: continue
                m=coque((i-1)/18.,s,(j+.46)/7.)
                n=coque(t,s,(j+.46)/7.)
                if j==6:
                    o.poutre(m,n,.14,OR,LAITON,.267)
                    c.poutre(m,n,.149,CHENE,PLEIN,.29)
                else:
                    o.poutre(m,n,.273,[FONCE,CHENE,FONCE,"774c2e","953f2b",LAQUE][j],BOIS,.149)
    for i in range(16):
        t=i/15.
        a=coque(t,-1.,.992)
        b=coque(t,1.,.992)
        if i in (0,5,6,7,8,10): continue
        o.poutre(a,b,.123,CHENE,BOIS,.742)
        c.poutre(a,b,.126,FONCE,PLEIN,.742)
    a=coque(.712,0.,.51)
    b=a+Y*9.952-u*2.013+v*1.172
    o.fut(a,b,.266,.129,FONCE,TRONC,13)
    c.fut(a,b,.274,.14,FONCE,PLEIN,10)
    for j in range(4):disque(o,b-Y*(.128+j*.073),Y,.154,.059,CORDAGE,BOIS,10)
    espar=a.lerp(b,.791)
    o.poutre(espar+u*3.724,espar-u*2.64,.124,CHENE,BOIS)
    for s in (-1,1):
        cable(o,b-Y*.157,coque(.821,s,.99),.495,.044)
        cable(o,espar+u*s*2.574,coque(.417,s,.99),.911,.027)
    # Un petit foc déchiré accroche le jour devant la pierre sombre.
    coin=coque(.38,1.,.839)+Y*.734
    toile_tendue(o,espar+u*.36,espar+u*2.424,coin+u*.924,coin,GIVRE,LAQUE,
                 v*.841,.318,5,12,.017,1)
    cable(o,coin,coque(.155,1.,.966),.461,.028)
    drapeau(o,b-Y*.451,v,u,2.714,.841,LAQUE,.217)
    lanterne(o,espar+u*3.259-Y*.613,v,1.432)
    cable(o,espar+u*3.259,espar+u*3.259-Y*.461,.05,.024)
    g.eclairer(espar+u*3.259-Y*.627,"ffb658",8.92,1.736)
    for j in range(7):
        a=coque(.137+.029*j,1.,.874)
        tresse(o,a,u,r,r.uniform(.67,1.479),1.346,j%2==1)
    for k in range(3):
        q0=q+v*(k-1)*3.764
        q0.y=1.049
        g.pose("torrents","EcumePlaque",q0,angle(v),(.932,1.,.812),163)

def amer(g,o,c,p,v,u,s,r):
    """Deux cloches de brume suspendues à des potences en col de cygne."""
    ton=LAQUE if s<0. else BLEU
    o.fut(p-Y*5.918,p+Y*1.196,3.519,2.788,SILEX_NOIR,ROC,9)
    c.fut(p-Y*5.925,p+Y*1.194,3.52,2.79,SILEX_NOIR,PLEIN,9)
    for k in range(10):
        d=radial(k*tau/10.)
        t=p+d*2.821
        t.y=1.026
        g.pose("torrents","EcumePlaque",t,angle(d),(.862,1.,1.372),206)
        if k%2==0:
            recif(g,t,d,d.cross(Y),r.uniform(1.48,2.735),r,1)
    for h,l,w,teinte,mat in [(1.196,.197,2.941,CRAIE,GRÈS),(1.426,.294,2.689,ton,ÉMAIL),
                             (1.641,.176,2.528,OR,LAITON),(1.85,.361,2.169,SABLE,GRÈS),
                             (4.651,.348,1.694,ton,ÉMAIL),(4.874,.119,1.738,OR,LAITON),
                             (7.625,.316,1.486,SABLE,GRÈS),(7.972,.462,1.681,IVOIRE,GRÈS)]:
        disque(o,p+Y*h,Y,w,l,teinte,mat,12)
        disque(c,p+Y*h,Y,w,l,SABLE,PLEIN,12)
    o.fut(p+Y*1.672,p+Y*7.978,1.916,1.34,CRAIE,BLOC,12)
    c.fut(p+Y*1.672,p+Y*7.978,1.916,1.34,CRAIE,PLEIN,12)
    for i in range(12):
        d=radial((i+.5)*tau/12.)
        o.poutre(p+Y*2.172+d*1.842,p+Y*7.427+d*1.311,.116,ton,ÉMAIL,.479)
        disque(o,p+d*1.693+Y*4.637,d,.162,.13,OR,LAITON,10)
    pivot=p+Y*8.227
    for j in (-1,1):
        a=pivot+v*(j*.932)-u*.369
        b=a+Y*5.482
        o.fut(a,b,.357,.222,ton,FER,10)
        o.courbe([b-Y*.071,b+Y*1.791+u*.739,b+Y*2.056+u*1.967,
                  b+Y*1.767+u*2.768,b+Y*1.116+u*3.198],[.227,.202,.171,.124,.091],ton,FER,8)
        o.poutre(a+Y*4.416,b+Y*1.624+u*2.624,.169,OR,LAITON)
        for h in (.18,1.,4.517,5.483):disque(o,a+Y*h,Y,.347,.166,OR,LAITON,12)
        c.fut(a,b,.351,.246,FONCE,PLEIN,9)
    f=pivot+u*2.829+Y*6.616
    o.poutre(f-v*1.224,f+v*1.224,.217,OR,LAITON)
    a=f-Y*1.001
    o.poutre(f,a,.112,LAQUE,FER)
    for h,k,w,d in [(0.,.252,.284,.56),(.252,.467,.56,.674),(.719,.716,.674,.841),
                    (1.435,.438,.841,1.193),(1.873,.164,1.193,1.422)]:
        o.fut(a-Y*h,a-Y*(h+k),w,d,OR,LAITON,24)
        disque(o,a-Y*(h+k),Y,d*1.052,.083,SILEX_NOIR,FER,24)
    o.boule(a-Y*2.102,(.26,.439,.26),FONCE,FER,12,8)
    for j in (-1,1):
        anneau(o,a-Y*1.128+v*j*.739,u,Y,.311,.049,ton,FER,16)
    p0=pivot-u*.545+Y*10.057
    o.fut(pivot,p0,.176,.085,FONCE,BOIS,10)
    drapeau(o,p0-Y*.832,v,u,4.117,1.227,ton,.736)
    lanterne(o,p0+Y*.331,v,2.786)
    g.eclairer(p0+Y*.211,"ffa96b",14.628,1.564)
    for j in range(9):
        d=radial(tau*j/9.)
        q=p+d*2.183+Y*1.597
        couleur(g,q,angle(d),r,1.024,(j+2)%5)


def vigies(g,b,r):
    cle="cloches_de_brume"
    o=g.lot(cle,"ClochesDeLaPasse")
    c=g.contact(cle,"Cloches")
    for s,k in ((-1,86.),(1,111.)):
        p,v,u=b.au(k,s)
        a=p+u*(16.711 if s>0 else 21.326)
        amer(g,o,c,a,v,-u,s,r)
        batture(g,a,u,v,r,2)
    g.ajouter(cle,o,c)

def echancrure(g,o,rocher,c,b,s,d,r,fraiche=False):
    """Les replats des deux rives se répondent sans se faire face."""
    p,v,u=b.bord(d,s,1.,271.)
    h=max(3.12,min(42.,b.t.hauteur((p-u*18.).x,(p-u*18.).z)-1.12))
    q=p+u*5.927
    w=r.uniform(12.063,27.756)
    for j in range(4):
        t=r.uniform(-.45,.53)
        q0=q+v*(j-1.42)*w*.636+u*(8.*sin(t*3.)+4.713)
        haut=h*(.362+.614*sin((j+.316)*.785))
        ro=angle(v)+r.uniform(-.329,.254)
        a=roche(g,rocher,c,q0,r,w,haut,r.uniform(17.,29.),ro,o if j%2==1 else None)
        if j==2:
            saule(g,c,a-Y*.914,angle(v),r.uniform(9.176,14.18),3 if fraiche else 1)
        if j==0 or j==3:
            batture(g,q0+u*5.322,u,v,r,1)
        for i in range(5):
            q1=q0+v*(i-2)*1.621+u*8.46+Y*(haut*r.uniform(.593,.82))
            banquette(g,q1,u,6.43,4.784,10.936,r,True)
            if i==4:tresse(o,q1,u,r,r.uniform(3.171,6.762),1.473,True)
        for i in range(8):
            q1=q0+u*r.uniform(7.46,12.338)+v*r.uniform(-6.481,7.89)
            g.pose("jardins","Nenuphar%d"%((i+j)%3),q1+Y*.018,r.uniform(.0,tau),r.uniform(.624,1.479),142)
            if fraiche and i%2==0:
                roseau(g,q1-Y*.405,r.random()*tau,r,r.uniform(1.34,2.426),j%3)
    if fraiche:
        for i in range(2):
            t=q+u*(21.618-1.094*i)+v*(i-.5)*8.451
            z=h*(.768-i*.052)
            roche(g,rocher,c,t-u*6.428,r,13.418,z-.526,12.784,angle(v))
            projetee(g,t,angle(u),z,6.28-i*3.272,3.911+i*1.643,r,i==0)


def aiguille(g,o,c,p,branches,u,v,r,w,h,l,numero):
    """Colonnes usées du large. La même arête guide la pierre, les
    contacts de navigation et les plantes qui débordent des surplombs."""
    n=13
    derive=u*r.uniform(-.26,.19)*w+v*r.uniform(-.17,.23)*l
    pieds=[r.uniform(.764,1.116) for _ in range(n)]
    eclats=[r.uniform(-.043,.056) for _ in range(n)]
    avant=[]
    etages=[(-3.7/h,1.176),(.041,1.115),(.177,.81),(.254,.796),(.354,.957),
            (.376,.912),(.518,.688),(.733,.737),(.749,.531),(.819,.559),(.964,.486),(1.,.276)]
    for j,(t,k) in enumerate(etages):
        anneau=[]
        a=p+Y*t*h+derive*t
        for i in range(n):
            angle0=tau*i/n+.076*sin(t*4.9)+.106*numero
            arc=v*(cos(angle0)*l*.56)+u*(sin(angle0)*w*.562)
            plisse=pieds[i]*k*r.uniform(.913,1.082)
            inclinaison=eclats[i]*(min(1.,t*4.) if t<.24 else .59 if t>.934 else 1.)
            anneau.append(a+arc*plisse+Y*(inclinaison*h+.433*cos(angle0)))
        if not avant:
            for lot in o,c: lot.face(anneau,OMBRE,ROC)
        else:
            for i,bord in enumerate(anneau):
                ton=["bda583","acc8bb","aaa692","c8ba98","cdc392"][i%5]
                if j==1:ton="637b76"
                if j in (3,8):ton="657778"
                if j==10:ton="e0ce9f"
                for face in [[avant[i-1],anneau[i-1],bord],[avant[i-1],bord,avant[i]]]:
                    pigment=melange(ton,r.uniform(.894,1.113))
                    o.face(face,pigment,ROC)
                    c.face(face,pigment,PLEIN)
        avant=anneau
        if j in (1,4,7,9):
            for i in range((numero+j)%3,n,3):
                q=anneau[i]
                e=q-a
                e.y=.0
                e.normalize()
                largeur=max(2.42,.372*w*k)
                banquette(g,q+e*.918,e,largeur,min(6.481,.29*h),5.41,r,j!=1)
                if j>=4 and i%2==1:
                    tresse(branches,q+e*1.287,e,r,r.uniform(2.936,7.44),1.685,True)
                if j==7 and i==7:
                    pousse(g,branches,q,e,r,2.482,c)
    for lot in o,c:lot.face(list(reversed(avant)),CRAIE,ROC)
    sommet=p+derive+Y*h
    calotte(g,sommet-Y*.281,u,w*.361,l*.347,r,1.816,True,393)
    return sommet


def corbeille(g,o,rocher,c,r):
    """Jardin d'une langue de terre isolée, à l'intérieur du dernier coude.

    Le premier ressaut laisse voir le fanal. Les trois sources se rassemblent
    au pied des arbres avant la traversée de la baie.
    """
    u=radial(-2.436)
    v=Y.cross(u)
    a=point(3669.,1.,942.)
    for j,(l,k,h,w) in enumerate([(-29.,-8.,3.46,15.),(-22.,2.,9.26,16.),(-15.,8.,12.45,12.),
                                (-7.,1.,23.76,14.),(.0,.0,31.25,18.),(9.,2.,28.752,16.),
                                (19.,.0,18.16,19.),(25.,-6.,15.25,16.),(31.,-13.,6.27,11.),
                                (18.,17.,8.66,9.),(-11.,22.,5.73,11.),(6.,21.,4.14,13.)]):
        q=a+v*l+u*k
        b=roche(g,rocher,c,q,r,w,h,18.914,angle(v)+r.uniform(-.47,.34),o)
        if j in (1,2,4,6,9,10):saule(g,c,b-Y*.874,angle(v)+j*.343,r.uniform(9.241,16.37),j%4)
        for k0 in range(3):
            n=(u+v*(k0-1)*.477).normalized()
            f=q+n*r.uniform(7.546,10.414)+Y*(h*(.336+.19*k0))
            banquette(g,f,n,r.uniform(5.127,9.284),max(3.876,h*.468),7.591,r,True)
            if j%2==0:
                tresse(o,f,n,r,r.uniform(1.335,4.162),1.477,True)
    for j,(l,k,h,m) in enumerate([(-4.,13.781,21.,3.459),(3.,13.416,27.,6.13),(11.,12.71,19.,1.692)]):
        p=a+v*l+u*k
        roche(g,rocher,c,p-u*4.6,r,10.,h-.7,10.,angle(v))
        projetee(g,p,angle(u),h,m,5.396+.741*j,r,j==1)
    for j in range(17):
        x=j/16.
        q=a+v*((x-.5)*68.)+u*(8.+sin(pi*x)*22.)
        if j%3==0:
            recif(g,q,u,v,r.uniform(3.46,6.237),r,1,True)
        roseau(g,q-Y*.31,j*.73,r,1.785,j%3)
        for k in range(5):
            p=q+v*r.uniform(-2.127,2.213)+u*r.uniform(1.13,7.239)+Y*.016
            g.pose("jardins","Nenuphar%d"%((j+k)%3),p,k*1.97,r.uniform(.824,1.923),134)


def aiguilles(g,o,rocher,c,b,t,r):
    """Dernier toit de l'ancienne falaise et jardin à l'abri sous le vent."""
    p,v,u=b.au(t,-1.)
    p+=u*56.1
    for i,(l,d,h,w) in enumerate([(4.,.0,41.,15.8),(9.,8.,56.,10.1),(-1.,15.,36.,17.3),
            (-5.,21.,17.,15.2),(-7.,-4.,21.,10.3),(14.,-16.,34.,9.1),(8.,-23.,13.,8.4),
            (-8.,-25.,8.,13.4),(-11.,8.,11.,17.3)]):
        a=p+u*l+v*d
        if i in (0,1,2,5):
            sommet=aiguille(g,rocher,c,a,o,u,v,r,w*1.287,h,19.742,i)
        else:
            sommet=roche(g,rocher,c,a,r,w,h,17.713,angle(v)-.291,o)
        if i in (0,3): saule(g,c,sommet-Y*.987,angle(u),12.351,3)
        if i>3:
            a+=v*4.169
            batture(g,a,-u,v,r,2)
            calotte(g,sommet-u*.491,-u,7.824,5.691,r,1.126,True,386)
    for j in range(12):
        t=j/12.
        q=p-u*(19.+5.*sin(t*pi))+v*(t-.5)*43.
        roseau(g,q-Y*.548,r.uniform(.0,tau),r,r.uniform(1.458,3.147),j%2)
        for i in range(7):
            a=q-u*r.uniform(1.84,8.802)+v*r.uniform(-3.14,3.142)+Y*.018
            g.pose("jardins","Nenuphar%d"%((j+i)%3),a,r.random()*tau,r.uniform(.787,1.676),177)


def approche(g,o,rocher,c,r):
    """Les sources longent la crête et tombent derrière les claveaux du port."""
    # Avec leur jet vers le canal, les nappes restent en retrait du tablier.
    for j,(x,z,h,w,a) in enumerate([(3746.,842.3,30.77,6.671,1.79),
                   (3782.1,843.04,32.14,6.59,1.49),(3792.1,843.24,32.27,2.44,1.464),
                   (3814.,841.8,29.363,3.419,1.79),(3881.,845.5,23.64,6.73,2.)]):
        p=point(x,1.,z)
        v=radial(a)
        u=Y.cross(v)
        q=p-v*7.884
        roche(g,rocher,c,q,r,12.414,h-.849,16.843,angle(u))
        projetee(g,p,a,h,w,3.125,r,j in (0,1,4))
        for s in (-1.,1.):
            for i in range(3):
                q0=p+u*s*(w*.61+1.116)+Y*(h*(i+.771)*.226)-v*(i*.814)
                banquette(g,q0,v,4.976,h*.342,10.417,r,True)
            calotte(g,p-v*3.918+u*w*.911*s+Y*(h-.61),v,6.872,8.742,r,1.481,True)
        if j in (0,3,4):
            q=p+Y*(h-.84)-v*6.872+u*4.972
            pousse(g,o,q,v,r,3.816,c)
            for k in range(3): tresse(o,q+v*5.817+u*(k-1),v,r,r.uniform(3.419,7.619),1.821,True)
    # Les voiles du second repli répondent au premier plan des arches.
    for k in range(5):
        a=point(3673.+k*8.21,1.,837.-k*5.371)
        roche(g,rocher,c,a,r,12.731,8.+k*2.519,21.072,-.48,o if k%2==0 else None)
        if k%2==0: batture(g,a,Z,X,r,3)


def ressauts(g,o,c,t,r):
    """Le pli de la pente derrière le fanal se brise en virages de pierre.

    Ancrer les lèvres dans la pente réelle. La paroi redescend vers le
    balcon et la jetée suivant deux directions différentes.
    """
    for j,(origine,n,haut,largeur) in enumerate((
        ((3763.,804.),Z,52.,14.),((3782.,804.),Z,48.,12.),((3791.,804.),Z,57.,17.),
        ((3806.,804.),Z,43.,13.),((3815.,804.),Z,51.,14.),
        ((3809.,756.),-X,58.,17.),((3809.,769.),-X,51.,11.),((3809.,778.),-X,43.,17.),
        ((3809.,799.),-X,46.,12.),((3809.,806.),-X,49.,16.),
        ((3855.,833.),Z,40.,16.),((3865.,838.),Z,49.,13.),((3875.,838.),Z,45.,16.),
        ((3883.,845.),Z,32.,9.),((3896.,851.),Z,47.,14.),((3909.,859.),Z,38.,14.))):
        v=Y.cross(n)
        x,z=origine
        for k in range(3):
            y=haut-k*r.uniform(4.618,7.194)
            debut=point(x,.0,z)+v*r.uniform(-2.87,2.973)
            rive=t.rive(debut.x,debut.z,-n.x,-n.z,109.,y)
            if rive is None:continue
            q=point(rive[0],y,rive[1])+n*r.uniform(3.017,6.21)
            if q.z>836. and abs(q.x-3857.)<12.:continue
            w=largeur*r.uniform(.641,1.123)
            h=r.uniform(10.318,17.716)
            banquette(g,q,n,w,h,13.486,r,k==0 or j%3==0)
            if (j+k)%4==2:
                pousse(g,o,q-n*.891,n,r,r.uniform(2.612,4.157),c)
            if (j+k)%3==0:
                saule(g,c,q-n*2.091-Y*.926,r.uniform(.0,tau),r.uniform(8.13,13.21),j%4)
            for i in range(3):
                a=q+v*r.uniform(-w*.36,w*.36)
                retombee(g,a,n,r.uniform(2.141,6.737),r.uniform(.971,1.717),i==1)
                g.pose("frondes","Canop%d"%r.randrange(6),a-n*.62-Y*.355,angle(n),(1.72,.72,1.217),264)


def berceau(sortie):
    g=Fabrique("Berceau004","rovia",sortie)
    t=Relief(sortie)
    i=len(t.plan["voies"])
    t.plan["voies"].append(TRAJET_FEU)
    b=Bief(t,i)
    vigies(g,b,Random(19043))
    porche(g,Random(48001))
    for nom,ind,fiche in [
        ("promontoires",0,[(1,201.,False),(-1,296.,True),(1,351.,False)]),
        ("aiguilles",1,[(1,566.,True),(-1,712.,False)]),
        ("rideaux",2,[])]:
        r=Random(4711+ind*443)
        cle=nom+"_du_feu"
        o=g.lot(cle,"BosquetsFeu%d"%ind)
        c=g.contact(cle,"ChenalFeu%d"%ind)
        rocher=g.lot(cle,"FalaiseAmers%d"%ind)
        for s,d,f in fiche:
            echancrure(g,o,rocher,c,b,s,d,r,f)
        if ind==1:
            aiguilles(g,o,rocher,c,b,573.,r)
            corbeille(g,o,rocher,c,Random(4182607))
        if ind==2:
            approche(g,o,rocher,c,r)
            ressauts(g,o,c,t,Random(418172))
        g.ajouter(cle,o,rocher,c)
    g.finir((3364.,20.,859.),224.)
