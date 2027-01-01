"""Des amarres à la voilerie, au bord du sentier de la cuvette.

Le quartier de filage suit la partie droite de la route dessinée. Son sol
reste celui du plateau. Les deux abris soutiennent les extrémités, le
chariot peut glisser sur le chemin libre entre les chevalets.
"""
from rovia_toilerie import *
from rovia_rivages import Bief,touffe,banquette
from rovia_ripisylve import sol
from rovia_corniches import rideau
from rovia_ouvrages import fuseau
from rovia_souffleurs import meuble
from rovia_sylvain import chene
from rovia_lin import cultures

VERT="227c71"
ZINC="466776"
CHANVRE=("bf904c","ceb476","dfc48a")
TUILERIE=("913f32","b2593f","804232","a84b37","b7694b","914533")


def branche(o,p,u,v,a,h):
    """Une écharpe et sa cheville de bois."""
    q=p+Y*h
    o.poutre(q-Y*.814,q+v*.861,.119,BRUN,BOIS)
    o.poutre(q-Y*.612,q+u*.631*a,.129,NOIX,BOIS)
    for i in (.12,.466):
        disque(o,q+v*i-Y*(.816-i*.96),u,.031,.156,ETAIN,FER,8)


def couvre(o,c,p,u,s,k,r):
    v=u.cross(Y)
    axes=(u,Y,v)
    h=4.311 if k else 3.632
    w=3.433 if k else 2.718
    for j in (-1,1):
        for i in (-1,1):
            t=p+u*i*w+v*j*2.346
            for geo in o,c:
                geo.bloc(t+Y*(h*.5-.133),(.226,h+.266,.241),NOIX,BOIS,axes)
                geo.bloc(t+Y*.212,(.477,.433,.487),TUF,BLOC,axes)
            disque(o,t+Y*.45,Y,.22,.098,CREME,GRÈS,8)
            branche(o,t,-u*j,-v*j,j*i,h-.113)
        o.bloc(p+u*j*w+Y*h,(.212,.247,5.214),MELEZE,BOIS,axes)
        a=p+Y*h+v*j*2.346
        o.bloc(a,(2*w+.321,.236,.216),BRUN,BOIS,axes)
        o.bloc(a+Y*.676,(.178,1.473,.169),NOIX,BOIS,axes)
        if j==1:
            fanal(o,a+v*.132-Y*.231,u,CARMIN)
            gable=a+Y*1.437
            for i in (-1,1):
                o.poutre(a+u*i*w*.83,gable,.212,MELEZE,BOIS)
        # Croupe tuilée, rangs et chéneaux en relief sous chaque pente.
        a=p+Y*(h+1.431)
        b=p+Y*(h-.128)+u*j*(w+.713)
        d=(b-a).normalized()
        n=v.cross(d)*j
        if n.y<0.:n=-n
        t=n.cross(d)
        base=(d,n,-t)
        l=(b-a).length
        for geo in o,c:
            geo.bloc(a.lerp(b,.5),(l,.162,5.717),NOIX,BOIS,base)
        for i in range(7):
            q=a.lerp(b,(i+.5)/7.)+n*.109
            o.bloc(q,(l/7.+.017,.087,5.702),r.choice(TUILERIE),TUILE,base)
            o.bloc(q+d*l/15.+n*.034,(.042,.074,5.718),r.choice(TUILERIE),TUILE,base)
        for i in range(17):
            q=v*(i-8)*.349+n*.174
            o.fut(a+q,b+q,.042,.063,r.choice(TUILERIE),TUILE,8)
        o.poutre(b-v*2.929,b+v*2.929,.207,ZINC,FER,.142)
        if j==1:
            for i in range(10):
                q=b+v*(i-4.5)*.546-Y*.168
                o.bloc(q,(.201,.196,.521),VERT if i%2 else CREME,BOIS,axes)
    for j in range(14):
        disque(o,a+Y*.162+v*(j-6.5)*.429,v,.167,.436,r.choice(TUILERIE),TUILE,9)
    # Pignon coloré vu depuis l'axe du chantier.
    q=a-u*s*(w+.348)-Y*1.611
    o.fut(q,q+Y*2.181,.06,.042,MELEZE,BOIS,8)
    drapeau(o,q+Y*2.18,(v+u*.27).normalized(),(u-v*.27).normalized(),1.66,.541,CARMIN,.194)


