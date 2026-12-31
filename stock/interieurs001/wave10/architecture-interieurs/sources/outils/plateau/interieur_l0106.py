"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0106'
SCENE='L0106'
ROW={'origin': 'L0106', 'entrance_id': '300106', 'model': 'Logette5', 'sx': '1.327230889', 'sy': '0.977299988', 'sz': '1.307873097', 'shell_width': '12.380409736', 'shell_depth': '8.244832006', 'ground_storey_height': '3.957087653', 'upper_storey_height': '3.235840261', 'storeys': '2', 'door_width': '2.450068222', 'door_height': '2.811692066', 'door_local_x': '3.990983284', 'threshold_x': '3011.424173602', 'threshold_z': '4253.495270583', 'outward_x': '0.035771714', 'outward_z': '-0.999359987'}
PROFILE=['Foyer du gardien des archives', 'Gardien des archives', 'foyer de gardien des documents communautaires', 'recordrack', 'dossiers', 'registres', 'lettres', '53573d', 'a2b570', '6e6c9d', 'd4e3b6', '75546f', 'vie']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
