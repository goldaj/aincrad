"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02528'
SCENE='E02528'
ROW={'origin': 'E02528', 'entrance_id': '102528', 'model': 'Cite9', 'sx': '0.980000002', 'sy': '1.007785082', 'sz': '1.143965541', 'shell_width': '16.307200035', 'shell_depth': '11.714207143', 'ground_storey_height': '3.766092851', 'upper_storey_height': '3.134211605', 'storeys': '3', 'door_width': '2.214800005', 'door_height': '2.763346694', 'door_local_x': '0.000000000', 'threshold_x': '3301.390899506', 'threshold_z': '1857.182131958', 'outward_x': '0.242599236', 'outward_z': '0.970126595'}
PROFILE=['Bureau des notes de motifs de broderie', 'Bureau des notes de motifs de broderie', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_broderie', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:quillstand:loom']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
