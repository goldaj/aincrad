"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0389'
SCENE='L0389'
ROW={'origin': 'L0389', 'entrance_id': '300389', 'model': 'Logette3', 'sx': '1.233757125', 'sy': '1.094799995', 'sz': '1.240280693', 'shell_width': '11.508486460', 'shell_depth': '7.818729487', 'ground_storey_height': '4.432845181', 'upper_storey_height': '3.624882785', 'storeys': '3', 'door_width': '2.277515652', 'door_height': '3.149739587', 'door_local_x': '0.000000000', 'threshold_x': '2234.442725451', 'threshold_z': '4430.357755453', 'outward_x': '-0.514439585', 'outward_z': '0.857526625'}
PROFILE=['Foyer des jeux de table enfantins', 'Foyer des jeux de table enfantins', 'famille joue aux figures de bois', 'wood_game_family', 'jetons', 'effets', 'pions', '735741', 'b18b5f', '9a7567', 'e5dcc9', '59422f', 'pairedplinth:beadtray:top']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
