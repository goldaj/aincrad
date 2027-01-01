"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04033'
SCENE='E04033'
ROW={'origin': 'E04033', 'entrance_id': '104033', 'model': 'Cite0', 'sx': '0.746111138', 'sy': '1.054150939', 'sz': '1.254310352', 'shell_width': '12.415289333', 'shell_depth': '12.844138003', 'ground_storey_height': '4.036343945', 'upper_storey_height': '3.278409420', 'storeys': '2', 'door_width': '1.686211171', 'door_height': '2.890481875', 'door_local_x': '0.000000000', 'threshold_x': '1446.159530029', 'threshold_z': '2162.278538818', 'outward_x': '-0.409604618', 'outward_z': '0.912263151'}
PROFILE=['Maison des nettoyeurs de coffres de jeux', 'Maison des nettoyeurs de coffres de jeux', 'occupants partagent formes et jetons', 'maison_des_nettoyeurs_de_coffres_de_jeux', 'formes', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:duster:gameboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
