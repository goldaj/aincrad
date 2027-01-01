"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00629'
SCENE='E00629'
ROW={'origin': 'E00629', 'entrance_id': '100629', 'model': 'Cite9', 'sx': '0.745555562', 'sy': '1.060413241', 'sz': '1.265517246', 'shell_width': '12.406044544', 'shell_depth': '12.958896604', 'ground_storey_height': '3.962764283', 'upper_storey_height': '3.297885181', 'storeys': '3', 'door_width': '1.684955569', 'door_height': '2.907653108', 'door_local_x': '0.000000000', 'threshold_x': '3291.525357132', 'threshold_z': '1425.687968140', 'outward_x': '0.107305278', 'outward_z': '-0.994226120'}
PROFILE=['Salle des maquettes de fontaines civiles', 'Salle des maquettes de fontaines civiles', 'occupants partagent maquette et plans', 'maquettes_de_fontaines_civiles', 'maquette', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:tilemodel:modelarch']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
