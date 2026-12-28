"""Le jardin bas de la place du Départ, en mètres locaux de Blender.

Distinguer ce parterre cultivé des sujets de prairie. Les deux définitions
partagent tiges, inflorescences et emprises, avec un nombre de plis différent.
"""

from math import cos, sin, tau
import random

from maillage import (V, X, Y, Z, rotation, rgb, melange, PLEIN,
                       FRUIT, TERRE, LIMBE, PETALE)

FLEURS = ("Anemone", "Pavot", "Doree")
# Les intervalles entre deux arcs sont laissés aux accès. La bande est fractionnée en
# seize petits arcs dans chacun des douze secteurs du dessin de la place.
PAS = .35 / 16.
# UV2.y des pierres qui bordent les traverses au début et à la fin d'un arc.
DEBUT, FIN = 41., 42.


def teinte(a, b, t):
    return tuple(c + (d-c)*t for c, d in zip(rgb(a), rgb(b)))


def corolle(m, o, axe, r, loge, couleur, nombre, ouverture, phase, pres, ourlet=False):
    """Pavot à quatre pétales gaufrés, anémone en coupe ou rayons de dorée."""
    u = axe.cross(Z if abs(axe.z)<.87 else X).normalized()
    v = axe.cross(u)
    facteur = (.363, .682, .183)[loge]
    coeur = ("39284b", "542638", "bb5a15")[loge]
    poudre = ("efad4b", "eed585", "ffbc22")[loge]
    oeil = o + axe*r*.062
    if not pres:
        # Bord alterné, étamines réunies au-dessus de la coupe.
        rives = []
        for j in range(2*nombre):
            a = phase+tau*j/(2*nombre)
            d = u*cos(a)+v*sin(a)
            rives.append(o+r*(d*(.712 if j%2 else 1.)+axe*(ouverture+.095*sin(j*1.277))))
        for j,b in enumerate(rives):
            m.face([o, b, rives[(j+1)%len(rives)]], couleur, PETALE)
        if ourlet:
            m.fut(o, oeil+axe*.145*r, .247*r, .18*r, coeur, FRUIT, n=4)
        else:
            # De loin seule la petite pointe du cœur reste lisible.
            centre = [o+(u*cos(a)+v*sin(a))*.32*r+axe*ouverture*r*.18
                      for a in (phase,phase+tau/3.,phase-tau/3.)]
            for i, p in enumerate(centre):
                m.face([p,centre[i-1],oeil+axe*.241*r],coeur,FRUIT)
        return
    for j in range(nombre):
        a = phase + tau*j/nombre + .067*sin(j*39.471)
        d = (u*cos(a)+v*sin(a))*r*(1.+.072*sin(phase+j*6.92))
        w = (-u*sin(a)+v*cos(a))*r*facteur
        n = axe*r
        # Le haut du pétale se replie un peu et un bord empiète sur le
        # suivant. L'échancrure est plus prononcée sur le pavot.
        h = ouverture + (.1 if j%2 else -.034) + .093*cos(j*6.75+phase)
        boucle = (
            (0.,0.,0.),(.38,.75,.51*h+.029),(.784,1.,.844*h+.143),
            (.981,.67,h+.098),(.992 if loge!=1 else .882,0.,h-.073),
            (.963,-.61,h-.023),(.717,-1.,h*.773),(.349,-.549,.358*h))
        points = [o+d*a0+w*b+n*c for a0,b,c in boucle]
        uv = [(.5+.5*b,a0) for a0,b,_ in boucle]
        ton = melange(couleur, .966+.13*sin(j+phase))
        base = teinte(("eaf4cb","542335","f0911e")[loge], ton, .182)
        crete = o+.594*d+n*(.383*h-.034)
        for sens in (1, -1):
            # Deux surfaces partagent le bord ondulé. La nervure a une
            # épaisseur et une ombre, même si on se baisse à hauteur des fleurs.
            centre = crete+n*(.038*sens)
            facteur_face = 1. if sens==1 else .803
            tons = [melange(t, facteur_face) for t in
                    (base,melange(ton,.73),ton,melange(ton,1.12),melange(ton,1.21),
                     melange(ton,1.162),melange(ton,.962),melange(ton,.639))]
            milieu = melange(ton,.846*facteur_face)
            for k, point in enumerate(points):
                suivant = (k+sens)%len(points)
                m.face([point,points[suivant],centre],mat=PETALE,uv=[uv[k],uv[suivant],(.5,.53)],
                       tons=[tons[k],tons[suivant],milieu])
    # Disque central, deux étages d'anthères et un bouton de graines.
    m.fut(o-axe*.097*r,oeil+axe*.093*r,.146*r,.282*r,coeur,FRUIT,n=8)
    m.fut(oeil+axe*.094*r,oeil+axe*.229*r,.183*r,.112*r,
          ("523449","9faf58","faa622")[loge],FRUIT,n=6)
    for k in range(8):
        a = phase+k*tau/8.
        d = (u*cos(a)+v*sin(a))*.25*r
        p = oeil+d*.526
        q = oeil+d+axe*r*(.193+.053*sin(a*7.))
        m.fut(p,q,.021*r,.041*r,poudre,FRUIT,n=3,cap=False)
        m.fut(q,q+axe*.042*r,.051*r,.027*r,poudre,FRUIT,n=3,cap=False)


