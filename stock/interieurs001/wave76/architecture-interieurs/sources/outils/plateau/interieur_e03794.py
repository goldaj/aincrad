"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03794'
SCENE='E03794'
ROW={'origin': 'E03794', 'entrance_id': '103794', 'model': 'Cite7', 'sx': '1.102777788', 'sy': '1.091299057', 'sz': '0.994827582', 'shell_width': '18.350222388', 'shell_depth': '10.187034442', 'ground_storey_height': '3.918854914', 'upper_storey_height': '3.393940067', 'storeys': '3', 'door_width': '2.492277800', 'door_height': '2.992342014', 'door_local_x': '0.000000000', 'threshold_x': '3140.959501343', 'threshold_z': '2105.635434875', 'outward_x': '0.337588174', 'outward_z': '-0.941293910'}
PROFILE=['Cabinet des pots de jardin à lumière douce', 'Cabinet des pots de jardin à lumière douce', 'occupants partagent herbier et effets', 'cabinet_des_pots_de_jardin_à_lumière_douce', 'herbier', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:planter:candlestand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
