"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04852'
SCENE='E04852'
ROW={'origin': 'E04852', 'entrance_id': '104852', 'model': 'Cite5', 'sx': '0.823333331', 'sy': '1.082457185', 'sz': '1.068965518', 'shell_width': '13.700266623', 'shell_depth': '10.946206909', 'ground_storey_height': '4.045142500', 'upper_storey_height': '3.366441845', 'storeys': '3', 'door_width': '1.860733327', 'door_height': '2.968097601', 'door_local_x': '0.000000000', 'threshold_x': '2097.688557129', 'threshold_z': '2286.946254883', 'outward_x': '0.429092777', 'outward_z': '-0.903260421'}
PROFILE=['Maison des cahiers à dessins', 'Maison des cahiers à dessins', 'occupants partagent graphique et volumes', 'maison_des_cahiers_à_dessins', 'graphique', 'effets', 'volumes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:slate:ledgeropen']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
