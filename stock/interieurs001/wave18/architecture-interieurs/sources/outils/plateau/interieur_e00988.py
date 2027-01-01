"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e00988'
SCENE='E00988'
ROW={'origin': 'E00988', 'entrance_id': '100988', 'model': 'Cite0', 'sx': '1.086111075', 'sy': '1.053666115', 'sz': '0.967241388', 'shell_width': '18.072888293', 'shell_depth': '9.904551815', 'ground_storey_height': '4.034487554', 'upper_storey_height': '3.276901617', 'storeys': '2', 'door_width': '2.454611030', 'door_height': '2.889152487', 'door_local_x': '0.000000000', 'threshold_x': '2371.661833496', 'threshold_z': '1535.572582703', 'outward_x': '0.109387347', 'outward_z': '0.993999199'}
PROFILE=['Cercle des ornements floraux', 'Cercle des ornements floraux', 'apprentis composent objets de jardin', 'ornements_floraux', 'herbier', 'effets', 'pots', '6a5546', 'ac9674', '87697e', 'e5dcc9', '554437', 'framed:planter:gardenlabel']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
