"""Du seuil du jardin au palier sous la toile de Yofel, sans changement de scène."""
from rovia_huis import *
from rovia_yofel import HAUT,pose,parapet,bleue
from rovia_squares import marqueterie
from rovia_sylvain import feuille_dor
from rovia_ramees import poterie

NIVEAU=HAUT+.038
GRENAT="982434"
LAQUE="571628"
TAPIS="821b31"
JONQUILLE="f7c969"
LAPIS="254772"
DALLE="d9d4ca"
CORAIL="ca8562"
GIVRE="f6f1dc"
CELADON="437479"
MOYEU="88333d"


def sur_socle(x,z,y=.0):
    return point(2610.+x,NIVEAU+y,2690.+z)


def palier(o,c,p,w,d,ep=.249,col=DALLE,matiere=GRÈS):
    t=(w,ep,d)
    q=p-Y*(ep*.5)
    o.bloc(q,t,col,matiere)
    if c is not None:c.bloc(q,t,col,PLEIN)
    # Le filet en contrebas est lisible depuis les flancs des volées.
    if ep>.251:
        o.bloc(q-Y*ep*.337,(w+.053,.074,d+.047),OR,LAITON)
        o.bloc(q+Y*ep*.343,(w+.126,.091,d+.118),NACRE,GRÈS)


def courte_pile(o,c,p,r=.247,h=1.289):
    for y0,y1,a,b,col,mat in [(0.,.132,1.14,1.041,NACRE,GRÈS),(.112,.263,.891,.813,ALBATRE,GRÈS),
                              (.239,.286,1.,1.,FER_DORE,LAITON),(.286,.747,.627,.746,IVOIRIN,GRÈS),
                              (.737,.824,.874,1.12,OR,LAITON),(.818,.913,1.186,1.186,ALBATRE,GRÈS)]:
        o.fut(p+Y*y0*h,p+Y*y1*h,r*a,r*b,col,mat,8,True,angle=pi/8)
    o.boule(p+Y*h,(r*.714,r*.898,r*.714),FER_DORE,LAITON,10,7)
    if c is not None:c.fut(p,p+Y*h,r*.978,r*.978,NACRE,PLEIN,8)


def limon(o,c,a,b,decor=True):
    # Le profil de la rampe et les chapiteaux partagent les mêmes axes.
    u=b-a
    u.y=.0
    n=max(1,int(round(u.length/.512)))
    for y,ep,t,ton,mat in [(.159,.321,.392,NACRE,GRÈS),(.292,.065,.411,FER_DORE,LAITON),
                            (1.116,.188,.31,IVOIRIN,GRÈS),(1.232,.091,.266,FER_DORE,LAITON)]:
        o.poutre(a+Y*y,b+Y*y,ep,ton,mat,t)
    c.poutre(a+Y*.647,b+Y*.647,1.389,NACRE,PLEIN,.35)
    if not decor:return
    for j in range(1,n):
        p=a.lerp(b,j/n)
        for t,h,r0,r1,ton in [(.208,.259,.179,.124,ALBATRE),(.447,.17,.13,.079,NACRE),
                              (.593,.319,.071,.061,IVOIRIN),(.88,.183,.062,.157,NACRE)]:
            o.fut(p+Y*t,p+Y*(t+h),r0,r1,ton,GRÈS,8)
        disque(o,p+Y*.589,Y,.114,.066,OR,LAITON,7)


def lisiere(o,q,u,v,w,l,feston=False):
    """Deux bandes d'or, une raie brunie et des palmes dans le sens du fil."""
    for s in (-1,1):
        a=q+u*(s*(w*.5-.041))
        for ecart,ep,col in [(.0,.072,LAQUE),(.077,.048,JONQUILLE),(.198,.111,LAQUE),
                              (.297,.041,OR),(.351,.026,GIVRE)]:
            pale(o,a-u*s*ecart+Y*.008,u,v,ep,l,col,ÉTOFFE)
        for j in range(max(1,round(l/.432))):
            a0=a-u*s*.197+v*((j+.5)/max(1,round(l/.432))-.5)*l
            a0+=Y*.011
            o.face([a0-v*.143,a0-u*.051,a0+v*.143,a0+u*.051],JONQUILLE,ÉTOFFE)
        if feston:
            for i in (-1,1):
                p=a-u*s*.731+v*(l*.5-.449)*i+Y*.013
                feuille_dor(o,p,u,-v*i,.412,.101,OR,ÉTOFFE)
                feuille_dor(o,p,v,-u*s,.363,.074,OR,ÉTOFFE)


def tapis(o,p,u,w,d,col=TAPIS,feston=False):
    v=u.cross(Y)
    p=p+Y*.017
    pale(o,p,u,v,w,d,col,ÉTOFFE)
    lisiere(o,p,u,v,w,d,feston)


