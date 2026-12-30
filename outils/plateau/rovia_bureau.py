"""Le cabinet des sondes, en retour de la galerie haute de Yofel."""
from rovia_hall import *
from rovia_souffleurs import meuble

VEAU=("503645","5d332a","403d57","244744","803f39","a26543","51532e","394a68")
PAPIER="ebd4a9"
AMBRE="8a522e"
CERISE="71372e"
EBENE="31232e"
ECAILLE="4c6056"


def reliures(o,p,u,largeur,r):
    """Les livres debout partagent le dos du rayon, sans recouvrement des coins."""
    v=u.cross(Y)
    axes=equerre(u)
    x=-largeur*.5+.026
    while x+.091<largeur*.5:
        ep=min(largeur*.5-x-.019,r.uniform(.066,.153))
        h,d=r.uniform(.251,.392),r.uniform(.189,.271)
        couleur=r.choice(VEAU)
        a=p+u*(x+ep*.5)+v*(d*.5-.103)
        o.bloc(a+Y*h*.5,(ep,h,d),couleur,BOIS,axes)
        pale(o,a+Y*(h+.003)-v*.023,u,v,ep*.811,d*.706,PAPIER,ÉTOFFE)
        for t in (h-.043,.039):
            o.bloc(a+Y*t+v*(d*.5),(ep,.011,.009),OR,LAITON,axes)
        if r.random()<.54:
            pale(o,a+Y*h*.679+v*(d*.5+.004),u,Y,ep*.68,.059,JONQUILLE,ÉTOFFE)
        x+=ep+.0031


def armoire(o,c,p,u,w,n,r,livres=True):
    v=u.cross(Y)
    axes=equerre(u)
    hauteur=.744+n*.444
    c.bloc(p+Y*hauteur*.5,(w+.091,hauteur,.554),NOYER,PLEIN,axes)
    o.bloc(p+Y*hauteur*.5-v*.175,(w,hauteur,.145),EBENE,BOIS,axes)
    for s in (-1,1):
        a=p+u*s*(w*.5-.049)
        o.bloc(a+Y*hauteur*.5,(.108,hauteur,.444),CERISE,BOIS,axes)
        o.fut(a+v*.214+Y*.116,a+v*.214+Y*hauteur,.057,.058,AMBRE,BOIS,8)
        for h in (.151,.594,hauteur-.133):
            disque(o,a+Y*h+v*.214,Y,.073,.064,FER_DORE,LAITON,10)
    for i in range(n+1):
        a=p+Y*(.633+.444*i)
        o.bloc(a,(w,.051,.451),CERISE,BOIS,axes)
        if i<n and livres:reliures(o,a+v*.058+Y*.026,u,w-.247,r)
    for z,col,t in [(.102,EBENE,.131),(.592,FER_DORE,.05),(hauteur-.047,EBENE,.114),
                    (hauteur+.034,AMBRE,.058),(hauteur+.077,FER_DORE,.045)]:
        o.bloc(p+Y*z,(w+.121,t,.589),col,BOIS if col!=FER_DORE else LAITON,axes)
    for j in range(3):
        q=p+u*(j-1)*(w-.25)/3+Y*.353
        o.taille_douce(q,((w-.25)/3-.012,.414,.48),VEAU[1],BOIS,axes,coupe=.022)
        disque(o,q+v*.252,v,.031,.064,OR,LAITON,9)
        anneau(o,q+v*.287-Y*.052,u,Y,.058,.013,FER_DORE,LAITON,13)


