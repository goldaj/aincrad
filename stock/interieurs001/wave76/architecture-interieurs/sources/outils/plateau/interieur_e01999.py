"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01999'
SCENE='E01999'
ROW={'origin': 'E01999', 'entrance_id': '101999', 'model': 'Cite9', 'sx': '1.399444456', 'sy': '1.009823322', 'sz': '0.843965532', 'shell_width': '23.286755755', 'shell_depth': '8.642207045', 'ground_storey_height': '3.773709755', 'upper_storey_height': '3.140550532', 'storeys': '3', 'door_width': '3.162744472', 'door_height': '2.768935550', 'door_local_x': '0.000000000', 'threshold_x': '2199.741104736', 'threshold_z': '1758.492569275', 'outward_x': '-0.483435173', 'outward_z': '0.875380165'}
PROFILE=['Maison des jardiniers de jeux de damier', 'Maison des jardiniers de jeux de damier', 'occupants partagent herbier et jetons', 'maison_des_jardiniers_de_jeux_de_damier', 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:planter:gameboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
