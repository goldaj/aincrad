"""Le bâtiment à cinq niveaux. Salle haute du petit matin et suite des pignons."""
# ruff: noqa: F403,F405
from stachion_galey_ouvrage import *
from stachion_galey_logis import etoffe, parement, tapis, table, cruche


def pignons(lot,p,u,largeur,fond,n,levee,ton):
    """Combles parallèles assis sur un même entablement."""
    v=u.cross(Y)
    pas=largeur/n
    for j in range(n):
        q=p+u*((j-(n-1)*.5)*pas)
        h=levee*(1.-abs(j-n//2)*.08)
        a,b,c=q-u*(pas*.5),q+u*(pas*.5),q+Y*h
        lot.face([a,b,c],ROSE)
        lot.face([a-v*fond,c-v*fond,b-v*fond],GRES)
        for t in (a,b):
            s=(t-c)*1.023
            pts=[c+v*.714,c+s+v*.714,c+s-v*(fond+.417),c-v*(fond+.417)]
            lot.face(pts[::-1] if t==a else pts,ton,GRÈS)
            lot.o.poutre(pts[0],pts[1],.293,OCRE,BOIS)
            for i in range(1,8):
                r=c+s*i/8.
                lot.o.poutre(r+v*.718,r-v*(fond+.42),.11,EAU,ÉMAIL)
        lot.o.poutre(c+v*.841,c-v*(fond+.528),.375,BRUN,BOIS)
        for e,col,m in ((1.183,CRAIE,GRÈS),(.984,LAPIS,ÉMAIL),(.53,OR,LAITON)):
            disque(lot.o,q+v*(.167-.089*e)+Y*h*.398,v,e,.138,col,m,9)
        for i in range(9):
            alpha=i*tau/9.
            t=q+Y*h*.398+v*.173+(u*cos(alpha)+Y*sin(alpha))*.736
            disque(lot.d,t,v,.105,.068,OR,LAITON,6)


def service(lot,p,u,i):
    v=u.cross(Y)
    o,d,r=lot.o,lot.d,lot.r
    disque(o,p+Y*.018,Y,.311,.036,LAPIS,ÉMAIL,16)
    disque(d,p+Y*.039,Y,.291,.018,LIN,ÉMAIL,16)
    anneau(d,p+Y*.052,u,v,.262,.011,OR,LAITON,16)
    for s in (-1,1):
        a=p+u*(s*.373)+Y*.027
        d.poutre(a-v*.214,a+v*.129,.026,OR,LAITON)
        if s==1:
            d.boule(a+v*.173,(.044,.018,.076),OR,LAITON,7,5)
        else:
            d.bloc(a+v*.087,(.061,.014,.286),LIN,FER,equerre(u))
    q=p+v*.247+u*.425
    disque(d,q+Y*.014,Y,.096,.029,OR,LAITON,10)
    d.fut(q,q+Y*.108,.063,.029,OR,LAITON,10)
    d.fut(q+Y*.103,q+Y*.239,.034,.103,CRAIE,ÉMAIL,10)
    disque(d,q+Y*.242,Y,.094,.009,ROUGE,ÉMAIL,10)
    if i%3:
        t=p+Y*.103
        d.boule(t,(.156,.067,.117),OCRE,FRUIT,9,5)
        for m in (-1,0,1):
            t=p+Y*.168+X*(m*.049)
            d.poutre(t-Z*.069-X*.026,t+Z*.069+X*.026,.013,LIN,FRUIT)
        for m in range(3):
            d.boule(p+u*.158+Y*.079+v*(m-1)*.069,(.049,.057,.054),
                    r.choice((ROUGE,EAU,TERRE_CUITE)),FRUIT,6,4)
    t=p-v*.614-Y*.849
    table(lot,t,u,.831,.786,.533)
    o.bloc(t+Y*.559,(.713,.092,.725),ROUGE,ÉTOFFE,equerre(u))
    lot.bloc(t-v*.352+Y*.901,(.836,.831,.097),BRUN,BOIS,u)
    losange(d,t-v*.411+Y*1.036,u,.244,.203,OR,.033)


def festin(lot):
    o,d=lot.o,lot.d
    q=P(0.,5.,-99.)
    tapis(lot,q,Z,7.613,21.347,ROUGE)
    table(lot,q,X,18.673,2.828,.88)
    pale(o,q+Y*.89,X,-Z,18.678,.563,ROUGE,ÉTOFFE)
    for s in (-1,1):
        pale(d,q+Y*.895+Z*s*.224,X,-Z,18.616,.048,OR,ÉTOFFE)
        for j in range(-5,6):
            service(lot,q+Y*.88+Z*s*.937+X*(j*1.676),-X*s,j+s)
    for j in range(-4,5):
        t=q+Y*.889+X*(2.064*j)
        if j%2:
            cruche(lot,t,.87,EAU)
        else:
            disque(o,t+Y*.101,Y,.361,.196,OR,LAITON,12)
            for i in range(8):
                a=t+Y*(.242+i*.021)+radial(i*2.39)*(.212-.011*i)
                d.boule(a,(.124,.126,.112),(ROUGE,OR,"9dba5f")[i%3],FRUIT,7,5)
    for j in range(-2,3):
        q=P(j*6.452,8.38,-99.)
        o.poutre(q,q+Y*1.471,.059,NOYER,FER)
        anneau(o,q,X,Z,1.219,.071,OR,LAITON,24)
        for i in range(6):
            v=radial(i*tau/6.)
            t=q+v*1.223
            d.poutre(q+Y*.682,t,.026,FERME,FER)
            lanterne(o,t-Y*.163,Y.cross(v),.732,FLAMME,BRUN)
        lot.g.eclairer(q-Y*.631,FLAMME,7.552,2.629,.028)
    for i in (-3,-2,-1,0,1,2,3):
        x=i*4.841
        etoffe(lot,P(x,7.61,-106.271),X,2.583,3.737,(ROUGE,LAPIS,EAU)[i%3])
        o.bloc(P(x,9.546,-96.534),(.396,.374,20.887),BRUN,BOIS)
        if i%2==0:
            lot.applique(P(x+1.836,7.781,-106.549),X,1.186)
    for x in (-17.021,17.021):
        for z in (-103.,-97.,-90.):
            lot.poteau(P(x,5.,z),4.664,.391,CRAIE)
    for x in (-20.63,20.63):
        lot.paroi(P(x,5.,-96.5),Z,20.979,4.96)
        table(lot,P(x*.926,5.,-98.672),Z,11.284,1.213)
        for j in range(6):
            cruche(lot,P(x*.926,5.852,-103.194+j*1.811),.716+.052*j,EAU if j%2 else ROSE)


def construire_festin(g):
    lot=Lot(g,"pignons","Festin")
    o=lot.o
    pas=62./9.
    baies=[(pas*j,3.391,6.12,8.84) for j in range(-2,3)]
    lot.paroi(P(0.,0.,-86.),X,62.,5.,.628,[(0.,5.842,0.,4.183)])
    lot.paroi(P(0.,5.,-86.),X,62.,20.,.628,[(x,w,a-5.,b-5.) for x,w,a,b in baies])
    parement(lot,P(0.,0.,-85.676),X,9,62.,5,(0.,5.842),sans=tuple((j,1) for j in range(2,7)))
    for x,w,a,b in baies:
        p=P(x,(a+b)*.5,-86.)
        for s in (-1,1):
            bati(o,p+Z*s*.357,X,w+.122,b-a+.212,CRAIE,.143,.212)
        treillis(o,p,X,w,b-a,7,NOYER,.038)
        lot.c.bloc(p,(w,b-a,.048),NOYER)
        o.bloc(p,(.113,b-a,.317),CHENE,BOIS)
        cintre(o,p+Y*1.448+Z*.515,X,Z,w*.49,.731,.231,.46,CRAIE,n=13,claveaux=True)
    lot.paroi(P(0.,0.,-107.),-X,62.,25.)
    for s in (-1,1):
        lot.paroi(P(s*31.,0.,-96.5),Z,21.,25.)
        lot.paroi(P(s*13.171,0.,-96.5),Z,21.,4.871)
        for z in (-91.,-94.98):
            lot.poteau(P(s*12.029,0.,z),4.781,.351,ROSE)
        etoffe(lot,P(s*4.871,2.341,-97.711),X,3.429,3.761)
        lot.applique(P(s*8.944,2.736,-97.729),X,1.322)
        lot.applique(P(s*7.318,2.736,-86.463),-X,1.463)
    lot.paroi(P(0.,0.,-98.15),X,26.24,4.871)
    lot.salle(-31.,31.,-107.,-86.,5.,ouvertures=((-7.5,7.5,-93.3,-89.7),))
    for j in range(2,6):
        lot.salle(-31.,31.,-107.,-86.,j*5.)
    pignons(lot,P(0.,25.,-85.731),X,62.,21.466,5,5.,TUILE)
    lot.vol(P(-7.5,0.,-91.5),P(7.5,5.,-91.5),3.6,joues=True)
    for z in (-93.428,-89.575):
        lot.garde(P(-7.619,5.,z),P(7.531,5.,z))
    lot.garde(P(-7.648,5.,-93.511),P(-7.648,5.,-89.501))
    tapis(lot,P(-4.621,0.,-88.079),Z,2.603,13.191)
    festin(lot)
    lot.ajouter()
