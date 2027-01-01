"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03006'
SCENE='E03006'
ROW={'origin': 'E03006', 'entrance_id': '103006', 'model': 'Cite1', 'sx': '1.286111064', 'sy': '0.997938991', 'sz': '0.874999979', 'shell_width': '21.400888098', 'shell_depth': '8.959999780', 'ground_storey_height': '3.729298008', 'upper_storey_height': '3.103590261', 'storeys': '3', 'door_width': '2.906611004', 'door_height': '2.736348712', 'door_local_x': '0.000000000', 'threshold_x': '4759.998316650', 'threshold_z': '1946.460117493', 'outward_x': '-0.094108319', 'outward_z': '0.995561964'}
PROFILE=['Salle des jeux de clochettes', 'Salle des jeux de clochettes', 'occupants partagent formes et jetons', 'salle_des_jeux_de_clochettes', 'formes', 'effets', 'jetons', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bell:top']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
