"""Murs du grand dédale sur la trame du plan 005 V1.

Le lecteur peint les arcs avant les chemins. En trois dimensions il faut
réserver le passage au pied de la tour et sous le chemin de ronde. Seul
le pavage de la route continue sous les portiques, pas les fondations.
"""
from math import atan2, cos, sin, pi, ceil, dist, floor

CENTRE=(3201.28,-3590.22)
RAYON=536.45
DEBUT=atan2(CENTRE[1],CENTRE[0])+pi*.5
INTERVALLE=RAYON/14
GRILLE=32.


def graine(x,z,n):
    """Les entiers non signés de geometrie.js, hache et alea."""
    m=0xffffffff
    s=(int(x)*1973 ^ int(z)*9277 ^ n*26699)&m
    s=((s^(s>>16))*0x7feb352d)&m
    s=((s^(s>>15))*0x846ca68b)&m
    s^=s>>16
    while True:
        s=(1664525*s+1013904223)&m
        yield s/4294967296


def cercle(angle,rayon):
    return CENTRE[0]+rayon*cos(angle),CENTRE[1]+rayon*sin(angle)


def trame():
    """Un arc, un refend. Les coupures du dessin font douze mètres."""
    nombres=graine(*CENTRE,5)
    for i in range(2,15):
        r=i*INTERVALLE
        n=1 if i==14 else 3+floor(i*.56)
        for j in range(n):
            a=DEBUT+pi*j/n
            b=DEBUT+pi*(j+1)/n-(0 if i==14 else 12./r)
            t=a+.03+(b-a-.06)*next(nombres)
            yield i,0,(b-a)*r,lambda d,a=a,r=r:cercle(a+d/r,r)
            yield i,1,INTERVALLE,lambda d,t=t,r=r:cercle(t,r-d)


def passages(plan):
    """Index des points à contourner, indépendamment de la longueur des dalles."""
    index={}
    def reserver(p,marge):
        x,z=p
        ix,iz=floor(x/GRILLE),floor(z/GRILLE)
        for i in range(ix-1,ix+2):
            for j in range(iz-1,iz+2):
                index.setdefault((i,j),[]).append((x,z,marge**2))
    def relier(ligne,rayon):
        for a,b in zip(ligne,ligne[1:]):
            n=max(1,ceil(dist(a,b)/1.4))
            for j in range(n):
                reserver((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n),rayon)
    relier(plan["voies"][0][826:],7.74)
    relier(plan["voies"][10][143:],10.37)
    reserver((3150.,-3500.),28.15)
    reserver((3360.,-3360.),17.53)
    # La percée monumentale, le mur à prises et le chemin du belvédère.
    reserver(cercle(DEBUT+1.56,RAYON),18.33)
    reserver((3585.21,-3215.55),13.58)
    def libre(p):
        x,z=p
        for a,b,r2 in index.get((floor(x/GRILLE),floor(z/GRILLE)),()):
            if (x-a)**2+(z-b)**2<r2: return False
        return True
    return libre


def tracer(plan):
    libre=passages(plan)
    d=[]
    for i,s,longueur,f in trame():
        largeur=7.43 if i==14 and not s else 4.12
        deb=None
        n=ceil(longueur/.894)
        for j in range(n+2):
            t=longueur*j/n
            if j<=n and libre(f(t)):
                if deb is None: deb=t
            elif deb is not None:
                l=t-longueur/n-deb
                if l>3.64:
                    k=max(1,round(l/(12.2 if i>5 else 9.7)))
                    ligne=[[round(v,3) for v in f(deb+l*q/k)] for q in range(k+1)]
                    d.append([i,s,largeur,ligne])
                deb=None
    return d


def renseigner(plan):
    plan["enceintes"]=tracer(plan)


if __name__=="__main__":
    from pathlib import Path
    import json
    fichier=Path(__file__).resolve().parents[2]/"jeu/monde/karluin.json"
    d=json.loads(fichier.read_text(encoding="utf-8"))
    murs=tracer(d)
    m=sum(dist(a,b) for *_,pts in murs for a,b in zip(pts,pts[1:]))
    print(len(murs),"parois",sum(len(pts)-1 for *_,pts in murs),"travées",round(m,1),"m")
    for i,s,_,pts in murs:
        if i==14 and not s: print(pts[0],pts[-1])
