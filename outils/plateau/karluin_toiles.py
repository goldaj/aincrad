"""Toiles et cuir des échoppes de Karluin, franges, cordages et étals.

Une même pièce de toile suit deux arcs guidés par les bâtons de tente.
Les fixations, les contrevents et les motifs suivent les ourlets, y compris
après variation de la portée. Deux ouvertures restent libres en vis-à-vis.
"""
from karluin_loggias import *

TENTES="tissus"
COUTURES="franges"
MARCHANDISES="etalages"
OUTILS="boutiques"
SOIE_CLAIRE=("ecd7a8","f4dfbb","edc79b","f7e7bf","e9c498")
SOIERIES=("ad3930","225777","ca7132","276453","973448","364c73","a52f2d","387075","854c38","a96329")
CUIR_BRUN="6e4030"
CUIR_CLAIR="ab6e40"
OSIER="a9703d"
COUPE_BASSE="764639"


def piece(o,a,b,c,d,ton,mat=ÉTOFFE):
    o.face([a,b,c,d],ton,mat)
    o.face([d,c,b,a],melange(ton,.841),mat)


def cordage(o,p,u,e=1.,ton=PISTIL):
    v=u.cross(Y)
    for i in range(-1,2):
        anneau(o,p+Y*i*.034*e,u,v,.116*e,.019*e,ton,BLOC,8)


def chapiteau(o,d,p,k,w,h,z,n=12):
    ton=SOIERIES[k]
    chant=SOIE_CLAIRE[k%5]
    cuir=k in (2,5,8,9)
    m=7
    a0=pi/n
    def sommet(i,j,s):
        u=(radial(tau*i/n-a0)*(1.-s)+radial(tau*i/n+a0)*s)
        t=j/m
        creux=sin(pi*t)
        r=w*(.041+.959*t)-.158*creux
        b=h+z*(1.-t)**1.39-.194*creux
        b-=.136*t*(sin(pi*s)**2)*(.61+creux)
        b+=.094*sin(tau*s*2.)*creux
        return p+u*r+Y*b
    for i in range(n):
        col=ton if i%2==0 else chant
        if cuir and i%2==1: col=melange(CUIR_CLAIR,.941+.172*sin(i*1.526))
        for t in range(4):
            s1,s2=t/4.,(t+1)/4.
            for j in range(m):
                a,b,c,f=sommet(i,j,s1),sommet(i,j,s2),sommet(i,j+1,s2),sommet(i,j+1,s1)
                teinte=col if j not in (0,m-2) else (chant if i%2==0 else ton)
                piece(o,a,b,c,f,teinte)
        # Laize inclinée entre les deux baleines. Une ganse masque la couture.
        d.courbe([sommet(i,j,.0) for j in range(m+1)],.024,CUIR_BRUN if cuir else PISTIL,BLOC,6)
        o.poutre(sommet(i,m,.0)-Y*.081,sommet(i,m,1.)-Y*.081,.083,NOYER,BOIS)
        for t in range(8):
            f0,f1=t/8.,(t+1)/8.
            a,b=sommet(i,m,f0),sommet(i,m,f1)
            y1=.173+.254*sin(pi*f0)
            y2=.173+.254*sin(pi*f1)
            piece(o,a,b,b-Y*y2,a-Y*y1,melange(col,.886))
            d.poutre(a-Y*y1,b-Y*y2,.031,OR_PALE,ÉMAIL)
        t=sommet(i,m,.5)-Y*.46
        d.fut(t,t-Y*.132,.018,.062,BOUTON,LAITON,7)
        if i%3==1:
            a=sommet(i,m,.0)+Y*.078
            o.boule(a,(.087,.108,.087),BOUTON,LAITON,8,4)
            d.poutre(a,a-Y*.411,.033,BRONZE,LAITON)
        if i%2==0:
            t=p+Y*(h+z)-radial(tau*i/n)*.011
            o.poutre(t,sommet(i,4,.0)-Y*.139,.083,MARRON,BOIS)
            o.poutre(sommet(i,4,.0)-Y*.139,sommet(i,m,.0)-Y*.117,.091,ACAJOU,BOIS)
    a=p+Y*(h+z)
    disque(o,a,Y,.209,.211,BRONZE,LAITON,12)
    disque(o,a+Y*.399,Y,.054,1.141,NOYER,BOIS,9)
    o.boule(a+Y*.989,(.104,.126,.104),REFLET,LAITON,10,6)
    u=radial(.217+k*.683)
    v=u.cross(Y)
    if not cuir:
        a+=Y*.874
        for i in range(10):
            def bout(j):
                t=j*.1
                return a+u*1.454*t+v*.176*sin(5.72*t)+Y*.112*sin(t*4.76)
            piece(o,bout(i),bout(i+1),bout(i+1)-Y*.561*(1.-(i+1)*.083),bout(i)-Y*.561*(1.-i*.083),ton)


