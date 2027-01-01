"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04256'
SCENE='E04256'
ROW={'origin': 'E04256', 'entrance_id': '104256', 'model': 'Cite2', 'sx': '1.076666666', 'sy': '1.015627384', 'sz': '1.111206903', 'shell_width': '17.915733330', 'shell_depth': '11.378758688', 'ground_storey_height': '4.093993986', 'upper_storey_height': '3.158601165', 'storeys': '2', 'door_width': '2.433266666', 'door_height': '2.784850287', 'door_local_x': '0.000000000', 'threshold_x': '3927.697533875', 'threshold_z': '2200.082993774', 'outward_x': '-0.285186552', 'outward_z': '0.958472029'}
PROFILE=['Maison des livres de plantes', 'Maison des livres de plantes', 'occupants partagent volumes et herbier', 'livres_de_plantes', 'volumes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bookrest:herbariumopen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
