"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0374'
SCENE='L0374'
ROW={'origin': 'L0374', 'entrance_id': '300374', 'model': 'Logette5', 'sx': '1.260597348', 'sy': '1.061400056', 'sz': '1.234797716', 'shell_width': '11.758852064', 'shell_depth': '7.784164803', 'ground_storey_height': '4.297608826', 'upper_storey_height': '3.514295585', 'storeys': '2', 'door_width': '2.327062705', 'door_height': '3.053647961', 'door_local_x': '3.790616226', 'threshold_x': '2598.322274306', 'threshold_z': '3332.043791326', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Atelier des modèles de portes', 'Modèles de portes', 'artisan de maquettes de portes d’ornement', 'modeles_portes', 'maquette', 'étagères', 'formes', '73476a', 'b0689c', '656e4b', 'e3b6d1', '576a75', 'atelier']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
