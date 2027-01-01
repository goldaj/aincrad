"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03848'
SCENE='E03848'
ROW={'origin': 'E03848', 'entrance_id': '103848', 'model': 'Cite1', 'sx': '1.104444418', 'sy': '1.120719075', 'sz': '1.237930979', 'shell_width': '18.377955122', 'shell_depth': '12.676413223', 'ground_storey_height': '4.188127184', 'upper_storey_height': '3.485436324', 'storeys': '3', 'door_width': '2.496044386', 'door_height': '3.073011704', 'door_local_x': '0.000000000', 'threshold_x': '3820.799453888', 'threshold_z': '2127.716073608', 'outward_x': '-0.217802568', 'outward_z': '0.975992849'}
PROFILE=['Atelier des rubans de portes', 'Atelier des rubans de portes', 'occupants partagent formes et graphique', 'atelier_des_rubans_de_portes', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:braidframe:modelarch']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