def volee(o,c,a,b,w,k=22,largeur=4.716,col=TAPIS):
    """Reprendre le tapis sur chaque giron ET sur chaque contremarche."""
    v=b-a
    v.y=.0
    d=v.length
    v.normalize()
    u=Y.cross(v)
    t=d/k
    h=(b.y-a.y)/k
    assert .12<h<.191 and t>.291
    axes=equerre(u)
    ruban(c,a,b,u,w,NACRE,PLEIN)
    for i in range(k):
        q=a.lerp(b,(i+.5)/k)
        # Les nez de marche recouvrent le dos de la contremarche.
        o.bloc(q-Y*(h+.034)*.5,(w,h+.034,t+.021),ALBATRE,GRÈS,axes)
        o.bloc(q-v*(t*.468)-Y*.036,(w+.021,.071,.117),NACRE,GRÈS,axes)
        o.bloc(q-v*(t*.541)-Y*.011,(w+.013,.026,.057),FER_DORE,LAITON,axes)
        tapis(o,q.copy(),u,largeur,t+.122,col)
        p=q-v*(t*.5+.061)-Y*(h*.5-.011)
        pale(o,p,u,Y,largeur,h+.016,col,ÉTOFFE)
        for s in (-1,1):
            for x,fr in [(.119,.041),(.323,.037)]:
                pale(o,p+u*s*(largeur*.5-x)-v*.006,u,Y,fr,h+.018,JONQUILLE,ÉTOFFE)
        if not i%3:
            j=q+v*(t*.5-.058)+Y*.037
            o.fut(j-u*(largeur*.5+.117),j+u*(largeur*.5+.117),.021,.021,OR,LAITON,8)
            for s in (-1,1):disque(o,j+u*s*(largeur*.5+.083),u,.048,.079,FER_DORE,LAITON,9)
    # Fermer le dessous, puis évider ce qui passe sous les paliers.
    for y,ep,l,ton,mat in [(-.303,.453,w+.127,NACRE,GRÈS),(-.481,.127,w+.33,OR,LAITON)]:
        o.poutre(a+Y*y,b+Y*y,ep,ton,mat,l)
    c.poutre(a-Y*.444,b-Y*.444,.173,NACRE,PLEIN,w+.114)
    for s in (-1.,1.):
        a0=a+u*(w*.5-.061)*s
        b0=b+u*(w*.5-.061)*s
        limon(o,c,a0,b0)
        courte_pile(o,c,a0)
        courte_pile(o,c,b0)
        o.poutre(a0-Y*.184,b0-Y*.184,.706,IVOIRIN,GRÈS,.302)
        c.poutre(a0-Y*.184,b0-Y*.184,.706,IVOIRIN,PLEIN,.262)


def montee(g,o,c):
    # Quatre volées. Le palier haut et le sol du porche diffèrent de 15,26 m.
    w=8.04
    for i in range(4):
        h=HAUTE_GALERIE*.25
        a=sur_socle(0,-12.178-8.877*i,i*h)
        b=a-Z*7.337+Y*h
        volee(o,c,a,b,w)
        if i<3:
            palier(o,c,b-Z*.77,w,1.547,.573,IVOIRIN)
            tapis(o,b-Z*.771,X,4.716,1.554)
            for s in (-1.,1.):
                q=b+X*s*(w*.5-.061)
                limon(o,c,q,q-Z*1.541)
    # Paliers du haut et du bas, vue sur le lac au bout des galeries.
    a=sur_socle(0.,-12.178)
    tapis(o,a+Z*6.272,X,4.716,12.541)
    t=HAUTE_GALERIE
    palier(o,c,sur_socle(0.,-55.586,t),33.971,18.884,.635,IVOIRIN)
    tapis(o,sur_socle(0.,-49.688,t),X,4.716,7.088,TAPIS,True)
    palier(o,c,sur_socle(0.,-8.305,t),33.961,6.949,.641,IVOIRIN)
    limon(o,c,sur_socle(-10.56,-11.533,t),sur_socle(10.56,-11.533,t))
    # Les premiers girons sont trop bas pour passer sous le limon. Une
    # grille et deux piles latérales terminent les petites nefs.
    for s in (-1.,1.):
        x=s*13.691
        palier(o,c,sur_socle(x,-28.942,t),6.533,34.339,.511,ALBATRE)
        for z in (-45.979,-37.364,-28.749,-20.134):
            fin=z+8.616
            limon(o,c,sur_socle(10.51*s,z,t),sur_socle(10.51*s,fin,t))
            courte_pile(o,c,sur_socle(10.51*s,z,t))
        limon(o,c,sur_socle(4.01*s,-46.272,t),sur_socle(10.583*s,-46.272,t))
        tapis(o,sur_socle(x,-28.942,t),X,2.184,34.427,LAQUE)
        for z in (-16.45,-26.971,-37.472,-46.341):
            q=sur_socle(x,z)
            colonne(o,q,t-.416,.619,NACRE,True)
            c.fut(q,q+Y*t,.762,.674,NACRE,PLEIN,10)
        for debut,fin in [(-12.178,-22.801)]:
            cote=4.014*s
            p=sur_socle(cote,(debut+fin)*.5)
            # Les panneaux de bois ferment les dessous de départ.
            for lot in o,c:
                lot.face([p+Z*(debut-fin)*.5,p-Z*(debut-fin)*.5,p-Z*(debut-fin)*.5+Y*4.449],
                         NOYER,BOIS)
        # Les pinacles débordent par les angles. Ramener le passage devant eux.
        p=sur_socle(s*13.957,-7.737,t)
        marqueterie(o,p,1.08,.771,18,[LAPIS,CELADON],FER_DORE,2)
    palier(o,c,sur_socle(.0,-34.947),33.979,60.288,.191,NACRE)
    for z in (-26.848,-35.692):
        p=sur_socle(0.,z)
        palier(o,c,p+Y*((-12.178-z)*.412),7.88,1.547,(-12.178-z)*.412,ALBATRE)
    for lot in o,c:
        lot.bloc(sur_socle(.0,-21.617,1.896),(7.922,3.8,.676),ACAJOU_CHAUD,BOIS)


