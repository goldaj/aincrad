"""Assises et franchissements de quais suivant des profils en mètres.

Le quartier fournit la ligne de rue, la crête d'eau et la gamme des teintes.
Les appuis et les garde-corps se déduisent des mêmes traverses. Une passerelle
peut avoir deux culées obliques et des rives à des distances différentes.
"""
from math import ceil, pi, sin

from fabrique_blender import Y, BLOC, BOIS, GRÈS, FER, LAITON, equerre, melange, disque


def parement(o, a, b, teinte, pierre, fond, rng):
    """Assises, chaperon et ancrages sur un segment orienté vers l'aval."""
    u = (b-a).normalized()
    v = u.cross(Y)
    axes = equerre(u)
    l = (b-a).length
    p = (a+b)*.5
    for z, h, larg, col, mat in ((-.28,.19,.205,fond,GRÈS),(-1.26,.19,.23,fond,BLOC)):
        o.bloc(p+Y*z+v*.025,(l,h,larg),col,mat,axes)
    n = ceil(l/1.49)
    for i in range(n):
        q = a.lerp(b,(i+.5)/n)
        o.bloc(q-Y*.086-v*.045, (l/n-.013,.228,.48),rng.choice(pierre),GRÈS,axes)
        o.bloc(q-Y*.82+v*.016, (l/n-.014,.872,.091),melange(teinte,rng.uniform(.82,1.08)),BLOC,axes)
    o.bloc(a-Y*.97+v*.095,(.359,1.65,.24),pierre[0],BLOC,axes)


def quai(o, c, profils, *, teinte, pierre, fond, rng, passerelle, rive, base=-.48):
    """Chaque profil relie la crête du mur au bord côté ville. Un rappel
    crée les détails selon le site et laisse les débouchés de pont ouverts.
    """
    for (a,x),(b,y) in zip(profils,profils[1:]):
        if (b-a).length<.05 or (x-a).length<.18 or (y-b).length<.18:
            raise ValueError(f"Traverse de quai trop courte en {a}")
        # Retourner les deux profils ensemble sur la rive opposée.
        # La face éclairée reste au-dessus de la chaussée et les murs
        # donnent vers l'extérieur, quel que soit le sens du cours d'eau.
        if (b-a).cross(x-a).dot(Y) < 0:
            a, x, b, y = b, y, a, x
        if (b-a).cross(x-a).dot(Y) <= 0 or (y-b).cross(x-b).dot(Y) <= 0:
            raise ValueError(f"Quai retourné ou croisé en {a}")
        haut = [a,b,y,x]
        bas = [p+Y*(base-p.y) for p in haut]
        c.face(haut)
        for k in (0,2):
            pts = [haut[k+1],haut[k],bas[k],bas[k+1]]
            o.face(pts,fond,BLOC)
            c.face(pts)
        # Joints continus dans le repère du quartier.
        o.face(haut,teinte,GRÈS,uv=[(.398*p.x,.398*p.z) for p in haut],vent=18.)
        v = (x-a).normalized()
        w = (y-b).normalized()
        for d,e,col in ((.33,.092,fond),(.52,.111,pierre[0])):
            o.face([a+v*d+Y*.006,b+w*d+Y*.006,b+w*(d+e)+Y*.006,a+v*(d+e)+Y*.006],col,GRÈS)
        parement(o,a,b,teinte,pierre,fond,rng)
        if not passerelle((a+b)*.5):
            c.face([a-Y*.1,b-Y*.1,b+Y*1.03,a+Y*1.03],fond)
            rive(a,b)


def garde(o,c,a,b,teinte,pierre,metal, *, pas=2.2, hauteur=1.016, barreaux=True):
    """Garde-corps à rampe continue, en plan ou en montée."""
    axe = b-a
    axe.y=0.
    l = axe.length
    if l<.02:
        raise ValueError("Garde-corps de longueur nulle")
    u = axe.normalized()
    v = u.cross(Y)
    n = max(1, round(l/pas))
    h = hauteur
    c.face([a-Y*.08,b-Y*.08,b+Y*h,a+Y*h],pierre)
    for y,ep,t,mat in ((.146,.146,pierre,GRÈS),(h-.12,.049,metal,LAITON),(h,.124,teinte,BOIS)):
        o.poutre(a+Y*y,b+Y*y,ep,t,mat,ep*1.29)
    for i in range(n+1):
        p = a.lerp(b,i/n)
        o.bloc(p+Y*(h*.475),(.148,h,.149),teinte,BOIS,equerre(u))
        disque(o,p+Y*(h+.034),Y,.127,.121,metal,LAITON,8)
        if i<n and barreaux:
            for j in range(1,5):
                q=a.lerp(b,(i+j/5)/n)
                o.fut(q+Y*.19,q+Y*(h-.128),.022,.022,teinte,FER,5)
            q=a.lerp(b,(i+.5)/n)+Y*(h*.52)
            for s in (-1,1):
                for t in (-1,1):
                    o.poutre(q+u*(s*l*.207/n),q+Y*.316*t,.043,metal,LAITON)
            disque(o,q,v,.103,.08,pierre,GRÈS,8)


def franchir(o,c,a,b, *, levee, tablier, pierre, pile, teinte, n=24, bois=False):
    """Deux paires de points décrivent le dessus des culées. La courbure
    longitudinale laisse un passage central au-dessous du tablier.
    """
    if n%2 or n<6:
        raise ValueError("Prévoir un sommet au milieu du tablier")
    def rang(i):
        t=i/n
        f=sin(t*pi)
        q=[p.lerp(r,t)+Y*(levee*f**1.36) for p,r in zip(a,b)]
        return q,[p-Y*(.328+(1.-f)**2*(.22 if bois else 1.57)) for p in q]
    bords=[[],[]]
    (p,q),(r,s)=rang(0)
    for i in range(n+1):
        (u,v),(x,y)=rang(i)
        bords[0].append(u)
        bords[1].append(v)
        if i:
            c.face([p,q,v,u])
            c.face([r,x,y,s])
            o.face([p,q,v,u],melange(tablier,1.+.067*sin(2.49*i)),BOIS if bois else GRÈS)
            o.face([r,x,y,s],pile,BOIS if bois else BLOC)
            for signe,points in ((-1,(p,u,x,r)),(1,(q,v,y,s))):
                o.face(list(points),pierre[i%len(pierre)],BOIS if bois else GRÈS)
                c.face(list(points))
                d=(q-p).normalized()*signe
                h=points[0]+d*.057
                k=points[1]+d*.057
                o.poutre(h-Y*.052,k-Y*.052,.173,teinte,BOIS if bois else GRÈS,.194)
                if i%2==1 or not bois:
                    o.poutre(points[2]+d*.026,points[3]+d*.026,.157,pierre[0],BOIS if bois else GRÈS,.162)
                if bois:
                    o.poutre(points[2]+d*.018,points[0]+d*.018,.14,pile,BOIS)
                if not bois and i%3==0:
                    o.poutre(h-Y*.138,points[3]+d*.057,.091,pierre[0],GRÈS)
            for j in (-1,1):
                h=.5+j*.391
                a0=p.lerp(q,h)
                a1=u.lerp(v,h)
                d=(q-p).normalized()*.078
                o.face([a0+Y*.005,a0+Y*.005+d,a1+Y*.005+d,a1+Y*.005],teinte,GRÈS)
        p,q,r,s=u,v,x,y
    return bords
