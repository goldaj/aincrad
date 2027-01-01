"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01083'
SCENE='E01083'
ROW={'origin': 'E01083', 'entrance_id': '101083', 'model': 'Cite8', 'sx': '1.412777744', 'sy': '1.071084857', 'sz': '1.188793137', 'shell_width': '23.508621652', 'shell_depth': '12.173241723', 'ground_storey_height': '4.101183917', 'upper_storey_height': '3.331073905', 'storeys': '2', 'door_width': '3.192877700', 'door_height': '2.936914678', 'door_local_x': '0.000000000', 'threshold_x': '1630.733547363', 'threshold_z': '1548.762684937', 'outward_x': '-0.528438349', 'outward_z': '-0.848971679'}
PROFILE=['Maison des sonneurs des heures de halte', 'Maison des sonneurs des heures de halte', 'occupants partagent formes et lettres', 'maison_des_sonneurs_des_heures_de_halte', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:bell:bookrest']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
