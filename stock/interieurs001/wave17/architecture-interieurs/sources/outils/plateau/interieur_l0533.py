"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0533'
SCENE='L0533'
ROW={'origin': 'L0533', 'entrance_id': '300533', 'model': 'Logette1', 'sx': '1.065107775', 'sy': '0.936800003', 'sz': '1.151269869', 'shell_width': '9.935325327', 'shell_depth': '7.257605257', 'ground_storey_height': '3.793103212', 'upper_storey_height': '3.101744810', 'storeys': '2', 'door_width': '1.966188953', 'door_height': '2.695173609', 'door_local_x': '-3.202779080', 'threshold_x': '2482.360637169', 'threshold_z': '4528.451881344', 'outward_x': '-0.527252370', 'outward_z': '0.849708738'}
PROFILE=['Foyer des objets de jardin partagés', 'Foyer des objets de jardin partagés', 'voisins prêtent petits accessoires de jardin', 'garden_share', 'herbier', 'effets', 'pots', '63503c', 'a48764', '87697e', 'e8e0d2', '504033', 'pairedplinth:planter:rake']
INDEX=12
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
