"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04071'
SCENE='E04071'
ROW={'origin': 'E04071', 'entrance_id': '104071', 'model': 'Cite9', 'sx': '0.802777759', 'sy': '0.966526151', 'sz': '0.879310355', 'shell_width': '13.358221911', 'shell_depth': '9.004138034', 'ground_storey_height': '3.611908225', 'upper_storey_height': '3.005896329', 'storeys': '3', 'door_width': '1.814277736', 'door_height': '2.650214705', 'door_local_x': '0.000000000', 'threshold_x': '1992.237001190', 'threshold_z': '2158.345343933', 'outward_x': '-0.473780845', 'outward_z': '-0.880642783'}
PROFILE=['Remise des rayons pour cartes de quartier', 'Remise des rayons pour cartes de quartier', 'occupants partagent effets et carte', 'remise_des_rayons_pour_cartes_de_quartier', 'effets', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:rack:routeboard']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
