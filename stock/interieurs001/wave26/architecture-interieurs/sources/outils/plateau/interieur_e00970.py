"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00970'
SCENE='E00970'
ROW={'origin': 'E00970', 'entrance_id': '100970', 'model': 'Cite7', 'sx': '1.401111088', 'sy': '1.004703879', 'sz': '0.935344840', 'shell_width': '23.314488499', 'shell_depth': '9.577931157', 'ground_storey_height': '3.607891631', 'upper_storey_height': '3.124629065', 'storeys': '3', 'door_width': '3.166511058', 'door_height': '2.754898037', 'door_local_x': '0.000000000', 'threshold_x': '4001.037216034', 'threshold_z': '1521.213433838', 'outward_x': '0.510993072', 'outward_z': '-0.859584830'}
PROFILE=['Maison des collectionneurs de feuilles rares', 'Maison des collectionneurs de feuilles rares', 'occupants partagent herbier et volumes', 'collectionneurs_de_feuilles_rares', 'herbier', 'effets', 'volumes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:herbariumopen:bookrest']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
