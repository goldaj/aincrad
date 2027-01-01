"""Les deux volées de la citerne des arcs, détour libre du 005.

Le tracé 7 rejoint l'angle sud-est de la trémie. Il se termine sur le
balcon supérieur. La première descente longe le vide à l'ouest.
"""
from profil_volees import profil,points


X0,Z0=-1630.,-3860.
RUE=31.
PALIER=24.34
QUAI=15.7
EAU=15.542
FOND=15.34


def cote(x,z,h=RUE):
    return (X0+x,h,Z0+z)


VOL=profil(cote(-6.7,7.5),cote(-6.7,-7.5,PALIER),37,6.6)
FONDATIONS=profil(cote(-3.4,-16.,PALIER),cote(15.2,-16.,QUAI),48,6.4)
IMMERSION=profil(cote(0.,-5.,QUAI),cote(0.,-4.11,FOND),2,3.911)
VOLEES=VOL+FONDATIONS+IMMERSION

VUES=[
    ("arc_souterrain","La citerne basse",(*cote(17.73,-7.43,QUAI),X0-4.,Z0+9.74,.146),
     "La coursive fait le tour de la réserve d’eau. Les deux marches sous l’ouverture conduisent entre les colonnes."),
    ("vasque","La vasque des pluies",(*cote(-.37,3.66,FOND),X0,Z0+15.3,.181),
     "La dernière arche donne sur une vasque. Les filets d’eau suivent les écailles de bronze jusque dans le bassin."),
]


def chemins():
    return {
        "acces_citerne":[cote(0.,15.),cote(0.,0.),cote(-1.5,0.),cote(-1.5,12.58),
                         cote(-6.7,12.58),*points(VOL),cote(-6.7,-16.,PALIER),
                         *points(FONDATIONS),cote(24.67,-16.,QUAI),cote(24.67,-7.43,QUAI),
                         cote(17.73,-7.43,QUAI)],
        "quai_citerne":[cote(x,z,QUAI) for x,z in [(17.73,-7.43),(24.67,-7.43),(24.67,25.),
                (-24.67,25.),(-24.67,-7.43),(-16.,-7.43),(0.,-7.43),(17.73,-7.43)]],
        "vasque":[cote(0.,-7.43,QUAI),*points(IMMERSION),cote(0.,3.66,FOND),cote(.0,9.131,FOND),
                  cote(8.,9.131,FOND),cote(8.,16.12,FOND),cote(8.,9.131,FOND),
                  cote(-8.,9.131,FOND),cote(-8.,3.66,FOND),cote(0.,3.66,FOND)],
        "citerne_haute":[cote(x,z) for x,z in [(0.,15.),(23.,17.),(23.,-21.),
                         (-18.,-21.),(-22.,13.31),(-6.7,13.31),(0.,15.)]],
    }


def decrire(ajouter):
    for nom,pts in chemins().items():
        ajouter(nom,pts[0][1]+.734,[(x,z) for x,_,z in pts])


if __name__=="__main__":
    from argparse import ArgumentParser
    from math import hypot
    from karluin_gabarit_site import verifier_site
    from pathlib import Path
    import json
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--dossier")
    args=parser.parse_args()
    pts=chemins()
    racine=Path(__file__).resolve().parents[2]
    d=json.loads((racine/"jeu/monde/karluin.json").read_text(encoding="utf-8"))
    pts["voie_7"]=[(x,RUE,z) for x,z in d["voies"][7] if hypot(x-X0,z-Z0)<51.]
    verifier_site(pts,"Citerne des arcs",["pluvium","regards","piscine"],
                  instances=["CiterneDesArcs005"],dossier=args.dossier,limite=108.44)
