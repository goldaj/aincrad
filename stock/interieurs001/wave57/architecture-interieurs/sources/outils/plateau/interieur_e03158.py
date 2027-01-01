"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03158'
SCENE='E03158'
ROW={'origin': 'E03158', 'entrance_id': '103158', 'model': 'Cite4', 'sx': '1.165555559', 'sy': '0.948621511', 'sz': '1.169827612', 'shell_width': '19.394844506', 'shell_depth': '11.979034748', 'ground_storey_height': '3.632271767', 'upper_storey_height': '2.950212901', 'storeys': '2', 'door_width': '2.634155564', 'door_height': '2.601120184', 'door_local_x': '0.000000000', 'threshold_x': '4698.209729919', 'threshold_z': '1979.287221680', 'outward_x': '0.479151504', 'outward_z': '0.877732212'}
PROFILE=['Foyer des fabricants de paniers de tissage', 'Foyer des fabricants de paniers de tissage', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_paniers_de_tissage', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:loom']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
