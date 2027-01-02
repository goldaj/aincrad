"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03101'
SCENE='E03101'
ROW={'origin': 'E03101', 'entrance_id': '103101', 'model': 'Cite5', 'sx': '1.407222228', 'sy': '0.995578825', 'sz': '0.996551753', 'shell_width': '23.416177869', 'shell_depth': '10.204689953', 'ground_storey_height': '3.720478071', 'upper_storey_height': '3.096250147', 'storeys': '3', 'door_width': '3.180322235', 'door_height': '2.729877139', 'door_local_x': '0.000000000', 'threshold_x': '1313.914026823', 'threshold_z': '1955.608889160', 'outward_x': '0.022338356', 'outward_z': '-0.999750468'}
PROFILE=['Remise des époussettes pour maquettes de voûtes', 'Remise des époussettes pour maquettes de voûtes', 'occupants partagent effets et formes', 'remise_des_époussettes_pour_maquettes_de_voûtes', 'effets', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:duster:modelarch']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