def paysage(o,p,u,Xmax=7.781,h=4.363):
    """Toile du grand palier. Chaque trait est dessiné dans le repère du cadre."""
    v=u.cross(Y)
    axes=equerre(u)
    e=Xmax/8.
    r=Random(4640)
    def pt(x,y,d):
        return p+u*x*e+Y*y*(h/4.5)+v*d
    def aplat(points,d,ton):
        o.face([pt(x,y,d) for x,y in points],ton,ÉTOFFE)
    def rect(x,y,l,h0,d,ton):
        aplat([(x,y),(x+l,y),(x+l,y+h0),(x,y+h0)],d,ton)
    def ligne(a,b,d,t,ton):
        x,y=a
        x1,y1=b
        vx,vy=x1-x,y1-y
        k=t*.5/(vx*vx+vy*vy)**.5
        aplat([(x-vy*k,y+vx*k),(x+vy*k,y-vx*k),
               (x1+vy*k,y1-vx*k),(x1-vy*k,y1+vx*k)],d,ton)
    def tache(x,y,l,h0,d,ton):
        aplat([(x+cos(tau*j/10)*l,y+sin(tau*j/10)*h0) for j in range(10)],d,ton)
    o.bloc(p-v*.051,(Xmax+.128,h+.139,.112),"d5b98d",ÉTOFFE,axes)
    for i,ton in enumerate(["476689","557fa4","87a0be","a99aba","e9a079","ffd684",
                            "ffc181","eca78a","e2a594","ce96a4","a289ab","7385b9"]):
        rect(-4.,-2.25+i*.375,8.,.375,.013,ton)
    tache(2.346,1.016,.364,.364,.017,"ffefbd")
    for j in range(55):
        x,y=r.uniform(-3.64,3.54),r.uniform(.667,2.127)
        tache(x,y,min(3.92-abs(x),r.uniform(.051,.696)),r.uniform(.016,.054),
              .021+j*.00008,r.choice(("ffda9d","f6c493","daad94","ece2bb")))
    for k,color in enumerate(("9c798d","756285","634e68")):
        y0=.0
        for j in range(55):
            x=-4.+j*(8./55.)
            x1=x+8./55.
            y=(.798+.173*sin(x1*2.7+k*1.623)+.069*cos(x1*4.74)+r.uniform(-.116,.107)
               -.224*k+.104*abs(x1))
            if j==0:y0=y
            aplat([(x,-.31),(x1,-.31),(x1,y),(x,y0)],.034+k*.008,color)
            y0=y
    rect(-4.,-.594,8.,.287,.057,"eba57a")
    tache(.0,-.441,3.013,.291,.064,"435164")
    tache(.0,-.618,2.874,.19,.071,"745f71")
    for j in range(163):
        x=r.uniform(-3.88,3.81)
        y=r.uniform(-2.218,-.688)
        coucher=abs(x-2.35)<r.uniform(.12,.47)
        tache(x,y,min(3.941-abs(x),r.uniform(.061,.337)),r.uniform(.008,.028),
              .08+j*.000059,r.choice(("ffdd97","ffbf7c") if coucher else ("b8999c","7486a4","b48f91","7794b2")))
    for s in (-1,1):
        for j in range(25):
            x=r.uniform(.251,2.664)*s
            tache(x,r.uniform(-.293,-.109),r.uniform(.107,.328),r.uniform(.112,.297),
                  .091+j*.0001,r.choice(("456361","464959","726348","7c7146")))
        # Trois travées dans le reflet et dans le soubassement.
        x=s*1.421
        rect(x-.554,-.405,1.108,.709,.096,"e3c9b2")
        aplat([(x-.68,.29),(x+.68,.29),(x+.431,.517),(x-.431,.517)],.102,"86495b")
        for j in (-1,0,1):
            tache(x+.332*j,-.344,.116,.153,.104,"50485d")
            for k in (-1,1):
                ligne((x+.332*j+.058*k,-.106),(x+.332*j+.058*k,.207),.109,.08,
                      "8a5350" if j==1 else "896774")
            ligne((x+.333*j,-.89),(x+.333*j,-1.23),.103,.079,"d3b39f")
        for j in range(3):
            x=(.613+j*.154)*s
            taille=r.uniform(.536,.977)
            tache(x,.244,.065,taille*.5,.111,"314750")
        x=s*.367
        rect(x-.083,-.172,.166,1.268,.117,"ffe4b9")
        aplat([(x-.13,1.071),(x+.13,1.071),(x,1.73 if s>0 else 1.454)],.119,"5a4866")
    rect(-.31,-.17,.62,1.014,.125,"fff1c8")
    aplat([(-.42,.84),(.42,.84),(0,1.156)],.129,"795163")
    tache(0,.633,.159,.159,.134,"747593")
    tache(0,.633,.071,.071,.139,"f4ad66")
    tache(0,.014,.134,.219,.138,"834555")
    # Perspective du ponton depuis la rive.
    aplat([(-.823,-2.25),(.963,-2.25),(.102,-.285),(-.096,-.285)],.147,"a16350")
    for j in range(14):
        y=-.329-1.813*(j/13.)**2
        ligne((-.011+y*.378,y),(.018-y*.416,y),.158,.016,"edaa74")
        for s in (-1.,1.):
            x=s*(.042-.432*y)
            ligne((x,y),(x,y-.158*y),.159,.047,"584058")
    for i in (-1,1):
        z=h*.5
        w=Xmax*.5
        for dist,ep,d,col,mat in [(.041,.107,.177,NOYER,BOIS),(.153,.192,.212,FER_DORE,LAITON),
                                  (.291,.108,.237,NOYER,BOIS),(.344,.054,.261,OR,LAITON)]:
            o.bloc(p+u*(w+dist)*i+v*d*.5,(ep,h+2.*dist,d),col,mat,axes)
            o.bloc(p+Y*(z+dist)*i+v*d*.5,(Xmax+dist*2.,ep,d),col,mat,axes)
        for t in (-1,1):
            rosace(o,p+u*(w+.165)*i+Y*(z+.171)*t+v*.268,u,Y,.328,JONQUILLE,LAITON,10)
    q=p+Y*(h*.5+.369)+v*.191
    for s in (-1,1):
        o.courbe([q+u*v0*s+Y*t for v0,t in ((.05,.11),(.411,.631),(1.028,.481),
                                            (1.583,.0),(2.09,.19),(2.334,.071))],
                 .071,OR,LAITON,8)
    feuille_dor(o,q,u,Y,.942,.26,OR)


