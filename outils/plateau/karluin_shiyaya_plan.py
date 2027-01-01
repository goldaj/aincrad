"""Les deux rives de chaque rue circulaire et les contre-allées de Shiyaya."""
from math import cos, sin, tau, pi, hypot
from random import Random

X0,Z0=-700.,-2650.
TERRE=26.
LONGUEUR=15.4
RUES=(31.,71.,111.)
ALLÉES=(51.,91.,131.)


def point_cote(x,z):
    t=max(.0,1.-hypot(x-X0,z-Z0)/26.)
    return (x,TERRE+2.1*t*t*(3.-2.*t),z)


def cercle(rayon,depart=.0,n=96):
    return [(round(X0+rayon*cos(depart+tau*i/n),4),round(Z0+rayon*sin(depart+tau*i/n),4))
            for i in range(n+1)]


def maisons(d):
    """Le dernier rang donne sur les treilles à 131 m, sans traverser le bâti."""
    formes={}
    moulins=0
    for i,(genre,x,z,w,e,a) in enumerate(d["batiments"]):
        rayon=hypot(x-X0,z-Z0)
        if rayon>158. or genre not in ("toit","grenier"): continue
        rue=min(RUES+(131.,),key=lambda q: abs(q-rayon))
        if rayon<rue: a+=pi
        fx,fz=x-sin(a)*e*.5,z+cos(a)*e*.5
        # Le grand côté et sa porte regardent la même voie.
        assert abs(hypot(fx-X0,fz-Z0)-rue)<abs(rayon-rue)
        r=Random(565414+i*2103)
        voisins={k for (x1,z1),k in formes.items() if hypot(x-x1,z-z1)<49.}
        choix=[k for k in range(12) if k not in voisins]
        if genre=="grenier":
            forme=12+moulins
            moulins+=1
        else:
            forme=r.choice(choix or range(12))
        formes[x,z]=forme
        yield forme,x,z,a,w,e,r.uniform(.907,1.053),fx,fz
    assert len(formes)==64 and moulins==3


def decalage(k):
    return (.0,1.83,-1.89,.0)[k%4]


def devantures(logis):
    # Mesurer au milieu des façades et garder une marge pour le déport des portes.
    # Distinguer décalage, auvent, enseigne et famille de couleur.
    from variantes_plan import repartition
    teintes=(0,1,2,0,0,1,2,3,0,1,2,0)
    traits=[(decalage(k),k%3,k%5,teintes[k]) for k in range(12)]
    return repartition([(x,z) for *_,x,z in logis],traits,88.)


def haies():
    return {"romarin":cercle(51.,.3215),"sauge":cercle(91.,.3215),"treilles":cercle(131.,.3215,144)}


def decrire(d,ajouter):
    for nom,pts in haies().items(): ajouter(nom,26.787,pts)
    ajouter("tisanes",28.861,d["sentiers"][1])
    ajouter("source",26.771,[(-700.,-2677.),(-700.,-2650.),(-700.,-2621.)])
    ajouter("cote_des_pres",26.798,d["voies"][6][-17:])
    ajouter("poternes",28.827,d["voies"][8][:16])
    ajouter("paturages",28.827,d["voies"][7][:16])


def sur_colline(pts):
    """Sonder le profil réel de la bosse, même sur les longs traits du plan."""
    def sol(x,z):
        x,y,z=point_cote(x,z)
        rayon=hypot(x-X0,z-Z0)
        dalle=28.125-.118*max(.0,rayon-1.516)/.973
        return (x,max(y,dalle),z)
    resultat=[]
    for (x,z),(a,b) in zip(pts,pts[1:]):
        n=1
        if min(hypot(x-X0,z-Z0),hypot(a-X0,b-Z0))<28.:
            n=max(1,round(hypot(a-x,b-z)/.819))
        resultat.extend(sol(x+(a-x)*i/n,z+(b-z)*i/n) for i in range(n))
    return resultat+[sol(*pts[-1])]


def axes(d):
    chemins={}
    decrire(d,lambda k,h,p: chemins.update({k:p}))
    for i in range(44,50): chemins[f"rue{i}"]=d["annexes"][i]
    chemins={k:sur_colline(pts) for k,pts in chemins.items()}
    import karluin_bains_plan as bains
    chemins.update(bains.chemins())
    return chemins


if __name__=="__main__":
    from argparse import ArgumentParser
    from karluin_gabarit_site import verifier_site
    from pathlib import Path
    import json
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--dossier")
    args=parser.parse_args()
    jeu=Path(__file__).resolve().parents[2]/"jeu"
    d=json.loads((jeu/"monde/karluin.json").read_text(encoding="utf-8"))
    assert len(list(maisons(d)))==64
    verifier_site(axes(d),"Shiyaya",["puisard"],
                  instances=["ToituresDeShiyaya005","CollineDeShiyaya005"],
                  dossier=args.dossier,limite=108.44)
