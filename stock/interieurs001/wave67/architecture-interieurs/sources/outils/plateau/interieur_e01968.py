"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01968'
SCENE='E01968'
ROW={'origin': 'E01968', 'entrance_id': '101968', 'model': 'Cite5', 'sx': '1.304444392', 'sy': '1.053445816', 'sz': '1.165517230', 'shell_width': '21.705954676', 'shell_depth': '11.934896439', 'ground_storey_height': '3.936727015', 'upper_storey_height': '3.276216488', 'storeys': '3', 'door_width': '2.948044325', 'door_height': '2.888548428', 'door_local_x': '0.000000000', 'threshold_x': '3880.603331757', 'threshold_z': '1754.553709717', 'outward_x': '-0.398268850', 'outward_z': '0.917268730'}
PROFILE=['Salle de jeux des compagnons de marché', 'Salle de jeux des compagnons de marché', 'occupants partagent jetons et formes', 'salle_de_jeux_des_compagnons_de_marché', 'jetons', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:gameboard:rake']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
