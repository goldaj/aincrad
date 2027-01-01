"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02681'
SCENE='E02681'
ROW={'origin': 'E02681', 'entrance_id': '102681', 'model': 'Cite7', 'sx': '1.299444442', 'sy': '1.099712491', 'sz': '1.241379261', 'shell_width': '21.622755508', 'shell_depth': '12.711723633', 'ground_storey_height': '3.949067555', 'upper_storey_height': '3.420105847', 'storeys': '3', 'door_width': '2.936744438', 'door_height': '3.015411650', 'door_local_x': '0.000000000', 'threshold_x': '2985.783777008', 'threshold_z': '1887.158168945', 'outward_x': '0.049372737', 'outward_z': '0.998780423'}
PROFILE=['Foyer des préparateurs de pains de fête de printemps', 'Foyer des préparateurs de pains de fête de printemps', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_de_fête_de_printemps', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
