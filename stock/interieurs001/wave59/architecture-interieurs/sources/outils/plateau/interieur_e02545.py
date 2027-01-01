"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02545'
SCENE='E02545'
ROW={'origin': 'E02545', 'entrance_id': '102545', 'model': 'Cite4', 'sx': '1.223888892', 'sy': '1.008979321', 'sz': '0.857758628', 'shell_width': '20.365511168', 'shell_depth': '8.783448355', 'ground_storey_height': '3.863381818', 'upper_storey_height': '3.137925687', 'storeys': '2', 'door_width': '2.765988897', 'door_height': '2.766621297', 'door_local_x': '0.000000000', 'threshold_x': '1336.165436707', 'threshold_z': '1851.912518616', 'outward_x': '0.670685595', 'outward_z': '-0.741741756'}
PROFILE=['Bureau des notes de motifs de jardin', 'Bureau des notes de motifs de jardin', 'occupants partagent lettres et herbier', 'bureau_des_notes_de_motifs_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:quillstand:planter']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
