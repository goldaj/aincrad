"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01249'
SCENE='E01249'
ROW={'origin': 'E01249', 'entrance_id': '101249', 'model': 'Cite7', 'sx': '0.911666646', 'sy': '1.101561785', 'sz': '1.229310371', 'shell_width': '15.170132986', 'shell_depth': '12.588138200', 'ground_storey_height': '3.955708369', 'upper_storey_height': '3.425857151', 'storeys': '3', 'door_width': '2.060366620', 'door_height': '3.020482414', 'door_local_x': '0.000000000', 'threshold_x': '3639.737127228', 'threshold_z': '1590.365324097', 'outward_x': '0.209277247', 'outward_z': '-0.977856346'}
PROFILE=["Atelier des navettes à cartes d'ornements", "Atelier des navettes à cartes d'ornements", 'occupants partagent formes et carte', "atelier_des_navettes_à_cartes_d'ornements", 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:shuttle:routeboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
