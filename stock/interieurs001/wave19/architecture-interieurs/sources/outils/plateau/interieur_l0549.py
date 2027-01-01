"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0549'
SCENE='L0549'
ROW={'origin': 'L0549', 'entrance_id': '300549', 'model': 'Logette1', 'sx': '1.025941511', 'sy': '0.994799972', 'sz': '1.173061334', 'shell_width': '9.569982412', 'shell_depth': '7.394978649', 'ground_storey_height': '4.027945085', 'upper_storey_height': '3.293782706', 'storeys': '2', 'door_width': '1.893888029', 'door_height': '2.862039518', 'door_local_x': '-3.085006123', 'threshold_x': '2710.532953612', 'threshold_z': '4231.053765215', 'outward_x': '-0.999372412', 'outward_z': '0.035422915'}
PROFILE=['Foyer du petit calligraphe', 'Foyer du petit calligraphe', 'habitant dessine et conserve lettres', 'petit_calligraphe', 'lettres', 'effets', 'graphique', '6a5546', 'ac9674', '627e78', 'e5dcc9', '554437', 'framed:quillstand:slate']
INDEX=14
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
