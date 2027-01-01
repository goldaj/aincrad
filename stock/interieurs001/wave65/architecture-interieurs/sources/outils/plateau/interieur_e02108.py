"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02108'
SCENE='E02108'
ROW={'origin': 'E02108', 'entrance_id': '102108', 'model': 'Cite4', 'sx': '0.864444454', 'sy': '0.972245276', 'sz': '1.025000035', 'shell_width': '14.384355717', 'shell_depth': '10.496000362', 'ground_storey_height': '3.722727162', 'upper_storey_height': '3.023682808', 'storeys': '2', 'door_width': '1.953644466', 'door_height': '2.665896547', 'door_local_x': '0.000000000', 'threshold_x': '1304.016488647', 'threshold_z': '1779.318471069', 'outward_x': '-0.640913906', 'outward_z': '0.767612770'}
PROFILE=['Bureau des notes de motifs de tissage de printemps', 'Bureau des notes de motifs de tissage de printemps', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_tissage_de_printemps', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:quillstand:loom']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
