"""Voûtes continues entre la première rue, la chapelle et le puits.

Le contact du sol suit le même biseau que les parements. Les cinq changements
de section les plus courts sont des joints, pas des seuils. Les deux passages
de chapelle, les dix ouvertures latérales et l'escalier ont leurs propres lots.
"""
from karluin_sculpture import *
from karluin_tunnel import CAVEAUX, profil, caveau

JOINT="5c6476"
SEL_BLEU="91b2bc"
MURAILLE=("626577","757280","686676","645c68","65637a","697381","776f77",
          "635766","65677b","675d62","545d76","77696d","54616b","766c7a","696679")
NIVEAUX=(2,32,46,57,69,87,104,121,135,152,170,187,209,238,261,274,288,305,317,332,349,362,388)


def lire(racine):
    f=Path(racine)/"jeu/monde/karluin.json"
    return json.loads(f.read_text(encoding="utf-8"))["galerie_005"]


def equerres(points):
    v=[(b-a-Y*(b.y-a.y)).normalized() for a,b in zip(points,points[1:])]
    # Le palier sud et les seuils de la chapelle sont droits. Sur les coudes,
    # la bissectrice porte exactement le coin de chacun des deux murs.
    u=[Y.cross(t) for t in v]
    t=[u[0]]
    for a,b in zip(u,u[1:]):
        bis=(a+b).normalized()
        t.append(bis/bis.dot(b))
    t.append(u[-1])
    return u,v,t


def contour(p,u,w,h,f,n=12):
    return [p-u*w]+[p-u*(w*cos(pi*j/n))+Y*(h+f*sin(pi*j/n)) for j in range(n+1)]+[p+u*w]


def surface(o,c,coords,col,mat=GRÈS):
    if mat==BLOC and len(coords)==4:
        # L'appareil s'allonge horizontalement, même si le premier bord
        # du quadrilatère d'un mur est la verticale du joint de voûte.
        a=coords[0]
        uv=[(hypot(p.x-a.x,p.z-a.z)/2.12,-(p.y-a.y)/1.44) for p in coords]
        o.face(coords,col,mat,uv)
    else:
        o.face(coords,col,mat)
    if c: c.face(coords,PIERRE,PLEIN)


def volutes(o,c,base,vers,w=1.86,h=3.,f=1.42,n=12):
    """Le fond plein entre arc et ouverture évite un jour au-dessus du seuil."""
    u=Y.cross(vers)
    t=contour(base,u,w,h,f,n)[1:-1]
    for j in range(n):
        a,b=t[j:j+2]
        x=a+Y*(base.y+h+f+.16-a.y)
        z=b+Y*(base.y+h+f+.16-b.y)
        surface(o,c,[a,b,z,x],JOINT,BLOC)


def rubans(o,c,p,q,ta,tb,wa,wb,i):
    # Chaque bord est raccordé au point réellement atteint au joint suivant.
    # Les frises et coutures métalliques sont décalées de quelques millimètres.
    def cote(a,b,w,t,ecart=0.):
        return a+b*w*t+Y*ecart
    def bande(u,v,col,mat,haut,sol=None):
        coins=[cote(p,ta,wa,u,haut),cote(q,tb,wb,u,haut),
               cote(q,tb,wb,v,haut),cote(p,ta,wa,v,haut)]
        surface(o,sol,coins,col,mat)
    if p.y==q.y:
        bande(-1.,1.,melange(JOINT,1.08+i%5*.039),GRÈS,0.,c)
        for s in (-1,1):
            a=s*min(.812,.31+1.12/wa)
            b=a+s*.092
            bande(min(a,b),max(a,b),"7c7986" if i%7 else "958471",BLOC,.008)
            b=a+s*.021
            bande(min(a,b),max(a,b),"bd9c69" if i%5 else "9fb1bf",GRAVURE,.012)
        if i%3==0:
            # Dalle transversale entre les deux bandes.
            k=.051
            a=p.lerp(q,.49)
            t=(ta*wa).lerp(tb*wb,.49)*.716
            e=(q-p).normalized()*k
            a+=Y*.011
            o.face([a-t-e,a-t+e,a+t+e,a+t-e],PIERRE,GRÈS)
    else:
        # Pas de cassure physique sur la contremarche des niveaux II et III.
        bande(-1.,1.,PIERRE,GRÈS,-.191)
        c.face([p-ta*wa,q-tb*wb,q+tb*wb,p+ta*wa],PIERRE,PLEIN)
        nb=round(abs(q.y-p.y)/.172)
        for j in range(nb):
            a,b=j/nb,(j+1)/nb
            x=p.lerp(q,a)
            z=p.lerp(q,b)
            f=(ta*wa).lerp(tb*wb,a)
            g=(ta*wa).lerp(tb*wb,b)
            rel=Y*(x.y-z.y)
            l=[x-f,z-g+rel,z+g+rel,x+f]
            o.face(l,PIERRE if j%4 else PÂLE,GRÈS)
            o.face([z-g,z+g,z+g+rel,z-g+rel],JOINT,BLOC)
            o.poutre(z-g+rel,z+g+rel,.037,POUSSIERE,GRÈS,.027)
        for s in (-1,1):
            a=p+ta*s*(wa-.149)
            b=q+tb*s*(wb-.149)
            o.poutre(a,b,.227,JOINT,BLOC,.289)
            o.poutre(a+Y*.898,b+Y*.898,.071,BRONZE,GRAVURE,.074)
            for k in range(9):
                t=a.lerp(b,k/8)
                if premier_montant(o,t,'galerie'):
                    o.poutre(t,t+Y*.91,.061,SOMBRE,FER)