def tente(g,k):
    n="Toile%d"%k
    o=motif(g,TENTES,n)
    d=motif(g,COUTURES,"Bride%d"%k)
    c=g.contact(TENTES,n)
    r=Random(550627+k)
    w=3.644
    h=3.278+.527*(k%2)
    z=1.614+.626*(k%3)
    p=ZERO
    ton=SOIERIES[k]
    chant=SOIE_CLAIRE[k%5]
    chapiteau(o,d,p,k,w,h,z)
    q=p+Y*(h-.211)
    for s in (-1,1):
        for j in (-1,1):
            t=p+(X*s+Z*j)*w*(.70710678)
            disque(o,t+Y*h*.5,Y,.091,h+.029,NOYER,BOIS,11)
            disque(c,t+Y*h*.5,Y,.156,h+.036,PIERRE,PLEIN,10)
            disque(o,t+Y*.298,Y,.181,.613,BRONZE,LAITON,9)
            for y in (.672,h-1.071,h-.433): cordage(d,t+Y*y,X)
            o.poutre(t+Y*(h-.911),t+Y*(h-.206)-X*s*.746,.093,NOYER,BOIS)
            t+=Y*h
            a=t-X*s*.473-Y*.391
            disque(d,a-Y*.126,Y,.037,.39,BRONZE,LAITON)
            lanterne(d,a-Y*.51,X,.876,r.choice(AMBRE))
        u=X*s
        o.poutre(q-X*2.613+Z*s*2.576,q+X*2.613+Z*s*2.576,.151,NOYER,BOIS)
        b=p+X*2.574*s
        o.poutre(b-Z*2.621+Y*(h-.208),b+Z*2.621+Y*(h-.208),.123,NOYER,BOIS)
        if k%3==0:
            for j in (-1,1):
                rideau(o,d,b+Z*j*2.532,X*j,s,k,h-.207,ton)
        if k%3!=1:
            # Mur de toile sur les côtés, sol ouvert d'une rue à l'autre.
            def tombant(i,j):
                a=i/24.
                t=j/6.
                x=.037*sin(15.*pi*a+t*.34)+.079*sin(pi*t)
                y=.058+(h-.227)*t+.059*cos(21.*a)*(1.-t)**2
                return b+Z*s*(a-.5)*5.166+u*x+Y*y
            for i in range(24):
                for j in range(6):
                    col=ton if j not in (1,5) else chant
                    col=melange(col,.79+.161*sin(i*4.17))
                    piece(o,tombant(i,j),tombant(i+1,j),tombant(i+1,j+1),tombant(i,j+1),col)
            c.bloc(b+Y*h*.5,(.113,h,5.067),PIERRE)
            for j in range(3):
                t=b+Z*s*(j-1)*1.541+Y*1.749
                rosace(d,t+u*.167,-Z*s,Y,.466,PISTIL,ÉMAIL,k%4+6,BRONZE)
        else:
            for j in (-1,1):
                t=b+Z*j*2.551-u*.129+Y*(h-.339)
                flamme(o,t,Z*s,-u,.811,h-.573,ton,chant,.183)
    for s in (-1,1):
        t=p+X*s*2.59+Y*(h-.297)
        o.poutre(t,q+Y*z,.091,CHENE,BOIS)
    o.poutre(q,q+Y*z,.164,VERNIS,BOIS)
    lanterne(o,q-Y*.173,X,1.367,AMBRE[k%5])
    tapis(o,d,p+Y*.023,X,4.981,5.242,ton,EMAILS[(k+3)%7])
    g.ajouter(TENTES,o,c)
    g.ajouter(COUTURES,d)