def chaise(o,c,p,u,col=ECAILLE,bras=True):
    v=u.cross(Y)
    axes=equerre(u)
    meuble(o,c,p,u,.649,.559,.449,NOYER,tablette=False)
    o.taille_douce(p+Y*.499,(.644,.12,.566),col,ÉTOFFE,axes,coupe=.034)
    a=p-v*.26
    for s in (-1.,1.):
        q=a+u*.287*s
        o.poutre(q+Y*.311,q+Y*1.319-v*.084,.066,CERISE,BOIS)
        disque(o,q+Y*1.311-v*.079,Y,.054,.084,OR,LAITON,9)
        o.boule(q+Y*1.388-v*.082,(.054,.063,.054),FER_DORE,LAITON,10)
        if bras:
            b=q+v*.456
            o.poutre(b+Y*.439,b+Y*.755,.071,CERISE,BOIS)
            o.poutre(q+Y*.731-v*.034,b+Y*.733+v*.024,.061,VEAU[1],BOIS,.083)
    b=a+Y*.986-v*.059
    o.taille_douce(b,(.516,.626,.093),col,ÉTOFFE,axes,coupe=.029)
    c.bloc(b,(.616,.733,.119),CERISE,PLEIN,axes)
    for s in (-1,1):
        rosace(o,b+v*s*.051,u,Y,.176,FER_DORE,LAITON,8)
        o.bloc(b+Y*s*.312,(.593,.061,.101),AMBRE,BOIS,axes)


def livre_ouvert(o,p,u,r,e=1.):
    v=u.cross(Y)
    axes=equerre(u)
    o.taille_douce(p+Y*.024*e,(.656*e,.048*e,.469*e),VEAU[0],BOIS,axes,coupe=.019)
    for s in (-1,1):
        # Courber les pages vers la couture, jusqu'à la gouttière.
        def page(x,z,h=.0):
            return p+((Y*(.101+.035*sin(x*pi)-.051*(1.-x)**6+h)+u*s*x*.31)+v*z)*e
        for i in range(8):
            a,b=i*.125,(i+1)*.125
            o.face([page(a,-.219),page(a,.219),page(b,.219),page(b,-.219)],PAPIER,ÉTOFFE)
            for k in (-1,1):
                q0,q1=page(a,.219*k),page(b,.219*k)
                o.face([q0,q1,q1-Y*(q1.y-p.y-.032),q0-Y*(q0.y-p.y-.032)],"d5b684",ÉTOFFE)
        o.face([page(1,-.221),page(1,.221),page(1,.221,-.067),page(1,-.221,-.067)],"d6b283",ÉTOFFE)
        for j in range(11):
            a=-.164+j*.031
            # Quelques portées d'encre et un enluminement en bordure.
            for k in range(6):
                if k==5 and r.random()<.5:continue
                if k<2 and j<3:continue
                b=.12+k*.126
                o.poutre(page(b,a,.003),page(b+r.uniform(.062,.111),a,.003),
                         .0032*e,VEAU[0],ÉTOFFE,.005*e)
        rosace(o,page(.239,-.138,.009),u,v,.036*e,MOYEU,ÉTOFFE,8)
    o.poutre(p+Y*.067*e,p+Y*.064*e+v*.283*e,.018*e,TAPIS,ÉTOFFE,.017*e)


def plume(o,p,u,e=1.):
    v=u.cross(Y)
    t=(Y+u*.663+v*.271).normalized()
    x=t.cross(v).normalized()
    o.fut(p,p+Y*.138*e,.093*e,.069*e,LAPIS,ÉMAIL,9)
    disque(o,p+Y*.127*e,Y,.088*e,.022*e,OR,LAITON,9)
    a=p+Y*.093*e
    o.fut(a,a+t*.569*e,.011*e,.004*e,PAPIER,ÉTOFFE,7)
    for i in range(21):
        for s in (-1,1):
            t0=.199+i*.017
            q=a+t*(t0*e)
            l=.067*(1.12-.039*i)*(1. if i%7 else .717)*e
            o.face([q,q+t*(.022*e),q+x*s*l+t*(.082*e),q+x*s*l+t*(.059*e)],
                   IVOIRIN if s<0 else PAPIER,ÉTOFFE)