def entree_haute(o,c,p,u,rayon=1.447,h=3.609,portes=True):
    """Deux portes cintrées. Les vantaux laissent ouverte la galerie."""
    v=u.cross(Y)
    axes=equerre(u)
    for s in (-1.,1.):
        # Fermer le dessus du linteau à la courbe exacte.
        a=p+Y*h+v*s*.326
        for j in range(22):
            p0,p1=[a+u*rayon*cos(i*pi/22)+Y*rayon*sin(i*pi/22) for i in (j,j+1)]
            o.face([p0,p1,p1+Y*(h+rayon+.19-(p1-p).y),p0+Y*(h+rayon+.19-(p0-p).y)],
                   NOYER,BOIS)
        for k,r,ep,ton,mat in [(0,rayon,.217,ALBATRE,GRÈS),
                               (1,rayon+.172,.282,NACRE,GRÈS),(2,rayon+.38,.113,OR,LAITON)]:
            cintre(o,a+v*(.063*k*s),u,v,r,r,ep,.319,ton,mat,26,claveaux=k==1)
        for t in (-1.,1.):
            q=p+u*(rayon+.159)*t+v*.381*s
            colonne(o,q,h,.179,IVOIRIN,True)
            o.bloc(q+Y*.347,(.514,.696,.582),ALBATRE,GRÈS,axes)
        t=a+Y*(rayon+.366)+v*.384*s
        o.bloc(t,(.466,.696,.334),NACRE,GRÈS,axes)
        rosace(o,t+v*.212*s,u,Y,.201,FER_DORE,LAITON,8)
    if portes:
        for i in (-1,1):
            battant(o,c,p+u*i*(rayon-.091)-v*.119,-u*i,rayon-.116,h-.067,i*1.395)
    # Tympan fixe, cloison opaque sous les claveaux.
    p1=p+Y*h
    for i in range(22):
        a,b=[p1+u*rayon*cos(k*pi/22)+Y*rayon*sin(k*pi/22) for k in (i,i+1)]
        o.face([p1,a,b],NOYER,BOIS)
    o.bloc(p1,(rayon*2.,.174,.389),NOYER,BOIS,axes)
    for i in (-1,1):
        rosace(o,p1+v*.063*i+Y*rayon*.471,u,Y,rayon*.374,FER_DORE,LAITON,12)


def mur_du_tableau(g,o,c):
    p=sur_socle(0.,-54.39,HAUTE_GALERIE)
    w=33.982
    trous=[(x,2.894,-.013,5.19) for x in (-6.756,6.756)]
    mur_perce(o,c,p,X,w,19.94,.643,trous,"ab937b",CHAUX)
    for s in (-1.,1.):
        entree_haute(o,c,p+X*s*6.756,X)
        # Pilastres encadrant le panneau de la toile et les grandes portes.
        for x in (4.72,8.898,15.433):
            q=p+X*s*x+Z*.66
            colonne(o,q,8.706,.398,ALBATRE,True)
            c.fut(q,q+Y*8.637,.534,.498,NACRE,PLEIN,9)
            o.bloc(q+Y*8.632,(1.323,.554,1.172),IVOIRIN,GRÈS)
            pinacle(o,q+Y*8.923,1.321,3.783)
        f=p+X*s*12.265+Z*.358
        fenetre(o,f+Y*1.163,X,3.447,5.324,2.36,True,2)
    for y,h,ep,col in [(.392,.781,.172,NOYER),(.839,.163,.229,FER_DORE),
                       (7.94,.421,.247,NACRE),(8.231,.227,.373,ALBATRE),(8.426,.137,.474,FER_DORE)]:
        mur_perce(o,None,p+Y*(y-h*.5)+Z*(.288+.5*ep),X,w,h,ep,
                  [(x,3.672,-y,5.61-y) for x,_,_,_ in trous],col,GRÈS if h>.211 else LAITON)
    p0=p+Z*.376+Y*3.721
    paysage(o,p0,X)
    rose(o,p+Y*13.141+Z*.566,X,3.731,14)
    for i in (-1,1):
        arc(o,p+X*6.756*i+Y*4.116+Z*.583,X,Z,1.996,3.012,.259,.329,NACRE,16)
    g.eclairer(p0+Y*1.751+Z*2.346,"ffde99",10.328,2.485,.816)


