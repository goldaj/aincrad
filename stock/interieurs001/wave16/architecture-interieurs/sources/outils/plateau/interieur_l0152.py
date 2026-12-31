"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0152'
SCENE='L0152'
ROW={'origin': 'L0152', 'entrance_id': '300152', 'model': 'Logette2', 'sx': '1.305899533', 'sy': '1.044800043', 'sz': '1.305363912', 'shell_width': '12.181430840', 'shell_depth': '8.229014102', 'ground_storey_height': '4.230395375', 'upper_storey_height': '3.459332943', 'storeys': '3', 'door_width': '2.410690537', 'door_height': '3.005889724', 'door_local_x': '3.926839895', 'threshold_x': '3432.142766334', 'threshold_z': '4544.434367225', 'outward_x': '0.252913338', 'outward_z': '0.967488937'}
PROFILE=['Logette des métiers de fil', 'Logette des métiers de fil', 'apprenti conçoit petits cadres à fil', 'thread_learning', 'textile', 'effets', 'cordes', '594739', '9b826b', '65766c', 'e9dfcf', '44372c', 'framed:loom:shuttle']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
