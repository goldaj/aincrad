"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01973'
SCENE='E01973'
ROW={'origin': 'E01973', 'entrance_id': '101973', 'model': 'Cite7', 'sx': '1.013333309', 'sy': '0.996368706', 'sz': '1.095689630', 'shell_width': '16.861866268', 'shell_depth': '11.219861813', 'ground_storey_height': '3.577960024', 'upper_storey_height': '3.098706676', 'storeys': '3', 'door_width': '2.290133279', 'door_height': '2.732042992', 'door_local_x': '0.000000000', 'threshold_x': '4434.581644440', 'threshold_z': '1755.056702271', 'outward_x': '-0.302702617', 'outward_z': '0.953085057'}
PROFILE=['Maison des architectes de coffrets de petites formes', 'Maison des architectes de coffrets de petites formes', 'occupants partagent formes et effets', 'maison_des_architectes_de_coffrets_de_petites_formes', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:modelarch:memorybox']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
