"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00741'
SCENE='E00741'
ROW={'origin': 'E00741', 'entrance_id': '100741', 'model': 'Cite9', 'sx': '0.736666644', 'sy': '1.099840999', 'sz': '1.103448327', 'shell_width': '12.258132955', 'shell_depth': '11.299310872', 'ground_storey_height': '4.110105812', 'upper_storey_height': '3.420505506', 'storeys': '3', 'door_width': '1.664866615', 'door_height': '3.015764018', 'door_local_x': '0.000000000', 'threshold_x': '2127.619871902', 'threshold_z': '1471.999810791', 'outward_x': '0.118577278', 'outward_z': '0.992944827'}
PROFILE=['Atelier des flacons pour bains de rubans', 'Atelier des flacons pour bains de rubans', 'occupants partagent formes et effets', 'atelier_des_flacons_pour_bains_de_rubans', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:bottle:weavepanel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
