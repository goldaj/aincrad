"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04454'
SCENE='E04454'
ROW={'origin': 'E04454', 'entrance_id': '104454', 'model': 'Cite7', 'sx': '1.233333324', 'sy': '1.168911338', 'sz': '0.863793114', 'shell_width': '20.522666508', 'shell_depth': '8.845241485', 'ground_storey_height': '4.197560614', 'upper_storey_height': '3.635314261', 'storeys': '3', 'door_width': '2.787333312', 'door_height': '3.205154888', 'door_local_x': '0.000000000', 'threshold_x': '4465.509034424', 'threshold_z': '2231.778299255', 'outward_x': '-0.314489541', 'outward_z': '0.949260938'}
PROFILE=['Cabinet des pots et souvenirs botaniques', 'Cabinet des pots et souvenirs botaniques', 'occupants partagent herbier et effets', 'cabinet_des_pots_et_souvenirs_botaniques', 'herbier', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:planter:memorybox']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
