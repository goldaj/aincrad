"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01238'
SCENE='E01238'
ROW={'origin': 'E01238', 'entrance_id': '101238', 'model': 'Cite9', 'sx': '1.270000025', 'sy': '0.960520804', 'sz': '1.036206920', 'shell_width': '21.132800408', 'shell_depth': '10.610758864', 'ground_storey_height': '3.589466244', 'upper_storey_height': '2.987219700', 'storeys': '3', 'door_width': '2.870200055', 'door_height': '2.633748044', 'door_local_x': '0.000000000', 'threshold_x': '4210.138312073', 'threshold_z': '1599.138042603', 'outward_x': '-0.492271654', 'outward_z': '0.870441623'}
PROFILE=['Foyer des semis de plantes à fleurs mauves', 'Foyer des semis de plantes à fleurs mauves', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs_mauves', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:bottle']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
