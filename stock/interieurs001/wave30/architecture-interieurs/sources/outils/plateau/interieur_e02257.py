"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02257'
SCENE='E02257'
ROW={'origin': 'E02257', 'entrance_id': '102257', 'model': 'Cite10', 'sx': '1.196666698', 'sy': '1.020853043', 'sz': '0.925862090', 'shell_width': '19.912533857', 'shell_depth': '9.480827802', 'ground_storey_height': '4.115058615', 'upper_storey_height': '3.174852962', 'storeys': '2', 'door_width': '2.704466738', 'door_height': '2.799179043', 'door_local_x': '0.000000000', 'threshold_x': '1658.289098358', 'threshold_z': '1798.876701050', 'outward_x': '-0.504376915', 'outward_z': '-0.863483600'}
PROFILE=['Atelier des notes de proportion', 'Atelier des notes de proportion', 'occupants partagent plans et volumes', 'atelier_des_notes_de_proportion', 'plans', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:measure:ledgeropen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
