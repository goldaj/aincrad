"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l1214'
SCENE='L1214'
ROW={'origin': 'L1214', 'entrance_id': '301214', 'model': 'Logette0', 'sx': '1.579074740', 'sy': '1.031000018', 'sz': '1.518460155', 'shell_width': '14.729609179', 'shell_depth': '9.572372814', 'ground_storey_height': '4.174519073', 'upper_storey_height': '3.413641060', 'storeys': '3', 'door_width': '2.914971971', 'door_height': '2.966187052', 'door_local_x': '0.000000000', 'threshold_x': '2582.469970703', 'threshold_z': '3998.896293829', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Foyer des herbes du jardin', 'Foyer des herbes du jardin', 'voisin qui conserve herbes ornementales', 'dry_garden', 'herbier', 'réserve', 'pots', '5e6641', '83ab60', '4f5077', 'cae3ac', '75546d', 'vie']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
