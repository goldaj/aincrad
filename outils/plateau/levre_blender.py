"""Dalhari. Plis de la lèvre, du front gris aux plantes des fissures."""
from __future__ import annotations

from math import cos, sin, tau
import random

from ensembles_blender import limbe, radial, surface_pierre
from maillage import LIMBE, ROC, TRONC, X, Y, Z, melange, rotation


# Ordre ouest-est des bancs vus depuis l'éperon. Ce sont les graines de la
# couronne, indépendantes du classement par secteur. Un petit col au milieu
# ouvre la vue depuis la sente. La crête de gauche remonte vers l'ancienne route.
# (Hauteur relative, pente du lit sur l'axe du banc, écailles, touffes)
PLAINE = {
    528629221: (.87, -.28, 3, 0),
    189209828: (1.19, -.19, 6, 2),
    544763205: (.92, -.31, 4, 4),
    984527956: (.67, .13, 1, 0),
    620359343: (.86, .24, 5, 1),
    395019303: (1.11, .26, 6, 3),
    517100447: (.89, -.34, 3, 0),
}


def versant(r, graine, x, z):
    if graine in PLAINE:
        return PLAINE[graine]
    # Les directions suivent un pli commun sur plusieurs blocs.
    f = sin(.032*x+.017*z)+.61*sin(.093*x-.043*z)
    taille = .973 + .119*f + r.uniform(-.135, .111)
    pente = .208*cos(.028*x-.041*z) + r.uniform(-.133, .118)
    esquilles = r.choice((0, 0, 1, 1, 2, 3))
    return taille, pente, esquilles, int(f>.48 and r.random()<.57)


def feuillet(o,r,p,u,v,L,e,h,ton):
    """Lame de schiste enchâssée dans la roche, avec deux arêtes cassées."""
    base=[]
    haut=[]
    pente=r.uniform(-.43,.49)
    for x,z in ((-1,-.34),(-.58,-1),(.89,-.77),(1,.57),(.36,1),(-.89,.81)):
        q=u*(x*L)+v*(z*e)
        base.append(p+q*.91-Y*(h*.573))
        haut.append(p+q*r.uniform(.68,1.)+Y*(h*(1.+pente*x+r.uniform(-.114,.114)))+u*(.29*h))
    o.face(base,melange(ton,.41),ROC,vent=22.)
    o.face(haut[::-1],melange(ton,1.24),ROC,vent=22.)
    for i,b in enumerate(base):
        k=melange(ton,r.uniform(.79,1.04))
        ombre=melange(k,.49)
        o.face([base[i-1],haut[i-1],haut[i],b],mat=ROC,vent=22.,tons=(ombre,k,k,ombre))


def coussin(o,r,p,rayon):
    """Graminées argentées enracinées en touffes dans une faille du banc."""
    az=r.uniform(0,tau)
    vert=r.choice(("749354","5e873f","4f8053","7a9042"))
    for j in range(13):
        b=radial(az+2.4*j)
        l=b.cross(Y)
        t=rayon*r.uniform(.66,1.08)
        bas=p+b*min(.032,t*.061)
        milieu=bas+t*(Y*.493+b*.272)
        bout=bas+t*(Y*r.uniform(.53,.87)+b*r.uniform(.42,.93))
        cote=l*(t*r.uniform(.058,.136))
        teinte=r.choice(("a1aa61","c1c878","9eb15d","a4c985"))
        limbe(o,[bas,milieu+cote,bout,milieu-cote],vert,
              coeur=milieu+Y*(.071*t),tons=[melange(vert,.36),vert,teinte,vert])
    for j in range(r.randrange(2,6)):
        b=radial(az+j*2.236)
        sommet=p+(Y+b*.392)*(rayon*r.uniform(.94,1.48))
        pointe=sommet+(Y+b*.586)*(.333*rayon)
        o.fut(p,sommet,.017*rayon,.009*rayon,"c1ad5f",LIMBE,4)
        l=b.cross(Y)*(.047*rayon)
        m=sommet.lerp(pointe,.42)
        limbe(o,[sommet,m+l,pointe,m-l],"f6de9e",coeur=m+b*(.032*rayon))



