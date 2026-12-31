"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0232'
SCENE='L0232'
ROW={'origin': 'L0232', 'entrance_id': '300232', 'model': 'Logette1', 'sx': '1.306149721', 'sy': '0.945900023', 'sz': '1.270592332', 'shell_width': '12.183764599', 'shell_depth': '8.009814060', 'ground_storey_height': '3.829949193', 'upper_storey_height': '3.131874976', 'storeys': '2', 'door_width': '2.411152385', 'door_height': '2.721354366', 'door_local_x': '-3.927592211', 'threshold_x': '2537.809106172', 'threshold_z': '4256.056986821', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer du petit écrivain', 'Foyer du petit écrivain', 'foyer d’apprenti écrivain', 'writer_home', 'manuscrit', 'réserve', 'plumes', '4f3c5d', '94579c', '69774f', 'd9ace3', '547568', 'vie']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
