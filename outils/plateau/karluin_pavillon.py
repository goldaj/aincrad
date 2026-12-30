"""Le seuil du 005. Le front de la porte et l'arrachement d'une coupole.

Le pavillon est une composition de l'atelier. Le regard entre les deux
fûts tronqués vise le quartier bas, à gauche du vieux château.
"""
from karluin_pierre import *

F=point(.7245,0.,-.68927).normalized()
U=F.cross(Y)
P=point(-180.,58.,4510.)
R=8.15
H=7.15


def forteresse(o,p,u,v):
    """Petit donjon en relief dans le médaillon de la porte."""
    disque(o,p,v,1.37,.095,BLEU_NUIT,ÉMAIL,40)
    for r,e,t in [(1.37,.072,BRONZE),(1.281,.019,OR),(1.137,.034,OR)]:
        anneau(o,p+v*.061,u,Y,r,e,t,LAITON,38)
    for i in range(24):
        a=tau*i/24
        q=p+v*.061+(u*cos(a)+Y*sin(a))*1.209
        disque(o,q,v,.038,.034,OR,LAITON,7)
    for i in (-1,1):
        a=p+u*i*.36-Y*.38+v*.085
        o.bloc(a,(.6,.37,.09),BRONZE,GRAVURE,equerre(u))
        for j in range(4):
            q=a+u*(j-1.5)*.167+Y*.206
            o.bloc(q,(.092,.119,.122),OR,LAITON,equerre(u))
        for j in range(3):
            q=a+u*(j-1)*.142+v*.061
            o.bloc(q,(.045,.141,.04),BLEU_NUIT,FER,equerre(u))
    for j in (-1,0,1):
        h=.84 if j else 1.312
        r=.148 if j else .23
        a=p+u*j*.686-Y*.605+v*(.142 if j else .173)
        o.bloc(a+Y*h*.5,(r*1.84,h,r*.73),CALCAIRE,GRAVURE,equerre(u))
        for y in (.072,h-.126,h):
            o.bloc(a+Y*y,(r*2.15,.066,r*.875),OR,LAITON,equerre(u))
        for t in range(3):
            o.bloc(a+Y*(h+.056)+u*(t-1)*r*.77,(r*.56,.116,r*.875),OR,LAITON,equerre(u))
        o.bloc(a+Y*(h-.303)+v*r*.41,(.066,.222,.037),BLEU_NUIT,FER,equerre(u))
        if not j:
            o.bloc(a+Y*.144+v*r*.415,(.218,.29,.066),BLEU,ÉMAIL,equerre(u))
            disque(o,a+Y*.285+v*r*.415,v,.109,.066,BLEU,ÉMAIL,14)
    for s in (-1,1):
        q=p+v*.126-Y*.666
        o.courbe([q,q+u*s*.33-Y*.082,q+u*s*.59-Y*.041,q+u*s*.78],
                 [.036,.071,.061,.013],OR,LAITON,7)


def seuil(g,o,c,p):
    q=p-F*4.8
    for s in (-1,1):
        a=q+U*(s*3.06)
        mur(o,c,a,U,1.46,6.45,1.73,SCHISTE,10,.4,g.r)
        assise(o,a+Y*6.46,(1.89,.36,2.1),PÂLE,GRÈS,U,.083)
        for t in (-1,1):
            colonne(o,None,a+F*(t*.827),.374,5.04,PIERRE,n=12,flutes=True)
            a1=a+Y*2.92+F*(1.402*t)
            o.poutre(a1-F*.366*t,a1+F*.227*t,.104,BRONZE,LAITON)
            o.poutre(a1+F*.21*t,a1+F*.21*t-Y*.468,.029,OR,LAITON)
            dangler(g,o,a1+F*.21*t-Y*.623,U,5.86,1.15,1.35)
    cintre(o,q+Y*4.075,U,F,2.28,1.6,.785,1.472,PÂLE,GRÈS,23,claveaux=True,cle=.15)
    cintre(o,q+Y*4.075,U,F,2.23,1.55,.074,1.5,OR,LAITON,31)
    for side in (-1,1):
        u=U*side
        v=F*side
        for i in range(16):
            x=(i-7.5)*.295
            h=4.081+1.605*(max(.0,1.-(x/2.366)**2)**.5)
            o.bloc(q+u*x+v*.159+Y*h*.5,(.291,h,.316),melange("635360",.92+.135*sin(i*8.112)),BOIS,equerre(u))
            for y in (.29,1.071,4.163):
                disque(o,q+u*x+v*.371+Y*y,v,.047,.046,OR,LAITON,7)
        for y in (.29,1.071,4.163):
            o.bloc(q+Y*y+v*.329,(4.67,.152,.073),FER_NOIR,FER,equerre(u))
        for s in (-1,1):
            o.bloc(q+u*s*2.236+Y*2.044+v*.337,(.211,4.089,.091),BRONZE,LAITON,equerre(u))
            t=q+u*s*.39+Y*1.317+v*.414
            disque(o,t,v,.122,.115,BRONZE,LAITON,12)
            anneau(o,t+v*.078-Y*.127,u,Y,.144,.024,OR,LAITON,16)
        forteresse(o,q+Y*2.982+v*.401,u,v)
        frise(o,q+Y*6.573+v*.953,u,v,6.36,.293,OR,BLEU,20)
    c.bloc(q+Y*2.39,(4.761,5.14,.875),PIERRE,PLEIN,equerre(U))
    bloc(o,c,q+Y*6.595,(7.7,.688,1.882),SCHISTE,BLOC,U)
    assise(o,q+Y*6.996,(8.012,.253,2.12),CALCAIRE,GRÈS,U)
    for j in range(7):
        a=q+U*(.7*j-2.098)+F*1.004+Y*7.024
        ronce(o,a,U,F,g.r.uniform(.23,1.24),g.r)


