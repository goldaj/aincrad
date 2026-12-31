"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02763'
SCENE='E02763'
ROW={'origin': 'E02763', 'entrance_id': '102763', 'model': 'Cite5', 'sx': '0.788888865', 'sy': '1.038498521', 'sz': '0.949137909', 'shell_width': '13.127110708', 'shell_depth': '9.719172186', 'ground_storey_height': '3.880868972', 'upper_storey_height': '3.229730400', 'storeys': '3', 'door_width': '1.782888834', 'door_height': '2.847562944', 'door_local_x': '0.000000000', 'threshold_x': '3042.093236313', 'threshold_z': '1890.620939331', 'outward_x': '-0.128968679', 'outward_z': '-0.991648668'}
PROFILE=['Le cercle des jeux à cases', 'Jeux à cases', 'amis qui composent jeux de plateau sans pari', 'cases_tiroirs', 'tablier', 'bancs', 'pions', '5f463a', 'bb9976', '825577', 'e9d9be', '608075', 'salon']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
