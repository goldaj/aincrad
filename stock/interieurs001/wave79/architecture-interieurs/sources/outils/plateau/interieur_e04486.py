"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04486'
SCENE='E04486'
ROW={'origin': 'E04486', 'entrance_id': '104486', 'model': 'Cite7', 'sx': '0.801111101', 'sy': '1.123263240', 'sz': '1.039655174', 'shell_width': '13.330488722', 'shell_depth': '10.646068978', 'ground_storey_height': '4.033638294', 'upper_storey_height': '3.493348676', 'storeys': '3', 'door_width': '1.810511088', 'door_height': '3.079987804', 'door_local_x': '0.000000000', 'threshold_x': '639.870202332', 'threshold_z': '2228.672789917', 'outward_x': '0.640645892', 'outward_z': '-0.767836468'}
PROFILE=['Atelier des toupies en bois de navigation', 'Atelier des toupies en bois de navigation', 'occupants partagent formes et carte', 'atelier_des_toupies_en_bois_de_navigation', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:top:routeboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
