"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04562'
SCENE='E04562'
ROW={'origin': 'E04562', 'entrance_id': '104562', 'model': 'Cite4', 'sx': '0.753333327', 'sy': '0.924872994', 'sz': '1.219827550', 'shell_width': '12.535466554', 'shell_depth': '12.491034115', 'ground_storey_height': '3.541338696', 'upper_storey_height': '2.876355013', 'storeys': '2', 'door_width': '1.702533318', 'door_height': '2.536001751', 'door_local_x': '0.000000000', 'threshold_x': '1767.576954498', 'threshold_z': '2239.047239380', 'outward_x': '-0.357553102', 'outward_z': '-0.933892809'}
PROFILE=['Atelier des navettes et supports de bougie', 'Atelier des navettes et supports de bougie', 'occupants partagent formes et effets', 'atelier_des_navettes_et_supports_de_bougie', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:shuttle:candlestand']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
