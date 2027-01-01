"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01480'
SCENE='E01480'
ROW={'origin': 'E01480', 'entrance_id': '101480', 'model': 'Cite9', 'sx': '0.948333359', 'sy': '1.039772630', 'sz': '1.194827575', 'shell_width': '15.780267087', 'shell_depth': '12.235034369', 'ground_storey_height': '3.885630317', 'upper_storey_height': '3.233692878', 'storeys': '3', 'door_width': '2.143233390', 'door_height': '2.851056551', 'door_local_x': '0.000000000', 'threshold_x': '2552.388643322', 'threshold_z': '1642.837192383', 'outward_x': '-0.039434211', 'outward_z': '-0.999222169'}
PROFILE=['Foyer des jardiniers de passage', 'Foyer des jardiniers de passage', 'occupants partagent herbier et carte', 'foyer_des_jardiniers_de_passage', 'herbier', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:rake:bridge']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
