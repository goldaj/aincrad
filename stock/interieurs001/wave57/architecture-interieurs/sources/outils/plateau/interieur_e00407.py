"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00407'
SCENE='E00407'
ROW={'origin': 'E00407', 'entrance_id': '100407', 'model': 'Cite4', 'sx': '0.849444436', 'sy': '1.095689535', 'sz': '1.187068930', 'shell_width': '14.134755419', 'shell_depth': '12.155585847', 'ground_storey_height': '4.195395230', 'upper_storey_height': '3.407594454', 'storeys': '2', 'door_width': '1.919744426', 'door_height': '3.004380705', 'door_local_x': '0.000000000', 'threshold_x': '3234.886576996', 'threshold_z': '1371.405410156', 'outward_x': '-0.316476985', 'outward_z': '0.948600189'}
PROFILE=['Atelier des modèles de porches de ruelle', 'Atelier des modèles de porches de ruelle', 'occupants partagent formes et carte', 'atelier_des_modèles_de_porches_de_ruelle', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:modelarch:writingcase']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
