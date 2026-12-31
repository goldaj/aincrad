"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0278'
SCENE='L0278'
ROW={'origin': 'L0278', 'entrance_id': '300278', 'model': 'Logette3', 'sx': '1.234633844', 'sy': '1.028699994', 'sz': '1.324014271', 'shell_width': '11.516664493', 'shell_depth': '8.346585964', 'ground_storey_height': '4.165206276', 'upper_storey_height': '3.406025680', 'storeys': '3', 'door_width': '2.279134075', 'door_height': '2.959569883', 'door_local_x': '0.000000000', 'threshold_x': '3090.856679129', 'threshold_z': '4131.873967599', 'outward_x': '0.991467651', 'outward_z': '-0.130352970'}
PROFILE=['Foyer de la collection de bois', 'Foyer de la collection de bois', 'collectionneur de modèles de bois', 'wood_collection', 'maquette', 'réserve', 'formes', '666441', 'acbd6c', '6d6295', 'd6e0ad', '715475', 'vie']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
