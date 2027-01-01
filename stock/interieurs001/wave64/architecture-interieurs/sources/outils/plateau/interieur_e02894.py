"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02894'
SCENE='E02894'
ROW={'origin': 'E02894', 'entrance_id': '102894', 'model': 'Cite9', 'sx': '1.298333367', 'sy': '1.046817660', 'sz': '0.906896526', 'shell_width': '21.604267235', 'shell_depth': '9.286620431', 'ground_storey_height': '3.911957597', 'upper_storey_height': '3.255602924', 'storeys': '3', 'door_width': '2.934233411', 'door_height': '2.870374025', 'door_local_x': '0.000000000', 'threshold_x': '3485.840500412', 'threshold_z': '1914.964824829', 'outward_x': '-0.204496040', 'outward_z': '-0.978867391'}
PROFILE=['Bureau des notes de motifs de tissage de marché', 'Bureau des notes de motifs de tissage de marché', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_tissage_de_marché', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:quillstand:loom']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
