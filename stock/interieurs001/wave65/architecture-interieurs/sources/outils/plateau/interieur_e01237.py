"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01237'
SCENE='E01237'
ROW={'origin': 'E01237', 'entrance_id': '101237', 'model': 'Cite0', 'sx': '0.784444425', 'sy': '1.044404864', 'sz': '1.131896513', 'shell_width': '13.053155237', 'shell_depth': '11.590620297', 'ground_storey_height': '3.999026225', 'upper_storey_height': '3.248099128', 'storeys': '2', 'door_width': '1.772844401', 'door_height': '2.863758138', 'door_local_x': '0.000000000', 'threshold_x': '1851.394103394', 'threshold_z': '1589.228936157', 'outward_x': '-0.437586645', 'outward_z': '-0.899176250'}
PROFILE=['Bureau des pesées des filés de soie teinte', 'Bureau des pesées des filés de soie teinte', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_filés_de_soie_teinte', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:scale:loom']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
