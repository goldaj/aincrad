"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03723'
SCENE='E03723'
ROW={'origin': 'E03723', 'entrance_id': '103723', 'model': 'Cite11', 'sx': '1.152777780', 'sy': '1.027284026', 'sz': '0.987931020', 'shell_width': '19.182222261', 'shell_depth': '10.116413640', 'ground_storey_height': '3.688976938', 'upper_storey_height': '3.194853321', 'storeys': '3', 'door_width': '2.605277783', 'door_height': '2.816812800', 'door_local_x': '0.000000000', 'threshold_x': '930.908484802', 'threshold_z': '2091.995816956', 'outward_x': '-0.567700046', 'outward_z': '-0.823235481'}
PROFILE=['Atelier des compartiments de graines', 'Atelier des compartiments de graines', 'occupants partagent herbier et formes', 'atelier_des_compartiments_de_graines', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:seedbox:rake']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
