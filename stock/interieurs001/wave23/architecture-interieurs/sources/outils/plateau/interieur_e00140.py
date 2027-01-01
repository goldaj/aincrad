"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00140'
SCENE='E00140'
ROW={'origin': 'E00140', 'entrance_id': '100140', 'model': 'Cite8', 'sx': '1.119999983', 'sy': '0.940608740', 'sz': '1.097413776', 'shell_width': '18.636799711', 'shell_depth': '11.237517067', 'ground_storey_height': '3.601590865', 'upper_storey_height': '2.925293181', 'storeys': '2', 'door_width': '2.531199961', 'door_height': '2.579149165', 'door_local_x': '0.000000000', 'threshold_x': '2465.019280701', 'threshold_z': '1273.260379639', 'outward_x': '-0.534057253', 'outward_z': '0.845448313'}
PROFILE=['Salle des petits récits de voyage', 'Salle des petits récits de voyage', 'habitants rédigent des carnets de voyage non canoniques', 'petits_recits_voyage', 'volumes', 'effets', 'lettres', '594739', '9b826b', '6c8390', 'ded9ca', '44372c', 'chestdesk:ledgeropen:routeboard']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
