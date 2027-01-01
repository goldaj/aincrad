"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01645'
SCENE='E01645'
ROW={'origin': 'E01645', 'entrance_id': '101645', 'model': 'Cite0', 'sx': '0.871666674', 'sy': '0.951843441', 'sz': '1.057758595', 'shell_width': '14.504533455', 'shell_depth': '10.831448018', 'ground_storey_height': '3.644608534', 'upper_storey_height': '2.960233100', 'storeys': '2', 'door_width': '1.969966683', 'door_height': '2.609954714', 'door_local_x': '0.000000000', 'threshold_x': '2577.843660336', 'threshold_z': '1677.708596191', 'outward_x': '-0.039957401', 'outward_z': '-0.999201384'}
PROFILE=['Foyer des préparateurs de pains aux fruits frais', 'Foyer des préparateurs de pains aux fruits frais', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_aux_fruits_frais', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
