"""Cavernes creusées par strates, avec raccords aux galeries réglés par leur axe.

Le contour commun au sol, aux appuis et à la voûte est échantillonné dans le
plan XZ. Chaque porte introduit sa propre corde dans le contour. Le percement
est réservé jusqu'au linteau, y compris dans le maillage de collision.
"""
from math import tau,pi,sqrt,sin,cos,atan2
from random import Random

from fabrique_blender import (
    X,Y,Z,radial,equerre,melange,cintre,GRÈS,PLEIN,ROC,ÉMAIL,
    BLOC,LAMPE,LAITON,CUIVRE,SILEX,
)
from stachion_rues import lumignon


FERRE,CRAIE,VERRE="355366","c7a982","8ee9dc"
OCRE,VIEIL_OR="b36d49","c59255"


def prisme(o,a,b,r,ton,mat=ÉMAIL,n=5):
    """Prisme terminé par des facettes de taille irrégulière."""
    axe=(b-a).normalized()
    u=axe.cross(Z if abs(axe.z)<.87 else X).normalized()
    v=axe.cross(u)
    bague=[]
    for i in range(n):
        t=tau*i/n
        d=u*cos(t)+v*sin(t)
        bague.append((a+d*r*.73,a.lerp(b,.68+.107*cos(2*t))+d*r))
    for j,(p,q) in enumerate(bague):
        k,l=bague[(j+1)%n]
        teinte=melange(ton,.85+.14*sin(j*3.788))
        o.face([p,k,l,q],teinte,mat)
        o.face([q,l,b],ton,mat)
    o.face([f for f,_ in reversed(bague)],ton,mat)


def sas(g,cle,base,bouche,largeur,haut,suffixe):
    """Raccord plat. La languette passe 12 mm sous la galerie voisine."""
    o=g.lot(cle,"Dents"+suffixe+cle[-2:])
    c=g.contact(cle,"Dents"+suffixe+cle[-2:])
    d=g.lot(cle,"ProcheDents"+suffixe+cle[-2:])
    v=(bouche-base).normalized()
    e=(bouche-base).length
    u=Y.cross(v)
    r=largeur*.5
    def a(x,y,z):
        return base+u*x+v*z+Y*y
    for lot in (o,c):
        lot.face([a(-r,0.,0.),a(-r,0.,e),a(r,0.,e),a(r,0.,0.)],"907869",BLOC)
        lot.face([a(-r,-.012,-.056),a(-r,0.,0.),a(r,0.,0.),a(r,-.012,-.056)],FERRE,GRÈS)
        lot.face([a(-r,haut,0.),a(r,haut,0.),a(r,haut,e),a(-r,haut,e)],FERRE,ROC)
        for s in (-1,1):
            lot.face([a(s*r,0.,0.),a(s*r,0.,e),a(s*r,haut,e),a(s*r,haut,0.)],"907268",BLOC)
    o.bloc(a(0.,-.203,e*.5),(largeur+2.,.381,e),FERRE,BLOC,equerre(u))
    o.bloc(a(0.,haut+1.02,e*.5),(largeur+4.,1.966,e),"685759",ROC,equerre(u))
    for s in (-1,1):
        o.bloc(a(s*(r+1.01),haut*.5,e*.5),(1.964,haut+.16,e),FERRE,ROC,equerre(u))
        o.poutre(a(s*r,1.26,.012),a(s*r,1.26,e),.157,OCRE,CUIVRE)
        for i in range(10):
            t=e*(i+.48)/10
            o.bloc(a(s*(r-.04),.41,t),(.179,.823,.096*e),"776963",BLOC,equerre(u))
        for t in (e*.23,e*.73):
            lumignon(d,a(s*(r-.02),2.42,t),v*s,"ffce89")
            if s==1:
                g.eclairer(a(s*2.52,2.38,t),"ffc07e",6.4,1.85)
    for t in (.47,e*.49,e-.22):
        for s in (-1,1):
            q=a(s*r,0.,t)
            o.bloc(q+Y*1.691,(.371,3.396,.438),CRAIE,GRÈS,equerre(u))
            for y in (.16,2.98,3.291):
                o.bloc(q+Y*y,(.536,.113,.564),VIEIL_OR,LAITON,equerre(u))
            b=a(s*(r+.087),0.,t)
            c.bloc(b+Y*1.696,(.545,3.395,.432),FERRE,PLEIN,equerre(u))
        cintre(o,a(0.,3.31,t),u,v,r-.19,1.447,.338,.449,CRAIE,GRÈS,17,claveaux=True,cle=.046)
    for s in (-1,1):
        q=a(s*(r+1.17),-.46,e+.24)
        o.fut(q,q+Y*7.31,1.29,.926,"826765",ROC,8,nuance=.14)
        c.fut(q,q+Y*7.31,1.25,.912,FERRE,PLEIN,8)
        for j in range(5):
            t=q+v*1.13+u*(s*(j-2)*.272)+Y*4.32
            prisme(o,t,t+Y*(1.09+.88*sin(pi*j/4))+v*.36,.159,VERRE,LAMPE)
    g.ajouter(cle,o,d,c)


