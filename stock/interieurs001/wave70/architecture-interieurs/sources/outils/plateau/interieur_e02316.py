"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02316'
SCENE='E02316'
ROW={'origin': 'E02316', 'entrance_id': '102316', 'model': 'Cite0', 'sx': '0.927222197', 'sy': '1.038618207', 'sz': '0.920689665', 'shell_width': '15.428977356', 'shell_depth': '9.427862171', 'ground_storey_height': '3.976869115', 'upper_storey_height': '3.230102624', 'storeys': '2', 'door_width': '2.095522165', 'door_height': '2.847891124', 'door_local_x': '0.000000000', 'threshold_x': '3235.036391220', 'threshold_z': '1817.229398499', 'outward_x': '0.228350875', 'outward_z': '0.973578902'}
PROFILE=['Atelier des époussettes tissées de fenêtres', 'Atelier des époussettes tissées de fenêtres', 'occupants partagent effets et formes', 'atelier_des_époussettes_tissées_de_fenêtres', 'effets', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:duster:weavepanel']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
