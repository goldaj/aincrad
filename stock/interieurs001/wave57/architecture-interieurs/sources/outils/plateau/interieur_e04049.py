"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04049'
SCENE='E04049'
ROW={'origin': 'E04049', 'entrance_id': '104049', 'model': 'Cite8', 'sx': '1.115000001', 'sy': '1.019345760', 'sz': '0.829310344', 'shell_width': '18.553600020', 'shell_depth': '8.492137922', 'ground_storey_height': '3.903074916', 'upper_storey_height': '3.170165315', 'storeys': '2', 'door_width': '2.519900003', 'door_height': '2.795046075', 'door_local_x': '0.000000000', 'threshold_x': '4286.178652802', 'threshold_z': '2162.114534607', 'outward_x': '-0.370071073', 'outward_z': '0.929003445'}
PROFILE=['Atelier des chandeliers de tables de jeu', 'Atelier des chandeliers de tables de jeu', 'occupants partagent formes et jetons', 'atelier_des_chandeliers_de_tables_de_jeu', 'formes', 'effets', 'jetons', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:gameboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
