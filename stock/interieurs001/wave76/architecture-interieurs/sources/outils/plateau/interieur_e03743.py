"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03743'
SCENE='E03743'
ROW={'origin': 'E03743', 'entrance_id': '103743', 'model': 'Cite11', 'sx': '1.053888908', 'sy': '1.150127292', 'sz': '0.919827600', 'shell_width': '17.536711425', 'shell_depth': '9.419034629', 'ground_storey_height': '4.130107104', 'upper_storey_height': '3.576895877', 'storeys': '3', 'door_width': '2.381788932', 'door_height': '3.153649034', 'door_local_x': '0.000000000', 'threshold_x': '4837.347752533', 'threshold_z': '2096.214331665', 'outward_x': '-0.040829350', 'outward_z': '-0.999166134'}
PROFILE=['Bureau des pesées des cadres gravés', 'Bureau des pesées des cadres gravés', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_cadres_gravés', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:scale:moulding']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
