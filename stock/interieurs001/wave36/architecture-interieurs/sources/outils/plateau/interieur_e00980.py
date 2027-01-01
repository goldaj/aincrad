"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00980'
SCENE='E00980'
ROW={'origin': 'E00980', 'entrance_id': '100980', 'model': 'Cite4', 'sx': '0.793333311', 'sy': '1.075541496', 'sz': '1.132758673', 'shell_width': '13.201066292', 'shell_depth': '11.599448812', 'ground_storey_height': '4.118248389', 'upper_storey_height': '3.344934053', 'storeys': '2', 'door_width': '1.792933282', 'door_height': '2.949134783', 'door_local_x': '0.000000000', 'threshold_x': '4135.848546448', 'threshold_z': '1524.166422119', 'outward_x': '0.465305576', 'outward_z': '-0.885150112'}
PROFILE=['Atelier des notes de maquettes', 'Atelier des notes de maquettes', 'occupants partagent maquette et volumes', 'atelier_des_notes_de_maquettes', 'maquette', 'effets', 'volumes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:modelarch:ledgeropen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
