"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00613'
SCENE='E00613'
ROW={'origin': 'E00613', 'entrance_id': '100613', 'model': 'Cite11', 'sx': '0.771111098', 'sy': '1.110145211', 'sz': '0.937931048', 'shell_width': '12.831288669', 'shell_depth': '9.604413928', 'ground_storey_height': '3.986531453', 'upper_storey_height': '3.452551607', 'storeys': '3', 'door_width': '1.742711081', 'door_height': '3.044018169', 'door_local_x': '0.000000000', 'threshold_x': '2319.004113464', 'threshold_z': '1430.801511841', 'outward_x': '-0.580134457', 'outward_z': '0.814520725'}
PROFILE=['Foyer des fabricants de housses de coffres', 'Foyer des fabricants de housses de coffres', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_coffres', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:sewingbox:shuttle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