# X et Z dans le repère du jeu, taille, orientation. Les deux petits
# groupes prennent appui sur plusieurs lits superposés.
GENEVRIERS = {
    189209828: ((1879.286,-1750.941,1.99,.256),),
    544763205: ((1893.128,-1738.486,.81,.124), (1893.772,-1737.375,.47,-.11)),
    620359343: ((1932.511,-1743.952,1.36,.827),),
    395019303: ((1936.93,-1735.891,.758,.313), (1943.964,-1737.399,.533,.823)),
}
GENEVRE = ("428369","518365","366c5d","4b8867","607e50","809d5d")


def eventail(o,r,p,u,b,taille,ton,fin):
    """Toupet en éventail. Les nervures suivent l'axe du rameau."""
    m=p+taille*(u*.438+Y*.151)
    pointe=m+taille*(Y*.263+u*.098)
    dessous=m-Y*(taille*.228)
    n=11
    bord=[]
    for j in range(n):
        angle=tau*j/n
        cote=b*(.423*sin(angle))
        avance=u*(.497*cos(angle))
        bosse=Y*(.092*cos(angle)+r.uniform(-.047,.057))
        bord.append(m+taille*((cote+avance)*r.uniform(.738,1.127)+bosse))
    autre=random.Random(r.getrandbits(30))
    for j,droite in enumerate(bord):
        gauche=bord[j-1]
        k=r.uniform(.851,1.38)
        # L'axe b est orienté de sorte que le dessus regarde le ciel.
        o.face([pointe,droite,gauche],mat=LIMBE,vent=(24.028,24.05,24.05),
               tons=(melange(ton,1.49),melange(ton,k),melange(ton,k*.926)))
        o.face([dessous,gauche,droite],melange(ton,.747*k),LIMBE,vent=(24.,24.05,24.05))
        if not fin:
            continue
        branche=(gauche+droite)*.5
        a=branche-m
        c=(droite-gauche)
        racine=branche.lerp(m,.49)
        haut=melange(ton,autre.uniform(1.43,2.25))
        # Des jets inégaux partent d'une même écaille. La pointe claire n'a
        # pas la largeur de la ramille. Laisser quelques creux dans le bord.
        for rep in range(3+int(autre.random()>.74)):
            d=(rep-1)*.269+autre.uniform(-.161,.161)
            bout=branche+a*autre.uniform(.197,.635)+c*d+Y*taille*autre.uniform(.018,.144)
            milieu=racine.lerp(bout,.662)
            cote=c.normalized()*autre.uniform(.022,.061)*taille
            limbe(o,[racine,milieu-cote,bout,milieu+cote],ton,
                  coeur=milieu+Y*(.052*taille),uv=[(0.,0.)]*4,
                  tons=[melange(ton,.662),ton,haut,melange(ton,1.198)],souffle=24.049)
        if autre.random()<.086:
            # Petits cônes bleu ardoise calés contre les ramilles.
            q=branche.lerp(dessous,.19)
            r0=taille*autre.uniform(.019,.033)
            for s in (-1,1):
                o.boule(q+c.normalized()*r0*s-Y*r0*.467,(r0,r0*1.03,r0),
                        "4f7194" if s>0 else "7791ab",LIMBE,5,3)


