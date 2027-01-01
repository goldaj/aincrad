"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01025'
SCENE='E01025'
ROW={'origin': 'E01025', 'entrance_id': '101025', 'model': 'Cite3', 'sx': '1.405555551', 'sy': '0.931789637', 'sz': '0.960344834', 'shell_width': '23.388444370', 'shell_depth': '9.833931100', 'ground_storey_height': '3.346056585', 'upper_storey_height': '2.897865770', 'storeys': '3', 'door_width': '3.176555545', 'door_height': '2.554967184', 'door_local_x': '0.000000000', 'threshold_x': '3354.966961365', 'threshold_z': '1543.836943970', 'outward_x': '-0.543614010', 'outward_z': '0.839335337'}
PROFILE=['Maison des observateurs de toitures', 'Maison des observateurs de toitures', 'occupants partagent formes et carte', 'maison_des_observateurs_de_toitures', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:slate:routeboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
