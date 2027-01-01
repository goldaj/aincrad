"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00731'
SCENE='E00731'
ROW={'origin': 'E00731', 'entrance_id': '100731', 'model': 'Cite9', 'sx': '1.336111119', 'sy': '1.065199733', 'sz': '0.883620671', 'shell_width': '22.232889017', 'shell_depth': '9.048275670', 'ground_storey_height': '3.980651401', 'upper_storey_height': '3.312771169', 'storeys': '3', 'door_width': '3.019611129', 'door_height': '2.920777667', 'door_local_x': '0.000000000', 'threshold_x': '3532.370524750', 'threshold_z': '1466.338310547', 'outward_x': '-0.514888438', 'outward_z': '0.857257194'}
PROFILE=['Atelier des ceintures de tissus', 'Atelier des ceintures de tissus', 'occupants partagent formes et graphique', 'atelier_des_ceintures_de_tissus', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:braidframe:comb']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
