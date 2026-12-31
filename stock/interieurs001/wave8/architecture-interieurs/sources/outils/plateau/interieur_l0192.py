"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0192'
SCENE='L0192'
ROW={'origin': 'L0192', 'entrance_id': '300192', 'model': 'Logette3', 'sx': '1.364020324', 'sy': '1.063599944', 'sz': '1.234080096', 'shell_width': '12.723581579', 'shell_depth': '7.779640924', 'ground_storey_height': '4.306516174', 'upper_storey_height': '3.521579415', 'storeys': '3', 'door_width': '2.517981517', 'door_height': '3.059977039', 'door_local_x': '0.000000000', 'threshold_x': '3212.247382975', 'threshold_z': '3848.678823895', 'outward_x': '0.240905778', 'outward_z': '0.970548508'}
PROFILE=['Logette des perles décoratives', 'Perles décoratives', 'artisan de petits colliers ornementaux', 'perles_ornements', 'jetons', 'boites', 'formes', '59613c', 'aec775', '628390', 'd0e3b6', '75576a', 'atelier']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
