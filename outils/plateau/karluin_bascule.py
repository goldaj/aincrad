"""Galerie de la bascule au sud du bourg. Le regard depuis la lisse nord
passe au-dessus du dernier rang de toits et embrasse la cuvette entière.
"""
from karluin_corons import *
from karluin_mine import passerelle

P=point(.0,30.,273.)
ENTRÉE=30.
PALIER=37.2
AUVENT=44.4
GRUE=48.
HAUT=53.4
BLEU_GRIS="374755"
PALETTE="bc633c"
CARRIÈRE="82645d"
CHALEUR="ffb864"


def dalle(o,d,c,x0,x1,y,z0,z1,col=PEAU,*,rive_amont=True):
    w,e=x1-x0,z1-z0
    p=point((x0+x1)*.5,y,(z0+z1)*.5)
    bloc(o,c,p-Y*.216,(w,.432,e),CHOCOLAT,BOIS,X,0)
    n=ceil(e/.294)
    for i in range(n):
        q=p+Z*((i+.5-n*.5)*e/n)
        d.bloc(q-Y*.043,(w+.019,.125,e/n-.015),melange(col,.941+.14*sin(x0+3.717*i)),BOIS)
        for k in (-1,1):
            clou(d,q+X*(w*.5-.11)*k+Y*.019,Y,.028)
    for k in (-1,1):
        a,b=p+Z*e*.5*k,p+X*w*.5*k
        for y1,h,t,m in [(.197,.34,CHOCOLAT,BOIS),(.308,.086,OR,LAITON)]:
            if k>0 or rive_amont:
                o.bloc(a-Y*y1,(w+.135,h,.139),t,m)
            o.bloc(b-Y*y1,(.157,h,e+.163),t,m)


def lisse(d,c,y,x,z,w,e):
    rambarde(d,c,point(x,y,z),point(w,y,e),1.713,CHANT,1.08)


def vol(g,o,d,c,a,b,largeur,nb):
    v=point(b.x-a.x,.0,b.z-a.z).normalized()
    u=Y.cross(v)
    passerelle(o,d,c,a,b,largeur,.218,(b-a).dot(v)/nb+.0001,False)
    for s in (-1,1):
        x=u*s*(largeur*.5-.133)
        rambarde(d,c,a+x,b+x,1.786,CHANT,1.117)
        o.poutre(a+x-Y*1.013,b+x-Y*1.013,.217,FER_BRUNI,FER,.193)
        n=ceil(nb/4)
        for j in range(n):
            t=a.lerp(b,(j+.483)/n)+x-Y*.242
            o.poutre(a.lerp(b,j/n)+x-Y*.976,t,.146,PEAU,BOIS)
            o.poutre(b.lerp(a,1.-(j+1)/n)+x-Y*.976,t,.146,CHENE,BOIS)
            if j in (1,n-2):
                q=t+Y*.167+u*s*.416
                o.poutre(t,q,.116,PEAU,BOIS)
                o.poutre(q,q+Y*1.641,.146,CHOCOLAT,BOIS)
                disque(d,q+Y*1.613,Y,.154,.086,BRONZE,LAITON)
                lanterne(d,q+Y*2.091,u,1.362,CHALEUR)
                if s==-1: g.eclairer(q+Y*1.96,CHALEUR,6.369,1.187)
    for j in range(1,4):
        t=a.lerp(b,j*.25)
        if t.y<33.: continue
        pieds=[]
        for s in (-1,1):
            q=t+u*s*(largeur*.5-.38)
            p=point(q.x,28.112,q.z)
            axe_bois(o,d,p,u,t.y-28.301,.402,PEAU)
            c.bloc(p+Y*(t.y-28.34)*.5,(.417,t.y-28.34,.417),PIERRE,PLEIN,equerre(u))
            assise(o,point(p.x,29.683,p.z),(.876,1.3,.886),CARRIÈRE,BLOC,u,.04)
            for k in range(1,ceil((t.y-31.)/4.64)):
                frettage(d,q-Y*(4.64*k),u,.401)
            pieds.append(q)
        o.poutre(pieds[0]-Y*.591,pieds[1]-Y*.591,.331,PEAU,BOIS,.291)
        o.poutre(pieds[0]-Y*2.86,pieds[1]-Y*.641,.229,PIN,BOIS)
        o.poutre(pieds[1]-Y*2.86,pieds[0]-Y*.641,.216,PEAU,BOIS)


