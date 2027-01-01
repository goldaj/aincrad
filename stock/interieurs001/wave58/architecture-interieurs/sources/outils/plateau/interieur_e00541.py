"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00541'
SCENE='E00541'
ROW={'origin': 'E00541', 'entrance_id': '100541', 'model': 'Cite4', 'sx': '1.078888917', 'sy': '1.038966179', 'sz': '1.106896558', 'shell_width': '17.952711578', 'shell_depth': '11.334620752', 'ground_storey_height': '3.978201499', 'upper_storey_height': '3.231184816', 'storeys': '2', 'door_width': '2.438288952', 'door_height': '2.848845263', 'door_local_x': '0.000000000', 'threshold_x': '2445.390197754', 'threshold_z': '1400.537422180', 'outward_x': '0.504678303', 'outward_z': '-0.863307483'}
PROFILE=['Atelier des modèles de porches de halles', 'Atelier des modèles de porches de halles', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_porches_de_halles', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:modelarch:pigmenttray']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
