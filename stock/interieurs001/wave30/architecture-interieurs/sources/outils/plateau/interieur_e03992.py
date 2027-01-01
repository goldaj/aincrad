"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03992'
SCENE='E03992'
ROW={'origin': 'E03992', 'entrance_id': '103992', 'model': 'Cite11', 'sx': '1.389444433', 'sy': '1.042489171', 'sz': '0.852586192', 'shell_width': '23.120355369', 'shell_depth': '8.730482606', 'ground_storey_height': '3.743578613', 'upper_storey_height': '3.242141322', 'storeys': '3', 'door_width': '3.140144419', 'door_height': '2.858505307', 'door_local_x': '0.000000000', 'threshold_x': '3475.029310608', 'threshold_z': '2144.890403748', 'outward_x': '0.597765063', 'outward_z': '-0.801671335'}
PROFILE=['Maison des pots de cuisine', 'Maison des pots de cuisine', 'occupants partagent tasses et formes', 'maison_des_pots_de_cuisine', 'tasses', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:bottle:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
