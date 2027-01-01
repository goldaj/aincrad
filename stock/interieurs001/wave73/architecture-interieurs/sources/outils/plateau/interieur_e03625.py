"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03625'
SCENE='E03625'
ROW={'origin': 'E03625', 'entrance_id': '103625', 'model': 'Cite7', 'sx': '0.742777760', 'sy': '0.992627263', 'sz': '0.975862087', 'shell_width': '12.359821924', 'shell_depth': '9.992827769', 'ground_storey_height': '3.564524502', 'upper_storey_height': '3.087070788', 'storeys': '3', 'door_width': '1.678677737', 'door_height': '2.721783955', 'door_local_x': '0.000000000', 'threshold_x': '3843.682307663', 'threshold_z': '2069.451320190', 'outward_x': '0.224610937', 'outward_z': '-0.974448525'}
PROFILE=['Remise des époussettes de plaques ornementales', 'Remise des époussettes de plaques ornementales', 'occupants partagent effets et formes', 'remise_des_époussettes_de_plaques_ornementales', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:tilemodel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
