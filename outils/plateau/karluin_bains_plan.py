"""Implantation du bain de Shiyaya entre les deux sentiers de la V1.

L009 donne 30 × 25 pieds environ. Le module suppose le pied de 0,3048 m.
Le grand axe longe la voie des citernes. L'arrivée regarde vers -u, la
cuve est à droite (-v) et le rang de chaises à gauche (+v).
"""
from math import cos,sin,hypot
from profil_volees import profil,points


ANGLE=.49
MAISON=(-766.75,-2694.221)
RUE=26.
SALLE=27.08
BASSIN=26.392
EAU=26.966
LARGEUR=30*.3048
PROFONDEUR=25*.3048
BAIE=.627
COTE_A=-3.021
COTE_B=2.8
JARDIN=-3.133
RIVE=-.569
AXE=(JARDIN+RIVE)*.5


def cote(x,z,h=SALLE):
    a,b=MAISON
    return (round(a+x*cos(ANGLE)-z*sin(ANGLE),6),h,round(b+x*sin(ANGLE)+z*cos(ANGLE),6))


def regard(x,z,h,a,b,angle):
    u,_,v=cote(a,b)
    return (*cote(x,z,h),u,v,angle)


PERRON=profil(cote(7.409,BAIE,RUE),cote(5.229,BAIE),6,2.526)
MARCHES=profil(cote(COTE_B,AXE),cote(1.528,AXE,BASSIN),4,RIVE-JARDIN)
VOLEES=PERRON+MARCHES
VUE_EST=regard(3.886,BAIE,SALLE,-1.873,-.613,-.109)
VUES=[
    ("palmes","Le bain aux palmes",regard(-1.761,-2.205,BASSIN,2.821,-.572,.019),
     "La cuve en contrebas regarde les chaises et les paniers de fruits au-delà des quatre marches."),
]


def chemins():
    return {
        "bains":[(-757.,RUE,-2691.),cote(9.239,BAIE,RUE),*points(PERRON),
                 cote(3.886,BAIE),cote(-3.585,BAIE),cote(-3.585,.049)],
        "palmes":[cote(3.886,BAIE),cote(3.658,AXE),*points(MARCHES),
                  cote(-1.761,AXE,BASSIN),cote(-1.761,-2.205,BASSIN),
                  cote(.621,-2.205,BASSIN),cote(.621,-1.314,BASSIN),
                  cote(-1.761,-1.314,BASSIN),cote(-1.761,AXE,BASSIN)],
        "chaises":[cote(3.846,BAIE),cote(3.846,2.236),cote(-3.587,2.236),cote(-3.587,BAIE)],
        "pignon":[cote(9.23,1.31,RUE),cote(9.91,-8.178,RUE),cote(-8.37,-8.178,RUE),
                  cote(-8.37,5.994,RUE),cote(8.617,5.994,RUE)],
    }


def decrire(ajouter):
    for nom,pts in chemins().items():
        ajouter(nom,pts[0][1]+.737,[(x,z) for x,_,z in pts])


if __name__=="__main__":
    from argparse import ArgumentParser
    from karluin_gabarit_site import verifier_site
    from pathlib import Path
    import json
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--dossier")
    args=parser.parse_args()
    pts=chemins()
    racine=Path(__file__).resolve().parents[2]
    d=json.loads((racine/"jeu/monde/karluin.json").read_text(encoding="utf-8"))
    for nom,voie in {"voie7":d["voies"][7],"anneau":d["annexes"][48]}.items():
        pts[nom]=[(x,RUE,z) for x,z in voie if hypot(x-MAISON[0],z-MAISON[1])<35.]
    verifier_site(pts,"Bains de Shiyaya",["bains","aromates","palmes"],
                  instances=["BainsDeShiyaya005"],dossier=args.dossier,limite=108.44)

    # La vapeur et la surface du bassin sont traversables. Vérifier
    # explicitement qu'aucun volume opaque ni appui ne s'y est glissé.
    from gabarit_trajet import parcourir
    import mmap
    art=Path(args.dossier) if args.dossier else racine/"jeu/art/karluin"
    with (art/"buee.glb").open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as glb:
        noms=set()
        for nom,tri in parcourir(glb):
            noms.add(nom)
            if nom=="NappeBain" and abs(tri[:,:,1]-EAU).max()>.002:
                raise ValueError("Surface du bassin")
            if nom=="NappeJets":
                if abs(tri[:,:,1].min()-EAU)>.002 or abs(tri[:,:,1].max()-SALLE-.534)>.002:
                    raise ValueError("Jet entre le bec et la surface du bassin")
        if noms!={"NappeBain","NappeJets","VapeurBain"}: raise ValueError(noms)
