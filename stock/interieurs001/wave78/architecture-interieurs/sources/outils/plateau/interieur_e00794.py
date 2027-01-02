"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00794'
SCENE='E00794'
ROW={'origin': 'E00794', 'entrance_id': '100794', 'model': 'Cite1', 'sx': '1.024444469', 'sy': '1.004029512', 'sz': '1.024999998', 'shell_width': '17.046755959', 'shell_depth': '10.495999981', 'ground_storey_height': '3.752058288', 'upper_storey_height': '3.122531784', 'storeys': '3', 'door_width': '2.315244499', 'door_height': '2.753048923', 'door_local_x': '0.000000000', 'threshold_x': '2516.063078003', 'threshold_z': '1485.149300842', 'outward_x': '-0.559626898', 'outward_z': '0.828744675'}
PROFILE=['Foyer des repas après les travaux de coiffure', 'Foyer des repas après les travaux de coiffure', 'occupants partagent effets et formes', 'foyer_des_repas_après_les_travaux_de_coiffure', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:breadboard:comb']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
