"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0328'
SCENE='L0328'
ROW={'origin': 'L0328', 'entrance_id': '300328', 'model': 'Logette5', 'sx': '1.230990081', 'sy': '0.967299998', 'sz': '1.303468260', 'shell_width': '11.482675477', 'shell_depth': '8.217063913', 'ground_storey_height': '3.916597691', 'upper_storey_height': '3.202730293', 'storeys': '2', 'door_width': '2.272407690', 'door_height': '2.782922094', 'door_local_x': '3.701587174', 'threshold_x': '3399.255875548', 'threshold_z': '4441.465958773', 'outward_x': '0.191665969', 'outward_z': '0.981460216'}
PROFILE=['Atelier des rondelles de bois ornementales', 'Rondelles ornementales', 'artisan de petites pièces décoratives', 'rondelles', 'jetons', 'boites', 'formes', '426c69', '71b4bf', '6e4c6e', 'b6dee3', '747556', 'atelier']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
