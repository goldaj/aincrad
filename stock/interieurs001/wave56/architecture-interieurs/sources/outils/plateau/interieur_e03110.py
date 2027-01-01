"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03110'
SCENE='E03110'
ROW={'origin': 'E03110', 'entrance_id': '103110', 'model': 'Cite6', 'sx': '1.224444435', 'sy': '0.974414408', 'sz': '0.864655164', 'shell_width': '20.374755393', 'shell_depth': '8.854068883', 'ground_storey_height': '3.927864479', 'upper_storey_height': '3.030428810', 'storeys': '2', 'door_width': '2.767244422', 'door_height': '2.671844307', 'door_local_x': '0.000000000', 'threshold_x': '2635.595876160', 'threshold_z': '1966.443292847', 'outward_x': '0.584108021', 'outward_z': '0.811675933'}
PROFILE=['Salle des maquettes de ponts de fontaines', 'Salle des maquettes de ponts de fontaines', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_de_fontaines', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:bottle']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
