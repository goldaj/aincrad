"""Octogone blanc, salons en enfilade et puits de lumière en coquille."""
# ruff: noqa: F403,F405
from lexio_casino_ouvrage import *


def lustre(lot,p,r,col=CIEL):
    o,d=lot.o,lot.d
    q=p-Y*1.092
    disque(o,p-Y*.173,Y,r*.35,.295,BRONZE,LAITON,12)
    disque(o,p-Y*.678,Y,.112,1.289,OR,LAITON,8)
    for i,ray in enumerate((r,r*.638,r*.326)):
        b=q-Y*i*.256
        anneau(o,b,X,Z,ray,.067,BRONZE,LAITON,24)
        disque(o,b+Y*.018,Y,ray*.971,.068,AMB if i==1 else col,LAMPE,24)
        for k in range(12):
            a=radial(tau*k/12)*ray
            t=b+a
            if i==0 and k%2==0:
                o.poutre(p+a*.327,t,.047,BRONZE,LAITON)
            z=t-Y*(.185+.179*(k%2))
            d.poutre(t,z,.032,OR,LAITON)
            for x1,x2 in ((X,Z),(Z,-X),(-X,-Z),(-Z,X)):
                m,n=z+x1*.074,z+x2*.074
                for s in (-1,1):
                    d.face([m,n,z+Y*.151*s],NACRE if k%2 else OR,LAMPE)
    lot.g.eclairer(q-Y*.944,"ffdda7",7.91,2.733,.024)


def estrade(lot,p,u,ton,faces=8):
    """Table polygonale et cuir rehaussé d'or, sans interface de jeu."""
    v=u.cross(Y)
    o,d=lot.o,lot.d
    lot.fut(p,p+Y*.7,.619,.319,CHENE,BOIS,8)
    for r,h,a,c,m in ((.457,.473,.167,BRONZE,LAITON),(.935,.719,.141,MIEL,BOIS),
                      (1.138,.813,.174,CHENE,BOIS),(1.061,.912,.052,OR,LAITON),
                      (.994,.937,.032,ton,ÉTOFFE)):
        disque(o,p+Y*h,Y,r,a,c,m,faces)
    lot.c.fut(p+Y*.676,p+Y*.949,1.078,1.117,MIEL,PLEIN,faces)
    for k in range(faces):
        w=radial(k*tau/faces)
        d.poutre(p+Y*.961+w*.379,p+Y*.961+w*.854,.018,CREME,ÉTOFFE)
        disque(d,p+Y*.96+w*.692,Y,.091,.022,OR,LAITON,6)
    for sign in (-1,1):
        assise(lot,p+u*1.875*sign,v*sign,ton,.791,1.13)
    for i in range(4):
        t=p+Y*.971+u*(.21-.142*i)
        disque(d,t,Y,.057,.032,OR if i%2 else CORAIL,ÉMAIL,10)


def escalier(g):
    lot=Lot(g,"niveaux","Volées")
    o=lot.o
    lot.salle(*SALLE,SOL,.319,CREME,((833.,849.,3575.4,3579.1),))
    for h,col,a,b in ((ETAGE,TUF,3600.34,3604.04),(HOTEL,CREME,3604.484,3607.444),
                      (HAUT,IVOIRE,3600.34,3604.04)):
        lot.salle(*SALLE,h,.319,col,((833.,849.,a,b),))
    lot.salle(*SALLE,TOIT,.361,NACRE)
    for a,h,b,k,z,l in ((833.,SOL,849.,BAS,3577.25,3.7),(833.,SOL,849.,ETAGE,3602.19,3.7),
                       (849.,ETAGE,833.,HOTEL,3605.964,2.96),(833.,HOTEL,849.,HAUT,3602.19,3.7)):
        lot.vol(P(a,h,z),P(b,k,z),l,joues=True)
        for s in (-1,1):
            t=P(a,h,z+s*(l*.5-.088))
            q=P(b,k,z+s*(l*.5-.088))
            for j in range(25):
                p=t.lerp(q,(j+.5)/25)
                disque(o,p+Y*.787,Y,.044,.363,BRONZE,LAITON,6)
            lot.rampe(P(833.,max(h,k),t.z),P(849.,max(h,k),t.z))
        x=b if h>k else a
        lot.rampe(P(x,max(h,k),z-l*.5),P(x,max(h,k),z+l*.5))
    # Les joues descendent aux fondations, afin de fermer la cage sous la trémie.
    lot.salle(831.55,863.96,3573.05,3581.74,BAS,.573,ARDOISE)
    for z in (3573.23,3581.55):
        lot.mur(848.79,z,863.76,z,BAS,4.52,col=GRANIT)
    for z in (3575.27,3579.23):
        lot.mur(832.83,z,848.94,z,BAS,4.42,col=ARDOISE)
    for a,b in ((3573.24,3575.27),(3579.23,3581.56)):
        lot.mur(848.96,a,848.96,b,BAS,4.336,col=GRANIT)
    lot.mur(832.84,3575.11,832.84,3579.37,BAS,4.45,col=GRANIT)
    lot.mur(863.77,3573.12,863.77,3581.73,BAS,4.45,col=GRANIT)
    for h in (SOL,HOTEL):
        for x in (835.68,841.,846.32):
            lot.applique(P(x,h+2.231+(x-833.)*.325,3599.74))
    for x in (835.6,841.,846.51):
        lot.applique(P(x,ETAGE+2.011+(849.-x)*.325,3607.647),-X)
    lot.ajouter()
    lot=Lot(g,"cave","SalonBas")
    for x,z in ((852.43,3575.221),(859.75,3579.51)):
        estrade(lot,P(x,BAS,z),X,VELOURS,6)
        lustre(lot,P(x,SOL-.31,3577.35),1.028)
        lot.applique(P(x,BAS+2.43,3573.413))
        lot.applique(P(x,BAS+2.43,3581.385),-X)
    tapis(lot.o,P(856.3,BAS+.016,3577.414),X,4.14,6.937,GRENAT)
    for z in (3574.524,3580.291):
        palme(lot,P(862.545,BAS,z),1.17,BRONZE)
    applique_diamant(lot.o,P(863.59,BAS+2.25,3577.314),Z,1.376,CIEL)
    lot.ajouter()


