"""Galerie noyée. Les portails occupent les deux entailles du plateau.

La rive et le plafond d'une section sont issus du même profil métrique.
Les parois restent jointes même en changeant de banque. Le canal conserve
la cote 1 sur tout son cours, y compris à l'aplomb d'un autre lac.
"""
from rovia_rivages import *
from rovia_amarres import balise
from rovia_goulets import tresse

DEBUT, FIN = 84., 2810.
RACCORDS = (162., 2717.)
BLEUES = ("51e8d9","88faff","5dc9ee","68ebe3","b2fff7")
VIOLETTES = ("ac95fc","f3b2fb","6198e9","9fbcff","9587f8")
DORÉES = ("ffe3ab","ffac72","fcd790","ffa066","ffcf53")
CALCITE = ("71848b","81969b","8a918f","9aabab")
CENDRE = ("505466","685876","677698","545072")
MUR = "abc2ba"
LAIT = "e8d1ae"
LAPIS = "28708a"


def rondeur(x):
    a=max(0.,min(1.,x))
    return a*a*(3.-2.*a)


def poche(d,centre,rayon,coeur=.28):
    return rondeur((rayon-abs(d-centre))/(rayon*(1.-coeur)))


def couleur_locale(d):
    if 884.<d<1360. or 2236.<d<2460.: return VIOLETTES
    if 1350.<d<1752. or d>2530.: return DORÉES
    return BLEUES


def profil(d):
    """Largeur gauche et droite, levée et naissance au-dessus de l'eau."""
    taille=rondeur((min(d-DEBUT,FIN-d)-123.)/76.)
    a=poche(d,416.,155.)
    b=poche(d,695.,121.)
    c=poche(d,1115.,175.)
    e=poche(d,1560.,163.,.4)
    f=poche(d,2055.,146.)
    h=poche(d,2320.,97.)
    w=taille*(1.68+.856*sin(.035*d)+.817*cos(.063*d)+.296*cos(.146*d))
    w+=a*4.+b*7.+c*12.+e*13.8+f*10.+h*10.4
    bas=2.26+taille*(1.33+.92*cos(d*.114)+.62*sin(d*.08)+3.6*(a+c))+5.1*e
    lev=3.47+taille*(1.1+.75*sin(.038*d)+.59*sin(.083*d))
    lev+=5.*a+18.47*b+11.8*c+13.5*e+16.68*f+6.6*h
    return (3.53+w*1.114+25.8*e+6.5*f,3.53+w*.899+6.5*c+9.4*h,lev,bas)


def axe(b,d):
    p=b.position(d)
    v=(b.position(d+9.)-b.position(d-9.)).normalized()
    return p,v,Y.cross(v)


def profil_jeu(b,d):
    p,v,u=axe(b,d)
    wg,wd,h,naiss=profil(d)
    forme=rondeur((min(d-DEBUT,FIN-d)-108.)/48.)
    paroi=[]
    def strate(x,y):
        w=wg if x>0 else wd
        # Le goulet reste libre sur au moins 5,60 m, même aux ressauts.
        s=1. if x>=0. else -1.
        a=.476*sin(d*.087+y*.66*s)+.192*sin(d*.064+y*2.08)+.12*sin(d*.817+7.13*y)
        largeur=x*(w+min(2.45,.196*w)*a*forme)
        haut=y*(1.+min(.135,.56/max(.72,abs(y)))*forme*(sin(x*7.+d*.17)+.36*cos(d*.81+x*15.)))
        paroi.append(p+u*largeur+Y*haut)
    strate(.74,-4.73)
    strate(.96,-1.34)
    strate(1.,.04)
    strate(.984,.49*naiss)
    for i in range(17):
        a=i*pi/16
        strate(cos(a),naiss+h*sin(a))
    strate(-.984,.49*naiss)
    strate(-1.,.04)
    strate(-.96,-1.34)
    strate(-.74,-4.73)
    return paroi