def trenail(o,c,q,u):
    v=u.cross(Y)
    for geo in (o,c):geo.bloc(q+Y*.304,(1.28,.597,1.452),BRUN,BOIS,equerre(u))
    for j in (-1,1):
        t=q+u*.483*j
        o.bloc(t+Y*1.082,(.127,1.941,.191),MELEZE,BOIS,equerre(u))
        for k in (-1,1):o.poutre(t+Y*.481+v*.605*k,t+Y*1.183,.092,NOIX,BOIS)
        disque(o,t+Y*1.512,u,.279,.277,BRUN,BOIS,15)
        disque(o,t+Y*1.512,u,.214,.296,OR,LAITON,15)
    c.bloc(q+Y*1.187,(1.188,1.635,.669),BRUN,PLEIN,equerre(u))
    a=q+Y*1.512
    disque(o,a,u,.132,1.977,NOIX,BOIS,12)
    disque(o,a+u*.692,u,.447,.113,VERT,CUIVRE,24)
    moyeu(o,a-u*.866,-u,.946)
    for j in range(3):
        h=a+u*.744+Y*(.322*cos(j*tau/3))+v*(.322*sin(j*tau/3))
        disque(o,h,u,.074,.337,FER_NOIR,FER,10)
        anneau(o,h+u*.215,u,Y,.069,.014,OR,LAITON,12)


def corde_neuve(o,a,u,longueur):
    """Trois torons réunis sur le chariot, avec une flèche entre les supports."""
    v=u.cross(Y)
    n=ceil(longueur/.102)
    for j in range(3):
        pts=[]
        for i in range(n+1):
            t=i/n
            phase=tau*(j/3.+t*longueur/1.003)
            fil=Y*cos(phase)+v*sin(phase)
            # Les cinq ventrières divisent le fil en six portées.
            pts.append(a+u*longueur*t+fil*.034-Y*(.093*abs(sin(t*pi*6.))))
        o.courbe(pts,.031,CHANVRE[j],BOIS,6,lisser=True)


def commettage(g,o,c,b,r):
    # Le banc de travail regarde la route, son axe suit la pente douce.
    a=b.position(253.83)
    z=b.position(298.24)
    u=(z-a).normalized()
    v=u.cross(Y)
    ref=a-v*6.793
    ref.y=20.136
    l=(z-a).length
    t=ref+u*l
    axes=equerre(u)
    couvre(o,c,ref,u,1,1,r)
    couvre(o,c,t,u,-1,0,r)
    trenail(o,c,ref,u)
    trenail(o,c,t,-u)
    for s in (-1,1):
        q=ref+v*s*.465
        o.bloc(q+u*(l*.5)-Y*.14,(l+.541,.367,.214),TUF,BLOC,axes)
        o.bloc(q+u*(l*.5)+Y*.067,(l+.433,.141,.174),NOIX,BOIS,axes)
        o.bloc(q+u*(l*.5)+Y*.152,(l+.436,.044,.138),OR,LAITON,axes)
    c.bloc(ref.lerp(t,.5)-Y*.079,(l,.509,1.146),BRUN,PLEIN,axes)
    # Le chemin jouable passe des deux côtés de la corde.
    c.bloc(ref.lerp(t,.5)+Y*1.029,(l,1.681,.224),BRUN,PLEIN,axes)
    depart=ref+u*.978+Y*1.512
    chariot=ref+u*17.513
    cible=chariot+Y*1.512
    for j in range(3):
        n=Y*cos(j*tau/3.)+v*sin(j*tau/3.)
        a=depart+n*.322
        fin=cible+n*.169
        o.courbe([a.lerp(fin,i/24.)-Y*.141*abs(sin(i*pi/8.)) for i in range(25)],.042,CHANVRE[j],BOIS,7)
        o.courbe([fin,cible+u*.434+n*.103,cible+u*.666+n*.033],.032,CHANVRE[j],BOIS,7)
    o.fut(cible-u*.116,cible+u*.547,.189,.081,MELEZE,BOIS,14)
    for i in range(4):
        t0=cible+u*(i*.157)
        anneau(o,t0,v,Y,.173-.022*i,.016,OR,LAITON,18)
    a=cible+u*.666
    fin=t-u*.987+Y*1.512
    corde_neuve(o,a,u,(fin-a).length)
    for i in range(1,8):
        pied=depart.lerp(cible,i/3.) if i<3 else a.lerp(fin,(i-2)/6.)
        h=.391 if i<3 else .089
        for s in (-1,1):
            q=pied+v*s*.693-Y*h
            o.poutre(q+Y*.241,pied+v*s*.362-Y*1.453,.079,BRUN,BOIS)
            disque(o,q+Y*.221,Y,.092,.116,OR,LAITON,9)
        o.bloc(pied-Y*h,(.107,.112,1.462),MELEZE,BOIS,axes)
        c.bloc(pied-Y*.741,(.211,1.687,1.421),MELEZE,PLEIN,axes)
    for s in (-1,1):
        for k in (-1,1):
            roue=chariot+v*.466*s+u*k*.497+Y*.347
            disque(o,roue,v,.185,.106,NOIX,BOIS,14)
            disque(o,roue+v*.061*s,v,.074,.043,ETAIN,FER,11)
        o.poutre(chariot+Y*.486+v*s*.452,cible+v*s*.212,.164,BRUN,BOIS)
    o.bloc(chariot+Y*.533,(1.599,.143,1.441),ZINC,BOIS,axes)
    c.bloc(chariot+Y*1.056,(1.521,1.59,1.457),BRUN,PLEIN,axes)
    # Dans l'ombre du toit, les réserves sont assises sur des tréteaux.
    for j,h in ((0,ref),(1,t)):
        for s in (-1,1):
            a=h+v*(-1.611)+u*s*1.41
            b0=meuble(o,c,a-Y*.186,u,2.127,1.172,.958,NOIX)
            for i in range(4):fuseau(o,b0+u*(i-1.5)*.503+Y*.364,Y,.667,.199,CHANVRE[(i+j)%3])

