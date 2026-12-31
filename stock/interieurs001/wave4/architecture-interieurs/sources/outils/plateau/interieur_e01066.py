"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e01066'
SCENE='E01066'
ROW={'origin': 'E01066', 'entrance_id': '101066', 'model': 'Cite5', 'sx': '1.327777781', 'sy': '1.084719896', 'sz': '1.015517243', 'shell_width': '22.094222273', 'shell_depth': '10.398896566', 'ground_storey_height': '4.053598253', 'upper_storey_height': '3.373478878', 'storeys': '3', 'door_width': '3.000777785', 'door_height': '2.974301956', 'door_local_x': '0.000000000', 'threshold_x': '3494.843988647', 'threshold_z': '1545.397300720', 'outward_x': '0.546978910', 'outward_z': '-0.837146386'}
PROFILE=['Maison des amateurs de bouquets séchés', 'Bouquets séchés', 'voisins qui composent des bouquets décoratifs', 'bouquets_lisses', 'herbier', 'étagères', 'pots', '6b5843', 'b69b74', '70865f', 'e4dcbf', '956f5c', 'galerie']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
