"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02041'
SCENE='E02041'
ROW={'origin': 'E02041', 'entrance_id': '102041', 'model': 'Cite9', 'sx': '1.223888842', 'sy': '1.095971704', 'sz': '0.981896559', 'shell_width': '20.365510334', 'shell_depth': '10.054620764', 'ground_storey_height': '4.095646256', 'upper_storey_height': '3.408471998', 'storeys': '3', 'door_width': '2.765988783', 'door_height': '3.005154411', 'door_local_x': '0.000000000', 'threshold_x': '2442.099528046', 'threshold_z': '1769.665477600', 'outward_x': '0.143147163', 'outward_z': '0.989701414'}
PROFILE=['Maison des copistes de récits de jardin', 'Maison des copistes de récits de jardin', 'occupants partagent lettres et herbier', 'maison_des_copistes_de_récits_de_jardin', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:herbariumopen']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
