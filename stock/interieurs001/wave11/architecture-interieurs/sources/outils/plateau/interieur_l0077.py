"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0077'
SCENE='L0077'
ROW={'origin': 'L0077', 'entrance_id': '300077', 'model': 'Logette0', 'sx': '1.340523843', 'sy': '0.944899976', 'sz': '1.312444102', 'shell_width': '12.504406407', 'shell_depth': '8.273647619', 'ground_storey_height': '3.825900004', 'upper_storey_height': '3.128563821', 'storeys': '3', 'door_width': '2.474607014', 'door_height': '2.718477232', 'door_local_x': '0.000000000', 'threshold_x': '2193.329992197', 'threshold_z': '2790.099758959', 'outward_x': '-0.382683337', 'outward_z': '0.923879572'}
PROFILE=['Foyer du gardien des balances', 'Foyer du gardien des balances', 'artisan des balances domestiques', 'weigh_house', 'pots', 'réserve', 'formes', '505436', '8fb264', '5f638e', 'cee3ac', '755470', 'vie']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
