"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00272'
SCENE='E00272'
ROW={'origin': 'E00272', 'entrance_id': '100272', 'model': 'Cite0', 'sx': '1.123888853', 'sy': '1.074064970', 'sz': '0.875000015', 'shell_width': '18.701510514', 'shell_depth': '8.960000150', 'ground_storey_height': '4.112594770', 'upper_storey_height': '3.340342057', 'storeys': '2', 'door_width': '2.539988808', 'door_height': '2.945086148', 'door_local_x': '0.000000000', 'threshold_x': '3578.053240356', 'threshold_z': '1314.791953430', 'outward_x': '0.190466333', 'outward_z': '-0.981693728'}
PROFILE=['Salle de jeux de toupie avec correspondance', 'Salle de jeux de toupie avec correspondance', 'occupants partagent jetons et lettres', 'salle_de_jeux_de_toupie_avec_correspondance', 'jetons', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:writingcase']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
