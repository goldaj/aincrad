"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01501'
SCENE='E01501'
ROW={'origin': 'E01501', 'entrance_id': '101501', 'model': 'Cite3', 'sx': '1.381111059', 'sy': '0.991902053', 'sz': '1.153448304', 'shell_width': '22.981688029', 'shell_depth': '11.811310631', 'ground_storey_height': '3.561920274', 'upper_storey_height': '3.084815386', 'storeys': '3', 'door_width': '3.121310994', 'door_height': '2.719795430', 'door_local_x': '0.000000000', 'threshold_x': '2685.507165680', 'threshold_z': '1647.028838501', 'outward_x': '-0.273119838', 'outward_z': '-0.961980017'}
PROFILE=['Atelier des peignes de corde pour passerelles', 'Atelier des peignes de corde pour passerelles', 'occupants partagent formes et carte', 'atelier_des_peignes_de_corde_pour_passerelles', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:bridge']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
