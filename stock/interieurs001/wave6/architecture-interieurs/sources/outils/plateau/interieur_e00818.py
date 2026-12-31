"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e00818'
SCENE='E00818'
ROW={'origin': 'E00818', 'entrance_id': '100818', 'model': 'Cite4', 'sx': '0.890555548', 'sy': '1.033155560', 'sz': '1.162931050', 'shell_width': '14.818844323', 'shell_depth': '11.908413948', 'ground_storey_height': '3.955952641', 'upper_storey_height': '3.213113793', 'storeys': '2', 'door_width': '2.012655539', 'door_height': '2.832912547', 'door_local_x': '0.000000000', 'threshold_x': '3437.299353943', 'threshold_z': '1491.386985474', 'outward_x': '-0.608068869', 'outward_z': '0.793884280'}
PROFILE=['Maison des artisans de petites boîtes', 'Petites boîtes', 'amateurs de boîtes décoratives', 'boites_atelier', 'boites', 'étagères', 'formes', '636a44', '98b266', '679199', 'c8deaf', '755768', 'atelier']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
