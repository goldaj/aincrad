"""Travées, passements et couronnements de la ville réemployée.

Les axes u, Y, v forment un trièdre direct. L'extérieur visible est du
côté de v. L'arc de décharge fait corps avec sa voûte, depuis le sol.
"""
from karluin_pierre import *

FERS=("253144","243039","3a3541","424349")
TEINTURES=("923240","bd4d29","2a5263","3a7468","814669","c77537")
CHAUDS=("ffd799","ffba5e","ffeaac","eb9550","e4b580")
VERRES=("92b7b4","6d929c","a2c2bf","90a8bd","d49768","eabd6d")


def baie(o,p,u,largeur,hauteur,col,fenetre,mat=VITRE,relief=0.,n=8):
    """Fenêtre en plein cintre posée sur le nu, avec ombre sous linteau."""
    v=u.cross(Y)
    r=largeur*.5
    ray=min(r,hauteur*.37)
    h=hauteur-ray
    arrivee=p+Y*h
    w=largeur*.079
    ep=.036+relief*.042
    def ouverture(a,b,l,t,m):
        bords=[p-u*a+v*l,p+u*a+v*l]
        bords.extend(arrivee+u*(a*cos(pi*j/n))+Y*(b*sin(pi*j/n))+v*l for j in range(n+1))
        for i in range(1,len(bords)-1):
            o.face([bords[0],bords[i],bords[i+1]],t,m)
    ouverture(r+w,ray+w,ep*.24,col,GRÈS)
    ouverture(r,ray,ep*.52,SOMBRE,FER)
    ouverture(r*.84,ray*.84,ep*.76,fenetre,mat)
    pale(o,p+v*ep+Y*h*.994,u,Y,largeur*.89,w*.69,SOMBRE,FER)
    pale(o,p+v*ep+Y*hauteur*.489,u,Y,w*.74,hauteur*.955,SOMBRE,FER)
    if not relief: return
    cintre(o,arrivee+v*ep,u,v,r,ray,w,ep*2.9,col,GRÈS,n,claveaux=True,cle=w*.36)
    for s in (-1.,1.):
        q=p+u*(r+w*.5)*s+v*ep
        o.bloc(q+Y*(h*.5),(w,h,ep*2.35),col,GRÈS,equerre(u))
        o.bloc(q+Y*h,(w*1.72,w*.63,ep*3.1),melange(col,1.32),GRÈS,equerre(u))
    o.bloc(p+v*ep,(largeur+w*4.4,w,ep*3.45),col,GRÈS,equerre(u))
    if relief<1.1: return
    for j in (1,2):
        pale(o,p+Y*h*j/3+v*ep,u,Y,largeur*.89,w*.38,SOMBRE,FER)
    for j in range(1,6):
        a=pi*j/6.
        q=arrivee+v*ep
        ruban(o,q,q+u*(.87*r*cos(a))+Y*(.87*ray*sin(a)),u*sin(a)-Y*cos(a),
              w*.371,BRONZE,LAITON)


def merlons(o,c,p,u,longueur,haut,ep,ton,nb=0,base=.38,r=None,pertes=0.,couvert=True):
    """Le dernier merlon laisse le joint libre pour le retour en équerre."""
    n=nb or max(2,round(longueur/(haut*1.3)))
    v=u.cross(Y)
    pas=longueur/n
    h=haut*base
    if base:
        o.bloc(p+Y*h*.5,(longueur,h,ep),melange(ton,.93),BLOC,equerre(u))
        if c: c.bloc(p+Y*h*.5,(longueur,h,ep),PIERRE,PLEIN,equerre(u))
        if couvert:
            o.bloc(p+Y*h,(longueur,.084*haut,ep+.107*haut),melange(ton,1.3),GRÈS,equerre(u))
    for j in range(n):
        if r and r.random()<pertes: continue
        hauteur=haut*(r.uniform(.56,1.) if r and r.random()<pertes*2 else 1.)
        s=p+u*((j-(n-1)*.5)*pas)+Y*(h+hauteur)*.5
        a=(pas*.584,hauteur-h,ep)
        o.bloc(s,a,melange(ton,.95+.126*sin(j*4.612)),BLOC,equerre(u))
        if c: c.bloc(s,a,PIERRE,PLEIN,equerre(u))
        if couvert:
            o.bloc(s+Y*(hauteur-h)*.5,(a[0]+.114*haut,.088*haut,ep+.114*haut),ton,GRÈS,equerre(u))


def voute(o,c,p,u,largeur,depart,fleche,e,haut,ton=PIERRE,n=16,bande=.53):
    """Culées à charge de l'appelant. Le passage est libre entre les naissances."""
    v=u.cross(Y)
    r=largeur*.5
    def profil(t):
        return p+u*(r*cos(t))+Y*(depart+fleche*sin(t))
    def haut_de(a):
        return point(a.x,p.y+haut,a.z)
    for i in range(n):
        a,b=[profil(pi*j/n) for j in (i,i+1)]
        x,y=haut_de(a),haut_de(b)
        for objet in (o,c):
            if objet is None: continue
            t=v*(e*.5)
            objet.face([a-t,b-t,b+t,a+t],melange(ton,.76 if i%2 else .81),GRÈS)
            for s in (-1,1):
                f=[a+t*s,x+t*s,y+t*s,b+t*s]
                objet.face(f if s>0 else f[::-1],ton,BLOC)
    for objet in (o,c):
        if objet is not None: pale(objet,p+Y*haut,u,-v,largeur,e,ton,GRÈS)
    if not bande: return
    for s in (-1,1):
        a=p+Y*depart+v*s*(e*.5+.039)
        cintre(o,a,u,v,r-.054,fleche-.072,bande,.24,melange(ton,1.41),GRÈS,n+(n%2==0),
               claveaux=True,cle=bande*.28)
        cintre(o,a-v*s*.033,u,v,r+bande,fleche+bande,bande*.21,.201,melange(ton,.74),GRÈS,n)


