"""Porte avancée du sud-ouest. L'astrolabe projette son ombre dans la cour.

Les volées et la grande voûte relient les deux tours à +12,60 m.
Le passage médian sous la courtine reste de plain-pied et distinct.
"""
from karluin_ouvrages import *

P=point(190.,19.,4160.)
SEUIL=P+Z*19.
FERRURE="534248"
ANTIQUE="535668"
QUARTZ="c7aba2"
ORIENT="277e83"
BAIES=("ffb848","c46131","ffcb67","fac976","ed7a46","f76f29")
VERT_DORE=("6a8a50","749957","427245","809546","96a84d","548041")


def tour(g,o,d,c,p,w,haut,niveaux,flèche=False,brisée=False):
    """Quatre contreforts noyés dans le noyau du donjon. Les créneaux
    conservent les jours vides, même depuis le pavillon."""
    r=g.r
    couleur=r.choice([ANTIQUE,"545c78","575775","4b536c"])
    bloc(o,c,p+Y*(haut*.5-.85),(w,haut+1.7,w),couleur,BLOC,coupe=.19)
    for y,saillie,ep,t in [(.57,1.56,1.73,SOMBRE),(1.54,1.,.34,SCHISTE),
                          (2.31,.69,1.23,BASALTE),(2.98,.8,.25,PIERRE),
                          (haut-2.24,.69,.34,PIERRE),(haut-1.026,1.4,1.71,couleur),
                          (haut-.08,1.76,.46,QUARTZ)]:
        o.bloc(p+Y*y,(w+saillie,ep,w+saillie),t,GRÈS)
    pas=(haut-6.2)/niveaux
    for j in range(1,niveaux):
        h=3.05+j*pas
        o.bloc(p+Y*h,(w+.35,.403,w+.35),SOMBRE,BLOC)
        o.bloc(p+Y*(h+.17),(w+.528,.208,w+.528),PIERRE,GRÈS)
    for v in [Z,X,-Z,-X]:
        u=Y.cross(v)
        q=p+v*w*.5
        col=r.choice(["bb5f34","9b4046","3c7472","9c5751"])
        k=max(2,round(w/3.5))
        separe=(w-2.9)/k
        for s in (-1,1):
            t=q+u*s*(w*.5-.685)+v*.29
            o.bloc(t+Y*haut*.485,(1.341,haut*.955,1.36),melange(couleur,.71),BLOC,equerre(u))
            for y in [3.2,haut-2.45]:
                o.bloc(t+Y*y,(1.611,.584,1.66),PIERRE,GRÈS,equerre(u))
        for j in range(niveaux):
            y=3.41+j*pas
            for i in range(k):
                t=q+u*((i-(k-1)*.5)*separe)+Y*(y+.393)
                eclat=r.choice(BAIES) if r.random()<.744 else r.choice(VERRES)
                baie(o,t,u,separe*.467,pas*.633,PIERRE,eclat,
                      LAMPE if eclat in BAIES else VITRE,0.,6)
                if j==0:
                    assise(d,t+v*.214-Y*.081,(separe*.711,.224,.71),QUARTZ,GRÈS,u)
                    for b in (-1,1):
                        a=t+u*separe*.245*b
                        d.bloc(a+Y*pas*.183+v*.076,(.196,pas*.508,.244),PIERRE,GRÈS,equerre(u))
        for i in range(k*2+1):
            t=q+u*((i-k)*(w/(k*2+1)))+Y*(haut-2.64)+v*.31
            o.bloc(t,(.817,1.32,.81),ANTIQUE,BLOC,equerre(u))
            o.bloc(t+Y*.392+v*.229,(.917,.683,.889),PIERRE,GRÈS,equerre(u))
        merlons(o,None,q+Y*(haut+.096)+v*.431,u,w+1.,2.46,.864,couleur,
                r=r,pertes=.49 if brisée else 0.)
        if w>11. and haut>25.:
            for i in (-1,1):
                t=q+Y*(haut-3.1)+v*.989+u*i*w*.302
                o.poutre(t,t-v,.21,BRONZE,FER)
                flamme(o,t,u,v,w*.167,haut*.392,col,OR,.23 if brisée else .045)
        if r.random()<.74:
            lierre(d,q+Y*3.13+u*.181*w+v*.367,u,v,r,2.1,2.4,VERT_DORE)
    if flèche:
        a=p+Y*haut
        rayon=w*.39
        o.fut(a,a+Y*w*.46,rayon,rayon,PIERRE,BLOC,16)
        couronne(o,a+Y*w*.45,rayon*1.094,.549,QUARTZ,GRÈS,16)
        for i in range(12):
            u=radial(tau*i/12)
            v=u.cross(Y)
            t=a+v*rayon+Y*w*.086
            baie(o,t,u,rayon*.262,w*.32,BRONZE,r.choice(BAIES),LAMPE)
        coupole(o,a+Y*w*.48,rayon,w*.337,"367779",24,8)
    elif brisée:
        for i in range(5):
            q=p+Y*haut+X*r.uniform(-w*.27,w*.27)+Z*r.uniform(-w*.27,w*.27)
            o.bloc(q+Y*2.7,(2.21,r.uniform(5.5,12.),2.2),couleur,BLOC,rotation(i*1.57))


