"""Formes végétales des terres sèches, à poser pied au sol.

Conserver le même transform pour le corps, les aréoles et les fruits.
Les rouges sont un supplément facultatif. Seuls les troncs et les raquettes
hautes portent une collision. Aucune prise au vent sur les côtes charnues.
"""
from math import cos, sin, tau, pi
from random import Random

from fabrique_blender import (
    Y,radial, feuille, corolle, melange, TRONC, PLEIN, FRUIT, BOIS,
)

BANQUE = "aralo_terres_seches"
PALETTE = ("296447","52805a","487660","658244","92954e")
PORTEES = {"Cierge":(376,44,21), "Raquette":(193,36), "Aloes":(119,49),
           "Joubarbe":(71,), "Palmier":(0,164), "Tresse":(94,)}


def composantes(nom):
    prefixe=nom.rstrip("0123456789")
    autres={"Cierge":("Epines","Perles"),"Raquette":("Areoles",),
            "Palmier":("Palmes",),"Aloes":("Lance",)}
    return [(mot+nom,d) for mot,d in zip(("",*autres.get(prefixe,())),PORTEES[prefixe],strict=True)]


def planter(g,nom,q,angle=0.,e=1.,fruits=False):
    for modele,portee in composantes(nom):
        if not modele.startswith("Perles") or fruits:
            g.pose(BANQUE,modele,q,angle,e,portee)


def segment(o,epines,fruits,profil,direction,teinte,r,nb):
    """Côtes longitudinales sur les coudes. Aréoles au sommet des côtes."""
    precedent=None
    autre=direction.cross(Y)
    for i,(p,rayon) in enumerate(profil):
        t=(profil[min(i+1,len(profil)-1)][0]-profil[max(0,i-1)][0]).normalized()
        u=t.cross(autre).normalized()
        anneau=[]
        for j in range(2*nb):
            a=pi*j/nb
            axe=u*cos(a)+autre*sin(a)
            q=p+axe*rayon*(.83 if j%2 else 1.)
            anneau.append(q)
            if j%2 or i==0 or i>=len(profil)-1:
                continue
            l=r.uniform(.063,.099) if nb==9 else r.uniform(.04,.077)
            epines.fut(q-axe*.008,q+axe*.013,.025,.014,"edc892",PLEIN,5)
            for k in (-1,1):
                epines.fut(q+axe*.01,q+(axe+t*k*.41).normalized()*l,.008,.001,"e7d09f",PLEIN,4,cap=False)
            if nb==9 and i%2==1 and j%4==0:
                fruits.boule(q+axe*.018+t*.017,(.01,.01,.01),"bc2227",FRUIT,7,4)
        if precedent:
            for j in range(2*nb):
                k=(j+1)%(2*nb)
                o.face([precedent[j],anneau[j],anneau[k],precedent[k]],
                       melange(teinte,(.86 if j%2 else 1.07)*(.87+.22*i/len(profil))),PLEIN)
        precedent=anneau
    o.face(anneau,teinte,PLEIN)