def eclat(o,p,v,largueur,ton,r,n=5):
    """Cristal à prismes. La flèche est décentrée et porte les facettes claires."""
    a=v.normalized()
    u=a.cross(X if abs(a.x)<.86 else Z).normalized()
    w=a.cross(u)
    t=r.uniform(0.,tau)
    rayons=[largueur*r.uniform(.868,1.14) for j in range(n)]
    pointe=p+v+u*largueur*r.uniform(-.532,.426)
    b=p+v*r.uniform(.618,.85)
    e=[(u*cos(t+tau*j/n)+w*sin(t+tau*j/n))*rayons[j] for j in range(n)]
    haut=[b+i*.82+v*r.uniform(-.064,.052) for i in e]
    for j in range(n):
        k=(j+1)%n
        ton0=melange(ton,r.uniform(.36,.88))
        ton1=melange(ton,r.uniform(.79,1.36))
        o.face([p+e[j],p+e[k],haut[k],haut[j]],ton,ÉMAIL,
               tons=[melange(ton0,.19)]*2+[ton0,ton0],vent=[0.,0.,.74,1.])
        o.face([haut[j],haut[k],pointe],ton,ÉMAIL,tons=[ton1,ton0,ton1],vent=[1.,.57,1.73])


def druse(m,p,x,r,taille,tons,nb=7):
    axe=x.normalized()
    u=axe.cross(Z if abs(axe.z)<.87 else X).normalized()
    v=axe.cross(u)
    for j in range(nb):
        a=2.39996*j
        i=u*cos(a)+v*sin(a)
        h=taille*r.uniform(.63,1.128)*(1.-.711*j/nb)
        vers=axe+i*(.07+j*.114)
        eclat(m,p+i*j*.057*taille,vers*h,h*r.uniform(.104,.232),r.choice(tons),r)


def stalactite(o,p,vers,h,w,ton,r,n=6):
    q=p+vers*h
    k=p.lerp(q,r.uniform(.247,.51))+point(r.uniform(-.221,.221)*w,0.,r.uniform(-.238,.238)*w)
    a=w*r.uniform(.281,.696)
    o.fut(p,k,w,a,ton,ROC,n,False,.23)
    o.fut(k,q,a,w*.014,melange(ton,1.143),ROC,n,True,.23)


def peau(o,c,m,e,b,a,z,r,coupes):
    def eau(profil):
        points=[]
        for i,j in [(1,2),(-2,-3)]:
            p,q=profil[i],profil[j]
            f=(1.-p.y)/(q.y-p.y)
            if not 0.<=f<=1.: raise ValueError(f"Vérifier la cote du lit entre {p} et {q}")
            a=p.lerp(q,f)
            points.extend((round(a.x,3),round(a.z,3)))
        coupes.append(points)
    n=ceil((z-a)/2.52)
    haut=profil_jeu(b,a)
    prec=b.position(a)
    eau(haut)
    for j in range(n):
        d=a+(z-a)*(j+1)/n
        s=d-.5*(z-a)/n
        suivant=profil_jeu(b,d)
        eau(suivant)
        ton=r.choice(CENDRE if couleur_locale(d) is VIOLETTES else CALCITE)
        for k in range(len(haut)):
            i=(k+1)%len(haut)
            # Tours du profil vu depuis l'aval. Le dernier côté est le lit.
            contour=[haut[k],suivant[k],suivant[i],haut[i]]
            nuance=.714+.093*sin(k*1.71+s*.068)+.15*r.random()
            if k in (0,1,22,23,24): nuance*=.68
            o.face(contour,melange(ton,nuance),ROC)
            if k<24: c.face(contour)
        # La grille de contact n'est jamais inclinée. Le reflet reste sur le
        # plan commun et encaisse jusqu'aux élargissements des salles.
        p,v,u=axe(b,d)
        p0,v0,u0=axe(b,d-(z-a)/n)
        l1,l2,h,seuil=profil(d)
        i1,i2=profil(d-(z-a)/n)[:2]
        contour=[p0-u0*i2*1.3,p-u*l2*1.3,p+u*l1*1.3,p0+u0*i1*1.3]
        if (p-p0).length>2.54 or (p-prec).length>2.54:
            raise ValueError(f"Rupture sur le canal à {d} m")
        prec=p
        e.face(contour)
        c.face(contour)
        haut=suivant
        if d<219. or d>2592.: continue
        p,v,u=axe(b,s)
        tons=couleur_locale(d)
        for signe,k in [(-1,l2),(1,l1)]:
            if min(d-DEBUT,FIN-d)<99.: continue
            if signe==1 and 1502.<s<1614.: continue
            if r.random()<.57:
                # Calcite en rideau à la base des parois. Le contact ne
                # conserve que les deux plus gros appuis au ras de la coque.
                taille=min(3.43,k*.34)
                f=r.uniform(.547,1.283)
                q=p+u*signe*(k-.32*taille)-Y*1.764
                largeur=taille*r.uniform(.492,1.037)
                cote=r.uniform(1.05,3.28)*f
                relief=q+Y*cote
                o.fut(q,relief,largeur,largeur*.697,r.choice(CALCITE),ROC,7,True,.25)
                c.fut(q,relief,largeur,largeur*.697,"fffaaa",PLEIN,7)
                if r.random()<.424:
                    druse(m,relief-Y*.486,Y-u*signe*.28,r,
                          r.uniform(.338,1.462)*taille*.791,tons,4)
        if r.random()<.683:
            x=r.uniform(-.841,.861)
            toise=l1 if x>0 else l2
            haut0=seuil+h*sqrt(1.-x*x)
            depart=p+u*toise*x+Y*(haut0+1.58)
            longueur=r.uniform(.2,.8)*(haut0-3.57)+1.85
            ton=r.choice(CENDRE if tons is VIOLETTES else CALCITE)
            for k in range(r.randrange(2,7)):
                pointu=depart+v*r.uniform(-.52,.46)+u*r.uniform(-.46,.389)
                l=longueur*(1.-.086*k)
                stalactite(o,pointu,-Y,max(l,1.791),min(.773,.11*l),ton,r)
            if r.random()<.321:
                druse(m,depart-Y*(longueur*.699),-Y,r,.731*min(3.,longueur*.727),tons,4)
        if int(d/12)!=int((2*s-d)/12):
            q=p+u*min(l1-1.6,l2-1.6)*r.uniform(-.96,.97)+Y*r.uniform(1.49,3.326)
            # Filaments phosphorescents disséminés, surtout sous les strates
            # hautes. Toutes les gouttes ont une forme, même en stéréo.
            for j in range(6):
                phase=tau*r.random()
                t=q+v*r.uniform(-3.1,3.7)+u*1.32*cos(phase)+Y*1.18*sin(phase)
                w=r.uniform(.014,.047)
                m.boule(t,(w,w*1.226,w),r.choice(tons),LAMPE,5,3)

