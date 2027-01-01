"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00226'
SCENE='E00226'
ROW={'origin': 'E00226', 'entrance_id': '100226', 'model': 'Cite1', 'sx': '0.773888861', 'sy': '1.090130210', 'sz': '1.115517269', 'shell_width': '12.877510642', 'shell_depth': '11.422896834', 'ground_storey_height': '4.073816594', 'upper_storey_height': '3.390304953', 'storeys': '3', 'door_width': '1.748988825', 'door_height': '2.989137036', 'door_local_x': '0.000000000', 'threshold_x': '3592.303575516', 'threshold_z': '1296.117183228', 'outward_x': '0.130180105', 'outward_z': '-0.991490363'}
PROFILE=['Atelier des modèles de portillons', 'Atelier des modèles de portillons', 'occupants partagent maquette et formes', 'atelier_des_modèles_de_portillons', 'maquette', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:modelarch:moulding']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
