"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02259'
SCENE='E02259'
ROW={'origin': 'E02259', 'entrance_id': '102259', 'model': 'Cite8', 'sx': '1.281111088', 'sy': '1.034650803', 'sz': '0.854310369', 'shell_width': '21.317688500', 'shell_depth': '8.748138175', 'ground_storey_height': '3.961677923', 'upper_storey_height': '3.217763996', 'storeys': '2', 'door_width': '2.895311058', 'door_height': '2.837012501', 'door_local_x': '0.000000000', 'threshold_x': '2111.734347839', 'threshold_z': '1806.870202026', 'outward_x': '-0.474549176', 'outward_z': '0.880228993'}
PROFILE=['Bureau des notes de motifs de tissage', 'Bureau des notes de motifs de tissage', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_tissage', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:quillstand:loom']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