def ribambelle(o,p,u,v,w,h,col,ouverture=0.):
    """Pli des tentures. Le bord libre rejoint les embrasses à mi-hauteur."""
    def pt(i,j):
        x=i/36.
        y=j/12.
        t=sin(y*pi)**3
        plis=sin(x*14.*pi+cos(y*4.137)*.427)
        bord=(1.-x) if ouverture>=.0 else x
        return p+u*((x-.5)*w+ouverture*t*bord)+Y*(h*y+.19*(.5+.5*plis)*(1.-y)**6)+v*(.063+plis*(.08+.042*abs(y-.5))+.073*sin(y*2.88))
    for i in range(36):
        for j in range(12):
            q=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)]
            ton=melange(col,.897+.116*sin(i*1.221+.421))
            o.face(q,ton,ÉTOFFE)
            if j==0 or i in (0,35):
                a,b=(q[:2] if j==0 else (q[0],q[3]))
                o.poutre(a,b,.031,OR,LAITON)
        if i%4==0:
            t=pt(i,0)
            o.fut(t,t-Y*.201,.029,.048,JONQUILLE,ÉTOFFE,6)


def veilleuse(g,o,p,u,e=1.):
    """Bras de lumière double et petites coupes de verre coloré."""
    v=u.cross(Y)
    disque(o,p,v,.327*e,.142*e,FER_DORE,LAITON,10)
    disque(o,p+v*.063*e,v,.187*e,.169*e,NOYER,BOIS,10)
    for s in (-1,1):
        a=p+v*.131*e
        t=a+(u*s*.351+v*.516+Y*.212)*e
        o.courbe([a,a+(u*s*.286+v*.223-Y*.226)*e,t-Y*.323*e,t],.049*e,OR,LAITON,7)
        disque(o,t,Y,.189*e,.064*e,FER_DORE,LAITON,10)
        o.fut(t+Y*.052*e,t+Y*.293*e,.159*e,.246*e,GIVRE,LAMPE,8)
        disque(o,t+Y*.317*e,Y,.246*e,.044*e,OR,LAITON,8)
    g.eclairer(p+(v*.981+Y*.377)*e,"ffd5a1",5.38*e,1.714,.054)


def lustre(g,o,p,h,r,n):
    # Le médaillon de plafond, les trois chaînes et les anneaux de bronze
    # restent sur le même aplomb vus de la balustrade.
    q=p+Y*h
    disque(o,q-Y*.146,Y,1.351*r,.251,LAPIS,GRÈS,24)
    disque(o,q-Y*.256,Y,1.115*r,.289,FER_DORE,LAITON,24)
    o.fut(p+Y*1.471,q,.086,.102,FER_NOIR,FER,10)
    for j in range(3):
        v=radial(j*tau/3)
        f=p+Y*4.116
        o.fut(f,p+v*r,.041,.039,OR,LAITON,8)
        disque(o,f,Y,.327,.313,FER_DORE,LAITON,9)
    for a,l in ((.0,r),(.318,.968*r),(1.344,.671*r)):
        anneau(o,p+Y*a,X,Z,l,.091,OR,LAITON,30)
    for j in range(n):
        v=radial(j*tau/n)
        u=Y.cross(v)
        a=p+v*r
        b=a+v*.242+Y*.474
        o.courbe([a-v*.326+Y*.344,a,a+v*.177+Y*.052,b],.043,OR,LAITON,6)
        o.fut(b,b+Y*.421,.131,.173,ALBATRE,LAMPE,8)
        disque(o,b+Y*.461,Y,.19,.076,OR,LAITON,10)
        o.courbe([a+Y*.196,a-v*r*.212+Y*.543,a-v*r*.237+Y*1.048,a-v*.329*r+Y*1.38],
                 [.056,.048,.023,.039],FER_DORE,LAITON,6)
        if not j%2:
            f=a-Y*.558
            o.fut(a,f,.014,.021,OR,LAITON,6)
            o.boule(f-Y*.099,(.11,.233,.11),OPALE[3],ÉMAIL,7,5)
    o.fut(p+Y*2.943,p-Y*.616,.171,.437,FER_DORE,LAITON,11)
    o.boule(p-Y*.736,(.551,.65,.551),OPALE[6],LAMPE,12,8)
    disque(o,p-Y*1.366,Y,.219,.324,FER_DORE,LAITON,13)
    g.eclairer(p-Y*.992,"ffdc99",13.741,4.52,.113)


