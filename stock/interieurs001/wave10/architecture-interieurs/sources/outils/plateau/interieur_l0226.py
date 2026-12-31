"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0226'
SCENE='L0226'
ROW={'origin': 'L0226', 'entrance_id': '300226', 'model': 'Logette4', 'sx': '1.352456225', 'sy': '1.050799966', 'sz': '1.231428987', 'shell_width': '12.615711663', 'shell_depth': '7.762928337', 'ground_storey_height': '4.254689062', 'upper_storey_height': '3.479198687', 'storeys': '3', 'door_width': '2.496634191', 'door_height': '3.023151502', 'door_local_x': '0.000000000', 'threshold_x': '2265.894023839', 'threshold_z': '4650.635322262', 'outward_x': '-0.382683064', 'outward_z': '0.923879685'}
PROFILE=['Logette des récits de récolte', 'Récits de récolte', 'voisinage qui documente les plantes et récoltes', 'harvest', 'herbier', 'échantillons', 'fruits', '3d4e57', '62819e', '917064', 'b6cae3', '687554', 'vie']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
