"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02770'
SCENE='E02770'
ROW={'origin': 'E02770', 'entrance_id': '102770', 'model': 'Cite1', 'sx': '1.043888912', 'sy': '1.028345227', 'sz': '1.260344813', 'shell_width': '17.370311498', 'shell_depth': '12.905930880', 'ground_storey_height': '3.842926114', 'upper_storey_height': '3.198153657', 'storeys': '3', 'door_width': '2.359188941', 'door_height': '2.819722613', 'door_local_x': '0.000000000', 'threshold_x': '3148.788900452', 'threshold_z': '1891.378539429', 'outward_x': '0.652230710', 'outward_z': '-0.758020515'}
PROFILE=['Atelier des mosaïques de voyage', 'Atelier des mosaïques de voyage', 'occupants partagent graphique et carte', 'atelier_des_mosaïques_de_voyage', 'graphique', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:tilemodel:routeboard']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
