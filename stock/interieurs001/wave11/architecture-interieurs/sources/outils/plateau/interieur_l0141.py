"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0141'
SCENE='L0141'
ROW={'origin': 'L0141', 'entrance_id': '300141', 'model': 'Logette0', 'sx': '1.394477022', 'sy': '0.954500020', 'sz': '1.228688981', 'shell_width': '13.007681657', 'shell_depth': '7.745655334', 'ground_storey_height': '3.864770579', 'upper_storey_height': '3.160349565', 'storeys': '3', 'door_width': '2.574204582', 'door_height': '2.746096556', 'door_local_x': '0.000000000', 'threshold_x': '2311.906831976', 'threshold_z': '3035.438564259', 'outward_x': '0.337095702', 'outward_z': '-0.941470386'}
PROFILE=['Cabinet des profils de bois', 'Cabinet des profils de bois', 'artisan d’échantillons de moulures', 'wood_profiles', 'formes', 'réserve', 'plans', '3c5d43', '64b28c', '815782', 'ace3c5', '755c54', 'vie']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
