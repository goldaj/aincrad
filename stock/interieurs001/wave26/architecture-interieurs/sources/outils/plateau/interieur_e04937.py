"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04937'
SCENE='E04937'
ROW={'origin': 'E04937', 'entrance_id': '104937', 'model': 'Cite4', 'sx': '1.218888907', 'sy': '1.038344264', 'sz': '0.895689639', 'shell_width': '20.282311406', 'shell_depth': '9.171861906', 'ground_storey_height': '3.975820187', 'upper_storey_height': '3.229250661', 'storeys': '2', 'door_width': '2.754688929', 'door_height': '2.847139972', 'door_local_x': '0.000000000', 'threshold_x': '2392.683412476', 'threshold_z': '2310.173458862', 'outward_x': '-0.618545557', 'outward_z': '0.785748938'}
PROFILE=['Maison des collections de carreaux peints', 'Maison des collections de carreaux peints', 'occupants partagent graphique et formes', 'collections_de_carreaux_peints', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:tilemodel:slate']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
