"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00483'
SCENE='E00483'
ROW={'origin': 'E00483', 'entrance_id': '100483', 'model': 'Cite9', 'sx': '1.063333310', 'sy': '1.046115875', 'sz': '0.864655201', 'shell_width': '17.693866280', 'shell_depth': '8.854069255', 'ground_storey_height': '3.909335026', 'upper_storey_height': '3.253420372', 'storeys': '3', 'door_width': '2.403133281', 'door_height': '2.868449730', 'door_local_x': '0.000000000', 'threshold_x': '3796.930215302', 'threshold_z': '1392.573148804', 'outward_x': '-0.103834136', 'outward_z': '0.994594627'}
PROFILE=['Foyer des poseurs de fanaux', 'Foyer des poseurs de fanaux', 'occupants partagent formes et carte', 'foyer_des_poseurs_de_fanaux', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:candlestand:bridge']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
