"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04504'
SCENE='E04504'
ROW={'origin': 'E04504', 'entrance_id': '104504', 'model': 'Cite5', 'sx': '1.096666638', 'sy': '1.041870594', 'sz': '1.091379313', 'shell_width': '18.248532863', 'shell_depth': '11.175724169', 'ground_storey_height': '3.893470410', 'upper_storey_height': '3.240217547', 'storeys': '3', 'door_width': '2.478466603', 'door_height': '2.856809169', 'door_local_x': '0.000000000', 'threshold_x': '4904.284069214', 'threshold_z': '2240.449089050', 'outward_x': '0.607375839', 'outward_z': '0.794414621'}
PROFILE=['Cabinet des clochettes de service collectif', 'Cabinet des clochettes de service collectif', 'occupants partagent effets et formes', 'cabinet_des_clochettes_de_service_collectif', 'effets', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:bell:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