def porte(g,b,d,o,c,m,retour=False):
    """Le poisson de pierre du méandre et les deux cornes du lac opposé."""
    r=g.r
    p,v,u=axe(b,d)
    if retour: u,v=-u,-v
    axes=equerre(u)
    couleur="b49c82" if retour else "9fb8ae"
    bande="365665" if retour else "58847f"
    r0=3.402
    a=p+Y*2.166
    # Joues absidiales dans l'axe du passage. La bouche garde ses claveaux
    # de pierre et les deux joints en surplomb sont de largeurs différentes.
    for h,t,l,ton,prof,mat in [(0.,.267,.2,bande,1.43,GRÈS),
                                (.176,.89,.16,couleur,1.111,GRÈS),
                                (.947,.121,.133,OR,1.381,LAITON),
                                (1.064,.36,.158,LAIT,1.161,GRÈS)]:
        cintre(o,a-v*l,u,v,r0+h,3.38+h,t,prof,ton,mat,31,claveaux=t>.33,cle=.124)
    for k in range(19):
        alpha=(k+.5)*pi/19
        t=a-v*.866+(u*cos(alpha)+Y*sin(alpha))*4.004
        disque(o,t,v,.144,.1,bande,ÉMAIL,8)
        disque(o,t-v*.064,v,.074,.042,OR,LAITON,8)
    for s in (-1,1):
        for i in range(3):
            q=p+u*s*(4.671+i*2.494)+v*(i*.398+.91)
            h=[8.94,6.807,5.063][i]
            o.bloc(q+Y*(h*.5-1.281),(2.6,h+2.036,4.234),couleur,BLOC,axes)
            c.bloc(q+Y*(h*.5-1.281),(2.591,h+2.014,4.21),MUR,PLEIN,axes)
            for largeur,y,hauteur,ton in [(2.71,-.28,1.09,bande),(2.859,.418,.283,LAIT),
                                            (2.766,h-.37,.32,bande),(3.,h-.022,.359,couleur)]:
                o.bloc(q+Y*y,(largeur,hauteur,4.519),ton,GRÈS,axes)
            if i==0:
                q0=q-v*2.323
                for l in (-1,1):
                    q1=q0+u*l*.826
                    o.fut(q1+Y*.38,q1+Y*7.826,.252,.183,LAIT,GRÈS,9)
                    for h1 in (.45,.83,6.758,7.352):
                        disque(o,q1+Y*h1,Y,.297,.151,bande,GRÈS,9)
                disque(o,q0+Y*4.838,v,.781,.427,JADE,ÉMAIL,12)
                anneau(o,q0+Y*4.838-v*.182,u,Y,.767,.086,OR,LAITON,18)
                rosace(o,q0+Y*4.838-v*.247,-u,Y,.642,LAIT,nb=8)
                cintre(o,q0+Y*6.113,u,v,.862,1.51,.211,.42,bande,GRÈS)
                for k,rayon in enumerate((.919,.814,.462)):
                    disque(o,q+Y*(h+.17+.283*k),Y,rayon,.281,LAIT,GRÈS,13)
                aiguille=q+Y*(h+.87)
                o.fut(aiguille,aiguille+Y*2.631,.523,.056,bande,CUIVRE,9)
                disque(o,aiguille+Y*.32,Y,.548,.123,OR,LAITON,10)
                o.boule(aiguille+Y*2.617,(.181,.194,.181),OR,LAITON,9,6)
                balise(g,o,c,q0+Y*.526-v*1.551,-v,s*u,bande,3.041)
                # Fût de défense sur une barbacane basse tournée vers l'eau.
                o.taille_douce(q0-v*.99-Y*.166,(2.317,1.379,2.4),bande,GRÈS,axes=axes,coupe=.112)
                c.bloc(q0-v*.99-Y*.166,(2.317,1.379,2.4),bande,PLEIN,axes)
            for k in range(3):
                haut=q+Y*(h+.084)+u*(k-1)*1.03-v*1.626
                touffe(g,haut,r,r.uniform(.659,1.523),fleuri=k==0)
            ramee(g,q+Y*(h+.087)-v*2.288,angle(u),r,6 if retour else 1,1.07,1.32)
        # Extrados végétal. Les blocs sont décalés vers le passage à l'entrée
        # ouest pour que le chenal principal reste navigable au sud.
        for k in range(12):
            q=p+v*(4.8+3.785*k)+u*s*r.uniform(6.89,9.12)
            h=r.uniform(6.371,11.38)
            o.boule(q+Y*2.389,(3.24,h*.647,3.89),r.choice(CALCITE),ROC,9,6,.247)
            coude=q+Y*(2.389+h*.612)
            g.pose("frondes","Canop%d"%r.randrange(7),coude,r.uniform(.0,tau),r.uniform(.725,1.546))
            if k<5:
                tresse(o,coude-v*.748,v,r,r.uniform(2.07,4.73),.938,k%3==0)
        q=p+u*5.559*s-v*3.527
        for k in range(3):
            borne=q+u*.379*s*k-v*k*3.063
            o.fut(borne-Y*1.33,borne+Y*1.93,.164,.147,FONCE,TRONC,10)
            c.fut(borne-Y*.41,borne+Y*1.88,.159,.138,FONCE,PLEIN,9)
            for i in range(3):
                disque(o,borne+Y*(1.47+.053*i),Y,.178,.043,CORDAGE,BOIS,10)
            if k>0: cable(o,borne+Y*1.524,precedent,.48,.037,CORDAGE,12,2)
            precedent=borne+Y*1.524
    b0=p-v*.361+Y*7.989
    o.bloc(b0,(8.379,1.831,2.297),couleur,GRÈS,axes)
    o.bloc(b0+Y*.949,(8.76,.244,2.6),bande,GRÈS,axes)
    # Disque émaillé serti d’un motif d’écaille. Les deux cornes d'une
    # marée basse se voient depuis la mer intérieure de la forteresse.
    centre=b0-v*1.28
    disque(o,centre,v,1.262,.418,bande,ÉMAIL,26)
    anneau(o,centre-v*.227,u,Y,1.22,.094,OR,LAITON,32)
    for s in [-1,1]:
        t=centre-v*.29
        if retour:
            o.courbe([t+Y*.469,t+u*s*.683+Y*.108,t+u*s*.658-Y*.788,t+u*s*.819-Y*.452],
                     [.17,.178,.106,.017],LAIT,GRÈS,8)
        else:
            arc=[t+u*(s*(k/20.-.31))+Y*.408*sin(pi*k/17.)+Y*.024 for k in range(21)]
            o.courbe(arc,.048,OR,LAITON,6)
            o.courbe([t+u*.89*s+Y*.501,t+u*1.642*s+Y*.313,t+u*2.162*s+Y*.061,
                      t+u*3.147*s+Y*.811],[.116,.086,.073,.017],LAIT,GRÈS,9)
        for k in range(5):
            t=b0+u*s*(.9+.68*k)-v*1.23+Y*1.094
            tresse(o,t,v,r,r.uniform(1.047,2.833),.819,k==2)
    druse(m,centre-v*.39,-v,r,.627,VIOLETTES if retour else BLEUES,5)
    for i in range(6):
        d1=d+(-1 if retour else 1)*(1.34+i*6.96)
        a,v1,u1=axe(b,d1)
        cintre(o,a+Y*2.126,u1,v1,3.267,3.402,.429,.579,bande,GRÈS,19,claveaux=True)
        for s in (-1,1):
            t=a+u1*s*3.284
            o.bloc(t+Y*.574,(.451,3.476,.59),bande,GRÈS,equerre(u1))
            for j in (0,1):
                o.bloc(t+Y*(1.768+j*.245),(.672,.184,.782),couleur,GRÈS,equerre(u1))
            druse(m,t+Y*1.32-u1*s*.213,Y-u1*.19*s,r,.516,BLEUES,4)
        g.eclairer(a+Y*2.9,"66e7ff",8.6,1.71)

