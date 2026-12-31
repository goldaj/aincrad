"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0342'
SCENE='L0342'
ROW={'origin': 'L0342', 'entrance_id': '300342', 'model': 'Logette4', 'sx': '1.265492405', 'sy': '0.961099982', 'sz': '1.260842799', 'shell_width': '11.804513153', 'shell_depth': '7.948353006', 'ground_storey_height': '3.891493828', 'upper_storey_height': '3.182202041', 'storeys': '3', 'door_width': '2.336098979', 'door_height': '2.765084649', 'door_local_x': '0.000000000', 'threshold_x': '2702.940867338', 'threshold_z': '3454.090436239', 'outward_x': '-0.871299285', 'outward_z': '-0.490752030'}
PROFILE=['Foyer des provisions de table', 'Foyer des provisions de table', 'famille prépare petits repas et provisions', 'food_arrivals', 'pain', 'effets', 'pots', '63503c', 'a48764', '627e78', 'e5dcc9', '504033', 'counter:breadboard:seedbox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
