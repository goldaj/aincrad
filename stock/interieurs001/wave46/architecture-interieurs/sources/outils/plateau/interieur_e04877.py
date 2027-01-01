"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04877'
SCENE='E04877'
ROW={'origin': 'E04877', 'entrance_id': '104877', 'model': 'Cite11', 'sx': '0.873333315', 'sy': '1.036913276', 'sz': '1.200862087', 'shell_width': '14.532266356', 'shell_depth': '12.296827776', 'ground_storey_height': '3.723555573', 'upper_storey_height': '3.224800287', 'storeys': '3', 'door_width': '1.973733291', 'door_height': '2.843216202', 'door_local_x': '0.000000000', 'threshold_x': '2720.099559937', 'threshold_z': '2300.101919556', 'outward_x': '0.642386411', 'outward_z': '0.766380910'}
PROFILE=['Maison des semenciers de quartier', 'Maison des semenciers de quartier', 'occupants partagent herbier et lettres', 'maison_des_semenciers_de_quartier', 'herbier', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:seedbox:ledgeropen']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
