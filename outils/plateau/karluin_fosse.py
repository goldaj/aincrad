"""Géométrie commune aux appuis, au plan local et à la marche dans la mine.

Huit traverses sur les rayons de la V1. La descente coupe la cheminée
dans l'intervalle de deux passages. Son origine est le milieu du tablier.
"""
from math import atan2, cos, sin, pi

# Les voies infléchissent leur azimut de plus de sept degrés entre
# le fond de la carrière et le rebord. La première corde fixe les ponts.
ORIENT = atan2(.31,25.)
ANGLE = ORIENT+pi/8
RIVE = 20.*cos(pi/8)
PENTE = sin(pi/8)/cos(pi/8)
PLANCHER = 9.
PALIER = 5.16
GALERIE = .44
DESCENTE = [(23.,PLANCHER),(RIVE,PLANCHER),(9.61,PALIER),(7.13,PALIER),
            (-8.93,GALERIE),(-19.1,GALERIE),(-26.1,GALERIE)]
QUAI = -8.88
EAU = -10.98
# La première et la dernière passerelle entrent à angle droit dans la jetée.
JOINTS = [(4.5,QUAI,93.),(9.27,-8.07,93.),(14.03,-7.13,98.61),
          (16.71,-6.76,105.78),(16.71,-6.76,110.83),(12.48,-7.53,116.97),
          (5.64,-8.59,121.31),(-1.41,-9.41,122.551),(-7.644,-10.51,119.78),
          (-12.19,-10.51,114.31),(-13.745,-10.51,108.319),(-13.745,-10.51,103.088),
          (-11.629,-9.969,97.213),(-8.144,-9.282,93.),(-4.5,QUAI,93.)]
RAMPE = [(0.,GALERIE,26.1),(0.,GALERIE,31.),(0.,QUAI,69.),(0.,QUAI,75.),(0.,QUAI,93.)]
BELVEDERE = [(16.71,-6.76,106.994),(19.39,-6.76,106.994),(19.39,-6.76,108.18),
             (19.39,-3.52,114.64),(19.39,-3.52,115.79),(18.22,-3.52,115.79),
             (9.38,-.16,115.79),(7.616,-.16,115.79),(7.616,-.16,119.7),
             (1.12,-.16,119.7),(-6.48,-.16,119.7)]


def coord(x,z,a=ANGLE):
    return [round(x*sin(a)+z*cos(a),5),round(-x*cos(a)+z*sin(a),5)]


def vue(x,y,z,cible,site,angle=ANGLE):
    est,sud=coord(x,z,angle)
    return (est,y,sud,*coord(*cible,angle),site)


def fosse(d,ajouter):
    d["charpente"]=[[*coord(0,z),y] for z,y in DESCENTE]
    vers_mine=[coord(0,z) for z,y in DESCENTE]
    ajouter("chevalement",10.,vers_mine)
    def trace(trajet):
        return [coord(x,-s) for x,y,s in trajet]
    d["filons"]=trace(RAMPE)
    d["lac"]=trace([RAMPE[-1],*JOINTS,RAMPE[-1]])
    d["verrier"]=trace(BELVEDERE)
    d["bassin"]=coord(0.,-102.)
    ajouter("filons",10.,vers_mine+d["filons"][1:])
    ajouter("lac",QUAI+.84,d["lac"])
    ajouter("verrier",BELVEDERE[0][1]+.84,d["verrier"])
    # Trois branches principales et treize rues rejoignent le chevalement.
    for i,nom in [(0,"cuvette"),(3,"ressauts"),(6,"cote_nord")]:
        p=[v for v in d["voies"][i] if v[0]**2+v[1]**2<310.**2]
        ajouter(nom,34. if i!=6 else 10.,p)
