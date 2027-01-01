"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03910'
SCENE='E03910'
ROW={'origin': 'E03910', 'entrance_id': '103910', 'model': 'Cite2', 'sx': '1.335000034', 'sy': '0.925972641', 'sz': '1.021551708', 'shell_width': '22.214400558', 'shell_depth': '10.460689489', 'ground_storey_height': '3.732595714', 'upper_storey_height': '2.879774912', 'storeys': '2', 'door_width': '3.017100076', 'door_height': '2.539016980', 'door_local_x': '0.000000000', 'threshold_x': '1307.424360809', 'threshold_z': '2138.137859802', 'outward_x': '-0.402586905', 'outward_z': '0.915381769'}
PROFILE=['Salle des dessins de carreau', 'Salle des dessins de carreau', 'occupants partagent graphique et lettres', 'salle_des_dessins_de_carreau', 'graphique', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:slate:bookrest']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
