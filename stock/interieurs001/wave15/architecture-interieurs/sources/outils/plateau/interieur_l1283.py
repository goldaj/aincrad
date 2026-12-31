"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l1283'
SCENE='L1283'
ROW={'origin': 'L1283', 'entrance_id': '301283', 'model': 'Logette5', 'sx': '1.583861709', 'sy': '1.026100039', 'sz': '1.459330201', 'shell_width': '14.774262018', 'shell_depth': '9.199617588', 'ground_storey_height': '4.154679060', 'upper_storey_height': '3.397417231', 'storeys': '2', 'door_width': '2.923808714', 'door_height': '2.952089814', 'door_local_x': '4.762672158', 'threshold_x': '2934.797074512', 'threshold_z': '4572.247093557', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer des tissus finement tissés', 'Foyer des tissus finement tissés', 'couple partage petit travail de textile', 'fine_weave_home', 'textile', 'effets', 'cordes', '735741', 'b18b5f', '6c8390', 'e9dfcf', '59422f', 'bench:loom:braidframe']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
