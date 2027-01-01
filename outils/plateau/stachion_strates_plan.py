"""Locaux XZ dans le repère du terminus de 14, Y absolu. Mètres."""
from math import hypot

CENTRE=(-3710.,-2210.)
LARGEUR=3.36
# Traversées des fourrés jusqu’aux deux pieds de volée.
ACCES=((13.5,-47.5),(-13.5,42.85))
MINERAUX=((4.44,-24.531),(4.86,-10.178),(4.37,12.773),(4.811,24.508),(5.16,33.846))
NIVEAU=25.36
MONTEE=[(13.5,14.12,-45.),(13.5,15.72,-35.),(13.5,21.6,-16.),
        (13.5,21.6,-12.),(13.5,NIVEAU,-1.)]
RETOUR=[(-13.5,NIVEAU,13.),(-13.5,22.3,23.),(-13.5,22.3,27.),(-13.5,19.766,36.),(-13.5,18.64,40.)]
PASSAGE=[(13.5,NIVEAU,-1.),(13.5,NIVEAU,6.),(-13.5,NIVEAU,6.),(-13.5,NIVEAU,13.)]
# Z, sous-face, hauteur, profondeur, nombre de ouïes et teinte du grès.
DALLES=(
    (-23.,19.334,2.127,2.63,3,"c18553"),(-16.,22.318,1.976,3.244,5,"ce925f"),
    (-10.,25.637,2.417,2.521,4,"a75f44"),(-4.,28.936,1.91,2.249,7,"d89f68"),
    (14.84,29.744,2.11,2.437,5,"b7754f"),(20.116,28.611,2.341,2.454,3,"d39861"),
    (26.143,26.773,2.11,2.483,6,"aa674e"),(32.255,25.208,2.162,2.136,4,"d09b64"),
)


def axes(trace):
    (x,z),(b,d)=trace[0],trace[-1]
    if (b,d)!=CENTRE:raise ValueError("Terminus de la voie 14 déplacé")
    l=hypot(b-x,d-z)
    return ((d-z)/l,(x-b)/l),((b-x)/l,(d-z)/l)
