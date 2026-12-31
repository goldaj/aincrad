"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e04122'
SCENE='E04122'
ROW={'origin': 'E04122', 'entrance_id': '104122', 'model': 'Cite4', 'sx': '0.952777788', 'sy': '1.092204928', 'sz': '0.920689644', 'shell_width': '15.854222392', 'shell_depth': '9.427861950', 'ground_storey_height': '4.182052671', 'upper_storey_height': '3.396757327', 'storeys': '2', 'door_width': '2.153277801', 'door_height': '2.994825914', 'door_local_x': '0.000000000', 'threshold_x': '3532.433345642', 'threshold_z': '2166.983902588', 'outward_x': '0.628641973', 'outward_z': '-0.777694844'}
PROFILE=['Cercle des lecteurs des lumières', 'Lecture et lumières', 'amis qui lisent auprès de lampes décoratives', 'liseuses_lanternes', 'lanternes', 'assises', 'volumes', '62504a', 'b6a085', '706788', 'e7d6c1', '617d75', 'cabinet']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
