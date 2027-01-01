"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00845'
SCENE='E00845'
ROW={'origin': 'E00845', 'entrance_id': '100845', 'model': 'Cite4', 'sx': '0.766666652', 'sy': '1.020764351', 'sz': '1.068103490', 'shell_width': '12.757333086', 'shell_depth': '10.937379737', 'ground_storey_height': '3.908506700', 'upper_storey_height': '3.174577131', 'storeys': '2', 'door_width': '1.732666633', 'door_height': '2.798935850', 'door_local_x': '0.000000000', 'threshold_x': '2210.829426994', 'threshold_z': '1500.101022339', 'outward_x': '0.080372895', 'outward_z': '0.996764866'}
PROFILE=['Maison des jeux de parcours', 'Maison des jeux de parcours', 'occupants partagent jetons et carte', 'jeux_de_parcours', 'jetons', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:gameboard:routeboard']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
