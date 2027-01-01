"""Choix de la cour des calfats. X vers l’est, Z vers la maison du chantier."""
from math import pi, sin

QUAI=3.
PONT=-2720.4
ARC=1.38
RAYON=8.4
HANGAR=(975.54,3.,-2731.63)
# Niveaux, hauteur de galerie, couleurs et distances appartiennent au quartier.
# Les deux logis de l'ouest regardent le canal, celui d'en face lève le bois.
LOGIS=(
    (951.57,-2746.79,-1,10.94,11.86,3,"df985e","387064",True),
    (951.51,-2733.62,-1,12.41,12.16,2,"ffebc5","2b6079",False),
    (974.94,-2746.88,1,11.29,12.54,3,"f6d69d","99433f",False),
)


def pont(x):
    return [x,round(QUAI+ARC*sin(pi*(.5+.5*(x-963.)/RAYON)),4),PONT]


def venelles():
    """Sortie du sous-sol, entrée dans le hangar et traverse derrière les logis."""
    def au_sol(*points):
        return [(x,QUAI,z) for x,z in points]
    ouest=(952.76,PONT)
    est=(973.46,PONT)
    yield "quai_des_calfats",[
        (961.81,1.48,-2683.),(963.,1.48,-2681.41),(963.,1.48,-2674.379),
        (963.,3.,-2669.018),*au_sol((963.,-2664.97),(962.37,-2660.12),(949.23,-2660.12),
        (944.36,-2665.04),(944.36,-2687.59),(944.36,-2706.77),(944.36,PONT),ouest),
        *(pont(963.+k*RAYON/6.) for k in range(-6,7)),*au_sol(est)]
    yield "sous_les_fermes",au_sol(est,(981.43,PONT),(984.79,-2723.15),
        (984.79,-2734.36),(982.42,-2734.36),(978.4,-2734.36),(972.89,-2734.36),
        (969.39,-2734.36),(966.75,-2734.36),(966.75,-2740.66),(966.75,-2751.52),
        (966.75,-2756.64))
    yield "venelle_des_rames",au_sol(ouest,(952.76,-2723.27),(955.77,-2724.6),
        (959.32,-2725.77),(959.32,-2734.74),(959.32,-2742.03),(959.32,-2750.49),
        (958.81,-2755.69),(944.65,-2755.69),(942.7,-2752.03),(942.7,-2734.62),(944.36,PONT))


def pignons(plan,registre,indices):
    """Retrouver l'orientation et l'étirement d'une maison après pose.
    Les ferrures et les jardinières gardent la hauteur des vrais appuis.
    """
    palazzi=registre["chantiers"]["Quais004"]["instances"]["palazzi"]
    instances={}
    for secteur in palazzi.values():
        for nom,series in secteur.items():
            for poses in series.values():
                for j in range(0,len(poses),7):
                    x,y,z,a,w,h,d=poses[j:j+7]
                    instances.setdefault((round(x,2),round(z,2)),[]).append(
                        (int(nom.removeprefix("Palazzo")),(x,y,z),a,(w,h,d)))
    for i in indices:
        genre,x,z,w,d,a=plan["batiments"][i]
        lots=instances.get((round(x,2),round(z,2)),[])
        if genre!="toit" or len(lots)!=1:
            raise ValueError(f"Vérifier la pose du palais {i}")
        k,centre,angle,taille=lots[0]
        if max(abs(w-11.*taille[0]),abs(d-12.*taille[2]))>.018:
            raise ValueError(f"Reprendre le gabarit du palais {i}")
        yield i,k,centre,angle,taille
