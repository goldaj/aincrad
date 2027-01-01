"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03327'
SCENE='E03327'
ROW={'origin': 'E03327', 'entrance_id': '103327', 'model': 'Cite0', 'sx': '1.191111163', 'sy': '1.024873853', 'sz': '1.074137898', 'shell_width': '19.820089758', 'shell_depth': '10.999172080', 'ground_storey_height': '3.924241982', 'upper_storey_height': '3.187357682', 'storeys': '2', 'door_width': '2.691911229', 'door_height': '2.810204104', 'door_local_x': '0.000000000', 'threshold_x': '3806.035471039', 'threshold_z': '2000.735509644', 'outward_x': '0.301038666', 'outward_z': '-0.953611934'}
PROFILE=['Salle des poteries de cuisine', 'Salle des poteries de cuisine', 'occupants partagent tasses et formes', 'salle_des_poteries_de_cuisine', 'tasses', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bottle:breadboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
