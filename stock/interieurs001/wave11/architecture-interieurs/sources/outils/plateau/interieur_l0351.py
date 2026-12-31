"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0351'
SCENE='L0351'
ROW={'origin': 'L0351', 'entrance_id': '300351', 'model': 'Logette1', 'sx': '1.259251947', 'sy': '1.019600034', 'sz': '1.264595269', 'shell_width': '11.746302157', 'shell_depth': '7.972008577', 'ground_storey_height': '4.128360537', 'upper_storey_height': '3.375895712', 'storeys': '2', 'door_width': '2.324579093', 'door_height': '2.933389297', 'door_local_x': '-3.786570603', 'threshold_x': '3448.146543436', 'threshold_z': '2817.601265448', 'outward_x': '-0.382683025', 'outward_z': '-0.923879701'}
PROFILE=['Cabinet de franges et galons', 'Cabinet de franges et galons', 'artisan de franges ornementales', 'fringe_stock', 'textile', 'réserve', 'cordes', '544b36', '9c9b57', '678299', 'e3dfac', '6c5475', 'vie']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
