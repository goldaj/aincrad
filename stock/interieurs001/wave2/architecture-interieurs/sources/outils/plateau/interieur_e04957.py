"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e04957'
SCENE='E04957'
ROW={'origin': 'E04957', 'entrance_id': '104957', 'model': 'Rue0', 'sx': '1.020555570', 'sy': '0.976407886', 'sz': '1.225862030', 'shell_width': '16.982044682', 'shell_depth': '12.552827185', 'ground_storey_height': '3.886103384', 'upper_storey_height': '3.036628524', 'storeys': '2', 'door_width': '1.896192249', 'door_height': '2.606032647', 'door_local_x': '0.000000000', 'threshold_x': '1142.496679382', 'threshold_z': '2303.632418823', 'outward_x': '0.569853330', 'outward_z': '-0.821746422'}
PROFILE=['Cercle des cadrans et ombres', 'Cadrans et ombres', 'artisan de cadrans et ombres figuratives', 'cadrans_vertical', 'boussoles', 'table', 'graphique', '554d3e', 'b99566', '596a86', 'e1d7bc', '756c53', 'atelier']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
