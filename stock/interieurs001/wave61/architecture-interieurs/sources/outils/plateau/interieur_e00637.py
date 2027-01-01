"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00637'
SCENE='E00637'
ROW={'origin': 'E00637', 'entrance_id': '100637', 'model': 'Cite4', 'sx': '1.068888870', 'sy': '0.983182490', 'sz': '1.186206902', 'shell_width': '17.786310804', 'shell_depth': '12.146758672', 'ground_storey_height': '3.764605754', 'upper_storey_height': '3.057697544', 'storeys': '2', 'door_width': '2.415688847', 'door_height': '2.695886387', 'door_local_x': '0.000000000', 'threshold_x': '2697.648403625', 'threshold_z': '1439.778029175', 'outward_x': '0.473934519', 'outward_z': '0.880560090'}
PROFILE=['Cercle des lecteurs de contes de voyage de jardin', 'Cercle des lecteurs de contes de voyage de jardin', 'occupants partagent lettres et carte', 'cercle_des_lecteurs_de_contes_de_voyage_de_jardin', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:bookrest:bridge']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
