"""Ancrage des trente stations sur les surfaces de l’anneau."""
from departs_atlas import enregistrer, preparer, repositionner

# Les altitudes None sont déduites des triangles réels, hors ouvrages.
POSES = {
    "seuil": (-2568.,12.,3624.,-2385.,3666.,.049),
    "friben": (-1920.,57.,3900.,-1920.,3905.73,.131),
    "taverne": (-1923.34,51.,3908.24,-1927.03,3907.88,-.11),
    # Les détours se lisent depuis le sol. La lisière vise l'axe des arches.
    "pre": (-1670.,7.,4110.,-1676.,4111.6,-.083),
    "masure": (-1482.38,None,4226.95,-1480.,4231.04,-.184),
    "bosquet": (-1320.,None,4160.,-1323.17,4157.11,-.181),
    "exterieur": (-3760.,None,1770.,-3750.,1766.,.227),
    "ouest": (-4020.,None,828.,-4014.,827.,-.175),
    "anneau": (-3710.,None,-220.,-3280.,-220.,-.046),
    "pont-sud": (0.,9.84,3310.,0.,3200.,.025),
    "controle": (0.,4.,2919.,0.,2900.,.113),
    "ponant": (-139.,None,771.,-414.,771.,-.039),
    "levant": (139.,None,760.,415.,760.,-.039),
    "bassin": (-282.,24.034,-310.,-282.,-304.,-.064),
    "suruva": (0.,10.053,1700.,-24.,1714.,.387),
    "chateau": (0.,24.03,-320.,0.,130.,.066),
    "pont-nord": (0.,16.4,-3310.,0.,-3390.,.053),
    "garde": (0.,4.,-2882.,0.,-2900.,.112),
    "tour": (0.,13.,-4087.,0.,-4140.,.135),
    # L'entrée de la fourche est orientée selon l'axe local du premier degré.
    "branches": (-1350.,None,-1780.,-1375.08,-1817.13,.121),
    "chenes": (-2714.,None,-2930.,-2700.,-2930.,.156),
    "serres": (2080.,None,260.,2116.,260.,.095),
    "suspendu": (3690.,14.05,1230.,3700.48,1232.81,.057),
    "relais": (2470.,None,-3200.,2481.47,-3213.62,.105),
    "planches": (3895.,20.01,-260.,3895.,-298.,-.039),
}
VUES = {
    "interieur":"suruva",
    "mail":"chateau", "barbacane":"chateau",
    "sanctuaire":"chateau", "dalle":"ouest",
}


def appliquer(d, relief):
    preparer(d,relief,numero=8,parvis=23,poses=POSES,vues=VUES)


if __name__=="__main__":
    repositionner(8,"friben",appliquer)
