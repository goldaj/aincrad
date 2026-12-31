"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e02594'
SCENE='E02594'
ROW={'origin': 'E02594', 'entrance_id': '102594', 'model': 'Cite2', 'sx': '1.411111164', 'sy': '0.962992370', 'sz': '1.093103416', 'shell_width': '23.480889768', 'shell_depth': '11.193378980', 'ground_storey_height': '3.881822244', 'upper_storey_height': '2.994906271', 'storeys': '2', 'door_width': '3.189111231', 'door_height': '2.640525079', 'door_local_x': '0.000000000', 'threshold_x': '2172.722296143', 'threshold_z': '1869.626016235', 'outward_x': '-0.521307535', 'outward_z': '0.853368885'}
PROFILE=['Le salon des collections de galets', 'Collections de galets', 'amateurs de galets décorés et pierres', 'galets_gradin', 'pierres', 'réserve', 'coquilles', '446a69', '6aadba', '8c5f8e', 'afd0de', '6e7557', 'galerie']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