def escalier(g,o,d,c,s):
    """Un palier médian rompt la perspective des soixante-douze marches."""
    u=X*s
    pied=P+u*9.15-Z*27.5
    a=pied+Z*18.6+Y*6.3
    b=a+Z*4.3
    haut=b+Z*18.6+Y*6.3
    t=6.1
    for i,(l,k) in enumerate([(pied,a),(b,haut)]):
        volée(d,c,l,k,t,36,QUARTZ)
        v=(k-l).normalized()
        # Le dessous de la rampe s'appuie sur le mur latéral, avec un talon au sol.
        A=l-Y*.19
        B=k-Y*.19
        sol=P.y-.28
        for obj in (o,c):
            for f in (-1,1):
                e=X*f*t*.5
                q=[A+e,B+e,point(B.x,sol,B.z)+e,point(A.x,sol,A.z)+e]
                obj.face(q if f<0 else q[::-1],ANTIQUE,BLOC)
            if i:
                obj.bloc(l-Y*3.25,(t,6.12,.16),ANTIQUE,BLOC)
            obj.bloc(k-Y*(k.y-P.y)*.5,(t,k.y-P.y,.16),ANTIQUE,BLOC)
        for f in (-1,1):
            cote=X*f*(t*.5-.15)
            for y,ep,ton in [(.288,.619,SCHISTE),(.597,.152,QUARTZ),(.933,.495,ANTIQUE),(1.19,.112,PÂLE)]:
                q=cote+Y*y
                o.poutre(l+q,k+q,ep,ton,GRÈS,.49 if y<1.17 else .583)
            c.poutre(l+cote+Y*.557,k+cote+Y*.557,1.14,PIERRE,PLEIN,.49)
            for j in range(4):
                q=l.lerp(k,j/3)+cote
                bloc(o,c,q+Y*.631,(.646,1.57,.646),SCHISTE,BLOC)
                assise(d,q+Y*1.497,(.783,.161,.783),PÂLE)
                if f==-s and j in [0,3]:
                    dangler(g,d,q+Y*1.96,X,6.48,.913,1.23)
            for j in range(1,10):
                q=l.lerp(k,j*.1)+cote+X*.253*f+Y*.902
                disque(d,q,X*f,.122,.04,BRONZE,LAITON,8)
                disque(d,q+X*.024*f,X*f,.077,.034,JADE,ÉMAIL,8)
    bloc(o,c,(a+b)*.5-Y*3.23,(t,6.46,4.3),ANTIQUE,BLOC,coupe=.0)
    for i in (-1,1):
        merlons(o,c,(a+b)*.5+X*(t*.5-.15)*i,Z,4.3,1.21,.56,ANTIQUE,3,base=.67)
    return haut