def octogone(g):
    lot=Lot(g,"hall","Octogone")
    o=lot.o
    centre=P(840.,SOL,3589.5)
    for s in (-1,1):
        def z(t):
            return 3589.5+s*t
        lot.mur(830.,z(6.42),834.68,z(9.5),SOL,4.984,((-.132,3.801,0.,4.143),))
        lot.mur(834.68,z(9.5),845.32,z(9.5),SOL,4.984)
        lot.mur(845.32,z(9.5),850.,z(6.42),SOL,4.984)
        for x,k in ((834.58,9.),(845.29,9.),(849.52,6.38),(830.52,6.38)):
            pilier(lot,P(x,SOL,z(k)),4.861,.305)
        u=-X*s
        # Faïences en éventail tournées vers l'octogone.
        for j in range(-1,2):
            a=P(840.+j*3.054,SOL,z(9.307))
            cadre(o,a+Y*2.166,u,2.321,2.25,OR,LAITON,.061,.084)
            pale(o,a+Y*2.166,u,Y,2.286,2.216,PETROLE,ÉMAIL)
            coquille(o,a+Y*3.283,u,1.224,CIEL)
            applique_diamant(o,a+Y*2.166-u.cross(Y)*(-.041),u,.644,INDIGO)
        for x in (835.426,844.49):
            lot.applique(P(x,SOL+2.521,z(9.31)),u)
            palme(lot,P(x,SOL,z(8.21)),1.282,GRENAT)
        assise(lot,P(840.,SOL,z(8.508)),u,PRUNE,1.09,4.92)
        palme(lot,P(846.218,SOL,z(6.748)),1.569,LAGON)
        palme(lot,P(831.358,SOL,z(4.66)),1.17,PRUNE)
    lot.mur(850.,3583.08,850.,3595.92,SOL,4.94,[(v,3.041,0.,3.194) for v in (-4.1,0.,4.1)])
    for i,z in enumerate((3585.4,3589.5,3593.6)):
        lot.porte(P(850.,SOL,z),-Z,3.041,3.194,PRUNE if i==1 else GRENAT)
        coquille(o,P(849.72,SOL+3.478,z),Z,1.511,LAGON)
    for x,s in ((831.,1.),(849.,-1.)):
        for t in (-1,1):
            lot.g.eclairer(P(x+s*1.623,SOL+3.62,3589.5+5.25*t),"ffeed4",9.29,2.741,.021)
    for r,y,col in ((6.851,.011,VELOURS),(6.64,.017,TUF),(5.317,.026,OR),
                    (5.132,.031,LAGON),(4.874,.037,NACRE),(3.616,.042,PRUNE)):
        disque(o,centre+Y*y,Y,r,.008,col,ÉMAIL,32)
    for j in range(24):
        u=radial(j*tau/24)
        v=Y.cross(u)
        chevron(o,centre+Y*.056+u*5.931,u,v,.613,.41,MENTHE if j%2 else CORAIL)
        if j%2:
            chevron(o,centre+Y*.063+u*1.744,u,v,1.652,.43,OR)
    disque(o,centre+Y*.071,Y,.719,.011,OR,LAITON,16)
    q=centre+Y*4.841
    for i in range(8):
        u=radial((i+.5)*tau/8)
        o.poutre(q+u*3.613,q+u*10.196,.248,TUF,GRÈS,.342)
    anneau(o,q,X,Z,4.382,.149,OR,LAITON,32)
    disque(o,q-Y*.037,Y,4.331,.14,IVOIRE,LAMPE,32)
    lustre(lot,q-Y*.056,2.845)
    lot.ajouter()


