"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03649'
SCENE='E03649'
ROW={'origin': 'E03649', 'entrance_id': '103649', 'model': 'Cite4', 'sx': '1.043888886', 'sy': '1.067581415', 'sz': '1.003448275', 'shell_width': '17.370311056', 'shell_depth': '10.275310338', 'ground_storey_height': '4.087769239', 'upper_storey_height': '3.320178201', 'storeys': '2', 'door_width': '2.359188881', 'door_height': '2.927308240', 'door_local_x': '0.000000000', 'threshold_x': '4783.592171936', 'threshold_z': '2084.994088745', 'outward_x': '0.508440399', 'outward_z': '0.861097184'}
PROFILE=['Foyer des herboristes des cours de danse nocturne', 'Foyer des herboristes des cours de danse nocturne', 'occupants partagent herbier et lettres', 'foyer_des_herboristes_des_cours_de_danse_nocturne', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:herbbox:quillstand']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
