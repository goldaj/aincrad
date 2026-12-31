"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03784'
SCENE='E03784'
ROW={'origin': 'E03784', 'entrance_id': '103784', 'model': 'Rue2', 'sx': '0.891111088', 'sy': '0.994504213', 'sz': '0.887931054', 'shell_width': '14.828088506', 'shell_depth': '9.092413991', 'ground_storey_height': '3.800995103', 'upper_storey_height': '3.092908103', 'storeys': '2', 'door_width': '1.655684402', 'door_height': '2.654331745', 'door_local_x': '0.000000000', 'threshold_x': '917.558348083', 'threshold_z': '2111.759461975', 'outward_x': '0.578142476', 'outward_z': '0.815935829'}
PROFILE=['Salon des broderies narratives', 'Broderies narratives', 'drapier qui expose des récits brodés', 'cadres', 'textile', 'sieges', 'bobines', '665041', 'b78968', '755064', 'e5d4bd', '516966', 'galerie']
INDEX=20
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
