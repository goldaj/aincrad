"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03200'
SCENE='E03200'
ROW={'origin': 'E03200', 'entrance_id': '103200', 'model': 'Cite1', 'sx': '0.754444434', 'sy': '1.118865252', 'sz': '1.051724139', 'shell_width': '12.553955383', 'shell_depth': '10.769655184', 'ground_storey_height': '4.181199445', 'upper_storey_height': '3.479670932', 'storeys': '3', 'door_width': '1.705044421', 'door_height': '3.067928520', 'door_local_x': '0.000000000', 'threshold_x': '4233.073733368', 'threshold_z': '1976.132745361', 'outward_x': '0.333148693', 'outward_z': '-0.942874301'}
PROFILE=['Bureau des annotations de manuscrits', 'Bureau des annotations de manuscrits', 'occupants partagent lettres et formes', 'bureau_des_annotations_de_manuscrits', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:quillstand:bookrest']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
