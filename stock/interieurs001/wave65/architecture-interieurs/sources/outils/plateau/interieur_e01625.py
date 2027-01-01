"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01625'
SCENE='E01625'
ROW={'origin': 'E01625', 'entrance_id': '101625', 'model': 'Cite0', 'sx': '1.364444417', 'sy': '1.053831577', 'sz': '1.011206903', 'shell_width': '22.704355091', 'shell_depth': '10.354758685', 'ground_storey_height': '4.035121109', 'upper_storey_height': '3.277416205', 'storeys': '2', 'door_width': '3.083644381', 'door_height': '2.889606185', 'door_local_x': '0.000000000', 'threshold_x': '3422.473368912', 'threshold_z': '1684.073419189', 'outward_x': '0.242091254', 'outward_z': '0.970253485'}
PROFILE=['Foyer des préparateurs de pains de fête de jardin nocturne', 'Foyer des préparateurs de pains de fête de jardin nocturne', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_de_fête_de_jardin_nocturne', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
