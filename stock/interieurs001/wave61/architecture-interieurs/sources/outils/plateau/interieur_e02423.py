"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02423'
SCENE='E02423'
ROW={'origin': 'E02423', 'entrance_id': '102423', 'model': 'Cite11', 'sx': '1.372222251', 'sy': '1.065139771', 'sz': '1.038793131', 'shell_width': '22.833778264', 'shell_depth': '10.637241664', 'ground_storey_height': '3.824916916', 'upper_storey_height': '3.312584686', 'storeys': '3', 'door_width': '3.101222288', 'door_height': '2.920613251', 'door_local_x': '0.000000000', 'threshold_x': '3762.602637634', 'threshold_z': '1827.152799377', 'outward_x': '0.367150666', 'outward_z': '-0.930161485'}
PROFILE=['Bureau des notes de motifs de tuiles', 'Bureau des notes de motifs de tuiles', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_tuiles', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:quillstand:tilemodel']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