def bacs(g,o,c,eaux,b,r):
    """Trois bacs à laver adossés au talus, face aux gerbes du séchoir."""
    p,u,n=b.au(163.25)
    v=-n
    p+=n*8.116
    p.y=20.456
    axes=equerre(u)
    for k in range(3):
        q=p+u*(k-1)*5.116
        # Le bec de pierre surplombe le plan de chacun des trois bacs.
        for geo in (o,c):
            geo.bloc(q-Y*.638,(5.225,1.226,2.833),TUF,BLOC,axes)
            geo.bloc(q+Y*.876-v*1.467,(5.116,2.937,.621),TUF,BLOC,axes)
            geo.bloc(q+v*1.386-Y*.113,(5.131,.822,.271),SEL,GRÈS,axes)
            for s in (-1,1):
                geo.bloc(q+u*s*2.479,(.176,.582,2.886),SABLE,GRÈS,axes)
        for j in range(8):
            t=q+u*(j-3.5)*.636+v*1.389
            o.bloc(t+Y*.307,(.621,.083,.32),SEL if j%2 else CREME,GRÈS,axes)
            disque(o,t+v*.148+Y*.127,v,.078,.061,ZINC,ÉMAIL,9)
            disque(o,t+v*.196+Y*.127,v,.027,.077,OR,LAITON,8)
        f=q+Y*.153
        eaux.face([f-u*2.437-v*1.27,f-u*2.437+v*1.293,f+u*2.437+v*1.293,f+u*2.437-v*1.27],"3e979f")
        a=q-v*1.11+Y*1.19
        disque(o,a,v,.793,.226,NOIX,BOIS,24)
        disque(o,a+v*.131,v,.618,.061,VERT,ÉMAIL,22)
        anneau(o,a+v*.138,u,Y,.68,.054,OR,LAITON,22)
        for j in range(12):
            d=u*sin(j*pi/6)+Y*cos(j*pi/6)
            disque(o,a+v*.186+d*.508,v,.064,.038,SEL,GRÈS,9)
        disque(o,a+v*.421,v,.172,.661,ETAIN,FER,15)
        disque(o,a+v*.762,v,.204,.082,OR,LAITON,18)
        disque(o,a+v*.811,v,.123,.022,ZINC,FER,11)
        rideau(g,f-v*.29,angle(v),1.114,.213,.361,r,k==1)
        for j in range(7):
            t=q+u*(j-3)*.719-v*1.45+Y*2.363
            o.bloc(t,(.713,.122,.778),MELEZE,BOIS,axes)
            if (j+k)%2==0:
                ramee(g,t+v*.372,angle(u),r,5 if k==1 else 6,.762,.441,124)
        # Jeunes pousses sur le mur du canal d'amenée.
        for j in range(8):
            a=q+u*(j-3.5)*.641-v*1.782+Y*2.255
            g.pose("frondes","CanopTapis%d"%r.randrange(4),a,r.random()*tau,r.uniform(.81,1.241),83)
    for j in range(19):
        q=sol(b.t,p+u*(j-9)*1.188+n*r.uniform(4.44,6.21))
        t=point(q.x,22.706+r.uniform(.154,1.951),q.z)
        h=max(1.,t.y-q.y)+1.219
        banquette(g,t,-n,3.126,h,4.118,r,j%2==1)
    for j in (-1,1):
        a=p+u*8.21*j+n*1.492
        chene(g,o,c,sol(b.t,a)-Y*.319,angle(v),13.1 if j<0 else 17.33,r,.876)
        f=p+u*7.015*j+v*2.403
        f=sol(b.t,f)
        for k in range(3):
            baquet(o,f+u*k*.832*j,.329,.701)
            c.bloc(f+u*k*.832*j+Y*.323,(.663,.692,.673),BRUN,PLEIN,axes)
    # Trois bois fourchus tendent les bottes au soleil de l'autre rive.
    for j in range(3):
        q=sol(b.t,p+v*14.897+u*(j-1)*7.047)
        c.bloc(q+Y*.532,(5.816,1.941,1.337),TUF,PLEIN,axes)
        for i in (-1,1):
            t=q+u*i*2.523
            for s in (-1,1):
                o.poutre(t+v*.624*s-Y*.519,t+Y*2.475-v*.103*s,.119,BRUN,BOIS)
        disque(o,q+Y*2.211,u,.112,6.072,MELEZE,BOIS,10)
        for i in range(6):
            a=q+u*(i-2.5)*.812
            for k in range(8):
                t=a+u*(k-3.5)*.061
                x=r.uniform(-.135,.121)
                o.courbe([t+v*(.343+x)+Y*.667,t+v*.191+Y*1.561,t+v*.169+Y*2.287,
                          t+Y*2.389,t-v*.18+Y*2.26,t-v*.196+Y*1.687,t-v*.306+Y*r.uniform(.491,1.317)],
                         [.017,.043,.039,.037,.046,.039,.014],CHANVRE[r.randrange(3)],BOIS,6,lisser=True)
            for v0 in (-1,1):
                anneau(o,a+Y*1.68+v*.196*v0,u,v*.379,.253,.023,CARMIN,BOIS,14)


