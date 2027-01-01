"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02835'
SCENE='E02835'
ROW={'origin': 'E02835', 'entrance_id': '102835', 'model': 'Cite0', 'sx': '0.868333345', 'sy': '1.052564740', 'sz': '1.168965535', 'shell_width': '14.449066857', 'shell_depth': '11.970207081', 'ground_storey_height': '4.030270390', 'upper_storey_height': '3.273476342', 'storeys': '2', 'door_width': '1.962433359', 'door_height': '2.886132518', 'door_local_x': '0.000000000', 'threshold_x': '2670.384965210', 'threshold_z': '1913.938429260', 'outward_x': '0.655795531', 'outward_z': '0.754938555'}
PROFILE=['Maison des collecteurs de feuilles', 'Maison des collecteurs de feuilles', 'occupants partagent herbier et carte', 'maison_des_collecteurs_de_feuilles', 'herbier', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:herbariumopen:routeboard']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
