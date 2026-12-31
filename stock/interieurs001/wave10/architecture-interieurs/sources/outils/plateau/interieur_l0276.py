"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0276'
SCENE='L0276'
ROW={'origin': 'L0276', 'entrance_id': '300276', 'model': 'Logette5', 'sx': '1.325990220', 'sy': '1.100200057', 'sz': '1.233042721', 'shell_width': '12.368836769', 'shell_depth': '7.773101313', 'ground_storey_height': '4.454710031', 'upper_storey_height': '3.642762389', 'storeys': '2', 'door_width': '2.447777945', 'door_height': '3.165275564', 'door_local_x': '3.987252590', 'threshold_x': '3455.474280166', 'threshold_z': '3661.763908753', 'outward_x': '-0.707107163', 'outward_z': '0.707106399'}
PROFILE=['Foyer de la réparatrice de textiles', 'Réparatrice textiles', 'foyer qui héberge travaux de couture domestique', 'mending', 'textile', 'fils', 'cordes', '4c4360', '7f629e', '7c865c', 'ceb6e3', '547561', 'vie']
INDEX=16
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
