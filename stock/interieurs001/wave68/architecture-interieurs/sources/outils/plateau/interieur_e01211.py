"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01211'
SCENE='E01211'
ROW={'origin': 'E01211', 'entrance_id': '101211', 'model': 'Cite9', 'sx': '0.908888880', 'sy': '1.047213435', 'sz': '1.097413809', 'shell_width': '15.123910964', 'shell_depth': '11.237517408', 'ground_storey_height': '3.913436607', 'upper_storey_height': '3.256833783', 'storeys': '3', 'door_width': '2.054088869', 'door_height': '2.871459239', 'door_local_x': '0.000000000', 'threshold_x': '1827.628038025', 'threshold_z': '1581.689001465', 'outward_x': '-0.448851157', 'outward_z': '-0.893606535'}
PROFILE=['Atelier des navettes à fil de lin blanc', 'Atelier des navettes à fil de lin blanc', 'occupants partagent formes et effets', 'atelier_des_navettes_à_fil_de_lin_blanc', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:shuttle:rack']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