def mosaique(o,p,u,v,r1,r2,hauteur,tons,nb):
    # Le soleil est entrecoupé d'incrustations de lapis dans les joints.
    for j in range(nb):
        a=tau*j/nb
        b=tau*(j+1)/nb
        x=u*cos(a)+v*sin(a)
        y=u*cos(b)+v*sin(b)
        centre=p+Y*hauteur
        o.face([centre+x*r1,centre+y*r1,centre+y*r2,centre+x*r2],tons[j%len(tons)],ÉMAIL)


def sol(o,p,r):
    couronne(o,p-Y*.099,10.43,.234,SCHISTE,BLOC,64)
    for i in range(7):
        a=1.48*i+.044
        b=a+1.462
        nb=(i+1)*8
        decal=.5 if i%2 else .0
        for j in range(nb):
            x,y=[radial(tau*(k+decal)/nb) for k in (j,j+1)]
            pt=p+Y*(.022+r.random()*.006)
            col=melange(r.choice([PIERRE,"9794a5","a29d9e","938f93"]),r.uniform(.88,1.05))
            o.face([pt+x*a,pt+y*a,pt+y*b,pt+x*b],col,GRÈS)
    mosaique(o,p,X,Z,1.73,2.07,.031,[BLEU,BRONZE,VERT,OR],64)
    mosaique(o,p,X,Z,2.08,2.133,.031,[PÂLE],64)
    mosaique(o,p,X,Z,5.98,6.23,.031,[PÂLE,BLEU,VERT,BLEU],128)
    mosaique(o,p,X,Z,6.25,6.31,.031,[BRONZE],128)
    for i in range(12):
        a=i*tau/12
        u=radial(a)
        v=u.cross(Y)
        t=p+Y*.034
        for s in (-1,1):
            o.face([t,t+u*.785+v*s*.326,t+u*(1.723 if not i%2 else 1.277)],OR if s==1 else BRONZE,ÉMAIL)
    couronne(o,p+Y*.035,.35,.023,BLEU,ÉMAIL,24)
    couronne(o,p+Y*.049,.239,.014,OR,LAITON,12)