def bosse(g,o,c,b,z,s,r):
    """Contreforts en gradins. Le faîte se raccorde au plateau au-dessus du boyau."""
    for k in range(25 if s>0 else 37):
        d=z+s*(5.72+5.183*k)
        p,v,u=axe(b,d)
        v,u=v*s,u*s
        h=6.9+.049*5.183*k+1.073*sin(k*.319)
        a=angle(u)
        w=r.uniform(11.6,14.01)
        l=r.uniform(7.139,9.43)
        q=p+Y*(h+1.64)
        o.boule(q,(w*.669,h*.324,l*.743),r.choice(CALCITE),ROC,10,6,.22)
        c.boule(q,(w*.659,min(h*.294,1.81),l*.727),MUR,PLEIN,10,6)
        g.pose("frondes","Canop%d"%r.randrange(7),q+Y*h*.312,a,r.uniform(1.279,2.947))
        for bord in (-1,1):
            t=p+u*5.857*bord
            g.pose("pierres","Falaise%d"%r.randrange(6),t-Y*2.7,a+r.uniform(-.11,.11),
                   (r.uniform(3.478,4.412),h+r.uniform(3.,6.57),l))
            if k%4==0:
                g.pose("fougeres","Vire%d"%r.randrange(4),t+Y*(h+1.86),a,(2.3,1.34,2.18),357)


