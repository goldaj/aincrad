"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03177'
SCENE='E03177'
ROW={'origin': 'E03177', 'entrance_id': '103177', 'model': 'Cite4', 'sx': '1.192777778', 'sy': '1.016137958', 'sz': '0.922413805', 'shell_width': '19.847822219', 'shell_depth': '9.445517361', 'ground_storey_height': '3.890792240', 'upper_storey_height': '3.160189048', 'storeys': '2', 'door_width': '2.695677777', 'door_height': '2.786250280', 'door_local_x': '0.000000000', 'threshold_x': '1914.306893311', 'threshold_z': '1974.011580811', 'outward_x': '0.683273795', 'outward_z': '-0.730162257'}
PROFILE=['Bureau des annotations de dessins de façade', 'Bureau des annotations de dessins de façade', 'occupants partagent lettres et graphique', 'bureau_des_annotations_de_dessins_de_façade', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:quillstand:tilemodel']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
