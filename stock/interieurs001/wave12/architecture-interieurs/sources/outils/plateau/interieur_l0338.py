"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0338'
SCENE='L0338'
ROW={'origin': 'L0338', 'entrance_id': '300338', 'model': 'Logette3', 'sx': '1.244509380', 'sy': '0.959399998', 'sz': '1.285302834', 'shell_width': '11.608783498', 'shell_depth': '8.102549066', 'ground_storey_height': '3.884610593', 'upper_storey_height': '3.176573394', 'storeys': '3', 'door_width': '2.297364316', 'door_height': '2.760193795', 'door_local_x': '0.000000000', 'threshold_x': '2256.055224062', 'threshold_z': '4355.496264223', 'outward_x': '0.878400607', 'outward_z': '0.477925070'}
PROFILE=['Logette du lecteur de cartes anciennes', 'Logette du lecteur de cartes anciennes', 'amateur d’itinéraires', 'old_maps', 'carte', 'réserve', 'lettres', '4e5436', '83a65e', '856aa1', 'c7e0ad', '755470', 'vie']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
