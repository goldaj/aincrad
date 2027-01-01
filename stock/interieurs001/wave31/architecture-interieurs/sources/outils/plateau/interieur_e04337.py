"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04337'
SCENE='E04337'
ROW={'origin': 'E04337', 'entrance_id': '104337', 'model': 'Cite11', 'sx': '1.410555564', 'sy': '1.125620127', 'sz': '0.999137951', 'shell_width': '23.471644590', 'shell_depth': '10.231172618', 'ground_storey_height': '4.042101875', 'upper_storey_height': '3.500678594', 'storeys': '3', 'door_width': '3.187855575', 'door_height': '3.086450387', 'door_local_x': '0.000000000', 'threshold_x': '2619.238678284', 'threshold_z': '2204.556030579', 'outward_x': '-0.619915989', 'outward_z': '-0.784668189'}
PROFILE=['Maison des petits registres du foyer', 'Maison des petits registres du foyer', 'occupants partagent lettres et volumes', 'maison_des_petits_registres_du_foyer', 'lettres', 'effets', 'volumes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:writingcase:quillstand']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
