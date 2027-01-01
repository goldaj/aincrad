"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04909'
SCENE='E04909'
ROW={'origin': 'E04909', 'entrance_id': '104909', 'model': 'Cite6', 'sx': '0.904444468', 'sy': '0.975887299', 'sz': '1.176724148', 'shell_width': '15.049955945', 'shell_depth': '12.049655280', 'ground_storey_height': '3.933801701', 'upper_storey_height': '3.035009499', 'storeys': '2', 'door_width': '2.044044497', 'door_height': '2.675882973', 'door_local_x': '0.000000000', 'threshold_x': '1898.694961090', 'threshold_z': '2295.573001709', 'outward_x': '-0.374282916', 'outward_z': '-0.927314563'}
PROFILE=["Foyer des copistes d'itinéraires", "Foyer des copistes d'itinéraires", 'occupants partagent lettres et carte', "foyer_des_copistes_d'itinéraires", 'lettres', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:writingcase:bridge']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
