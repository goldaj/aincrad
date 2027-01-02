"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00694'
SCENE='E00694'
ROW={'origin': 'E00694', 'entrance_id': '100694', 'model': 'Cite7', 'sx': '1.074999987', 'sy': '1.134361625', 'sz': '1.076724110', 'shell_width': '17.887999787', 'shell_depth': '11.025654883', 'ground_storey_height': '4.073492594', 'upper_storey_height': '3.527864653', 'storeys': '3', 'door_width': '2.429499971', 'door_height': '3.110419575', 'door_local_x': '0.000000000', 'threshold_x': '2035.252627869', 'threshold_z': '1447.148343201', 'outward_x': '0.484809604', 'outward_z': '-0.874619716'}
PROFILE=['Remise des époussettes des arpenteurs', 'Remise des époussettes des arpenteurs', 'occupants partagent effets et carte', 'remise_des_époussettes_des_arpenteurs', 'effets', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:duster:routeboard']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
