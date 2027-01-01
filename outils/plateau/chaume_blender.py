"""Couvertures en faisceaux. L'égout suit la courbe des roseaux comprimés."""
from math import ceil, hypot, pi, sin, cos
from fabrique_blender import CHAUME, PLEIN, Y, melange


def nappes(p,u,w,d,h,faitage):
    """Quatre pans raccordés. L'abscisse se lit de -1 à 1 le long du bord,
    la pente de 0 à 1 depuis le faîtage. Les croupes utilisent les mêmes
    arêtes que les versants. Un faîtage de pleine longueur donne deux pignons.
    """
    if not (w>0. and d>0. and h>0. and 0.<faitage<=1.):
        raise ValueError("Géométrie de toit incohérente")
    v=u.cross(Y)

    def courbe(x,t):
        # Le bord se relève aux angles, le milieu de chaque pan fléchit.
        return h*(1.-t)+.156*x*x-.19*sin(t*pi)+.019*sin(5.*x)

    for s in (-1,1):
        for cote in (False,True):
            if cote and faitage==1.:
                continue
            def pos(x,t,cote=cote,s=s):
                demi=w*(faitage+(1.-faitage)*t)
                a,b=(s,t*x) if cote else (x,s*t)
                return p+u*demi*a+v*d*b+Y*courbe(a,t)
            bas=v*s if not cote else u*s
            # Ordre des sommets vers le ciel, y compris au retour d'arêtier.
            yield pos,bas,(not cote and s>0 or cote and s<0),cote


def ossature(lot,p,u,w,d,h,faitage,echelle=1.):
    """Même dessous et mêmes points de recouvrement que les faisceaux.
    Le bord d'appui est continu sur l'arêtier et ne suit pas les brins libres.
    """
    for pos,_,inverse,cote in nappes(p,u,w,d,h,faitage):
        for j in range(6):
            t,b=j/6,(j+1)/6
            for i in range(-4,4):
                a,x=i/4.,(i+1)/4.
                face=[pos(a,t),pos(x,t),pos(x,b),pos(a,b)]
                if cote and not j:
                    face.pop(0)
                face=[q+Y*((q.y-p.y)*(echelle-1.)+.097*echelle) for q in face]
                lot.face(face[::-1] if inverse else face,"cfa36f",PLEIN)


def faisceaux(o,p,u,w,d,h,faitage,r,tons):
    """Un rang aminci en tête recouvre le suivant sur les deux pans.
    Les franges sont plus longues au vent, les mèches du bord retombent.
    Les deux demi-largeurs w, d et la flèche h sont données en mètres.
    """
    for pos,avant,inverse,cote in nappes(p,u,w,d,h,faitage):
        axe=avant.cross(Y)
        longueur=hypot(h,w*(1.-faitage) if cote else d)
        sections=max(4,ceil(longueur/.518))
        def panneau(points,ton,uv=None,dessous=False):
            if inverse!=dessous:
                points=points[::-1]
                if uv: uv=uv[::-1]
            o.face(points,ton,CHAUME,uv)
        # Le matelas sous la couche de surface ferme aussi les petits jours
        # entre gerbes, visibles quand on lève la tête depuis le seuil.
        for j in range(8):
            a,b=j/8,(j+1)/8
            for i in range(-6,6):
                m,n=i/6,(i+1)/6
                pts=[pos(m,a),pos(n,a),pos(n,b),pos(m,b)]
                if cote and j==0:
                    pts.pop(0)
                panneau([q-Y*.211 for q in pts],melange(tons[1],.694),dessous=True)
                panneau([q-Y*.055 for q in pts],melange(tons[2],.823))
                if j==7:
                    q,t=pos(m,1.),pos(n,1.)
                    panneau([q-Y*.211,t-Y*.211,t+Y*.063,q+Y*.063],tons[3])
        for j in range(sections):
            a,b=j/sections,(j+1)/sections
            egout=(j==sections-1)
            ep=.159 if egout else .122
            largeur=(pos(1.,b)-pos(-1.,b)).length
            n=max(2,round(largeur/r.uniform(.428,.516)))
            # Pas de couture en ligne de la panne jusqu'aux chevrons.
            bords=[-1.]+[-1.+(i+r.uniform(-.175,.175))*2./n for i in range(1,n)]+[1.]
            for i,(l,m) in enumerate(zip(bords,bords[1:])):
                ton=melange(r.choice(tons),r.uniform(.971,1.116))
                col,lig=r.randrange(6)/6.,r.randrange(6)/6.
                fin=b+(r.uniform(.014,.057)+.036*sin(4.137*l+5.*b))/longueur
                t0=max(.0006,a-.074/longueur)
                if cote and not j: t0=.006
                lignes=[]
                for k in range(5):
                    s=k*.25
                    x=l+(m-l)*s
                    bout=fin+r.uniform(-.019,.024)/longueur
                    q=pos(x,bout)
                    pts=[pos(x,t0)+Y*.004,
                         pos(x,t0+(bout-t0)*.737)+Y*(.082+.019*sin(s*pi)),
                         q+Y*(ep+.018*sin(s*pi)+r.uniform(-.017,.014)),
                         q+avant*.037-Y*(.113 if egout else .013)]
                    if k:
                        for f in range(3):
                            x0,x1=col+.139*(s-.25),col+.139*s
                            v0,v1=lig+[.006,.082,.126][f],lig+[.082,.126,.151][f]
                            panneau([lignes[-1][f],pts[f],pts[f+1],lignes[-1][f+1]],
                                    melange(ton,.792) if f==2 else ton,
                                    [(x0,v0),(x1,v0),(x1,v1),(x0,v1)])
                    lignes.append(pts)
                # Retombée effilée en paquets. Une lisière franche ne doit pas
                # dessiner un second toit plat sous la première volée de paille.
                for k in range(16 if egout else r.randrange(2,5)):
                    s=r.uniform(.01,.99)
                    x=l+(m-l)*s
                    q=pos(x,fin)
                    debut=pos(x,fin-.172/longueur)+Y*.123
                    chute=r.uniform(.114,.334) if egout else r.uniform(-.017,.065)
                    recul=r.uniform(.047,.182) if egout else r.uniform(.009,.087)
                    bout=q+avant*recul-Y*chute+axe*r.uniform(-.036,.036)
                    brin=axe*r.uniform(.009,.032)
                    coude=q+Y*(ep+.014)+avant*.029
                    teinte=r.choice(tons)
                    if inverse: brin=-brin
                    panneau([debut-brin,debut+brin,coude+brin*.8,coude-brin*.8],teinte)
                    panneau([coude-brin*.8,coude+brin*.8,bout+brin*.07,bout-brin*.18],teinte)
