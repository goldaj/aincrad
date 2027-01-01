"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03284'
SCENE='E03284'
ROW={'origin': 'E03284', 'entrance_id': '103284', 'model': 'Cite7', 'sx': '1.324444486', 'sy': '1.004686117', 'sz': '0.970689647', 'shell_width': '22.038756242', 'shell_depth': '9.939861983', 'ground_storey_height': '3.607827847', 'upper_storey_height': '3.124573824', 'storeys': '3', 'door_width': '2.993244538', 'door_height': '2.754849333', 'door_local_x': '0.000000000', 'threshold_x': '2083.051399689', 'threshold_z': '1992.212536011', 'outward_x': '0.237685880', 'outward_z': '-0.971342073'}
PROFILE=['Salle des lectures aux jardins', 'Salle des lectures aux jardins', 'voisins partagent carnets de botanique', 'lectures_jardins', 'herbier', 'effets', 'volumes', '735741', 'b18b5f', '6d795e', 'e9dfcf', '59422f', 'shelf:herbariumopen:ledgeropen']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
