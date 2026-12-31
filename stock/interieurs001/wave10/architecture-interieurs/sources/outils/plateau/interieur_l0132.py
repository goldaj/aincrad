"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0132'
SCENE='L0132'
ROW={'origin': 'L0132', 'entrance_id': '300132', 'model': 'Logette5', 'sx': '1.304281952', 'sy': '1.075700045', 'sz': '1.316894185', 'shell_width': '12.166342052', 'shell_depth': '8.301700939', 'ground_storey_height': '4.355509481', 'upper_storey_height': '3.561642848', 'storeys': '2', 'door_width': '2.407704484', 'door_height': '3.094789028', 'door_local_x': '3.921975831', 'threshold_x': '2554.148287147', 'threshold_z': '4608.730547782', 'outward_x': '0.280164032', 'outward_z': '0.959952142'}
PROFILE=['Logette des jeux des enfants', 'Jeux des enfants', 'foyer familial et jeux en bois', 'childplay', 'pions', 'jouets', 'jetons', '556949', '75a667', '69547a', 'bde3b6', '75545f', 'vie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