def troncon(g,o,c,p,q,t,u,v,i):
    wa,ha,fa=profil(i)
    wb,hb,fb=profil(i+1)
    ta,tb=t[i:i+2]
    A=contour(p,ta,wa,ha,fa)
    B=contour(q,tb,wb,hb,fb)
    base=MURAILLE[(i//13)%len(MURAILLE)]
    # Angles de raccord partagés, y compris au sommet des reins.
    s=CAVEAUX[i][0] if i in CAVEAUX else 0
    for j in range(len(A)-1):
        a,b=A[j:j+2]
        e,f=B[j:j+2]
        mur=j in (0,len(A)-2)
        mat=BLOC if mur else GRÈS if i<49 or i>280 else ROC
        ton=melange(base,.923+.06*cos(3.21*j+i*.718))
        if (j==0 and s==-1) or (j==len(A)-2 and s==1):
            # L'axe du passage secondaire demeure normal au segment, pas au
            # biseau, même dans les salles dont la portée varie beaucoup.
            centre=(p+q)*.5+u[i]*wa*s
            l=centre-v[i]*1.377
            r=centre+v[i]*1.377
            h=Y*ha
            if s==-1:
                bords=([a,b,l+h,l],[r,r+h,f,e])
            else:
                bords=([a,b,l,l+h],[r+h,r,f,e])
            for arrete in bords: surface(o,c,arrete,ton,mat)
            if ha>2.42:
                z=Y*2.42
                coins=[l+z,l+h,r+h,r+z]
                surface(o,c,coins if s<0 else coins[::-1],ton,mat)
            continue
        surface(o,c,[a,b,f,e],ton,mat)
    rubans(o,c,p,q,ta,tb,wa,wb,i)
    # Socles continus légèrement en saillie. Une porte interrompt les deux
    # cours de pierre, qui ne se prolongent jamais à travers son seuil.
    for signe in (-1,1):
        if signe==s: continue
        a=p+ta*(signe*(wa-.017))
        b=q+tb*(signe*(wb-.017))
        for y,w,h,col in [(.177,.214,.357,JOINT),(.382,.249,.073,PIERRE)]:
            o.poutre(a+Y*y,b+Y*y,w,col,GRÈS,h)
        o.poutre(a+Y*(ha-.162),b+Y*(hb-.162),.197,JOINT,GRÈS,.286)
        o.poutre(a+Y*ha,b+Y*hb,.238,PIERRE,GRÈS,.081)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    points=[point(*p) for p in lire(racine)]
    u,v,t=equerres(points)
    for k,(a,b) in enumerate(zip(NIVEAUX,NIVEAUX[1:])):
        cle="galerie%02d"%k
        o,c=paire(g,cle,"Souterrain%02d"%k)
        for i in range(a,b):
            if i in (32,33): continue
            troncon(g,o,c,points[i],points[i+1],t,u,v,i)
        g.ajouter(cle,o,c)
    g.finir(points[3],21.,enterrés=list(g.limites))
