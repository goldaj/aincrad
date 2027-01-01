"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03033'
SCENE='E03033'
ROW={'origin': 'E03033', 'entrance_id': '103033', 'model': 'Cite0', 'sx': '1.318333304', 'sy': '1.064577818', 'sz': '0.944827608', 'shell_width': '21.937066184', 'shell_depth': '9.675034706', 'ground_storey_height': '4.076268465', 'upper_storey_height': '3.310837014', 'storeys': '2', 'door_width': '2.979433268', 'door_height': '2.919072377', 'door_local_x': '0.000000000', 'threshold_x': '3923.849697189', 'threshold_z': '1952.029965210', 'outward_x': '-0.219165101', 'outward_z': '0.975687787'}
PROFILE=['Atelier des socles de clochettes', 'Atelier des socles de clochettes', 'occupants partagent formes et graphique', 'atelier_des_socles_de_clochettes', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bell:modelarch']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
