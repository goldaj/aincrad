"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04393'
SCENE='E04393'
ROW={'origin': 'E04393', 'entrance_id': '104393', 'model': 'Cite4', 'sx': '1.030555573', 'sy': '1.025229692', 'sz': '0.997413797', 'shell_width': '17.148444732', 'shell_depth': '10.213517278', 'ground_storey_height': '3.925604492', 'upper_storey_height': '3.188464344', 'storeys': '2', 'door_width': '2.329055595', 'door_height': '2.811179817', 'door_local_x': '0.000000000', 'threshold_x': '3331.116165924', 'threshold_z': '2223.024042358', 'outward_x': '-0.298374536', 'outward_z': '0.954448865'}
PROFILE=['Foyer des repas autour des maquettes', 'Foyer des repas autour des maquettes', 'occupants partagent effets et formes', 'foyer_des_repas_autour_des_maquettes', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:modelarch']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
