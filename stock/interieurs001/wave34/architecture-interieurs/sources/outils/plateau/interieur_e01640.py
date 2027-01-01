"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01640'
SCENE='E01640'
ROW={'origin': 'E01640', 'entrance_id': '101640', 'model': 'Cite6', 'sx': '1.120000020', 'sy': '0.993200719', 'sz': '1.068965542', 'shell_width': '18.636800333', 'shell_depth': '10.946207154', 'ground_storey_height': '4.003592100', 'upper_storey_height': '3.088854237', 'storeys': '2', 'door_width': '2.531200045', 'door_height': '2.723356372', 'door_local_x': '0.000000000', 'threshold_x': '4439.977430191', 'threshold_z': '1687.585438232', 'outward_x': '-0.230729097', 'outward_z': '0.973018029'}
PROFILE=['Atelier des modèles de porches', 'Atelier des modèles de porches', 'occupants partagent maquette et plans', 'atelier_des_modèles_de_porches', 'maquette', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:modelarch:bridge']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
