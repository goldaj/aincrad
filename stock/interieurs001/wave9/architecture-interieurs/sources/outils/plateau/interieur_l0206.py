"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0206'
SCENE='L0206'
ROW={'origin': 'L0206', 'entrance_id': '300206', 'model': 'Logette1', 'sx': '1.265192893', 'sy': '1.066799998', 'sz': '1.326720610', 'shell_width': '11.801719306', 'shell_depth': '8.363646728', 'ground_storey_height': '4.319473193', 'upper_storey_height': '3.532174794', 'storeys': '2', 'door_width': '2.335546081', 'door_height': '3.069183595', 'door_local_x': '-3.804435029', 'threshold_x': '3493.373625910', 'threshold_z': '3311.536292809', 'outward_x': '-0.929132617', 'outward_z': '0.369746644'}
PROFILE=['Logette : Minces moulures', 'Minces moulures', 'artisan voisin spécialisé en minces moulures', 'moulding', 'formes', 'réserve', 'boites', '4a6f4d', '75bd7c', '785b8a', 'b6e3bd', '755455', 'atelier']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
