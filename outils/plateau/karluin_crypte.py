"""Petite chapelle de la première galerie, à l'aplomb du logis isolé.

La nef reste ouverte sur ses deux côtés. Les deux rangées de bancs brisés
s'interrompent devant la traversée. Une seconde travée derrière les piles
laisse de la place pour longer le mur du caveau.
"""
from karluin_sculpture import *
from karluin_galeries import volutes
from karluin_necropole import aile_gravee

P=point(285.,5.,3160.)
VOÛTE="3b405f"
CENDRES="736e7f"
BAIES=("51768c","548f9f","8ab7bf","408fa1")
SOUFRE="ffc76a"
CUIRS=("552f36","6a3340","51404a","763747")


def cierge(o,p,r,e=1.,allume=True):
    h=r.uniform(.114,.334)*e
    diam=r.uniform(.032,.067)*e
    teinte=r.choice([IVOIRE,LAIT,PÂLE,"b68458"])
    o.fut(p,p+Y*h,diam,diam*.927,teinte,TERRE,8)
    for k in range(3):
        q=p+Y*h+radial(k*2.174)*diam*.872
        o.fut(q,q-Y*r.uniform(.055,.107)*e,diam*.18,diam*.309,teinte,TERRE,5)
    t=p+Y*h
    o.fut(t,t+Y*.029,.008,.006,SOMBRE,BOIS,5)
    if allume:
        o.courbe([t+Y*.025*e,t+Y*.056*e,t+Y*.122*e+X*.016*e],
                 [.011*e,.024*e,.003*e],SOUFRE,FEU,6)


def pupitre(o,c,p,u,l,r,abime=False):
    """Le dossier et ses montants sont du côté sud."""
    v=u.cross(Y)
    c.bloc(p+Y*.431,(l,.862,.662),PIERRE,PLEIN,equerre(u))
    ton=r.choice([FONCE,"855341","51372d","6c4530"])
    col=r.choice(CUIRS)
    for j in [-1,0,1]:
        t=p+u*(l*.5-.148)*j
        o.bloc(t+Y*.247,(.121,.486,.346),ton,BOIS,equerre(u))
        o.bloc(t+Y*.066,(.186,.127,.684),ton,GRAVURE,equerre(u))
        q=t+v*.241
        o.poutre(q+Y*.083,q+Y*.868+v*.051,.076,ton,BOIS,.068)
        if j: disque(o,q+Y*.892+v*.05,Y,.081,.154,BRONZE,GRAVURE,9)
    for j in range(4):
        t=p+v*((j-1.5)*.136-.037)+Y*.461
        if abime and j==2:
            t+=u*(l*.223)
            o.bloc(t,(l*.554,.074,.129),ton,BOIS,equerre(u))
        else:
            o.bloc(t,(l,.074,.129),melange(ton,1.+.093*j),BOIS,equerre(u))
    for j in range(2):
        t=p+v*(.254+.018*j)+Y*(.653+.134*j)
        o.bloc(t,(l-.273,.129,.054),col if j==0 else ton,GRAVURE,equerre(u))
        for s in (-1,1):
            disque(o,t+u*(l*.5-.232)*s+v*.032,v,.028,.022,BRONZE,LAITON,7)
    for j in (-1,0,1):
        disque(o,p+Y*.728+v*.308+u*(j*l*.29),v,.056,.043,BRONZE,GRAVURE,8)


