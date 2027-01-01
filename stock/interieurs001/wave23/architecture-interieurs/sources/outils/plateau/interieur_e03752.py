"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03752'
SCENE='E03752'
ROW={'origin': 'E03752', 'entrance_id': '103752', 'model': 'Cite3', 'sx': '1.390555562', 'sy': '0.961043775', 'sz': '1.232758585', 'shell_width': '23.138844548', 'shell_depth': '12.623447907', 'ground_storey_height': '3.451108196', 'upper_storey_height': '2.988846141', 'storeys': '3', 'door_width': '3.142655570', 'door_height': '2.635182031', 'door_local_x': '0.000000000', 'threshold_x': '4790.906983643', 'threshold_z': '2107.462542725', 'outward_x': '0.495458676', 'outward_z': '0.868631510'}
PROFILE=['Maison des règles et carnets', 'Maison des règles et carnets', 'couple organise lectures et loisirs de table', 'regles_carnets', 'volumes', 'effets', 'jetons', '574b41', '988776', '65766c', 'e8e0d2', '463b33', 'shelf:ledgeropen:gameboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
