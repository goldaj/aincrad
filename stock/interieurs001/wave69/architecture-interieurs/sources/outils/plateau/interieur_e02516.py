"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02516'
SCENE='E02516'
ROW={'origin': 'E02516', 'entrance_id': '102516', 'model': 'Cite9', 'sx': '1.335555520', 'sy': '0.990047097', 'sz': '0.984482753', 'shell_width': '22.223643859', 'shell_depth': '10.081103388', 'ground_storey_height': '3.699806002', 'upper_storey_height': '3.079046472', 'storeys': '3', 'door_width': '3.018355476', 'door_height': '2.714709141', 'door_local_x': '0.000000000', 'threshold_x': '3748.181811829', 'threshold_z': '1855.191967468', 'outward_x': '-0.394423130', 'outward_z': '0.918928939'}
PROFILE=['Bureau des poids de passementerie', 'Bureau des poids de passementerie', 'occupants partagent formes et lettres', 'bureau_des_poids_de_passementerie', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:scale:shuttle']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
