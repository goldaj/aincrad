"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01905'
SCENE='E01905'
ROW={'origin': 'E01905', 'entrance_id': '101905', 'model': 'Cite9', 'sx': '1.341111088', 'sy': '1.088539958', 'sz': '0.992241395', 'shell_width': '22.316088496', 'shell_depth': '10.160551883', 'ground_storey_height': '4.067873823', 'upper_storey_height': '3.385359269', 'storeys': '3', 'door_width': '3.030911058', 'door_height': '2.984776565', 'door_local_x': '0.000000000', 'threshold_x': '4487.496692352', 'threshold_z': '1729.367908325', 'outward_x': '0.331996504', 'outward_z': '-0.943280616'}
PROFILE=['Atelier des supports de fioles', 'Atelier des supports de fioles', 'occupants partagent formes et graphique', 'atelier_des_supports_de_fioles', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bottle:measure']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
