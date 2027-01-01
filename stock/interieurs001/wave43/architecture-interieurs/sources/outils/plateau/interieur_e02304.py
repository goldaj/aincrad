"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02304'
SCENE='E02304'
ROW={'origin': 'E02304', 'entrance_id': '102304', 'model': 'Cite11', 'sx': '0.941111088', 'sy': '1.056924820', 'sz': '1.116379323', 'shell_width': '15.660088496', 'shell_depth': '11.431724267', 'ground_storey_height': '3.795417028', 'upper_storey_height': '3.287036190', 'storeys': '3', 'door_width': '2.126911058', 'door_height': '2.898087856', 'door_local_x': '0.000000000', 'threshold_x': '2161.315542297', 'threshold_z': '1805.717915039', 'outward_x': '0.545078086', 'outward_z': '-0.838385281'}
PROFILE=['Maison des lecteurs de veillée', 'Maison des lecteurs de veillée', 'occupants partagent lettres et formes', 'maison_des_lecteurs_de_veillée', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:ledgeropen:bookrest']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
