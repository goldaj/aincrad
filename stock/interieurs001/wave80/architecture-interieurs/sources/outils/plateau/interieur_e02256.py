"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02256'
SCENE='E02256'
ROW={'origin': 'E02256', 'entrance_id': '102256', 'model': 'Cite7', 'sx': '1.286666716', 'sy': '1.052499771', 'sz': '0.983620660', 'shell_width': '21.410134150', 'shell_depth': '10.072275560', 'ground_storey_height': '3.779526678', 'upper_storey_height': '3.273274288', 'storeys': '3', 'door_width': '2.907866778', 'door_height': '2.885954372', 'door_local_x': '0.000000000', 'threshold_x': '2478.423457336', 'threshold_z': '1807.612241211', 'outward_x': '0.131737362', 'outward_z': '0.991284655'}
PROFILE=['Atelier des carreaux aux plans de circulation', 'Atelier des carreaux aux plans de circulation', 'occupants partagent formes et carte', 'atelier_des_carreaux_aux_plans_de_circulation', 'formes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:tilemodel:routeboard']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