def trefle(o,m,c,p,u,v,h,r,tons):
    """Colonne de spath, à cannelures creuses et couronne de minéraux."""
    pied=p-Y*1.173
    tete=p+Y*h
    w=r.uniform(.663,1.147)
    a=1.332*w
    ton=r.choice(CALCITE)
    o.fut(pied,tete,w,w*.565,ton,ROC,9,True,.173)
    c.fut(pied,tete,w,w*.748,ton,PLEIN,9)
    for k in range(9):
        x=u*cos(k*tau/9)+v*sin(k*tau/9)
        f=r.uniform(.4,1.5)
        o.courbe([pied+x*a,p+x*.738*w+Y*f,p.lerp(tete,.5)+x*w*.616,tete+x*.977*w],
                 [.556*w,.226*w,.165*w,.419*w],melange(ton,1.+.19*sin(k)),ROC,6)
        if k%3==0:
            druse(m,p+x*w+Y*f*.424,x+Y*.788,r,w,tons,3)
    if h>8.:
        for i in range(8):
            f=r.uniform(.37,.63)
            x=u*cos(i*tau/8)+v*sin(i*tau/8)
            eclat(m,p.lerp(tete,f)+x*.46*w,x*.752+Y*f*1.164,.168,r.choice(tons),r)


def ossuaire(g,b,o,m,c,d,r):
    """Une arcade de calcaire engloutie. La clef et l'enfilade font repère."""
    p,v,u=axe(b,d)
    q=p+Y*(3.13+.477*cos(d*.137))
    w=3.38+.559*cos(d*.147)
    h=4.8+.6*cos(d*.051)
    axes=equerre(u)
    couleur=couleur_locale(d)
    ton="8c938f" if couleur is BLEUES else "96889c"
    for j in range(2):
        cintre(o,q,u,v,w-.087*j,h-.087*j,.728 if j==0 else .222,1.078+.317*j,
               ton if not j else "445276",GRÈS,23,claveaux=j==0,cle=.15 if j==0 else 0.)
    for s in (-1,1):
        a=q+u*(w+.359)*s
        t=a-Y*(q.y-1)
        o.bloc(t+Y*.736,(.93,q.y+.7,1.133),ton,GRÈS,axes)
        c.bloc(t+Y*.736,(.939,q.y+.74,1.132),ton,PLEIN,axes)
        for k in (-1,1):
            o.fut(t+v*.551*k-Y*1.406,a+v*.551*k,.316,.231,LAIT,GRÈS,9)
            druse(m,a+v*.669*k-Y*.43,Y+v*k*.31,r,1.239,couleur,4)
        for i in range(3):
            o.bloc(a-Y*(.257*i),(.989+i*.122,.19,1.49+i*.122),LAIT if i%2 else ton,GRÈS,axes)
    g.eclairer(q-Y*.27,r.choice(couleur),10.232,3.763,.331)


