"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02263'
SCENE='E02263'
ROW={'origin': 'E02263', 'entrance_id': '102263', 'model': 'Cite4', 'sx': '0.837222213', 'sy': '0.989789784', 'sz': '1.071551770', 'shell_width': '13.931377621', 'shell_depth': '10.972690122', 'ground_storey_height': '3.789905083', 'upper_storey_height': '3.078246228', 'storeys': '2', 'door_width': '1.892122201', 'door_height': '2.714003588', 'door_local_x': '0.000000000', 'threshold_x': '4009.602983551', 'threshold_z': '1808.815881348', 'outward_x': '-0.247337246', 'outward_z': '0.968929454'}
PROFILE=['Bureau des notes de motifs de tissage de fête', 'Bureau des notes de motifs de tissage de fête', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_tissage_de_fête', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:quillstand:loom']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