def croisees(g,o,c):
    # Les nervures suivent les mêmes piliers sur les deux niveaux.
    r=g.r
    h=HAUTE_GALERIE
    for s in (-1,1):
        u=Z*s
        v=X*(-s)
        for i,z in enumerate((-11.467,-20.127,-28.742,-37.357,-45.976)):
            p=sur_socle(s*10.548,z,h)
            colonne(o,p,9.114,.497,NACRE,True)
            c.fut(p,p+Y*9.116,.537,.471,NACRE,PLEIN,10)
            o.bloc(p+Y*9.13,(1.787,.417,1.611),LIS,GRÈS)
            o.bloc(p+Y*9.398,(1.912,.188,1.733),OR,LAITON)
            a=p+Y*9.441
            if s<0:
                for k in range(2):
                    centre=a+Y*(.421*k)+X*10.548
                    cintre(o,centre,X,Z,10.55,9.322,.297,.469,NACRE if k==0 else OR,GRÈS,26)
            if i<4:
                f=a-Z*4.309
                arc(o,f,-Z,X,4.311,5.641,.344,.526,ALBATRE,19)
                arc(o,f+Y*.311,-Z,X,4.311,5.766,.142,.714,FER_DORE,16,LAITON)
                for k in (-1,1):
                    q=f+Y*(3.816 if i%2 else 4.528)
                    o.poutre(a+Y*.219+Z*.064+k*X*.439,q+X*1.59*k,.203,ALBATRE,GRÈS)
            veilleuse(g,o,p+v*.576+Y*3.223,u,1.43)
            if i in (0,2,4):poterie(g,c,p-X*s*.089-Z*1.117,.0,r,1.161,(i+2)%5)
            if i<4:
                q=sur_socle(16.721*s,z-4.307)
                fenetre(o,q+Y*1.126,u,3.519,7.263,3.529,True,i)
                for t in (-1.,1.):
                    a=q+u*t*2.691+v*.196
                    ribambelle(o,a,u,v,1.916,11.419,LAPIS,t*.562)
                o.poutre(q-X*.157*s-Z*3.421+Y*11.552,q-X*.157*s+Z*3.421+Y*11.552,
                         .163,OR,LAITON)
            if i in (0,3):
                q=sur_socle(16.613*s,z-4.271,h)
                fenetre(o,q+Y*1.24,u,3.808,6.763,4.328,True,i)
                veilleuse(g,o,q+Y*2.471+u*3.112,u,.847)
        for j in range(4):
            q=sur_socle(s*10.628,-15.796-8.638*j)
            marqueterie(o,q,1.116,1.344,16,[LAPIS,CREUX,OPALE[1]],GIVRE,1+(j%2))
        for z in (-11.,-20.,-29.,-38.,-46.):
            p=sur_socle(s*10.621,z)
            colonne(o,p,h-.478,.611,NACRE,True)
            c.fut(p,p+Y*h,.588,.689,NACRE,PLEIN,10)
            veilleuse(g,o,p+Y*4.159+v*.611,u,1.227)
    for z,hauteur,rayon in [(-16.851,14.119,2.569),(-32.804,20.567,2.732),(-48.036,24.47,1.832)]:
        lustre(g,o,sur_socle(0.,z,hauteur),34.946-hauteur,rayon,14)
    # Répondre par un second réseau de nervures à la rosace du dehors.
    q=sur_socle(.0,-4.918,h)
    rose(o,q+Y*10.641,-X,5.273,14)
    for s in (-1.,1.):
        fenetre(o,q+X*s*8.331+Y*1.131,-X,4.19,7.691,4.328,True,int(s)+1)
        p=sur_socle(5.278*s,-5.411)
        colonne(o,p,h-.163,.434,ALBATRE,True)
        c.fut(p,p+Y*(h-.211),.518,.452,NACRE,PLEIN,10)
        veilleuse(g,o,p-Z*.431+Y*3.521,-X,1.136)
    # Sol bas sous le grand escalier, derrière l'entrée.
    for x in (-7.728,7.728):
        tapis(o,sur_socle(x,-31.706),X,2.111,51.271,LAQUE,True)
        q=sur_socle(x,-63.413)
        fenetre(o,q+Y*.436,X,4.86,7.124,4.796,True,2)
    for j in (-1,0,1):
        q=sur_socle(j*9.971,-57.883)
        marqueterie(o,q,1.43,1.87,18,[LAPIS,CELADON],FER_DORE,2)
    g.eclairer(sur_socle(.0,-6.441,4.321),"ffddab",12.19,3.46,.01)


def escalade(o,c):
    # Yofel présente une baie dans le retrait des tentures à l'ouest.
    # Une saillie d'un demi-mètre, puis des appuis descendant vers le porche.
    a=sur_socle(-17.884,-21.79,HAUTE_GALERIE)
    for j in range(12):
        p=a-X*.236+Z*j*1.471-Y*(j*1.183)
        for lot in o,c:
            lot.bloc(p-Y*.113,(.522,.227,1.667),NACRE,GRÈS)
        o.bloc(p-X*.244-Y*.146,(.056,.039,1.736),FER_DORE,LAITON)
        for t in (-1,1):
            o.poutre(p+X*.209-Y*.759+Z*.463*t,p-X*.194-Y*.149+Z*.463*t,
                     .149,IVOIRIN,GRÈS,.193)
    for t in (-1.,1.):
        p=sur_socle(-16.661,-21.79+1.29*t,HAUTE_GALERIE)
        ribambelle(o,p,Z,X,1.18,5.161,LAPIS,t*.542)
    palier(o,c,a+X*.517,1.159,2.491,.155,ALBATRE)
    o.poutre(a+X*1.357-Z*2.041+Y*5.214,a+X*1.357+Z*2.041+Y*5.214,.196,OR,LAITON)


def antichambre(g,o,c):
    # Galerie derrière le tableau. La porte de droite ouvre vers le bureau.
    y=HAUTE_GALERIE
    for s in (-1,1):
        q=sur_socle(s*6.756,-59.616,y)
        marqueterie(o,q,1.027,1.889,20,[CORAIL,CELADON],NOYER,1)
        p=sur_socle(s*6.756,-64.618,y)
        fenetre(o,p+Y*.637,X,3.61,4.443,2.861,True,2)
        for i in (-1,1):
            a=p+X*i*2.49
            ribambelle(o,a,X,Z,1.814,7.68,LAPIS,i*.876)
        veilleuse(g,o,p+X*s*3.973+Y*2.889,X,.946)
        g.eclairer(q+Y*3.41,"ffddad",9.839,2.298)
    tapis(o,sur_socle(.0,-58.919,y),Z,2.273,30.618,GRENAT,True)
    p=sur_socle(.0,-59.584,y)
    o.bloc(p+Y*8.384,(33.894,.355,10.143),IVOIRIN,GRÈS)
    for j in range(6):
        q=p+X*(j-2.5)*5.43
        o.bloc(q+Y*8.116,(.276,.301,10.124),FER_DORE,LAITON)
    for x in (-12.1,.0,12.1):
        lustre(g,o,p+X*x+Y*4.711,3.421,1.102,8)




