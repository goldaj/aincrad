"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01793'
SCENE='E01793'
ROW={'origin': 'E01793', 'entrance_id': '101793', 'model': 'Cite8', 'sx': '1.321666712', 'sy': '1.088220954', 'sz': '0.868965519', 'shell_width': '21.992534094', 'shell_depth': '8.898206913', 'ground_storey_height': '4.166798033', 'upper_storey_height': '3.384367167', 'storeys': '2', 'door_width': '2.986966770', 'door_height': '2.983901856', 'door_local_x': '0.000000000', 'threshold_x': '4218.028817139', 'threshold_z': '1713.921088257', 'outward_x': '-0.382360912', 'outward_z': '0.924013059'}
PROFILE=['Maison des réunions de clochettes', 'Maison des réunions de clochettes', 'occupants partagent lettres et formes', 'maison_des_réunions_de_clochettes', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bell:ledgeropen']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
