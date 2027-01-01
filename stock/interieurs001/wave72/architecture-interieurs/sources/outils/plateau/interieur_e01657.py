"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01657'
SCENE='E01657'
ROW={'origin': 'E01657', 'entrance_id': '101657', 'model': 'Cite0', 'sx': '1.036111092', 'sy': '1.039665461', 'sz': '1.037068977', 'shell_width': '17.240888569', 'shell_depth': '10.619586321', 'ground_storey_height': '3.980879049', 'upper_storey_height': '3.233359582', 'storeys': '2', 'door_width': '2.341611068', 'door_height': '2.850762693', 'door_local_x': '0.000000000', 'threshold_x': '2166.510663757', 'threshold_z': '1680.106708069', 'outward_x': '0.538770805', 'outward_z': '-0.842452385'}
PROFILE=['Remise des époussettes à étiquettes de stock', 'Remise des époussettes à étiquettes de stock', 'occupants partagent effets et lettres', 'remise_des_époussettes_à_étiquettes_de_stock', 'effets', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:gardenlabel']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
