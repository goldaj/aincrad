"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01117'
SCENE='E01117'
ROW={'origin': 'E01117', 'entrance_id': '101117', 'model': 'Cite10', 'sx': '1.058888894', 'sy': '1.022895217', 'sz': '0.968965519', 'shell_width': '17.619911199', 'shell_depth': '9.922206916', 'ground_storey_height': '4.123290619', 'upper_storey_height': '3.181204125', 'storeys': '2', 'door_width': '2.393088901', 'door_height': '2.804778685', 'door_local_x': '0.000000000', 'threshold_x': '3440.436083069', 'threshold_z': '1559.126397705', 'outward_x': '0.587785247', 'outward_z': '-0.809016998'}
PROFILE=['Salle des modèles de porches', 'Salle des modèles de porches', 'occupants partagent maquette et plans', 'modèles_de_porches', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:modelarch:moulding']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
