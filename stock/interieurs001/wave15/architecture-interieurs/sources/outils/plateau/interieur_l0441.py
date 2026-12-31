"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0441'
SCENE='L0441'
ROW={'origin': 'L0441', 'entrance_id': '300441', 'model': 'Logette0', 'sx': '1.151962678', 'sy': '0.983099997', 'sz': '1.136738966', 'shell_width': '10.745507857', 'shell_depth': '7.166002440', 'ground_storey_height': '3.980571888', 'upper_storey_height': '3.255044090', 'storeys': '3', 'door_width': '2.126523103', 'door_height': '2.828378691', 'door_local_x': '0.000000000', 'threshold_x': '2559.106114284', 'threshold_z': '4088.001821917', 'outward_x': '-0.787365562', 'outward_z': '-0.616486392'}
PROFILE=['Logette du carnet de jardin', 'Logette du carnet de jardin', 'apprentie du jardin cherche motifs de feuilles', 'garden_notes', 'herbier', 'effets', 'lettres', '735741', 'b18b5f', '8b6656', 'e9dfcf', '59422f', 'desk:gardenlabel:bookrest']
INDEX=11
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
