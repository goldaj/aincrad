"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01017'
SCENE='E01017'
ROW={'origin': 'E01017', 'entrance_id': '101017', 'model': 'Cite11', 'sx': '1.433333365', 'sy': '1.072564483', 'sz': '1.071551720', 'shell_width': '23.850667190', 'shell_depth': '10.972689616', 'ground_storey_height': '3.851579057', 'upper_storey_height': '3.335675541', 'storeys': '3', 'door_width': '3.239333404', 'door_height': '2.940971812', 'door_local_x': '0.000000000', 'threshold_x': '1666.787960815', 'threshold_z': '1542.509894104', 'outward_x': '0.446197810', 'outward_z': '0.894934363'}
PROFILE=["Maison des jardiniers avec damier d'hiver", "Maison des jardiniers avec damier d'hiver", 'occupants partagent herbier et jetons', "maison_des_jardiniers_avec_damier_d'hiver", 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:gameboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
