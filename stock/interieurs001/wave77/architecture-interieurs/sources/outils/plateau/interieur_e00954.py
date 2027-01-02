"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00954'
SCENE='E00954'
ROW={'origin': 'E00954', 'entrance_id': '100954', 'model': 'Cite7', 'sx': '0.938888915', 'sy': '1.038115621', 'sz': '0.832758621', 'shell_width': '15.623111548', 'shell_depth': '8.527448283', 'ground_storey_height': '3.727873194', 'upper_storey_height': '3.228539580', 'storeys': '3', 'door_width': '2.121888948', 'door_height': '2.846513032', 'door_local_x': '0.000000000', 'threshold_x': '3276.461346340', 'threshold_z': '1526.999974365', 'outward_x': '-0.041875654', 'outward_z': '0.999122830'}
PROFILE=['Remise des époussettes de panneaux de cartes', 'Remise des époussettes de panneaux de cartes', 'occupants partagent effets et carte', 'remise_des_époussettes_de_panneaux_de_cartes', 'effets', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:routeboard']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
