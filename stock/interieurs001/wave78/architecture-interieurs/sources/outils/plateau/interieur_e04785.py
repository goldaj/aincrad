"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04785'
SCENE='E04785'
ROW={'origin': 'E04785', 'entrance_id': '104785', 'model': 'Cite7', 'sx': '1.011666664', 'sy': '1.091498256', 'sz': '1.111206921', 'shell_width': '16.834133286', 'shell_depth': '11.378758873', 'ground_storey_height': '3.919570236', 'upper_storey_height': '3.394559575', 'storeys': '3', 'door_width': '2.286366660', 'door_height': '2.992888217', 'door_local_x': '0.000000000', 'threshold_x': '2760.640839539', 'threshold_z': '2275.651911926', 'outward_x': '-0.644924301', 'outward_z': '-0.764246457'}
PROFILE=['Maison des chandeliers et coffrets de voyage', 'Maison des chandeliers et coffrets de voyage', 'occupants partagent effets et formes', 'maison_des_chandeliers_et_coffrets_de_voyage', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:candlestand:memorybox']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
