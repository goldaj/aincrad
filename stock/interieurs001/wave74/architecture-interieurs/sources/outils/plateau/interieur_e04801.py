"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04801'
SCENE='E04801'
ROW={'origin': 'E04801', 'entrance_id': '104801', 'model': 'Cite9', 'sx': '0.759999965', 'sy': '1.081586957', 'sz': '1.124137909', 'shell_width': '12.646399423', 'shell_depth': '11.511172191', 'ground_storey_height': '4.041890458', 'upper_storey_height': '3.363735436', 'storeys': '3', 'door_width': '1.717599922', 'door_height': '2.965711436', 'door_local_x': '0.000000000', 'threshold_x': '3315.538320007', 'threshold_z': '2277.896429443', 'outward_x': '0.675590210', 'outward_z': '-0.737277334'}
PROFILE=['Maison des garde-lumières pour pots de graines', 'Maison des garde-lumières pour pots de graines', 'occupants partagent effets et herbier', 'maison_des_garde-lumières_pour_pots_de_graines', 'effets', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:candlestand:seedbox']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
