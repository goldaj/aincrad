"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0319'
SCENE='L0319'
ROW={'origin': 'L0319', 'entrance_id': '300319', 'model': 'Logette2', 'sx': '1.312623082', 'sy': '1.056599975', 'sz': '1.226618032', 'shell_width': '12.244148112', 'shell_depth': '7.732600073', 'ground_storey_height': '4.278173297', 'upper_storey_height': '3.498402516', 'storeys': '3', 'door_width': '2.423102210', 'door_height': '3.039838127', 'door_local_x': '3.947057609', 'threshold_x': '2404.890325466', 'threshold_z': '3175.399934028', 'outward_x': '0.983445268', 'outward_z': '0.181205423'}
PROFILE=['Logette de la lecture des plantes', 'Logette de la lecture des plantes', 'amateur de plantes ornementales', 'plant_reading', 'herbier', 'effets', 'volumes', '63503c', 'a48764', '6d795e', 'e8e0d2', '504033', 'desk:gardenlabel:bookrest']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