def oculus(o,p,u,rayon,ton,mat=ÉMAIL,nb=12):
    v=u.cross(Y)
    disque(o,p,v,rayon*1.04,.23,VOÛTE,GRÈS,32)
    for w,col,ep in [(1.018,PIERRE,.072),(.954,BRONZE,.027),(.835,OR,.033),
                     (.663,BRONZE,.017),(.423,SEL,.029),(.316,OR,.018)]:
        anneau(o,p+v*.158,u,Y,w*rayon,ep*rayon,col,GRÈS if col==PIERRE else LAITON,32)
    t=p+v*.147
    for j in range(nb):
        a=tau*j/nb
        z=u*cos(a)+Y*sin(a)
        b=Y*cos(a)-u*sin(a)
        q=t+z*(.62*rayon)
        o.face([q-z*(.274*rayon),q-b*(.098*rayon),q+z*(.269*rayon),q+b*(.098*rayon)],
               melange(ton,.85+(j%3)*.127),mat)
        o.poutre(t+z*(.284*rayon)+v*.048,t+z*(.867*rayon)+v*.048,.022,OR,LAITON)
        if j%2==0:
            anneau(o,q,u,Y,.174*rayon,.024*rayon,BRONZE,LAITON,12)
        disque(o,t+z*(.905*rayon),v,.041*rayon,.077,ton,mat,7)
    rosace(o,t+v*.032,u,Y,.372*rayon,ton,mat,nb//2)


def nef(g,o,d,c):
    # Le seuil est au même nu que la ligne de fermeture des galeries.
    bloc(o,c,P-Y*.257,(20.274,.514,16.527),CENDRES,GRÈS,coupe=0.)
    for s in (-1,1):
        # Les entrées est et ouest font 3,72 m, sous un cintre de 1,42 m.
        t=P+X*10.*s
        u=Z*s
        v=-X*s
        for sign in (-1,1):
            bloc(o,c,t-v*.19+u*4.93*sign+Y*2.676,(6.14,5.352,.38),CENDRES,BLOC,u,0.)
            assise(d,t+u*4.93*sign+Y*.254,(6.137,.508,.42),PIERRE,GRÈS,u)
        volutes(o,c,t,v)
        bloc(o,c,t-v*.15+Y*4.995,(3.735,.85,.31),CENDRES,BLOC,u,0.)
        cintre(d,t+v*.024+Y*2.993,u,v,1.81,1.36,.349,.34,PONCE,n=15,claveaux=True)
        for a in (-1,1):
            q=t+u*1.984*a
            colonne(d,None,q+v*.029,.222,3.082,SEL,False,n=10,socle=True)
            lumiere_mur(d,q+v*.363+Y*2.31,u,.963)
        g.eclairer(t+v*.762+Y*2.242,"ffca8e",5.48,1.827,.096)
        # Chevets à niches et fresques.
        p=P+Z*8.*s
        v=-Z*s
        u=-X*s
        if s<0:
            bloc(o,c,p-v*.235+Y*4.675,(20.382,9.35,.47),VOÛTE,BLOC,u,0.)
        else:
            # Le seuil sud donne sur le passage bas du logis.
            for sens in [-1,1]:
                bloc(o,c,p+u*5.887*sens-v*.235+Y*4.675,(8.608,9.35,.47),VOÛTE,BLOC,u,0.)
            bloc(o,c,p-v*.235+Y*6.547,(3.166,5.606,.47),VOÛTE,BLOC,u,0.)
        for y,h,prof in [(.273,.546,.417),(.643,.183,.268),(4.697,.367,.312),(4.971,.137,.367)]:
            if s>0 and y<1.:
                for signe in (-1,1):
                    o.bloc(p+Y*y+u*signe*5.81,(8.38,h,prof),PIERRE,GRÈS,equerre(u))
            else: o.bloc(p+Y*y,(20.,h,prof),PIERRE,GRÈS,equerre(u))
        for j in [-2,-1,1,2]:
            t=p+u*(j*3.93)
            q=t+Y*.764
            pale(o,q+Y*1.254+v*.04,u,Y,2.411,2.513,"27293c",ÉMAIL)
            cintre(o,q+Y*2.419+v*.118,u,v,1.203,1.136,.211,.436,PONCE,n=13,claveaux=True)
            for k in [-1,1]:
                a=q+u*1.289*k
                o.bloc(a+Y*1.167,(.218,2.489,.364),CENDRE,GRÈS,equerre(u))
                d.bloc(a+Y*2.421,(.334,.184,.491),BRONZE,GRAVURE,equerre(u))
            aile_gravee(d,q+Y*1.92+v*.068,u,v,.716)
            for k in range(5): cierge(d,q+v*.162+u*(k-2)*.289,g.r,1.33,k%3!=0)
            g.eclairer(q+v*.785+Y*.375,"ffae62",3.621,.986,.361)
        # Au nord, la pierre descellée a laissé à nu un oculus turquoise.
        oculus(d,p+v*.117+Y*5.875,u,2.34 if s<0 else 1.99,"66ddd8" if s<0 else "ffb748",LAMPE)
        for k in (-1,1):
            a=p+Y*5.41+u*k*3.97+v*.29
            flamme(d,a,u,v,1.222,3.571,"296176" if s<0 else "872d3e",entailles=.141)
        g.eclairer(p+Y*5.568+v*1.081,"62d4e7" if s<0 else "ffbc77",7.44,2.39)
        if s>0:
            for signe in (-1,1):
                colonne(d,None,p+u*1.791*signe+v*.291,.219,3.817,CENDRE,n=12)
                vantail(o,p+u*1.561*signe-v*1.273,v*signe,1.486,3.656,FONCE,OR,7,False)
            assise(o,p+v*.342+Y*.037,(3.49,.074,.527),CENDRE,GRÈS,coupe=.019)
            cintre(d,p+Y*3.744+v*.116,u,v,1.61,.989,.328,.318,PIERRE,n=13,claveaux=True)
            frise(d,p+Y*3.896+v*.177,u,v,3.49,.309,OR,VERT)
        # Deux berceaux latéraux et leur larmier.
        bloc(o,c,P+X*7.875*s+Y*5.36,(4.377,.342,16.211),VOÛTE,BLOC,coupe=.0)
        for z in [-6.,-2.,2.,6.]:
            p=P+X*5.94*s+Z*z
            colonne(o,c,p,.463,5.162,PIERRE,s>0 and z>4.,14,True)
            if s>0 and z>4.:
                o.poutre(p+Y*4.56,p+Y*5.37,.357,FUMEE,BOIS)
            for h in [2.52,2.658]:
                couronne(d,p+Y*h,.463,.043,BRONZE,GRAVURE,14)
            for i in [-1,1]:
                q=p+Z*.451*i+Y*2.59
                disque(d,q,Z,.178,.128,BRONZE,GRAVURE,12)
                disque(d,q+Z*.071*i,Z,.127,.027,VERT,ÉMAIL,12)
                rosace(d,q+Z*.097*i,X*i,Y,.129,OR,LAITON,6)
        for x in [5.971,9.727]:
            o.bloc(P+X*x*s+Y*5.08,(.562,.411,16.01),CENDRE,GRÈS)
            o.bloc(P+X*x*s+Y*4.81,(.476,.151,16.01),BRONZE,GRAVURE)
    # Le champ de la voûte est tourné vers l'intrados.
    for j in range(24):
        def toit(a): return P+X*(6.09*cos(a))+Y*(5.17+3.904*sin(a))
        a,b=[toit(pi*(j+k)/24) for k in [0,1]]
        v=Z*8.01
        for obj in [o,c]: obj.face([a-v,a+v,b+v,b-v],melange(VOÛTE,.95+.09*cos(j*2.31)),GRÈS)
    for z in [-6.,-2.,2.,6.]:
        q=P+Z*z+Y*5.027
        cintre(o,q,X,Z,5.57,3.75,.565,.618,SEL,GRÈS,21,claveaux=True,cle=.165)
        cintre(d,q,X,Z,5.497,3.681,.081,.697,OR,GRAVURE,26)
    for z in [-4.,0.,4.]:
        q=P+Z*z
        for s in [-1,1]:
            pts=[q+X*(s*5.84*cos(a*pi/28))+Y*(5.03+3.781*sin(a*pi/28))+Z*(-2.+a/7.)
                 for a in range(15)]
            d.courbe(pts,.083,BRONZE,GRAVURE,5)
            d.courbe([q*2.-p+Y*2.*(p.y-q.y) for p in pts],.083,BRONZE,GRAVURE,5)
        couronne(d,q+Y*8.732,.487,.244,OR,GRAVURE,8)


def autel(g,o,d,c):
    r=g.r
    p=P-Z*6.176
    bloc(o,c,p+Y*.172,(4.363,.344,2.733),PIERRE,GRÈS,coupe=.06)
    bloc(o,c,p+Y*.517,(3.332,.399,2.239),VOÛTE,GRÈS)
    bloc(o,c,p+Y*.796,(3.671,.159,2.468),CENDRE,GRÈS)
    frise(d,p+Z*1.152+Y*.555,X,Z,3.37,.317,OR,VERT)
    sculpture(o,p+Y*.869,g.r,1,.762,True,True)
    c.fut(p+Y*.82,p+Y*4.67,.799,.512,PIERRE,PLEIN,10)
    # Fragments de la couronne et deux éclats tombés dans la nef.
    for j in range(37):
        a=j*2.39
        t=p+X*r.choice([-1,1])*r.uniform(1.7,3.514)+Z*r.uniform(-.793,1.22)
        taille=r.uniform(.064,.35)
        moellon(d,t+Y*taille*.427,taille*1.277,taille,taille*.858,radial(a),
                r.choice([SEL,PIERRE,CENDRE,VOÛTE]),taille*.127,a)
    t=p+Z*1.534+X*1.341
    anneau(d,t+Y*.172,X,(Z-Y*.263).normalized(),.731,.077,BRONZE,GRAVURE,23,0.,4.152)
    for s in (-1,1):
        for j in range(16):
            t=p+Y*.881+X*(s*r.uniform(.986,1.669))+Z*r.uniform(-.463,1.017)
            cierge(d,t,r,r.uniform(.81,1.68),j%4!=3)
        g.eclairer(p+X*1.329*s+Z*1.448+Y*1.492,"ffac55",4.076,1.680,.527)
        for z in [-3.418,-2.116,1.973,3.383,4.812]:
            q=P+Z*z+X*2.964*s
            pupitre(d,c,q,X,3.423,r,s>0 and z<0.)
        for k in range(4):
            q=P+X*s*8.112+Z*([-6.24,-3.93,3.87,6.14][k])
            bloc(o,c,q+Y*.435,(2.336,.883,1.199),VOÛTE,GRÈS)
            assise(d,q+Y*.931,(2.483,.187,1.274),PONCE,GRÈS,coupe=.092)
            for a in range(5):
                cierge(d,q+Y*1.024+X*r.uniform(-.936,.936)+Z*r.uniform(-.361,.361),r,1.16)
            if k%2==0:
                g.eclairer(q+Y*1.517,"ffb67e",4.177,.973,.532)
    # La croisée et les deux bandes de pierre veinée au sol.
    q=P+Y*.017
    for s in (-1,1):
        for i in range(23):
            t=q+X*.978*s+Z*(i-11)*.514
            d.bloc(t,(.22,.021,.496),[BRONZE,VERT,VOÛTE][i%3],GRAVURE)
        for i in range(30):
            t=q+Z*1.114*s+X*(i-14.5)*.636
            d.bloc(t,(.624,.017,.127),[VERT,OR][i%2],ÉMAIL)
    disque(o,q,Y,1.738,.047,VOÛTE,ÉMAIL,36)
    rosace(d,q+Y*.041,X,-Z,1.376,BRONZE,LAITON,12)
    for r0 in [.618,1.422,1.563]:
        anneau(d,q+Y*.036,X,Z,r0,.023,POUSSIERE,LAITON,34)
    # Suspension en deux couronnes. Les tirants rejoignent la clé de voûte.
    t=P+Y*5.239
    for j in range(12):
        v=radial(j*tau/12)
        u=Y.cross(v)
        q=t+v*1.962
        d.poutre(q-v*.197,q+v*.225,.073,OR,LAITON)
        if j%3==0:
            d.fut(q,P+Y*8.701,.028,.028,BRONZE,FER,6)
            d.poutre(q,t+v*.81+Y*.781,.067,OR,LAITON)
        lanterne(d,q-Y*.39,u,1.253,SOUFRE)
        d.fut(q-Y*.086,q+Y*.026,.034,.034,OR,LAITON,6)
    for h,rayon,ep in [(0.,1.962,.078),(.18,1.962,.038),(.781,.861,.073)]:
        anneau(o,t+Y*h,X,Z,rayon,ep,OR,LAITON,24)
    g.eclairer(t-Y*.731,"ffd78a",10.23,2.681,.074)
    g.eclairer(P-Z*3.431+Y*3.14,"ffdca8",8.06,1.17)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="chapelle"
    o,c=paire(g,cle,"DeuxTravees")
    d=g.lot(cle,"ProcheOculi")
    nef(g,o,d,c)
    autel(g,o,d,c)
    g.ajouter(cle,o,d,c)
    g.finir(P,22.,enterrés=[cle])
