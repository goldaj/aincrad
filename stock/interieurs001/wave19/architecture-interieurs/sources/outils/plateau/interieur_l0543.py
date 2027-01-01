"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0543'
SCENE='L0543'
ROW={'origin': 'L0543', 'entrance_id': '300543', 'model': 'Logette0', 'sx': '1.029243867', 'sy': '0.974900007', 'sz': '1.179541893', 'shell_width': '9.600786788', 'shell_depth': '7.435832094', 'ground_storey_height': '3.947370129', 'upper_storey_height': '3.227893924', 'storeys': '3', 'door_width': '1.899984178', 'door_height': '2.804787321', 'door_local_x': '0.000000000', 'threshold_x': '2551.687741903', 'threshold_z': '3529.260888164', 'outward_x': '-0.865937965', 'outward_z': '0.500151418'}
PROFILE=['Foyer du collectionneur de carillons', 'Foyer du collectionneur de carillons', 'habitant conserve petits ornements suspendus', 'collection_carillons', 'souvenirs', 'effets', 'formes', '735741', 'b18b5f', '65766c', 'e3dac6', '59422f', 'pairedplinth:bell:rings']
INDEX=12
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
