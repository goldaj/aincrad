"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02325'
SCENE='E02325'
ROW={'origin': 'E02325', 'entrance_id': '102325', 'model': 'Cite11', 'sx': '0.818333349', 'sy': '1.087575316', 'sz': '1.052586236', 'shell_width': '13.617066929', 'shell_depth': '10.778483061', 'ground_storey_height': '3.905482961', 'upper_storey_height': '3.382359234', 'storeys': '3', 'door_width': '1.849433369', 'door_height': '2.982131518', 'door_local_x': '0.000000000', 'threshold_x': '2300.113578796', 'threshold_z': '1810.046929016', 'outward_x': '0.484962245', 'outward_z': '-0.874535088'}
PROFILE=['Bureau des notes de fêtes de quartier', 'Bureau des notes de fêtes de quartier', 'occupants partagent lettres et formes', 'bureau_des_notes_de_fêtes_de_quartier', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:quillstand:bell']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
