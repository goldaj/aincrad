"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0083'
SCENE='L0083'
ROW={'origin': 'L0083', 'entrance_id': '300083', 'model': 'Logette0', 'sx': '1.359592501', 'sy': '0.936699986', 'sz': '1.288677097', 'shell_width': '12.682278853', 'shell_depth': '8.123820417', 'ground_storey_height': '3.792698245', 'upper_storey_height': '3.101413655', 'storeys': '3', 'door_width': '2.509807758', 'door_height': '2.694885861', 'door_local_x': '0.000000000', 'threshold_x': '3425.314909428', 'threshold_z': '3727.916544302', 'outward_x': '0.104875139', 'outward_z': '-0.994485397'}
PROFILE=['Logette des voisins à la collation', 'Logette des voisins à la collation', 'petit coin de collation partagé', 'neighbors_snack', 'pain', 'effets', 'tasses', '324e4f', '639bab', '9c6965', 'bcd8e8', '6f7556', 'vie']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
