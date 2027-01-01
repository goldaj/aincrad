"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03780'
SCENE='E03780'
ROW={'origin': 'E03780', 'entrance_id': '103780', 'model': 'Cite2', 'sx': '0.845555558', 'sy': '1.006408334', 'sz': '1.162068975', 'shell_width': '14.070044489', 'shell_depth': '11.899586306', 'ground_storey_height': '4.056831993', 'upper_storey_height': '3.129929918', 'storeys': '2', 'door_width': '1.910955562', 'door_height': '2.759571651', 'door_local_x': '0.000000000', 'threshold_x': '4402.688252411', 'threshold_z': '2113.407241211', 'outward_x': '-0.361624582', 'outward_z': '0.932323797'}
PROFILE=['Maison des copistes de recettes', 'Maison des copistes de recettes', 'occupants partagent lettres et formes', 'maison_des_copistes_de_recettes', 'lettres', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:writingcase:breadboard']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
