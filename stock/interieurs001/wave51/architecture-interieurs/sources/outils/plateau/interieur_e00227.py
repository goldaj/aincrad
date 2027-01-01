"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00227'
SCENE='E00227'
ROW={'origin': 'E00227', 'entrance_id': '100227', 'model': 'Cite6', 'sx': '1.193888918', 'sy': '0.956029773', 'sz': '1.047413780', 'shell_width': '19.866311601', 'shell_depth': '10.725517109', 'ground_storey_height': '3.853756014', 'upper_storey_height': '2.973252593', 'storeys': '2', 'door_width': '2.698188955', 'door_height': '2.621433637', 'door_local_x': '0.000000000', 'threshold_x': '3324.434288635', 'threshold_z': '1297.218847351', 'outward_x': '0.388641567', 'outward_z': '-0.921389023'}
PROFILE=['Bureau des adjudications de chantier', 'Bureau des adjudications de chantier', 'occupants partagent lettres et formes', 'bureau_des_adjudications_de_chantier', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:ledgeropen:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
