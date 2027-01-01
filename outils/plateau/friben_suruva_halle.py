"""Une halle traversante. Fresques d'étoffe, métier tendu, bains et séchage."""
# ruff: noqa: F403,F405
from friben_suruva_atelier import *
from friben_suruva_rues import bouquet

TEINTES=("a2384e","286868","d6a049","588e89","522f52","c26432")


def q(x,h,z):
    return P(HALLE[0]+x,PARVIS+h,HALLE[1]+z)


def tente(m):
    o,d=m.o,m.d
    # La rose traverse le sol de la halle. Tapis de bois sur les quatre emplacements.
    for s in (-1,1):
        for t in (-1,1):
            p=q(4.791*s,.013,3.661*t)
            for i in range(-4,5):
                pan(o,p+Z*i*.434,X,-Z,5.793,.427,melange(MIEL,1.+.133*sin(i*1.518)),BOIS)
        for x in (-8.,-1.955,1.955,8.):
            p=q(x,0.,s*5.59)
            colonne(m,p,4.78,.347)
            for t in (-1,1):
                if abs(x)>7. and x*t>0:continue
                o.poutre(p+Y*3.399,p+X*t*1.139+Y*4.602,.199,VEINE,BOIS)
        o.poutre(q(-8.596,4.69,s*5.59),q(8.596,4.69,s*5.59),.449,VEINE,BOIS,.408)
        o.poutre(q(-8.696,4.984,s*5.59),q(8.696,4.984,s*5.59),.163,OR,CUIVRE)
        for z in (-1.838,1.838):
            p=q(8.*s,0.,z)
            colonne(m,p,4.831,.299,LIN)
        p=q(8.*s,3.417,0.)
        u=-Z*s
        cintre(o,p,u,X*s,1.593,1.031,.247,.321,LIN,GRÈS,14,claveaux=True)
        a=p+Y*1.28+X*.342*s
        disque(o,a,X,.73,.291,IF,ÉMAIL,16)
        rosace(d,a+X*.162*s,u,.563,OR,8)
        m.feu(p+u*1.822-Y*.787+X*.301*s,u,.991)
    for x in (-8.,-5.,-1.955,1.955,5.,8.):
        a,b=q(x,4.844,-5.958),q(x,4.844,5.958)
        o.poutre(a,b,.229,NOIX,BOIS)
        for p in (a,b):
            o.poutre(p,q(x,8.141,0.),.188,MIEL,BOIS)
        for s in (-1,1):
            o.poutre(q(x,4.831,3.873*s),q(x,6.42,0.),.145,VEINE,BOIS)
        o.poutre(q(x,4.773,0.),q(x,8.164,0.),.201,NOIX,BOIS)
    couverture(o,None,q(0.,5.133,0.),X,17.685,12.715,3.376,VERTDEGRIS,.738)
    # Frontons à jours alternés et touffes safran au-dessus des passages.
    for s in (-1,1):
        u=-Z*s
        p=q(8.884*s,5.092,0.)
        for t in (-1,1):
            o.poutre(p+u*6.324*t,p-X*.647*s+Y*3.491,.163,MIEL,BOIS)
            o.poutre(p+u*6.197*t,p,.196,NOIX,BOIS)
        for i in range(-4,5):
            h=3.331-abs(i)*.613
            b=p+u*i*1.103
            o.poutre(b,b+Y*h-X*s*h*.202,.108,NOIX,BOIS)
            if i:
                d.poutre(b,b+u*.823*(1 if i>0 else -1)+Y*max(.279,h-.479)-X*s*h*.116,.073,MIEL,BOIS)
        a=p+Y*1.194
        disque(o,a,X,.836,.237,NOIX,BOIS,14)
        rosace(d,a+X*.178*s,u,.774,VERTDEGRIS,12)
        for t in (-1,1):
            a=p+u*t*3.057
            for i in range(4):
                b=a+u*(i-1.5)*.352+X*.118*s
                o.poutre(b+Y*.093,b-Y*.55,.047,MIEL,BOIS)
                o.fut(b-Y*.896,b-Y*.548,.13,.057,SAFRAN if i%2 else CHARDON,TOILE,7)
    for x in (-5.984,0.,5.984):
        t=q(x,7.435,0.)
        o.fut(t,t+Y*2.294,1.289,1.114,LIN,CHAUX,8)
        for i in range(8):
            v=radial(tau*(i+.5)/8)
            p=t+v*1.069+Y*1.566
            pan(o,p,Y.cross(v),Y,.581,.961,IF,VITRE)
            cadre(d,p+v*.071,Y.cross(v),.63,1.03,VEINE,BOIS,.067,.112)
        fleche(o,t+Y*2.174,1.813,3.77,CHARDON if x else IF)
    for s in (-1,1):
        for i in range(-6,7):
            a=q(i*1.307,5.203,s*6.38)
            b=q(i*1.181,8.607,0.)
            o.poutre(a,b,.078,OR,LAITON)
    # Le mât ouest reçoit les tirants de la grande rose.
    p=q(-8.,4.578,-5.59)
    m.fut(p,p+Y*7.339,.231,.128,NOIX,BOIS,9)
    disque(o,p+Y*7.005,Y,.286,.237,OR,LAITON,10)
    fleche(o,p+Y*7.212,.589,2.218,VERTDEGRIS)