def orgues(g,b,o,m,c,d,r):
    """Géode et aiguilles. Des corolles minérales se répondent sur les rives."""
    p,v,u=axe(b,d)
    tons=couleur_locale(d)
    for s in (-1,1):
        for k in range(7):
            q=p+u*s*(7.04+4.8*r.random())+v*(k-3)*2.22
            h=r.uniform(2.4,8.793)
            o.fut(q-Y*2.11,q+Y*.713,1.42,.938,"64647a",ROC,8,True,.21)
            for j in range(4):
                z=q+u*s*r.uniform(-2.127,3.973)+v*r.uniform(-1.35,1.29)
                druse(m,z-Y*.491,Y-u*s*r.uniform(-.14,.381),r,r.uniform(1.47,3.82),tons,7)
            c.fut(q-Y*1.5,q+Y*.621,1.295,.922,MUR,PLEIN,8)
            eclat(m,q-Y*.24,(Y-u*s*r.uniform(.09,.446))*h,h*.171,r.choice(tons),r,6)
            druse(m,q,Y+u*s*r.uniform(-.271,.739),r,h*.446,tons,r.randrange(6,11))
        g.eclairer(p+u*s*4.52+Y*2.66,r.choice(tons),18.6,8.8,.22)


def fouilles(g,b,o,m,c,d,r):
    """Lattes et arbalétriers rompus d'un passage de carriers abandonné."""
    p,v,u=axe(b,d)
    axes=equerre(u)
    q=p+Y*6.266
    for s in (-1,1):
        t=p+u*3.771*s
        c.fut(t-Y*1.223,t+Y*6.4,.335,.318,MUR,PLEIN,9)
        o.fut(t-Y*1.746,t+Y*7.26,.322,.24,FONCE,TRONC,11)
        o.poutre(t+Y*2.83,t+Y*6.3-u*s*1.76,.231,CHENE,BOIS)
        for h in (.331,5.811,6.356):
            disque(o,t+Y*h,Y,.347,.181,FER_NOIR,FER,12)
        for i in range(5):
            tranche=t+u*s*(.9+i*.61)
            o.bloc(tranche+Y*(6.26+i*.113),( .57,.21,2.674),CHENE,BOIS,axes)
        cable(o,t+Y*6.61,q+Y*1.13,.61,.038)
    o.bloc(q,(13.,.32,.42),CHENE,BOIS,axes)
    for i in (-1,1):
        a=q+u*i*1.83
        cable(o,a+Y*.118,a-Y*1.716,.04,.019)
        lanterne(o,a-Y*1.852,u,1.41)
    g.eclairer(q-Y*1.689,"ffc483",13.8,4.58,.44)

BRUN_RAIL="664a36"
AMBRE_RAIL="ffc46b"


