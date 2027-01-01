"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01109'
SCENE='E01109'
ROW={'origin': 'E01109', 'entrance_id': '101109', 'model': 'Cite1', 'sx': '0.775000008', 'sy': '0.942732215', 'sz': '1.152586261', 'shell_width': '12.896000132', 'shell_depth': '11.802483309', 'ground_storey_height': '3.522990287', 'upper_storey_height': '2.931897188', 'storeys': '3', 'door_width': '1.751500018', 'door_height': '2.584971733', 'door_local_x': '0.000000000', 'threshold_x': '3999.155799561', 'threshold_z': '1565.222715454', 'outward_x': '-0.490447508', 'outward_z': '0.871470735'}
PROFILE=['Foyer des semis de plantes à fleurs roses', 'Foyer des semis de plantes à fleurs roses', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs_roses', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:planter:bottle']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
