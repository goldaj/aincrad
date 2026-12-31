"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l1340'
SCENE='L1340'
ROW={'origin': 'L1340', 'entrance_id': '301340', 'model': 'Logette1', 'sx': '1.219558477', 'sy': '1.009500027', 'sz': '1.239144444', 'shell_width': '11.376041477', 'shell_depth': '7.811566578', 'ground_storey_height': '4.087465608', 'upper_storey_height': '3.342454588', 'storeys': '2', 'door_width': '2.251304949', 'door_height': '2.904331577', 'door_local_x': '-3.667212342', 'threshold_x': '2710.552711606', 'threshold_z': '3660.232691279', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des petites scènes en bois', 'Scènes en bois', 'artisan de maquettes de théâtre décoratives', 'scenes_bois', 'maquette', 'coffres', 'masques', '587548', '78b86c', '6b799c', 'bee3b6', '75565e', 'atelier']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
