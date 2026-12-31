"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0093'
SCENE='L0093'
ROW={'origin': 'L0093', 'entrance_id': '300093', 'model': 'Logette1', 'sx': '1.365134001', 'sy': '0.954299986', 'sz': '1.277929187', 'shell_width': '12.733969959', 'shell_depth': '8.056065594', 'ground_storey_height': '3.863960645', 'upper_storey_height': '3.159687255', 'storeys': '2', 'door_width': '2.520037365', 'door_height': '2.745521061', 'door_local_x': '-4.104957940', 'threshold_x': '2568.259055732', 'threshold_z': '4122.580278891', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des carnets d’observation', 'Logette des carnets d’observation', 'couple note plantes et paysages', 'couple_nature', 'herbier', 'effets', 'lettres', '3d4b61', '6c7bba', '796a4f', 'bcbee8', '5c7556', 'vie']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