def tissage(m):
    o,d=m.o,m.d
    a=q(5.076,0.,-4.245)
    for s in (-1,1):
        p=a+X*1.854*s
        m.bloc(p+Y*1.555,(.206,3.124,.197),VEINE,BOIS)
        m.bloc(p+Y*.151,(.236,.226,1.672),NOIX,BOIS)
        for t in (-1,1):
            o.poutre(p+Y*1.016,p+Z*t*.713+Y*.189,.121,MIEL,BOIS)
        for h in (.832,2.72):
            disque(o,p+Y*h,X,.177,.379,OR,LAITON,10)
    m.bloc(a+Y*.591,(3.689,1.147,.491),NOIX,BOIS)
    for h in (.919,2.689,3.067):
        o.fut(a-X*2.048+Y*h,a+X*2.048+Y*h,.088,.088,MIEL,BOIS,12)
    o.fut(a+Y*.914-X*1.663,a+Y*.914+X*1.663,.194,.194,PRUNE,TOILE,12)
    o.fut(a+Y*2.689-X*1.591,a+Y*2.689+X*1.591,.136,.136,LIN,TOILE,12)
    for j in range(55):
        x=(j-27)*.057
        p=a+X*x
        d.poutre(p+Y*.906+Z*.143,p+Y*2.729+Z*.129,.018,LIN if j%5 else SAFRAN,TOILE)
        for l in range(9):
            c=TEINTES[(l+abs(j-27)//4)%5] if (l+abs(j-27)//2)%7 else LIN
            pan(d,p+Y*(1.111+l*.073)+Z*.172,X,Y,.058,.075,c,ÉTOFFE)
    o.bloc(a+Y*1.834+Z*.188,(3.713,.115,.098),MIEL,BOIS)
    o.bloc(a+Y*.783+Z*.471,(4.044,.146,.436),VEINE,BOIS)
    m.c.bloc(a+Y*.734+Z*.47,(4.061,.193,.401),MIEL,PLEIN)
    # Bobines, navette et roue d'enroulement.
    for j in range(-3,4):
        p=a+Y*.867+X*j*.431+Z*.501
        disque(d,p+Y*.113,Y,.098,.201,TEINTES[j%6],ÉTOFFE,9)
        for h in (.015,.231):
            disque(d,p+Y*h,Y,.117,.037,LIN,BOIS,9)
    p=a-X*2.217+Y*.914
    anneau(o,p,Y,Z,.467,.076,MIEL,BOIS,19)
    for j in range(6):
        w=Y*cos(tau*j/6)+Z*sin(tau*j/6)
        o.poutre(p,p+w*.444,.047,OR,LAITON)
    m.feu(a+Y*2.611-X*1.857+Z*.152,X,.842)
    m.g.eclairer(a+Y*2.171+Z*1.491,"ffc17d",4.933,1.473)


def tentures(m):
    o,d=m.o,m.d
    for s in (-1,1):
        a=q(4.911*s,3.872,5.117)
        o.poutre(a-X*2.794,a+X*2.794,.127,NOIX,BOIS)
        for t in (-1,1):
            b=a+X*2.59*t
            o.poutre(b,b+Y*.953,.067,OR,FER)
        for i in range(5):
            p=a+X*(i-2)*1.001
            h=2.173+.559*cos(i*1.496+s)
            def pli(u,v):
                return p+X*u-Y*v+Z*(.136*sin(u*13.+v*.83)+.051*cos(4.1*v+i))
            for j in range(10):
                u=(j-5)*.094
                for l in range(6):
                    v,t=h*l/6.,h*(l+1)/6.
                    col=TEINTES[(i+2+2*s)%6] if l!=4 else LIN
                    t0=[pli(u,v),pli(u+.094,v),pli(u+.094,t),pli(u,t)]
                    o.face(t0,col,TOILE)
                    o.face(t0[::-1],col,TOILE)
                d.poutre(pli(u,h),pli(u,h+.165),.021,OR,TOILE)
            for j in (-1,1):
                p0=p+X*.271*j
                anneau(d,p0,Z,Y,.098,.024,OR,LAITON,9)
        # Tables de coupe et rouleaux de couleurs.
        p=a-Y*3.872-Z*1.686
        m.bloc(p+Y*.471,(4.733,.927,1.139),VEINE,BOIS)
        o.bloc(p+Y*.974,(4.875,.122,1.237),LIN,GRÈS)
        for i in range(8):
            p0=p+Y*(1.238 if i%2 else 1.197)+X*(i-3.5)*.569
            r=.141+.053*(i%2)
            disque(o,p0,Z,r,1.197,TEINTES[(i+s)%6],TOILE,10)
            disque(d,p0,Z,r*.397,1.362,MIEL,BOIS,9)
        for t in (-1,1):
            a=q(4.911*s+2.344*t,.563,3.419)
            cadre(d,a-Z*.612,-X,.367,.536,OR,LAITON,.042,.058)
    for j in range(3):
        p=q(-6.516+1.724*j,0.,-3.987)
        m.fut(p,p+Y*1.082,.521,.69,MIEL,BOIS,14)
        disque(o,p+Y*1.118,Y,.593,.069,TEINTES[(j*2+1)%6],ÉMAIL,18)
        for h,r in ((.167,.552),(.845,.679),(1.095,.712)):
            anneau(o,p+Y*h,X,Z,r,.042,NOIX,FER,16)
        for i in range(14):
            v=radial(tau*i/14.)
            d.poutre(p+v*.521,p+v*.687+Y*1.054,.031,VEINE,BOIS)
        d.poutre(p+Y*.855,p+Y*1.89+X*.463,.067,LIN,BOIS)
    for s in (-1,1):
        p=q(7.843*s,0.,3.779)
        m.fut(p,p+Y*.672,.379,.633,VERTDEGRIS,ÉMAIL,9)
        bouquet(o,d,p+Y*.626,1.286,int(s+1))


def construire(g):
    m=Lot(g,"halle","Teinturiers")
    tente(m)
    tissage(m)
    tentures(m)
    m.ajouter()