def limbe(m, p, d, w, ton, largeur, pres, penche=.148):
    """Feuille plissée avec pointe retombante et ligne de nervure."""
    w = w*largeur
    q = p+d
    mil = p+d*.53+Y*(penche*d.length)
    a, b = mil+w, mil-w
    if not pres:
        m.face([p,a,q,b],ton,LIMBE)
        return
    # Volume fermé de douze triangles, en partageant les six arêtes du bord.
    bord = [p, a*.512+p*.488+w*.148, a, q, b, b*.53+p*.47-w*.181]
    nuances = (.392,.812,1.013,1.328,.896,.61)
    coords = [(.5,.0),(.9,.248),(1.,.585),(.5,1.),(.0,.57),(.14,.269)]
    for sens in (1,-1):
        nervure = mil+Y*((.153*sens-.127)*largeur)
        for k,r in enumerate(bord):
            j = (k+sens)%6
            m.face([r,bord[j],nervure],mat=LIMBE,
                   uv=[coords[k],coords[j],(.5,.53)],
                   tons=[melange(ton,nuances[k]),melange(ton,nuances[j]),
                         melange(ton,1.064 if sens==1 else .701)])


def bouquet(m, nom, pres):
    """Trois cultures, des fleurs basses, des épanouies et des boutons isolés."""
    loge = FLEURS.index(nom)
    rng = random.Random((739, 4137, 7935)[loge])
    palette = (("ffeacb","ffefe0","f4deef","ebddef","ede7ff"),
               ("e94033","df3440","f47565","f18875","fa553e"),
               ("ffc155","ffd25d","ffbd37","f19933","ffe89e"))[loge]
    feuillage = (("214b2f","88b24b"),("285a44","9abd70"),("406822","b2bd47"))[loge]
    n = (8, 7, 8)[loge]
    for k in range(n):
        u, _, v = rotation(k*2.39996+rng.uniform(-.255,.255))
        e = rng.uniform(.72,1.198)
        h = (.325,.488,.393)[loge]*e
        p = u*(.061+.225*(k/n)**.7)+v*rng.uniform(-.048,.053)
        racine = p - Y*.036
        pied = p+Y*.018
        q = p+Y*h+u*(.043+.059*e)+v*rng.uniform(-.046,.055)
        axe = (Y+u*rng.uniform(.31,1.12)+v*rng.uniform(-.551,.517)).normalized()
        genou = pied.lerp(q,.61)+v*.039-u*.018
        ton = teinte(*feuillage,rng.uniform(.23,.82))
        phase = rng.random()*tau
        bouton = k==n-1 or (k==3 and loge==1)
        if pres:
            m.courbe([racine,pied,genou,q],[.0061,.005,.0033,.0028],ton,PLEIN,4,cap=False)
        else:
            m.fut(racine,q,.007,.0049,ton,PLEIN,3,cap=False)
        # Feuillage à la base, puis deux feuilles sur les nœuds de la hampe.
        for j in range(6):
            w,_,t = rotation(phase+j*2.39996)
            etendue = rng.uniform(.118,.192)*(1.-.058*j)
            haut = rng.uniform(.043,.136)
            couleur = teinte(*feuillage,rng.uniform(.01,.91))
            if not pres and j>2:
                continue
            o = pied if j<4 else pied.lerp(genou,.32+.44*(j-4))
            d = w*etendue+Y*haut
            largeur = (.064,.041,.045)[loge]*(1.-.07*j)
            limbe(m,o,d,t,couleur,largeur,pres)
            if pres and loge==1 and j<4:
                for s in (-1,1):
                    limbe(m,o+d*.347+Y*.024,d*.43+t*s*.052,t,
                          melange(couleur,.894),.025,False)
        if bouton:
            # Boutons de pavot recourbés, calices plus courts pour les autres.
            fin = q+u*.026+Y*(-.049 if loge==1 else .026)
            if pres:
                m.fut(q,fin,.004,.016,ton,n=4)
                m.boule(fin,(.022,.032,.022),melange(ton,1.217),PLEIN,5,3)
            else:
                direction = (fin-q).normalized()
                w = direction.cross(v).normalized()
                ceinture = [fin+.025*(v*cos(a)+w*sin(a)) for a in (0.,tau/3.,-tau/3.)]
                for i, t in enumerate(ceinture):
                    m.face([q,t,ceinture[i-1]],ton,PLEIN)
                    m.face([fin+.034*direction,ceinture[i-1],t],melange(ton,1.217),PLEIN)
            continue
        r = (.063,.084,.057)[loge]*e
        if pres:
            m.fut(q-.02*axe,q,.003,r*.223,"567a32",n=5,cap=False)
        corolle(m,q,axe,r,loge,palette[k%5],(6,4,10)[loge],
                (.365,.572,.244)[loge]+.112*cos(k*2.388),phase,pres)
    # La mousse d'ombre et les feuilles les plus basses relient les tiges.
    for j in range(12 if pres else 3):
        u,_,v=rotation(j*2.4)
        p = u*.061+Y*.012
        limbe(m,p,u*rng.uniform(.127,.263)+Y*rng.uniform(.027,.064),v,
              teinte(*feuillage,rng.uniform(.073,.55)),.057,pres)
    for i, (mat, _) in enumerate(m.uv2):
        if mat == PETALE:
            m.uv2[i] = (PETALE, 1.-7.)


