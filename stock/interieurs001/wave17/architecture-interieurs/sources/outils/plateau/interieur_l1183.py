"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1183'
SCENE='L1183'
ROW={'origin': 'L1183', 'entrance_id': '301183', 'model': 'Logette5', 'sx': '1.591721416', 'sy': '1.101300001', 'sz': '1.533954620', 'shell_width': '14.847577364', 'shell_depth': '9.670049927', 'ground_storey_height': '4.459163705', 'upper_storey_height': '3.646404304', 'storeys': '2', 'door_width': '2.938317733', 'door_height': '3.168440103', 'door_local_x': '4.786306296', 'threshold_x': '2644.882388339', 'threshold_z': '4027.373605908', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer des petits cadres de fenêtre', 'Foyer des petits cadres de fenêtre', 'apprenti bâtisseur conserve cadres', 'window_crafts', 'maquette', 'effets', 'plans', '594739', '9b826b', '8b6656', 'e9dfcf', '44372c', 'pairedplinth:moulding:bridge']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