def genevrier(o,graine,p,e,a,fin,ancrer):
    """Port déjeté, tronc courbé, racines sur la face exposée et bois sec."""
    debut=len(o.uv2)
    r=random.Random(graine)
    u,_,v=rotation(a)
    direction=r.choice((-1,1))
    # Les petits sujets rampent entre les plaquettes. Le tronc le plus haut
    # se relève au vent et laisse le premier coude à découvert.
    poussee=r.uniform(.659,.864) if e<1 else (.917 if e<1.6 else 1.076)
    port=r.uniform(1.,1.24) if e<1 else (.856 if e<1.6 else 1.21)
    ecorce=r.choice(("6f4835","704e44","624839"))
    # Les branches basses des formes rampantes se soulèvent au-dessus des
    # lames, tout en conservant la souche dans la fissure.
    garde=.273 if e<.5 else .127 if e<1. else 0.
    noeuds=[p+e*(port*x*u+z*v*direction+(poussee*y)*Y)+Y*(garde if y>.28 else 0.)
            for x,y,z in
            ((0.,-.18,0.),(-.026,.146,.039),(-.193,.387,.058),
             (-.094,.637,.036),(.282,.817,-.027),(.521,.976,-.019),
             (.698,1.312,.022),(1.173,1.491,.146),(1.452,1.624,.13))]
    o.courbe(noeuds,[e*t for t in (.144,.116,.109,.114,.096,.073,.052,.034,.014)],
             ecorce,TRONC,9 if fin else 5,lisser=True)
    if fin:
        for i in range(8):
            d=radial(i*2.4+a)*e
            points=[noeuds[1]]
            for t in (.12,.21,.33,.51,.725,.851):
                q=ancrer(p+d*t,Y,1.346*e,.086*e if t>.8 else -.021*e)
                if q is None or abs(q.y-points[-1].y)>e*.374:
                    break
                points.append(q)
            if len(points)>1:
                points.append(points[-1]-Y*e*.154)
                o.courbe(points,[e*.103*(.724**i) for i in range(len(points))],ecorce,TRONC,5)
    # Pousse desséchée tournée vers les rafales, fourche en deux rejets pâles.
    fourche=noeuds[2]+(-u*.54+Y*.16+v*.083)*e
    o.courbe([noeuds[2],fourche,fourche+e*(-u*.179+Y*.342)],
             [e*.056,e*.037,e*.008],"b88a5e",TRONC,5)
    o.fut(fourche,fourche+e*(-u*.482+Y*.048),.035*e,.006*e,"c3996e",TRONC,4)
    for i,(no,dx,dz,dy,ampleur) in enumerate((
        (2,.538,-.712,.179,.603),(3,-.293,.54,.161,.717),
        (4,1.317,-.302,.269,.781),(5,.552,.831,.12,.893),
        (6,.715,-.663,.19,.516),(6,-.268,-.24,.249,.728),
        (7,.719,.08,.113,.616),(8,.318,.476,.164,.748)
    )):
        if (e<.65 and no in (3,6)) or (e>1.6 and no==2):
            continue
        q=noeuds[no]
        axe=(u*dx+v*(dz*direction))*r.uniform(.719,1.289)*port
        monte=Y*(dy+r.uniform(-.147,.115))
        courbe=[q,q+e*(axe*.219-Y*.046),q+e*(axe*.793+monte*.571),q+e*(axe+monte)]
        o.courbe(courbe,[e*t for t in (.054,.041,.026,.008)],ecorce,TRONC,5 if fin else 4)
        teinte=r.choice(GENEVRE)
        for j in range(6):
            pied=courbe[-1-j%2]
            b=(radial(j*2.39+i*.37)+.632*u).normalized()
            tete=pied+e*(b*.19+Y*r.uniform(.047,.23))
            o.fut(pied,tete,.018*e,.007*e,ecorce,TRONC,4)
            couleur=melange(teinte,r.uniform(.81,1.172))
            eventail(o,r,tete,b,b.cross(Y),e*ampleur*r.uniform(.664,1.064),couleur,fin)
    # Les fibres ne suivent pas le grain de la pierre voisine.
    for i in range(debut,len(o.uv2)):
        if o.uv2[i][0]==TRONC:
            o.uv2[i]=(TRONC,-24.)


def planter(o,front,fin):
    """Prendre le plus haut des lits, une fois toutes les roches en place."""
    if not front:
        return
    pousser=surface_pierre(o,trianguler=True)
    for graine in front:
        for i,(x,z,e,angle) in enumerate(GENEVRIERS[graine]):
            q=X*(x-o.centre.x)+Y*22.+Z*(z-o.centre.z)
            s=pousser(q,Y,40.,.016)
            if s is None:
                raise ValueError(f"Défaut d'ancrage sur le banc {graine}")
            genevrier(o,graine*4+i,s,e,angle,fin,pousser)


