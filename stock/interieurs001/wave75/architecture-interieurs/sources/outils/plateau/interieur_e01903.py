"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01903'
SCENE='E01903'
ROW={'origin': 'E01903', 'entrance_id': '101903', 'model': 'Cite7', 'sx': '0.887777773', 'sy': '1.073058844', 'sz': '1.245689679', 'shell_width': '14.772622142', 'shell_depth': '12.755862312', 'ground_storey_height': '3.853354307', 'upper_storey_height': '3.337213004', 'storeys': '3', 'door_width': '2.006377767', 'door_height': '2.942327349', 'door_local_x': '0.000000000', 'threshold_x': '3708.468813477', 'threshold_z': '1739.203361206', 'outward_x': '-0.407852442', 'outward_z': '0.913047855'}
PROFILE=['Cabinet des écritoires pour jardiniers', 'Cabinet des écritoires pour jardiniers', 'occupants partagent lettres et herbier', 'cabinet_des_écritoires_pour_jardiniers', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:rake']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
