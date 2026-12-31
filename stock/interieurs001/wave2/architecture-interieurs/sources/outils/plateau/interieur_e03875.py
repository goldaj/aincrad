"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03875'
SCENE='E03875'
ROW={'origin': 'E03875', 'entrance_id': '103875', 'model': 'Rue5', 'sx': '0.891111130', 'sy': '1.056448460', 'sz': '1.256034499', 'shell_width': '14.828089199', 'shell_depth': '12.861793275', 'ground_storey_height': '4.163463379', 'upper_storey_height': '3.285554709', 'storeys': '2', 'door_width': '1.655684479', 'door_height': '2.819660939', 'door_local_x': '0.000000000', 'threshold_x': '4088.843916168', 'threshold_z': '2132.795001221', 'outward_x': '-0.268415473', 'outward_z': '0.963303241'}
PROFILE=['Fruitier des paniers suspendus', 'Paniers de fruits', 'fruitier de paniers variés', 'fruit_suspendu', 'fruits', 'réserve', 'tasses', '705037', 'c5a579', '6a8250', 'e9dbb9', '94695a', 'galerie']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
