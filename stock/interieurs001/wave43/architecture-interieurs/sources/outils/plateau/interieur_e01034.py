"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01034'
SCENE='E01034'
ROW={'origin': 'E01034', 'entrance_id': '101034', 'model': 'Cite2', 'sx': '0.836666653', 'sy': '0.922827125', 'sz': '0.894827616', 'shell_width': '13.922133101', 'shell_depth': '9.163034791', 'ground_storey_height': '3.719916139', 'upper_storey_height': '2.869992357', 'storeys': '2', 'door_width': '1.890866635', 'door_height': '2.530391976', 'door_local_x': '0.000000000', 'threshold_x': '3780.420550537', 'threshold_z': '1545.785776062', 'outward_x': '-0.569566488', 'outward_z': '0.821945263'}
PROFILE=['Salon des herbiers de remparts', 'Salon des herbiers de remparts', 'occupants partagent herbier et lettres', 'salon_des_herbiers_de_remparts', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:herbariumopen:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
