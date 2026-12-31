"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e04309'
SCENE='E04309'
ROW={'origin': 'E04309', 'entrance_id': '104309', 'model': 'Cite5', 'sx': '1.346666711', 'sy': '1.037619233', 'sz': '0.832758624', 'shell_width': '22.408534068', 'shell_depth': '8.527448313', 'ground_storey_height': '3.877583074', 'upper_storey_height': '3.226995815', 'storeys': '3', 'door_width': '3.043466766', 'door_height': '2.845151937', 'door_local_x': '0.000000000', 'threshold_x': '1961.494697418', 'threshold_z': '2198.930189819', 'outward_x': '-0.282676295', 'outward_z': '-0.959215363'}
PROFILE=['Maison des coffrets de voyage', 'Coffrets de voyage', 'familles qui collectionnent coffrets de souvenirs', 'coffrets_voyage', 'souvenirs', 'coffres', 'sacs', '6a4544', 'b27566', '5f8e5f', 'debeaf', '5f5775', 'axes']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
