"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0140'
SCENE='L0140'
ROW={'origin': 'L0140', 'entrance_id': '300140', 'model': 'Logette4', 'sx': '1.330250882', 'sy': '1.110499978', 'sz': '1.289071414', 'shell_width': '12.408580232', 'shell_depth': '8.126306193', 'ground_storey_height': '4.496414411', 'upper_storey_height': '3.676865427', 'storeys': '3', 'door_width': '2.455643129', 'door_height': '3.194908437', 'door_local_x': '0.000000000', 'threshold_x': '2253.390378918', 'threshold_z': '3008.149162162', 'outward_x': '0.944318864', 'outward_z': '0.329031737'}
PROFILE=['Logette des attaches de carnets', 'Attaches de carnets', 'artisan des attaches et rubans de carnet', 'attaches_livres', 'volumes', 'coffres', 'cordes', '6a6042', 'b8ab6c', '527972', 'e3e1b6', '735775', 'atelier']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