def flamme(o,p,u,v,largeur,h,couleur,fil=OR,entailles=0.):
    """Étendard suspendu par deux anneaux. Retombée irrégulière et liséré tissé."""
    if not 0.<=entailles<.877:
        raise ValueError("La déchirure est une fraction de la hauteur de toile")
    n,m=10,7
    a=p-u*(largeur*.626)
    b=p+u*(largeur*.626)
    o.poutre(a,b,.071,BRONZE,LAITON)
    for s in [-1,1]:
        t=p+u*largeur*.434*s
        anneau(o,t-Y*.054,v,Y,.083,.012,OR,LAITON,10)
        o.boule(p+u*largeur*.65*s,(.067,.067,.067),OR,LAITON,7,4)
    def ligne(x,y):
        bord=abs(2*x-1.)
        hauteur=h*(1.-bord*.123-entailles*(.5+.5*cos(31.73*x+1.1)))
        ventre=largeur*(.044+.061*y)*sin(x*15.3+.89*y)+.12*y
        return p+u*((x-.5)*largeur+.107*y*y)+v*ventre-Y*(.097+y*hauteur)
    for i in range(n):
        for j in range(m):
            a,b,c,d=i/n,(i+1)/n,j/m,(j+1)/m
            points=[ligne(a,c),ligne(a,d),ligne(b,d),ligne(b,c)]
            o.face(points,fil if i in (0,n-1) or j in (0,m-1) else couleur,ÉTOFFE)
            if i in (2,3,4) and j in (1,2):
                k=i-2
                if k%2!=j%2: continue
                q=sum(points,0.*X)*.25+v*.025
                o.face([q-Y*h*.051,q+u*.049*largeur,q+Y*h*.051,q-u*.049*largeur],fil,GRAVURE)
    for j in range(1,10,2):
        q=ligne(j*.1,1.)
        o.poutre(q,q-Y*.153,.029,fil,ÉTOFFE)


def lierre(o,p,u,v,r,longueur,largeur,vert=MOUSSES,brins=4):
    """Lianes principales, bouquets de petites feuilles et retombée latérale."""
    for k in range(brins):
        a=(k+.5)/brins-.5
        q=p+u*(a*largeur)+v*.072+Y*r.uniform(-.041,.051)
        h=r.uniform(.48,1.)*longueur*(1.-abs(a)*.59)
        ronce(o,q,u,v,h,r,.018,vert)
        m=max(3,round(h/.337))
        for j in range(m):
            t=j/m
            w=min(largeur/brins,.692)*(1.-.646*t)
            s=q-Y*(h*t)+v*r.uniform(.039,.145)
            for b in (-1,1):
                if j%2==k%2 and b==1: continue
                d=u*w*b*r.uniform(.24,.71)+v*.154-Y*r.uniform(.064,.207)
                feuille(o,s,d,(u*.32+Y*b*.66)*min(.265,w*.526),r.choice(vert),14.)


def coupole(o,p,r,h,ton,n=16,m=6,bois=BRONZE,mat=CUIVRE):
    """Calotte nervurée montée sur un tore. L'axe est vertical."""
    def q(i,j):
        a,b=tau*i/n,pi*.5*j/m
        return p+Y*(h*sin(b))+radial(a)*cos(b)*r
    for j in range(m):
        for i in range(n):
            col=melange(ton,.84+.166*cos(2.37*i+1.331*j))
            a=q(i,j)
            b=q(i,j+1)
            c=q(i+1,j+1)
            d=q(i+1,j)
            o.face([a,b,d] if j==m-1 else [a,b,c,d],col,mat)
            if bois and i%2==0: o.poutre(a,b,r*.021,bois,LAITON)
    couronne(o,p,r*1.06,.094*r,bois or ton,LAITON,n)
    t=p+Y*h
    couronne(o,t,.152*r,.083*r,BRONZE,LAITON,10)
    o.fut(t,t+Y*.5*r,r*.08,r*.009,OR,LAITON,9)
    o.boule(t+Y*.386*r,(r*.068,r*.084,r*.068),OR,LAITON,10,4)


def rambarde(o,c,p,u,l,h=1.09,r=.068,bois=BRONZE,mat=LAITON,pierre=PÂLE):
    """Garde-corps à barreaux et lisses. Ne pas le superposer à une porte."""
    n=max(1,round(l/1.82))
    a=p-u*(l*.5)
    b=p+u*(l*.5)
    for k in range(n+1):
        q=a+u*(l*k/n)
        o.bloc(q+Y*(h*.5),(.145,h,.145),pierre,GRÈS,equerre(u))
        assise(o,q+Y*h,(.212,.139,.212),bois,mat,u,.024)
    for k in range(n):
        for j in range(1,7):
            q=a+u*(l*(k+j/7)/n)
            o.poutre(q+Y*.196,q+Y*(h-.08),r*.472,bois,mat)
        q=a+u*(l*(k+.5)/n)+Y*(h*.54)
        anneau(o,q,u,Y,min(l/n*.17,h*.241),r*.22,bois,mat,12)
    for y,ep in [(h,r),(.21,r*.79)]:
        o.poutre(a+Y*y,b+Y*y,ep,bois,mat,ep*1.32)
    if c: c.bloc(p+Y*h*.5,(l,h,.145),PIERRE,PLEIN,equerre(u))
