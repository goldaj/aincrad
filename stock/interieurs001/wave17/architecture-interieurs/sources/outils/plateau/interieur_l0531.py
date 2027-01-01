"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0531'
SCENE='L0531'
ROW={'origin': 'L0531', 'entrance_id': '300531', 'model': 'Logette0', 'sx': '1.094560437', 'sy': '0.945599973', 'sz': '1.121847054', 'shell_width': '10.210059759', 'shell_depth': '7.072123829', 'ground_storey_height': '3.828734291', 'upper_storey_height': '3.130881511', 'storeys': '3', 'door_width': '2.020558567', 'door_height': '2.720491123', 'door_local_x': '0.000000000', 'threshold_x': '3441.005420765', 'threshold_z': '4320.910479917', 'outward_x': '0.923879575', 'outward_z': '-0.382683329'}
PROFILE=['Logette du carton des dessins', 'Logette du carton des dessins', 'artiste prépare motifs d’ornement', 'ornament_drawer', 'graphique', 'effets', 'formes', '574b41', '988776', '65766c', 'e3dac6', '463b33', 'chestdesk:pigmenttray:slate']
INDEX=11
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