def escaliers(g,o,d,c):
    # La première volée a un dessous fermé jusqu'à la hauteur où l'on
    # peut marcher. Les autres chevêtres et consoles se voient d'en bas.
    a,b=point(-29.,30.,273.),point(-12.,37.2,273.)
    vol(g,o,d,c,a,b,4.,42)
    for objet in (o,c):
        for s in (-1,1):
            k=Z*s*1.91
            q=a+X*9.739+Y*4.116
            pts=[a+k-Y*.257,q+k-Y*.271,q+k-Y*4.424]
            objet.face(pts if s<0 else pts[::-1],PALETTE,BLOC)
        objet.bloc(point(-19.33,31.757,273.),(.287,4.19,3.876),PALETTE,BLOC)
    dalle(o,d,c,-12.,-7.,PALIER,271.,275.)
    for z in (271.082,274.918): lisse(d,c,PALIER,-12.,z,-7.,z)
    vol(g,o,d,c,point(-7.,PALIER,273.),point(10.,AUVENT,273.),4.,42)
    dalle(o,d,c,10.,16.3,AUVENT,271.,276.)
    lisse(d,c,AUVENT,10.,271.083,16.198,271.083)
    lisse(d,c,AUVENT,16.198,271.083,16.198,275.981)
    lisse(d,c,AUVENT,10.,274.923,10.,275.917)
    lisse(d,c,AUVENT,10.,275.917,12.436,275.917)
    vol(g,o,d,c,point(14.3,AUVENT,276.),point(14.3,GRUE,284.8),4.,21)
    dalle(o,d,c,10.,16.3,GRUE,284.8,289.25)
    lisse(d,c,GRUE,16.194,284.8,16.194,289.152)
    lisse(d,c,GRUE,16.194,289.152,10.,289.152)
    lisse(d,c,GRUE,10.,285.257,10.,284.89)
    lisse(d,c,GRUE,10.,284.89,12.42,284.89)
    vol(g,o,d,c,point(10.,GRUE,287.25),point(-3.,HAUT,287.25),4.,32)
    # La grande dalle porte la rive continue, y compris au pied du retour.
    dalle(o,d,c,-10.492,-3.,HAUT,285.25,289.25,rive_amont=False)
    lisse(d,c,HAUT,-10.418,285.25,-10.418,289.17)
    lisse(d,c,HAUT,-10.418,289.17,-2.973,289.17)
    # Trois piles de fond, libres au droit de la dernière volée.
    for h,x,z in [(PALIER,-11.573,271.354),(PALIER,-7.396,271.354),
                  (AUVENT,15.92,271.372),(GRUE,15.917,288.834),(HAUT,-9.769,288.711)]:
        q=point(x,28.213,z)
        axe_bois(o,d,q,X,h-28.41,.551,CHOCOLAT)
        c.bloc(q+Y*(h-28.41)*.5,(.65,h-28.41,.65),PIERRE)
        for y in range(32,int(h)-1,4): frettage(d,point(x,y,z),X,.581,.197,ACIER)
        o.bloc(point(x,29.275,z),(1.016,2.284,1.032),CARRIÈRE,BLOC)
        a=point(x,h,z)+Y*2.901
        o.poutre(point(x,h,z),a,.237,PEAU,BOIS)
        o.poutre(a,a-X*.917,.189,CHOCOLAT,BOIS)
        baladeuse(g,o,d,a-X*.722-Y*.627,X,1.25,CHALEUR,.632,7.011,1.631)