def instrument(d,p,u,r,j):
    v=u.cross(Y)
    q=p+Y*.018
    # Cornets de navigation, rouleaux, cristaux et poids de marchand.
    ton=r.choice(EMAILS)
    if j%4==0:
        q+=Y*.227
        for i in range(3):
            rayon=.051+.033*i
            t=q+u*(i-1)*.178
            disque(d,t,u,rayon,.211,BRONZE if i!=1 else ton,LAITON,13)
            disque(d,t+u*.098,u,rayon+.012,.039,REFLET,LAITON,13)
            disque(d,t+u*.123,u,rayon,.021,CIEL,ÉMAIL,13)
        for s in (-1,1):
            d.poutre(q+u*s*.181,q+u*s*.181-Y*.227,.073,CHENE,BOIS)
        d.bloc(q-Y*.201,(.589,.083,.234),MARRON,BOIS,equerre(u))
    elif j%4==1:
        for i in range(4):
            t=q+u*(i-1.5)*.136+Y*.038
            disque(d,t,v,.064,.576,PAPIER,BLOC,11)
            for s in (-1,1): disque(d,t+v*s*.136,v,.068,.037,ton,ÉMAIL,9)
    elif j%4==2:
        t=q+Y*.071
        disque(d,t,Y,.191,.147,CHOCOLAT,BOIS,12)
        disque(d,t+Y*.077,Y,.216,.031,BOUTON,LAITON,14)
        pampille(d,t+Y*.271,.39,.151,6)
    else:
        t=q+Y*.106
        disque(d,t,Y,.168,.227,FER_BRUNI,FER,10)
        disque(d,t+Y*.117,Y,.18,.061,BOUTON,LAITON,11)
        anneau(d,t+Y*.184,u,Y,.071,.023,BRONZE,LAITON,12)


def coupe_fruits(d,p,u,r,k):
    v=u.cross(Y)
    ton=r.choice((POMME,BEURRE,"c43e29","e4a241","724158","b13038","43602f","e9ba53"))
    q=p+Y*.091
    d.bloc(q,(.696,.162,.683),MARRON,BOIS,equerre(u))
    for j in (-1,1):
        for a,b in [(u,v),(v,-u)]:
            d.bloc(q+b*j*.336+Y*.046,(.706,.187,.041),OSIER,BOIS,equerre(a))
    for j in range(9):
        a,b=divmod(j,3)
        t=q+u*(a-1)*.189+v*(b-1)*.196+Y*r.uniform(.09,.15)
        d.boule(t,(.099,.097,.097),melange(ton,r.uniform(.812,1.176)),ÉMAIL,7,5)
        d.poutre(t+Y*.076,t+Y*.127+u*.019,.012,MARRON,BOIS)
    for j in range(3):
        t=q+Y*.266+radial(j*tau/3.)*.147
        d.boule(t,(.101,.103,.101),ton,ÉMAIL,7,4)


def bonneterie(d,p,u,r,k):
    v=u.cross(Y)
    for i in range(3+k%2):
        teinte=r.choice(EMAILS)
        t=p+Y*(.063+i*.109)
        assise(d,t,(.664,.111,.561),teinte,ÉTOFFE,u,.041)
        d.bloc(t+u*.184,(.044,.117,.569),PISTIL,ÉTOFFE,equerre(u))
    for j in range(2):
        t=p+v*.419+u*(j-.5)*.249+Y*.092
        disque(d,t,Y,.081,.224,r.choice(EMAILS),ÉTOFFE,10)
        disque(d,t,Y,.036,.274,BUI,BOIS,10)


def orfevrerie(d,p,u,r,k):
    v=u.cross(Y)
    q=p+Y*.044
    assise(d,q,(.748,.093,.821),VERNIS,BOIS,u,.031)
    d.bloc(q+Y*.048,(.677,.013,.73),VEUVE,BLOC,equerre(u))
    for i in (-1,0,1):
        e=r.choice(QUARTZ_CLAIR if i%2 else TEINTES)
        for j in (-1,0,1):
            t=q+u*i*.207+v*j*.204+Y*.077
            anneau(d,t,u,v,.076,.013,BRONZE,LAITON,16)
            d.boule(t+v*.068+Y*.021,(.043,.038,.044),e,ÉMAIL,9,5)


