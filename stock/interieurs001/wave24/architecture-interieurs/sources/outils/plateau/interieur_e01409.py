"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01409'
SCENE='E01409'
ROW={'origin': 'E01409', 'entrance_id': '101409', 'model': 'Cite2', 'sx': '0.801666679', 'sy': '0.983849645', 'sz': '0.998275882', 'shell_width': '13.339733544', 'shell_depth': '10.222345028', 'ground_storey_height': '3.965897918', 'upper_storey_height': '3.059772395', 'storeys': '2', 'door_width': '1.811766695', 'door_height': '2.697715726', 'door_local_x': '0.000000000', 'threshold_x': '2644.793708038', 'threshold_z': '1629.737624207', 'outward_x': '-0.269256011', 'outward_z': '-0.963068638'}
PROFILE=['Maison des lecteurs de voyage', 'Maison des lecteurs de voyage', 'amis conservent récits et itinéraires personnels', 'lecteurs_voyage', 'volumes', 'effets', 'carte', '574b41', '988776', '9a7567', 'e3dac6', '463b33', 'shelf:ledgeropen:routeboard']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
