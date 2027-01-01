"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03991'
SCENE='E03991'
ROW={'origin': 'E03991', 'entrance_id': '103991', 'model': 'Cite9', 'sx': '0.946666668', 'sy': '1.092074633', 'sz': '1.178448281', 'shell_width': '15.752533355', 'shell_depth': '12.067310398', 'ground_storey_height': '4.081082902', 'upper_storey_height': '3.396352108', 'storeys': '3', 'door_width': '2.139466670', 'door_height': '2.994468643', 'door_local_x': '0.000000000', 'threshold_x': '4452.449499664', 'threshold_z': '2142.663056641', 'outward_x': '0.319786275', 'outward_z': '-0.947489704'}
PROFILE=['Atelier des formes de rubans', 'Atelier des formes de rubans', 'occupants partagent graphique et formes', 'atelier_des_formes_de_rubans', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:weavepanel:modelarch']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
