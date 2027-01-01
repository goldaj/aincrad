"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02626'
SCENE='E02626'
ROW={'origin': 'E02626', 'entrance_id': '102626', 'model': 'Cite9', 'sx': '0.985555541', 'sy': '1.116351366', 'sz': '1.181896527', 'shell_width': '16.399644202', 'shell_depth': '12.102620432', 'ground_storey_height': '4.171805055', 'upper_storey_height': '3.471852748', 'storeys': '3', 'door_width': '2.227355523', 'door_height': '3.061035446', 'door_local_x': '0.000000000', 'threshold_x': '2748.564219360', 'threshold_z': '1866.777285156', 'outward_x': '-0.627283665', 'outward_z': '-0.778790860'}
PROFILE=['Maison des sculpteurs de jouets', 'Maison des sculpteurs de jouets', 'occupants partagent jetons et formes', 'maison_des_sculpteurs_de_jouets', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:top:modelarch']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