def cierge(o,d,f,c,k):
    r=Random(620+k)
    h=(4.93,3.54,5.84)[k]
    e=(.283,.242,.336)[k]
    t=radial(.83+k)
    corps=[(Y*y+t*.091*(y/h)**2,e*coef) for y,coef in (
        (-.32,.81),(.203,.89),(.623,.94),(1.,1.),(1.46,1.04),(1.96,1.045),
        (h*.71,1.),(h*.872,.97),(h-e,.893),(h-.063,.626),(h,.28))]
    segment(o,d,f,corps,t,PALETTE[k],r,9)
    c.fut(-Y*.245,corps[-1][0],e*.921,e,PALETTE[k],PLEIN,8)
    for j in range((3,1,4)[k]):
        u=radial(j*2.35+.3*k)
        bas=Y*(h*(.28+.106*j))+t*.019
        l=.771+.103*j
        sommet=bas+u*l+Y*(r.uniform(.246,.428)*h)
        profil=[(bas+u*.068,.67),(bas+u*(l*.62)+Y*.037,.63),
                (bas+u*l*.897+Y*.213,.62),(bas+u*l+Y*.497,.638),
                (sommet-Y*.18,.617),(sommet-Y*.05,.481),(sommet,.202)]
        segment(o,d,f,[(q,e*a) for q,a in profil],u,PALETTE[(k+j)%4],r,6)
        c.fut(bas,bas+u*l+Y*.18,e*.582,e*.593,"557555",PLEIN,6)
        c.fut(bas+u*l+Y*.18,sommet,e*.596,e*.565,"557555",PLEIN,6)
        if j==0 or k==0:
            corolle(d,sommet+Y*.034,u,u.cross(Y),.113,"ffd692",nb=7,relief=True)


def raquette(o,d,c,k):
    """Chaînes de palettes aplaties, articulées au col."""
    r=Random(6210+k)
    for n in range(5):
        u=radial(n*2.39+k*.661)
        w=u.cross(Y)
        p0=u*.041-Y*.139
        for i in range(2+(n+k)%3):
            axe=(u*(.24+n*.184+i*.051)+Y+w*r.uniform(-.581,.581)).normalized()
            a=(w-axe*w.dot(axe)).normalized()
            b=axe.cross(a)
            h=r.uniform(.419,.651)
            p=p0+axe*h*.495
            ray=h*.277
            ton=PALETTE[(k+i+n)%5]
            dernier=None
            for y,e in ((-.516,.161),(-.272,.872),(.112,1.),(.374,.713),(.511,.238)):
                points=[p+axe*(y*h)+e*(a*(ray*cos(j*tau/8))+b*(.063*sin(j*tau/8))) for j in range(8)]
                if dernier:
                    for j in range(8):
                        o.face([points[j-1],points[j],dernier[j],dernier[j-1]],
                               melange(ton,1.+y*.294),PLEIN)
                dernier=points
            o.face(points,ton,PLEIN)
            p0=p+axe*h*.447
            for s in (-1,1):
                for j in range(-1,2):
                    q=p+b*(.056*s)+a*ray*j*.46+axe*h*.218*sin(2.46*j+n)
                    d.fut(q-b*s*.012,q+b*s*.033,.013,.002,"e2ca95",PLEIN,4)
            if r.random()<.54:
                centre=p0+a*.047
                d.boule(centre,(.052,.068,.052),"c7404b",FRUIT,7,4)
                corolle(d,centre+Y*.057,a,b,.073,"ffd24c",nb=5)
        c.fut(u*.041-Y*.166,p0,.134,.112,ton,PLEIN,6)


def rosette(o,r,e,ton,n=19):
    for i in range(n):
        u=radial(i*2.4)
        v=u.cross(Y)
        h=i/n
        l=(1.-h*.47)*e*r.uniform(.83,1.18)
        largeur=(.156-.074*h)*e
        base=u*.056*e-Y*.062*e
        milieu=base+l*(Y*(.259+h*.381)+u*(.44-h*.33))
        fin=base+l*(Y*(.178+1.55*h)+u*(1.-h*.81))
        ton0=melange(ton,r.uniform(.79,1.121))
        # Pli vert clair, lèvre épaisse et pointe ambrée.
        for s in (-1,1):
            bord=milieu+v*largeur*s+Y*.077*e
            o.face([base,base+v*largeur*.34*s,bord,milieu],ton0,PLEIN)
            o.face([milieu,bord,fin],melange(ton0,1.24),PLEIN)
            o.face([base,milieu-Y*.041*e,bord],melange(ton0,.74),PLEIN)
            o.face([milieu-Y*.041*e,fin,bord],melange(ton0,.88),PLEIN)
        if e>.47:
            o.fut(fin-(fin-milieu)*.035,fin+(fin-milieu)*.107,.018,.002,"ac662c",PLEIN,4,cap=False)


