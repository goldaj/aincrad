"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0032'
SCENE='L0032'
ROW={'origin': 'L0032', 'entrance_id': '300032', 'model': 'Logette3', 'sx': '1.365856027', 'sy': '0.936699986', 'sz': '1.323628879', 'shell_width': '12.740705021', 'shell_depth': '8.344156450', 'ground_storey_height': '3.792698245', 'upper_storey_height': '3.101413655', 'storeys': '3', 'door_width': '2.521370226', 'door_height': '2.694885861', 'door_local_x': '0.000000000', 'threshold_x': '3433.798972975', 'threshold_z': '3048.243927588', 'outward_x': '0.292038298', 'outward_z': '-0.956406625'}
PROFILE=['Foyer des amis au jeu de toupie', 'Foyer des amis au jeu de toupie', 'amis de petits jeux de bois sans pari', 'friends_tops', 'pions', 'effets', 'jetons', '465837', '70a35f', '86659c', 'c1e8bc', '75565e', 'vie']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
