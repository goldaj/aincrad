"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00418'
SCENE='E00418'
ROW={'origin': 'E00418', 'entrance_id': '100418', 'model': 'Cite0', 'sx': '1.322777812', 'sy': '0.983116031', 'sz': '1.248275826', 'shell_width': '22.011022796', 'shell_depth': '12.782344462', 'ground_storey_height': '3.764351282', 'upper_storey_height': '3.057490855', 'storeys': '2', 'door_width': '2.989477856', 'door_height': '2.695704156', 'door_local_x': '0.000000000', 'threshold_x': '2465.889427185', 'threshold_z': '1362.630585937', 'outward_x': '0.522498538', 'outward_z': '-0.852640181'}
PROFILE=['Atelier des modèles de bancs sculptés', 'Atelier des modèles de bancs sculptés', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_bancs_sculptés', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:modelarch:pigmenttray']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