def dome(g,o,c,p):
    # La rue dévie de six degrés par rapport au regard vers Karluin.
    # Écarter les deux plinthes pour garder le milieu de la voie au pas.
    angles=[tau*(i+.5)/12+(.119 if i==0 else -.119 if i==11 else 0.) for i in range(12)]
    directions=[U*sin(a)+F*cos(a) for a in angles]
    hauteurs=[1.93,4.66,H,H,H,H,H,H,H,H,2.67,1.16]
    for i,(v,h) in enumerate(zip(directions,hauteurs)):
        q=p+v*R
        colonne(o,c,q,.65,h,PIERRE,h!=H,16,h==H)
        if i in (0,1,10,11):
            for j in range(4):
                branche=radial(j*1.57+i*2.12)
                t=q+branche*.562+Y*(h-.327)
                ronce(o,t,branche.cross(Y),branche,.39+g.r.random()*.68,g.r,.017)
        if i==11: break
        v1=directions[i+1]
        l=(v-v1).length*R
        u=(v1-v).normalized()
        w=(v+v1).normalized()
        debut,fin=.0,pi
        if hauteurs[i+1]<H: fin=.84
        if h<H: debut=pi-.87
        if fin<debut: continue
        a=p+(v+v1)*(.5*R)+Y*H
        cintre(o,a,u,w,l*.5-.51,1.92,.556,1.075,PÂLE,GRÈS,17,debut,fin,True,.078)
        cintre(o,a,u,w,l*.5-.54,1.89,.072,1.153,BRONZE,LAITON,17,debut,fin)
        if h<H or hauteurs[i+1]<H: continue
        lin=a+Y*2.592
        assise(o,lin,(l+.374,.418,1.08),PIERRE,GRÈS,u)
        frise(o,lin-w*.551,u,-w,l-.31,.346)
        if i in (3,6,8):
            for k in range(7):
                t=lin+u*g.r.uniform(-1.7,1.7)-w*.612+Y*.226
                ronce(o,t,u,-w,g.r.uniform(.49,3.54),g.r,.03)
        # Nervures interrompues à des hauteurs différentes de la coupole.
        def voute(d,b,r=R):
            return p+d*(r*cos(b))+Y*(H+2.768+6.85*sin(b))
        fin=[.61,.91,1.281,1.566,1.553,1.284,.67][i-2]
        bouts=[voute(v,fin*j/19) for j in range(20)]
        o.courbe(bouts,.293,CALCAIRE,GRÈS,10)
        o.courbe([a-v*.2-Y*.213 for a in bouts],.051,OR,LAITON,8)
        m=int(16*fin)
        for j in range(m):
            t,b=j/16,(j+1)/16
            x,y=voute(v,t),voute(v1,t)
            z,k=voute(v,b),voute(v1,b)
            o.face([x,y,k,z],SCHISTE if j%2 else ARDOISE_BLEUE,ARDOISE)
            o.face([x+Y*.14,z+Y*.14,k+Y*.14,y+Y*.14],FUMEE,GRÈS)
            if j%4==0:
                o.poutre(x,y,.129,BRONZE,LAITON)
            if j==m-1:
                o.face([z,k,k+Y*.14,z+Y*.14],CALCAIRE,GRÈS)
        if i==8: o.courbe([voute(v1,.037*j) for j in range(19)],.278,CALCAIRE,GRÈS,10)
        if i%2==0:
            s=a+Y*1.84
            o.poutre(s,s-Y*.948,.034,BRONZE,FER)
            dangler(g,o,s-Y*1.262,u,6.8,1.3,1.36)


def abords(g,o,c,p):
    r=g.r
    for i in range(61):
        a=r.uniform(-2.54,2.54)
        d=r.uniform(9.86,18.48)
        u=U*sin(a)+F*cos(a)
        q=p+u*d
        if abs(q.x-p.x)<3 or abs(q.z-p.z)<2: continue
        if abs(sin(a))*d<4: continue
        t=r.uniform(.15,1.4)
        w=r.uniform(.5,1.2)
        q.y+=t*.163
        moellon(o,q,w*t,.669*t,1.13*t,radial(a*5),r.choice([PIERRE,SCHISTE,PÂLE]),.091,i)
        if t>.7: c.bloc(q,(w*t,.669*t,1.13*t),PIERRE,PLEIN,rotation(a*5))
        for j in range(3):
            s=q+radial(j*1.6)*.52*t
            s.y=p.y+.021
            feuille(o,s,radial(j*4.5)*.23+Y*r.uniform(.09,.31),radial(j*4.5+1.57)*.054,r.choice(MOUSSES))
    for s in [-1,1]:
        a=p+U*s*6.82+F*14.75
        for k in range(3):
            q=a+F*k*1.31
            mur(o,c,q,U,1.19,1.55-k*.29,1.26,SCHISTE,3,.32,r)
        t=a+Y*1.606
        assise(o,t,(1.38,.175,1.39),PÂLE,GRÈS,U)
        dangler(g,o,t+Y*.432,U,6.,1.4,1.62)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="pavillon"
    o,c=paire(g,cle,"PavillonDesDouze")
    sol(o,P,g.r)
    dome(g,o,c,P)
    seuil(g,o,c,P)
    abords(g,o,c,P)
    g.ajouter(cle,o,c)
    g.finir(P,22.)