def atelier(o,d,c,r,k):
    t=repas(o,d,c,ZERO,X,4.163,1.112,r,.879,PANNEAUX[k%6])
    col=EMAILS[k%7]
    o.bloc(t,(4.211,.023,.694),col,ÉTOFFE)
    for j in (-1,1):
        t0=t+X*2.091*j
        o.bloc(t0-Y*.287,(.049,.621,.697),col,ÉTOFFE)
        frise(d,t0-Y*.519+X*.043*j,-Z*j,X*j,.688,.073,REFLET,DAMAS,6)
    t+=Y*.016
    for i in range(5):
        a=t+X*(i-2)*.807
        if k==0: coupe_fruits(d,a,X,r,i)
        elif k==1: bonneterie(d,a,X,r,i)
        elif k==2:
            for j in range(3):
                q=a+radial(j*tau/3.)*.218
                pot(d,q,r.uniform(.111,.177),r.uniform(.165,.354),r.choice(POTERIE),True,11)
        elif k==3:
            if i%2: pommes(d,a,r)
            else:
                plat(d,a,.289,ORGANDI,OR,17)
                une_tarte(d,a+Y*.017,r,.241,r.choice(MÛRES))
        elif k==4:
            for s in (-1,1): instrument(d,a+Z*.249*s,X,r,i+2*s)
        elif k==5:
            if i==1 or i==3: ouvert(d,a+Y*.018,X,r)
            else:
                for j in range(4):
                    q=a+Y*(.047+j*.087)
                    d.bloc(q,(.462,.092,.627),r.choice(CUIRS),BLOC,equerre(radial(r.uniform(-.234,.263))))
        elif k==6:
            for j in (-1,0,1):
                pot(d,a+X*j*.192,.091,.163,r.choice(POTERIE),True,9)
                gerbe(d,a+X*j*.192+Y*.139,r,.481+.273*cos(j),True,NIDS,9)
        elif k==7: orfevrerie(d,a,X,r,i)
        elif k==8:
            for j in range(4): bouteille(d,a+radial(j*pi*.5-.681)*.254,r,r.uniform(.783,1.171))
        else:
            plat(d,a,.279,ORGANDI,BRONZE)
            brioches(d,a+Y*.023,r,7)
    for i in (-1,1):
        a=t+X*i*1.942-Z*.452
        bougie(d,a,1.368,PARCHEMIN)
        t0=X*i*1.211+Y*.357
        caisse(d,t0-Y*.341,(.671,.518,.694),X,False,OSIER)
    c.bloc(point(.0,.422,.0),(4.113,.867,1.047),PIERRE)


def etalage(g,k):
    r=Random(550211+k)
    n="Etal%d"%k
    o=motif(g,MARCHANDISES,n)
    d=motif(g,OUTILS,"Metier%d"%k)
    c=g.contact(MARCHANDISES,n)
    atelier(o,d,c,r,k)
    g.ajouter(MARCHANDISES,o,c)
    g.ajouter(OUTILS,d)


def poser_etal(g,p,u,k,e=1.):
    a=atan2(u.z,u.x)
    g.pose(MARCHANDISES,"Etal%d"%k,p,a,e,273)
    g.pose(OUTILS,"Metier%d"%k,p,a,e,81)


def installer(g,p,u,k,e=1.,a=None,b=None):
    v=u.cross(Y)
    angle=atan2(u.z,u.x)
    g.pose(TENTES,"Toile%d"%k,p,angle,e)
    g.pose(COUTURES,"Bride%d"%k,p,angle,e,166)
    if a is not None: poser_etal(g,p-u*1.768*e+Y*.032,-v,a,e)
    if b is not None: poser_etal(g,p+u*1.768*e+Y*.032,v,b,e)
    g.eclairer(p+Y*e*(2.821+.527*(k%2)),AMBRE[k%5],5.997*e,2.371,.048)


def foire():
    # Deux tentes en quinconce dans chaque pli de la place. Le quartier
    # sud-est garde un dégagement vers la volée de la fête.
    for k in range(4):
        u=radial(k*pi*.5)
        v=u.cross(Y)
        p=FOYER+u*17.115+v*22.279
        yield p,-u,k,1.117,(4,2,6,9)[k],(0,8,7,3)[k]
        if k:
            t=FOYER+u*23.117+v*13.868
            yield t,v,k+3,.953,(1,0,5)[k-1],(2,3,7)[k-1]


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    for k in range(10):
        tente(g,k)
        etalage(g,k)
    for p,u,k,e,a,b in foire(): installer(g,p,u,k,e,a,b)
    g.finir(ZERO,8.,appuis=[TENTES,MARCHANDISES])
