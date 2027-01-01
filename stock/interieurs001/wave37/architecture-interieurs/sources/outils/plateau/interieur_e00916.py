"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00916'
SCENE='E00916'
ROW={'origin': 'E00916', 'entrance_id': '100916', 'model': 'Cite5', 'sx': '1.212777829', 'sy': '1.027673244', 'sz': '1.056896564', 'shell_width': '20.180623070', 'shell_depth': '10.822620810', 'ground_storey_height': '3.840414915', 'upper_storey_height': '3.196063790', 'storeys': '3', 'door_width': '2.740877893', 'door_height': '2.817880036', 'door_local_x': '0.000000000', 'threshold_x': '2963.283676147', 'threshold_z': '1507.490650024', 'outward_x': '-0.555570218', 'outward_z': '-0.831469622'}
PROFILE=['Maison des préposés au ménage', 'Maison des préposés au ménage', 'occupants partagent formes et volumes', 'maison_des_préposés_au_ménage', 'formes', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:ledgeropen']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
