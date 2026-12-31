"""Les douze maisons et les viviers de la passe orientale."""
from rovia_pecherie import *
from rovia_lieux import (claie, bassin_central, ponts_des_viviers, ESCALIER_FUMOIR,
                         PLANCHER_FUMOIR)
from rovia_usco import charge,festin
from rovia_filets import avancée, mecanisme
from rovia_parcs import maree

OUVERT=(1,7,10)
HAUTEURS=(5.57,4.271,6.611,3.682,5.206,4.382,6.671,5.861,3.652,5.418,4.39,6.622)
TEINTES=(1,3,4,0,2,5,3,2,1,5,4,0)


def charpente(o,c,q,u,h,k,ouvert):
    """Les trois ateliers éclairent la nappe par une travée de part en part."""
    v=u.cross(Y)
    axes=equerre(u)
    couleur=HUIS[k]
    if ouvert:
        for s in (-1,1):
            c.bloc(q+u*s*4.86+Y*h*.5,(.296,h,8.),PIN,PLEIN,axes)
            for j in (-1,1):
                c.bloc(q+v*s*3.86+u*j*3.36+Y*1.647,(3.27,3.294,.386),PIN,PLEIN,axes)
        c.bloc(q+Y*3.399,(10.,.254,8.),PIN,PLEIN,axes)
    else:c.bloc(q+Y*h*.5,(10.,h,8.),PIN,PLEIN,axes)
    for s in (-1,1):
        for x in (-4.877,-1.812,1.812,4.877):
            a=q+v*3.893*s+u*x
            o.bloc(a+Y*h*.5,(.239,h+.194,.224),NOIX,BOIS,axes)
            o.bloc(a+Y*.213,(.27,.417,.27),ACAJOU,BOIS,axes)
            for y in (.391,3.036):
                o.bloc(a+Y*y,(.296,.084,.289),FER_DORE,LAITON,axes)
            if abs(x)<2:
                for j in (1,-1):
                    o.poutre(a+Y*2.568,a+u*.631*j+Y*3.172,.142,ACAJOU,BOIS)
        for z in (-1.354,1.354):
            a=q+u*4.889*s+v*z
            o.bloc(a+Y*h*.5,(.242,h+.198,.189),NOIX,BOIS,axes)
        for y in (.163,3.221,h-.137):
            o.bloc(q+u*4.924*s+Y*y,(.189,.292,8.371),NOIX,BOIS,axes)
            if ouvert and y<.22:
                for j in (-1,1):
                    o.bloc(q+v*3.932*s+Y*y+u*j*3.362,(3.188,.286,.203),NOIX,BOIS,axes)
            else:
                o.bloc(q+v*3.932*s+Y*y,(10.48,.276,.261),NOIX,BOIS,axes)
                o.bloc(q+v*4.068*s+Y*(y+.032),(10.47,.063,.071),couleur,BOIS,axes)
        # Bardage à recouvrement, ferrure peinte, embrasures à jalousies.
        for j in range(ceil(h/.261)):
            y=j*.261+.138
            if y>h+.029:continue
            ton=melange(LAMBRIS[k],1.+.054*sin(j*1.351+.961*k))
            o.bloc(q+u*4.824*s+Y*y,(.196,.25,7.796),ton,BOIS,axes)
            if ouvert and y<3.12:
                for d in (-1,1):
                    o.bloc(q+v*3.829*s+u*d*3.302+Y*y,(3.04,.256,.193),ton,BOIS,axes)
            else:o.bloc(q+v*3.829*s+Y*y,(9.641,.256,.193),ton,BOIS,axes)
        for j in (-1,0,1):
            a=q+u*4.947*s+v*j*2.573
            if j or k not in (0,5):jalousie(o,a+Y*1.732,-v*s,couleur,1.147,1.464,not j)
            if h>5.1 and j!=0:jalousie(o,a+Y*4.141,-v*s,couleur,1.013,1.016)
        if not ouvert:battants(o,q+v*3.99*s,u*s,couleur)
        else:
            for j in (-1,1):
                a=q+v*3.887*s+u*j*1.814
                o.bloc(a+Y*1.565,(.205,3.155,.327),NOIX,BOIS,axes)
            for x in (-3.546,-1.536,1.536,3.546):
                o.bloc(q+u*x+Y*3.306,(.198,.271,8.456),PIN,BOIS,axes)
        for j in (-1,1):
            a=q+u*3.328*j+v*3.981*s
            jalousie(o,a+Y*1.678,u*s,couleur,1.274,1.449,True)
            if h>5.12:
                jalousie(o,a+Y*(h+3.031)*.5,u*s,couleur,1.271,min(1.379,h-3.922),k%2==1)
        if h>5.:
            jalousie(o,q+v*3.985*s+Y*(h+3.112)*.5,u*s,couleur,1.672,min(1.587,h-3.926),True)
        if ouvert:
            if s==1:o.bloc(q+Y*3.534,(9.952,.217,7.973),PIN,BOIS,axes)
            o.bloc(q+v*s*3.523+Y*3.279,(9.949,.195,.188),PIN,BOIS,axes)
        # Le grand écusson est centré sur le pignon, visible depuis l'eau.
        p=q+v*s*4.158+Y*(h+.793)
        disque(o,p,v,.842,.142,NOIX,BOIS,24)
        disque(o,p+v*s*.096,v,.736,.094,HUIS[(k+3)%6],BOIS,24)
        anneau(o,p+v*s*.163,u,Y,.678,.047,OR,LAITON,24)
        ecaille(o,p+v*s*.169,u*s,ECRU,.97,.416)
    if ouvert:
        # Deux linteaux apparents sous le plancher du grenier.
        for z in (-1.613,1.613):o.bloc(q+v*z+Y*3.209,(10.,.286,.249),NOIX,BOIS,axes)
        for s in (-1,1):
            for z in (-2.681,.0,2.681):
                p=q+u*s*4.708+v*z
                jalousie(o,p+Y*1.814,v*s,couleur,1.346,1.427)
            p=q+u*s*1.148
            o.poutre(p+Y*3.426,p+Y*2.754,.043,FER_NOIR,FER)
            lanterne(o,p+Y*2.691,u,.87,"ffbe59")