def abords(g,o,c,b,r):
    for d0,s in [(67,-1),(83,1),(102,1),(116,-1),(147,-1),
                 (185,1),(209,-1),(234,1),(265,-1),(280,-1),(292,-1),(305,1)]:
        p,u,n=b.au(d0,s)
        # Rosettes puis bandes claires habituées au passage des chariots.
        for j in range(31):
            q=sol(b.t,p+n*r.uniform(2.84,5.183)+u*r.uniform(-7.,9.43))
            if j%3==0:
                g.pose("prairies","Panicaut%d"%(j%4),q,angle(u)+.223*j,r.uniform(1.11,1.842),99)
            else:
                touffe(g,q,r,r.uniform(.743,1.316),fleuri=j%2==0)
    # L'angle du séchoir et les retours des jardins réservent de longues
    # plages de prairie. Les trois grands sujets se lisent depuis les quais.
    for k,(d,s,dist) in enumerate(((87,-1,18.86),(109,1,16.9),(140,1,19.65),
                (213,-1,13.553),(221,1,17.42),(263,-1,12.69),(291,1,18.672),(304,-1,11.551))):
        q,u,n=b.au(d,s)
        q=sol(b.t,q+n*dist)
        if k in (0,2,6):chene(g,o,c,q-Y*.728,angle(u),19.618,r,1.119)
        for j in range(8):
            p=sol(b.t,q+u*(j-3.6)*2.206-n*r.uniform(1.,6.198))
            hauteur=r.uniform(1.726,3.819)
            banquette(g,p+Y*hauteur*.883,-n,r.uniform(2.5,4.9),hauteur+2.274,r.uniform(2.,4.566),r,j%2==0)
            q1=sol(b.t,p-n*2.313)
            couleur(g,q1,angle(u),r,1.541 if j%2 else .91,k%6)


def cordiers(sortie,controle=None):
    g=Fabrique("Cordiers004","rovia",sortie)
    b=Bief(Relief(sortie),13)
    for i,nom in enumerate(("BacsDePierre","CheminDesFils","CoteauxDeLaCorde")):
        cle=("bacs_des_toiles","les_torons","prairie_des_rouets")[i]
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        r=Random(47173+i)
        if i==0:
            e=g.lot(cle,"EauxLavandiere")
            bacs(g,o,c,e,b,r)
            g.ajouter(cle,o,c,e)
        else:
            (commettage if i==1 else abords)(g,o,c,b,r)
            g.ajouter(cle,o,c)
    cle="jardins_des_lins"
    o=g.lot(cle,"CoteDesBleus")
    c=g.contact(cle,"CoteDesBleus")
    cultures(g,o,c,b)
    g.ajouter(cle,o,c)
    if controle is not None:return controle(g)
    g.finir(tuple(b.position(213.)+Y*22.),143.)
