"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0390'
SCENE='L0390'
ROW={'origin': 'L0390', 'entrance_id': '300390', 'model': 'Logette5', 'sx': '1.247311015', 'sy': '1.003900051', 'sz': '1.225858512', 'shell_width': '11.634917144', 'shell_depth': '7.727812060', 'ground_storey_height': '4.064791307', 'upper_storey_height': '3.323913069', 'storeys': '2', 'door_width': '2.302536133', 'door_height': '2.888220447', 'door_local_x': '3.750664221', 'threshold_x': '2299.943816555', 'threshold_z': '4644.809764287', 'outward_x': '-0.005410627', 'outward_z': '-0.999985362'}
PROFILE=['Atelier des coffrets de jeu', 'Coffrets de jeu', 'artisan de coffrets de pièces de plateau', 'coffrets_jeu', 'boites', 'réserve', 'pions', '754863', 'b06884', '5d6e4c', 'e3b6c8', '566575', 'atelier']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
