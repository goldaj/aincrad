"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02884'
SCENE='E02884'
ROW={'origin': 'E02884', 'entrance_id': '102884', 'model': 'Cite9', 'sx': '1.163333292', 'sy': '0.953405321', 'sz': '0.859482745', 'shell_width': '19.357865974', 'shell_depth': '8.801103309', 'ground_storey_height': '3.562875683', 'upper_storey_height': '2.965090547', 'storeys': '3', 'door_width': '2.629133239', 'door_height': '2.614237389', 'door_local_x': '0.000000000', 'threshold_x': '3894.492901917', 'threshold_z': '1913.752965393', 'outward_x': '0.225631247', 'outward_z': '-0.974212780'}
PROFILE=['Foyer des toupies et carnets de marques', 'Foyer des toupies et carnets de marques', 'occupants partagent jetons et lettres', 'foyer_des_toupies_et_carnets_de_marques', 'jetons', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:top:ledgeropen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
