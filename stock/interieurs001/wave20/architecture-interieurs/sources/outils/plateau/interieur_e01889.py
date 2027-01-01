"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e01889'
SCENE='E01889'
ROW={'origin': 'E01889', 'entrance_id': '101889', 'model': 'Cite11', 'sx': '1.312222253', 'sy': '1.138606787', 'sz': '1.119827642', 'shell_width': '21.835378292', 'shell_depth': '11.467035057', 'ground_storey_height': '4.088736971', 'upper_storey_height': '3.541067107', 'storeys': '3', 'door_width': '2.965622292', 'door_height': '3.122059809', 'door_local_x': '0.000000000', 'threshold_x': '3838.909712677', 'threshold_z': '1723.405053711', 'outward_x': '0.437743541', 'outward_z': '-0.899099879'}
PROFILE=['Salle des collections décoratives', 'Salle des collections décoratives', 'habitants exposent anneaux et carillons inertes', 'collections_deco', 'souvenirs', 'effets', 'formes', '63503c', 'a48764', '8b6656', 'e9dfcf', '504033', 'pairedplinth:rings:bell']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
