"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02821'
SCENE='E02821'
ROW={'origin': 'E02821', 'entrance_id': '102821', 'model': 'Cite3', 'sx': '1.053333317', 'sy': '0.990682483', 'sz': '1.049137943', 'shell_width': '17.527466389', 'shell_depth': '10.743172532', 'ground_storey_height': '3.557540795', 'upper_storey_height': '3.081022521', 'storeys': '3', 'door_width': '2.380533296', 'door_height': '2.716451368', 'door_local_x': '0.000000000', 'threshold_x': '3706.138949585', 'threshold_z': '1910.963319092', 'outward_x': '-0.404183979', 'outward_z': '0.914677709'}
PROFILE=['Maison des herbiers de floraison', 'Maison des herbiers de floraison', 'occupants partagent herbier et lettres', 'maison_des_herbiers_de_floraison', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:herbariumopen:bottle']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
