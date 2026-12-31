"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0233'
SCENE='L0233'
ROW={'origin': 'L0233', 'entrance_id': '300233', 'model': 'Logette3', 'sx': '1.288852903', 'sy': '0.952300012', 'sz': '1.286909723', 'shell_width': '12.022419883', 'shell_depth': '8.112678893', 'ground_storey_height': '3.855862749', 'upper_storey_height': '3.153065340', 'storeys': '3', 'door_width': '2.379222460', 'door_height': '2.739767135', 'door_local_x': '0.000000000', 'threshold_x': '2192.642679662', 'threshold_z': '3805.673483387', 'outward_x': '0.707106920', 'outward_z': '-0.707106642'}
PROFILE=['Logette des échantillons de tressage', 'Logette des échantillons de tressage', 'atelier pédagogique du tressage', 'braid_samples', 'textile', 'réserve', 'cordes', '604166', 'a35b99', '688257', 'e3acde', '547571', 'vie']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
