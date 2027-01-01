"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03336'
SCENE='E03336'
ROW={'origin': 'E03336', 'entrance_id': '103336', 'model': 'Cite1', 'sx': '0.887777779', 'sy': '1.106271386', 'sz': '0.962931015', 'shell_width': '14.772622240', 'shell_depth': '9.860413592', 'ground_storey_height': '4.134136170', 'upper_storey_height': '3.440504011', 'storeys': '3', 'door_width': '2.006377780', 'door_height': '3.033396141', 'door_local_x': '0.000000000', 'threshold_x': '2246.490677643', 'threshold_z': '2012.709421997', 'outward_x': '-0.210813001', 'outward_z': '0.977526408'}
PROFILE=['Maison des goûters des jardiniers de cour', 'Maison des goûters des jardiniers de cour', 'occupants partagent effets et herbier', 'maison_des_goûters_des_jardiniers_de_cour', 'effets', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:rake']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
