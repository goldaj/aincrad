"""Les niveaux du bâtiment n'ont pas de rapport avec le rang du plateau."""
from math import cos,sin,pi

SOL,ETAGE,HOTEL,HAUT,TOIT=(12.08,17.28,22.48,27.68,32.88)
BAS=7.5
SALLE=(829.76,866.14,3571.19,3608.03)
DEPOT=(786.43,825.04,3506.96,3521.27)
CENTRE=(817.73,3515.08)


def vis(t,r=2.61):
    x,z=CENTRE
    a=pi-1.5*pi*t
    return x+r*cos(a),SOL+(BAS-SOL)*t,z+r*sin(a)


def chemins():
    seuil=[(830.,SOL,3589.5),(833.,SOL,3589.5)]
    hall=seuil+[(841.,SOL,3589.5),(850.,SOL,3589.5),(856.,SOL,3589.5)]
    gauche=[(834.13,SOL,3589.5),(834.13,SOL,3585.),(832.,SOL,3582.124),(832.,SOL,3577.25),
            (833.,SOL,3577.25),(849.,BAS,3577.25),(857.,BAS,3577.25)]
    droite=[(834.13,SOL,3589.5),(834.13,SOL,3594.),(832.,SOL,3596.93),(832.,SOL,3602.19),
            (833.,SOL,3602.19),(849.,ETAGE,3602.19),(851.52,ETAGE,3602.19)]
    haut=[droite[-1],(851.52,ETAGE,3605.964),(849.,ETAGE,3605.964),
          (833.,HOTEL,3605.964),(831.83,HOTEL,3605.964),(831.83,HOTEL,3602.19)]
    bain=[haut[-1],(831.83,HOTEL,3596.),(844.,HOTEL,3596.),(855.,HOTEL,3596.),
          (858.84,HOTEL,3596.),(858.84,HOTEL,3582.),(858.84,HOTEL,3580.91)]
    toit=[haut[-1],(833.,HOTEL,3602.19),(849.,HAUT,3602.19),(852.,HAUT,3602.19),
          (852.,HAUT,3598.72),(853.35,HAUT,3598.72),(853.35,HAUT,3589.5),(843.,HAUT,3589.5),(831.,HAUT,3589.5)]
    livraison=[(800.,SOL,3507.12),(800.,SOL,3510.9),(810.74,SOL,3510.9),(810.74,SOL,3515.),
               (810.74,SOL,3519.22),(812.8,SOL,3519.22),(812.8,SOL,3513.11),
               (815.12,SOL,3513.11),vis(0)]
    spirale=[vis(i/36) for i in range(37)]
    grilles=[vis(1.),(813.47,BAS,3512.47),(808.31,BAS,3512.47)]
    return dict(hall=hall,gauche=gauche,droite=droite,haut=haut,bain=bain,toit=toit,
                livraison=livraison,vis=spirale,grilles=grilles)
