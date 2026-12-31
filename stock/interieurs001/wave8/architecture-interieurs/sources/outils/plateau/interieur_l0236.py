"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0236'
SCENE='L0236'
ROW={'origin': 'L0236', 'entrance_id': '300236', 'model': 'Logette5', 'sx': '1.251348825', 'sy': '0.958000004', 'sz': '1.325078288', 'shell_width': '11.672581842', 'shell_depth': '8.353293529', 'ground_storey_height': '3.878942017', 'upper_storey_height': '3.171938014', 'storeys': '2', 'door_width': '2.309989931', 'door_height': '2.756166012', 'door_local_x': '3.762805918', 'threshold_x': '2461.283230168', 'threshold_z': '2539.726224431', 'outward_x': '0.707106662', 'outward_z': '0.707106900'}
PROFILE=['Atelier des plateaux de petites pièces', 'Plateaux de pièces', 'artisan de plateaux de rangement décoratifs', 'plateaux_pieces', 'formes', 'réserve', 'boites', '3f613c', '71bf71', '525379', 'b6e3bb', '755957', 'atelier']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
