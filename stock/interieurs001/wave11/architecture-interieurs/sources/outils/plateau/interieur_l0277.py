"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0277'
SCENE='L0277'
ROW={'origin': 'L0277', 'entrance_id': '300277', 'model': 'Logette1', 'sx': '1.331302539', 'sy': '1.099400043', 'sz': '1.227898667', 'shell_width': '12.418390083', 'shell_depth': '7.740673199', 'ground_storey_height': '4.451470776', 'upper_storey_height': '3.640113544', 'storeys': '2', 'door_width': '2.457584487', 'door_height': '3.162973925', 'door_local_x': '-4.003226735', 'threshold_x': '3329.198507480', 'threshold_z': '3703.408500614', 'outward_x': '-0.138654833', 'outward_z': '0.990340768'}
PROFILE=['Logette du tourneur de jeux', 'Logette du tourneur de jeux', 'artisan de petites toupies et perles', 'turn_games', 'pions', 'réserve', 'jetons', '543639', 'a36a5b', '4f7769', 'e3b4ac', '545775', 'vie']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
