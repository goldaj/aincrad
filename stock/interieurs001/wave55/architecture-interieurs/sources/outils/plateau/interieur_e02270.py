"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02270'
SCENE='E02270'
ROW={'origin': 'E02270', 'entrance_id': '102270', 'model': 'Cite10', 'sx': '0.947777805', 'sy': '0.949172199', 'sz': '0.894827596', 'shell_width': '15.771022676', 'shell_depth': '9.163034585', 'ground_storey_height': '3.826113133', 'upper_storey_height': '2.951925538', 'storeys': '2', 'door_width': '2.141977839', 'door_height': '2.602630169', 'door_local_x': '0.000000000', 'threshold_x': '1476.850303345', 'threshold_z': '1801.174061584', 'outward_x': '0.685437205', 'outward_z': '-0.728131745'}
PROFILE=['Salle des maquettes de ponts de cour', 'Salle des maquettes de ponts de cour', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_de_cour', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:slate']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
