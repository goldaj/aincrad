"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04417'
SCENE='E04417'
ROW={'origin': 'E04417', 'entrance_id': '104417', 'model': 'Cite3', 'sx': '0.977777815', 'sy': '1.046901464', 'sz': '1.137068985', 'shell_width': '16.270222837', 'shell_depth': '11.643586401', 'ground_storey_height': '3.759423159', 'upper_storey_height': '3.255863554', 'storeys': '3', 'door_width': '2.209777861', 'door_height': '2.870603816', 'door_local_x': '0.000000000', 'threshold_x': '4528.888545227', 'threshold_z': '2216.592134399', 'outward_x': '-0.537888286', 'outward_z': '-0.843016128'}
PROFILE=['Cercle des lectures et motifs', 'Cercle des lectures et motifs', 'couple lecteur conserve modèles artisanaux', 'lectures_motifs', 'volumes', 'effets', 'formes', '574b41', '988776', '8a815f', 'e8e0d2', '463b33', 'shelf:ledgeropen:tilemodel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
