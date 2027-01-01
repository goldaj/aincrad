"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04936'
SCENE='E04936'
ROW={'origin': 'E04936', 'entrance_id': '104936', 'model': 'Cite4', 'sx': '1.313333289', 'sy': '1.037410855', 'sz': '0.882758604', 'shell_width': '21.853865929', 'shell_depth': '9.039448104', 'ground_storey_height': '3.972246165', 'upper_storey_height': '3.226347760', 'storeys': '2', 'door_width': '2.968133233', 'door_height': '2.844580565', 'door_local_x': '0.000000000', 'threshold_x': '945.970010147', 'threshold_z': '2302.074656067', 'outward_x': '-0.168145295', 'outward_z': '-0.985762223'}
PROFILE=['Atelier des rouleaux de tissu', 'Atelier des rouleaux de tissu', 'occupants partagent textile et formes', 'atelier_des_rouleaux_de_tissu', 'textile', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:shuttle:weavepanel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