def cadran(o,d,c,p):
    """Gnomon au-dessus d'un portique de montants pleins."""
    v=Z
    for s in (-1,1):
        a=p+X*(4.84*s)
        colonne(o,c,a,.704,8.94,QUARTZ,n=14)
        o.poutre(a+Y*8.76,a+Y*10.79-X*s*4.86,.456,BRONZE,GRAVURE)
        annexe=a+Y*9.54
        o.boule(annexe,(.427,.493,.427),ORIENT,ÉMAIL,12,6)
    a=p+Y*6.79
    for u,b,rayon,ton in [(X,Y,4.23,BRONZE),(X,Y,3.98,OR),(X,Y,2.218,ORIENT),
                         ((X+Y).normalized(),Z,3.65,BRONZE),((X-Y).normalized(),Z,2.877,OR)]:
        anneau(o,a,u,b,rayon,.103,ton,LAITON,48)
    o.boule(a,(.813,.813,.813),"e59040",LAMPE,16,8)
    for i in range(24):
        t=tau*i/24
        u=X*cos(t)+Y*sin(t)
        v=X*sin(t)-Y*cos(t)
        o.poutre(a+u*3.851,a+u*(4.579 if i%3==0 else 4.22),.097,OR,LAITON)
        if i%3==0:
            s=a+u*4.58
            o.face([s-v*.161,s+u*.512,s+v*.161,s-u*.256],OR,LAITON)
            o.poutre(a+u*2.235,a+u*3.981,.044,ORIENT,ÉMAIL)
        if i%6==0:
            disque(o,a+u*3.58+Z*.141,Z,.296,.14,OR,LAITON,16)
            disque(d,a+u*3.58+Z*.223,Z,.224,.056,"4fcfd0",ÉMAIL,12)
        o.poutre(a+u*.74,a+u*(1.84 if i%2 else 1.275),.124,BRONZE,LAITON)


def entree(g,o,d,c):
    # Le dessous du pont, les rampes et les culées bornent le même jour.
    haut=12.6
    voute(o,c,SEUIL,X,13.4,6.42,4.65,10.,haut,ANTIQUE,22,.788)
    for s in (-1,1):
        p=SEUIL+X*9.85*s
        bloc(o,c,p+Y*5.79,(6.3,13.62,10.),ANTIQUE,BLOC,coupe=.0)
        t=p+Z*5.16
        mur(d,None,t,X,5.97,5.924,.42,ANTIQUE,6,.47)
        for h,e,l,f in [(.15,.43,6.21,.94),(5.85,.34,6.21,.73),(6.37,.68,6.32,.933),
                        (11.79,.673,6.19,.56),(12.391,.346,6.3,1.)]:
            assise(o,t+Y*h,(l,e,f),QUARTZ if h in (.15,6.37,12.391) else PIERRE)
        for k in (-1,1):
            q=t+X*k*2.12+Z*.411
            colonne(d,c,q,.479,5.827,PIERRE,n=12,flutes=k<0)
            q+=Y*7.254
            baie(o,q-Z*.489,X,1.34,3.78,QUARTZ,g.r.choice(BAIES),LAMPE,.612)
        flamme(o,t+Z*.629+Y*11.54,X,Z,1.76,8.62,ROUGE,OR,.05)
        lierre(d,t+X*2.25*s+Y*12.35+Z*.596,X,Z,g.r,5.6,2.,VERT_DORE,5)
        for z in [3.67,-3.67]:
            q=SEUIL+X*s*6.145+Z*z
            colonne(d,c,q,.55,6.48,QUARTZ,n=14,flutes=True)
            a=q-X*s*.545+Y*3.3
            d.poutre(a,a-X*s*.744,.112,BRONZE,FER)
            dangler(g,d,a-X*s*.744-Y*.561,Z,7.37,1.828,1.79)
    for s in (-1,1):
        t=SEUIL+Z*(4.985*s)+Y*haut
        assise(o,t-Y*.231,(13.4,.46,.905),QUARTZ)
        if s>0:
            merlons(o,c,t-Z*.355,X,25.88,1.39,.62,ANTIQUE,15,base=.427)
            p=t-Z*.426
        else:
            merlons(o,c,t+Z*.312,X,12.053,1.264,.631,ANTIQUE,7,base=.6)
            cadran(o,d,c,t+Y*.006+Z*.612)
        frise(d,t+Z*.182*s-Y*.698,X*s,Z*s,13.4,.471,OR,"334c64")
    for j in range(17):
        x=(j-8)*1.48
        for i in range(7):
            a=SEUIL+X*x+Y*(haut-.102)+Z*(i-3)*1.41
            d.bloc(a,(1.451,.217,1.393),g.r.choice([PIERRE,PÂLE,"b6a49a","b0a8a2"]),GRÈS)
    for s in [-1,1]:
        a=SEUIL+X*4.952*s+Y*haut+Z*4.704
        assise(o,a+Y*.599,(.887,1.61,.881),PIERRE,BLOC)
        dangler(g,d,a+Y*1.956,X,6.6,1.24,2.05)
    # Une herse rétractée demeure haute au-dessus du sentier.
    for i in range(-9,10):
        x=i*.636
        y=6.42+4.65*sqrt(1.-(x/6.7)**2)
        a=SEUIL+X*x+Z*3.011+Y*(y+.17)
        d.poutre(a,a-Y*1.847,.12,FER_NOIR,FER)
        d.fut(a-Y*1.834,a-Y*2.247,.166,.012,BRONZE,FER,6)
    a=SEUIL+Z*3.011+Y*8.98
    d.poutre(a-X*5.,a+X*5.,.189,FER_NOIR,FER)


