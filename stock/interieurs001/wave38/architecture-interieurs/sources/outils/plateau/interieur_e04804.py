"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04804'
SCENE='E04804'
ROW={'origin': 'E04804', 'entrance_id': '104804', 'model': 'Cite4', 'sx': '1.019444463', 'sy': '1.057155490', 'sz': '1.050000005', 'shell_width': '16.963555870', 'shell_depth': '10.752000047', 'ground_storey_height': '4.047848371', 'upper_storey_height': '3.287753574', 'storeys': '2', 'door_width': '2.303944487', 'door_height': '2.898720353', 'door_local_x': '0.000000000', 'threshold_x': '4376.973540039', 'threshold_z': '2287.791103210', 'outward_x': '-0.406736628', 'outward_z': '0.913545464'}
PROFILE=['Atelier des modèles de porches', 'Atelier des modèles de porches', 'occupants partagent maquette et plans', 'atelier_des_modèles_de_porches', 'maquette', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:modelarch:scale']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
