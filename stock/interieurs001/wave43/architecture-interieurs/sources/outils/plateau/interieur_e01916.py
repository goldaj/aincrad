"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01916'
SCENE='E01916'
ROW={'origin': 'E01916', 'entrance_id': '101916', 'model': 'Cite1', 'sx': '1.215000021', 'sy': '1.050144315', 'sz': '0.843103456', 'shell_width': '20.217600350', 'shell_depth': '8.633379386', 'ground_storey_height': '3.924389304', 'upper_storey_height': '3.265948819', 'storeys': '3', 'door_width': '2.745900048', 'door_height': '2.879495711', 'door_local_x': '0.000000000', 'threshold_x': '2544.698923512', 'threshold_z': '1733.411799011', 'outward_x': '-0.062790518', 'outward_z': '-0.998026729'}
PROFILE=['Maison des préparateurs de tartines', 'Maison des préparateurs de tartines', 'occupants partagent formes et lettres', 'maison_des_préparateurs_de_tartines', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:breadboard:scale']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
