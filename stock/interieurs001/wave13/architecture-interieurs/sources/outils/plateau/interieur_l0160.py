"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0160'
SCENE='L0160'
ROW={'origin': 'L0160', 'entrance_id': '300160', 'model': 'Logette3', 'sx': '1.321098485', 'sy': '1.035699964', 'sz': '1.286698114', 'shell_width': '12.323206670', 'shell_depth': '8.111344910', 'ground_storey_height': '4.193549152', 'upper_storey_height': '3.429202579', 'storeys': '3', 'door_width': '2.438747804', 'door_height': '2.979708795', 'door_local_x': '0.000000000', 'threshold_x': '2276.914381991', 'threshold_z': '3891.520729576', 'outward_x': '0.538182645', 'outward_z': '-0.842828239'}
PROFILE=['Logette du père aux outils de jardin', 'Logette du père aux outils de jardin', 'foyer d’un amateur de jardin', 'garden_tools_home', 'herbier', 'effets', 'pots', '613d53', 'ab6382', '56856a', 'e8bcc8', '566475', 'vie']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
