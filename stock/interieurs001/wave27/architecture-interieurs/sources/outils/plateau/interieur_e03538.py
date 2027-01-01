"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03538'
SCENE='E03538'
ROW={'origin': 'E03538', 'entrance_id': '103538', 'model': 'Cite3', 'sx': '0.831111115', 'sy': '0.990946352', 'sz': '1.101724087', 'shell_width': '13.829688958', 'shell_depth': '11.281654648', 'ground_storey_height': '3.558488352', 'upper_storey_height': '3.081843156', 'storeys': '3', 'door_width': '1.878311120', 'door_height': '2.717174899', 'door_local_x': '0.000000000', 'threshold_x': '3896.640308685', 'threshold_z': '2046.050669556', 'outward_x': '0.271272469', 'outward_z': '-0.962502596'}
PROFILE=['Salle des bibliothèque des récits partagés', 'Salle des bibliothèque des récits partagés', 'occupants partagent volumes et souvenirs', 'bibliothèque_des_récits_partagés', 'volumes', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bookrest:memorybox']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
