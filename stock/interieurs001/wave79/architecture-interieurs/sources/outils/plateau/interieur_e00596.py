"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00596'
SCENE='E00596'
ROW={'origin': 'E00596', 'entrance_id': '100596', 'model': 'Cite1', 'sx': '1.264444389', 'sy': '1.039242148', 'sz': '1.162068991', 'shell_width': '21.040354627', 'shell_depth': '11.899586465', 'ground_storey_height': '3.883647909', 'upper_storey_height': '3.232043082', 'storeys': '3', 'door_width': '2.857644318', 'door_height': '2.849601971', 'door_local_x': '0.000000000', 'threshold_x': '3775.442622681', 'threshold_z': '1415.784958496', 'outward_x': '0.107999363', 'outward_z': '-0.994150963'}
PROFILE=['Remise des époussettes pour sols en carreaux', 'Remise des époussettes pour sols en carreaux', 'occupants partagent effets et formes', 'remise_des_époussettes_pour_sols_en_carreaux', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:tilemodel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
