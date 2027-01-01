"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00225'
SCENE='E00225'
ROW={'origin': 'E00225', 'entrance_id': '100225', 'model': 'Cite4', 'sx': '0.880000021', 'sy': '1.045841575', 'sz': '0.890517244', 'shell_width': '14.643200342', 'shell_depth': '9.118896578', 'ground_storey_height': '4.004527389', 'upper_storey_height': '3.252567297', 'storeys': '2', 'door_width': '1.988800046', 'door_height': '2.867697598', 'door_local_x': '0.000000000', 'threshold_x': '2770.818699951', 'threshold_z': '1297.381409912', 'outward_x': '0.357227087', 'outward_z': '-0.934017563'}
PROFILE=['Atelier des modèles de porches de bibliothèque', 'Atelier des modèles de porches de bibliothèque', 'occupants partagent formes et lettres', 'atelier_des_modèles_de_porches_de_bibliothèque', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:modelarch:bookrest']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
