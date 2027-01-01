"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03522'
SCENE='E03522'
ROW={'origin': 'E03522', 'entrance_id': '103522', 'model': 'Cite9', 'sx': '1.431666673', 'sy': '1.112130880', 'sz': '1.007758615', 'shell_width': '23.822933443', 'shell_depth': '10.319448220', 'ground_storey_height': '4.156033100', 'upper_storey_height': '3.458727038', 'storeys': '3', 'door_width': '3.235566682', 'door_height': '3.049462874', 'door_local_x': '0.000000000', 'threshold_x': '925.626040039', 'threshold_z': '2043.705174561', 'outward_x': '-0.545370715', 'outward_z': '-0.838194955'}
PROFILE=['Bureau des registres des cloches de porte', 'Bureau des registres des cloches de porte', 'occupants partagent lettres et carte', 'bureau_des_registres_des_cloches_de_porte', 'lettres', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:bell:ledgeropen']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