def cour(g,o,d,c):
    # Six fenêtres anciennes sur la courtine est et l'aile ouest lacunaire.
    for s in (-1,1):
        p=P+X*23.83*s-Z*5.25
        v=-X*s
        u=Y.cross(v)
        for j in range(6):
            a=p+u*(j-2.5)*6.12
            if (j==1 and s==1) or (j==3 and s==-1): continue
            h=10.76+(j%3)*1.31
            if j in [2,3] and s==-1: h=4.26
            mur(o,c,a,u,6.12,h,3.7,ANTIQUE,0,.5)
            t=a+v*1.85
            for y,e,b in [(.31,.67,1.),(h-.38,.596,.526)]:
                assise(o,t+Y*y,(6.12,e,b),PIERRE,GRÈS,u)
            if h>6.:
                baie(d,t+Y*2.88,u,3.547,6.214,PIERRE,g.r.choice(BAIES),LAMPE,1.36)
                merlons(o,None,t+Y*h-v*.4,u,6.12,1.581,.79,SCHISTE,3,r=g.r,pertes=.22)
                if j%2==0:
                    lierre(d,t+u*1.83+Y*(h-.109)+v*.369,u,v,g.r,4.59,2.62,VERT_DORE)
        # Chemin de traverse au pied des grands contreforts.
        for j in range(7):
            t=p+u*((j-3)*6.12)+v*2.4
            colonne(o,c,t,.621,10.631 if j%3!=0 else 3.28,PIERRE,j%3==0,12)
            if j%3:
                cintre(o,t-u*3.06+Y*7.335,u,v,3.01,2.71,.713,1.14,PIERRE,
                       n=13,claveaux=True,cle=.287)
            if j%2:
                dangler(g,d,t+v*1.11+Y*2.97,u,8.21,1.37,1.69)
    for j in (-1,1):
        p=P+X*18.6*j-Z*32.5
        tour(g,o,d,c,p,16.3,45.68 if j<0 else 26.38,6 if j<0 else 3,j<0,j>0)
        q=p-X*7.5*j+Z*6.47
        colonne(o,c,q,.794,7.46,PIERRE,n=16)
    a=P-Z*32.5
    for s in (-1,1):
        t=a+X*8.83*s
        bloc(o,c,t+Y*3.6,(4.58,8.65,5.),BASALTE,BLOC)
        for y in (.491,4.574,7.779):
            assise(o,t+Y*y,(5.011,.471,5.29),PIERRE)
        q=t+Z*2.94
        flamme(d,q+Y*7.5,X,Z,2.212,5.619,MAUVE,BRONZE)
        dangler(g,d,q+Y*1.393,X,6.66,1.376,1.45)
    voute(o,c,a,X,13.113,4.62,3.2,4.72,9.21,SCHISTE,17,.612)
    bloc(o,None,a+Y*8.6,(19.93,1.216,5.),SCHISTE,BLOC)
    merlons(o,None,a+Y*9.21+Z*2.,X,19.93,1.57,.79,PIERRE,10,r=g.r,pertes=.27)
    for i in range(13):
        t=a+X*(i-6)*1.39
        if g.r.random()<.54:
            lierre(d,t+Y*9.46+Z*2.55,X,Z,g.r,g.r.uniform(1.78,4.51),1.2,VERT_DORE,2)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="bastion"
    o,c=paire(g,cle,"PorteDesHeures")
    d=g.lot(cle,"ProcheBastion")
    for s in (-1,1):
        tour(g,o,d,c,SEUIL+X*20.35*s,15.2,29.3 if s==-1 else 40.1,4 if s<0 else 5,s>0,s<0)
        q=escalier(g,o,d,c,s)
        assert abs(q.y-P.y-12.6)<.001 and abs(q.z-P.z-14.)<.003
    entree(g,o,d,c)
    cour(g,o,d,c)
    g.ajouter(cle,o,d,c)
    g.finir(P,94.)
