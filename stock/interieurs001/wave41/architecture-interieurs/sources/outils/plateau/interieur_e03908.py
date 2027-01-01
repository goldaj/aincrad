"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03908'
SCENE='E03908'
ROW={'origin': 'E03908', 'entrance_id': '103908', 'model': 'Cite3', 'sx': '1.412777740', 'sy': '1.129344702', 'sz': '1.156896524', 'shell_width': '23.508621591', 'shell_depth': '11.846620402', 'ground_storey_height': '4.055476824', 'upper_storey_height': '3.512262022', 'storeys': '3', 'door_width': '3.192877692', 'door_height': '3.096663172', 'door_local_x': '0.000000000', 'threshold_x': '1352.255746460', 'threshold_z': '2138.165293579', 'outward_x': '-0.441349268', 'outward_z': '0.897335402'}
PROFILE=['Maison des apprentis au métier', 'Maison des apprentis au métier', 'occupants partagent formes et lettres', 'maison_des_apprentis_au_métier', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:bookrest']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