def compagnie(g,o,d,c,r):
    """Le grenier rouge du pesage abrite trois niveaux d'établis fermés."""
    centre=point(.0,30.,280.384)
    larg,prof=21.52,8.52
    hauteur=HAUT-30.-.511
    bloc(o,c,centre+Y*2.529,(larg,7.617,prof),CARRIÈRE,BLOC)
    bloc(o,c,centre+Y*(hauteur+6.114)*.5,(larg-.26,hauteur-6.114,prof-.26),PALETTE,BOIS)
    for u,l,e in ((X,larg,prof),(-X,larg,prof),(Z,prof,larg),(-Z,prof,larg)):
        v=u.cross(Y)
        p=centre+v*e*.5
        n=6 if l>11. else 2
        for j in range(n):
            q=p+u*l*((j+.5)/n-.5)
            if j%3==0:
                vantail(d,q+v*.028,u,2.469,3.71,PETROLE,BRONZE,12,True)
                cintre(o,q+Y*3.732,u,v,1.243,.684,.266,.491,PÂTE,GRÈS,11)
                lumiere_mur(d,q+u*1.374+Y*2.547,u,1.481)
            else:
                baie(o,d,q+Y*1.972,u,1.722,2.564,CHOCOLAT,CHAUDS[j%5],volets=True)
            a=q+u*l*.5/n
            o.bloc(a+Y*2.721,(.361,6.547,.532),PÂTE,GRÈS,equerre(u))
            for k in range(4):
                base=6.445+k*4.046
                x=q+Y*base
                baie(o,d,x+Y*.948-v*.114,u,1.891,2.446,CHOCOLAT,r.choice(CHAUDS))
                o.bloc(a+Y*(base+1.967),(.292,4.069,.318),CHOCOLAT,BOIS,equerre(u))
                d.poutre(x-u*1.641+Y*2.174,x-u*.918+Y*3.973,.141,CHENE,BOIS)
                d.poutre(x+u*1.641+Y*2.174,x+u*.918+Y*3.973,.141,CHENE,BOIS)
                if k%2==0:
                    d.poutre(a+Y*base+v*.206,a+Y*(base+1.871)+v*.206,.103,FER_NOIR,FER)
        for k in range(5):
            y=6.313+k*4.041
            o.bloc(p+Y*y,(l+.438,.448,.613),CHOCOLAT,BOIS,equerre(u))
            o.bloc(p+Y*(y+.17),(l+.481,.124,.709),BRONZE,GRAVURE,equerre(u))
        for sign in (-1,1):
            q=p+u*sign*(l*.5-.357)+v*.35
            disque(o,q+Y*12.732,Y,.184,20.43,FER_BRUNI,FER,10)
            for k in range(5):
                disque(d,q+Y*(4.71+k*4.179),Y,.248,.347,OR,LAITON,10)
    # Les fondations se prolongent sous les deux angles du grand balcon.
    for x in (-9.23,-4.65,.0,4.65,9.23):
        a=point(x,HAUT-.587,276.451)
        b=point(x,HAUT-.587,270.)
        o.poutre(a,b,.791,PEAU,BOIS,.71)
        o.poutre(a-Y*3.795,b+Z*.98,.613,CHOCOLAT,BOIS)
        for k in range(3):
            q=a.lerp(b,(k+.42)/4)
            d.poutre(q,q-Y*(2.99-.791*k),.223,BRONZE,CUIVRE)


