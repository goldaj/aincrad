"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04086'
SCENE='E04086'
ROW={'origin': 'E04086', 'entrance_id': '104086', 'model': 'Cite8', 'sx': '1.183333357', 'sy': '0.968367815', 'sz': '0.888793090', 'shell_width': '19.690667061', 'shell_depth': '9.101241241', 'ground_storey_height': '3.707880364', 'upper_storey_height': '3.011623905', 'storeys': '2', 'door_width': '2.674333387', 'door_height': '2.655264549', 'door_local_x': '0.000000000', 'threshold_x': '4719.595222778', 'threshold_z': '2168.531491394', 'outward_x': '0.539505756', 'outward_z': '0.841981911'}
PROFILE=['Atelier des petits modèles tressés', 'Atelier des petits modèles tressés', 'occupants partagent textile et maquette', 'atelier_des_petits_modèles_tressés', 'textile', 'effets', 'maquette', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:braidframe:modelarch']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
