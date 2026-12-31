"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03052'
SCENE='E03052'
ROW={'origin': 'E03052', 'entrance_id': '103052', 'model': 'Rue5', 'sx': '1.378333344', 'sy': '1.039920092', 'sz': '0.900862069', 'shell_width': '22.935466839', 'shell_depth': '9.224827587', 'ground_storey_height': '4.098325081', 'upper_storey_height': '3.234151485', 'storeys': '2', 'door_width': '2.560943353', 'door_height': '2.775546725', 'door_local_x': '0.000000000', 'threshold_x': '4314.505247040', 'threshold_z': '1956.192950134', 'outward_x': '-0.354454232', 'outward_z': '0.935073365'}
PROFILE=['Le fruitier des repas partagés', 'Repas et fruits', 'fruitier proposant les paniers de repas', 'fruit_trays', 'fruits', 'table', 'pots', '78613d', 'b8a36f', '758d53', 'eddfb6', '996a50', 'salon']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
