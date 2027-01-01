"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03130'
SCENE='E03130'
ROW={'origin': 'E03130', 'entrance_id': '103130', 'model': 'Cite8', 'sx': '1.195000002', 'sy': '0.987431526', 'sz': '1.189655153', 'shell_width': '19.884800026', 'shell_depth': '12.182068769', 'ground_storey_height': '3.780875314', 'upper_storey_height': '3.070912046', 'storeys': '2', 'door_width': '2.700700004', 'door_height': '2.707537245', 'door_local_x': '0.000000000', 'threshold_x': '2302.182099609', 'threshold_z': '1972.787517700', 'outward_x': '-0.475777741', 'outward_z': '0.879565541'}
PROFILE=['Atelier des étalons de poterie', 'Atelier des étalons de poterie', 'occupants partagent formes et plans', 'atelier_des_étalons_de_poterie', 'formes', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:measure:bottle']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
