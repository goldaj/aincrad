"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03490'
SCENE='E03490'
ROW={'origin': 'E03490', 'entrance_id': '103490', 'model': 'Cite9', 'sx': '0.724444436', 'sy': '1.025340199', 'sz': '1.261206866', 'shell_width': '12.054755408', 'shell_depth': '12.914758305', 'ground_storey_height': '3.831696325', 'upper_storey_height': '3.188808020', 'storeys': '3', 'door_width': '1.637244424', 'door_height': '2.811482827', 'door_local_x': '0.000000000', 'threshold_x': '3789.690262451', 'threshold_z': '2045.810145874', 'outward_x': '-0.314323862', 'outward_z': '0.949315812'}
PROFILE=['Foyer des gardiens de fanaux', 'Foyer des gardiens de fanaux', 'occupants partagent formes et lettres', 'foyer_des_gardiens_de_fanaux', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:candlestand:ledgeropen']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
