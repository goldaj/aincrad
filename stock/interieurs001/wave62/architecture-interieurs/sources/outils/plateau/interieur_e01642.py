"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01642'
SCENE='E01642'
ROW={'origin': 'E01642', 'entrance_id': '101642', 'model': 'Cite4', 'sx': '1.198888858', 'sy': '1.039786577', 'sz': '1.137068955', 'shell_width': '19.949510602', 'shell_depth': '11.643586097', 'ground_storey_height': '3.981342804', 'upper_storey_height': '3.233736255', 'storeys': '2', 'door_width': '2.709488820', 'door_height': '2.851094795', 'door_local_x': '0.000000000', 'threshold_x': '3806.540089111', 'threshold_z': '1677.126404419', 'outward_x': '0.359019627', 'outward_z': '-0.933330010'}
PROFILE=['Maison des copistes de récits de métiers de fête', 'Maison des copistes de récits de métiers de fête', 'occupants partagent lettres et formes', 'maison_des_copistes_de_récits_de_métiers_de_fête', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:bell']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
