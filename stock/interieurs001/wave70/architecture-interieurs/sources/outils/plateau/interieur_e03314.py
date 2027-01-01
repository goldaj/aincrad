"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03314'
SCENE='E03314'
ROW={'origin': 'E03314', 'entrance_id': '103314', 'model': 'Cite5', 'sx': '0.831111124', 'sy': '1.034737229', 'sz': '0.942241352', 'shell_width': '13.829689103', 'shell_depth': '9.648551442', 'ground_storey_height': '3.866813026', 'upper_storey_height': '3.218032783', 'storeys': '3', 'door_width': '1.878311140', 'door_height': '2.837249483', 'door_local_x': '0.000000000', 'threshold_x': '4435.927323608', 'threshold_z': '2006.590723267', 'outward_x': '-0.365364231', 'outward_z': '0.930864640'}
PROFILE=['Bureau des sonnettes de passage sur ponts', 'Bureau des sonnettes de passage sur ponts', 'occupants partagent carte et formes', 'bureau_des_sonnettes_de_passage_sur_ponts', 'carte', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bell:bridge']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
