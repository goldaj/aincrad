"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0062'
SCENE='L0062'
ROW={'origin': 'L0062', 'entrance_id': '300062', 'model': 'Logette0', 'sx': '1.386405522', 'sy': '0.984000027', 'sz': '1.281842263', 'shell_width': '12.932390709', 'shell_depth': '8.080733623', 'ground_storey_height': '3.984216110', 'upper_storey_height': '3.258024090', 'storeys': '3', 'door_width': '2.559304593', 'door_height': '2.830968078', 'door_local_x': '0.000000000', 'threshold_x': '2410.202452517', 'threshold_z': '3495.873764206', 'outward_x': '0.162982027', 'outward_z': '-0.986629038'}
PROFILE=['Foyer du voyageur à la fenêtre', 'Foyer du voyageur à la fenêtre', 'habitant prépare chemin du lendemain', 'tomorrow_route', 'carte', 'effets', 'sacs', '3c5237', '5ea85f', '7e567e', 'b8e3b6', '735156', 'vie']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
