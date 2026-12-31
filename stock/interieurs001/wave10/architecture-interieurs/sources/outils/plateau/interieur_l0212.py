"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0212'
SCENE='L0212'
ROW={'origin': 'L0212', 'entrance_id': '300212', 'model': 'Logette1', 'sx': '1.282084155', 'sy': '0.970899999', 'sz': '1.308431837', 'shell_width': '11.959280996', 'shell_depth': '8.248354301', 'ground_storey_height': '3.931174097', 'upper_storey_height': '3.214649897', 'storeys': '2', 'door_width': '2.366727350', 'door_height': '2.793279298', 'door_local_x': '-3.855227054', 'threshold_x': '3372.262189231', 'threshold_z': '2795.848919787', 'outward_x': '-0.984655889', 'outward_z': '0.174507248'}
PROFILE=['Foyer des copistes de recettes', 'Copistes de recettes', 'petite amicale de cuisine qui échange ses recettes', 'recipe', 'recettes', 'recueils', 'tasses', '3d574c', '67a696', 'a8748d', 'b6e3db', '756a54', 'vie']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
