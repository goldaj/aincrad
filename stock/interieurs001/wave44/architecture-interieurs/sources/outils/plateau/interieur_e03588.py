"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03588'
SCENE='E03588'
ROW={'origin': 'E03588', 'entrance_id': '103588', 'model': 'Cite1', 'sx': '1.172222204', 'sy': '1.034472704', 'sz': '1.103448307', 'shell_width': '19.505777468', 'shell_depth': '11.299310662', 'ground_storey_height': '3.865824495', 'upper_storey_height': '3.217210109', 'storeys': '3', 'door_width': '2.649222180', 'door_height': '2.836524154', 'door_local_x': '0.000000000', 'threshold_x': '3933.262770233', 'threshold_z': '2057.580347290', 'outward_x': '0.257132806', 'outward_z': '-0.966376076'}
PROFILE=['Cercle des jardiniers des balcons', 'Cercle des jardiniers des balcons', 'occupants partagent herbier et lettres', 'cercle_des_jardiniers_des_balcons', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:planter:ledgeropen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
