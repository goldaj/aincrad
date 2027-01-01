"""Depuis la coursive de l'hôtel jusqu'à l'eau, au troisième niveau."""
# ruff: noqa: F403,F405
from lexio_casino_ouvrage import *
from lexio_casino_hall import lustre


def chaise(lot,p,u,ton):
    v=u.cross(Y)
    o,d=lot.o,lot.d
    a=p+Y*.391-v*.346
    b=p+Y*1.169-v*1.057
    q=a.lerp(b,.5)
    lot.bloc(p+Y*.242+v*.45,(.912,.474,1.525),ton,ÉTOFFE,u)
    lot.c.bloc(q-Y*.173,(.966,.717,.733),ton,PLEIN,equerre(u))
    o.poutre(a,b,.137,ton,ÉTOFFE,.883)
    for s in (-1,1):
        m=u*s*.464
        o.poutre(a+m,b+m,.067,BRONZE,LAITON)
        o.poutre(a+m,b+m-Y*1.169,.071,CHENE,BOIS)
        o.poutre(a+m+Y*.107,a+m+v*1.546+Y*.107,.067,OR,LAITON)
        o.poutre(a+m+Y*.067,a+m+v*1.546+Y*.067,.071,MIEL,BOIS)
    t=b-Y*.139+v*.222
    o.fut(t-u*.343,t+u*.343,.147,.147,CREME,ÉTOFFE,10)
    for s in (-1,1):
        disque(d,t+u*s*.321,u,.153,.033,ROSE,ÉTOFFE,10)


def rangements(lot,p,u,n):
    o,d=lot.o,lot.d
    v=u.cross(Y)
    lot.bloc(p+Y*1.301,(n*.716,2.597,.611),CHENE,BOIS,u)
    for i in range(n):
        t=p+u*(i-(n-1)*.5)*.716+v*.346+Y*1.268
        o.bloc(t,(.664,2.362,.08),lot.r.choice((MIEL,CHÂTAIGNE,CHENE)),BOIS,equerre(u))
        cadre(d,t+v*.052,u,.552,2.242,TUF,BOIS,.038,.045)
        disque(d,t+v*.083+u*.18-Y*.195,v,.054,.084,OR,LAITON,8)
        losange(d,t+Y*.581+v*.071,u,.164,.249,OR,.024)
        for j in range(3):
            d.bloc(t+v*.049-Y*(.747-.094*j),(.332,.046,.026),OMBRE,FER,equerre(u))


def hotel(g):
    lot=Lot(g,"hotel","Hôtel")
    o=lot.o
    lot.mur(840.,3571.54,840.,3599.427,HOTEL,4.926,((10.5165,2.751,0.,3.308),))
    lot.mur(853.,3585.,853.,3599.43,HOTEL,4.94,((3.785,2.758,0.,3.13),))
    lot.mur(840.,3585.,865.931,3585.,HOTEL,4.967,((5.875,2.489,0.,3.172),),col=GRANIT)
    lot.mur(852.,3571.52,852.,3585.,HOTEL,4.948,col=GRANIT)
    lot.porte(P(840.,HOTEL,3596.),-Z,2.751,3.308,PETROLE)
    lot.porte(P(853.,HOTEL,3596.),-Z,2.758,3.13,CHENE)
    lot.porte(P(858.84,HOTEL,3585.),-X,2.489,3.172,INDIGO)
    tapis(o,P(846.572,HOTEL+.013,3596.),X,11.548,4.259,VELOURS)
    tapis(o,P(835.,HOTEL+.012,3583.193),Z,21.13,4.27,GRENAT)
    for z in (3574.,3580.,3586.,3592.,3596.):
        if z!=3596.:
            lot.porte(P(839.708,HOTEL,z),Z,2.473,3.094,CHENE,False)
            lot.applique(P(839.831,HOTEL+2.436,z+2.214),Z)
            palme(lot,P(831.714,HOTEL,z),1.348,BLEU)
        lustre(lot,P(835.,HOTEL+4.864,z),.924)
    # Frise de coquilles et panneau de bois clair au-dessus des étoffes.
    for x in (843.765,849.09):
        q=P(x,HOTEL+2.796,3585.223)
        pale(o,q,X,Y,4.418,2.638,VELOURS,ÉMAIL)
        cadre(o,q+Z*.038,X,4.47,2.714,OR,LAITON,.098,.101)
        coquille(o,q+Z*.159-Y*.633,X,1.966,LAGON)
        for t in (-1,1):
            tige=q+X*1.812*t+Z*.101
            chevron(o,tige+Y*.618,X,Y,.193,.273,OR)
    tapis(o,P(846.38,HOTEL+.015,3589.781),X,11.316,8.031,GRENAT)
    # Retour du couloir à l'écart de la porte des bains.
    for x in (843.214,849.586):
        for z in (3587.384,3591.813):
            chaise(lot,P(x-.946,HOTEL,z),X,VELOURS)
            chaise(lot,P(x+.946,HOTEL,z),X,INDIGO)
            lustre(lot,P(x,HOTEL+4.872,z),.912)
        palme(lot,P(x,HOTEL,3598.551),1.062,GRENAT)
    for x in (841.306,846.364,851.846):
        palme(lot,P(x,HOTEL,3586.662),1.211,LAGON)
        lot.applique(P(x,HOTEL+2.831,3585.183))
    for z in (3588.36,3593.32,3597.124):
        lot.applique(P(865.607,HOTEL+2.086,z),Z)
    rangements(lot,P(853.553,HOTEL,3589.811),-Z,10)
    rangements(lot,P(865.281,HOTEL,3592.238),Z,16)
    rangements(lot,P(860.23,HOTEL,3599.008),-X,10)
    tapis(o,P(859.041,HOTEL+.021,3591.913),Z,10.578,3.994,PETROLE)
    for i in range(3):
        q=P(862.334,HOTEL+.586,3591.734)
        disque(o,q+Z*.32*i,Z,.116,.271,NACRE,ÉTOFFE,10)
    assise(lot,P(862.27,HOTEL,3591.744),Z,MENTHE,.885,5.934)
    palme(lot,P(855.721,HOTEL,3586.425),1.262)
    for x in (855.517,861.241):
        for z in (3589.316,3596.):
            lustre(lot,P(x,HOTEL+4.878,z),.96,CIEL)
    lot.ajouter()


