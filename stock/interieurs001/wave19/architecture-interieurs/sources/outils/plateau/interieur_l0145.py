"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0145'
SCENE='L0145'
ROW={'origin': 'L0145', 'entrance_id': '300145', 'model': 'Logette4', 'sx': '1.398189783', 'sy': '1.014400005', 'sz': '1.224097967', 'shell_width': '13.042314297', 'shell_depth': '7.716713585', 'ground_storey_height': '4.107305622', 'upper_storey_height': '3.358678418', 'storeys': '3', 'door_width': '2.581058340', 'door_height': '2.918428815', 'door_local_x': '0.000000000', 'threshold_x': '2771.227783203', 'threshold_z': '3553.681354839', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des petites plantations', 'Logette des petites plantations', 'foyer entretient semis et plantes de rebord', 'petites_plantations', 'herbier', 'effets', 'pots', '594739', '9b826b', '87697e', 'e8e0d2', '44372c', 'framed:planter:seedbox']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
