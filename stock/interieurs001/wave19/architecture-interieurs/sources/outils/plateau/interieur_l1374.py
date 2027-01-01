"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1374'
SCENE='L1374'
ROW={'origin': 'L1374', 'entrance_id': '301374', 'model': 'Logette0', 'sx': '1.194380641', 'sy': '0.936200023', 'sz': '1.213665962', 'shell_width': '11.141182619', 'shell_depth': '7.650950226', 'ground_storey_height': '3.790673892', 'upper_storey_height': '3.099758275', 'storeys': '3', 'door_width': '2.204826663', 'door_height': '2.693447465', 'door_local_x': '0.000000000', 'threshold_x': '2965.728516950', 'threshold_z': '4579.624720200', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des outils de jardin', 'Logette des outils de jardin', 'habitant range pots et petits accessoires', 'outils_jardin', 'pots', 'effets', 'herbier', '735741', 'b18b5f', '8a815f', 'e3dac6', '59422f', 'pairedplinth:rake:planter']
INDEX=17
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