def crete(o,r,graine,p,w,d,h,a,fin,nuances):
    """Conserver les profils de fracture et leurs appuis aux deux portées."""
    debut=len(o.sommets)
    x,_,z=o.centre+p
    u,_,v=rotation(a)
    k=r.choice(nuances)
    taille,pente,ecailles,touffes=versant(r,graine,x,z)
    n=r.randrange(8,12)
    az=r.uniform(0,tau)
    biais=r.uniform(-.139,.139)
    pendage=r.uniform(-.189,.216)
    sillon=r.randrange(n)
    rupture=r.uniform(.48,.71)
    plat=r.uniform(.58,.79)
    pente_aval=r.uniform(.088,.248)
    aretes=[]
    # Une diaclase sur un angle, les autres fractures en retrait. La même
    # abscisse et le même pendage se retrouvent de chaque côté du lit sombre.
    for i in range(n):
        t=az+(i+r.uniform(-.153,.153))*tau/n
        c,s=cos(t),sin(t)
        c=(1 if c>0 else -1)*abs(c)**.774
        s=(1 if s>0 else -1)*abs(s)**.774
        retrait=r.uniform(.482,.75) if i==sillon else r.uniform(.857,1.013)
        veine=rupture+.196*c*pente-.094*s+r.uniform(-.024,.027)
        angle=r.uniform(-.087,.069)+pente*c-pente_aval*s
        angle=max(veine-.849,angle)
        cime=r.uniform(.621,.981)
        tranche=(r.uniform(.742,.946),r.uniform(.734,.893),plat*cime)
        ligne=[]
        for j,(niveau,ampleur) in enumerate((
            (-.07,1.),(veine,tranche[0]),(veine+.021,tranche[0]-.066),
            (veine+.041,tranche[0]+.013),(1.+angle-.081,tranche[1]),(1.+angle,tranche[2])
        )):
            f=ampleur*retrait
            lat=c*f+biais*niveau
            prof=s*f+pendage*niveau
            flanc=u*(w*lat)+v*(d*prof)
            ligne.append(p+flanc+Y*(h*niveau*(taille if j else 1.)))
        aretes.append(ligne)

    if graine in {528629221,189209828,544763205,984527956} or (5150.<x<5365. and -1880.<z< -1760.):
        from eclats_blender import diaclases
        aretes=diaclases(aretes,graine+285,p,2.41,1.176 if x<5000. else 2.13)
        n=len(aretes)

    # La couleur de la tranche et celle du surplomb sont disjointes. Le code
    # 22 désigne le lit commun à toute la corniche, y compris les feuillets.
    pic=p+u*(w*biais)+v*(d*pendage)+Y*(h*taille*r.uniform(1.007,1.094))
    lumiere=((.34,.86),(.65,.402),(.39,.482),(.813,1.),(1.093,1.212))
    for i,ligne in enumerate(aretes):
        avant=aretes[i-1]
        ton=melange(k,r.uniform(.757,1.18))
        for j,(bas,haut) in enumerate(lumiere):
            b,c=melange(ton,bas),melange(ton,haut)
            o.face([avant[j],avant[j+1],ligne[j+1],ligne[j]],mat=ROC,vent=22.,tons=(b,c,c,b))
        o.face([pic,ligne[-1],avant[-1]],melange(ton,1.063),ROC,vent=22.)
        o.face([p-Y*(.07*h),avant[0],ligne[0]],melange(ton,.41),ROC,vent=22.)

    if not (ecailles or (fin and touffes)):
        return
    ancrer=surface_pierre(o,debut)
    direction=1 if pente>0 else -1
    for j in range(ecailles):
        t=(j+.21)/max(1,ecailles)
        dx=w*(biais+direction*(.376-t*.516))
        dz=d*(pendage+r.uniform(-.241,.218))
        q=ancrer(pic+u*(dx-w*biais)+v*(dz-d*pendage),Y,h*1.52,.092)
        if q is None:
            continue
        L=min(w,d)*r.uniform(.086,.184)
        U,_,V=rotation(a-.45+.719*t)
        feuillet(o,r,q,U,V,L,L*r.uniform(.24,.56),L*r.uniform(.31,1.19),k)
    if fin and touffes:
        # Relire le dessus des lames, elles ont pu recouvrir les premières failles.
        pousser=surface_pierre(o,debut)
        g=random.Random(graine+51971)
        for j in range(touffes):
            q=pic+u*(w*g.uniform(-.448,.359))+v*(d*g.uniform(-.417,-.096))
            s=pousser(q,Y,h*1.52,.087)
            if s is not None:
                coussin(o,g,s,g.uniform(.453,1.094))
