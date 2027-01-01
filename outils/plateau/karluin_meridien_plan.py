"""Le belvédère du méridien près du pavillon. Implantation du chantier 005."""
from math import hypot,cos,sin,pi,tau
from profil_volees import profil,points


ALT=64.12
DEBUT=57.928
BAS=56.2
V=(.7245,-.68927)
N=hypot(*V)
VX,VZ=V[0]/N,V[1]/N
OX,OZ=-180.,4510.


def sur(x,d,h=ALT):
    return round(OX-VZ*x+VX*d,6), h, round(OZ+VX*x+VZ*d,6)


def regard(x,d,h,u,v,angle):
    a,b,c=sur(u,v)
    return *sur(x,d,h),a,c,angle


def rond(r,t,y=ALT):
    return sur(-48.+r*cos(t),24.+r*sin(t),y)


EST=profil(sur(-6.,24.,DEBUT),sur(-19.1,24.),(18,18),4.455,1.431)
SUD=profil(sur(-48.,10.),sur(-48.,-6.,BAS),(22,22),4.455,1.623)
VUES=[
    ("lunette_meridien","La grande lunette",regard(-37.47,23.99,ALT,-48.,25.43,.284),
     "La monture de bronze est fendue. Le petit escalier vers les herbes passe derrière la lunette."),
    ("meridien","Le méridien rompu",regard(-48.,14.27,ALT,-48.,21.12,.173),
     "Deux volées tournent le dos à la route pour rejoindre les fondations du belvédère."),
]


def chemins():
    return {
        "meridien":[sur(2.4,24.,57.94),sur(-4.3,24.,57.939),*points(EST),
                    sur(-34.,24.),sur(-38.39,24.),sur(-42.12,24.)],
        "astres":[rond(9.671,i*tau/32.) for i in range(33)],
        "oculaire":[sur(-48.,14.27),sur(-48.,16.082)],
        "armille":[sur(-48.,d,h) for d,h in ((-12.14,56.),(-19.,55.7),(-26.,55.15),
                                               (-32.,54.71),(-38.,54.08))],
        "retour_sud":[sur(-48.,14.27),*points(SUD),sur(-48.,-8.94,56.122),
                      sur(-48.,-12.14,56.),sur(-27.616,-12.14,57.689),sur(-27.616,24.,57.218),
                      sur(-27.616,32.,56.711),sur(-4.378,32.,57.602),sur(2.617,32.,57.61)],
    }


def decrire(ajouter):
    for nom,pts in chemins().items():
        ajouter(nom,pts[0][1]+.787,[(x,z) for x,y,z in pts])

if __name__=="__main__":
    from argparse import ArgumentParser
    from karluin_gabarit_site import verifier_site
    from relief_jeu import Relief
    from pathlib import Path
    from math import ceil
    p=ArgumentParser(description=__doc__)
    p.add_argument("--dossier")
    args=p.parse_args()
    terrain=Relief(Path(__file__).resolve().parents[2],"karluin")
    axes=chemins()
    retour=axes["retour_sud"]
    i=len(points(SUD))
    suite=retour[:i+1]
    for (x,y,z),(u,h,v) in zip(retour[i:],retour[i+1:]):
        n=ceil(hypot(u-x,v-z)/1.267)
        for j in range(1,n+1):
            a,b=x+(u-x)*j/n,z+(v-z)*j/n
            suite.append((a,terrain.hauteur(a,b),b))
    axes["retour_sud"]=suite
    axes["armille"]=[]
    for i in range(32):
        x,y,z=sur(-48.,-12.14-25.86*i/31.)
        axes["armille"].append((x,terrain.hauteur(x,z),z))
    axes["seuil"]=[sur(.0,-2.,58.),sur(.0,.0,58.),(-176.53,58.,4506.69)]
    axes["route"]=[(x,terrain.hauteur(x,z),z) for x,z in terrain.plan["voies"][0][:7]]
    verifier_site(axes,"Méridien",["meridien","vestibule_du_ciel"],
                  dossier=args.dossier,limite=108.44)
