"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0231'
SCENE='L0231'
ROW={'origin': 'L0231', 'entrance_id': '300231', 'model': 'Logette5', 'sx': '1.347636034', 'sy': '1.055600047', 'sz': '1.232061192', 'shell_width': '12.570748927', 'shell_depth': '7.766913756', 'ground_storey_height': '4.274124591', 'upper_storey_height': '3.495091756', 'storeys': '2', 'door_width': '2.487736119', 'door_height': '3.036961336', 'door_local_x': '4.052341555', 'threshold_x': '3372.552703753', 'threshold_z': '3914.364287798', 'outward_x': '-0.382683963', 'outward_z': '-0.923879313'}
PROFILE=['Logette du cahier de voyages', 'Logette du cahier de voyages', 'habitant prépare sa correspondance de route', 'trip_journal', 'carte', 'effets', 'lettres', '583738', 'ba786c', '659b9c', 'e8c9bc', '5a5675', 'vie']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
