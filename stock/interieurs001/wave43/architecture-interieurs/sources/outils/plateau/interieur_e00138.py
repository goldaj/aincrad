"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00138'
SCENE='E00138'
ROW={'origin': 'E00138', 'entrance_id': '100138', 'model': 'Cite6', 'sx': '1.268888935', 'sy': '1.003183961', 'sz': '1.224999955', 'shell_width': '21.114311874', 'shell_depth': '12.543999540', 'ground_storey_height': '4.043834546', 'upper_storey_height': '3.119902118', 'storeys': '2', 'door_width': '2.867688993', 'door_height': '2.750730421', 'door_local_x': '0.000000000', 'threshold_x': '2552.411887360', 'threshold_z': '1260.992908325', 'outward_x': '0.308020879', 'outward_z': '-0.951379597'}
PROFILE=['Atelier des modèles de chemin de ronde', 'Atelier des modèles de chemin de ronde', 'occupants partagent formes et carte', 'atelier_des_modèles_de_chemin_de_ronde', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:modelarch:slate']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