def treuils(g,b,o,m,c,r):
    """Fers du chemin de roulage, passerelle de rive et palan au-dessus du bief."""
    for k in range(6):
        d=2287.+k*12
        p,v,u=axe(b,d)
        q,t,w=axe(b,d+12.)
        h=6.426
        for s in (-1,1):
            # Les liaisons manquantes ne laissent apparaître que deux rails
            # tordus et les extrémités déchirées d'une volée de traverses.
            for x in (4.791,3.98):
                a=p+Y*h+u*x*s
                z=q+Y*h+w*x*s
                if k==3 and s==1:
                    o.courbe([a,a.lerp(z,.23),a.lerp(z,.53)-Y*1.16],
                             [.071,.072,.052],BRUN_RAIL,FER,6)
                    o.poutre(a.lerp(z,.897),z,.111,FONCE,BOIS)
                else:
                    o.poutre(a,z,.133,BRUN_RAIL,FER,.164)
                    o.poutre(a-Y*.124,z-Y*.124,.197,FONCE,BOIS,.219)
            for i in range(17):
                f=i/17.
                a=p.lerp(q,f)+Y*(h-.218)
                axe0=u.lerp(w,f).normalized()
                if k==3 and s==1 and i in range(4,16): continue
                o.bloc(a+axe0*(4.39*s), (2.37,.169,.536),r.choice([CHENE,FONCE,"ad7d60"]),BOIS,equerre(axe0))
            a=p+u*s*5.423+Y*7.167
            z=q+w*s*5.423+Y*7.167
            o.poutre(a-Y*1.09,a+Y*.213,.146,BRUN_RAIL,FER)
            cable(o,a,z,r.uniform(.36,1.37),.042,CORDAGE,n=18)
            if k%2==0:
                x=p+u*s*3.13+Y*.146
                f=q+w*s*3.13+Y*.146
                o.fut(x-Y*1.47,x+Y*1.07,.116,.094,FONCE,TRONC,8)
                for j in range(4):
                    disque(o,x+Y*(.719+j*.058),Y,.146,.039,CORDAGE,BOIS,9)
                cable(o,x+Y*.826,f+Y*.826,.763,.043,CORDAGE,n=23)
                druse(m,x-u*s*.447,Y,r,.74,VIOLETTES,5)
    for d,s in [(2299.,-1.),(2323.,1.),(2347.,-1.)]:
        q,v,u=axe(b,d)
        centre=q+u*s*5.388+Y*4.889
        for a in (.584,.42,.317):
            disque(o,centre,v,a,.274 if a>.56 else .421,OR if a>.46 else BRUN_RAIL,FER,14)
        disque(o,centre,v,.097,.561,AMBRE_RAIL,LAITON,10)
        cable(o,centre+Y*.537,q+Y*6.418,.139,.04,CORDAGE,n=11)
        bas=centre+u*s*.536-Y*2.174
        o.courbe([centre+Y*.551,centre+u*s*.386+Y*.381,
                  centre+u*s*.536,bas],[.053,.052,.054,.053],CORDAGE,BOIS,6)
        o.courbe([bas,bas-Y*.496,bas-u*s*.277-Y*.604,
                  bas-u*s*.459-Y*.381,bas-u*s*.311-Y*.247],[.103,.104,.09,.063,.029],
                 BRUN_RAIL,FER,8)
        m.boule(bas-Y*.181,(.148,.183,.143),AMBRE_RAIL,LAMPE,8,6)
        g.eclairer(bas,"ffd28a",7.388,1.761)


