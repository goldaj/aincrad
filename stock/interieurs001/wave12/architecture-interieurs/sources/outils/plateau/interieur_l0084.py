"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0084'
SCENE='L0084'
ROW={'origin': 'L0084', 'entrance_id': '300084', 'model': 'Logette1', 'sx': '1.357202841', 'sy': '0.986999989', 'sz': '1.290688815', 'shell_width': '12.659988102', 'shell_depth': '8.136502288', 'ground_storey_height': '3.996362954', 'upper_storey_height': '3.267956962', 'storeys': '2', 'door_width': '2.505396445', 'door_height': '2.839598967', 'door_local_x': '-4.081108943', 'threshold_x': '2270.014631655', 'threshold_z': '3772.393683964', 'outward_x': '0.550917613', 'outward_z': '-0.834559635'}
PROFILE=['Foyer de la table des flacons', 'Foyer de la table des flacons', 'voyageur préparant contenants de route', 'road_flasks', 'pots', 'réserve', 'sacs', '36543a', '67b587', '7e536d', 'ade0c2', '755754', 'vie']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