def ecusson(o,p,u,v,r,k):
    """Le héron et la goutte, motif du logis lacustre."""
    contour=[(-.667,1.023),(.0,1.229),(.667,1.023),(.618,-.137),(.472,-.579),(.0,-1.),
             (-.459,-.591),(-.643,-.172)]
    for ep,col,z in [(1.037,FER_DORE,.0),(.935,LAPIS,.041),(.769,CELADON,.067)]:
        o.face([p+(u*x+Y*y)*r*ep+v*z for x,y in contour],col,ÉMAIL)
    q=p+v*.097
    for s in (-1,1):
        for j in range(3):
            a=q+Y*r*(.032-.196*j)
            x=a+u*(s*r*(.531-.053*j))+Y*(.574*r)
            b=x+Y*(.119*r)-u*s*r*.122
            o.face([a,x,b,a+Y*(r*.146)],LIS,ÉMAIL)
    o.boule(q+Y*.582*r,(.189*r,.223*r,.19*r),GIVRE if k%2 else JONQUILLE,ÉMAIL,9,5)


def panneaux(o,p,u,w,h):
    v=u.cross(Y)
    axes=equerre(u)
    a=p+Y*h
    for l,t,d,ton,mat in [(.14,.28,.181,EBENE_PAN,BOIS),(.291,.093,.201,FER_DORE,LAITON),
                          (.768,.894,.071,BRUN_PAN,BOIS),(1.207,.11,.149,EBENE_PAN,BOIS),
                          (1.293,.063,.193,OR,LAITON),(1.327,.071,.241,EBENE_PAN,BOIS)]:
        o.bloc(a+Y*l+v*(d*.5),(w,t,d),ton,mat,axes)
    n=max(1,int(round(w/1.316)))
    for i in range(n):
        q=a+u*w*((i+.5)/n-.5)+Y*.761
        o.taille_douce(q+v*.078,(w/n-.14,.719,.081),EBENE_PAN,BOIS,axes,coupe=.027)
        o.taille_douce(q+v*.119,(w/n-.23,.594,.041),BRUN_PAN,BOIS,axes,coupe=.017)
        t=q+v*.147
        o.face([t-u*.164,t-Y*.201,t+u*.164,t+Y*.201],OR,LAITON)


EBENE_PAN="382133"
BRUN_PAN="64363a"


def baldaquin(o,c,p,u,l,h,rideaux=True):
    """Deux montants, arc ébrasé et baldaquin du côté du logis."""
    v=u.cross(Y)
    axes=equerre(u)
    arc(o,p+Y*h+v*.164,u,v,l*.5,2.619,.2,.357,IVOIRIN,14)
    arc(o,p+Y*h+v*.231,u,v,l*.5+.246,2.858,.1,.347,OR,14,LAITON)
    for s in (-1.,1.):
        q=p+u*s*(l*.5+.127)+v*.189
        colonne(o,q,h,.196,IVOIRIN,True)
        if c is not None:c.fut(q,q+Y*h,.204,.171,NACRE,PLEIN,9)
        if rideaux:
            a=p+u*s*(l*.5+.782)+v*.461
            ribambelle(o,a,u,v,1.817,h+1.092,MOYEU,s*.743)
            o.poutre(a+Y*(h+1.173)-u*1.03,a+Y*(h+1.173)+u*1.03,.111,OR,LAITON)
            for i in (-1.,1.):
                disque(o,a+Y*(h+1.173)+u*i*1.037,u,.107,.116,FER_DORE,LAITON,10)
    q=p+Y*(h+2.812)+v*.396
    rosace(o,q,u,Y,.441,FER_DORE,LAITON,10)


def lampadaire(g,o,c,p):
    courte_pile(o,c,p,.314,1.518)
    o.fut(p+Y*1.38,p+Y*2.881,.167,.077,FER_DORE,LAITON,10)
    for i in range(4):
        v=radial(i*pi/2.)
        a=p+Y*2.131
        q=a+v*.319+Y*.431
        o.courbe([a,a+v*.32-Y*.137,q-Y*.221,q],.034,OR,LAITON,7)
        disque(o,q,Y,.121,.092,OR,LAITON,8)
        o.boule(q+Y*.171,(.089,.181,.089),OPALE[6],LAMPE,9,6)
    o.boule(p+Y*2.994,(.169,.264,.169),OPALE[7],LAMPE,9,5)
    disque(o,p+Y*2.782,Y,.184,.094,FER_DORE,LAITON,11)
    g.eclairer(p+Y*2.591,"ffe59f",6.386,1.783,.127)


