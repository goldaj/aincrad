"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03530'
SCENE='E03530'
ROW={'origin': 'E03530', 'entrance_id': '103530', 'model': 'Cite9', 'sx': '1.378888878', 'sy': '1.003394485', 'sz': '1.150862068', 'shell_width': '22.944710928', 'shell_depth': '11.784827573', 'ground_storey_height': '3.749685189', 'upper_storey_height': '3.120556847', 'storeys': '3', 'door_width': '3.116288864', 'door_height': '2.751307677', 'door_local_x': '0.000000000', 'threshold_x': '969.439485168', 'threshold_z': '2054.821848145', 'outward_x': '0.509041432', 'outward_z': '0.860742018'}
PROFILE=['Foyer des pots décorés de petits reliefs', 'Foyer des pots décorés de petits reliefs', 'occupants partagent herbier et formes', 'foyer_des_pots_décorés_de_petits_reliefs', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:planter:tilemodel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