def voute(sortie):
    g=Fabrique("Conduit004","rovia",sortie)
    b=Bief(Relief(sortie),11)
    r=g.r
    limites=[DEBUT,213.,384.,574.,796.,993.,1191.,1371.,1510.,1650.,1884.,1980.,
             2170.,2266.,2427.,2628.,FIN]
    acces=[]
    coupes={}
    for i,(a,z) in enumerate(zip(limites,limites[1:])):
        portail=i in (0,len(limites)-2)
        cle=("pertuis_" if portail else "sous_greve_")+"%02d"%i
        o=g.lot(cle,"VeineMinerale%02d"%i)
        m=g.lot(cle,"Cristaux%02d"%i)
        h=g.lot(cle,"ParementsBief%02d"%i)
        e=g.lot(cle,"CanalVoute%02d"%i)
        c=g.contact(cle,"Bief%02d"%i)
        coupes[cle]=[]
        peau(o,c,m,e,b,a,z,r,coupes[cle])
        if a<2320.<z: treuils(g,b,h,m,c,Random(246593))
        if portail:
            s=1 if i==0 else -1
            entree=DEBUT if s==1 else FIN
            porte(g,b,entree,h,c,m,s<0)
            bosse(g,h,c,b,entree,s,r)
            p,v,u=axe(b,RACCORDS[0 if s==1 else 1])
            acces.append([round(x,6) for x in (p.x,p.z,s*v.x,s*v.z)])
        for k in (323.,350.,372.,394.,416.,438.,460.,482.,504.,1445.,1490.,1630.,1668.,2451.,2501.,2524.,2547.,2570.):
            if a<=k<z: ossuaire(g,b,h,m,c,k,r)
        for k in (1070.,1115.,1178.,1854.,2018.,2086.,2151.):
            if a<=k<z: orgues(g,b,o,m,c,k,r)
        for k in range(2287,2367,12):
            if a<=k<z: fouilles(g,b,h,m,c,k,r)
        for k in range(234,2614,29):
            if not a<=k<z: continue
            if (1500.<k<1620.) or (2014.<k<2100.): continue
            p,v,u=axe(b,k)
            wg,wd,lev,bas=profil(k)
            s=-1 if k%4<2 else 1
            w=wg if s>0 else wd
            tons=couleur_locale(k)
            if w>5.2:
                q=p+u*s*(w*.693)
                trefle(o,m,c,q,u,v,bas+.98*lev,r,tons)
            g.eclairer(p+Y*2.613+u*s*min(5.,w*.47),r.choice(tons),
                       min(25.71,12.76+.74*w),3.29+.35*w,.147)
        if a<695.<z:
            p,v,u=axe(b,695.)
            for k in range(18):
                alpha=k*tau/18.
                if abs(sin(alpha))<.46: continue
                rv=v*cos(alpha)+u*sin(alpha)
                q=p+rv*(9.712+sin(alpha*3))
                l=7.6+3.073*sin(alpha*2.)+2.6*cos(alpha*4.11)
                stalactite(o,q-Y*2.,Y,l,2.185,r.choice(CALCITE),r,8)
                c.fut(q-Y*.329,q+Y*(l-2.),1.81,.442,MUR,PLEIN,8)
                druse(m,q+Y*(l-2.96),Y-rv*.31,r,3.54,BLEUES,12)
                for j in range(5):
                    a=q+rv*r.uniform(-.72,.76)+Y.cross(rv)*r.uniform(-1.38,1.38)
                    eclat(m,a-Y*.847,(Y-rv*r.uniform(.09,.354))*r.uniform(2.4,6.1),r.uniform(.54,1.14),
                          r.choice(BLEUES),r,6)
                druse(m,q-rv*1.272,Y-rv*.314,r,1.975,BLEUES)
            # Puits de cristal. Le ciel de la salle porte un disque
            # luminescent et non une ouverture vers l'autre nappe.
            t=p+Y*20.
            for k in range(3):
                rayon=4.32-1.11*k
                disque(m,t+Y*(.089*k),Y,rayon,.132,"50c6e8",LAMPE,16)
                anneau(h,t-Y*.184,u,v,rayon,.087,OR,LAITON,28)
            for k in range(18):
                rv=v*cos(k*tau/18.)+u*sin(k*tau/18.)
                druse(m,t+rv*4.113-Y*.157,-Y,r,r.uniform(1.34,6.374),BLEUES,5)
            g.eclairer(p+Y*8.74,"9cffff",29.87,18.6)
            g.eclairer(p+Y*16.34,"5deffd",21.17,19.1)
        if a<2055.<z:
            p,v,u=axe(b,2055.)
            g.eclairer(p+Y*7.9,"40b1eb",32.7,30.47,.37)
            g.eclairer(p+Y*15.3+u*7.5,"8af3ec",23.16,30.4)
            for s in (-1,1):
                for i in range(9):
                    q=p+v*(i-4.)*2.327+u*s*(10.183+2.*sin(i))
                    h0=16.78+3.83*sin(i*1.72)
                    stalactite(o,q+Y*22.3,-Y,h0,1.779,r.choice(CALCITE),r,9)
                    druse(m,q+Y*(22.6-h0),-Y,r,1.42,BLEUES,8)
        g.ajouter(cle,o,h,m,e,c)
        print(cle,"·",sum(len(l.faces) for l in [o,h,m,e,c]),"faces",flush=True)
    g.finir((-1560.,2.,1280.),63.,pertuis=acces,coupes=coupes)