def instrument(o,p,u,e=.974):
    """Sphère à trois plans et axe incliné. Bronze patiné sur pied d'ébène."""
    v=u.cross(Y)
    for y,h,r1,r2,t,mat in [(0.,.077,.244,.253,EBENE,BOIS),(.064,.062,.243,.218,OR,LAITON),
                            (.123,.281,.076,.044,AMBRE,LAITON),(.344,.122,.092,.127,FER_DORE,LAITON)]:
        o.fut(p+Y*(y*e),p+Y*((y+h)*e),r1*e,r2*e,t,mat,12)
    a=p+Y*.736*e
    n=(Y-u*.512).normalized()
    m=v.cross(n).normalized()
    o.fut(a-n*.448*e,a+n*.448*e,.017*e,.014*e,FER_DORE,LAITON,8)
    for i in (-1,1):
        disque(o,a+n*(.423*e*i),n,.047*e,.048*e,FER_DORE,LAITON,10)
    for x,y,r,t in [(u,Y,.357,OR),(u,v,.343,FER_DORE),(v,n,.292,CELADON),
                    (v,m,.271,OR),(m,n,.256,FER_DORE),(u,v,.209,ECAILLE)]:
        anneau(o,a,x,y,r*e,.014*e,t,LAITON,27)
    for j in range(24):
        b=v*cos(tau*j/24.)+u*sin(tau*j/24.)
        t=a+b*.339*e
        o.fut(t,t+b*(.083 if j%3==0 else .051)*e,.0111*e,.0111*e,OR,LAITON,6)
    o.boule(a,(.087*e,.087*e,.087*e),LAPIS,ÉMAIL,11,7)
    disque(o,a,Y,.089*e,.021*e,OR,LAITON,10)


def ecriture(o,c,p,u,r):
    v=u.cross(Y)
    axes=equerre(u)
    meuble(o,c,p,u,2.77,1.207,.872,CERISE,tablette=False)
    for s in (-1.,1.):
        a=p+u*s*1.031
        for j in range(3):
            q=a+Y*(.189+j*.191)
            o.taille_douce(q,(.556,.191,1.123),NOYER,BOIS,axes,coupe=.012)
            disque(o,q+v*.579,v,.044,.086,OR,LAITON,10)
            o.bloc(q-v*.572,(.412,.138,.047),CERISE,BOIS,axes)
        for t in (-1.,1.):
            o.fut(a+u*.284*t-Y*.01,a+u*.284*t+Y*.851,.048,.048,FER_DORE,LAITON,8)
    a=p+Y*.888
    o.bloc(a,(2.364,.026,.979),ECAILLE,ÉTOFFE,axes)
    for s in (-1.,1.):
        o.bloc(a+Y*.014+v*s*.433,(2.274,.006,.014),OR,LAITON,axes)
        o.bloc(a+Y*.014+u*s*1.127,(.017,.006,.881),OR,LAITON,axes)
    livre_ouvert(o,a+v*.108+Y*.016,(u-v*.17).normalized(),r,1.316)
    plume(o,a+u*.578-v*.113+Y*.018,u,1.136)
    instrument(o,a-u*.895-v*.149+Y*.019,u,.854)
    for j in range(4):
        t=a+u*.903+v*.188+Y*(.053+.066*j)
        ax=(u+v*.244*sin(j*4.391)).normalized()
        o.taille_douce(t,(.273,.064,.369),VEAU[j+1],BOIS,equerre(ax),coupe=.012)
    chaise(o,c,p+v*1.122,-u,LAPIS)
    for s in (-1.,1.):
        chaise(o,c,p+u*s*.917-v*2.489,(u+v*.273*s).normalized(),MOYEU,False)


