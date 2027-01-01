"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00343'
SCENE='E00343'
ROW={'origin': 'E00343', 'entrance_id': '100343', 'model': 'Cite9', 'sx': '1.305555562', 'sy': '0.932571173', 'sz': '1.195689647', 'shell_width': '21.724444545', 'shell_depth': '12.243861988', 'ground_storey_height': '3.485018472', 'upper_storey_height': '2.900296347', 'storeys': '3', 'door_width': '2.950555569', 'door_height': '2.557110156', 'door_local_x': '0.000000000', 'threshold_x': '3323.008859711', 'threshold_z': '1338.744263306', 'outward_x': '0.362438046', 'outward_z': '-0.932007866'}
PROFILE=['Maison des dessinateurs de balcons', 'Maison des dessinateurs de balcons', 'occupants partagent formes et graphique', 'maison_des_dessinateurs_de_balcons', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:modelarch:slate']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