def auvent(o,p,u,col,n=8,w=5.164,portee=1.317):
    """Toile à valance festonnée et deux arceaux d'osier."""
    v=u.cross(Y)
    def b(x,t):
        return p+u*x+v*(t*portee)-Y*(.566*t+.111*sin(pi*t))
    for j in range(n):
        co=col if j%2==0 else CRAIE
        a=w*(j/n-.5)
        d=w/n
        for i in range(5):
            o.face([b(a,i/5.),b(a,(i+1)/5.),b(a+d,(i+1)/5.),b(a+d,i/5.)],co,ÉTOFFE)
            s=a+i*d/5.
            f=b(s,1.)
            t=b(s+d/5.,1.)
            o.face([f,t,t-Y*(.122+.141*sin((i+1)*pi/5.)),f-Y*(.122+.141*sin(i*pi/5.))],
                   co,ÉTOFFE,vent=[.0,.0,.083,.086])
    for s in (-1,1):
        a,b0=b(w*.5*s,.0),b(w*.5*s,1.)
        o.poutre(a,b0,.083,NOIX,BOIS)
        o.poutre(a-Y*1.176,b0,.086,NOIX,BOIS)
        o.boule(b0,(.072,.072,.089),OR,LAITON,8,5)
    o.poutre(b(w*.5,1.),b(-w*.5,1.),.067,NOIX,BOIS)


