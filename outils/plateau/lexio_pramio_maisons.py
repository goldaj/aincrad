"""L'étage sous toit avance sur une galerie de boutiques traversante."""
# ruff: noqa: F403,F405
from lexio_pramio_atelier import *


def balcon(m,t,u,l,ton):
    v=u.cross(Y)
    o,d=m.o,m.d
    m.bloc(t+v*.591,(l,.174,1.31),MIEL,BOIS,u)
    palissade(o,d,t+v*1.173,u,l,ton)
    for s in (-1,1):
        a=t+u*s*(l*.5-.119)
        o.poutre(a-Y*.692,a+v*1.033,.132,CHENE,BOIS)
        palissade(o,d,a+v*.584,v*s,1.141,ton)
    for k in (-1,1):
        p=t+u*k*l*.253+v*.924+Y*.137
        pot(d,p,.269,.392,ton,True,7)
        touffe(d,p+Y*.376,m.r,.714,m.r.choice(JASMIN),9)


def facade(m,k,haut,ton,enduit):
    o,d=m.o,m.d
    n=3 if k%4 else 4
    pas=15.18/n
    for j in range(n+1):
        p=P(pas*(j-n*.5),0.,4.478)
        fut(o,p,4.257,.248)
        m.c.fut(p,p+Y*4.283,.321,.297,SEL,PLEIN,8)
        if j==n: break
        a=p+X*pas*.5
        arche(o,d,a,X,pas,4.231)
        if (j+k)%2==0:
            q=a-Z*.371+Y*3.294
            o.poutre(q,q+Y*.944,.082,CHENE,BOIS)
            lanterne(d,q,X,.853,AMBRE,FERRE)
        if k%3==2:
            banne(o,a+Y*4.33,X,pas-.343,1.166,.661,ton,7)
    for i in range(1+(haut>8.6)):
        y=5.921+3.031*i
        for s in (-1,1):
            v=Z*s
            u=X*s
            z=4.837 if s>0 else 4.884
            for j in (-1,0,1):
                a=Y*y+v*z+u*(j*4.991)
                croisee(o,d,a,u,2.13 if j==0 else 1.493,1.838 if not i else 1.563,ton,(k+j)%3)
                if (k+j+i)%3==1:
                    d.bloc(a+Y*.957+v*.124,(2.465,.086,.454),MIEL,BOIS,equerre(u))
                    banne(d,a+Y*1.051+v*.117,u,2.171,.571,.429,ton,7,False)
            for x in (-7.591,-2.631,2.631,7.591):
                t=Y*(y+.057)+v*z+u*x
                o.bloc(t,(.221,3.226,.197),CHENE if k%2 else TUF,BOIS,equerre(u))
                if (i+k)%3==2:
                    d.poutre(t+u*.881+Y*1.397,t-Y*.082+v*.031,.128,MIEL,BOIS)
            q=Y*(y-1.397)+v*z
            o.bloc(q,(15.717,.249,.287),ton,BOIS,equerre(u))
            if s==1 and k%4!=2 and i==0:
                balcon(m,q,u,(4.581 if k%2 else 7.397),CHENE)
            if s<0 and i==0 and k%2:
                balcon(m,q,u,5.322,ton)
            for z0 in (-2.383,1.863):
                croisee(o,d,P(7.658*s,y,z0),-Z*s,1.377,1.681,ton,(k+i)%2)
    if k%4 in (1,3):
        q=P(-4.326 if k%4==1 else 4.326,haut-.199,-1.029)
        m.bloc(q+Y*1.941,(1.711,3.876,1.198),enduit)
        o.bloc(q+Y*3.774,(2.026,.317,1.434),ARGILE,GRÈS)
        for t in (-1,1):
            disque(o,q+Y*4.178+X*.406*t,Y,.297,.638,TUF,GRÈS,8)
            disque(o,q+Y*4.483+X*.406*t,Y,.331,.136,CHENE,GRÈS,8)


