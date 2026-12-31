"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0188'
SCENE='L0188'
ROW={'origin': 'L0188', 'entrance_id': '300188', 'model': 'Logette4', 'sx': '1.342303483', 'sy': '1.024999976', 'sz': '1.256865748', 'shell_width': '12.521006888', 'shell_depth': '7.923281676', 'ground_storey_height': '4.150224903', 'upper_storey_height': '3.393774921', 'storeys': '3', 'door_width': '2.477892229', 'door_height': '2.948924931', 'door_local_x': '0.000000000', 'threshold_x': '2480.146178571', 'threshold_z': '4462.338943436', 'outward_x': '0.382682763', 'outward_z': '-0.923879810'}
PROFILE=['Foyer du coffre de notes', 'Foyer du coffre de notes', 'famille conserve dessins et notes', 'notes_chest', 'lettres', 'effets', 'volumes', '63503c', 'a48764', '8b6656', 'e8e0d2', '504033', 'chestdesk:memorybox:slate']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
