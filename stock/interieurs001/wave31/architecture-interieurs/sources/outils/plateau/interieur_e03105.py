"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03105'
SCENE='E03105'
ROW={'origin': 'E03105', 'entrance_id': '103105', 'model': 'Cite3', 'sx': '0.727777769', 'sy': '1.029080629', 'sz': '0.943103462', 'shell_width': '12.110222081', 'shell_depth': '9.657379448', 'ground_storey_height': '3.695428540', 'upper_storey_height': '3.200440757', 'storeys': '3', 'door_width': '1.644777759', 'door_height': '2.821739086', 'door_local_x': '0.000000000', 'threshold_x': '4525.648862000', 'threshold_z': '1965.852731934', 'outward_x': '-0.321274201', 'outward_z': '0.946986213'}
PROFILE=['Atelier des petits cadres de rubans', 'Atelier des petits cadres de rubans', 'occupants partagent textile et formes', 'atelier_des_petits_cadres_de_rubans', 'textile', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:braidframe:shuttle']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
