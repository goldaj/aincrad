"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04857'
SCENE='E04857'
ROW={'origin': 'E04857', 'entrance_id': '104857', 'model': 'Cite8', 'sx': '1.261666695', 'sy': '1.026133299', 'sz': '0.854310355', 'shell_width': '20.994133797', 'shell_depth': '8.748138031', 'ground_storey_height': '3.929064401', 'upper_storey_height': '3.191274559', 'storeys': '2', 'door_width': '2.851366730', 'door_height': '2.813657506', 'door_local_x': '0.000000000', 'threshold_x': '1750.187436218', 'threshold_z': '2295.595819092', 'outward_x': '0.644123634', 'outward_z': '0.764921397'}
PROFILE=['Foyer des liseurs de cartes', 'Foyer des liseurs de cartes', 'occupants partagent lettres et carte', 'foyer_des_liseurs_de_cartes', 'lettres', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:bookrest:bridge']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
