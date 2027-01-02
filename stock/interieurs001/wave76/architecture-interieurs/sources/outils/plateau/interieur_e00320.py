"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00320'
SCENE='E00320'
ROW={'origin': 'E00320', 'entrance_id': '100320', 'model': 'Cite3', 'sx': '0.747777766', 'sy': '0.996760964', 'sz': '0.887931008', 'shell_width': '12.443022023', 'shell_depth': '9.092413523', 'ground_storey_height': '3.579368623', 'upper_storey_height': '3.099926599', 'storeys': '3', 'door_width': '1.689977751', 'door_height': '2.733118564', 'door_local_x': '0.000000000', 'threshold_x': '2749.985885010', 'threshold_z': '1331.204696350', 'outward_x': '0.340051301', 'outward_z': '-0.940406887'}
PROFILE=['Atelier des toupies des apprentis tisseurs', 'Atelier des toupies des apprentis tisseurs', 'occupants partagent formes et jetons', 'atelier_des_toupies_des_apprentis_tisseurs', 'formes', 'effets', 'jetons', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:loom']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
