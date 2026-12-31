"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l1174'
SCENE='L1174'
ROW={'origin': 'L1174', 'entrance_id': '301174', 'model': 'Logette4', 'sx': '1.600794554', 'sy': '1.108500004', 'sz': '1.532925248', 'shell_width': '14.932211597', 'shell_depth': '9.663560764', 'ground_storey_height': '4.488316515', 'upper_storey_height': '3.670243513', 'storeys': '3', 'door_width': '2.955066746', 'door_height': '3.189154511', 'door_local_x': '0.000000000', 'threshold_x': '3021.171881727', 'threshold_z': '3659.270021110', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des modèles de fenêtre', 'Foyer des modèles de fenêtre', 'menuisier et sa famille observent ses maquettes', 'window_models', 'maquette', 'effets', 'plans', '424f32', '78a35f', '7f659c', 'c6e8bc', '755662', 'vie']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
