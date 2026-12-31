"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0294'
SCENE='L0294'
ROW={'origin': 'L0294', 'entrance_id': '300294', 'model': 'Logette1', 'sx': '1.231535792', 'sy': '1.021399975', 'sz': '1.319921613', 'shell_width': '11.487765871', 'shell_depth': '8.320785847', 'ground_storey_height': '4.135648498', 'upper_storey_height': '3.381855317', 'storeys': '2', 'door_width': '2.273415073', 'door_height': '2.938567728', 'door_local_x': '-3.703228128', 'threshold_x': '3491.505475663', 'threshold_z': '3062.821786094', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette des jeux de jetons en bois', 'Jetons en bois', 'artisan de petites pièces de jeu sans pari', 'jetons_bois', 'jetons', 'boites', 'tablier', '476f73', '75b9c7', '795273', 'b6d6e3', '6e7557', 'atelier']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
