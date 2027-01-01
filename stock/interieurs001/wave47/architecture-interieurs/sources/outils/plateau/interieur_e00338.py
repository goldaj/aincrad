"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00338'
SCENE='E00338'
ROW={'origin': 'E00338', 'entrance_id': '100338', 'model': 'Cite3', 'sx': '1.186666634', 'sy': '1.108193517', 'sz': '1.233620680', 'shell_width': '19.746132798', 'shell_depth': '12.632275763', 'ground_storey_height': '3.979522919', 'upper_storey_height': '3.446481837', 'storeys': '3', 'door_width': '2.681866594', 'door_height': '3.038666623', 'door_local_x': '0.000000000', 'threshold_x': '2506.310617676', 'threshold_z': '1348.448073730', 'outward_x': '-0.519220830', 'outward_z': '0.854640117'}
PROFILE=['Atelier des ornemanistes de tables', 'Atelier des ornemanistes de tables', 'occupants partagent formes et graphique', 'atelier_des_ornemanistes_de_tables', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:breadboard:tilemodel']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