def balance(g,o,d,c,r,t):
    """Le fléau est à l'équilibre. Les deux plateaux ont des suspentes à 120°."""
    assise(o,t+Y*.114,(8.57,.261,3.396),CHOCOLAT,BLOC,coupe=.063)
    assise(o,t+Y*.333,(8.183,.192,3.257),CARRIÈRE,GRÈS,coupe=.039)
    c.bloc(t+Y*.214,(8.453,.434,3.304),PIERRE)
    for k in (-1,1):
        a=t+Z*.557*k
        colonne(o,c,a+Y*.459,.317,3.879,PEAU,n=10,socle=True)
        q=a+Y*4.335
        o.fut(q,q+Y*.5,.414,.111,BRONZE,LAITON,10)
        o.poutre(q-X*.791,q+X*.791,.133,OR,LAITON)
        roue(d,q+Z*.407*k,X,Y,.619,8,17)
    m=t+Y*4.114
    disque(o,m,Z,.22,2.486,ACIER,FER,12)
    disque(o,t+Y*.496,Y,1.311,.116,CHOCOLAT,BOIS)
    anneau(o,t+Y*.551,X,Z,1.271,.048,OR,LAITON,24)
    for s in (-1,1):
        a=m+X*3.097*s-Y*.47
        o.poutre(m,a,.236,PEAU,BOIS,.286)
        o.poutre(m-Y*.317,a,.111,OR,LAITON,.196)
        tige=m+X*1.677*s+Y*.076
        o.poutre(m,tige,.111,BRONZE,LAITON)
        o.poutre(tige,a,.112,BRONZE,LAITON)
        disque(d,a,Z,.215,.334,BRONZE,LAITON,12)
        q=a-Y*.286
        anneau(d,q,X,Y,.133,.035,OR,LAITON,14)
        disque(o,q-Y*2.087,Y,.789,.11,BRONZE,LAITON,24)
        o.fut(q-Y*2.091,q-Y*1.937,.79,.992,BRONZE,CUIVRE,24,False)
        anneau(d,q-Y*1.937,X,Z,.998,.049,OR,LAITON,31)
        c.fut(q-Y*2.181,q-Y*.073,1.01,.17,PIERRE,PLEIN,9)
        for j in range(3):
            u=radial(j*tau/3)
            point_b=q-Y*1.914+u*.932
            v=(point_b-q)/19
            for k in range(19):
                axe=u.cross(Y) if k%2 else u
                anneau(d,q+v*(k+.5),axe,v.normalized(),.052,.014,BRONZE,LAITON,8,rayon_v=.078)
        if s==1:
            charbon(o,d,q-Y*2.006,X,1.034,1.068,r,34,.223)
        else:
            for j in range(5):
                p=q+radial(j*tau/5)*.371-Y*2.046
                poids(d,p,(.82,.73,1.16,.94,.71)[j])
        g.eclairer(q+Z*.867-Y*1.037,"fac284",5.66,1.929)
    for s in (-1,1):
        a=t+Z*1.658*s+Y*.351
        frise(d,a,X*s,Z*s,7.991,.218,CHANT,PETROLE,21)


def poids(d,p,e):
    d.fut(p,p+Y*.11*e,.246*e,.238*e,ACIER,FER,10)
    d.fut(p+Y*.11*e,p+Y*.439*e,.226*e,.165*e,FER_BRUNI,FER,10)
    disque(d,p+Y*.426*e,Y,.181*e,.061*e,BRONZE,LAITON,10)
    disque(d,p+Y*.059*e,Y,.258*e,.036*e,OR,LAITON,10)
    anneau(d,p+Y*.544*e,X,Y,.118*e,.036*e,OR,LAITON,12)


