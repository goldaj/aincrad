"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0103'
SCENE='L0103'
ROW={'origin': 'L0103', 'entrance_id': '300103', 'model': 'Logette2', 'sx': '1.314703941', 'sy': '1.011100054', 'sz': '1.322225094', 'shell_width': '12.263558365', 'shell_depth': '8.335306992', 'ground_storey_height': '4.093944118', 'upper_storey_height': '3.347752278', 'storeys': '3', 'door_width': '2.426943476', 'door_height': '2.908934855', 'door_local_x': '3.953314752', 'threshold_x': '2891.956842942', 'threshold_z': '3329.464181072', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer des recueils du soir', 'Foyer des recueils du soir', 'couple partage récits et livres', 'recueils_soir', 'volumes', 'effets', 'lettres', '735741', 'b18b5f', '65766c', 'e3dac6', '59422f', 'shelf:bookrest:candlestand']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
