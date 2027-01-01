"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00719'
SCENE='E00719'
ROW={'origin': 'E00719', 'entrance_id': '100719', 'model': 'Cite8', 'sx': '1.102222198', 'sy': '1.042852879', 'sz': '0.862068952', 'shell_width': '18.340977382', 'shell_depth': '8.827586068', 'ground_storey_height': '3.993083672', 'upper_storey_height': '3.243272452', 'storeys': '2', 'door_width': '2.491022168', 'door_height': '2.859502593', 'door_local_x': '0.000000000', 'threshold_x': '2652.907293854', 'threshold_z': '1460.981012268', 'outward_x': '0.441192623', 'outward_z': '0.897412430'}
PROFILE=['Atelier des cordages de rideaux', 'Atelier des cordages de rideaux', 'occupants partagent formes et graphique', 'atelier_des_cordages_de_rideaux', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:braidframe:weavepanel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
