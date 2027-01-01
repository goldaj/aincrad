"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02576'
SCENE='E02576'
ROW={'origin': 'E02576', 'entrance_id': '102576', 'model': 'Cite3', 'sx': '0.963333317', 'sy': '1.036473036', 'sz': '0.866379287', 'shell_width': '16.029866387', 'shell_depth': '8.871723894', 'ground_storey_height': '3.721974672', 'upper_storey_height': '3.223431141', 'storeys': '3', 'door_width': '2.177133295', 'door_height': '2.842009064', 'door_local_x': '0.000000000', 'threshold_x': '2982.229353180', 'threshold_z': '1857.606090393', 'outward_x': '-0.099319750', 'outward_z': '-0.995055570'}
PROFILE=['Salle des jeux de clochettes', 'Salle des jeux de clochettes', 'occupants partagent jetons et formes', 'salle_des_jeux_de_clochettes', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bell:gameboard']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