def maison(g,k):
    m=Motif(g,BATI,"Arcade"+str(k))
    o,d=m.o,m.d
    ton=PEINTURES[(5*k+k//4)%8]
    enduit=(CREME,"f2cfa0",LAIT,"e6b790","eed9aa","e5c498")[k%6]
    haut=7.669+(3.063 if k in (0,2,5,8,10) else 0.)
    traversant=k in (1,3,7,9)
    for s in (-1,1):
        if traversant:
            m.bloc(P(4.707*s,2.099,-1.718),(5.899,4.428,6.328),enduit)
            o.bloc(P(1.777*s,1.823,-1.704),(.218,3.941,6.477),TUF,GRÈS)
        v=Z*s
        u=X*s
        z=1.478 if s>0 else 4.939
        for j in (-1,1):
            croisee(o,d,u*j*4.913+v*z+Y*2.091,u,2.372,1.731,ton,2 if s>0 else 1)
        if traversant:
            arche(o,d,v*z,u,3.849,4.214,OCRE)
        else:
            vantail(o,v*(z+.067),u,2.182,2.867,ton,OR,8,True)
            corolle(o,v*(z+.07)+Y*3.562,u,Y,.436,ton)
        croisee(o,d,P(7.681*s,2.125,-1.732),-Z*s,2.218,1.858,ton,1)
        o.bloc(P(7.684*s,.313,-1.71),(.189,.761,6.524),TUF,GRÈS)
    if not traversant:
        m.bloc(P(0.,2.066,-1.719),(15.295,4.467,6.303),enduit)
    m.bloc(P(0.,4.221,-.066),(15.566,.382,9.952),CUIR,BOIS)
    m.bloc(P(0.,(haut+4.291)*.5,-.047),(15.251,haut-4.291,9.671),enduit)
    for i in range(8):
        o.bloc(P((i-3.5)*1.899,3.946,3.127),(.127,.146,3.348),MIEL,BOIS)
    facade(m,k,haut,ton,enduit)
    toit(o,d,m.c,Y*haut,X,16.137,10.664,2.257+(k%4)*.367,TOITS[k%7],(0.,1.142,3.224)[k%3])
    return m.finir()


def boutique(g,k):
    m=Motif(g,POTS,"Métier"+str(k))
    o,d=m.o,m.d
    ton=PEINTURES[k]
    if k<6:
        m.bloc(Y*.388,(2.331,.761,.783),MIEL,BOIS)
        o.bloc(Y*.804,(2.477,.084,.886),ton,ÉTOFFE)
        for s in (-1,1):
            p=X*.598*s+Y*.842
            if k in (0,3):
                caisse(o,p,(1.146,.279,.691),X)
                for i in range(4):
                    for j in range(2):
                        q=p+X*(i-1.5)*.242+Z*(j-.5)*.281+Y*.287
                        d.boule(q,(.137,.152,.129),ROSE if k==0 else AMBRE,FRUIT,6,4)
            elif k in (1,4):
                for i,r in enumerate((.213,.274)):
                    t=p+X*(i-.5)*.566
                    pot(o,t,r,.411+i*.161,ton if s<0 else ROUILLE,True,8)
                    touffe(d,t+Y*(.401+i*.155),m.r,.84,m.r.choice(JASMIN),8)
            else:
                for i in range(3):
                    a=p+Z*(i-1)*.243+Y*.128
                    o.fut(a-X*.518,a+X*.518,.128,.128,PEINTURES[(i+k)%8],ÉTOFFE,8)
                    disque(d,a+X*.467,X,.133,.056,OR,ÉTOFFE,8)
    elif k==6:
        baril(o,-X*.494,1.013,.418,10)
        baril(o,X*.309,.927,.352,10)
        m.c.bloc(Y*.467,(1.662,.942,.79),CHENE)
    else:
        assise(m,Y*.011,X,OLIVE,.793,2.131)
    return m.finir()
