"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02073'
SCENE='E02073'
ROW={'origin': 'E02073', 'entrance_id': '102073', 'model': 'Cite1', 'sx': '1.194444498', 'sy': '0.997336507', 'sz': '0.968965533', 'shell_width': '19.875556451', 'shell_depth': '9.922207059', 'ground_storey_height': '3.727046526', 'upper_storey_height': '3.101716536', 'storeys': '3', 'door_width': '2.699444566', 'door_height': '2.734696702', 'door_local_x': '0.000000000', 'threshold_x': '2258.581719666', 'threshold_z': '1773.468417358', 'outward_x': '-0.509642195', 'outward_z': '0.860386444'}
PROFILE=['Maison des jardiniers de tables à damier', 'Maison des jardiniers de tables à damier', 'occupants partagent herbier et jetons', 'maison_des_jardiniers_de_tables_à_damier', 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:planter:gameboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
