"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02694'
SCENE='E02694'
ROW={'origin': 'E02694', 'entrance_id': '102694', 'model': 'Cite5', 'sx': '0.815555547', 'sy': '1.091864228', 'sz': '1.042241379', 'shell_width': '13.570844295', 'shell_depth': '10.672551719', 'ground_storey_height': '4.080296621', 'upper_storey_height': '3.395697750', 'storeys': '3', 'door_width': '1.843155535', 'door_height': '2.993891714', 'door_local_x': '0.000000000', 'threshold_x': '2740.923082886', 'threshold_z': '1886.979292297', 'outward_x': '0.626467780', 'outward_z': '0.779447317'}
PROFILE=['Foyer des préparateurs de pains aux plantes', 'Foyer des préparateurs de pains aux plantes', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_aux_plantes', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
