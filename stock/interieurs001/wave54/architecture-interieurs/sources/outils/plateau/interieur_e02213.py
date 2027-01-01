"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02213'
SCENE='E02213'
ROW={'origin': 'E02213', 'entrance_id': '102213', 'model': 'Cite11', 'sx': '0.841666678', 'sy': '0.933614969', 'sz': '1.192241346', 'shell_width': '14.005333516', 'shell_depth': '12.208551388', 'ground_storey_height': '3.352611355', 'upper_storey_height': '2.903542554', 'storeys': '3', 'door_width': '1.902166691', 'door_height': '2.559972246', 'door_local_x': '0.000000000', 'threshold_x': '4340.874234772', 'threshold_z': '1787.815413208', 'outward_x': '0.364389226', 'outward_z': '-0.931246741'}
PROFILE=['Bureau des notes de garde de salles', 'Bureau des notes de garde de salles', 'occupants partagent lettres et formes', 'bureau_des_notes_de_garde_de_salles', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:quillstand:bell']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
