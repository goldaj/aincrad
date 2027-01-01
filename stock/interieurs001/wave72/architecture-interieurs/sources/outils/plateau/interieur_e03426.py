"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03426'
SCENE='E03426'
ROW={'origin': 'E03426', 'entrance_id': '103426', 'model': 'Cite0', 'sx': '0.794444448', 'sy': '1.075968027', 'sz': '0.949137914', 'shell_width': '13.219555614', 'shell_depth': '9.719172239', 'ground_storey_height': '4.119881576', 'upper_storey_height': '3.346260564', 'storeys': '2', 'door_width': '1.795444452', 'door_height': '2.950304330', 'door_local_x': '0.000000000', 'threshold_x': '1209.881545296', 'threshold_z': '2030.456333923', 'outward_x': '-0.073760377', 'outward_z': '0.997275993'}
PROFILE=['Atelier des passerelles à reliefs géométriques', 'Atelier des passerelles à reliefs géométriques', 'occupants partagent formes et graphique', 'atelier_des_passerelles_à_reliefs_géométriques', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:bridge:tilemodel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
