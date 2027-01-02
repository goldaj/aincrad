"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02566'
SCENE='E02566'
ROW={'origin': 'E02566', 'entrance_id': '102566', 'model': 'Cite9', 'sx': '0.832777794', 'sy': '1.090464115', 'sz': '1.156034490', 'shell_width': '13.857422499', 'shell_depth': '11.837793176', 'ground_storey_height': '4.075064398', 'upper_storey_height': '3.391343398', 'storeys': '3', 'door_width': '1.882077815', 'door_height': '2.990052604', 'door_local_x': '0.000000000', 'threshold_x': '3228.943985901', 'threshold_z': '1864.281701965', 'outward_x': '-0.666662590', 'outward_z': '0.745359639'}
PROFILE=["Bureau des copistes de corniches d'école", "Bureau des copistes de corniches d'école", 'occupants partagent lettres et formes', "bureau_des_copistes_de_corniches_d'école", 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:quillstand:modelarch']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
