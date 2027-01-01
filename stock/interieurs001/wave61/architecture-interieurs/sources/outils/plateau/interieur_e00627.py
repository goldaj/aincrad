"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00627'
SCENE='E00627'
ROW={'origin': 'E00627', 'entrance_id': '100627', 'model': 'Cite11', 'sx': '1.391111106', 'sy': '1.137728095', 'sz': '0.831034487', 'shell_width': '23.148088811', 'shell_depth': '8.509793144', 'ground_storey_height': '4.085581589', 'upper_storey_height': '3.538334376', 'storeys': '3', 'door_width': '3.143911101', 'door_height': '3.119650437', 'door_local_x': '0.000000000', 'threshold_x': '2557.574498444', 'threshold_z': '1427.664814148', 'outward_x': '0.515785882', 'outward_z': '-0.856717529'}
PROFILE=['Atelier des modèles de porches de repas', 'Atelier des modèles de porches de repas', 'occupants partagent formes et lettres', 'atelier_des_modèles_de_porches_de_repas', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:modelarch:breadboard']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
