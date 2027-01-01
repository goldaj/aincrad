"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01214'
SCENE='E01214'
ROW={'origin': 'E01214', 'entrance_id': '101214', 'model': 'Cite4', 'sx': '0.977222237', 'sy': '1.088188529', 'sz': '1.071551757', 'shell_width': '16.260978016', 'shell_depth': '10.972689994', 'ground_storey_height': '4.166673878', 'upper_storey_height': '3.384266325', 'storeys': '2', 'door_width': '2.208522255', 'door_height': '2.983812947', 'door_local_x': '0.000000000', 'threshold_x': '3838.904050598', 'threshold_z': '1591.597942505', 'outward_x': '-0.609868570', 'outward_z': '0.792502573'}
PROFILE=['Foyer des raccommodeurs de besaces', 'Foyer des raccommodeurs de besaces', 'occupants partagent formes et lettres', 'foyer_des_raccommodeurs_de_besaces', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:sewingbox:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
