"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0066'
SCENE='L0066'
ROW={'origin': 'L0066', 'entrance_id': '300066', 'model': 'Logette3', 'sx': '1.384886351', 'sy': '1.105000019', 'sz': '1.280852471', 'shell_width': '12.918219882', 'shell_depth': '8.074493980', 'ground_storey_height': '4.474145077', 'upper_storey_height': '3.658655063', 'storeys': '3', 'door_width': '2.556500204', 'door_height': '3.179085055', 'door_local_x': '0.000000000', 'threshold_x': '3469.823661354', 'threshold_z': '3515.716918041', 'outward_x': '0.390088119', 'outward_z': '0.920777530'}
PROFILE=['Logette des attaches de manteaux', 'Logette des attaches de manteaux', 'voyageur assemble attaches et fermoirs', 'attaches_manteaux', 'sacs', 'effets', 'cordes', '63503c', 'a48764', '927b64', 'ded9ca', '504033', 'pairedplinth:clasp:measure']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
