"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03326'
SCENE='E03326'
ROW={'origin': 'E03326', 'entrance_id': '103326', 'model': 'Cite9', 'sx': '1.032777770', 'sy': '1.038284302', 'sz': '0.886206869', 'shell_width': '17.185422097', 'shell_depth': '9.074758336', 'ground_storey_height': '3.880068436', 'upper_storey_height': '3.229064178', 'storeys': '3', 'door_width': '2.334077761', 'door_height': '2.846975555', 'door_local_x': '0.000000000', 'threshold_x': '4126.556688004', 'threshold_z': '2000.882994690', 'outward_x': '0.279158718', 'outward_z': '-0.960244974'}
PROFILE=['Atelier des registres des lecteurs', 'Atelier des registres des lecteurs', 'habitants tiennent carnets de prêt non canoniques', 'registres_lecteurs', 'volumes', 'effets', 'lettres', '574b41', '988776', '8a815f', 'e8e0d2', '463b33', 'shelf:ledgeropen:bookrest']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