def palmier(o,d,c,k):
    r=Random(826+k)
    h=6.2+1.4*k
    u=radial(k*1.448)
    ps=[Y*(t*h-.427)+u*(.761*sin(t*2.6)) for t in (0.,.21,.38,.55,.72,.84,.97,1.046)]
    for i,(a,b) in enumerate(zip(ps,ps[1:])):
        o.fut(a,b,.292-.014*i,.236-.01*i,"865332",TRONC,9,nuance=.14)
        o.fut(a,a.lerp(b,.235),.309-.014*i,.262-.014*i,"b47e4b",TRONC,9)
        c.fut(a,b,.274-.012*i,.232-.009*i,"795434",PLEIN,7)
    for i in range(18):
        w=radial(i*2.393)
        v=w.cross(Y)
        l=r.uniform(2.676,3.681)
        def centre(t):
            return ps[-1]+w*(l*t*(1.-i*.02))+Y*l*((.337+.071*i)*t-.871*t*t)
        o.courbe([centre(j/5) for j in range(6)],[.087,.078,.062,.047,.03,.016],"7b803e",BOIS,5)
        ton=r.choice(("486139","5c7833","5e773f","889445"))
        for j in range(1,13):
            t=j/13.
            q=centre(t)
            for s in (-1,1):
                axe=(v*s*(.21+.384*sin(pi*t))+w*.369-Y*r.uniform(.207,.457))*(1.-t*.38)
                feuille(d if j%2 else o,q,axe,w*.11,ton,14.)
        if i%4==0:
            for j in range(10):
                q=ps[-1]+w*(.27+.18*r.random())+v*r.uniform(-.21,.21)-Y*(.13+.064*j)
                d.boule(q,(.09,.154,.09),"bc7434",FRUIT,5,3)


def fabriquer(g):
    for k in range(3):
        def lot(nom):
            return g.lot(BANQUE,nom,"Végétation sèche",modele=True)
        suffixe=str(k)
        noms=[x for x,_ in composantes("Cierge"+suffixe)]
        o,d,f=map(lot,noms)
        c=g.contact(BANQUE,noms[0])
        cierge(o,d,f,c,k)
        g.ajouter(BANQUE,o,d,f,c)
        if k<2:
            for prefixe,recette in (("Raquette",raquette),("Palmier",palmier)):
                noms=[x for x,_ in composantes(prefixe+suffixe)]
                o,d=map(lot,noms)
                c=g.contact(BANQUE,noms[0])
                recette(o,d,c,k)
                g.ajouter(BANQUE,o,d,c)
        r=Random(820+k)
        o,d=map(lot,[x for x,_ in composantes("Aloes"+suffixe)])
        rosette(o,r,.789+k*.102,("477763","588753","6a946c")[k])
        for i in (-1,1):
            a=radial(i+k)
            q=a*.08+Y*.22
            t=q+Y*(1.042+.214*k)+a*.234
            d.fut(q,t,.026,.008,"7b7f36",PLEIN,6)
            for j in range(14):
                b=t-Y*.037*j
                d.fut(b,b+radial(j*2.398)*.132+Y*.024,.037,.021,"da6628",FRUIT,5)
        g.ajouter(BANQUE,o,d)
        o=lot("Joubarbe"+suffixe)
        rosette(o,r,.276+k*.051,("a3ac64","9e6956","749375")[k],16)
        g.ajouter(BANQUE,o)
        o=lot("Tresse"+suffixe)
        for i in range(24):
            u=radial(i*2.4)
            feuille(o,u*r.uniform(.0,.119)-Y*.04,u*.239+Y*r.uniform(.176,.61),u.cross(Y)*.033,
                    r.choice(("c29751","987640","a9a64b","a77642")))
        g.ajouter(BANQUE,o)
