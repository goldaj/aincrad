"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01771'
SCENE='E01771'
ROW={'origin': 'E01771', 'entrance_id': '101771', 'model': 'Cite8', 'sx': '0.771666656', 'sy': '1.042807102', 'sz': '1.114655164', 'shell_width': '12.840533156', 'shell_depth': '11.414068877', 'ground_storey_height': '3.992908394', 'upper_storey_height': '3.243130088', 'storeys': '2', 'door_width': '1.743966643', 'door_height': '2.859377074', 'door_local_x': '0.000000000', 'threshold_x': '2566.375832481', 'threshold_z': '1699.238344727', 'outward_x': '-0.111122038', 'outward_z': '-0.993806768'}
PROFILE=['Foyer des semis de plantes à fleurs jaunes', 'Foyer des semis de plantes à fleurs jaunes', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs_jaunes', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
