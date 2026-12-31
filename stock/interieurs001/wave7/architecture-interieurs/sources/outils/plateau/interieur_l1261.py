"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l1261'
SCENE='L1261'
ROW={'origin': 'L1261', 'entrance_id': '301261', 'model': 'Logette3', 'sx': '1.569409251', 'sy': '0.964999974', 'sz': '1.493975163', 'shell_width': '14.639449495', 'shell_depth': '9.418019424', 'ground_storey_height': '3.907284894', 'upper_storey_height': '3.195114913', 'storeys': '3', 'door_width': '2.897129478', 'door_height': '2.776304925', 'door_local_x': '0.000000000', 'threshold_x': '2711.840087891', 'threshold_z': '4044.479029243', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Atelier des petits cadres à cartes', 'Cadres à cartes', 'artisan des cadres de cartes imaginaires', 'cadres_cartes', 'carte', 'réserve', 'plans', '757048', 'b7bf71', '547978', 'e0e3b6', '755675', 'atelier']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
