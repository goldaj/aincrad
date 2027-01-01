"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03847'
SCENE='E03847'
ROW={'origin': 'E03847', 'entrance_id': '103847', 'model': 'Cite0', 'sx': '1.346111065', 'sy': '1.032969713', 'sz': '1.091379308', 'shell_width': '22.399288129', 'shell_depth': '11.175724110', 'ground_storey_height': '3.955241032', 'upper_storey_height': '3.212535808', 'storeys': '2', 'door_width': '3.042211008', 'door_height': '2.832402954', 'door_local_x': '0.000000000', 'threshold_x': '1015.114345741', 'threshold_z': '2115.622098999', 'outward_x': '0.059829043', 'outward_z': '-0.998208638'}
PROFILE=['Atelier des cadres de semis', 'Atelier des cadres de semis', 'occupants partagent formes et herbier', 'atelier_des_cadres_de_semis', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:moulding:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