def ornements(g,o,c):
    y=HAUTE_GALERIE
    for s in (-1,1):
        u=Z*s
        v=-X*s
        # Bois bas, tables de panneaux et colonnettes. Arrêter le bois devant
        # la porte au rideau et devant les trois baies qui traversent la façade.
        for z0,z1 in ([(-54.031,-30.631),(-26.116,-23.28),(-20.357,-5.474)] if s<0 else
                      [(-54.031,-37.267),(-32.509,-5.474)]):
            panneaux(o,sur_socle(s*16.892,(z0+z1)*.5),u,z1-z0,y)
        for z in (-44.591,-38.028,-31.472,-24.896,-18.281,-11.742):
            a=sur_socle(s*16.641,z,y)
            colonne(o,a,13.61,.269,ALBATRE,True)
            for h in (1.349,5.854,10.664,12.631):disque(o,a+Y*h,Y,.382,.121,OR,LAITON,10)
            o.bloc(a+Y*13.487,(.834,.619,.874),IVOIRIN,GRÈS)
            pinacle(o,a+Y*13.771,1.123,3.54)
        for h,e,d,col,mat in [(12.895,.335,.418,NACRE,GRÈS),(13.14,.135,.554,OR,LAITON),
                              (13.47,.554,.687,ALBATRE,GRÈS),(14.347,.134,.381,OR,LAITON)]:
            o.bloc(sur_socle(16.99*s,-29.47,y+h),(d,e,49.333),col,mat)
        for z in (-48.812,-8.622):
            a=sur_socle(16.861*s,z,y)
            arc(o,a+Y*7.017,u,v,2.519,3.741,.264,.391,ALBATRE,13)
            for i in (-1,1):
                f=a+u*i*2.641+v*.186
                colonne(o,f,7.091,.211,NACRE,False)
            a=a+v*.172
            b=a+Y*8.766
            o.poutre(b-u*1.718,b+u*1.718,.108,FER_DORE,LAITON)
            ribambelle(o,a+Y*2.,u,v,2.896,6.712,LAPIS)
            ecusson(o,a+Y*5.641+v*.417,u,v,1.263,1)
        for z in (-11.501,-28.744,-45.986):
            # Médaillons du triforium, vus depuis les deux volées.
            t=sur_socle(s*10.48,z,y+9.276)
            for k in (-1,1):
                ecusson(o,t+X*k*.809,Z,X*k,.73,0)
        t=sur_socle(s*8.423,-4.943)
        fenetre(o,t+Y*2.24,-X,3.236,6.623,3.232,True,0)
        panneaux(o,sur_socle(10.078*s,-4.9),-X,13.218,.0)
        panneaux(o,sur_socle(9.84*s,-4.9),-X,14.994,y)
        panneaux(o,sur_socle(11.873*s,-54.022),X,5.661,y)
        for h in (2.,8.,12.591):
            t=sur_socle(16.84*s,-32.348,h)
            o.bloc(t,(.381,.124,53.562),NACRE,GRÈS)
        # Reprise de la corniche des jardins côté intérieur du mur.
        for z in (-11.501,-20.127,-28.744,-37.363,-45.986):
            a=sur_socle(10.538*s,z,y+9.367)
            b=sur_socle(16.687*s,z,y+13.477)
            o.courbe([a,a+u*.011-v*1.266+Y*2.446,b-v*.091+Y*.137,b],.129,FER_DORE,LAITON,8)
        panneaux(o,sur_socle(11.451*s,-54.839),-X,4.729,y)
        lampadaire(g,o,c,sur_socle(5.117*s,-11.827))
        lampadaire(g,o,c,sur_socle(3.233*s,-47.162,y))
        # Bordures du perron bas. Ne pas recouvrir l'arrivée du tapis.
        for z in (-8.891,-11.113):
            o.bloc(sur_socle(9.44*s,z,.009),(12.829,.022,.107),FER_DORE,LAITON)
        for z in (-7.81,-49.321):
            marqueterie(o,sur_socle(7.127*s,z,y),1.037,.69,22,[CORAIL,LAPIS],GIVRE,2)
    baldaquin(o,c,sur_socle(0.,-4.9),-X,6.839,6.767)
    baldaquin(o,c,sur_socle(0.,-4.9,y),-X,4.295,4.211)
    baldaquin(o,c,sur_socle(-16.868,-28.356,y),Z,4.216,5.147,False)
    baldaquin(o,c,sur_socle(16.868,-34.922,y),-Z,4.418,5.323,False)
    arc(o,sur_socle(-16.866,-21.79,y+3.516),Z,X,1.427,1.791,.151,.323,OR,13,LAITON)
    ecusson(o,sur_socle(0.,-5.181,11.816),-X,-Z,1.173,1)
    # Paliers du tapis. Le grand octogone est brodé dans la pièce rapportée.
    a=sur_socle(0.,-49.688,y+.034)
    for rayon,epaisseur,ton in [(1.721,.087,OR),(1.547,.029,JONQUILLE),(.614,.063,OR)]:
        anneau(o,a,X,Z,rayon,epaisseur*.39,ton,ÉTOFFE,32)
    rosace(o,a+Y*.013,X,Z,1.329,JONQUILLE,ÉTOFFE,14)
    for z in (-18.64,-36.328):
        q=sur_socle(.0,z,34.897)
        for s in (-1,1):
            o.bloc(q+X*s*11.129,(.457,.593,17.844),FER_DORE,LAITON)


def hall(sortie):
    g=Fabrique("Hall004","rovia",sortie)
    for cle,nom,etapes in [
            ("quatre_volees","GrandEscalier",[montee]),
            ("hall_du_lac","HallDuLac",[mur_du_tableau,antichambre]),
            ("boiseries_du_hall","Boiseries",[ornements]),
            ("triforium","Triforium",[croisees])]:
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        for fonction in etapes:fonction(g,o,c)
        if cle=="quatre_volees":escalade(o,c)
        g.ajouter(cle,o,c)
    g.finir(tuple(sur_socle(.0,-22.14,8.16)),58.)
