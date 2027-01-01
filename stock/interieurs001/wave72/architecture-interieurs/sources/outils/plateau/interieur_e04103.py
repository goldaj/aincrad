"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04103'
SCENE='E04103'
ROW={'origin': 'E04103', 'entrance_id': '104103', 'model': 'Cite5', 'sx': '0.813333308', 'sy': '1.082157254', 'sz': '1.049999975', 'shell_width': '13.533866240', 'shell_depth': '10.751999744', 'ground_storey_height': '4.044021659', 'upper_storey_height': '3.365509061', 'storeys': '3', 'door_width': '1.838133275', 'door_height': '2.967275191', 'door_local_x': '0.000000000', 'threshold_x': '1944.440123444', 'threshold_z': '2172.897700195', 'outward_x': '0.344151355', 'outward_z': '0.938914184'}
PROFILE=['Cabinet des flacons à extraits botaniques', 'Cabinet des flacons à extraits botaniques', 'occupants partagent herbier et lettres', 'cabinet_des_flacons_à_extraits_botaniques', 'herbier', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:bottle:herbariumopen']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
