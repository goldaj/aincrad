"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01274'
SCENE='E01274'
ROW={'origin': 'E01274', 'entrance_id': '101274', 'model': 'Cite4', 'sx': '1.332777730', 'sy': '1.050270438', 'sz': '0.968103416', 'shell_width': '22.177421433', 'shell_depth': '9.913378984', 'ground_storey_height': '4.021485508', 'upper_storey_height': '3.266341063', 'storeys': '2', 'door_width': '3.012077671', 'door_height': '2.879841542', 'door_local_x': '0.000000000', 'threshold_x': '3726.434515991', 'threshold_z': '1599.429641113', 'outward_x': '0.543613998', 'outward_z': '-0.839335345'}
PROFILE=['Cercle des jardiniers de toiture', 'Cercle des jardiniers de toiture', 'occupants partagent herbier et formes', 'cercle_des_jardiniers_de_toiture', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:rake:herbariumopen']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
