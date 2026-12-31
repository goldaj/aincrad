"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0102'
SCENE='L0102'
ROW={'origin': 'L0102', 'entrance_id': '300102', 'model': 'Logette4', 'sx': '1.313748837', 'sy': '0.945200026', 'sz': '1.323568344', 'shell_width': '12.254649147', 'shell_depth': '8.343774841', 'ground_storey_height': '3.827114905', 'upper_storey_height': '3.129557286', 'storeys': '3', 'door_width': '2.425180352', 'door_height': '2.719340475', 'door_local_x': '0.000000000', 'threshold_x': '2630.446530313', 'threshold_z': '4374.052258514', 'outward_x': '-0.000000693', 'outward_z': '1.000000000'}
PROFILE=['Atelier des petits cadres de miroir', 'Cadres de miroir', 'artisan des cadres décoratifs et assemblages', 'cadres_miroir', 'formes', 'réserve', 'boites', '614f3c', 'b09368', '4b6e5f', 'e3d6b6', '6c5775', 'atelier']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
