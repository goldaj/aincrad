"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04990'
SCENE='E04990'
ROW={'origin': 'E04990', 'entrance_id': '104990', 'model': 'Cite0', 'sx': '0.822222230', 'sy': '0.985663295', 'sz': '1.075000028', 'shell_width': '13.681777900', 'shell_depth': '11.008000286', 'ground_storey_height': '3.774104756', 'upper_storey_height': '3.065412847', 'storeys': '2', 'door_width': '1.858222239', 'door_height': '2.702688754', 'door_local_x': '0.000000000', 'threshold_x': '3292.214887695', 'threshold_z': '2319.164255981', 'outward_x': '-0.618682675', 'outward_z': '0.785640979'}
PROFILE=['Foyer des jardiniers de patios', 'Foyer des jardiniers de patios', 'occupants partagent herbier et lettres', 'foyer_des_jardiniers_de_patios', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:rake:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