def bord(m, a, b, d, pres, cote):
    """Pierre à onglet en gneiss clair, joint en retrait et lèvres biseautées."""
    largeur = .44 if not cote else .293
    teinte = ("dac39f","decaa7","c7b499","d7baa5","d6c1a8")[d%5]
    sections = ((-.017,-.094), (0.,.062), (.023,.082), (largeur-.021,.082),
                (largeur,.063), (largeur+.008,-.088))
    if not pres:
        sections = ((0.,-.08),(0.,.075),(largeur,.075),(largeur,-.08))
    p = [a(r,h) for r,h in sections]
    q = [b(r,h) for r,h in sections]
    m.face(p[::-1],teinte,vent=cote)
    m.face(q,teinte,vent=cote)
    for k in range(len(p)-1):
        m.face([p[k],q[k],q[k+1],p[k+1]],melange(teinte,1.08 if k==1 else 1.),vent=cote)


def plate_bande(m, pres):
    """Dalle courbe, deux bords continus et deux traverses si une rue la coupe."""
    def point(r,h,a):
        return V((r*cos(a)-141.,h,r*sin(a)))
    # Surface du lit relevée par petites mottes, sans débord en pied de pierre.
    nx, nz = (26,7) if pres else (8,3)
    def lit(i,j,haut=True):
        r = 134.866+12.268*i/nx
        a = PAS*(j/nz-.5)
        v = sin(r*5.2+221.*a)*sin(r*.942-162.*a)
        y = (.061+.0095*v*sin(tau*.5*j/nz)) if haut else -.096
        return point(r,y,a),teinte("475525","95a13e",.44+.259*v)
    for i in range(nx):
        for j in range(nz):
            face = [lit(k,h) for k,h in ((i,j),(i,j+1),(i+1,j+1),(i+1,j))]
            m.face([a for a,_ in face],mat=TERRE,tons=[b for _,b in face])
        for j in (0,nz):
            m.face([lit(i,j,False)[0],lit(i,j)[0],lit(i+1,j)[0],lit(i+1,j,False)[0]],
                   "635432",mat=TERRE)
    # La couleur de chaque pierre se prolonge jusque dans le biseau.
    for r in (134.44,147.12):
        n = 6 if pres else 3
        for j in range(n):
            a = PAS*(j/n-.5)+.000023
            b = PAS*((j+1)/n-.5)-.000023
            bord(m,lambda d,h:point(r+d,h,a),lambda d,h:point(r+d,h,b),j*3,pres,0.)
    # Les traverses ne sortent qu'aux bords libres, communs aux deux portées.
    for cote, s in ((DEBUT,-1.),(FIN,1.)):
        n = 22 if pres else 8
        for i in range(n):
            r1 = 134.88+12.24*i/n+.004
            r2 = 134.88+12.24*(i+1)/n-.004
            bord(m,lambda d,h:point(r1,h,s*(PAS*.5-d/r1)),
                 lambda d,h:point(r2,h,s*(PAS*.5-d/r2)),i+2,pres,cote)
    # Le sol reste lisible par endroits. Le pied de l'ourlet est plus fourni,
    # surtout entre les grosses fleurs et les pierres périphériques.
    rng = random.Random(90165)
    for j in range(129):
        r = rng.uniform(135.12,146.88)
        a = rng.uniform(-.00713,.00713)
        if j<17:
            r = (135.078 if j%2 else 146.914) + .038*sin(j)
            a = -.00726+(j//2)*.00184
        if j>=96:
            # Deux rives de feuillage, décalées vers l'intérieur si une
            # pierre ferme l'arc. La matière lit la nature du bord concerné.
            a = (1. if j%2 else -1.)*.00943
            r = 135.133+11.637*((j-96)//2)/16+rng.random()*.111
        p = point(r,.048,a)
        taille = rng.uniform(.097,.246)
        phase = rng.random()*tau
        ton = teinte(("255345","274625","445321")[j%3],
                     ("7c9951","589244","adab50")[j%3],rng.uniform(.126,.852))
        if not pres and 17<=j<96 and j%2:
            continue
        debut = len(m.uv2)
        for k in range(7 if pres else 3):
            u,_,v = rotation(phase+2.4*k)
            h = (.34+.029*k)*taille
            o = p+u*.012
            limbe(m,o,u*(taille*(.913-.073*k))+Y*h,v,
                  melange(ton,1.+k*.085),taille*(.326-.013*k),pres and j<30)
        if j%4==0:
            # Bouquets de violettes mêlées aux petites feuilles d'ourlet.
            for k in range(2 if pres else 1):
                u,_,v = rotation(phase+k*2.7)
                o = p+u*.053+Y*(.105+taille*.3+.022*k)
                m.fut(p,o,.0029,.002,"719330",PLEIN,3,cap=False)
                axe = (Y+u*.796).normalized()
                corolle(m,o,axe,.028+.007*k,0,("8973bc","ba86c5","e5d6e5")[j%3],
                        5,.41,phase,False,ourlet=pres)
        if j>=96:
            # L'ourlet intérieur passe du côté terre de la traverse.
            for i in range(debut,len(m.uv2)):
                m.uv2[i]=(m.uv2[i][0],1.-(43. if a<0. else 44.))
    if not pres:
        return
    # Fines mottes et litière entre les feuilles, en petits groupes.
    for j in range(87):
        p = point(rng.uniform(135.,147.),.058,rng.uniform(-.0101,.0101))
        for k in range(3):
            u,_,v = rotation(rng.uniform(0.,tau))
            taille = rng.uniform(.021,.067)
            b = p+u*k*.042
            c = b+Y*rng.uniform(.012,.036)
            teinte_sol = ("817337","795c36","a1814b","787634","837049")[(j+k)%5]
            couronne = [b+u*taille,b+v*.551*taille,b-u*taille,b-v*.762*taille]
            for i,d in enumerate(couronne):
                m.face([d,couronne[i-1],c],teinte_sol,PLEIN)