def filet_du_jour(o,c,q,u,k,r):
    """Claies, bouées bicolores, bobines de corde et liège dans l'abri."""
    v=u.cross(Y)
    axes=equerre(u)
    for s in (-1,1):
        t=q+u*s*3.416
        c.bloc(t+Y*.494,(1.912,.986,6.544),NOIX,PLEIN,axes)
        for z in (-2.133,.0,2.133):
            p=t+v*z
            if (s==1 and z<0) or (s==-1 and z==0.):
                nasse(o,p-v*.561,u,r)
                tonnelet(o,p+u*.779,.883,r.choice(COLS))
                continue
            o.bloc(p+Y*.861,(1.771,.141,1.874),PIN,BOIS,axes)
            for x in (-.731,.731):
                for a in (-.764,.764):o.bloc(p+u*x+v*a+Y*.439,(.131,.887,.148),NOIX,BOIS,axes)
            p+=Y*.941
            if s==1:
                for i in range(4):
                    for j in range(3):
                        a=p+u*(i-1.5)*.341+v*(j-1)*.52
                        o.boule(a+Y*.217,(.157,.244,.157),r.choice([LAGON,CINABRE,SOUFRE]),ÉMAIL,9,7)
                        disque(o,a+Y*.223,Y,.161,.071,CRAIE,BOIS,10)
                        disque(o,a+Y*.468,Y,.047,.063,NOIX,BOIS,8)
            else:
                for m in (-1,0,1):
                    a=p+v*.591*m
                    o.fut(a-u*.539+Y*.242,a+u*.539+Y*.242,.087,.089,CIRE,BOIS,9)
                    for x in (-.449,.449):disque(o,a+u*x+Y*.244,u,.247,.067,NOIX,BOIS,11)
                    for i in range(14):
                        anneau(o,a+u*(i-6.5)*.054+Y*.242,v,Y,.184+.031*sin(i*.228),.032,
                               (CORDAGE,HUIS[k],CINABRE)[m],BOIS,12)
        a=t+Y*2.914-v*3.067
        o.poutre(a,a+v*6.134,.096,NOIX,BOIS)
        corde(o,a+v*.316,v,u*s,11,4.622,1.546)