def cabinet(g,o,c):
    y=HAUTE_GALERIE
    # Une travée de chaque côté de la galerie. À l'est, le seuil est
    # exactement dans le prolongement de la porte de droite.
    p=sur_socle(10.576,-59.616,y)
    mur_perce(o,c,p,Z,10.031,8.231,.626,[(0.,2.894,-.1,5.194)],"bfb1a5",CHAUX)
    entree_haute(o,c,p,Z)
    o.bloc(p+Y*6.002,(.894,.237,10.076),OR,LAITON)
    for s in (-1,1):
        armoire(o,c,p-X*.592+Z*s*3.411,Z,2.072,6,g.r)
        veilleuse(g,o,p+Z*s*1.958-X*.557+Y*3.894,Z,.689)
    q=sur_socle(13.906,-59.612,y)
    ecriture(o,c,q-Z*1.361,-X,g.r)
    for j in range(3):
        a=sur_socle(16.541,-59.713+(j-1)*2.747,y)
        armoire(o,c,a,Z,2.739,6,g.r)
        if j==1:
            rose(o,a-X*.287+Y*5.61,Z,1.71,10)
    a=sur_socle(13.775,-64.631,y)
    fenetre(o,a+Y*.547,X,2.376,3.519,1.79,True,0)
    for s in (-1.,1.):
        b=a+X*s*1.723
        ribambelle(o,b+Z*.271,X,Z,1.402,5.861,LAPIS,s*.836)
        veilleuse(g,o,b+Z*.354+X*s*.563+Y*2.091,X,.6)
    a=sur_socle(13.776,-54.881,y)
    for j in range(2):
        armoire(o,c,a+X*(j-.5)*2.438,-X,2.431,7,g.r)
    # Les rails au plafond se poursuivent d'une pièce à l'autre.
    for s in (-1,1):
        t=sur_socle(13.791,-59.598+s*3.061,y)
        o.bloc(t+Y*7.936,(6.22,.202,.309),NOYER,BOIS)
        for j in (-1,1):
            o.bloc(t+Y*7.827+Z*.091*j,(6.218,.041,.045),FER_DORE,LAITON)
    g.eclairer(q+Y*2.167-Z*1.571,"ffda94",6.087,1.296,.036)


def confidences(g,o,c):
    """À l'autre extrémité, une banquette sous la collection de cartes."""
    t=HAUTE_GALERIE
    r=g.r
    a=sur_socle(-16.611,-59.728,t)
    for j in (-1,1):
        armoire(o,c,a+Z*3.052*j,Z,2.871,7,r)
    q=a+X*.561
    meuble(o,c,q,Z,3.386,.733,.391,NOYER,tablette=False)
    for j in (-1,0,1):
        o.taille_douce(q+Z*1.119*j+Y*.495,(.704,.222,1.097),LAPIS,ÉTOFFE,coupe=.054)
        o.taille_douce(q+Z*1.119*j+Y*.798-X*.291,(.224,.823,1.093),LAPIS,ÉTOFFE,coupe=.077)
        rosace(o,q+Z*1.119*j+Y*.863-X*.17,-Z,Y,.183,OR,LAITON,10)
    armoire(o,c,sur_socle(-13.768,-54.966,t),-X,3.871,6,r)
    for j in (-1,1):
        if j<0:poterie(g,c,sur_socle(-14.194,-62.781,t),.0,r,1.427,0)
        a=sur_socle(j*1.796,-54.984,t)
        armoire(o,c,a,-X,3.537,5,r)
    u=Z
    a=sur_socle(-16.473,-59.593,t)
    fenetre(o,a+Y*1.476,u,2.147,2.417,2.121,False,1)
    for s in (-1.,1.):
        veilleuse(g,o,a+Y*2.541+Z*s*1.433,Z,.889)
    q=sur_socle(-13.791,-59.718,t)
    meuble(o,c,q,Z,1.832,.894,.514,CERISE,tablette=False)
    livre_ouvert(o,q+Y*.524,-Z,r,1.284)
    instrument(o,q+Z*.602+Y*.514,X,.557)
    chaise(o,c,q+X*1.414,-Z,CELADON)
    for i in range(3):
        a=sur_socle(((i*4.261)-4.261)*.77,-64.56,t)
        armoire(o,c,a,X,3.201,7,r)


def bureau(sortie):
    g=Fabrique("Bureau004","rovia",sortie)
    for cle,nom,fonction in [("bureau_du_lac","Bureau",cabinet),("galerie_des_livres","Livres",confidences)]:
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        fonction(g,o,c)
        g.ajouter(cle,o,c)
    g.finir(tuple(sur_socle(0.,-58.941,HAUTE_GALERIE)),26.)
