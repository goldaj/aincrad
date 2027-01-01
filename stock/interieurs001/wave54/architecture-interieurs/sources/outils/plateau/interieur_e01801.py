"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01801'
SCENE='E01801'
ROW={'origin': 'E01801', 'entrance_id': '101801', 'model': 'Cite3', 'sx': '1.407777722', 'sy': '1.123404980', 'sz': '0.890517243', 'shell_width': '23.425421302', 'shell_depth': '9.118896568', 'ground_storey_height': '4.034147282', 'upper_storey_height': '3.493789487', 'storeys': '3', 'door_width': '3.181577653', 'door_height': '3.080376454', 'door_local_x': '0.000000000', 'threshold_x': '1833.105139008', 'threshold_z': '1715.309708557', 'outward_x': '0.437586646', 'outward_z': '0.899176249'}
PROFILE=['Maison des conservateurs de plantes sèches', 'Maison des conservateurs de plantes sèches', 'occupants partagent formes et herbier', 'maison_des_conservateurs_de_plantes_sèches', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bottle:planter']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
