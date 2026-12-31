"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0116'
SCENE='L0116'
ROW={'origin': 'L0116', 'entrance_id': '300116', 'model': 'Logette4', 'sx': '1.379092652', 'sy': '1.049800038', 'sz': '1.253233275', 'shell_width': '12.864176260', 'shell_depth': '7.900382562', 'ground_storey_height': '4.250640355', 'upper_storey_height': '3.475887927', 'storeys': '3', 'door_width': '2.545805036', 'door_height': '3.020274710', 'door_local_x': '0.000000000', 'threshold_x': '2456.354894081', 'threshold_z': '4225.622115281', 'outward_x': '-0.923879423', 'outward_z': '-0.382683696'}
PROFILE=['Atelier des pochettes de carnet', 'Pochettes de carnet', 'artisan de petits étuis textiles pour carnets', 'pochettes_carnet', 'etuis', 'coffres', 'textile', '634e3d', 'b09768', '4c6e5d', 'e3d2b6', '675675', 'atelier']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
