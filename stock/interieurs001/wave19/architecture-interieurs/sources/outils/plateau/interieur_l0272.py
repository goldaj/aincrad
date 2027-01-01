"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0272'
SCENE='L0272'
ROW={'origin': 'L0272', 'entrance_id': '300272', 'model': 'Logette2', 'sx': '1.317706509', 'sy': '1.069300056', 'sz': '1.242709438', 'shell_width': '12.291566320', 'shell_depth': '7.834040296', 'ground_storey_height': '4.329595925', 'upper_storey_height': '3.540452484', 'storeys': '3', 'door_width': '2.432486216', 'door_height': '3.076376260', 'door_local_x': '3.962343474', 'threshold_x': '2521.207537704', 'threshold_z': '3529.827325745', 'outward_x': '0.707106894', 'outward_z': '0.707106668'}
PROFILE=['Logette des règles illustrées', 'Logette des règles illustrées', 'lecteur dessine méthodes et notes de jeux', 'regles_illustrees', 'graphique', 'effets', 'volumes', '735741', 'b18b5f', '8a815f', 'e3dac6', '59422f', 'framed:slate:bookrest']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
