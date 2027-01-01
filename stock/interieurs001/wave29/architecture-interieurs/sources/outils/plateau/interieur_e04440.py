"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04440'
SCENE='E04440'
ROW={'origin': 'E04440', 'entrance_id': '104440', 'model': 'Cite11', 'sx': '0.912222222', 'sy': '0.988509059', 'sz': '0.946551742', 'shell_width': '15.179377768', 'shell_depth': '9.692689836', 'ground_storey_height': '3.549736031', 'upper_storey_height': '3.074263173', 'storeys': '3', 'door_width': '2.061622221', 'door_height': '2.710491840', 'door_local_x': '0.000000000', 'threshold_x': '1898.779757080', 'threshold_z': '2229.069830933', 'outward_x': '0.371367847', 'outward_z': '0.928485822'}
PROFILE=['Atelier des notes de menuiserie', 'Atelier des notes de menuiserie', 'occupants partagent volumes et formes', 'atelier_des_notes_de_menuiserie', 'volumes', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:ledgeropen:duster']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