def cabane(g,o,c,i,r):
    q=point(*claie(i,.0,.0))
    a=i*pi/6.+pi*.5
    u=radial(a)
    v=u.cross(Y)
    k=TEINTES[i]
    h=HAUTEURS[i]
    planches(o,c,q+v*1.13,u,10.718,13.964,r)
    for z in (-5.285,-2.889,.0,3.713,7.838):
        for x in (-4.906,4.906):
            p=q+u*x+v*z
            pieu(o,p,-.091,.204,NOIX,5.631,False)
            for d in (-1,1):
                o.poutre(p-Y*1.263,p+v*d*1.417-Y*.311,.201,NOIX,BOIS)
    charpente(o,c,q,u,h,k,i in OUVERT)
    couverture(o,q+Y*h,u,10.,8.,(3.392,2.258,2.507,3.171)[i%4],(1,2,0,3,4,0,1,3,4,0,2,1)[i],r)
    if i in OUVERT:
        filet_du_jour(o,c,q,u,k,r)
        avancée(g,o,c,i,r)
    else:
        for j in (-1,1):
            p=q+u*3.34*j+v*4.283+Y*.786
            ramee(g,p,a,r,k=(i+2*j)%6,largeur=.807,chute=.551)
            if h>5.29:ramee(g,p+Y*((h+3.031)*.5-1.477),a,r,k=(i+1)%6,largeur=.619,chute=.939)
        if i%3==0:
            auvent(o,q+Y*3.456+v*4.123,u,(LAGON,CINABRE,BLEU,SAUGE)[i//3],12,8.35,1.419)
        elif i%3==2:
            auvent(o,q+Y*3.146+v*4.036,u,(CINABRE,AZUR,SOUFRE,SAUGE)[i//3],6,3.449,1.419)
        s=-1 if i%2 else 1
        canoe=q-v*7.612-Y*(q.y-1.)
        g.pose("gondoles",("Ardoise","Cinabre","Nacre")[i%3],canoe,a+pi*.5,1.,386)
        c.bloc(canoe+Y*.14,(5.676,.746,1.011),FONCE,PLEIN,equerre(u))
        cable(o,canoe+u*2.694*s+Y*.674,q-v*5.529+u*s*4.517+Y*.841,.346,.041)
        bastingage(g,o,c,q-v*5.53+u*s*3.051,u,3.037,r)
        charge(g,c,q-u*2.729*s-v*4.927,a,(i+2)%4)
    if h>5.153:
        auvent(o,q+Y*(h-.303)-v*4.061,-u,HUIS[(k+3)%6],10,7.848,1.377)
    # Lanterne au jambage. Les pavois hauts restent dégagés de la marche.
    q0=q+v*4.511+u*1.732
    o.poutre(q0+Y*2.83-v*.599,q0+Y*2.83+v*.373,.097,NOIX,BOIS)
    lanterne(o,q0+Y*2.483,u,.96,ECRU)
    if i in (0,5,7,9):g.eclairer(q0+Y*2.407,"ffd39d",5.69,.872)
    for j in (-1,1):
        a0=q+v*7.92+u*4.497*j
        p1=q+u*j*3.934+v*7.718
        if (j<0 and i==5) or (j>0 and i==4):
            balise(g,o,c,a0,-u*j,v,(CINABRE,LAGON)[i-4],4.715)
        else:
            pieu(o,a0,1.291,.156,prof=5.573,dore=True)
            c.fut(a0-Y*.201,a0+Y*1.291,.152,.151,FONCE,PLEIN,8)
        if (i+j)%3 and i not in (4,5):poterie(g,c,p1,a,r,.862,k=(k+j)%5)
        if i%3 and j==1:
            t=q+v*7.833-u*.356
            charge(g,c,t,a,i%4)
        if i%2 and j==-1:
            p=q+v*4.157-u*4.584+Y*(h-.17)
            b=point(*claie((i-1)%12,4.584,4.157))+Y*(HAUTEURS[i-1]-.17)
            drisse(o,p,b,r,[HUIS[k],CRAIE,CINABRE,SOUFRE],.514,10)
    if i==4:return
    t=point(*claie((i+1)%12,-4.882,6.326))
    passerelle(o,c,point(*claie(i,4.882,6.326)),t,2.386,r,liens=True,pas=2.651,profond=5.693)


def loggia(g,o,c,p,r):
    """La trémie et sa rampe permettent d'apercevoir le lac à travers les marches."""
    a,b=(point(*bassin_central(*v)) for v in ESCALIER_FUMOIR)
    n=24
    t=(b.x-a.x)/n
    assert .35<t<.384
    ruban(c,a,b,Z,2.053,PIN,PLEIN)
    # Trois solives et des degrés de châtaignier ouverts.
    for z in (-.936,.0,.936):
        f=Z*z-Y*.173
        o.poutre(a+f,b+f,.218,NOIX,BOIS,.134)
    c.poutre(a-Y*.212,b-Y*.212,.118,NOIX,PLEIN,2.132)
    for i in range(n):
        q=a.lerp(b,(i+.5)/n)
        o.bloc(q-Y*.057,(t+.029,.114,2.121),r.choice(TECK),BOIS)
        o.bloc(q-Y*.063-X*(.5*t),( .057,.119,2.156),FER_DORE,LAITON)
        for s in (-1,1):
            m=q+Z*s*.964
            disque(o,m+Y*.006,Y,.042,.016,FER_NOIR,FER,10)
            if i%2==0:
                o.fut(m,m+Y*.936,.044,.036,CRAIE,BOIS,9)
                disque(o,m+Y*.138,Y,.058,.081,NOIX,BOIS,8)
    for s in (-1,1):
        for h in (.351,.924):
            f=Z*s*.964+Y*h
            o.poutre(a+f,b+f,.094,NOIX,BOIS)
            if h>.82:o.poutre(a+f+Y*.067,b+f+Y*.067,.046,OR,LAITON)
        f=Z*s*.964+Y*.536
        c.poutre(a+f,b+f,.963,NOIX,PLEIN,.114)
        for t in (a,b):
            q=t+Z*s*.964
            disque(o,q+Y*.518,Y,.119,1.116,NOIX,BOIS,11)
            disque(o,q+Y*1.066,Y,.137,.076,OR,LAITON,10)
            o.boule(q+Y*1.217,(.136,.16,.136),LAGON,ÉMAIL,12,8)
    palier=p+Y*(PLANCHER_FUMOIR-p.y)
    planches(o,c,palier+Z*1.411,X,15.108,8.828,r)
    planches(o,c,palier+X*4.86-Z*4.309,X,5.396,2.616,r)
    for s in (-1,1):
        q=palier+X*s*7.42
        bastingage(g,o,c,q+Z*(.107 if s>0 else 1.41),Z,11.144 if s>0 else 8.53,r,liens=False)
    for x,z,w in ((-2.691,-2.866,9.42),(4.824,-5.447,5.21),(.0,5.636,14.792)):
        q=palier+X*x+Z*z
        bastingage(g,o,c,q,X,w,r,liens=False)
        for j in range(2 if z<0. else 5):
            a=q+X*w*((j+.5)/(2 if z<0. else 5)-.5)
            if z<0. and x<0.:continue
            ramee(g,a+Y*.816+Z*(.394 if z>0. else -.342),0. if z>0 else pi,r,(j+2)%6,.717,.673)
    # Trois tables à l'abri, dont une devant la ligne de flotteurs.
    for x,z in [(-2.961,1.67),(1.133,2.372),(5.288,2.176)]:
        q=palier+X*x+Z*z
        festin(o,q,X,r)
        c.bloc(q+Y*.416,(2.456,.824,1.143),NOIX,PLEIN)
        for s in (-1,1):c.bloc(q+Y*.222+Z*s*.971,(2.362,.536,.418),NOIX,PLEIN)
    for x,z in [(-6.937,4.982),(6.641,-4.701),(6.592,4.844)]:
        poterie(g,c,palier+X*x+Z*z,r.random()*tau,r,1.23)
    for j in range(20):
        x=(j-9.5)*.735
        a=palier+X*x+Z*5.58+Y*3.976
        b=a-Y*r.uniform(.438,1.531)
        e=r.uniform(.127,.237)
        o.poutre(a,b,.023,NOIX,BOIS)
        col=r.choice([LAGON,AZUR,CINABRE,SOUFRE,SAUGE,CRAIE])
        o.boule(b,(e,e*1.227,e),col,ÉMAIL,14,9)
        for h in (-.359,.359):
            anneau(o,b+Y*e*h,X,Z,e*.979,.017,OR,LAITON,13)
        disque(o,b+Y*(1.281*e),Y,.094,.069,FER_DORE,LAITON,8)
        disque(o,b-Y*1.284*e,Y,.041,.093,NOIX,BOIS,8)


def auberge(g,o,c,r):
    p=point(*bassin_central(0.,0.))
    planches(o,c,p,X,22.591,19.245,r)
    # Une cale courte à fleur d'eau sur la diagonale de l'entrée.
    q=point(*bassin_central(-10.079,11.478,1.121))
    a=point(*bassin_central(-10.079,9.571))
    passerelle(o,c,q+Z*.997-Y*.163,a,2.164,r,liens=False,bordure=False,piquets=False)
    for s in (-1,1):
        b=q+X*s*.922
        pieu(o,b,.647,.109,prof=4.956,dore=True)
        c.fut(b,b+Y*.644,.115,.115,NOIX,PLEIN,8)
    for i,start,end in ponts_des_viviers():
        passerelle(o,c,point(*start),point(*end),3.161,r,arche=.74,profond=5.636)
    for x in (-10.964,-7.446,-3.491,3.491,7.446,10.964):
        for z in (-9.141,-5.684,-.0,5.684,9.1):
            a=p+X*x+Z*z
            pieu(o,a,-.137,.263,NOIX,5.569,False)
            o.poutre(a-Y*1.255,a-Y*.296+Z*1.621,.231,NOIX,BOIS)
            if z in (-9.141,9.1) or not z or abs(x)>9.:continue
            for b0,b1,w,ton in [(.0,.377,.549,LIE),(.376,8.637,.342,NOIX),(8.631,9.287,.531,ACAJOU)]:
                o.bloc(a+Y*((b1+b0)*.5),(w,b1-b0,w),ton,BOIS)
            c.bloc(a+Y*4.651,(.433,9.302,.433),NOIX,PLEIN)
            for y in (.402,3.28,4.159,7.894):
                o.bloc(a+Y*y,(.409,.136,.411),OR,LAITON)
            for h in (3.928,8.193):
                for v in (X,-X,Z,-Z):
                    o.poutre(a+Y*(h-.917),a+v*1.071+Y*h,.154,ACAJOU,BOIS)
        if abs(x)<9.:
            for y in (3.807,8.439):o.poutre(p+X*x-Z*6.341+Y*y,p+X*x+Z*6.341+Y*y,.279,NOIX,BOIS,.28)
    for s in (-1,1):
        for y in (3.938,8.616):
            o.bloc(p+Z*s*5.684+Y*y,(16.431,.297,.327),NOIX,BOIS)
            o.bloc(p+Z*s*5.858+Y*y,(16.488,.066,.059),SOUFRE,BOIS)
    loggia(g,o,c,p,r)
    couverture(o,p+Y*8.796,Z,11.653,15.291,3.823,0,r,1.384)
    for s in (-1,1):
        ins=p+X*s*7.924+Y*9.944
        disque(o,ins,X,1.225,.196,NOIX,BOIS,28)
        disque(o,ins+X*s*.103,X,1.134,.152,CINABRE,ÉMAIL,28)
        anneau(o,ins+X*s*.184,Z,Y,1.051,.045,OR,LAITON,28)
        ecaille(o,ins+X*s*.198,-Z*s,SOUFRE,1.482,.582)
        a=p+Z*s*5.683+Y*8.67
        drisse(o,a-X*7.441,a+X*7.441,r,[SOUFRE,LAGON,CRAIE,CINABRE],.514,28)
        for x in (-5.691,5.681):
            a=p+X*x+Z*s*5.848
            auvent(o,a+Y*3.762,X*s,CINABRE if s>0 else LAGON,8,3.498,1.162)
            for k in (-1,1):
                f=a+X*k*1.579+Z*s*.764
                poterie(g,c,f,.352*x,r,.941,k=1 if s>0 else 2)
        for d in (-1,1):
            q=p+X*10.961*s+Z*9.261*d
            if s==-1 and d==1:continue
            balise(g,o,c,q,X*s,Z*d,CINABRE if d==1 else JADE,4.582)
            t=p+X*10.917*s+Z*5.103*d
            bastingage(g,o,c,t,Z,6.657,r,liens=False)
            t=p+X*6.158*s+Z*9.291*d
            bastingage(g,o,c,t,X,8.463,r)
            for j in range(3):ramee(g,t+X*(j-1)*2.12+Z*d*.146+Y*.861,.0 if d>0 else pi,r,j+1,.75,.913)
    for x,z in [(-3.771,2.989),(3.555,2.812),(4.663,-2.914)]:
        q=p+X*x+Z*z
        festin(o,q,X,r)
        c.bloc(q+Y*.414,(2.553,.823,1.195),NOIX,PLEIN)
        for s in (-1,1):c.bloc(q+Z*s*.973+Y*.251,(2.314,.501,.423),NOIX,PLEIN)
        o.poutre(q+Y*3.836,q+Y*2.347,.031,FER_NOIR,FER)
        lanterne(o,q+Y*2.187,X,1.176,"ffda8b")
        g.eclairer(q+Y*2.135,"ffce89",6.45,.923)
    for s in (-1,1):
        charge(g,c,p+X*s*6.677+Z*2.687,s*.089,1 if s>0 else 0)


def viviers(sortie):
    g=Fabrique("Viviers004","rovia",sortie)
    for k in range(4):
        cle="douze_toits_%d"%k
        o=g.lot(cle,"DouzeToits%d"%k)
        c=g.contact(cle,"MaisonsDesViviers%d"%k)
        for i in range(k*3,k*3+3):cabane(g,o,c,i,Random(i*341+589))
        g.ajouter(cle,o,c)
    cle="auberge_des_viviers"
    o=g.lot(cle,"AubergeDesFlotteurs")
    c=g.contact(cle,"Flotteurs")
    auberge(g,o,c,g.r)
    g.ajouter(cle,o,c)
    for i in OUVERT:mecanisme(g,i)
    cle="parcs_flottants"
    o=g.lot(cle,"JoncsEtFanaux")
    c=g.contact(cle,"Roseaux")
    maree(g,o,c,Random(22683))
    g.ajouter(cle,o,c)
    g.finir(bassin_central(0.,0.,4.),126.)
