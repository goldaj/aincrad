"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0307'
SCENE='L0307'
ROW={'origin': 'L0307', 'entrance_id': '300307', 'model': 'Logette1', 'sx': '1.275776871', 'sy': '0.976100028', 'sz': '1.267450109', 'shell_width': '11.900446648', 'shell_depth': '7.990005485', 'ground_storey_height': '3.952229012', 'upper_storey_height': '3.231867191', 'storeys': '2', 'door_width': '2.355084103', 'door_height': '2.808239779', 'door_local_x': '-3.836261050', 'threshold_x': '2338.266535985', 'threshold_z': '4673.314138245', 'outward_x': '-0.382683077', 'outward_z': '0.923879680'}
PROFILE=['Logette : Porte-plumes', 'Porte-plumes', 'artisan voisin spécialisé en porte-plumes', 'quillstand', 'plumes', 'réserve', 'lettres', '4d4a6f', '6d67a6', '7e6e53', 'bcb6e3', '557554', 'atelier']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
