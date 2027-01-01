"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01702'
SCENE='E01702'
ROW={'origin': 'E01702', 'entrance_id': '101702', 'model': 'Cite5', 'sx': '0.956111083', 'sy': '1.020935535', 'sz': '1.153448272', 'shell_width': '15.909688425', 'shell_depth': '11.811310303', 'ground_storey_height': '3.815236096', 'upper_storey_height': '3.175109515', 'storeys': '3', 'door_width': '2.160811048', 'door_height': '2.799405238', 'door_local_x': '0.000000000', 'threshold_x': '4233.096045837', 'threshold_z': '1698.452785645', 'outward_x': '-0.379940544', 'outward_z': '0.925010910'}
PROFILE=['Maison des jardiniers de tables de repos', 'Maison des jardiniers de tables de repos', 'occupants partagent herbier et jetons', 'maison_des_jardiniers_de_tables_de_repos', 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:gameboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
