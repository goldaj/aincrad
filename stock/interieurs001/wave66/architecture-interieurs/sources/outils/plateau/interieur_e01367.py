"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01367'
SCENE='E01367'
ROW={'origin': 'E01367', 'entrance_id': '101367', 'model': 'Cite7', 'sx': '0.729444455', 'sy': '1.051488280', 'sz': '0.838793117', 'shell_width': '12.137955734', 'shell_depth': '8.589241514', 'ground_storey_height': '3.775894415', 'upper_storey_height': '3.270128552', 'storeys': '3', 'door_width': '1.648544469', 'door_height': '2.883180865', 'door_local_x': '0.000000000', 'threshold_x': '1841.552521973', 'threshold_z': '1621.331264954', 'outward_x': '-0.483740699', 'outward_z': '-0.875211367'}
PROFILE=['Atelier des pochoirs pour tissage', 'Atelier des pochoirs pour tissage', 'occupants partagent formes et graphique', 'atelier_des_pochoirs_pour_tissage', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:weavepanel:breadboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