def salons(g):
    lot=Lot(g,"tables","Salons")
    o,d=lot.o,lot.d
    for h in (SOL,ETAGE,HOTEL,HAUT):
        # Palier commun au sud. Deux accès traversants aux extrémités.
        if h> SOL:
            lot.mur(830.,3599.55,865.91,3599.55,h,4.987,
                    ((-15.807,3.319,0.,4.122),(4.044,3.881,0.,4.122)),col=CREME)
            for x in (836.725,842.,847.241,855.01,862.46):
                lot.applique(P(x,h+2.538,3599.37),-X)
                if h==ETAGE or x>854.:
                    lot.applique(P(x,h+2.594,3599.73),X)
        else:
            lot.mur(830.,3599.55,865.91,3599.55,h,4.948,((-15.807,3.319,0.,4.127),),col=CREME)
            lot.mur(854.,3599.43,854.,3607.96,h,4.947,col=CREME)
            lot.mur(854.,3571.48,854.,3579.9,h,4.947,col=CREME)
            lot.mur(830.,3579.491,865.891,3579.491,h,4.948,
                    ((-15.802,3.325,0.,4.114),),col=CREME)
            for x in (836.,841.,846.):
                lot.applique(P(x,SOL+2.726,3579.297),-X)
                lot.applique(P(x,SOL+2.318,3571.563))
    # Les kiosques se répondent par-delà une allée traversante.
    for h in (SOL,ETAGE):
        for x in ((856.19,862.086) if h==SOL else (834.552,844.017,853.967,862.)):
            for z in ((3583.46,3595.06) if h==SOL else (3576.92,3587.816,3595.824)):
                p=P(x,h,z)
                estrade(lot,p,X,lot.r.choice((MENTHE,GRENAT,VELOURS)))
                lustre(lot,p+Y*4.876,lot.r.uniform(.835,1.203),lot.r.choice((CIEL,AMB)))
                if h==ETAGE:
                    tapis(o,p+Y*.018,X,6.565,5.697,lot.r.choice((AMARANTE,VELOURS)))
        for x in (856.739,862.386):
            palme(lot,P(x,h,3598.164),1.127,BLEU)
        for z in (3582.91,3589.5,3596.47):
            lot.applique(P(865.607,h+2.821,z),Z)
    # Mur du fond, étagères au verre ambré et panneaux en trompe-l’œil.
    for z in (3581.427,3585.841,3589.5,3593.159,3597.573):
        p=P(865.584,SOL,z)
        pale(o,p+Y*2.169,Z,Y,3.012,2.928,INDIGO,VITRE)
        cadre(o,p-X*.041+Y*2.169,Z,3.119,3.021,OR,LAITON,.121,.113)
        coquille(o,p-X*.086+Y*3.745,Z,1.278,MENTHE)
        for i in range(3):
            a=p+Y*(1.079+i*.866)-X*.176
            o.bloc(a,(.416,.059,3.104),CHENE,BOIS)
            for k in range(10):
                q=a+Z*((k-4.5)*.274)+Y*.022-X*.054
                r=lot.r.uniform(.056,.097)
                disque(d,q+Y*.114,Y,r,.198,lot.r.choice((OR,PEAU,CORAIL)),VITRE,7)
                disque(d,q+Y*.274,Y,r*.51,.144,BRONZE,LAITON,7)
    for x in (853.466,858.973,863.51):
        for z,u in ((3579.719,X),(3599.357,-X)):
            q=P(x,SOL+2.311,z)
            pale(o,q,u,Y,3.912,3.534,PRUNE,ÉTOFFE)
            cadre(o,q+u.cross(Y)*.033,u,3.938,3.576,OR,LAITON,.072,.054)
            applique_diamant(o,q+u.cross(Y)*.063,u,1.021,CIEL)
    for z in (3581.612,3587.201,3591.813,3597.442):
        pilier(lot,P(859.074,SOL,z),4.842,.268)
    for z in (3587.813,3591.187):
        palme(lot,P(864.034,SOL,z),1.197,PRUNE)
    for h in (SOL,ETAGE,HOTEL,HAUT):
        for x in (854.972,862.434):
            p=P(x,h+2.482,3607.52)
            pale(o,p,-X,Y,5.661,3.216,BLEU,ÉMAIL)
            cadre(o,p-Z*.042,-X,5.779,3.362,OR,LAITON,.072,.081)
            applique_diamant(o,p-Z*.074,-X,.958,CIEL)
            palme(lot,P(x,h,3606.218),1.248,INDIGO)
        if h> SOL:
            assise(lot,P(861.38,h,3600.58),X,PRUNE,1.27,5.101)
    tapis(o,P(858.119,SOL+.018,3589.5),X,12.67,4.752,VELOURS)
    for x in (838.985,849.,858.941):
        for z in (3573.18,3582.413,3591.721,3598.26):
            pilier(lot,P(x,ETAGE,z),4.859,.34)
    for x in (831.648,864.261):
        for z in (3573.506,3581.516,3591.612,3598.):
            palme(lot,P(x,ETAGE,z),1.314,BRONZE)
    for z in (3575.,3583.83,3592.431):
        assise(lot,P(831.183,ETAGE,z),-Z,INDIGO,.951,3.884)
    lot.ajouter()