def lavage(lot,p,u):
    v=u.cross(Y)
    o,d=lot.o,lot.d
    q=p+Y*.874+v*.097
    cadre(o,q+Y*.421,u,.781,1.312,BRONZE,LAITON,.076,.073)
    pale(o,q+Y*.421,u,Y,.767,1.302,CIEL,VITRE)
    for s in (-1,1):
        disque(d,q+u*s*.276+v*.041,v,.083,.167,OR,LAITON,8)
    a=q+v*.413+Y*.124
    o.poutre(q,a,.076,BRONZE,LAITON)
    disque(o,a-Y*.087,Y,.064,.186,OR,LAITON,8)
    disque(d,a-Y*.556,Y,.017,.799,"9edaca",VITRE,6)
    b=p+v*.51+Y*.032
    disque(o,b,Y,.334,.059,OMBRE,ROC,12)
    anneau(o,b+Y*.061,X,Z,.332,.051,OR,LAITON,16)
    t=p+v*1.283
    lot.c.bloc(t+Y*.197,(.467,.396,.466),MIEL)
    disque(o,t+Y*.392,Y,.329,.096,"e8b772",BOIS,10)
    for j in range(3):
        w=radial(j*tau/3)
        d.poutre(t+w*.274,t+w*.177+Y*.382,.072,"efc283",BOIS)


def eau_chaude(g):
    lot=Lot(g,"sources","Bains")
    o=lot.o
    eau=g.lot(lot.cle,"BainLexioClaire")
    # Pierre naturelle sur chape commune. Aucune ouverture sur la rue.
    pale(o,P(858.92,HOTEL+.015,3578.122),X,-Z,13.50,13.499,GRANIT,ROC)
    for p,u,l in ((P(852.177,HOTEL,3578.218),-Z,13.409),(P(865.625,HOTEL,3578.218),Z,13.409),
                  (P(858.915,HOTEL,3571.692),X,13.511)):
        v=u.cross(Y)
        for i in range(8):
            for j in range(7):
                t=p+Y*(i+.5)*.608+u*(j-3)*l/7
                o.bloc(t,(l/7-.018,.592,.076),melange(GRANIT,lot.r.uniform(.711,1.23)),ROC,equerre(u))
        for h in (.535,3.682):
            o.bloc(p+Y*h+v*.062,(l,.083,.137),BRONZE,LAITON,equerre(u))
    p=P(859.25,HOTEL,3576.021)
    lot.bloc(p+Y*.066,(9.932,.126,6.965),"366969",ROC)
    pale(eau,p+Y*.396,X,-Z,9.914,6.914,LAGON,PLEIN)
    for s in (-1,1):
        for t,u,v,l in ((p+X*4.956*s,Z,X*s,7.344),(p+Z*3.455*s,X,Z*s,9.51)):
            lot.bloc(t+Y*.252,(l,.492,.441),ARDOISE,ROC,u)
            for i in range(8):
                a=t+Y*.49+u*l*((i+.5)/8-.5)
                o.bloc(a,(l/8-.011,.123,.493),melange("978375",lot.r.uniform(.872,1.18)),ROC,equerre(u))
                o.bloc(a-Y*.129+v*.232,(l/8-.011,.048,.045),OR,LAITON,equerre(u))
        for z in (3573.056,3576.47,3579.126):
            palme(lot,P(858.929+s*5.648,HOTEL,z),lot.r.uniform(1.098,1.531),BLEU)
    for x in (853.626,856.593,859.25,861.926,864.332):
        lot.applique(P(x,HOTEL+2.873,3571.773),X,1.271)
        if x!=859.25:
            palme(lot,P(x,HOTEL,3572.017),1.122,BRONZE)
    for z in (3580.756,3582.482,3584.169):
        lavage(lot,P(852.249,HOTEL,z),-Z)
        lavage(lot,P(865.531,HOTEL,z),Z)
    for x in (855.113,862.626):
        lavage(lot,P(x,HOTEL,3584.758),-X)
        lot.applique(P(x,HOTEL+2.763,3584.768),-X)
    for z in (3575.111,3581.559):
        lot.applique(P(852.217,HOTEL+2.838,z),-Z)
        lot.applique(P(865.561,HOTEL+2.838,z),Z)
    # Vasque murale et bec coulé en bronze.
    t=P(859.25,HOTEL+1.23,3571.802)
    applique_diamant(o,t,X,.658,MENTHE)
    o.poutre(t,t+Z*1.187,.147,BRONZE,LAITON)
    disque(o,t+Z*1.146-Y*.474,Y,.047,.813,"b9edde",VITRE,8)
    lot.g.eclairer(P(858.92,HOTEL+2.871,3581.627),"ffdaaa",6.817,1.461,.023)
    lot.g.eclairer(t+Z*2.821,"68ffd5",6.156,1.084,.018)
    lot.ajouter(eau)
