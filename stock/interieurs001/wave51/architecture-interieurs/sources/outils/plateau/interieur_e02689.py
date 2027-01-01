"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02689'
SCENE='E02689'
ROW={'origin': 'E02689', 'entrance_id': '102689', 'model': 'Cite8', 'sx': '1.067222244', 'sy': '1.027857542', 'sz': '0.900862092', 'shell_width': '17.758578138', 'shell_depth': '9.224827823', 'ground_storey_height': '3.935666528', 'upper_storey_height': '3.196636956', 'storeys': '2', 'door_width': '2.411922271', 'door_height': '2.818385380', 'door_local_x': '0.000000000', 'threshold_x': '1246.071925507', 'threshold_z': '1886.849617920', 'outward_x': '-0.099319747', 'outward_z': '0.995055570'}
PROFILE=['Foyer des scribes de lanternes', 'Foyer des scribes de lanternes', 'occupants partagent lettres et formes', 'foyer_des_scribes_de_lanternes', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:quillstand:candlestand']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
