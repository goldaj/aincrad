"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0195'
SCENE='L0195'
ROW={'origin': 'L0195', 'entrance_id': '300195', 'model': 'Logette5', 'sx': '1.320687432', 'sy': '0.994300008', 'sz': '1.273371252', 'shell_width': '12.319372368', 'shell_depth': '8.027332375', 'ground_storey_height': '4.025920732', 'upper_storey_height': '3.292127326', 'storeys': '2', 'door_width': '2.437989000', 'door_height': '2.860601122', 'door_local_x': '3.971307109', 'threshold_x': '3101.648070544', 'threshold_z': '3523.329028223', 'outward_x': '-0.559627003', 'outward_z': '0.828744603'}
PROFILE=['Foyer des décors de fenêtres', 'Foyer des décors de fenêtres', 'habitante qui prépare rideaux et anneaux', 'window_decor', 'textile', 'réserve', 'cordes', '3c435d', '625ba3', '8e795f', 'aeace3', '5b7554', 'vie']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