def chambre(g,cle,origine,rayon,galeries,*,plafond=31.,retombee=19.,
            n=144,graine=916,largeur=7.,haut=5.,suffixe="Goskai"):
    """Galeries = couples (point du raccord extérieur, point voisin vers la ville).

    Utiliser une clef et un suffixe distincts par cavité. Les arcs sont conçus
    pour des galeries de six à neuf mètres, avec au moins cinq mètres de haut.
    Le plan des bouches est normal à l'axe du raccord.
    """
    rng=Random(graine)
    if retombee<haut+7. or plafond<retombee or rayon<largeur*6:
        raise ValueError("Chambre trop petite pour les raccords")
    def angle(q):
        v=q-origine
        return atan2(v.z,v.x)%tau
    cotes=[]
    centres=[]
    for i,(q,vers) in enumerate(galeries):
        f=(vers-q).normalized()
        u=Y.cross(f)
        t=(q-origine).dot(f)
        disc=t*t-(q-origine).length_squared+rayon*rayon
        if disc<=0 or abs(f.y)>.0005 or abs(q.y-origine.y)>.0005:
            raise ValueError("Axe de galerie incorrect")
        e=-t-sqrt(disc)
        if e<3. or abs((q+f*e-origine).normalized().dot(u))>.43:
            raise ValueError("Galerie trop courte ou tangentielle")
        a=q+f*e
        if any(abs((angle(a)-b+pi)%tau-pi)<2.5*largeur/rayon for b in centres):
            raise ValueError("Écarter les galeries adjacentes")
        centres.append(angle(a))
        sas(g,cle+f"_{i:02}",q,a,largeur,haut,suffixe if suffixe!="Goskai" else "")
        cotes.extend((a+u*(s*largeur*.5),i) for s in (-1,1))
    for j in range(n):
        t=tau*j/n
        if all(abs((t-a+pi)%tau-pi)>largeur*1.64/rayon for a in centres):
            cotes.append((origine+radial(t)*rayon,None))
    cotes.sort(key=lambda t:angle(t[0]))
    o=g.lot(cle,"Roche"+suffixe)
    c=g.contact(cle,"Roche"+suffixe)
    rame=g.lot(cle,"Aiguilles"+suffixe)
    # Retombée à quatre assises, puis huit couronnes ondulées vers le faîte.
    crans=(.96,.882,.732,.563,.421,.282,.142,.054)
    toit=origine+Y*plafond
    def profil(q):
        t=angle(q)
        d=radial(t)
        hauteur=retombee+1.16*sin(t*7)+.62*cos(t*25)+rng.uniform(-1.,1.)
        mur=[q,q+Y*haut,q+d*rng.uniform(-2.2,1.91)+Y*(haut+2.01+rng.random()),
             q-d*rng.uniform(1.38,4.27)+Y*(hauteur*.648),q-d*2.3+Y*hauteur]
        for j,part in enumerate(crans):
            h=plafond-(plafond-retombee)*part**2
            h+=.938*sin(t*8+9*part)+.832*cos(t*19+3*part)+rng.uniform(-.72,.59)
            mur.append(origine+d*(part*rayon+rng.uniform(-1.6,1.6))+Y*h)
        return mur+[toit]
    sections=[profil(q) for q,k in cotes]
    strates=("736161","5d5359","594f58","625660","42505b","4d545d","4a4b57","415468")
    for j,(a,b) in enumerate(zip(sections,sections[1:]+sections[:1])):
        k=cotes[j][1]
        est_porte=k is not None and k==cotes[(j+1)%len(cotes)][1]
        for lot in (o,c):
            pts=[origine,b[0],a[0]]
            lot.face(pts,"917d72",ROC,uv=[(v.x/4.86,v.z/4.86) for v in pts])
        for h in range(int(est_porte),len(a)-1):
            # Deux triangles aux mêmes indices dans le rendu et les contacts.
            dessins=[[a[h],b[h],a[h+1]]]
            if h+1<len(a)-1:
                dessins.append([a[h+1],b[h],b[h+1]])
            ton=melange(strates[h%len(strates)],rng.uniform(.884,1.09))
            mat=ROC if h<4 else SILEX
            for pts in dessins:
                for lot in (o,c):
                    lot.face(pts,ton,mat)
            if h>4 and h<11 and (j+3*h)%9==0:
                centre=a[h].lerp(b[h],.38)+Y*.11
                long=rng.uniform(1.6,4.24)
                for z in range(4):
                    ancre=centre+radial(tau*rng.random())*rng.uniform(.25,1.32)+Y*1.94
                    pointe=ancre-Y*(long*(1.-.195*z)+2.4)+radial(z*2.84)*.536
                    prisme(rame,ancre,pointe,.59/(z+.481),VERRE if z==2 else "617783",
                           LAMPE if z==2 else ROC,6)
            if h in (2,6,9,11) and sin(angle(a[0])*11+h*4.91)>.02:
                rame.fut(a[h],b[h],.142,.112,"68bdb9" if h!=2 else "ba8d5c",
                         LAMPE if j%5 else ÉMAIL,5,cap=False)
        if k is None and j%2==0:
            t=angle(a[0])
            q=a[0]+radial(t)*1.12-Y*.65
            r=rng.uniform(2.46,5.63)
            l=rng.uniform(8.13,18.86)
            for lot in (o,c):
                lot.fut(q,q+Y*l,r,r*.747,"886d61",ROC,8,nuance=.15,angle=t)
            for i in range(3):
                accroche=q-radial(t)*(r*.856)+radial(t+pi*.5)*(i-1)*r*.387+Y*(2.76+i*.452)
                prisme(rame,accroche,accroche-radial(t)*1.126+Y*rng.uniform(2.,4.8),
                       .48,VERRE if i==1 else "608c96",LAMPE if i==1 else ÉMAIL,6)
    g.ajouter(cle,o,rame,c)
