"""Petites aires de culture entre les labours, les clôtures et les murs.

Poses indépendantes du quadrillage du terrain. Les brins traversent un peu
la terre au pied. Les murets ont un noyau de contact sans les feuillages.
"""
from karluin_shiyaya import *


LIT="plates_bandes"
BUIS="bocage"
BOUTONS="duvets"
SAISONS=(("849b3d","759e47","c1c04d","659449","6eab5d","aeb74a"),
         ("80a554","83a659","c5c584","76a88d","9cbb6c","6ea467"),
         ("8f9942","d1b548","b0ad4a","888b38","aaae4e","7d892f"),
         ("537347","628858","84a553","849f4e","438663","8aa555"))
PETALES=("e9c742","ae86df","ede2ac","f28261","e69bb6","ebedd9")


def touffe(f,d,k,saison,hauteur,largeur,quantite,floraison,r):
    for j in range(quantite):
        u=radial(j*2.3999)
        v=u.cross(Y)
        p=u*(largeur*sqrt(r.random()))-Y*.054
        h=hauteur*r.uniform(.691,1.31)
        e=.816*h
        b=radial(r.uniform(0.,tau))
        t=b*r.uniform(.0,.34)+Y
        teinte=r.choice(SAISONS[saison])
        feuillage(f,p,b,b.cross(Y),t,e,teinte,r.choice([4,4,5]),.096)
        if j<floraison:
            q=p+Y*h*r.uniform(.767,1.42)+u*.052
            d.poutre(p,q,.017,"74883f",BOIS)
            v=(b+.273*Y).normalized()
            a=v.cross(Y).normalized()
            feuille(d,p+Y*h*.299,v*.231+Y*.099,a*.062,teinte,14.)
            corolle(d,q,a,v,.074+.036*r.random(),PETALES[k%6],nb=5)
        elif j%2==0:
            # Deux pousses courbes dominent les nervures du masque au ras du sol.
            for s in (-1,1):
                feuille(d,p,(v*.146+Y*.863+u*.284*s)*h,u*.035,teinte,14.)


def haie(o,d,f,c,k,r):
    """Quatre haies de pierre, sarments, treillage ou haie de petits fruits."""
    e=4.127
    h=(.32,.48,.781,.291)[k]
    col=(PIERRE,PONCE,PÂTE,"716752")[k]
    o.bloc(Y*h*.5-Y*.219,(e,h+.403,.932),col,BLOC)
    c.bloc(Y*h*.5-Y*.215,(e,h+.407,.961),PIERRE,PLEIN)
    o.bloc(Y*(h-.034),(e-.111,.079,.735),"80603f",TERRE)
    for s in (-1,1):
        for j in range(5):
            p=X*((j-2)*e*.2)+Y*(h-.072)+Z*s*.444
            moellon(d,p,e*.2-.02,.163,.212,X,melange(col,r.uniform(.894,1.148)),.017,j+3.19*s)
    if k==1:
        for i in range(-1,2):
            q=X*(1.943*i)
            o.poutre(q,q+Y*2.119,.116,PEAU,BOIS)
            o.fut(q+Y*2.07,q+Y*2.251,.11,.015,PEAU,BOIS,6)
            c.poutre(q,q+Y*2.14,.132,PIERRE,PLEIN)
        for y in (.78,1.356,1.885):
            o.bloc(Y*y,(e,.098,.101),CHENE,BOIS)
            c.bloc(Y*y,(e,.098,.103),PIERRE,PLEIN)
            for s in (-1,1):
                lierre(d,Z*.094*s+Y*y,X*s,Z*s,r,.806,e,SAISONS[3],7)
        for i in range(10):
            q=X*((i-4.5)*.381)
            d.poutre(q-X*.086+Y*.331,q+X*.082+Y*1.916,.063,CHANT,BOIS)
            p=q+Y*r.uniform(.78,1.966)
            brassee(f,p,.346,SAISONS[3],r,.311,6)
    for i in range(8):
        p=X*((i-3.5)*.511)+Y*h+Z*r.uniform(-.116,.116)
        largeur=r.uniform(.343,.529)
        brassee(f,p+Y*.147,largeur,SAISONS[k],r,.37,11,True)
        if k!=3 or i%2==0:
            gerbe(d,p,r,largeur*2.74,True,SAISONS[k],10)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    for i in range(16):
        f=motif(g,BUIS,"CanopSimple%d"%i)
        d=motif(g,BOUTONS,"Corolles%d"%i)
        r=Random(565514+399*i)
        if i<4:
            n="Treille%d"%i
            o=motif(g,LIT,n)
            c=g.contact(LIT,n)
            haie(o,d,f,c,i,r)
            g.ajouter(LIT,o,c)
        else:
            touffe(f,d,i,(i-4)%4,r.uniform(.281,.447),r.uniform(.714,1.04),
                   31 if i<=9 else 22,r.choice((2,6,9,13,16)) if i<=9 else 0,r)
        g.ajouter(BUIS,f)
        g.ajouter(BOUTONS,d)
    g.finir(Y,6.,appuis=[LIT])


def semer(g,i,p,a,e):
    if i<4:
        g.pose(LIT,"Treille%d"%i,p,a,e,216)
    g.pose(BUIS,"CanopSimple%d"%i,p,a,e,161 if i<4 else 77)
    g.pose(BOUTONS,"Corolles%d"%i,p,a,e,88 if i<4 else 39)
