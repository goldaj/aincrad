"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03307'
SCENE='E03307'
ROW={'origin': 'E03307', 'entrance_id': '103307', 'model': 'Cite9', 'sx': '0.716666667', 'sy': '0.936449826', 'sz': '1.224137984', 'shell_width': '11.925333333', 'shell_depth': '12.535172952', 'ground_storey_height': '3.499512999', 'upper_storey_height': '2.912358958', 'storeys': '3', 'door_width': '1.619666667', 'door_height': '2.567745422', 'door_local_x': '0.000000000', 'threshold_x': '3786.147414703', 'threshold_z': '1994.720149536', 'outward_x': '0.299540391', 'outward_z': '-0.954083620'}
PROFILE=['Salle des souvenirs de voyage', 'Salle des souvenirs de voyage', 'occupants partagent souvenirs et lettres', 'salle_des_souvenirs_de_voyage', 'souvenirs', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:memorybox:bottle']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