def toit_ouvert(g,o,d,c,r):
    a=point(0.,HAUT,280.638)
    dalle(o,d,c,-10.492,10.492,HAUT,270.379,285.25,"af744c")
    for x,z,w,e in [(-10.421,270.436,10.411,270.436),(-10.421,270.436,-10.421,278.997),
                    (-10.421,282.952,-10.421,285.236),
                    (10.411,270.436,10.411,285.119),(10.411,285.119,-2.889,285.119)]:
        lisse(d,c,HAUT,x,z,w,e)
    # Quatre jardinières cadrent l'arrivée sur le rang de toits au nord.
    for s in (-1,1):
        for j in range(4):
            q=point((4.416+j*1.464)*s,HAUT+.891,270.45)
            jardiniere(d,q,X,r,HOUBLON)
        t=point(10.21*s,HAUT,270.663)
        axe_bois(o,d,t,X,4.117,.344)
        o.poutre(t+Y*3.381,t+Y*3.381-X*s*1.071,.153,PEAU,BOIS)
        baladeuse(g,o,d,t-X*s*.864+Y*2.801,X,1.411,CHALEUR,.61,6.41,1.373)
        flamme(d,t+Y*3.798-Z*.243,X,-Z,1.26,2.924,SUREAU,OR,.249)
        roue(d,t+Y*3.121-Z*.31,X,Y,.347,7)
    for k in (-1,1):
        for j in (-1,1):
            t=a+X*k*9.942+Z*j*4.061
            axe_bois(o,d,t,X,5.48,.442)
            c.bloc(t+Y*2.78,(.473,5.644,.473),PIERRE)
            o.poutre(t+Y*3.48,t-X*k*2.047+Y*5.069,.261,PEAU,BOIS)
            o.poutre(t+Y*3.824,t-Z*j*1.784+Y*4.969,.237,PEAU,BOIS)
            assise(d,t+Y*.171,(.789,.342,.789),CARRIÈRE,BLOC)
        t=a+Z*4.059*k+Y*5.119
        o.poutre(t-X*10.67,t+X*10.67,.531,PEAU,BOIS)
        frise(d,t+Z*.284*k,X*k,Z*k,20.631,.374,CHANT,PETROLE,42)
        o.poutre(t+Y*.388-X*10.613,t+Y*.388+X*10.613,.086,OR,LAITON)
        for j in (-1,1):
            b=a+X*j*4.63+Z*4.059*k
            if j<0 and k>0: continue
            axe_bois(o,d,b,X,4.971,.31,PIN)
            c.bloc(b+Y*2.451,(.344,4.991,.344),PIERRE)
            for s in (-1.,1.):
                o.poutre(b+Y*3.661,b+Y*4.963+X*s*1.791,.166,PEAU,BOIS)
                baladeuse(g,o,d,b+Y*3.644+X*s*1.42,X,1.271,"ffd58b",1.313,7.664,2.1)
    toit(o,d,a+Y*5.39,X,21.07,8.793,3.855,PETROLE,r,True)
    for j in (-1.,1.,0.):
        q=a+X*9.93*j+Y*5.178
        o.poutre(q-Z*4.617,q+Z*4.617,.361,CHOCOLAT,BOIS)
        b=q+Y*4.18
        o.fut(b,b+Y*1.001,.191,.132,BRONZE,LAITON,10)
        d.boule(b+Y*1.146,(.245,.275,.245),CHANT,LAITON,10,5)
    # Réglage et pesée sous le grand auvent avec vue latérale sur la carrière.
    balance(g,o,d,c,r,a+X*.941-Z*.743)
    for k in range(3):
        q=a+X*(k*3.831-2.592)+Z*3.143
        bloc(o,c,q+Y*.433,(3.78,.837,1.306),PIN,BOIS,X,.032)
        o.bloc(q+Y*.887,(3.753,.133,1.429),MELÈZE,BOIS)
        for j in range(6):
            p=q+X*(j-2.5)*.552+Y*.964-Z*.241
            if k!=1:
                poids(d,p,.662+.377*sin(.314*j+k)**2)
                if j%2==0: pot(d,p+Z*.591,.173,.58,ARGILES[j],True)
            else:
                d.bloc(p+Y*.025,(.527,.11,.61),FER_BRUNI,FER)
                charbon(d,d,p+Y*.071,X,.396,.443,r,13,.095)
        pp=q+Y*1.422+Z*.35
        lanterne(d,pp,X,1.373,"ffbe62")
        g.eclairer(pp,"ffb65e",5.04,1.317)
    for k in range(6):
        q=a+X*8.674+Z*(k-2.5)*1.138
        if k%3==0:
            pot(d,q,.511,.826,r.choice(ARGILES),True)
            gerbe(d,q+Y*.843,r,1.944,True,HOUBLON,19)
        else: baril(o,q,r.uniform(.894,1.141),.479,12,k==4,CHENE)
        c.fut(q,q+Y*.97,.45,.461,PIERRE,PLEIN,8)
    for x in (-7.614,-2.35,2.37,7.547):
        a=point(x,HAUT+5.109,280.421)
        o.poutre(a-Z*4.62,a+Z*4.62,.266,PEAU,BOIS)
        if x>0 and x<4: continue
        baladeuse(g,o,d,a-Y*1.624,X,1.619,CHALEUR,1.632,8.61,2.396)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="bascule"
    o,c=paire(g,cle,"Pesee")
    d=g.lot(cle,"ProchePesee")
    r=Random(513111)
    escaliers(g,o,d,c)
    compagnie(g,o,d,c,r)
    toit_ouvert(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    g.finir(P+Y*12.,37.)
