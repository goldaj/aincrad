"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00904'
SCENE='E00904'
ROW={'origin': 'E00904', 'entrance_id': '100904', 'model': 'Cite9', 'sx': '0.998888905', 'sy': '1.077520967', 'sz': '0.903448283', 'shell_width': '16.621511374', 'shell_depth': '9.251310418', 'ground_storey_height': '4.026695852', 'upper_storey_height': '3.351090206', 'storeys': '3', 'door_width': '2.257488925', 'door_height': '2.954562490', 'door_local_x': '0.000000000', 'threshold_x': '1921.587040863', 'threshold_z': '1514.053559570', 'outward_x': '0.500906613', 'outward_z': '0.865501337'}
PROFILE=['Atelier des indicateurs de marées', 'Atelier des indicateurs de marées', 'occupants partagent carte et lettres', 'atelier_des_indicateurs_de_marées', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:routeboard:scale']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
