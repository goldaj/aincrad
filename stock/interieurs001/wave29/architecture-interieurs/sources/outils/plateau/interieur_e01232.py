"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01232'
SCENE='E01232'
ROW={'origin': 'E01232', 'entrance_id': '101232', 'model': 'Cite9', 'sx': '1.416666674', 'sy': '0.969237924', 'sz': '1.224999992', 'shell_width': '23.573333449', 'shell_depth': '12.543999919', 'ground_storey_height': '3.622042121', 'upper_storey_height': '3.014329942', 'storeys': '3', 'door_width': '3.201666682', 'door_height': '2.657650387', 'door_local_x': '0.000000000', 'threshold_x': '1502.982516174', 'threshold_z': '1596.307021179', 'outward_x': '-0.681998362', 'outward_z': '0.731353700'}
PROFILE=['Cercle des botanistes de balcon', 'Cercle des botanistes de balcon', 'occupants partagent herbier et formes', 'cercle_des_botanistes_de_balcon', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:rake:herbariumopen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
