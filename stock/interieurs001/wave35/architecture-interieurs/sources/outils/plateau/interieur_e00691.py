"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00691'
SCENE='E00691'
ROW={'origin': 'E00691', 'entrance_id': '100691', 'model': 'Cite9', 'sx': '0.988888860', 'sy': '0.989634335', 'sz': '1.019827552', 'shell_width': '16.455110630', 'shell_depth': '10.443034138', 'ground_storey_height': '3.698263510', 'upper_storey_height': '3.077762782', 'storeys': '3', 'door_width': '2.234888824', 'door_height': '2.713577347', 'door_local_x': '0.000000000', 'threshold_x': '1686.026339417', 'threshold_z': '1447.403696289', 'outward_x': '-0.559916151', 'outward_z': '-0.828549277'}
PROFILE=['Maison des petits bougeoirs', 'Maison des petits bougeoirs', 'occupants partagent formes et volumes', 'maison_des_petits_bougeoirs', 'formes', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:candlestand:ledgeropen']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
