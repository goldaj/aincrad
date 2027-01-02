"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02137'
SCENE='E02137'
ROW={'origin': 'E02137', 'entrance_id': '102137', 'model': 'Cite5', 'sx': '1.026111134', 'sy': '1.040634990', 'sz': '1.171551701', 'shell_width': '17.074489278', 'shell_depth': '11.996689422', 'ground_storey_height': '3.888852957', 'upper_storey_height': '3.236374818', 'storeys': '3', 'door_width': '2.319011164', 'door_height': '2.853421142', 'door_local_x': '0.000000000', 'threshold_x': '2504.268062096', 'threshold_z': '1785.719884033', 'outward_x': '0.053033116', 'outward_z': '0.998592754'}
PROFILE=['École des croquis de trames à la chandelle', 'École des croquis de trames à la chandelle', 'occupants partagent graphique et formes', 'école_des_croquis_de_trames_à_la_chandelle', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:slate:loom']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
