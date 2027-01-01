"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e03507'
SCENE='E03507'
ROW={'origin': 'E03507', 'entrance_id': '103507', 'model': 'Cite5', 'sx': '1.163888927', 'sy': '0.969863355', 'sz': '1.193103430', 'shell_width': '19.367111748', 'shell_depth': '12.217379121', 'ground_storey_height': '3.624379358', 'upper_storey_height': '3.016275035', 'storeys': '3', 'door_width': '2.630388975', 'door_height': '2.659365320', 'door_local_x': '0.000000000', 'threshold_x': '4389.153107910', 'threshold_z': '2038.782550659', 'outward_x': '0.329525844', 'outward_z': '-0.944146555'}
PROFILE=['Bibliothèque des notes de terrain', 'Bibliothèque des notes de terrain', 'dépositaires conservent descriptions de chemins', 'terrain_archives', 'carte', 'effets', 'volumes', '6a5546', 'ac9674', '6d795e', 'e5dcc9', '554437', 'framed:bookrest:slate']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
