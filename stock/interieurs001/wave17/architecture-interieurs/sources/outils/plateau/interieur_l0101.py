"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0101'
SCENE='L0101'
ROW={'origin': 'L0101', 'entrance_id': '300101', 'model': 'Logette3', 'sx': '1.374493961', 'sy': '1.077900052', 'sz': '1.265409426', 'shell_width': '12.821279664', 'shell_depth': '7.977141018', 'ground_storey_height': '4.364417311', 'upper_storey_height': '3.568927072', 'storeys': '3', 'door_width': '2.537315851', 'door_height': '3.101118450', 'door_local_x': '0.000000000', 'threshold_x': '2458.074835020', 'threshold_z': '2731.624292166', 'outward_x': '-0.363739279', 'outward_z': '0.931500798'}
PROFILE=['Foyer du courrier des voisins', 'Foyer du courrier des voisins', 'habitant prépare messages de quartier', 'neighbor_post', 'lettres', 'effets', 'plumes', '6a5546', 'ac9674', '927b64', 'ded9ca', '554437', 'chestdesk:memorybox:quillstand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
