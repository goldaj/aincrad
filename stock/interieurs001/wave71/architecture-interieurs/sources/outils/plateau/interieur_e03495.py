"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03495'
SCENE='E03495'
ROW={'origin': 'E03495', 'entrance_id': '103495', 'model': 'Cite3', 'sx': '0.992222247', 'sy': '1.159238338', 'sz': '0.862068968', 'shell_width': '16.510578191', 'shell_depth': '8.827586234', 'ground_storey_height': '4.162824873', 'upper_storey_height': '3.605231233', 'storeys': '3', 'door_width': '2.242422278', 'door_height': '3.178631524', 'door_local_x': '0.000000000', 'threshold_x': '3054.682951660', 'threshold_z': '2037.009073792', 'outward_x': '0.299706904', 'outward_z': '-0.954031326'}
PROFILE=['Atelier des passerelles de service de repas', 'Atelier des passerelles de service de repas', 'occupants partagent carte et effets', 'atelier_des_passerelles_de_service_de_repas', 'carte', 'effets', 'effets', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bridge:breadboard']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
