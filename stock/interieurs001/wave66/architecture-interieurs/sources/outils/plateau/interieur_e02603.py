"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02603'
SCENE='E02603'
ROW={'origin': 'E02603', 'entrance_id': '102603', 'model': 'Cite9', 'sx': '0.845555529', 'sy': '1.065572143', 'sz': '1.022413773', 'shell_width': '14.070043997', 'shell_depth': '10.469517032', 'ground_storey_height': '3.982043097', 'upper_storey_height': '3.313929363', 'storeys': '3', 'door_width': '1.910955495', 'door_height': '2.921798815', 'door_local_x': '0.000000000', 'threshold_x': '4120.679555511', 'threshold_z': '1870.708033752', 'outward_x': '-0.250380008', 'outward_z': '0.968147639'}
PROFILE=["Foyer des fabricants de supports d'herbier", "Foyer des fabricants de supports d'herbier", 'occupants partagent herbier et formes', "foyer_des_fabricants_de_supports_d'herbier", 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:herbariumopen:bridge']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
